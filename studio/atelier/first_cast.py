"""Prepare alternate wardrobe editions with the same head libraries as the film.
Input is a finished body on its original turntable. The shot cameras are separate.
Reopening and rendering in two processes checks the entire saved hierarchy.
"""
from pathlib import Path
import bpy as b
from mathutils import Vector
import numpy as np
import sys,json,hashlib
base=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(base/'studio'))
from atelier import shelf,stage
from cast.study import join
from cast.study.library import sha
from atelier.register import RISE
wardrobe=base/'work'/'fittings'
roles={2:'Oren',3:'Eran',4:'Issa',14:'Oren',15:'Eran',35:'Vela'}
def report(p,doc):
 p.write_text(json.dumps(doc,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
def settle(j,s):
 # Keep the silhouette of the outfit, collar and belt in the catalog picture.
 o,=[c for c in s.objects if c.get('take')=='P']
 d=o.matrix_world.to_3x3()@Vector((0.,0.,1.))
 h=RISE[j]
 span=h*({4:.695,35:.658}.get(j,.649))
 center=Vector((0.,-.047,h*(.771 if j==4 else .745)))
 assert not o.animation_data and not o.parent and not o.constraints and o.data.type=='PERSP'
 scale=o.data.lens/o.data.sensor_width
 o.location=center+d.normalized()*scale*span*min(1.,o['aspect'])
 o.data.dof.focus_distance=(o.location-center).length
def verify(j,p):
 co=shelf.getasset(p)
 assert b.context.scene['Wardrobe number']==j
 actor=b.context.scene.objects[roles[j]+'  •  performance']
 assert actor in list(co.all_objects)
 sub=[o for o in co.all_objects if 'Native mesh SHA256' in o]
 assert sub and count_native(j)==len(sub),(j,len(sub))
 for ob in sub:
  v=np.empty(len(ob.data.vertices)*3,'f')
  ob.data.vertices.foreach_get('co',v)
  assert ob['Native mesh SHA256']==hashlib.sha256(v.tobytes()).hexdigest(),ob.name
 assert all(o.hide_render and o.hide_viewport for o in co.all_objects if o.get('Guide')=='Rest and expression reference')
 assert all(i.packed_file for i in b.data.images if i.source=='FILE' and i.filepath)
 return co
def count_native(j):return {2:5,14:5,3:7,15:7,4:11,35:1}.get(j)
def fit(j):
 src=base/shelf.info()[j]['文件']
 path=wardrobe/'Players'/src.name
 assert not path.exists() and src.is_file()
 co=shelf.getasset(src)
 s=b.context.scene
 assert s['Wardrobe number']==j and s.objects[roles[j]+'  •  performance'] in list(co.all_objects)
 if not s.objects[roles[j]+'  •  performance'].get('Native head'):
  s['Variant']+='+cameo'
  record,=join(s,actors=[roles[j]])
  settle(j,s)
 else:raise ValueError('Already on set')
 b.context.preferences.filepaths.save_version=0
 for im in b.data.images:
  if not im.users and im.packed_file:im.use_fake_user=True
 for o in co.all_objects:
  if o.type=='MESH' and 'Native mesh SHA256' in o:o['Catalog number']=j
 b.ops.wm.save_as_mainfile(filepath=str(path),check_existing=False,compress=True,relative_remap=False,copy=True)
 report(wardrobe/('fit%02d.json'%j),dict(original=sha(src),file=path.name,sha256=sha(path),cast=record))
 reopen=verify(j,path)
 print('DRESSED',j,reopen.name,len(reopen.all_objects),sha(path),flush=True)
def label(j):
 rec=json.loads((wardrobe/('fit%02d.json'%j)).read_bytes())
 src=wardrobe/'Players'/rec['file'];dest=wardrobe/'Shelf'/src.name
 assert not dest.exists()
 assert sha(src)==rec['sha256']
 co=verify(j,src)
 before=shelf.signature()
 with b.context.temp_override(id=co):
  assert 'FINISHED' in b.ops.ed.lib_id_load_custom_preview(filepath=str(wardrobe/'Plates'/('%02d_P.png'%j)))
 assert co.preview and co.preview.is_image_custom
 b.context.preferences.filepaths.save_version=0
 b.ops.wm.save_as_mainfile(filepath=str(dest),check_existing=False,compress=True,relative_remap=False,copy=True)
 co=verify(j,dest)
 w,h=co.preview.image_size
 assert co.preview.is_image_custom and min(w,h)>32
 assert shelf.signature()==before
 assert co.asset_data.catalog_id==shelf.uid(shelf.byid[j])
 result=dict(index=j,signature=before,source=sha(src),saved=sha(dest),preview=[w,h],catalog=shelf.byid[j],collection=co.name,uid=co.asset_data.catalog_id,tags=[t.name for t in co.asset_data.tags])
 report(wardrobe/'Shelf'/('%02d.json'%j),result)
 print('LIVERY',j,co.name,w,h,flush=True)
if __name__=='__main__':
 action,*keys=sys.argv[sys.argv.index('--')+1:]
 for d in ('Players','Plates','Shelf'):(wardrobe/d).mkdir(exist_ok=True,parents=True)
 for n in list(map(int,keys)) or list(roles):
  assert n in roles
  {'fit':fit,'label':label,'test':lambda j:verify(j,wardrobe/'Players'/Path(shelf.info()[j]['文件']).name)}[action](n)

