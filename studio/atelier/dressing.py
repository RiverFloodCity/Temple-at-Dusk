"""Create two editable wardrobe studies from the selected photographs.

Each file contains three scenes. The shared set, lights and two posed
armatures are live in all of them. There is a separate camera and film
format in each scene. The backdrop is held at the photographed instant.
Run with the factory startup in Blender, from the root of the package.
    -P studio/atelier/dressing.py -- arrival work/closet
    -P studio/atelier/dressing.py -- lesson work/closet
"""
import sys,os,argparse,json,hashlib,shutil
from pathlib import Path
import bpy as b
import numpy as np
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'studio'))
from atelier import tableau as T

titles={'lesson':('下课后的那句话','绝地学徒','辛·德拉利格'),
        'arrival':('问路','绝地领事','朝圣者')}
book=root/'delivery/Documentation/Ledger/Companion'

def sha(p):
 with p.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()

def close(a,b):
 return np.testing.assert_allclose(np.asarray(a),np.asarray(b),atol=.00003,rtol=.000002)

def plates(room):
 sh,f,players=T.LOCATIONS[room]
 keys=[room.title(),*map(str,players)]
 photos=[json.loads((book/(k+'.json')).read_bytes()) for k in keys]
 for k,d in zip(keys,photos):
  assert d['shot']==sh and d['stage_frame']==f and d['pair']==room.title()
  assert d['light']=='bounce' and not d['feature'] and set(map(int,d['wardrobe']))==set(players)
  assert d['sha256']==sha(root/'delivery/Cast/Companion'/(k+'.png'))
  assert d['wardrobe']==photos[0]['wardrobe']
 return photos

def remove_cast(s):
 # Relink only the new actors. Purge the hidden principals from the copy
 # so they cannot reappear in a viewport or in an appended collection.
 old=[co for co in b.data.collections if co.name.startswith('Cast   /   ')]
 drop={v for co in old for v in co.all_objects}
 # An empty receiver collection in Cycles would light the entire set.
 # Keep its link on an inert camera object. Retire the original performers
 # without changing either the effective illumination or the light tree.
 hold=False
 for v in s.objects:
  if v.type!='LIGHT':continue
  into=v.light_linking.receiver_collection
  if into and len(into.all_objects) and all(j in drop for j in into.all_objects):
   if s.camera.name not in into.objects:into.objects.link(s.camera)
   hold=True
 if hold:
  s.camera.hide_set(True)
  s.camera['Retired']='Receives isolated lights. Not used for photography.'
 for v in s.objects:
  if (v.type=='CAMERA' and not (hold and v==s.camera)) or v.name.startswith(('Practice float','Movement  /  lesson','Floating study')):
   drop.add(v)
 if drop:b.data.batch_remove(ids=list(drop))
 if old:b.data.batch_remove(ids=old)
 for m in list(s.timeline_markers):s.timeline_markers.remove(m)
 print('Cleared original cast and cameras',len(drop),flush=True)

