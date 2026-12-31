"""A smooth, separately clocked travelling shot through the four linked sets.
Requires only Blender's Python environment. Preserve the inspection rail,
including its calibrated world-space path and all of its existing markers.
"""
import sys,os
from pathlib import Path
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
source=ROOT/'delivery/Blender/Procession.blend'
camera='Walk • from the steps into the archive'
picture='North light • rising to the vault'
file='NorthLight.blend'
frames=3696
fps=24

def filt(x,std):
 n=int(4.4*std)
 b=np.exp(-.5*(np.arange(-n,n+1)/std)**2)
 return np.convolve(np.pad(x,(n,n),mode='edge'),b/b.sum(),'valid')
def smooth(x):
 u=np.clip(x,0,1)
 return u*u*u*(10+u*(-15+u*6))
def bump(x,a,b,c,d):
 return smooth((x-a)/(b-a))*smooth((d-x)/(d-c))

def develop(f,x,r,plan=1):
 # Use the existing arc length as a rail. A second clock gives the
 # key views a different rhythm from the still photographer's walk.
 div=1./(f[1]-f[0]);sec=f/fps
 if not plan:
  return f[:,None],x,r
 distance=np.r_[0,np.cumsum(np.linalg.norm(np.diff(x,axis=0),axis=1))]
 # Desired speeds (m/s). At the flight of stairs and in the turns,
 # dwell on the end of the move. Give the bridge and nave room to gain speed.
 marks=[(0.,1.51),(6.,1.79),(12.,2.15),(20.,2.66),(31.,2.28),(42.,2.98),
        (56.,3.98),(77.,4.11),(93.,3.86),(123.,4.35),(143.,4.03),(167.,2.76),
        (178.,2.14),(189.,1.89),(200.,1.96),(220.,3.11),(244.,3.84),(270.,3.28),
        (281.,2.24),(293.,1.55),(299.,1.53),(308.,2.03),(321.,3.27),
        (334.,2.68),(345.,2.14),(352.,1.89),(367.,2.34),(375.,1.53),
        (382.,1.15),(386.,.93),(390.3,.78)]
 speed=filt(np.interp(distance,*zip(*marks)),13*div)
 # A wide focal length lets the architecture fill the frame inside the ship.
 # Retain gentle breathing room above the entry pediment and the great arch.
 r=np.unwrap(r,axis=0)
 # Smooth the look ahead on the turns. Don't redirect the carriage itself.
 r[:,2]=filt(r[:,2],22*div)
 r[:,0]=filt(r[:,0],10*div)
 if plan>=2:
  # Let the eye stray to the steps, then follow the lamp line to the statues.
  r[:,0]+=np.deg2rad(-11.8*bump(distance,49.,73.,74.,101.)+4.5*bump(distance,77.,112.,116.,140.))
  r[:,2]+=np.deg2rad(18.3*bump(distance,31.,71.,79.,114.)-9.1*bump(distance,93.,125.,131.,154.))
  # At the top of the door and the canopy, look up before passing under.
  r[:,0]+=np.deg2rad(5.1*bump(distance,157.,184.,185.,195.)+9.1*bump(distance,211.,236.,238.,264.))
  r[:,2]-=np.deg2rad(7.4*bump(distance,213.,237.,240.,266.))
  # A small glance to a reading lamp prepares the turn at the armillary.
  r[:,0]-=np.deg2rad(6.7*bump(distance,347.,363.,368.,379.))
  r[:,2]+=np.deg2rad(10.4*bump(distance,347.,363.,364.,376.))
 ang=np.linalg.norm(np.gradient(r,axis=0),axis=1)
 # Use slew rate to lengthen three fast turns. Preserve the ease from
 # rest at the ends by retaining part of the first and last shot clocks.
 dt=np.maximum(.035/(fps*div),np.gradient(distance)/speed)
 dt=np.maximum(dt,ang/np.deg2rad(10.35))
 tail=np.maximum(1.-smooth((f-1.)/22.),smooth((f-f[-1]+18.)/18.))
 dt=np.maximum(dt,tail*1.78/(fps*div))
 dt=filt(dt,12*div)
 clock=np.cumsum(dt)
 # Pin a short, still head and tail as negative for the fades.
 clock=15.+(frames-15.-25.)*(clock-clock[0])/(clock[-1]-clock[0])
 grid=np.arange(1,frames+1,dtype=float)
 track=np.interp(grid,clock,f)
 def sample(a):return np.stack([np.interp(track,f,v) for v in a.T],axis=1)
 xyz=sample(x)
 # Smooth the cable over the keyed section joins, by millimetres.
 filtered=np.stack([filt(v,2.37) for v in xyz.T],axis=1)
 view=sample(r)
 return track,filtered,view

