"""Ease the ends of the two North Light camera heads.
Use after armillary.py and before surveying the listener's orientation.
The track itself, the exposure clock and the survey camera never move.
"""
from pathlib import Path
import argparse,sys,os,math
import bpy as b
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'studio'))
from atelier.armillary import read,curve
from lib.optics import slide
from northline import RAIL,SHIFT,FRAME_COUNT

def settle(positions,t,start,stop):
    """Quintic Hermite arc. Match the incoming value and two derivatives,
    then finish at the existing hold with zero velocity and acceleration."""
    x=positions.copy()
    before,v0,v1=np.interp([start-2,start-1,start],t,x)
    rest=x[-1]
    duration=stop-start
    acc=before-2*v0+v1
    speed=v1-v0+acc*.5
    take=(t>start)&(t<stop)
    u=(t[take]-start)/duration
    x[take]=(v1+(rest-v1)*u**3*(10.-15.*u+6.*u**2)
              +duration*speed*u*(1.-u)**3*(1.+3.*u)
              +.5*duration**2*acc*u**2*(1.-u)**3)
    x[t>=stop]=rest
    delta=np.diff(x[(t>=start)&(t<=stop)])
    assert np.min(delta*np.sign(rest-v1))>=-1.e-10
    return x

def apply():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('destination')
    p.add_argument('--source',default='NorthLight.blend')
    args=p.parse_args(sys.argv[sys.argv.index('--')+1:])
    folder=ROOT/'delivery/Blender'
    orig=(folder/args.source).resolve()
    dest=(folder/args.destination).resolve()
    assert orig.parent==folder==dest.parent and orig.suffix==dest.suffix=='.blend'
    if dest.exists():raise FileExistsError(dest)
    b.ops.wm.open_mainfile(filepath=str(orig),use_scripts=False,load_ui=False)
    b.context.preferences.filepaths.save_version=0
    scene=b.context.scene
    ref=scene.objects[RAIL]
    cam=scene.camera
    assert 'Armillary' in scene and 'Heads' not in scene
    assert cam.name==SHIFT and scene.frame_end==FRAME_COUNT
    t=np.arange(1.,FRAME_COUNT+.125,.5)
    k='rotation_euler'
    pan=read(ref,k,t,2)
    assert np.max(abs(pan-read(cam,k,t,2)))<1.e-6
    tilt=read(ref,k,t,0)
    newpan=settle(pan,t,3651,3686)
    # Work backwards from the moment where the lens dips towards the ramp.
    newtilt=settle(tilt[::-1],t,FRAME_COUNT-30,FRAME_COUNT-6)[::-1]
    for name,old,new,zone in (('pan',pan,newpan,t>=3649),('pitch',tilt,newtilt,t<=33)):
        o,n=[np.degrees(v[zone][::2]) for v in (old,new)]
        a,c=[np.max(abs(np.diff(v,2))) for v in (o,n)]
        print(name,'peak acceleration deg/frame^2',round(a,6),'to',round(c,6),
              'deviation deg',round(np.max(abs(o-n)),6),flush=True)
        assert c<a*.2 and np.max(abs(o-n))<.45
        assert (old[(t>=31)&(t<=3651)]==new[(t>=31)&(t<=3651)]).all()
    for obj in (ref,cam):curve(obj,k,t,newpan,2)
    curve(ref,k,t,newtilt,0)
    theta,lens,rise=slide(newtilt-np.pi*.5,read(ref.data,'lens',t),0.,
                          cam['Compensation'],ref.data.sensor_width)
    for obj,key,target in ((cam,k,theta+math.pi*.5),(cam.data,'lens',lens),(cam.data,'shift_y',rise)):
        x=read(obj,key,t)
        v=(t>7)&(t<31)
        assert np.max(abs(x[~v]-target[~v]))<.00002
        x[v]=target[v]
        curve(obj,key,t,x,0 if obj==cam else None)
    scene['Heads']='Lens dips at frame 7. The pan comes to rest at frame 3686.'
    scene.frame_set(1)
    b.ops.wm.save_as_mainfile(filepath=str(dest),compress=True,relative_remap=False)
    print('HEADS',dest.name,flush=True)

if __name__=='__main__':
    apply()
    sys.stdout.flush()
    os._exit(0)
