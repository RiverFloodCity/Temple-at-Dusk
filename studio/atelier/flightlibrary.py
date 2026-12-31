"""Make the portable, seven-collection subset needed by --rebuild.
Open this script with factory startup and auto-execution off, never the library.
No in-place edits to the supplied .blend. Collection order matters to the refit.
"""
from pathlib import Path
import os,bpy,sys,json
root=Path(__file__).resolve().parents[2]
original=root/'source/Temple_Ships/Temple_Fleet.blend'
portable=root/'assets/ships/North.blend'
keys=['01_LAAT-i','02_Delta-7B','03_Delta-7','05_Nu_Shuttle','06B_T-6_Horizontal','06_T-6_Vertical','07_Eta_Shuttle']
def pull(path):
 bpy.ops.wm.read_factory_settings(use_empty=True)
 with bpy.data.libraries.load(str(path),link=False) as (src,dst):
  assert not (set(keys)-set(src.collections))
  dst.collections=keys[:]
 out=dst.collections
 for co in out:bpy.context.scene.collection.children.link(co)
 bpy.context.view_layer.update()
 print("Library references",[(x.name,x.users) for x in bpy.data.libraries],list(bpy.data.texts),flush=True)
 assert len(bpy.data.texts)==0 and all(ob.library is None and (ob.data is None or not ob.data.library) for co in out for ob in co.all_objects)
 for im in bpy.data.images:
  if im.source=='FILE' and not im.packed_file:raise ValueError(im.filepath)
 # A newly linked set has to keep its order, mesh data, inherited object
 # transforms, instance offsets, and painted split material assignments.
 def data(o):
  me=o.data
  return [o.name,tuple(tuple(t) for t in o.matrix_world),None if o.type!='MESH' else (len(me.vertices),len(me.polygons),[m.name for m in me.materials if m])]
 return out,[(co.name,tuple(co.instance_offset),[data(o) for o in co.all_objects]) for co in out]
portable.parent.mkdir(exist_ok=True,parents=True)
part=portable.with_name('.north_in_progress.blend')
selected,base=pull(original)
bpy.data.libraries.write(str(part),set(selected),path_remap='RELATIVE_ALL',fake_user=True,compress=True)
actual,seen=pull(part)
assert seen==base
with bpy.data.libraries.load(str(part)) as (src,dst):
 assert not src.texts and set(src.collections)==set(keys)
part.replace(portable)
print(portable.stat().st_size,'bytes',len(base),'collections',sum(len(row[-1]) for row in base),'objects')
sys.stdout.flush();os._exit(0)
