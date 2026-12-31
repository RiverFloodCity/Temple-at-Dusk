"""Matching 4K exposures for the performances. Full stage in every exposure.

Use Blender with factory startup and disabled auto execution. Receives a
measured per-frame window, sampled directly through the scene camera. The
corresponding full-width treatments can be rendered with studio/render.
A render never overwrites a previous negative. Test frames are available
both with and without a border, in exactly the same light and animation.
"""
from pathlib import Path
import argparse,os,sys,time,json,hashlib,fcntl
from types import SimpleNamespace
import bpy as b
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'studio'))
from film import guard,device,frame_list
def fingerprint(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()

def match(s,opt):
 r=s.render
 assert (r.resolution_x,r.resolution_y,r.resolution_percentage)==(3840,2160,100)
 assert r.use_motion_blur and r.fps==24
 r.use_persistent_data=True
 s.cycles.device='CPU' if opt.cpu else 'GPU'
 s.cycles.samples=opt.samples
 s.cycles.use_denoising=True
 s.cycles.denoising_use_gpu=not opt.cpu
 r.image_settings.file_format='OPEN_EXR';r.image_settings.color_depth='16'
 r.image_settings.exr_codec='PIZ';r.image_settings.color_mode='RGB'
def mask(s,q):
 r=s.render
 r.use_border=bool(q);r.use_crop_to_border=bool(q)
 if q:
  x,y,w,h=q
  W,H=3840,2160
  assert 0<=x<x+w<=W and 0<=y<y+h<=H and min(h,w)>=160
  # Half-float paths sample the same pixels. Never rescale the gate.
  r.border_min_x=(x+.0625)/W;r.border_max_x=min(1.,(x+w+.0625)/W)
  r.border_min_y=(H-y-h+.0625)/H;r.border_max_y=min(1.,(H-y+.0625)/H)
def run(a):
 table=json.loads(a.chart.read_bytes())
 a.shot=table['shot'];a.samples=table['samples'];a.batch=True
 assert a.shot in ('S03','S04','S05','S06','S15','S19','S20','S21','S26')
 p=a.model if a.model else root/'delivery/Blender'/(a.shot+'.blend')
 assert p.name==a.shot+'.blend' and p.resolve().is_relative_to(root)
 out=a.target.resolve()/a.shot
 if not out.is_relative_to(root/'work'):raise ValueError(out)
 out.mkdir(exist_ok=True,parents=True)
 neg=out/'exposure.json'
 recipe=dict(chart=fingerprint(a.chart),model=fingerprint(p),samples=a.samples,cpu=a.cpu,shot=a.shot,original=table['original'],shutter='scene')
 if neg.exists():
  if json.loads(neg.read_bytes())!=recipe:raise ValueError('Take already in use')
 else:
  assert not list(out.glob('*/*.exr'))
  neg.write_text(json.dumps(recipe,indent=1)+'\n')
 fcount=table['frames']
 assert len(table['gates'])==fcount
 controls=table['controls'];occupy=table['gates']
 want=controls if a.frames=='controls' else frame_list(a.frames,fcount)
 queue=[]
 if not a.partial:queue.extend(('scope',f,None) for f in want if f in controls or a.whole)
 if not a.whole:queue.extend(('light',f,occupy[f-1]) for f in want if occupy[f-1])
 queue=[(out/slot/('%s_%04d.exr'%(a.shot,f)),f,zone) for slot,f,zone in queue]
 assert all(1<=f<=fcount for _,f,_ in queue)
 queue=[v for v in queue if not v[0].exists()]
 if not queue:print('Covered',a.shot,flush=True);return
 if not a.cpu:
  lock=(root/'work/render/.exclusive').open('a')
  fcntl.flock(lock,fcntl.LOCK_EX)
  time.sleep(1.92)
 guard(out,a);device(a)
 b.ops.wm.open_mainfile(filepath=str(p.resolve()),load_ui=False,use_scripts=False)
 s=b.context.scene
 assert s.name.startswith(a.shot) and s.frame_end==fcount
 match(s,a)
 print('STOCK',a.shot,recipe,s.cycles.use_adaptive_sampling,s.cycles.adaptive_threshold,s.cycles.adaptive_min_samples,s.render.motion_blur_shutter,s.camera.name,flush=True)
 for dest,f,zone in queue:
  if dest.exists():raise FileExistsError(dest)
  guard(out,a)
  if (out/'hold').exists():print('HOLD',dest.name,flush=True);sys.stdout.flush();os._exit(75)
  dest.parent.mkdir(exist_ok=True)
  s.frame_set(f)
  mask(s,zone)
  start=time.monotonic()
  tmp=dest.with_name('.temp_'+dest.name)
  s.render.filepath=str(tmp)
  b.ops.render.render(write_still=True)
  assert tmp.stat().st_size>18000
  tmp.replace(dest)
  print('TAKE',dest.parent.name,a.shot,f,round(time.monotonic()-start,3),zone or 'full',flush=True)
 print('GATE',a.shot,'complete',flush=True)
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('chart',type=Path)
 parser.add_argument('target',type=Path)
 parser.add_argument('-f','--frames',default='controls')
 parser.add_argument('--cpu',action='store_true')
 parser.add_argument('--model',type=Path)
 mode=parser.add_mutually_exclusive_group()
 mode.add_argument('--whole',action='store_true')
 mode.add_argument('--partial',action='store_true')
 run(parser.parse_args(sys.argv[sys.argv.index('--')+1:]))
 sys.stdout.flush();sys.stderr.flush()
 os._exit(0)
