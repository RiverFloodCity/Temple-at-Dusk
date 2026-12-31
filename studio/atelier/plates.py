"""Manufacturing pass. Use bpy after prep/armour.py.
Retain the crisp outer rim. Remesh the open neck section at fitting time."""
import os,sys,json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from lib.craft import *
path=AS/'cast/Parts'
def convert(n,target):
 src=np.load(path/(n+'.npz'))
 o=mesh(n,src['v'].tolist(),src['f'].tolist())
 if len(src['f'])>target:
  m=o.modifiers.new('Reduce ornamental STL','DECIMATE')
  m.ratio=target/len(src['f'])
  m.use_collapse_triangulate=True
  v=b.context.evaluated_depsgraph_get()
  data=b.data.meshes.new_from_object(o.evaluated_get(v))
 else:data=o.data
 import bmesh
 bm=bmesh.new()
 bm.from_mesh(data)
 bm.normal_update();bm.verts.ensure_lookup_table();bm.edges.ensure_lookup_table()
 faces=np.asarray([tuple(v.index for v in f.verts) for f in bm.faces],'i')
 v=np.asarray([tuple(p.co) for p in bm.verts],'f')
 nick=np.zeros(len(v),'f')
 edges=np.array([(e.verts[0].index,e.verts[1].index) for e in bm.edges if e.calc_face_angle(.0)>rad(34.)],'i')
 if len(edges):nick[edges.ravel()]=1.
 print(n,len(src['f']),len(faces),len(edges),sum(1 for e in bm.edges if not e.is_manifold),flush=True)
 np.savez_compressed(path/(n+'_camera.npz'),v=v,f=faces,nick=nick,pins=edges)
 bm.free();db.objects.remove(o,do_unlink=True)
def run():
 b.ops.wm.read_factory_settings(use_empty=True)
 for src in sorted(path.glob('*.npz')):
  if not src.name.startswith(('14_','15_')) or '_camera' in src.stem or 'Collar' in src.stem:continue
  convert(src.stem,16480 if 'Shin' in src.stem else 10164 if 'Gauntlet' in src.stem else 12780)
if __name__=='__main__':run();sys.stdout.flush();os._exit(0)

