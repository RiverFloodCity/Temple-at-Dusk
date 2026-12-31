"""Unit-preserving transfer of the two armour kits. No slicing or nonmanifold remnants.
Read coordinates in the supplier's common Y-up frame, +Z forward."""
from pathlib import Path
import numpy as np, json,hashlib
from collections import Counter
root=Path(__file__).resolve().parents[1]
def assemble(path):
 a=np.fromfile(path,dtype=[('n','<f4',3),('v','<f4',(3,3)),('e','<u2')],offset=84)
 v,f=np.unique(a['v'].reshape(-1,3),axis=0,return_inverse=True)
 f=f.reshape(-1,3)
 import trimesh as tm
 t=tm.Trimesh(v,f,process=False)
 if not t.is_volume:
  t.merge_vertices(digits_vertex=5)
  t.update_faces(t.unique_faces() & t.nondegenerate_faces())
  t.fix_normals()
 t.remove_unreferenced_vertices()
 # Crease-aware point groove along turning edges for the surface wear shader.
 angles=t.face_adjacency_angles
 sharp=t.face_adjacency_edges[angles>np.deg2rad(25)]
 nick=np.zeros(len(t.vertices),np.float32);nick[sharp.ravel()]=1.
 return t,nick
def prepare():
 out=root/'assets/cast/Parts';out.mkdir(exist_ok=True,parents=True)
 log={}
 for i in range(16,48):
  cod=14 if i<=34 else 15
  path=root/f'work/atelier/source/{cod:02d}_{i:03d}.json'
  info=json.loads(path.read_text())
  f=root/'source/Cast/Assets'/info['rel']
  mesh,nick=assemble(f)
  v=mesh.vertices;fc=mesh.faces
  assert np.isfinite(v).all()
  tag='%02d_%s'%(cod,f.stem)
  print(tag,len(v),len(fc),mesh.is_volume,mesh.euler_number,mesh.body_count)
  save=out/(tag+'.npz')
  np.savez_compressed(save,v=v.astype('f'),f=fc.astype('i'),nick=nick)
  log[tag]=dict(file=info['rel'],author=info['author'],license=info['rights'],source=info['origin'],sha256=hashlib.sha256(f.read_bytes()).hexdigest(),solid=bool(mesh.is_volume))
 (out/'source.json').write_text(json.dumps(log,indent=1,ensure_ascii=False))
if __name__=='__main__':prepare()

