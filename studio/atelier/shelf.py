"""Add a portrait, bilingual tags and a Blender catalog to a copy of each player.
Blender in background mode, -- 3 15 35 for a subset, no numbers for the company.
Production files are read only. Cold-open each copy before proposing it for use.
"""
from pathlib import Path
import csv, sys, uuid, json, hashlib, os
import bpy
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
D=ROOT/'delivery'
P=D/'Cast/Players'
STAGE=ROOT/'work/shelf/Players'
PNG=ROOT/'work/shelf/proof'
def digest(p):
 with p.open('rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()
groups={
 '01 议事厅 · Council':(1,2,5,6,7,9,11),
 '02 武士与学徒 · Order':(3,4,8,10,12,13,22,24),
 '03 指挥官甲 · Command':(14,15),
 '04 圣殿日常 · Temple':(16,17,18,19,20,21,23),
 '05 访客与地勤 · Visitors':(25,26,35),
 '06 克隆人士兵 · Troopers':(27,28,29,30),
 '07 机器人 · Droids':(31,32,33,34),
}
byid={k:n for n,v in groups.items() for k in v}
def uid(cat):return str(uuid.uuid5(uuid.NAMESPACE_URL,'urn:temple-at-dusk:cast:'+cat[:2]))
def shelf():
 # Blender catalog definition format VERSION 1.
 return 'VERSION 1\n\n'+''.join(f'{uid(n)}:{n}:{n}\n' for n in groups)
def info():
 with (D/'Documentation/Ledger/Players.csv').open(encoding='utf-8-sig',newline='') as h:
  return {int(q['组别']):q for q in csv.DictReader(h)}
def signature():
 d=bpy.data
 # Material and action data, skinning and coordinates must survive the export.
 h=hashlib.sha256()
 def write(*t):h.update(repr(t).encode())
 def watch(n):
  if os.environ.get('SHELF_DEBUG'):print('CHECK',n,h.hexdigest()[:15],flush=True)
 for e in d.objects:write(e.name,e.type,e.parent.name if e.parent else None,tuple(m.type for m in e.modifiers))
 watch(('objects',len(d.objects)))
 for m in d.meshes:
  write(m.name,len(m.vertices),len(m.loops),len(m.polygons))
  v=np.empty(len(m.vertices)*3,'f')
  m.vertices.foreach_get('co',v)
  h.update(v.tobytes())
 watch(('meshes',len(d.meshes)))
 for a in d.armatures:
  for b in a.bones:write(b.name,tuple(b.head_local),tuple(b.tail_local))
 watch(('armatures',len(d.armatures)))
 for act in d.actions:
  write(act.name,tuple(act.frame_range))
  for layer in act.layers:
   for st in layer.strips:
    for bag in st.channelbags:
     for fc in bag.fcurves:
      pts=np.empty(len(fc.keyframe_points)*2,'f')
      fc.keyframe_points.foreach_get('co',pts)
      write(fc.data_path,fc.array_index);h.update(pts.tobytes())
 watch(('actions',len(d.actions)))
 for m in d.materials:write(m.name,len(m.node_tree.nodes) if m.node_tree else 0)
 watch(('materials',len(d.materials)))
 for im in sorted(d.images,key=lambda m:m.name):
  write(im.name,im.colorspace_settings.name,bool(im.packed_file))
  if im.packed_file:h.update(im.packed_file.data)
 write(bpy.context.scene.name,bpy.context.scene.frame_current)
 watch(('images',len(d.images),bpy.context.scene.frame_current,[(m.name,m.users,m.type) for m in d.images]))
 return h.hexdigest()
def getasset(p):
 bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=True,use_scripts=False)
 co,=[c for c in bpy.data.collections if c.asset_data and c.library is None]
 return co
def record(i,player):
 p=ROOT/player['文件']
 assert p.parent==P and p.exists(),p
 src=D/'Cast/Plates'/f'{i:02d}_P.png'
 co=getasset(p)
 # A packed, unused swatch from a previous look is still part of the wardrobe.
 for image in bpy.data.images:
  if image.users==0 and image.packed_file:image.use_fake_user=True
 before=signature()
 name=co.name
 cat=byid[i];who=player['中文'];en=player['编辑名']
 desc=f"{who}  ·  {en}  /  {float(player['标定米']):.2f} m    +Z up, −Y front. See Ledger/Players.csv & Credits.md"
 a=co.asset_data
 a.author='Temple at Dusk  •  see Credits.md'
 a.description=desc
 a.catalog_id=uid(cat)
 for tag in (who,en,cat.split(' · ')[-1],f'{i:02d}'):
  if tag and tag not in a.tags.keys():a.tags.new(tag)
 with bpy.context.temp_override(id=co):
  result=bpy.ops.ed.lib_id_load_custom_preview(filepath=str(src))
  assert 'FINISHED' in result,result
 assert co.preview and co.preview.is_image_custom
 out=STAGE/p.name
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(out),check_existing=False,compress=True,relative_remap=False,copy=True)
 co=getasset(out)
 assert co.name==name and co.asset_data.catalog_id==uid(cat)
 assert co.preview and co.preview.is_image_custom
 assert signature()==before,f'Content changed for {name}'
 # Prove the Blender-generated shelf preview exists in the reopened file.
 w,h=co.preview.image_size
 assert w>32 and h>32,(w,h)
 im=bpy.data.images.new('Proof of embedded ID preview',width=w,height=h,alpha=True)
 im.colorspace_settings.name='sRGB'
 im.pixels[:]=co.preview.image_pixels_float[:]
 im.filepath_raw=str(PNG/f'{i:02d}.png')
 im.file_format='PNG';im.save()
 pref=co.asset_data
 row={'file':str(p.relative_to(ROOT)),'source':digest(p),'saved':digest(out),'model':before,'catalog':cat,'uid':uid(cat),'collection':name,'tags':[x.name for x in pref.tags],'preview':[w,h]}
 print('SHELF',i,cat,who,w,h,before[:12],flush=True)
 return row
if __name__=='__main__':
 STAGE.mkdir(parents=True,exist_ok=True)
 PNG.mkdir(parents=True,exist_ok=True)
 data=info()
 assert set(byid)==set(data)==set(range(1,36))
 ids=[int(x) for x in sys.argv[sys.argv.index('--')+1:]] or list(byid)
 (STAGE/'blender_assets.cats.txt').write_text(shelf(),encoding='utf-8')
 for i in ids:
  row=record(i,data[i])
  (PNG/f'{i:02d}.json').write_text(json.dumps(row,ensure_ascii=False,indent=2)+'\n')
 print('READY',len(ids),flush=True)
