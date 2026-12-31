"""Start Blender in factory mode. Writes real frames, holds no network permissions or secrets."""
import sys, os, importlib, argparse, logging, csv, time, fcntl, shutil, subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
from lib.craft import *
def options():
 a=argparse.ArgumentParser()
 a.add_argument('shot')
 a.add_argument('-v','--variant',default='main')
 a.add_argument('-f','--frames',default='mid')
 a.add_argument('-w','--width',type=int,default=960)
 a.add_argument('-s','--samples',type=int,default=10)
 a.add_argument('-o','--out',default='work/preview')
 a.add_argument('--tag',default='')
 a.add_argument('--save',action='store_true')
 a.add_argument('--load',action='store_true')
 a.add_argument('--batch',action='store_true')
 a.add_argument('--quiet',action='store_true')
 a.add_argument('--cpu',action='store_true')
 a.add_argument('--no-blur',action='store_true')
 a.add_argument('--denoise',default='oidn')
 a.add_argument('--format',default='png')
 a.add_argument('--camera',default='')
 a.add_argument('--album',help='JSON still list for gallery.py. One set per invocation.')
 a.add_argument('--noise-target',type=float,help='Refine sampling for a study under haze. Zero uses the full sample count')
 a.add_argument('--minimum',type=int,help='Minimum Cycles camera samples before adaptive termination')
 a.add_argument('--vacant',action='store_true',help='Hide the live cast only for this render')
 a.add_argument('--ev',type=float,default=0)
 a.add_argument('--crop',type=int,nargs=4,metavar=('X','Y','W','H'),help='Native pixel rectangle measured from the top left, with no scale change')
 a.add_argument('--regions',type=Path,help='JSON exposure list keyed by frame. Rectangles in native top-left pixels, at the same focal length and gate.')
 a.add_argument('--blend',default='')
 config=a.parse_args(sys.argv[sys.argv.index('--')+1:])
 if 'undefined' in config.variant or set(config.variant.split('+')) & {'','NaN','None','null'}:
  a.error('An explicit variant is missing. Check the version list.')
 return config
modules={'exterior':(1,2,22),'entrance':(3,4),'atrium':(5,6),'archive':(7,8,9),'practice':(10,11),'garden':(12,13),'cell':(14,),'council':(15,16,17,18),'terrace':(19,20,21),'lantern':(23,),'apron':(24,),'understory':(25,),'invitation':(26,)}
def free_card():
 cmd=['nvidia-smi','--query-compute-apps=pid,process_name,used_memory','--format=csv,noheader,nounits']
 res=subprocess.run(cmd,check=True,text=True,capture_output=True)
 media=0
 my_device=False
 for line in res.stdout.splitlines():
  if not line.strip():continue
  pid,name,mem=map(str.strip,line.split(',',2))
  if pid==str(os.getpid()):
   my_device=True
   continue
  if name=='/usr/bin/sunshine' and int(mem)<1200:continue
  if name=='/usr/bin/totem':
   media+=int(mem)
   continue
  return False
 # A small video using the NVDEC block on the desktop is distinct from
 # a compute job. Stop before every frame for any other CUDA application.
 metric=['nvidia-smi','--query-gpu=memory.used,utilization.gpu,utilization.decoder','--format=csv,noheader,nounits','-i','0']
 mem,load,decode=map(lambda x:x.strip(),subprocess.check_output(metric,text=True).split(','))
 if media and (media>1550 or not decode.isdigit() or int(decode)>6 or (not my_device and (not load.isdigit() or int(load)>22))):return False
 return int(mem)<(20300 if my_device else 4300)
def guard(folder,a):
 if shutil.disk_usage(folder).free<(45<<30):raise RuntimeError("Disk reserve: 45 GiB")
 if a.cpu:return
 if a.batch and (ROOT/'work/render'/('.hold-'+a.shot)).is_file():
  print('Held at previous frame for a revision to '+a.shot,flush=True)
  sys.stdout.flush();os._exit(75)
 if not free_card():
  print('Yielding to another GPU compute task. Checkpoint at last completed frame.',flush=True)
  if not a.batch:raise RuntimeError('card occupied')
  # Exit, freeing VRAM. The supervising foreground render process may safely resume.
  sys.stdout.flush();os._exit(75)
