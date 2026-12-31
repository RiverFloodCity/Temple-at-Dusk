"""Perspective-control lens for a level horizon and high architecture.
Rotates a fraction of the way down towards level and compensates with
lens rise. Solve in ray space to preserve the top and bottom rays at
the middle of the frame. The corners are allowed to change naturally.
No pixels or camera locations are changed after projection.
"""
import math,numpy as np
def slide(pitch,lens,rise,portion,sensor=36.,aspect=9./16.):
    width=sensor/lens
    low=width*(rise-aspect/2.)
    high=width*(rise+aspect/2.)
    # stop before the rise reaches 10 mm
    swing=np.clip(portion*pitch,-.35,.35)
    q0,q1=[np.tan(np.arctan(v)+swing) for v in (low,high)]
    magnification=aspect/(q1-q0)
    new_rise=.5*magnification*(q1+q0)
    if np.abs(new_rise).max()*sensor>10.05:
        raise ValueError('The lens rise is outside this gate')
    return pitch-swing,magnification*sensor,new_rise

def channels(obj):
    ad=obj.animation_data
    if not ad or not ad.action:return {}
    return {(k.data_path,k.array_index):k for k in ad.action.layers[0].strips[0].channelbag(ad.action_slot).fcurves}

def swing(obj,portion,end):
    if obj.rotation_mode!='XYZ' or obj.data.sensor_fit!='HORIZONTAL':
        raise ValueError(obj.name)
    if obj.data.dof.focus_object:raise ValueError('Focus must be in metres')
    timeline=np.arange(1.,end+.125,.5)
    def read(target,name,i=0):
        fc=channels(target).get((name,i))
        if fc is not None:return np.array([fc.evaluate(f) for f in timeline])
        value=getattr(target.dof,'focus_distance') if name=='dof.focus_distance' else getattr(target,name)
        base=float(value[i] if hasattr(value,'__len__') else value)
        return np.full_like(timeline,base)
    def set_values(target,name,times,values,k=None):
        n=(name,k or 0)
        fc=channels(target).get(n)
        if fc is None:
            target.keyframe_insert(data_path=name,frame=1,index=k if k is not None else -1)
            fc=channels(target)[n]
        fc.keyframe_points.clear()
        fc.keyframe_points.add(len(times))
        fc.keyframe_points.foreach_set('co',np.column_stack((times,values)).astype(np.float32).ravel())
        for pt in fc.keyframe_points:pt.interpolation='LINEAR'
        fc.update()
    sensor=obj.data.sensor_width
    lens=read(obj.data,'lens')
    rise=read(obj.data,'shift_y')
    if np.abs(read(obj,'rotation_euler',1)).max()>.0004:raise ValueError('Camera has roll')
    pitch=read(obj,'rotation_euler',0)-math.pi/2.
    rot,focal,offset=slide(pitch,lens,rise,portion,sensor)
    if obj.data.dof.use_dof:
        # Keep the ray passing through the centre of the film in focus.
        z=read(obj.data,'dof.focus_distance')
        delta=pitch-rot
        vect=z*(np.cos(delta)-np.sin(delta)*sensor*rise/lens)
        set_values(obj.data,'dof.focus_distance',timeline,vect)
    set_values(obj,'rotation_euler',timeline,rot+math.pi/2.,0)
    set_values(obj.data,'lens',timeline,focal)
    set_values(obj.data,'shift_y',timeline,offset)
    obj['View camera rise']=float(portion)
    print('LENS',obj.name,portion,np.round([focal.min(),focal.max(),(sensor*offset).min(),(sensor*offset).max()],4))

