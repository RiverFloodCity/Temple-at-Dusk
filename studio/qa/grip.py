"""Read both training scenes from disk without running embedded scripts.
Measure relative motion of vertices within 19 mm of the training grip at the
start of the drill. Also test opposing hands on every frame. The two files
named S10blade and S11blade contain emitter origins and tips for sound/drive.
"""
import sys,os,csv,argparse
from pathlib import Path
import numpy as np
import bpy as b
from mathutils import Vector
from mathutils.bvhtree import BVHTree
root=Path(__file__).resolve().parents[2]
def test(scene,model,dest):
 b.ops.wm.open_mainfile(filepath=str(model),load_ui=False,use_scripts=False)
 s=b.context.scene
 props={o.name.split(' • ')[0]:o for o in s.objects if 'hilt • machined' in o.name}
 assert len(props)==(6 if scene=='S10' or 'vista' in s.get('Variant','').split('+') else 1)
 hands={(n,k):s.objects[n+' • Hand  /  '+k] for n in props for k in 'LR'}
 lights={n:s.objects[n+' • Teaching blade • luminous plasma'] for n in props if n+' • Teaching blade • luminous plasma' in s.objects}
 assert len(lights)==(6 if scene=='S10' else 1)
 tip={n:Vector((0.,0.,max(v.co.z for v in lamp.data.vertices))) for n,lamp in lights.items()}
 for o in s.objects:
  if o in hands.values():
   for m in o.modifiers:
    if m.type=='SUBSURF':m.levels=m.render_levels
  elif o.type in ('MESH','CURVE','CURVES') and o not in props.values() and o not in lights.values():o.hide_viewport=True
 vertices={};topology={};rows=[];changes=[];intersections=[];track={n:[] for n in lights}
 for f in range(1,s.frame_end+1):
  s.frame_set(f)
  deps=b.context.evaluated_depsgraph_get()
  for n,hilt in props.items():
   if n in lights:
    delta=lights[n].matrix_world@tip[n]
    track[n].append(list(hilt.matrix_world.translation)+list(delta))
   shapes=[]
   for side in 'LR':
    key=(n,side)
    hand=hands[key].evaluated_get(deps)
    mesh=hand.data
    matrix=np.array(hilt.matrix_world.inverted()@hand.matrix_world)
    p=np.empty((len(mesh.vertices),3),np.float32);mesh.vertices.foreach_get('co',p.ravel())
    a=1000*(p@matrix[:3,:3].T+matrix[:3,3])
    r=np.linalg.norm(a[:,:2],axis=1)
    coords=np.c_[a[:,2],r]
    if key not in vertices:
     select=r<19.
     vertices[key]=(select,coords[select])
     index=np.empty((len(mesh.loop_triangles),3),'i')
     mesh.loop_triangles.foreach_get('vertices',index.ravel())
     topology[key]=index
    select,rest=vertices[key]
    drift=np.abs(coords[select]-rest).max(0)
    changes.append(float(drift.max()))
    shapes.append(BVHTree.FromPolygons(a,topology[key],all_triangles=True))
    rows.append([scene,n,side,f,int(select.sum()),round(float(r.min()),5),round(float(drift[0]),5),round(float(drift[1]),5)])
   count=len(shapes[0].overlap(shapes[1]))
   if count:intersections.append((n,f,count))
  if f%24==0:print('Grip',scene,f,flush=True)
 print(scene,len(rows),'worst axial or radial drift mm',max(changes),'opposing hands',len(intersections),intersections[:4],flush=True)
 dest.mkdir(parents=True,exist_ok=True)
 np.savez(dest/(scene+'blade.npz'),**{n:np.array(ps) for n,ps in track.items()})
 if intersections or max(changes)>.04:raise ValueError('Review the contact poses')
 return rows
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--path',type=Path,default=Path('delivery/Blender'))
 p.add_argument('--shots',default='S10,S11');p.add_argument('--tag',default='grip')
 p.add_argument('--publish',action='store_true')
 a=p.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
 dest=root/'work/audit'/a.tag;measure=[]
 for tag in a.shots.split(','):
  assert tag in ('S10','S11')
  measure+=test(tag,root/a.path/(tag+'.blend'),dest)
 file=dest/'Grip.csv'
 if a.publish:
  assert a.path==Path('delivery/Blender') and a.shots=='S10,S11'
  file=root/'delivery/Review/Motion/Grip.csv'
 with file.open('w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp);w.writerow(['shot','actor','side','frame','vertices','radius_min_mm','max_axial_change_mm','max_radial_change_mm']);w.writerows(measure)
 print(file,len(measure),flush=True)
 sys.stdout.flush();os._exit(0)