def device(a):
 if a.cpu:return
 cp=b.context.preferences.addons['cycles'].preferences;cp.compute_device_type='OPTIX';cp.refresh_devices()
 devices=[]
 for d in cp.devices:
  d.use=d.type=='OPTIX' and not devices
  if d.use:devices.append(d.name)
 if not devices:raise RuntimeError('No OptiX render device. Choose --cpu.')
 print('OPTIX',devices,flush=True)
def frame_list(text,N):
 def exp(t):return {'mid':(N+1)//2,'end':N}.get(t,int(t) if t.lstrip('-').isdigit() else None)
 if text=='all':return range(1,N+1)
 if text=='none':return []
 out=[]
 for bit in text.split(','):
  if ':' in bit:
   z=bit.split(':');out.extend(range(exp(z[0]),exp(z[1])+1,1 if len(z)<3 else int(z[2])))
  else:out.append(exp(bit))
 return out
def setup(s):
 s.render.engine='CYCLES';s.cycles.device='GPU'
 s.render.fps=24;s.render.fps_base=1
 s.render.resolution_x=3840;s.render.resolution_y=2160;s.render.resolution_percentage=100
 s.render.film_transparent=False
 s.render.use_persistent_data=True;s.render.use_motion_blur=True;s.render.motion_blur_shutter=.42
 s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='16';s.render.image_settings.compression=18
 s.cycles.max_bounces=6;s.cycles.diffuse_bounces=3;s.cycles.glossy_bounces=3;s.cycles.transmission_bounces=4;s.cycles.volume_bounces=0;s.cycles.transparent_max_bounces=12
 s.cycles.blur_glossy=.6;s.cycles.sample_clamp_indirect=4
 s.cycles.samples=72;s.cycles.use_adaptive_sampling=True;s.cycles.adaptive_threshold=.025;s.cycles.adaptive_min_samples=8
 s.cycles.use_denoising=True;s.cycles.denoiser='OPENIMAGEDENOISE';s.cycles.denoising_use_gpu=True
 s.cycles.denoising_input_passes='RGB_ALBEDO_NORMAL'
 s.cycles.pixel_filter_type='BLACKMAN_HARRIS';s.cycles.filter_width=1.45
 s.cycles.seed=23;s.cycles.use_animated_seed=False
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 s.unit_settings.system='METRIC';s.render.filepath='//../../work/blender_frame_####'
def shelve(s,path):
 for screen in db.screens:
  for area in screen.areas:
   if area.type=='VIEW_3D':
    v=area.spaces.active;v.clip_end=80000;v.clip_start=.04;v.overlay.show_overlays=False
    v.shading.color_type='MATERIAL';v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=8
 for im in db.images:
  if im.filepath and im.source=='FILE':
   absolute=b.path.abspath(im.filepath)
   if os.path.isfile(absolute):im.filepath=b.path.relpath(absolute,start=str(path.parent))
 b.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=False)
def album_takes(s,a,ext,out):
 """Expose a roll of stills while keeping one set in memory."""
 import json,re
 if not a.album:
  stamp=out/(a.shot+(('_'+a.tag) if a.tag else '')+'_')
  return [(f,Path(f'{stamp}{f:04d}.{ext}'),None) for f in frame_list(a.frames,s.frame_end)]
 if not (a.load and a.batch and not a.crop and ext=='exr'):
  raise ValueError('A gallery roll needs an uncropped EXR batch on an existing scene.')
 roll=[];names=set()
 principal=s.camera
 # Resolve the director's cuts even when the caller leaves the camera
 # unspecified. The fleet stage changes cameras at every 24th frame.
 from atelier.chamberlens import resolve
 cuts=sorted((m for m in s.timeline_markers if m.camera),key=lambda m:m.frame)
 for view in json.loads(a.album):
  frame=view['frame'];tag=view['tag']
  if view['camera']:camera=resolve(s,a.shot,view['camera'])
  else:camera=next((m.camera for m in reversed(cuts) if m.frame<=frame),cuts[0].camera if cuts else principal)
  if not camera or camera.type!='CAMERA' or camera.name not in s.objects:raise ValueError(view)
  samples,noise,minimum=view['sampling']
  if not (s.frame_start<=frame<=s.frame_end and re.fullmatch('[A-Za-z][A-Za-z0-9_]*',tag)):
   raise ValueError(f'Unknown view {tag} {frame}')
  assert 1<=minimum<=samples and 0.<noise<=1.
  path=out/f'{a.shot}_{tag}_{frame:04d}.{ext}'
  if path in names:raise ValueError('Duplicate negative')
  names.add(path)
  roll.append((frame,path,(camera,samples,noise,minimum)))
 if not roll:raise ValueError('Empty gallery roll')
 return roll
