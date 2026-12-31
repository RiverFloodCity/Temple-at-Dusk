"""Foreground conform for the shots of a running Cycles job.
Use --follow when the associated renderer is still working. Does not launch renderers."""
from pathlib import Path
import argparse, fcntl, shutil, subprocess, sys, time, os, wave
from cut import ROOT, shotlist, shots, frames, src

def occupied():
 with (ROOT/'work/render/.exclusive').open('a') as stream:
  try:fcntl.flock(stream,fcntl.LOCK_EX|fcntl.LOCK_NB)
  except BlockingIOError:return True
 return False

def conform(keys,follow=False,assemble=False):
 logs=ROOT/'work/logs'
 logs.mkdir(exist_ok=True,parents=True)
 def run(file,args,trail):
  with (logs/(trail+'.log')).open('a') as log:
   subprocess.run([sys.executable,str(Path(__file__).with_name(file+'.py'))]+args,stdout=log,stderr=subprocess.STDOUT,cwd=ROOT,check=True)
  print((logs/(trail+'.log')).read_text().strip().splitlines()[-1],flush=True)
 for s in keys:
  first=time.monotonic()
  last=first
  prior=0
  paths=[src(s,f,'master') for f in range(1,shots[s]+1)]
  while True:
   count=sum(1 for f in paths if f.exists() and f.stat().st_size>8000)
   if count==len(paths):break
   now=time.monotonic()
   if count>prior:
    prior=count
    if now-last>220 or last==first:print(s,count,'of',len(paths),'ready',flush=True);last=now
   if occupied():first=now
   if not follow or now-first>300:raise SystemExit('Waiting for new frames of '+s+'. Resume after rendering.')
   time.sleep(24)
  if shutil.disk_usage(ROOT).free<45*(1<<30):raise OSError('Disk reserve')
  tag='master'+s[1:]+'press'
  run('cut',[s],tag)
  run('flicker',[s,'--full'],tag)
 if assemble:
  with wave.open(str(ROOT/'delivery/Film/Temple_at_Dusk_Soundscape.wav'),'rb') as f:
   assert (f.getnframes(),f.getnchannels(),f.getframerate(),f.getsampwidth())==(frames*2000,2,48000,3)
  run('master',['all'],'distribution')

if __name__=='__main__':
 q=argparse.ArgumentParser(description=__doc__)
 q.add_argument('shots',nargs='?',default='all')
 q.add_argument('--follow',action='store_true')
 q.add_argument('--assemble',action='store_true')
 k=q.parse_args()
 conform(shotlist(k.shots),k.follow,k.assemble)

