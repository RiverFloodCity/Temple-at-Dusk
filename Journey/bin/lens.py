"""Coordinates in each saved set's meters. Camera time runs at 24Hz, regardless of proxy rate."""
import math
from mathutils import Vector, Matrix,Quaternion
def interpolate(row,u):
    def mix(a,b):return a+(b-a)*u
    t=min(1,max(0,u))
    strength=row.get('ease',.49)
    u=(1-strength)*t+strength*(3-2*t)*t*t
    P,Q=Vector(row['p']),Vector(row['q'])
    step=4*u*(1-u)
    p=P.lerp(Vector(row.get('b',P)),u)+Vector(row.get('bow',(0,0,0)))*step
    q=Q.lerp(Vector(row.get('d',Q)),u)+Vector(row.get('aim',(0,0,0)))*step
    r=q-p
    dist=r.length
    up=Vector(row.get('up',(0,0,1)))
    z=-r.normalized();x=up.cross(z).normalized()
    if x.length<.01:raise ValueError(row)
    m=Matrix([x,z.cross(x),z]).transposed().to_quaternion()
    def tween(key,value):return mix(row.get(key,value),row.get(key+'2',row.get(key,value)))
    m=m@Quaternion((0,0,1),math.radians(tween('roll',0)))
    return p,m,tween('mm',27),tween('shift',0),tween('sx',0),tween('focus',dist),row.get('ap',0)
def apply(cam,row,u,key=None):
    p,q,l,sy,sx,dist,ap=interpolate(row,u)
    data=cam.data
    cam.rotation_mode='QUATERNION'
    if cam.rotation_quaternion.dot(q)<0:q.negate()
    cam.location=p;cam.rotation_quaternion=q
    data.lens=l;data.shift_y=sy;data.shift_x=sx;data.sensor_width=36;data.sensor_fit='HORIZONTAL'
    data.clip_start=row.get('near',.26 if row['scene'] in ('S01','S02','S22','S23') else .029)
    data.clip_end=78000
    data.dof.use_dof=ap>0
    if ap:
        data.dof.aperture_fstop=ap;data.dof.aperture_blades=9;data.dof.focus_distance=dist
    if key!=None:
        for v in ['location','rotation_quaternion']:cam.keyframe_insert(data_path=v,frame=key)
        for v in ['lens','shift_y','shift_x']+(['dof.focus_distance'] if ap else []):data.keyframe_insert(data_path=v,frame=key)
def timing(row,n,N,end):
    return min(end,max(1.,row.get('at',(end+1)/2)+(n-(N-1)/2)*row.get('rate',1)*24/row.get('fps',24)))

