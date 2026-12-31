"""Keep each supplied head in its own collection. Use a rigid calibration
and the existing performance. Only the neck, clothing contact, eye pivots
and expression keys need to be fitted to a particular body.
"""
from pathlib import Path
import bpy as b, hashlib, json, numpy as np
from mathutils import Matrix,Vector
here=Path(__file__).resolve().parents[3]/'assets/cast/study'
def sha(p):
 with p.open('rb') as fh:return hashlib.file_digest(fh,'sha256').hexdigest()
cast={'Issa':'Soft','Oren':'General','Eran':'Sky','Vela':'Senator'}
size={'Issa':.0006494,'Oren':.905,'Eran':.931,'Vela':.94}
forward={'Issa':.0219,'Oren':.009,'Eran':.005,'Vela':-.0091}
def original(obj,name,s):
 kind=obj.name.partition(' • ')[2]
 if obj.name.startswith(name+' • ') and kind.startswith(('Head /','eyes /','eyelashes /','teeth /','Soft bristles','eyebrows /','Montrals and lekku','Circlet •')):
  return True
 if name=='Vela':return False
 if obj.type in {'CURVES','CURVE'} and obj.parent==s.objects[name+'  •  performance'] and obj.parent_bone=='Head':return True
 return False
def install(s,name,scale=None,advance=None):
 k=cast[name]
 meta=json.loads((here/(k+'.json')).read_bytes())
 file=here/(k+'.blend')
 assert meta['library_sha256']==sha(file)
 actor=s.objects[name+'  •  performance']
 old=[o for o in s.objects if original(o,name,s)]
 eyes=s.objects[name+' • eyes / high-poly']
 linked=[c for c in eyes.users_collection if c not in actor.users_collection]
 print('OMIT',name,[v.name for v in old],flush=True)
 for ob in old:
  ob.hide_render=True;ob.hide_viewport=True
  ob['Guide']='Rest and expression reference'
 assert not actor.get('Native head')
 actor['Native head']=k
 actor['Head source']=meta['source']
 actor['Head reference SHA256']=meta['sha256']
 bone=actor.data.bones['Head']
 b0=bone.matrix_local@Matrix.Translation((0.,bone.length,0.))
 point=actor.data.bones['Gaze.L'].head_local
 uniform=size[name] if scale is None else scale
 delta=forward[name] if advance is None else advance
 aim=Vector((0.,point.y+delta,point.z))
 offset=Vector(meta['reg'][0])
 xform=Matrix.Translation(aim)@Matrix.Scale(uniform,4)@Matrix.Translation(-offset)
 with b.data.libraries.load(str(file),link=False) as (src,dst):
  dst.collections=[meta['collection']]
 coll=dst.collections[0]
 actor.users_collection[0].children.link(coll)
 imported={o['Part']:o for o in coll.objects}
 assert len(imported)==len(meta['parts'])
 for item in meta['parts']:
  o=imported[item['part']]
  v=np.empty(len(o.data.vertices)*3,'f');o.data.vertices.foreach_get('co',v)
  assert item['coords_sha256']==hashlib.sha256(v.tobytes()).hexdigest()
  assert len(o.data.polygons)==item['polygons']
  o['Native mesh SHA256']=item['coords_sha256']
  o['Head source']=meta['source']
  for mat in o.data.materials:
   if not mat or not mat.node_tree:continue
   for node in mat.node_tree.nodes:
    if node.type!='TEX_IMAGE' or not node.image:continue
    im=node.image
    assert im.packed_file and len(im.packed_file.data)>0,im.name
    # Author files include nonportable drive names. Retain the packed
    # bytes so the original UVs and color maps travel with each actor.
    im.filepath_raw=''
    if not im.name.startswith(k+' / '):im.name=k+' / '+im.name
  o.parent=actor;o.parent_type='BONE';o.parent_bone='Head'
  o.matrix_parent_inverse=b0.inverted()
  mat=xform@Matrix(item['matrix']);o.matrix_basis=mat
  if 'eye' in item['name'].lower() and 'lash' not in item['name'].lower():
   for c in linked:
    if c not in o.users_collection:c.objects.link(o)
 b.context.view_layer.update()
 inv=(actor.matrix_world@actor.pose.bones['Head'].matrix@bone.matrix_local.inverted()).inverted()
 check=[]
 for item in meta['parts']:
  o=imported[item['part']]
  mat=inv@o.matrix_world
  pred=xform@Matrix(item['matrix'])
  check.append(max((mat@v.co-pred@v.co).length for v in o.data.vertices[:][::23]))
 assert max(check)<.000095,max(check)
 print('INTACT',k,len(imported),uniform,tuple(aim),max(check),flush=True)
 return imported,dict(actor=name,native=k,source=meta['sha256'],parts=len(imported),unchanged_mesh=True,scale=uniform,advance=delta,offset=list(offset),max_transform_error=max(check))
