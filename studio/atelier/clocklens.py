"""Compare the counterweights against the ceiling at the end of North Light.
This applies only to a saved travelling camera with the wide armillary profile.
Both optics are calculated from the same vertical rays. Position, optical axis,
tracking clock and the focus are preserved. Use an unused output name. 
"""
from pathlib import Path
import math,sys,argparse,os
import bpy as b
import numpy as np
base=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(base/'studio'))
from atelier.armillary import RAIL,SHIFT,FRAME_COUNT,curve,read,profile
from lib.optics import slide
def fraction(t,a,b):
 u=np.clip((t-a)/(b-a),0.,1.)
 return u**3*(10.-15.*u+6.*u*u)
def fit(s,wide,lift):
 assert s['Armillary']=='Last walk, wider gate'
 assert 'Drive through the high hall' in s
 assert 'Bearing clearance' not in s
 ref=s.objects[RAIL]
 main=s.camera
 assert main.name==SHIFT and s.frame_end==FRAME_COUNT
 assert not ref.data.dof.use_dof and not main.data.dof.use_dof
 f=np.arange(1.,FRAME_COUNT+.125,.5)
 native=read(ref.data,'lens',f)
 assert np.allclose(native,profile(f,True)[1]) and np.allclose(read(ref.data,'shift_y',f),0.)
 sensor=ref.data.sensor_width
 t=fraction(f,3340,3541)
 compensator=fraction(f,3325,3540)*(1.-fraction(f,3578,3689))
 adjusted=native-wide*t
 n_rise=compensator*lift
 z=read(ref,'rotation_euler',f)-math.pi/2.
 phi,focal,rise=slide(z,adjusted,n_rise,main['Compensation'],sensor)
 assert np.max(abs(phi+math.pi/2-read(main,'rotation_euler',f)))<1.e-5
 for block,lens,off in ((ref.data,adjusted,n_rise),(main.data,focal,rise)):
  for k,new in (('lens',lens),('shift_y',off)):
   stored=read(block,k,f)
   new[f<=3325]=stored[f<=3325]
   curve(block,k,f,new)
   assert np.array_equal(read(block,k,f[f<=3325]),stored[f<=3325])
 s['Bearing clearance']=[float(wide),float(lift)]
 print('DOLLY',wide,lift,'mm',round(focal.min(),4),round(focal.max(),4),'maximum rise mm',round(abs(rise).max()*sensor,4),flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('dest',type=Path)
 p.add_argument('--source',type=Path,default=base/'delivery/Blender/NorthLight.blend')
 p.add_argument('--wide',type=float,required=True)
 p.add_argument('--rise',type=float,required=True)
 p.add_argument('--linked-copy',action='store_true',help='Same relative dependencies beside the new file')
 a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
 src=a.source.resolve()
 dst=a.dest.resolve()
 assert src.is_file() and src.suffix==dst.suffix=='.blend'
 assert 0.<=a.wide<=3. and 0.<=a.rise<=.024
 if dst.exists():raise FileExistsError(dst)
 b.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
 b.context.preferences.filepaths.save_version=0
 s=b.context.scene
 fit(s,a.wide,a.rise)
 s.frame_set(1)
 dst.parent.mkdir(exist_ok=True,parents=True)
 b.ops.wm.save_as_mainfile(filepath=str(dst),compress=True,relative_remap=not a.linked_copy)
 print('Saved',dst,flush=True)

