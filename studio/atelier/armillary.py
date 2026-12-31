"""Apply the final tilt as the viewer circles the instrument in the archive.
Input is the visitor stage after north_soundstage. The saved file contains
the whole motion, without drivers or a dependency on the Python script.
"""
from pathlib import Path
import sys,os,math,csv,argparse
import bpy as b
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'studio'))
from northline import SHIFT,RAIL,FRAME_COUNT
from lib.optics import channels,slide
import numpy as np
H=[(3325,0.),(3356,.66),(3410,5.48),(3495,13.65),(3570,18.49),(3599,17.77),(3641,14.77),(3680,13.26),(3696,13.26)]
K=[(3325,0.),(3370,1.99),(3430,7.7),(3500,13.54),(3571,17.55),(3595,17.29),(3650,13.62),(3685,12.88)]
def evaluate(f,controls):
 # Cubic spline with zero velocity at the two ends.
 t,y=np.array(controls,dtype=float).T
 n=len(y)
 h=np.diff(t);r=np.diff(y)/h
 m=np.zeros(n)
 if n>2:
  a=np.diag(2*(h[:-1]+h[1:]))+np.diag(h[:-2],1)+np.diag(h[2:],-1)
  m[1:-1]=np.linalg.solve(a,3*(h[:-1]*r[1:]+h[1:]*r[:-1]))
 k=np.clip(np.searchsorted(t,f)-1,0,n-2)
 q=np.clip((f-t[k])/h[k],0.,1.)
 return (1.-q)**2*((1.+2*q)*y[k]+h[k]*m[k]*q)+q**2*((3.-2*q)*y[k+1]+h[k]*m[k+1]*(q-1.))



def profile(f,wide=False):
 if wide:
  u=np.clip((f-3340)/201.,0.,1.)
  return evaluate(f,K),23.75-1.7*u**3*(10.-15.*u+6.*u**2)
 return evaluate(f,H),np.full_like(f,23.75,dtype=float)

def curve(obj,k,t,v,index=None):
 fc=channels(obj).get((k,index or 0))
 if fc is None:
  obj.keyframe_insert(data_path=k,frame=1.,index=index if index is not None else -1)
  fc=channels(obj)[k,index or 0]
 fc.keyframe_points.clear()
 fc.keyframe_points.add(len(t))
 fc.keyframe_points.foreach_set('co',np.column_stack((t,v)).astype('f').ravel())
 for p in fc.keyframe_points:p.interpolation='LINEAR'
 fc.update()
def read(o,k,t,i=0):
 f=channels(o).get((k,i))
 if f:return np.array([f.evaluate(j) for j in t])
 v=getattr(o,k)
 return np.full_like(t,v[i] if hasattr(v,'__len__') else v,dtype=float)

def apply():
 parser=argparse.ArgumentParser()
 parser.add_argument('destination')
 parser.add_argument('--source',default='NorthLight.blend')
 parser.add_argument('--wide',action='store_true')
 args=parser.parse_args(sys.argv[sys.argv.index('--')+1:])
 base=ROOT/'delivery/Blender'
 dest=(base/args.destination).resolve()
 orig=(base/args.source).resolve()
 assert dest.parent==base==orig.parent and dest.suffix==orig.suffix=='.blend'
 if dest.exists():raise FileExistsError(dest)
 b.ops.wm.open_mainfile(filepath=str(orig),use_scripts=False,load_ui=False)
 b.context.preferences.filepaths.save_version=0
 s=b.context.scene
 ref=s.objects[RAIL];cam=s.camera
 assert cam.name==SHIFT and s.frame_end==FRAME_COUNT
 assert not cam.data.dof.use_dof and not ref.data.dof.use_dof
 if 'Armillary' in s:raise ValueError('Use the unsupplemented camera track')
 f=np.arange(1.,FRAME_COUNT+.125,.5)
 dp,lens=profile(f,args.wide)
 assert np.allclose(read(ref.data,'lens',f),23.75) and np.allclose(read(ref.data,'shift_y',f),0.)
 original=read(ref,'rotation_euler',f)
 q=original+np.radians(dp)
 phi,glass,rise=slide(q-math.pi/2,lens,0.,cam['Compensation'],ref.data.sensor_width)
 # Leave the earlier framing untouched, including the half-frame shutter.
 same=f<=3325
 for block,prop,x in ((cam,'rotation_euler',phi+math.pi/2),(cam.data,'lens',glass),(cam.data,'shift_y',rise)):
  v=read(block,prop,f)
  assert np.allclose(v[same],x[same],atol=.00001)
  x[same]=v[same]
  curve(block,prop,f,x,0 if block==cam else None)
 curve(ref,'rotation_euler',f,q,0)
 if args.wide:curve(ref.data,'lens',f,lens)
 s['Armillary']='Last walk, wider gate' if args.wide else 'Last walk, 23.75 mm'
 print('Rise',np.round((dp.min(),dp.max(),dp[-1]),4),'degrees. Lens',np.round((glass.min(),glass.max()),4),flush=True)
 s.frame_set(1)
 b.ops.wm.save_as_mainfile(filepath=str(dest),compress=True,relative_remap=False)
 print('Armillary',dest.name,flush=True)
if __name__=='__main__':
 apply()
 sys.stdout.flush();os._exit(0)