def read(c):
 ad=c.animation_data
 a=ad.action.layers[0].strips[0].channelbag(ad.action_slot).fcurves
 keys={(k.data_path,k.array_index):k for k in a}
 n=int(max(k.range().y for k in keys.values()))
 grid=np.arange(1.,n+.125,.25)
 def values(prop):
  return np.array([[keys[prop,i].evaluate(t) for i in range(3)] for t in grid])
 return grid,values('location'),values('rotation_euler')
def report(track,xyz,view):
 v=np.diff(xyz,axis=0)*fps
 w=np.rad2deg(np.diff(view,axis=0))*fps
 vel=np.linalg.norm(v,axis=1)
 pan=np.linalg.norm(w,axis=1)
 acc=np.linalg.norm(np.diff(v,axis=0),axis=1)*fps
 print('SPEED mean/max m/s',np.mean(vel),np.max(vel),'ANGLE',np.max(pan),'ACC',np.max(acc),np.argmax(acc)+1)
 for j in (1,42,104,187,253,453,577,853,1122,1322,1481,1700,2010,2255,2473,2631,2833,3011,3107,3144):
  ix=np.searchsorted(track,j).clip(0,len(pan)-1)
  print('EYE',ix+1,'[',j,']',round(vel[ix],2),round(pan[ix],2),np.round(np.rad2deg(view[ix])-np.array([90.,0.,0.]),2))

def put(plan=2,out=None):
 import bpy as b
 b.ops.wm.open_mainfile(filepath=str(source),load_ui=False,use_scripts=False)
 b.context.preferences.filepaths.save_version=0
 s=b.context.scene
 ref=b.data.objects[camera]
 assert ref.rotation_mode=='XYZ'
 new=ref.copy();new.data=ref.data.copy()
 new.name=new.data.name=picture
 new.animation_data_clear();new.data.animation_data_clear()
 s.collection.objects.link(new)
 new.data.dof.use_dof=False
 new.data.lens=24.5 if plan==1 else 23.75
 t,x,y=develop(*read(ref),plan=plan)
 report(t,x,y)
 s.frame_start=1;s.frame_end=len(t)
 s.camera=new;s.render.use_motion_blur=True;s.render.motion_blur_shutter=.49
 s.render.fps=fps;s.render.fps_base=1.
 s.render.resolution_x=1920;s.render.resolution_y=1080
 s.render.resolution_percentage=100
 s.render.filepath='//../../Frames/NorthLight_'
 s.name='North Light  /  A continuous passage'
 for marker in s.timeline_markers:
  marker.frame=int(np.searchsorted(t,marker.frame))+1
 s['Rail']='Unbroken shot. Guide camera retains the earlier timing.'
 new['survey_frame']=1.
 for prop,data in [('location',x),('rotation_euler',y),('["survey_frame"]',t[:,None])]:
  if prop.startswith('['):new['survey_frame']=float(data[0,0])
  else:setattr(new,prop,data[0])
  new.keyframe_insert(data_path=prop,frame=1.)
  ad=new.animation_data
  curves=ad.action.layers[0].strips[0].channelbag(ad.action_slot).fcurves
  for i,vals in enumerate(data.T):
   fc=next(k for k in curves if k.data_path==prop and k.array_index==i)
   fc.keyframe_points.add(len(vals)-1)
   fc.keyframe_points.foreach_set('co',np.column_stack([np.arange(len(t))+1,vals]).astype('f').ravel())
   for pt in fc.keyframe_points:pt.interpolation='LINEAR'
   fc.update()
 s.frame_set(int(np.searchsorted(t,2325))+1)
 dest=out or source.with_name(file)
 if dest.parent!=source.parent:raise ValueError('All the linked files use this directory')
 b.ops.wm.save_as_mainfile(filepath=str(dest),compress=True,relative_remap=False)

if __name__=='__main__':
 if '--' in sys.argv:
  line=sys.argv[sys.argv.index('--')+1:]
  put(int(line[0]) if line else 2,source.with_name(line[1]) if len(line)>1 else None)
 else:
  q=np.load(ROOT/'work/audit/rail.npz')
  report(*develop(q['f'],q['x'],q['rot'],int(sys.argv[1]) if len(sys.argv)>1 else 2))
