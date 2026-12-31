"""Two independent Cycles queues. Only the other renderer in the same run may share this GPU."""
import sys,os;sys.path.insert(0,os.path.abspath("bin"))
from capture import *
import subprocess,sys
import capture
worker=int(os.environ['UNIT'])
pool=Path(os.environ['RUNROOT'])
assert pool.parent.resolve()==(base/'cache').resolve()
def occupied():
 agents=set()
 for key in pool.glob('*.pid'):
  try:
   p=int(key.read_text().strip())
   if Path('/proc',str(p),'cwd').samefile(base) and b'bin/duet.py' in Path('/proc',str(p),'cmdline').read_bytes():agents.add(p)
  except (FileNotFoundError,ProcessLookupError,ValueError,PermissionError):pass
 apps=subprocess.check_output(['nvidia-smi','--query-compute-apps=pid,process_name,used_memory','--format=csv,noheader,nounits'],text=True)
 own=0
 for row in apps.splitlines():
  if not row.strip():continue
  pid,app,mem=map(str.strip,row.split(',',2))
  if int(pid)in agents and app.endswith('blender'):own+=1;continue
  if app=='/usr/bin/sunshine' and int(mem)<1200:continue
  if app=='/usr/bin/totem' and int(mem)<1200:continue
  return True
 used,temp=map(int,subprocess.check_output(['nvidia-smi','--query-gpu=memory.used,temperature.gpu','--format=csv,noheader,nounits','-i','0'],text=True).split(','))
 return used>(37200 if own else 4300) or temp>=83
def check():
 mem=int(re.search(r'MemAvailable:\s+(\d+)',Path('/proc/meminfo').read_text())[1])
 if mem<14*1024*1024 or (base/'cache/hold').exists() or occupied():
  print('HOLD',worker,flush=True);os._exit(75)
 if shutil.disk_usage(base).free<64<<30:raise RuntimeError('Disk reserve')
def bench(k,frames):
 s=open_take(k);s.cycles.device='GPU';s.cycles.denoising_use_gpu=True
 for i in frames:
  check()
  t=time.time()
  s.frame_set(s.frame_start+i)
  dst=pool/(str(worker)+'_'+k+'_'+str(i)+'.exr')
  s.render.filepath=str(dst)
  b.ops.render.render(write_still=True)
  print('BENCH',worker,k,i,t,time.time(),flush=True)
def main():
 (pool/(str(worker)+'.pid')).write_text(str(os.getpid()))
 check()
 class cfg:
  cpu=False
  interval=1
 device(cfg)
 capture.args=cfg
 capture.guard=check
 mode=os.environ['PASS']
 if mode=='compare':
  if worker==0:bench('S10',range(60,66))
  elif worker==1:bench('S10',range(60,68))
  else:bench('S01',range(0,35))
 else:
  # Opposite priorities let one process prepare complex rigs while the other shades.
  seq=order if worker==0 else ('S06 S05 S24 S03 S15 J49 S17 J46 S11 S12 S13 S07 J28 S26 S14 S23 J50 S21 J53 S22 J54 S02 J10 S01 J34 S10'.split() if worker==2 else order)
  assert set(seq)==set(order)
  for k in seq:
   fd=(base/'cache'/(name(k)+'.lock')).open('a')
   try:fcntl.flock(fd,fcntl.LOCK_EX|fcntl.LOCK_NB)
   except BlockingIOError:continue
   try:capture.expose(k)
   finally:fd.close()
 print('FINISHED',worker,flush=True);os._exit(0)
main()

