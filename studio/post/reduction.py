"""Make viewing copies straight from the graded RGB16, never through a 4:2:0 proxy.

Needs the same source EXRs as cut.py, plus the approved UHD reel receipts.
    python studio/post/reduction.py 1-4,7-9
    python studio/post/reduction.py all --join
Use --join-only after all 26 reels are ready. master.py master makes the UHD.
"""
from master import *
from tempfile import TemporaryFile
import re
cv.setNumThreads(1)

home=ROOT/'work/cut/rgb16'
source=ROOT/'work/cut/master'
editions=('HD','TC')
size=(1920,1080)
def hashfile(path):
 with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()
def clocked(entry,width,height,from_rgb=True):
 mat='min=gbr:rin=full:m=709:' if from_rgb else ''
 return entry+f'zscale={mat}w={width}:h={height}:filter=spline36:d=error_diffusion:r=limited:c=left,format=yuv420p,setsar=1'
def encode_options(s,view,n=2):
 hd=view=='HD'
 base=['-an','-sn','-dn','-c:v','libx264','-preset','slow' if hd else 'medium',
       '-crf','14.2' if hd else '16.4','-profile:v','high','-g','96','-bf','3',
       '-sc_threshold','0','-threads',str(n),'-pix_fmt','yuv420p',
       '-x264-params','aq-mode=3:aq-strength=0.89:rc-lookahead=30:deblock=-1,-1:open-gop=0']
 if s in ('S06','S13'):base+=['-force_key_frames','0,4']
 return base+REC709+['-movflags','+faststart','-video_track_timescale','24000']
def pipe_frames(s,start,stop,stream,receipt):
 prev=None;maximum=0.
 for f in range(start,stop+1):
  im=grade(s,f,'master')
  actual,prev=inspect(im,prev)
  expected=receipt['metrics'][f-1]
  error=np.max(np.abs(np.subtract(actual[:8],expected[:8])))
  if not np.isfinite(error) or error>.00011:raise ValueError(f'Plate changed {s} {f} {error}')
  maximum=max(maximum,error)
  data=quantize(im)
  del im
  if sys.byteorder!='little':data.byteswap(inplace=True)
  for c in (1,2,0):
   stream.write(memoryview(np.ascontiguousarray(data[:,:,c])).cast('B'))
  del data
  if f==start or f==stop or f%36==0:print('RGB16',s,f,'/',stop,round(float(maximum),8),flush=True)
 return float(maximum)
def recipe_hash(s):
 data=hashlib.sha256()
 for leaf in ['reduction.py','master.py','markers.py','stock.py','develop.py','finish.cc','cut.py']:
  data.update(Path(__file__).with_name(leaf).read_bytes())
 if s=='S07':
  for leaf in ['windows.py','dawn.npz','lamp.npz']:data.update(Path(__file__).with_name(leaf).read_bytes())
 data.update((ROOT/'studio/shots.csv').read_bytes())
 return data.hexdigest()
def identify(s):
 ticket=json.loads((source/(s+'.json')).read_bytes())
 assert ticket['shot']==s and ticket['inFrame']==1 and ticket['outFrame']==shots[s] and len(ticket['metrics'])==shots[s]
 video=source/(s+'.mp4')
 if video.stat().st_size!=ticket['bytes']:raise ValueError('Reel not finished '+s)
 return ticket,dict(shot=s,program=recipe_hash(s),start=starts[s],length=shots[s],UHD=hashfile(video),source_stamp=ticket['stamp'])
def valid(s,ref):
 rec=home/(s+'.json')
 if not rec.exists():return False
 data=json.loads(rec.read_bytes())
 if data['basis']!=ref:return False
 for v in editions:
  p=home/v/(s+'.mp4')
  if not p.is_file() or hashfile(p)!=data['result'][v]['sha256']:return False
 return True
