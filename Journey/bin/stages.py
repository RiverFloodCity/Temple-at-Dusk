"""Keep the original casts, drivers and set clocks. One scene per camera.
Blender 5.2. No source blend is ever saved in place."""
import sys,os,shutil,time,math,json,runpy,re
import bpy as b
from pathlib import Path
sys.dont_write_bytecode=True
root=Path.cwd()
assert root.name=='Journey'
sys.path[:0]=[str(root/'bin'),str(root.parent/'studio')]
from unit import empty
from lens import apply,timing,interpolate
from lib.craft import linear_keys
from mill import fit
from mathutils import Vector
db=b.data
args=sys.argv[sys.argv.index('--')+1:]
mode=args[0];assert mode in ('test','make','check','refresh')
out=root/'scenes';out.mkdir(exist_ok=True)
book=runpy.run_path('plans/slate.py')['rows']
def package(r):
 return r['scene']+('_Zenith' if r['id']=='J05' else '_Scale' if r.get('live')else '_Stone')
groups={}
for r in book:groups.setdefault(package(r),[]).append(r)
def load(p):b.ops.wm.open_mainfile(filepath=str(p.resolve()),load_ui=False,use_scripts=False)
def restrict():
 free=int(re.search(r'MemAvailable:\s+(\d+)',Path('/proc/meminfo').read_text())[1])
 if free<21*1024*1024 or shutil.disk_usage(root).free<64<<30:raise RuntimeError('Resource floor')
def prepare(s,r,end):
 ident=r['id']
 s.use_fake_user=True
 s.name=ident+'  ·  '+r['label']
 for m in list(s.timeline_markers):
  if m.camera or m.name.startswith('J'):s.timeline_markers.remove(m)
 s.camera=None
 cam=b.data.objects.new('Camera  /  '+ident,b.data.cameras.new(ident+'  /  '+r['move']))
 s.collection.objects.link(cam);s.camera=cam
 r=dict(**r,fps=24)
 N=round(r['sec']*24)
 t0=timing(r,0,N,end);t1=timing(r,N-1,N,end)
 # Key the authored path in local time. Keep an exact sample at the optical centre.
 for n in sorted(set([*range(0,N,4),(N-1)/2,N-1])):
  apply(cam,r,n/(N-1),timing(r,n,N,end))
 linear_keys(cam);linear_keys(cam.data)
 s.frame_end=math.floor(t1+1.e-7)
 s.frame_start=math.ceil(t0-1.e-7)
 s.use_preview_range=False
 s.timeline_markers.new(ident+'  /  '+r['move'],frame=s.frame_start)
 s.timeline_markers.new('Out  /  '+str(r['sec'])+'s',frame=s.frame_end)
 s['Take']=ident;s['Picture']=r['label'];s['Length at 24 fps']=N
 s['Camera move']=r['move'];s['Presence']=r['role']
 s['Source begin']=t0;s['Source end']=t1
 s['Clock rate']=r.get('rate',1.)
 s['Exposure trim']=r.get('ev',0.)
 s['Unit']='Architectural Journey  /  02'
 for key in ['Film','Shot','Camera','Published','Source file']:
  if s.get(key)!=None:del s[key]
 s.render.filepath='//../cache/test/'+ident+'/'
 s.render.fps=24;s.render.fps_base=1.
 s.render.resolution_x=768;s.render.resolution_y=384;s.render.resolution_percentage=100
 s.render.use_motion_blur=False;s.render.use_border=False;s.render.use_compositing=False
 s.render.image_settings.file_format='OPEN_EXR';s.render.image_settings.color_mode='RGB';s.render.image_settings.color_depth='16'
 s.render.image_settings.exr_codec='ZIP';s.cycles.samples=12;s.cycles.use_denoising=True;s.cycles.seed=23
 s.cycles.use_adaptive_sampling=False;s.cycles.use_animated_seed=False
 s.cycles.max_bounces=min(s.cycles.max_bounces,5);s.cycles.diffuse_bounces=min(s.cycles.diffuse_bounces,2)
 s.cycles.device='CPU';s.cycles.denoiser='OPENIMAGEDENOISE'
 cam['Take']=ident;cam['Purpose']=r['label'];cam['Shot origin']='Journey / plans/slate.py'
 s.frame_set(int((t0+t1)*.5))
def stage(name,pack,target):
 key=pack[0]['scene'];live=bool(pack[0]['live'])
 load(root.parent/'delivery/Blender'/(key+'.blend'))
 b.context.preferences.filepaths.save_version=0
 s=b.context.scene;end=s.frame_end
 if not live:empty(s,key)
 fit(key,s,live,pack[0]['design'])
 if key=='S02':
  db.objects['Broken cloud • rake'].data.energy=pack[0].get('sun',1.24)
  db.objects['Sky • soft return'].data.energy=pack[0].get('blue',.39)
 scenes=[s]+[s.copy() for r in pack[1:]]
 for scene,row in zip(scenes,pack):prepare(scene,row,end)
 b.context.window.scene=s
 b.context.view_layer.update()
 for scr in db.screens:
  for a in scr.areas:
   if a.type!='VIEW_3D':continue
   v=a.spaces.active
   v.overlay.show_overlays=False;v.shading.type='SOLID'
   v.clip_start=.02;v.clip_end=80000
   v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=0
 text=db.texts.new('00  ·  Architectural Journey')
 text.write('The Jedi Temple — An Architectural Journey\n\n在顶部场景列表切换镜头。相机运动按原场景时间轴记录。影片节奏见分镜表。\n\n'+'\n'.join(r['id']+'    '+r['label'] for r in pack)+'\n')
 # Save relative cameras and geometry dependencies under a new name only.
 assert target.parent==out and not target.is_symlink()
 part=out/('staging_'+name+'.blend')
 if part.exists():raise RuntimeError(part)
 result=b.ops.wm.save_as_mainfile(filepath=str(part),compress=True,relative_remap=True,check_existing=False)
 assert 'FINISHED'in result and part.is_file()
 part.replace(target)
 print('STAGED',name,len(pack),target.stat().st_size,flush=True)
def check(name,pack,target):
 load(target)
 valid=[];bad=[]
 print("SCENES",[(q.name,q.get("Take")) for q in db.scenes],flush=True)
 for f in b.utils.blend_paths(absolute=True,packed=False):
  if f and not os.path.exists(f) and not f.startswith('<') and not f.endswith(('.exr','/')):bad.append(f)
 for r in pack:
  s,=[q for q in db.scenes if q.get('Take')==r['id']]
  c=s.camera
  assert c.get('Take')==r['id'] and s.render.resolution_x==768
  if b.context.window.scene!=s:b.context.window.scene=s
  for u in [0.,.5,1.]:
   t=(1.-u)*s['Source begin']+u*s['Source end']
   s.frame_set(math.floor(t),subframe=t%1)
   p,q,l,sy,sx,di,ap=interpolate(r,u)
   err=(c.matrix_world.translation-p).length
   rot=1-abs(c.matrix_world.to_quaternion().dot(q))
   assert err<.006 and rot<.00001 and abs(l-c.data.lens)<.0015,(name,r['id'],t,err,rot)
  valid.append(s['Take'])
 print('CHECK',name,len(valid),len(bad),bad[:2],flush=True)
for name,pack in groups.items():
 if args[1:] and name not in args[1:]:continue
 restrict()
 file=out/(name+'.blend')
 if mode!='check' and (not file.is_file() or mode=='refresh' and args[1:]):stage(name,pack,file)
 if mode!='make':check(name,pack,file)
print('DONE',mode,flush=True)
os._exit(0)
