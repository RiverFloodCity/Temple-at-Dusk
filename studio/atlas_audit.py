"""Inventory the library from cold Blender files, ignoring any embedded startup scripts.
    blender -b --factory-startup --disable-autoexec -P studio/atlas_audit.py -- Cast
    blender -b --factory-startup --disable-autoexec -P studio/atlas_audit.py -- Blender
"""
from pathlib import Path
from collections import Counter
import os,sys,time,json,math,hashlib
import bpy as b
ROOT=Path(__file__).resolve().parents[1]
CAT=ROOT/'work/audit/atlas'
CAT.mkdir(parents=True,exist_ok=True)
def load(p):
 b.ops.wm.open_mainfile(filepath=str(p),load_ui=False,use_scripts=False)
 d=b.data;s=b.context.scene
 bad=[];maps=[];packed=0
 def check(v,library=None):
  q=Path(b.path.abspath(v,library=library)).resolve()
  if not q.is_file() or not q.is_relative_to(ROOT) or not v.startswith('//'):
   bad.append('Path '+v)
   return str(q)
  return str(q.relative_to(ROOT))
 for im in d.images:
  if im.source=='FILE' and im.filepath:
   if im.packed_file:packed+=1
   else:maps.append(check(im.filepath,im.library))
 for audio in d.sounds:
  if audio.packed_file:packed+=1
  elif audio.filepath:maps.append(check(audio.filepath,audio.library))
 libs=[check(v.filepath,v.parent) for v in d.libraries]
 for family in [d.objects,d.meshes,d.collections,d.images,d.sounds,d.armatures,d.materials]:
  for v in family:
   if v.is_missing:bad.append('Missing '+v.name)
 source=set();slots=[];parts=[]
 for ob in d.objects:
  if ob.get('Adapted from'):source.add(ob.get('Adapted from'))
  if ob.get('Role') or ob.get('Edition') or ob.get('Reference'):
   slots.append({k:ob.get(k) for k in ('Role','Edition','Reference','Wardrobe','Standing metres') if k in ob})
  if ob.type=='MESH' and ob.data.get('Credit'):parts.append([ob.data.name,ob.data.get('Credit')])
 co=[c.name for c in d.collections if c.asset_data]
 cast={str(c.get('Source number')):c.name for c in d.collections if c.get('Source number')}
 if not s.camera:bad.append('No camera')
 if s.render.fps!=24 or s.render.fps_base!=1.:bad.append('Frame rate')
 for f in [s.frame_start,(s.frame_end+s.frame_start)//2,s.frame_end]:
  s.frame_set(f)
  for ob in [s.camera]+[o for o in d.objects if o.type=='ARMATURE']:
   if not all(math.isfinite(x) for row in ob.matrix_world for x in row):bad.append('nonfinite '+ob.name)
 if p.parent.name=='Fleet':
  if len(co)!=8:bad.append('Flight deck assets')
  if libs or maps:bad.append('External flight deck dependencies')
  for c in d.collections:
   if not c.asset_data:continue
   if not c.preview or not c.preview.is_image_custom or c.preview.image_size[0]<64:bad.append('Asset preview '+c.name)
   if c.asset_data.catalog_id=='00000000-0000-0000-0000-000000000000':bad.append('Missing catalog')
 if p.parent.name=='Players':
  if len(co)!=1:bad.append('Asset marks')
  if s.get('Wardrobe number')!=int(p.name[:2]):bad.append('Edition')
  if maps:bad.append('Images not packed')
 lenses={o.get('take'):[o.get('keyframe'),o.get('angle'),o.get('aspect')] for o in s.objects if o.type=='CAMERA' and o.get('take')}
 with p.open('rb') as file:sign=hashlib.file_digest(file,'sha256').hexdigest()
 report=dict(file=str(p.relative_to(ROOT)),sha256=sign,bytes=p.stat().st_size,ver=list(d.version),scene=s.name,variant=s.get('Variant',''),objects=len(d.objects),faces=sum(len(m.polygons) for m in d.meshes),bones={arm.name:len(arm.bones) for arm in d.armatures},shapes=len(d.shape_keys),actions=len(d.actions),materials=len(d.materials),ext=sorted(set(maps)),packed=packed,libraries=libs,assets=co,casting=cast,roles=slots,adapts=sorted(source),credits=parts,photos=lenses,frames=s.frame_end-s.frame_start+1,errors=bad)
 if s.camera:
  camera=s.camera.data
  ad=camera.animation_data
  values=[camera.lens]
  if ad and ad.action and ad.action_slot and ad.action.layers:
   for strip in ad.action.layers[0].strips:
    bag=strip.channelbag(ad.action_slot)
    if bag:
     for curve in bag.fcurves:
      if curve.data_path=='lens':values=[curve.evaluate(f) for f in range(s.frame_start,s.frame_end+1)]
  report['optics']={'camera':s.camera.name,'range':[round(min(values),3),round(max(values),3)],'back':round(camera.sensor_width,3),'aperture':round(camera.dof.aperture_fstop,3) if camera.dof.use_dof else None,'fps':s.render.fps}
 shelf=CAT/'Before' if p.parent.name=='Before' else CAT
 shelf.mkdir(exist_ok=True)
 (shelf/(p.stem+'.json')).write_text(json.dumps(report,indent=1,ensure_ascii=False)+'\n')
 print('CATALOG',p.stem,len(maps),packed,len(d.objects),len(libs),bad,flush=True)
 return len(bad)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
 files=[]
 for key in args or [k for k in ('Cast','Blender','Before','Fleet') if (ROOT/'delivery'/k).is_dir()]:
  p=ROOT/'delivery'/key
  files+=sorted(p.rglob('*.blend')) if p.is_dir() else [p]
 issues=sum(load(p) for p in files)
 print('Checked',len(files),'files. Errors',issues,flush=True)
 sys.stdout.flush();os._exit(1 if issues else 0)