def frame_rectangle(s,rect):
 # A tiny inward bias in each integer sample boundary keeps single
 # precision normalised borders on the intended texel when truncated.
 r=s.render
 if rect is None:
  r.use_crop_to_border=False
  r.use_border=False
  return
 x,y,w,h=rect
 W,H=r.resolution_x,r.resolution_y
 if not all(type(k)==int for k in rect) or not (0<=x<x+w<=W and 0<=y<y+h<=H):
  raise ValueError(rect)
 def coord(i,N):return (i+(.0625 if 0<i<N else 0.))/N
 r.use_border=True
 r.use_crop_to_border=True
 r.border_min_x=0.
 r.border_min_y=0.
 r.border_max_x=coord(x+w,W)
 r.border_max_y=coord(H-y,H)
 r.border_min_x=coord(x,W)
 r.border_min_y=coord(H-y-h,H)
def run(a):
 t0=time.monotonic()
 a.shot=a.shot.upper()
 out=ROOT/a.out;out.mkdir(parents=True,exist_ok=True)
 if not a.cpu and a.frames!='none':
  lock=(ROOT/'work/render/.exclusive').open('w')
  fcntl.flock(lock,fcntl.LOCK_EX if a.batch else fcntl.LOCK_EX|fcntl.LOCK_NB)
  # On exit the process closes the file before the driver has released
  # the previous Cycles CUDA context. Do not allocate during teardown.
  if a.batch:
   time.sleep(1.85)
  guard(out,a)
  if a.load:device(a)
 b.context.preferences.filepaths.save_version=0
 path=ROOT/(a.blend or f'delivery/Blender/{a.shot}.blend')
 if a.load:
  b.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
  s=sc()
  if "spark" in a.variant:
   from lib.cinelight import glint
   glint(a)
 else:
  b.ops.wm.read_factory_settings(use_empty=True)
  b.context.preferences.filepaths.save_version=0
  if not a.cpu and a.frames!='none':device(a)
  s=sc();s.name=a.shot+'  ·  TEMPLE AT DUSK';setup(s)
  sheet={r['id']:r for r in csv.DictReader(open(ROOT/'studio/shots.csv',encoding='utf-8-sig'))}
  if a.shot in sheet:
   row=sheet[a.shot];s.frame_end=round(float(row['seconds'])*24)
   s['Shot']=row['space'];s['Action']=row['action'];s['QC']=row['visual_check']
   mod='sets.'+next(n for n,inds in modules.items() if int(a.shot[1:]) in inds)
  else:mod='sets.'+a.shot.lower();s.frame_end=120
  s['Variant']=a.variant
  s.frame_start=1;s.frame_set(1)
  importlib.import_module(mod).build(a)
  if "spark" in a.variant:
   from lib.cinelight import glint
   glint(a)
  if 'cameo' in a.variant.split('+'):
   from cast.study import join
   join(s,int(a.shot[1:]))
  if 'vista' in a.variant.split('+'):
   from lib.vista import install
   install(s,int(a.shot[1:]))
  if a.shot=='S04' and 'portico' in a.variant.split('+') and 'empty' not in a.variant:
   # Relocate the two roots only after fitting. Keep the original
   # clothing and appendage keys in their original local spaces.
   from cast.arrival import stagger
   stagger(s)
  print('LAYOUT',a.shot,'%.2fs'%(time.monotonic()-t0),'objects',len(db.objects),'faces',sum(len(i.polygons) for i in db.meshes),flush=True)
  for frame,label in [(1,'IN'),((s.frame_end+1)//2,'APEX'),(s.frame_end,'OUT')]:s.timeline_markers.new(label,frame=frame)
  if a.save:
   s.frame_set((s.frame_end+1)//2);path.parent.mkdir(exist_ok=True,parents=True)
   shelve(s,path)
 if a.vacant:
  for collection0 in db.collections:
   if collection0.name.startswith('Cast   /   '):
    collection0.hide_render=True
  if a.shot in ('S06','S08','S11','S13','S17','S20','S24'):
   # Same camera and shutter, with the live performance taken off the stage.
   # A few props live beside an armature instead of below it.
   for group in s.collection.children:
    if group.name.startswith(('20   /   In transit','40   /   Circle of students','41   /   Out into the air',
                              '52  /  The session','60  /  The last guests','62  /  Evening watch',
                              '66  /  The last passenger','97    /   Eye light')):
     group.hide_render=True
  if a.shot in ('S16','S17') and a.load:
   from atelier.chamberlens import vacate
   vacate(s)
 if a.camera:
  from atelier.chamberlens import resolve
  s.camera=resolve(s,a.shot,a.camera)
 s.render.resolution_x=a.width;s.render.resolution_y=round(a.width*9/16)
 regions=None
 if a.regions:
  if a.crop or a.album or not a.load:raise ValueError('Use regions with a saved scene on its principal camera.')
  regions=json.loads(a.regions.read_bytes())
  assert regions['shot']==a.shot and regions['width']==a.width
  assert regions['camera']==s.camera.name
  assert regions['settings']==[a.samples,a.minimum,a.noise_target]
  import hashlib
  with path.open('rb') as source:assert regions['sha256']==hashlib.file_digest(source,'sha256').hexdigest()
 if a.crop:
  x,y,w,h=a.crop;H=s.render.resolution_y
  assert 0<=x<x+w<=a.width and 0<=y<y+h<=H
  s.render.use_border=True;s.render.use_crop_to_border=True
  s.render.border_min_x=x/a.width;s.render.border_max_x=(x+w)/a.width
  s.render.border_min_y=1.-(y+h)/H;s.render.border_max_y=1.-y/H
 s.render.use_motion_blur=s.render.use_motion_blur and not a.no_blur
 s.cycles.device='CPU' if a.cpu else 'GPU'
 s.cycles.samples=a.samples
 if a.samples<=12:s.cycles.use_adaptive_sampling=False
 if getattr(a,'noise_target',None) is not None:
  assert .0<=a.noise_target<=1.
  s.cycles.use_adaptive_sampling=a.noise_target>0.
  if a.noise_target>0.:s.cycles.adaptive_threshold=a.noise_target
 if getattr(a,'minimum',None) is not None:
  assert 1<=a.minimum<=a.samples
  s.cycles.adaptive_min_samples=a.minimum
 s.cycles.use_denoising=a.denoise!='off'
 if a.denoise=='optix':s.cycles.denoiser='OPTIX'
 s.cycles.denoising_use_gpu=not a.cpu
 s.view_settings.exposure+=a.ev
 im=s.render.image_settings
 ext=a.format
 if ext=='exr':
  im.file_format='OPEN_EXR';im.color_depth='16';im.exr_codec='PIZ';im.color_mode='RGB'
 elif ext=='jpg':
  im.file_format='JPEG';im.color_depth='8';im.quality=98;im.color_mode='RGB'
 else:
  im.file_format='PNG';im.color_depth='16' if a.batch or ext=='png16' else '8';im.compression=8;ext='png'
 frames=album_takes(s,a,ext,out)
 print('READY %.2fs'% (time.monotonic()-t0),s.camera.name if s.camera else '-',len(frames),flush=True)
 lastcheck=0
 for frame,file,study in frames:
  if a.batch and file.exists() and file.stat().st_size>8000:continue
  if a.batch or time.monotonic()-lastcheck>18:guard(out,a);lastcheck=time.monotonic()
  t=time.monotonic()
  s.frame_set(frame)
  if regions:
   rect=regions['gates'][str(frame)]
   frame_rectangle(s,rect)
   print('EXPOSE',frame,rect,flush=True)
  if study:
   assert study[1:]==(a.samples,a.noise_target,a.minimum), 'Use a common sampling budget per roll.'
   if s.camera!=study[0]:s.camera=study[0]
   print('STILL',file.stem,s.camera.name,s.cycles.samples,flush=True)
  tmp=file.with_name('.temp_'+file.name)
  s.render.filepath=str(tmp)
  b.ops.render.render(write_still=True)
  tmp.replace(file)
  print('FRAME',file.name,'%.3f s'%(time.monotonic()-t),'%.3f MB'%(file.stat().st_size*1e-6),'EV',round(s.view_settings.exposure,3),flush=True)
 print('DONE',a.shot,'%.2fs'%(time.monotonic()-t0),flush=True)
if __name__=='__main__':
 try:run(options())
 except Exception as exc:
  if '--cpu' not in sys.argv:raise
  import traceback
  traceback.print_exc();sys.stdout.flush();sys.stderr.flush();os._exit(1)
# In an isolated, background CPU build, exit after all buffers have been written.
# This also avoids waiting for a non-existent desktop audio server on headless Linux.
if __name__=='__main__' and '--cpu' in sys.argv:
 sys.stdout.flush();sys.stderr.flush()
 os._exit(0)
