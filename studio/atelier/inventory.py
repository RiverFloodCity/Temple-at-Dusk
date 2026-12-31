"""Blender-only examination of the user-supplied library, one clean scene per file.
No source data changes. Never open or execute scripts embedded in models.
"""
import sys,os,json,time,traceback,hashlib,math
from pathlib import Path
import bpy as b,numpy as np
from mathutils import Matrix,Vector
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'studio'))
from lib.craft import *
from lib.masonry import mat,world_fill,panel
OLD=ROOT/'source/Cast/Assets'
INDEX=json.loads((OLD/'manifest.json').read_text())
ITEMS=[(r['number'],j,h,item) for r in INDEX for j,h in enumerate(r['assets'],1) for item in h['files']]
SENATE=OLD.parent/'Senator/35_Padme_Amidala'
if (SENATE/'manifest.json').exists():
 extra=json.loads((SENATE/'manifest.json').read_text())
 ITEMS.append((35,1,dict(extra,title='Padmé Head 2',license='CC-BY-4.0'),dict(path=extra['model'],sha256=extra['sha256'],triangles=extra['check']['tris'],armatures=extra['check']['armatures'])))
def locate(n,path):
 return (SENATE if n==35 else OLD)/path
DIR=ROOT/'work/atelier/source'
DIR.mkdir(exist_ok=True,parents=True)
def load_source(file):
 ext=file.suffix.lower()
 p=str(file.resolve())
 assert any(Path(p).is_relative_to(root) for root in (OLD,SENATE))
 if ext=='.glb':b.ops.import_scene.gltf(filepath=p,import_pack_images=True)
 elif ext=='.obj':b.ops.wm.obj_import(filepath=p,forward_axis='NEGATIVE_Z',up_axis='Y',validate_meshes=True)
 elif ext=='.stl':b.ops.wm.stl_import(filepath=p,use_mesh_validate=True,use_facet_normal=False)
 else:raise ValueError(p)
 b.context.view_layer.update()
def verts(o,world=True):
 v=np.empty((len(o.data.vertices),3),dtype='f')
 o.data.vertices.foreach_get('co',v.ravel())
 if not world:return v
 mat=o.matrix_world
 return v@np.array(mat.to_3x3(),'f').T+np.array(mat.translation,'f')
def stats(ob,dg):
 dep=ob.evaluated_get(dg);v=verts(dep)
 m=ob.data
 indices=np.empty(len(m.loops),'i');m.loops.foreach_get('edge_index',indices)
 hits=np.bincount(indices,minlength=len(m.edges))
 def geom(v):return [v.min(0).tolist(),v.max(0).tolist()]
 nv=len(m.vertices)
 areas=np.empty(len(m.polygons),'f');m.polygons.foreach_get('area',areas)
 norm=np.empty(nv*3,'f');m.vertices.foreach_get('normal',norm)
 valid=float((norm.reshape(-1,3)**2).sum(1).mean()) if nv else 0
 info=dict(name=ob.name,triangles=len(m.loop_triangles),vertices=nv,faces=len(areas),
         open_edges=int((hits==1).sum()),loose_edges=int((hits==0).sum()),multi=int((hits>2).sum()),
         zero=int((areas<=1.e-16).sum()),normal_sq=valid,flipped_basis=ob.matrix_world.to_3x3().determinant()<0,
         scale=list(ob.scale),uv=[l.name for l in m.uv_layers],maps=[s.material.name if s.material else '' for s in ob.material_slots],
         bbox=geom(v),rest=geom(verts(ob)),has_weights=len(ob.vertex_groups)>0,modifiers=[s.type for s in ob.modifiers])
 if ob.vertex_groups:
  weights=np.asarray([(sum(g.weight for g in vert.groups),len(vert.groups)) for vert in m.vertices])
  info['weights']=dict(zero=int((weights[:,0]<.0001).sum()),partial=int((abs(weights[:,0]-1)>.03).sum()),peak=int(weights[:,1].max()),groups=len(ob.vertex_groups))
 if m.shape_keys:info['shapes']=list(m.shape_keys.key_blocks.keys())[:160]
 return v,info