def setup(room):
 data=plates(room)
 sh,f,players=T.LOCATIONS[room]
 case=titles[room]
 original=root/'delivery/Blender'/(sh+'.blend')
 ident=sha(original)
 record=json.loads((book.parent/'CompanionStages.json').read_bytes())[room.title()]
 # This reconstruction uses the final room and its current digest. The
 # earlier photograph was made before the new feature camera was added.
 assert record['room']==sh and ident==record['feature']
 assert all(p['location_sha256']==record['photographed_from'] for p in data)
 b.ops.wm.open_mainfile(filepath=str(original),load_ui=False,use_scripts=False)
 s=b.context.scene
 remove_cast(s)
 s.frame_start=f;s.frame_end=f;s.frame_set(f)
 s.use_preview_range=False
 people,notes=T.act(s,players,f)
 for key,d in notes.items():
  rec=data[0]['wardrobe'][str(key)]
  assert d['costume']==rec['costume'] and d['actor']==rec['actor']
  for prop in ['eye','aim','gaze']:close(d[prop],rec[prop])
 T.lights(s,room,'bounce')
 s['Wardrobe study']=room.title()
 s['Backdrop']=sh
 s['Backdrop SHA256']=ident
 s['Feature shot']=False
 s['Cast IDs']=players
 s['场景切换']='三个机位共用人物、姿势与灯光。时间线固定于试装时刻。'
 r=s.render
 r.use_border=r.use_motion_blur=False
 r.resolution_percentage=100;r.pixel_aspect_x=r.pixel_aspect_y=1.
 r.image_settings.file_format='OPEN_EXR';r.image_settings.color_mode='RGB'
 r.image_settings.color_depth='16';r.image_settings.exr_codec='PIZ'
 s.cycles.device='CPU';s.cycles.denoising_use_gpu=False;s.cycles.use_denoising=True
 s.cycles.samples=data[0]['samples'];s.cycles.use_adaptive_sampling=True
 s.cycles.adaptive_min_samples=max(4,round(s.cycles.samples*.132));s.cycles.adaptive_threshold=.01
 optics=T.views(room)
 cameras=[]
 for p,title in zip(data,case):
  key=p['id'];lens=p['lens']
  take=T.compose(s,people,key,optics[key],lens['gate'][0])
  for prop in ('seat','aim','focus','gate','aperture','lens'):close(take[prop],lens[prop])
  cam=s.camera
  cam.name='Camera  /  '+title;cam.data.name=cam.name
  cam['Study']=key
  cam['Lens chart']=json.dumps(lens,ensure_ascii=False)
  cameras.append(cam)
 # Blender stores resolution per scene. Shallow scene copies share the
 # same actors, stage and optical equipment, with independent gates.
 scenes=[s,s.copy(),s.copy()]
 for j,(v,p,cam,title) in enumerate(zip(scenes,data,cameras,case),1):
  # Background copies have no window user until switched to in the UI.
  v.use_fake_user=True
  v.name=f'{j:02d}   /   '+title
  v.camera=cam
  v.render.resolution_x,v.render.resolution_y=p['lens']['gate']
  v.render.filepath='//../../Frames/'+room.title()+'_'+p['id']+'_####'
  v['Photograph']=p['id']
  v['Print gain EV']=p['trim']
  v.frame_set(f)
  for actor in people.values():assert v.objects[actor.name]==actor
  print(v.name,cam.name,v.render.resolution_x,v.render.resolution_y,flush=True)
 for scr in b.data.screens:
  for area in scr.areas:
   if area.type=='VIEW_3D':
    view=area.spaces.active
    view.use_local_camera=False
    view.camera=s.camera;view.overlay.show_overlays=False
    view.region_3d.view_perspective='CAMERA'
    view.region_3d.view_camera_zoom=5
 b.context.view_layer.update()
 return scenes

def build(room,folder):
 dst=folder.resolve()
 if not dst.is_relative_to(root/'work'):raise ValueError('Choose a directory under work')
 if shutil.disk_usage(root).free<45<<30:raise OSError('Disk reserve')
 dst.mkdir(exist_ok=True,parents=True)
 out=dst/(room.title()+'_Studies.blend')
 if out.exists():raise FileExistsError(out)
 scenes=setup(room)
 assert b.context.scene==scenes[0]
 b.context.preferences.filepaths.save_version=0
 # Existing plate textures are relative to the source file. A new actor
 # can introduce an absolute path. Resolve both forms before relocating.
 assert not b.data.libraries
 for stream in [*b.data.images,*b.data.sounds]:
  if not stream.filepath or stream.packed_file:continue
  if isinstance(stream,b.types.Image) and stream.source!='FILE':continue
  where=Path(b.path.abspath(stream.filepath)).resolve()
  assert where.is_file() and where.is_relative_to(root),str(where)
  stream.filepath=b.path.relpath(str(where),start=str(dst))
 for v in scenes:
  field=root/'Frames'/(room.title()+'_'+v['Photograph']+'_####')
  v.render.filepath=b.path.relpath(str(field),start=str(dst))
 b.ops.wm.save_as_mainfile(filepath=str(out),compress=True,relative_remap=False)
 print('Study',out,sha(out),flush=True)
 return out

if __name__=='__main__':
 q=argparse.ArgumentParser(description=__doc__)
 q.add_argument('room',choices=titles)
 q.add_argument('folder',type=Path)
 a=q.parse_args(sys.argv[sys.argv.index('--')+1:])
 build(a.room,a.folder)
 sys.stdout.flush();sys.stderr.flush();os._exit(0)

