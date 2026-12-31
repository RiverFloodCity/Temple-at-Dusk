from pathlib import Path
import sys,os,re,argparse,json,shutil,time,fcntl,numpy as np
import bpy as b
sys.dont_write_bytecode=True
base=Path.cwd();sys.path.insert(0,str(base/'bin'))
sys.path.insert(1,str(base.parent/'studio'))
from mapcut import *
from survey import camera
assert base.name=='Final'
def path(k):return base/'shots'/(name(k)+'_'+k+'.blend')
def info(k):return json.loads((base.parent/'Conform'/'cut'/(k+'.json')).read_text())
def open_take(k):
 dst=path(k)
 src=base.parent/'Conform'/'shots'/dst.name
 assert k!='J36'
 if not dst.exists():
  b.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
  s=b.context.scene
  assert s['Source take']==k and s['Number']==name(k) and s.render.resolution_x==768
  t=book[k].get('stock',shots[k]['scene']) if k in book else k
  r=s.render;c=s.cycles
  r.resolution_x=1920;r.resolution_y=1080;r.resolution_percentage=100
  r.use_motion_blur=True;r.motion_blur_shutter=.38
  r.filepath='//../cache/'+name(k)+'/'
  c.max_bounces=6;c.diffuse_bounces=3;c.glossy_bounces=3;c.transmission_bounces=4;c.transparent_max_bounces=12
  c.blur_glossy=.6;c.sample_clamp_indirect=4
  c.use_adaptive_sampling=True;c.samples=max(80,int(one[t]['采样上限']))
  c.adaptive_threshold=.019 if t in ('S01','S02','S22','S23','S12','S07','S13') else .023
  c.adaptive_min_samples=12 if c.samples>=100 else 9
  c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_input_passes='RGB_ALBEDO_NORMAL'
  c.pixel_filter_type='BLACKMAN_HARRIS';c.filter_width=1.45
  r.image_settings.exr_codec='PIZ'
  b.context.preferences.filepaths.save_version=0
  tmp=dst.with_name('pending_'+dst.name)
  b.ops.wm.save_as_mainfile(filepath=str(tmp),compress=True,relative_remap=True,check_existing=False)
  tmp.replace(dst)
 b.ops.wm.open_mainfile(filepath=str(dst),load_ui=False,use_scripts=False)
 s=b.context.scene
 assert s['Source take']==k and s.camera.name==name(k)+'  /  '+k+'  /  Camera'
 missing=[f for f in b.utils.blend_paths(absolute=True,packed=False) if f and not os.path.exists(f) and not f.startswith('<') and not f.endswith(('.exr','/'))]
 assert not missing,missing[:3]
 print('HD',k,s.cycles.samples,s.cycles.adaptive_threshold,s.cycles.adaptive_min_samples,flush=True)
 return s
from film import device,free_card
def guard():
 mem=int(re.search(r'MemAvailable:\s+(\d+)',Path('/proc/meminfo').read_text())[1])
 if mem<16*1024*1024 or (base/'cache/hold').exists() or not free_card():
  print('HOLD',flush=True);os._exit(75)
 if shutil.disk_usage(base).free<64<<30:raise RuntimeError('Space reserve')
def frame(k,i):return base/'frames'/(name(k)+'_%04d.exr'%i)
def expose(k):
 r=info(k);a,z=r['interval'];n=z-a+1
 assert n==shots[k]['frames']
 missing=[]
 for i in sorted({*range(0,n,args.interval),n-1}):
  dest=frame(k,i)
  if not dest.exists():missing.append(i);continue
  assert dest.stat().st_mtime_ns>=path(k).stat().st_mtime_ns and dest.stat().st_size>=4096,('Old frames',dest)
 if not missing:return
 guard();s=open_take(k)
 assert s.render.fps==24 and s.render.fps_base==1 and s.render.frame_map_old==s.render.frame_map_new and s.frame_start==a and s.frame_end==z
 assert s.render.resolution_x==1920 and s.render.resolution_y==1080 and s.cycles.samples>=80 and s.render.use_motion_blur
 s.cycles.device='GPU';s.cycles.denoising_use_gpu=True
 print('ROLL',name(k),k,len(missing),s.camera.name,s.frame_start,s.frame_end,flush=True)
 with (base/'log'/(k+'_onsite.jsonl')).open('a') as trace:
  last=0.
  for i in (list(reversed(missing)) if k=='J34' else missing):
   if time.monotonic()-last>1.5:
    guard();last=time.monotonic()
   start=time.monotonic();dest=frame(k,i);tmp=dest.with_name('.writing-'+dest.name)
   s.frame_set(a+i);p=camera(s);q=r['keys'][i+8]
   assert max(abs(u-v) for u,v in zip(p[:3],q[:3]))<.001
   assert abs(1-abs(sum(u*v for u,v in zip(p[3:7],q[3:7]))))<1e-5
   assert max(abs(p[j]-q[j]) for j in [7,9,10])<.0001
   trace.write(json.dumps([i,s.frame_current,*p])+'\n');trace.flush()
   s.render.filepath=str(tmp)
   b.ops.render.render(write_still=True)
   assert tmp.stat().st_size>4096
   tmp.replace(dest)
   print('FRAME',name(k),i,round(time.monotonic()-start,3),flush=True)
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('--interval',type=int,default=1)
 parser.add_argument('--only',nargs='*')
 args=parser.parse_args(sys.argv[sys.argv.index('--')+1:])
 args.cpu=False
 lock=(base/'cache/take.lock').open('a')
 fcntl.flock(lock,fcntl.LOCK_EX)
 guard();device(args)
 for k in (args.only if args.only else ['J34','S10']+[q for q in order if q not in ('J34','S10')]):
  assert k in order
  expose(k)
 print('COMPLETE',args.interval,flush=True)
 os._exit(0)

