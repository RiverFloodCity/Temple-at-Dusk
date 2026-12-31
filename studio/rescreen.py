"""Render a continuous part of the edit into a new folder in work/takes.
Frame numbers are local to each shot and inclusive. The optional sound is
cut from the film mix. The delivered .blend and .mp4 files are read-only.

Examples (run with the project Python interpreter from the project root)
    python studio/rescreen.py 6 --first 97 --last 138 --study
    python studio/rescreen.py S19 --through S20 --first 90 --last 54 --study
    python studio/rescreen.py S24 --gpu
    python studio/rescreen.py all --gpu
"""
import argparse, fcntl, hashlib, json, os, shutil, sys, subprocess
from pathlib import Path
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('OMP_NUM_THREADS','2')
from printshot import samples,stock
from cut import ROOT, shots, starts, opts, check, slug, grade, quantize, write_data, np

def marks(x):
 try: s=slug(x)
 except (ValueError,TypeError): raise argparse.ArgumentTypeError('Expected a shot ID')
 if s not in shots:raise argparse.ArgumentTypeError('Unknown shot '+s)
 return s

def itinerary(s,t,first,last):
 order=list(shots)
 if s=='all':
  if t:raise ValueError('Use a starting shot with --through')
  s,t=order[0],order[-1]
 else:
  s=marks(s)
  t=t or s
 if order.index(s)>order.index(t):raise ValueError('The final shot precedes the first shot in the edit')
 if last is None:last=shots[t]
 if not (1<=first<=shots[s] and 1<=last<=shots[t]) or s==t and first>last:
  raise ValueError('Frame range outside the shot')
 return [(k,first if k==s else 1,last if k==t else shots[k]) for k in order[order.index(s):order.index(t)+1]]

def reserve(folder):
 if shutil.disk_usage(folder).free<(45<<30):raise OSError('Disk reserve of 45 GiB reached')

def version(plan,mode,opt):
 # Include scene and resource changes in the resume key. Two versions of
 # a take should never silently use each other's negatives.
 h=hashlib.sha256()
 for k,_,_ in plan:
  if not opt.rebuild:
   src=opt.stage/(k+'.blend')
   with src.open('rb') as f:h.update(hashlib.file_digest(f,'sha256').digest())
   h.update(str(src).encode())
 for folder in ('assets','studio'):
  for f in sorted((ROOT/folder).rglob('*')):
   if not f.is_file() or any(p.startswith('.') or p=='__pycache__' for p in f.relative_to(ROOT).parts):continue
   if f.suffix in ('.blend1','.blend2','.pyc','.tmp','.so'):continue
   st=f.stat()
   h.update(str((str(f.relative_to(ROOT)),st.st_size,st.st_mtime_ns)).encode())
   if f.suffix in ('.py','.cc','.csv','.blend') and (f.suffix!='.blend' or f.stem in {k for k,_,_ in plan}):
    with f.open('rb') as file:h.update(hashlib.file_digest(file,'sha256').digest())
 if opt.rebuild:h.update((ROOT/'delivery/Documentation/Ledger/Variants.json').read_bytes())
 h.update(str([plan,mode,opt.gpu,opt.rebuild,opt.silent,os.getenv('BLENDER'),os.getenv('TEMPLE_OCIO')]).encode())
 return h.hexdigest()[:14]

def photograph(plan,dest,opt,w):
 for k,a,z in plan:
  base=dest/k
  base.mkdir(exist_ok=True)
  model=base/(k+'.blend')
  command=['bash',str(ROOT/'studio/render'),k,'--batch','-f',f'{a}:{z}','-w',str(w),'-s',str(16 if opt.study else samples[k]),'--format','exr','-o',str(base)]
  if not opt.study:command+=stock(k)
  if not opt.gpu:command+=['--cpu']
  if opt.rebuild:
   variant=json.loads((ROOT/'delivery/Documentation/Ledger/Variants.json').read_text())[k]
   command+=['--save','--blend',str(model),'--variant',variant]
  else:command+=['--load','--blend',str(opt.stage/(k+'.blend'))]
  reserve(dest)
  result=subprocess.run(command,cwd=ROOT)
  if result.returncode==75:
   print('GPU in use. Run the same command again to continue.',file=sys.stderr)
   raise SystemExit(75)
  result.check_returncode()
  if not all((base/f'{k}_{i:04d}.exr').is_file() for i in range(a,z+1)):
   raise FileNotFoundError(k+' missing frames')

