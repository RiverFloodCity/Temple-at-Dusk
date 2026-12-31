"""Measure the clearances of the six floating targets as they leave the exercise.
Disabled auto-execution. Test integer and half frames. The depth test measures
from a float centre to all six practice blades and handles, not to pupils.
For the picture use projected circles with a conservative 122 mm radius.
The reported screen gaps include targets even if an instructor is in front.
The auxiliary motion file contains the actual shutter-centre positions.
"""
from pathlib import Path
import sys,argparse,json,os,hashlib,csv,itertools
import bpy as b
import numpy as np
from mathutils import Vector as V
from bpy_extras.object_utils import world_to_camera_view
ROOT=Path(__file__).resolve().parents[2]
students=['Kei','Milo','Rani','Pell','Nima','Tero']
def measure(source,out,match):
 with source.open('rb') as fp:signature=hashlib.file_digest(fp,'sha256').hexdigest()
 b.ops.wm.open_mainfile(filepath=str(source),use_scripts=False,load_ui=False)
 s=b.context.scene
 targets=sorted([o for o in s.objects if o.name.startswith('Practice float • aperture and gimbals')],key=lambda x:x.name)
 handles={o.name.split(' • ')[0]:o for o in s.objects if 'hilt • machined' in o.name}
 assert len(targets)==len(handles)==6 and s.frame_end==144
 assert 'liftfloat' in s['Variant'].split('+')
 lengths=[o['Diameter / sensor to sensor'] for o in targets]
 assert np.allclose(lengths,.234)
 blades=[s.objects[k+' • Teaching blade • luminous plasma'] for k in students]
 tips=[V((0.,0.,max(v.co.z for v in o.data.vertices))) for o in blades]
 for o in s.objects:
  if o.type in ('MESH','LIGHT','CURVE','CURVES') and o not in handles.values() and o not in blades:o.hide_viewport=True
 radii=.122
 def gate(x):
  screen=world_to_camera_view(s,s.camera,x)
  assert screen.z>0.
  R=s.camera.matrix_world.to_3x3()@V((radii,0.,0.))
  right=world_to_camera_view(s,s.camera,x+R)
  return V((screen.x*1920.,screen.y*1080.)),(right.x-screen.x)*1920.
 def dist(p,q,r):
  d=r-q
  f=max(0.,min(1.,(p-q).dot(d)/max(1.e-10,d.length_squared)))
  return (q+f*d-p).length
 low,nearest,screen=100.,100.,1000.
 last={};trajectories=[];table=[]
 for step in range(2,289):
  f=step//2
  if step%2 and f<89:continue
  s.frame_set(f,subframe=.5*(step%2))
  pos=[o.matrix_world.translation.copy() for o in targets]
  if step%2==0:trajectories.append([tuple(x) for x in pos])
  if step<180:continue
  room=[(handles[k].matrix_world.translation.copy(),o.matrix_world@tip) for k,o,tip in zip(students,blades,tips)]
  gate0=[gate(point) for point in pos]
  active=[]
  for j,(uv,r) in enumerate(gate0):
   if uv.y<1080.+r and -r<uv.x<1920.+r:
    active.append(j)
    last[students[j]]=step*.5
  blade_gap=min(dist(x,h,u) for x in pos for h,u in room)
  live=sum(int(o.scale.z>.003) for o in blades)
  free=min((x-y).length for x,y in itertools.combinations(pos,2))
  projected=min(((x-y).length-r-q for (x,r),(y,q) in itertools.combinations([gate0[j] for j in active],2)),default=None)
  low=min(low,blade_gap)
  nearest=min(nearest,free)
  screen=min(screen,projected) if projected is not None else screen
  table.append([step*.5,len(active),live,round(blade_gap,4),round(free,4),'' if projected is None else round(projected,3)])
 assert len(table)==109 and table[-1][1:3]==[0,1] and len(last)==6
 assert low>.35 and nearest>2.*radii and screen>0.,(low,nearest,screen)
 path=np.array(trajectories,dtype='f8')
 assert path.shape==(144,6,3) and np.max(path[:,:,2])<9.
 data={k:path[:,j,:] for j,k in enumerate(students)}
 if match:
  with np.load(match,allow_pickle=False) as f:
   assert set(f.files)==set(data)
   for k,v in data.items():np.testing.assert_array_equal(f[k],v)
 assert not out.is_symlink()
 out.mkdir(parents=True,exist_ok=True)
 np.savez_compressed(out/'S10float.npz',**data)
 with (out/'Departure.csv').open('w',encoding='utf-8-sig',newline='') as target:
  writer=csv.writer(target)
  writer.writerow('frame,visible_target_circles,blades_over_0.3pct,nearest_handle_tip_segment_m,between_centres_m,between_visible_edges_HD_px'.split(','))
  writer.writerows(table)
 test=dict(blend_sha256=signature,shot='S10',start=90,end=144,step=.5,radius_m=radii,
  last_visible=last,nearest_handle_tip_segment_m=round(low,4),between_centres_m=round(nearest,4),between_visible_edges_HD_px=round(screen,3))
 print(test,flush=True)
 (out/'Departure.json').write_text(json.dumps(test,indent=1)+'\n')
if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('--source',type=Path,default=ROOT/'delivery/Blender/S10.blend')
 p.add_argument('--out',type=Path,default=ROOT/'work/audit/returning')
 p.add_argument('--match',type=Path)
 a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
 measure(a.source.resolve(),a.out,a.match)
 sys.stdout.flush();os._exit(0)