def index(idx):
 number,j,h,a=ITEMS[idx-1]
 path=locate(number,a['path'])
 assert hashlib.sha256(path.read_bytes()).hexdigest()==a['sha256']
 stem='%02d_%03d'%(number,idx)
 res=dict(idx=idx,id=number,rel=a['path'],author=h['author'],origin=h['source'],rights=h['license'],title=h['title'])
 b.ops.wm.read_factory_settings(use_empty=True)
 t0=time.monotonic()
 load_source(path)
 s=sc();s.frame_set(1)
 custom={bone.custom_shape for o in s.objects if o.type=='ARMATURE' for bone in o.pose.bones if bone.custom_shape}
 meshes=[o for o in s.objects if o.type=='MESH' and len(o.data.vertices) and o not in custom]
 skel=[o for o in s.objects if o.type=='ARMATURE']
 res['rigs']=[dict(name=o.name,count=len(o.data.bones),keys=[q.name for q in o.data.bones],matrix=[list(v) for v in o.matrix_world]) for o in skel]
 res['actions']=[(a.name,list(a.frame_range)) for a in db.actions]
 res['images']=[dict(name=o.name,resolution=list(o.size),type=o.file_format,dimensions=o.channels,packed=bool(o.packed_file),depth=o.depth) for o in db.images if o.source=='FILE']
 res['materials']=[dict(name=m.name,base=list(m.diffuse_color),nodes=[i.type for i in m.node_tree.nodes] if m.node_tree else []) for m in db.materials]
 dep=b.context.evaluated_depsgraph_get()
 blocks=[stats(o,dep) for o in meshes]
 res['objects']=[x[1] for x in blocks]
 p=np.concatenate([x[0] for x in blocks])
 assert np.isfinite(p).all()
 lo=p.min(0);hi=p.max(0);span=hi-lo
 res.update(lo=lo.tolist(),hi=hi.tolist(),span=span.tolist(),verts=len(p),tri=sum(x['triangles'] for x in res['objects']))
 res['advertised']={k:v for k,v in a.items() if k in ('triangles','dimensions','armatures','embedded_images')}
 if skel:
  # Compare mesh envelopes at rest and through the supplied pose, then an explicit joint test.
  sample=[]
  for o in skel:o.data.pose_position='REST'
  b.context.view_layer.update()
  P=np.concatenate([verts(o.evaluated_get(dep)) for o in meshes])
  sample.append(['rest',np.ptp(P,axis=0).tolist()])
  for o in skel:o.data.pose_position='POSE'
  f1=max([10]+[int(a.frame_range[1]) for a in db.actions])
  for f in sorted(set([1,f1//3,f1*2//3,f1])):
   s.frame_set(f);v=np.concatenate([verts(o.evaluated_get(dep)) for o in meshes])
   sample.append([f,np.ptp(v,axis=0).tolist(),float(np.linalg.norm(v-P,axis=-1).max())])
  s.frame_set(1)
  bones=[x for o in skel for x in o.pose.bones if any(k in x.name.lower() for k in ('forearm','lowerarm','elbow','hand','neck','arm','spine'))]
  if bones:
   item=bones[0];M=item.matrix_basis.copy()
   item.matrix_basis=M@Matrix.Rotation(.348,4,'Z');b.context.view_layer.update()
   u=np.concatenate([verts(o.evaluated_get(dep)) for o in meshes])
   d=np.linalg.norm(u-p,axis=-1)
   sample.append(['flex',item.name,int((d>np.max(span)*.001).sum()),len(p),float(np.max(d))])
   item.matrix_basis=M;b.context.view_layer.update()
  res['articulation']=sample
 (DIR/(stem+'.json')).write_text(json.dumps(res,ensure_ascii=False,indent=1))
 print('SCAN',stem,res['tri'],len(meshes),len(res['rigs']),span.round(4),flush=True)
 # Render the actual stored geometry and materials. The same inspection grey is used on bare parts.
 for o in s.objects:
  if o.type in ('LIGHT','CAMERA'):o.hide_render=True
 co=collection('Examination')
 grey=mat('Uncoated alloy','#b6bdc1',.456,.091)
 for o in meshes:
  if not o.material_slots:o.data.materials.append(grey)
  for m in o.material_slots:
   if not m.material:m.material=grey
 world_fill('#a9b2ca',.596)
 centre=Vector(.5*(lo+hi));D=float(max(span));assert D>0
 dim=1 if path.suffix.lower()!='.glb' else 1.15
 for name,at,scal,col,power in [('Softbox',(-1.3,-1.45,1.55),1.32,'#ffe5cf',118.),('Fill',(1.23,-.62,.23),1.47,'#b2d8ff',37.),('Return',(.286,1.1,.94),.91,'#ffd697',159.)]:
  v=panel(co,name,centre+Vector(at)*D,centre,D*scal,D*scal,power*D*D,col,138)
 s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=8 if path.suffix.lower()=='.glb' else 5
 s.cycles.max_bounces=3;s.cycles.diffuse_bounces=1;s.cycles.glossy_bounces=2
 s.cycles.use_denoising=True;s.cycles.denoising_use_gpu=False;s.cycles.denoiser='OPENIMAGEDENOISE'
 s.render.resolution_percentage=100;s.render.film_transparent=False
 s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB'
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 big=(path.suffix.lower()=='.glb' or number in (6,7,21,28) and idx>0 and res['tri']>50000)
 W,H=(480,556) if big else (316,316)
 s.render.resolution_x=W;s.render.resolution_y=H
 v=cam('View',(0,-2,1),(0,0,0),50,co,clip=(D*.008,D*12))
 v.data.type='ORTHO';s.camera=v
 for suffix,angle in [('a',(.49,-1.,.183 if big else .46)),('b',(-.74,.716,.116 if big else .858))]:
  aim=Vector(angle).normalized();q=(-aim).to_track_quat('-Z','Y')
  v.rotation_euler=q.to_euler()
  r=np.asarray(q.to_matrix(),'f');view=p@r
  lower=view.min(0);upper=view.max(0)
  v.location=Vector(.5*(upper+lower)@r.T)+aim*D*3.
  e=upper-lower;v.data.ortho_scale=1.132*max(e[0]*H/W,e[1])
  s.render.filepath=str(DIR/(stem+suffix+'.png'))
  b.ops.render.render(write_still=True)
 print('PROOF',idx,round(time.monotonic()-t0,2),flush=True)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 selected=list(range(1,len(ITEMS)+1)) if not args else [int(n) for n in args]
 for idx in selected:
  number=ITEMS[idx-1][0];name=DIR/('%02d_%03db.png'%(number,idx))
  if name.exists() and os.environ.get("RESHOOT")!="yes":continue
  try:index(idx)
  except Exception:
   print('ERROR in source',idx,flush=True);traceback.print_exc()
   sys.stderr.flush()
 sys.stdout.flush();os._exit(0)