def print_movie(plan,dest,mode,w,h,mix):
 k,a,_=plan[0]
 offset=(starts[k]+a-1)*2000
 n=sum(z-i+1 for _,i,z in plan)
 args=opts(w,h,mode,-1,'medium')
 if mix:
  j=args.index('-map')
  clip=f'atrim=start_sample={offset}:end_sample={offset+n*2000},asetpts=N/SR/TB'
  args[j:j+4]=['-i',str(mix),'-map','0:v:0','-map','1:a:0','-af',clip,'-c:a','aac','-b:a','320k','-ar','48000','-ac','2','-sn']
 movie=dest/'take.mp4'
 part=dest/'.tmp_take.mp4'
 with subprocess.Popen(args+[str(part)],stdin=subprocess.PIPE,bufsize=1048576) as ff:
  try:
   for k,i,z in plan:
    print('Printing',k,i,z,flush=True)
    reserve(dest)
    for f in range(i,z+1):
     raw=grade(k,f,mode,negative=dest/k/f'{k}_{f:04d}.exr',dimensions=(w,h))
     if not np.isfinite(raw).all():raise ValueError((k,f))
     color=quantize(raw)
     if sys.byteorder!='little':color.byteswap(inplace=True)
     for c in (1,2,0):
      if ff.stdin.write(memoryview(np.ascontiguousarray(color[:,:,c])).cast('B'))!=w*h*2:
       raise IOError('Truncated frame')
   ff.stdin.close()
  except BaseException:
   ff.terminate()
   raise
  if ff.wait():raise RuntimeError('Encoder failed')
 stats=check(part,n,w,h,'h264' if mode=='daily' else 'hevc','yuv420p' if mode=='daily' else 'yuv420p10le')
 if mix:
  meta=json.loads(subprocess.check_output(['ffprobe','-v','error','-of','json','-select_streams','a:0','-show_streams',str(part)]))
  audio=meta['streams'][0]
  assert audio['sample_rate']=='48000' and abs(float(audio['duration'])-n/24.)<=.002
 part.replace(movie)
 write_data(dest/'take.json',dict(range=plan,mode=mode,audio=bool(mix),video=stats))
 print(movie,flush=True)
def main():
 p=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
 p.add_argument('shot')
 p.add_argument('--through',type=marks,help='End shot in edit order, inclusive')
 p.add_argument('--first',type=int,default=1,help='First local frame of the opening shot')
 p.add_argument('--last',type=int,help='Last local frame of the ending shot')
 p.add_argument('--study',action='store_true',help='896 × 504, 16 samples, H.264')
 src=p.add_mutually_exclusive_group()
 src.add_argument('--rebuild',action='store_true',help='Build a new scene from the saved recipe')
 src.add_argument('--stage',type=Path,default=ROOT/'delivery/Blender',help='Read Sxx.blend scenes from this directory')
 p.add_argument('--gpu',action='store_true',help='OptiX on an available GPU')
 p.add_argument('--silent',action='store_true',help='Leave out the 48 kHz film mix')
 p.add_argument('--plan',action='store_true',help='List the shots and exit before rendering')
 o=p.parse_args()
 o.stage=o.stage.expanduser().resolve()
 try:plan=itinerary(o.shot,o.through,o.first,o.last)
 except (ValueError,argparse.ArgumentTypeError) as e:p.error(str(e))
 mode,w,h=('daily',896,504) if o.study else ('master',3840,2160)
 n=sum(z-i+1 for _,i,z in plan)
 print(plan,n,'frames at 24 fps',w,h,flush=True)
 if o.plan:return
 mix=None if o.silent else ROOT/'delivery/Film/Temple_at_Dusk_Soundscape.wav'
 if mix and not mix.is_file():p.error('Provide Soundscape.wav or use --silent')
 dest=ROOT/'work'/'takes'/(plan[0][0]+'_'+mode+'_'+version(plan,mode,o))
 dest.mkdir(parents=True,exist_ok=True)
 print(dest,flush=True)
 with (dest/'.hold').open('w') as lock:
  fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
  photograph(plan,dest,o,w)
  print_movie(plan,dest,mode,w,h,mix)
if __name__=='__main__':main()

