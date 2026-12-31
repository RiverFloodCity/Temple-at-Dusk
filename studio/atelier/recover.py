"""Extract rest surfaces, loop UVs, joint influences and colour maps from the
supplied GLBs. Keep author and licence with every editable intermediate.
Use only in a clean Blender instance, not in the active scene.
"""
from pathlib import Path
import sys,os,json,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from atelier.inventory import *
def restore(i):
 nr,j,h,item=ITEMS[i-1]
 p=locate(nr,item['path'])
 assert hashlib.sha256(p.read_bytes()).hexdigest()==item['sha256']
 note=dict(index=i,number=nr,origin=h['source'],license=h['license'],author=h['author'],path=item['path'],sha256=item['sha256'])
 root=ROOT/'work/atelier/recovered'/('%03d'%i)
 root.mkdir(parents=True,exist_ok=True)
 b.ops.wm.read_factory_settings(use_empty=True)
 load_source(p)
 s=sc()
 for o in s.objects:
  if o.type=='ARMATURE':o.data.pose_position='REST'
 b.context.view_layer.update()
 dg=b.context.evaluated_depsgraph_get()
 ims={}
 for im in db.images:
  if not im.packed_file:continue
  header=im.packed_file.data[:4]
  ext='png' if header.startswith(b'\x89PNG') else 'jpg' if header.startswith(b'\xff\xd8') else 'webp' if header.startswith(b'RIFF') else 'bin'
  new='texture%02d.%s'%(len(ims),ext)
  ims[im.name]=new
  (root/new).write_bytes(im.packed_file.data)
 mats={}
 for m in db.materials:
  maps=[]
  for a in m.node_tree.nodes if m.node_tree else []:
   if a.type=='TEX_IMAGE':
    maps.append([ims.get(a.image.name),a.image.colorspace_settings.name,[(o.to_node.type,o.to_socket.name) for s0 in a.outputs for o in s0.links]])
  mats[m.name]=maps
 rec={}
 note.update(materials=mats,members=[],joints={})
 for o in s.objects:
  if o.type=='ARMATURE':
   for q in o.data.bones:
    note['joints'][q.name]=[list(o.matrix_world@q.head_local),list(o.matrix_world@q.tail_local)]
  if o.type!='MESH' or not o.data.polygons:continue
  ob=o.evaluated_get(dg)
  m=ob.data
  k=len(note['members']);tag='%02d'%k
  xyz=verts(ob)
  f=np.empty((len(m.loop_triangles),3),'i')
  m.loop_triangles.foreach_get('vertices',f.ravel())
  mat=np.empty(len(f),'i')
  m.loop_triangles.foreach_get('material_index',mat)
  rec[tag+'p']=xyz;rec[tag+'f']=f;rec[tag+'m']=mat
  if m.uv_layers:
   loops=np.empty_like(f);m.loop_triangles.foreach_get('loops',loops.ravel())
   uv=np.empty((len(m.loops),2),'f')
   m.uv_layers.active.data.foreach_get('uv',uv.ravel())
   rec[tag+'u']=uv[loops]
  if o.vertex_groups and len(xyz)==len(o.data.vertices):
   sp=[(j,g.group,g.weight) for j,v in enumerate(o.data.vertices) for g in v.groups if g.weight>1e-6]
   rec[tag+'w']=np.asarray(sp,'f')
  note['members'].append(dict(tag=tag,obj=o.name,count=len(f),groups=[g.name for g in o.vertex_groups],mats=[m.name for m in o.data.materials]))
  print(tag,o.name,len(f),xyz.min(0).round(4),xyz.max(0).round(4),flush=True)
 rec['credits']=np.array(json.dumps(note,ensure_ascii=False))
 np.savez_compressed(root/'skin.npz',**rec)
 (root/'manifest.json').write_text(json.dumps(note,ensure_ascii=False,indent=2))
 print(i,nr,len(ims),len(rec),'saved',flush=True)
if __name__=='__main__':
 for i in sys.argv[-1].split(','):restore(int(i))
 sys.stdout.flush();os._exit(0)