def print_down(s,first=1,last=None,trial=None,threads=2):
 end=last or shots[s]
 assert 1<=first<=end<=shots[s]
 if not trial:assert first==1 and end==shots[s]
 ticket,basis=identify(s)
 if not trial and valid(s,basis):
  print('Unchanged',s,flush=True);return
 n=end-first+1
 out=home if not trial else Path(trial)
 out.mkdir(exist_ok=True,parents=True)
 if shutil.disk_usage(out).free<45<<30:raise OSError('Disk reserve')
 dest={v:out/v/(s+'.mp4') for v in editions}
 temp={v:p.with_name('.printing_'+p.name) for v,p in dest.items()}
 for p in dest.values():p.parent.mkdir(exist_ok=True)
 t0=time.monotonic()
 with TemporaryFile('w+b',dir=out) as bars:
  for i,b in enumerate(gutter(only=s),1):
   if first<=i<=end:bars.write(b.tobytes())
  assert bars.tell()==n*1920*72*3
  bars.seek(0)
  hd_filter=clocked('[hd]',1920,1080)
  tc_filter=clocked('[tc]',1792,1008)
  chain=('[0:v]split=2[hd][tc];'+hd_filter+'[flat];'+tc_filter+',pad=1920:1008:64:0:color=0x0a1016[body];'
          '[1:v]format=gbrp,zscale=min=gbr:rin=full:m=709:r=limited:f=spline36:c=left,format=yuv420p,setsar=1[edge];'
          '[body][edge]vstack=inputs=2:shortest=1[review]')
  if trial:chain=chain.replace('[flat];','[flat0];[flat0]split=2[flat][lossless];')
  cmd=BASE+['-f','rawvideo','-pix_fmt','gbrp16le','-s:v','3840x2160','-r','24','-i','pipe:0',
            '-f','rawvideo','-pix_fmt','rgb24','-s:v','1920x72','-r','24','-i','pipe:'+str(bars.fileno()),
            '-filter_complex',chain]
  for view,name in [('HD','[flat]'),('TC','[review]')]:
   cmd+=['-map',name]+encode_options(s,view,threads)+[str(temp[view])]
  if trial:cmd+=['-map','[lossless]','-c:v','rawvideo','-threads','1','-pix_fmt','yuv420p','-f','rawvideo',str(out/(s+'.yuv'))]
  with subprocess.Popen(cmd,pass_fds=(bars.fileno(),),stdin=subprocess.PIPE,bufsize=2<<20) as proc:
   try:
    error=pipe_frames(s,first,end,proc.stdin,ticket)
    proc.stdin.close()
   except BaseException:
    proc.terminate();raise
   if proc.wait():raise OSError('Reduction failed')
 status={}
 for view,p in temp.items():
  info=check(p,n,*size,'h264','yuv420p')
  assert info['color_space']=='bt709' and info['time_base']=='1/24000'
  status[view]=dict(sha256=hashfile(p),config=check_config(p),bytes=p.stat().st_size,video=info)
 run=round(time.monotonic()-t0,3)
 for view,p in temp.items():p.replace(dest[view])
 write_data(out/(s+'.json'),dict(basis=basis,result=status,first=first,last=end,drift=error,seconds=run))
 print('Direct',s,n,'HD and TC',run,'s',status['HD']['bytes'],status['TC']['bytes'],flush=True)

def join(views=editions,selection=None,trial=None):
 ids=selection or list(shots)
 root=Path(trial) if trial else home
 if not trial:
  if selection:raise ValueError('A partial assembly must use a test folder')
  for s in ids:
   _,basis=identify(s)
   if not valid(s,basis):raise RuntimeError('Reprint the changed shot '+s)
  check(master,frames,3840,2160,'hevc','yuv420p10le',decode=False)
 for view in views:
  assert view in editions
  target=root/view
  full=hd if view=='HD' else review
  out=root/(view+'_study.mp4') if trial else full
  out.parent.mkdir(parents=True,exist_ok=True)
  lines=['ffconcat version 1.0'];configs=set();N=0
  for s in ids:
   path=target/(s+'.mp4')
   stamp=json.loads((root/(s+'.json')).read_bytes())
   count=stamp['last']-stamp['first']+1
   assert trial or count==shots[s]
   configs.add(check_config(path))
   N+=count
   lines.extend(['file '+path.name,'duration %.9f'%(count/24.)])
  if len(configs)!=1 or any(not v for v in configs):raise ValueError(configs)
  spec=target/'edit.ffconcat'
  spec.write_text('\n'.join(lines)+'\n',encoding='ascii')
  tmp=out.with_name('.finishing_'+out.name)
  cmd=BASE+['-f','concat','-safe','1','-i',str(spec)]
  if not trial:
   cmd+=['-i',str(master)]
   if view=='TC':cmd+=['-f','ffmetadata','-i',str(markers.metadata())]
  cmd+=['-map','0:v:0','-c:v','copy','-tag:v','avc1']
  if not trial:cmd+=['-map','1:a:0','-c:a','copy']
  cmd+=['-map_chapters','2' if not trial and view=='TC' else '-1','-sn','-dn']+TAG+[str(tmp)]
  subprocess.run(cmd,check=True)
  finish(tmp,out,N,*size,'h264','yuv420p',not trial)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('shots',nargs='?',default='all')
 p.add_argument('--join-only',action='store_true')
 p.add_argument('--join',action='store_true')
 p.add_argument('--threads',type=int,default=2,choices=[1,2,3,4])
 p.add_argument('--ram',type=float,default=0.,help='Wait for this much available RAM in GiB on Linux before each print')
 args=p.parse_args()
 if not args.join_only:
  for k in shotlist(args.shots):
   if args.ram:
    stat=Path('/proc/meminfo');deadline=time.monotonic()+7200.
    while float(re.search(r'MemAvailable:\s+(\d+)',stat.read_text()).group(1))/1048576<args.ram:
     if time.monotonic()>deadline:raise SystemExit('RAM reserve')
     time.sleep(15.)
   print_down(k,threads=args.threads)
 if args.join or args.join_only:join()

