"""Bake position and the projective scale of the colourist's soft flags from camera and rig.
Run with Blender from the root. These can be regenerated from the blocking file alone."""
from pathlib import Path
import os,sys
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from lib.craft import *
def tracks(shot,actors,where):
 sfile=ROOT/'delivery'/'Blender'/(shot+'.blend')
 b.ops.wm.open_mainfile(filepath=str(sfile),load_ui=False,use_scripts=False)
 s=sc();c=s.camera
 people=[db.objects[name+'  •  performance'] for name in actors]
 for o in s.objects:
  if o.type not in ('EMPTY','ARMATURE','CAMERA'):o.hide_viewport=True
 result=defaultdict(list)
 for f in range(1,s.frame_end+1):
  s.frame_set(f)
  tr=c.matrix_world.inverted()
  focal=c.data.lens*3840./c.data.sensor_width
  def project(p):
   x,y,z=tr@p
   return [1920.-3840*c.data.shift_x-x*focal/z,1080.+3840*c.data.shift_y+y*focal/z,-focal/z]
  for o,name in zip(people,actors):
   def B(n):return o.matrix_world@o.pose.bones[n].head
   pts=[(B('Gaze.R')+B('Gaze.L'))*.5-Z*.016]
   for side in ['L','R']:
    pts.append(B('Palm.'+side).lerp(B('finger3-2.'+side),.733))
   pts.append(B('Chest').lerp(pts[0],.577))
   result[name].append([project(p) for p in pts])
 np.savez_compressed(where,**{k:np.array(v,'f') for k,v in result.items()})
 print(shot,actors,'position samples',len(result[actors[0]]),flush=True)
Z=V((0.,0.,1.))
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 if args:tracks(args[0],args[1].split(','),args[2])
 else:tracks('S07',['Maela','Una','Nalo','Dari'],HERE/'dawn.npz')
 sys.stdout.flush();os._exit(0)
