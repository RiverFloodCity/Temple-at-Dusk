"""Render full new 3D camera frames from V3 files only.
One increment on the native 24Hz clock per output frame, independently for
each take. --interval is for the sparse 3D blocking test. This tool is
limited to proxy resolution, samples and the selected cuts.
"""
from pathlib import Path
import sys,os,re,argparse,json,shutil,time,fcntl,numpy as np
import bpy as b
sys.dont_write_bytecode=True
base=Path.cwd();sys.path.insert(0,str(base/'bin'))
from stage import path,info,open_take,gate,order,name,shots,camera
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
 assert s.render.resolution_x==768 and s.render.resolution_y==432 and s.cycles.samples==12
 s.cycles.device='GPU';s.cycles.denoising_use_gpu=True
 print('ROLL',name(k),k,len(missing),s.camera.name,s.frame_start,s.frame_end,flush=True)
 with (base/'log'/(k+'_onsite.jsonl')).open('a') as trace:
  last=0.
  for i in missing:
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
 for k in (args.only if args.only else order):
  assert k in order and path(k).is_file()
  expose(k)
 print('COMPLETE',args.interval,flush=True)

