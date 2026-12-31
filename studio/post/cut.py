"""Grade and encode one reel at a time. All dimensions are verified against source
EXRs. A reel is complete only when ffprobe has decoded the expected frame count.
Usage from the project root with the Python environment in requirements.txt.
"""
from stock import *
import argparse,hashlib,shlex
from collections import OrderedDict

rows=list(csv.DictReader((ROOT/'studio/shots.csv').open(encoding='utf-8-sig')))
shots=OrderedDict((r['id'],round(float(r['seconds'])*24)) for r in rows)
starts=dict(zip(shots,np.cumsum([0,*list(shots.values())[:-1]]).tolist()))
frames=sum(shots.values())
def slug(n):return 'S%02d'%int(str(n).upper().lstrip('S'))
def shotlist(text):
 if text=='all':return list(shots)
 out=[]
 for t in text.split(','):
  if '-' in t:
   p,q=t.split('-');out.extend(slug(n) for n in range(int(p.lstrip('S')),int(q.lstrip('S'))+1))
  else:out.append(slug(t))
 assert all(i in shots for i in out)
 return out
def tc(f):return '%02d:%02d:%02d:%02d'%(f//86400,f//1440%60,f//24%60,f%24)
def write_data(p,arr):
 p.parent.mkdir(exist_ok=True,parents=True)
 tmp=p.with_name('.'+p.name+'.tmp')
 tmp.write_text(json.dumps(arr,ensure_ascii=False,indent=1,allow_nan=False)+'\n')
 tmp.replace(p)
def cvsave(p,bgr,opts=[]):
 p.parent.mkdir(exist_ok=True,parents=True)
 tmp=p.with_name('.tmp_'+p.name)
 if not cv.imwrite(str(tmp),bgr,opts):raise OSError(str(p))
 tmp.replace(p)
def meta(path,decode=True):
 cmd=['ffprobe','-v','error','-select_streams','v:0','-show_streams','-show_format','-of','json']
 if decode:cmd.extend(['-threads','2','-count_frames'])
 t=subprocess.run(cmd+[str(path)],capture_output=True,text=True,check=True)
 if t.stderr.strip():raise RuntimeError(t.stderr[:2000])
 return json.loads(t.stdout)
def check(path,N,w,h,codec=None,pix=None,decode=True):
 data=meta(path,decode);s=data['streams'][0]
 assert (s['width'],s['height'])==(w,h),s
 assert s['avg_frame_rate']=='24/1',s['avg_frame_rate']
 assert int(s['nb_frames'])==N
 if decode:assert int(s['nb_read_frames'])==N
 if codec:assert s['codec_name']==codec
 if pix:assert s['pix_fmt']==pix
 assert abs(float(s['duration'])-N/24)<.0006
 return {k:s[k] for k in ('codec_name','codec_tag_string','pix_fmt','color_space','color_transfer','color_range','color_primaries','width','height','duration','time_base','nb_frames','avg_frame_rate','bit_rate') if k in s}
def src(s,f,mode):
 root=ROOT/('work/preview/anim' if mode=='daily' else 'work/render/'+s)
 return root/('%s_%04d.exr'%(s,f))
# Printing decisions. Short sequences always share the same stock throughout a shot.
LOOK={}
def grade(s,f,mode='master',grain=None,negative=None,dimensions=None):
 p=negative or src(s,f,mode)
 x=linear(p)
 w,h=(896,504) if mode=='daily' else (3840,2160)
 if dimensions is not None and mode=='daily':
  w,h=dimensions
  if w*9!=16*h or min(w,h)<144 or w%2 or h%2:raise ValueError('Daily must be 16 by 9 and have even pixel dimensions')
 if x.shape!=(h,w,3):raise ValueError('%s wrong size, got %s'%(p,str(x.shape)))
 return process(x,s,f,LOOK.get(s,2),grain=grain if grain is not None else (.0017 if mode=='daily' else .00385))
def inspect(im,prev):
 x=cv.resize(im,(384,216),interpolation=cv.INTER_AREA)
 g=cv.transform(x,np.array([[.2126,.7152,.0722]],'f'))
 avg,std=cv.meanStdDev(g)
 lo,mi,hi=np.percentile(g,(.15,50,99.85))
 y8=np.rint(g*255).astype('uint8')
 sharp=cv.Laplacian(g,cv.CV_32F)
 if prev is None:d=0;maxd=0;dmean=0
 else:
  rel=cv.absdiff(g,prev)
  d=rel.mean();maxd=np.quantile(rel,.985);dmean=g.mean()-prev.mean()
 return [round(float(u),7) for u in (avg.item(),std.item(),lo,mi,hi,(g<.015).mean(),(g>.99).mean(),sharp.std(),d,maxd,dmean)],g
def opts(w,h,mode,crf,preset):
 high=mode!='daily'
 quality=crf if crf>=0 else (13.4 if high else 14.2)
 colors='-color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -chroma_sample_location left'.split()
 base=['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-threads','2','-filter_threads','2','-f','rawvideo','-pix_fmt','gbrp16le','-s:v',f'{w}x{h}','-r','24','-i','pipe:0','-map','0:v:0','-an','-sn','-dn']
 pix='yuv420p10le' if high else 'yuv420p'
 vf='zscale=min=gbr:rin=full:m=709:r=limited:filter=spline36:c=left:d=error_diffusion,format='+pix+',setsar=1'
 cmd=base+['-vf',vf]+colors
 if high:
  par='log-level=error:pools=3:frame-threads=2:wpp=1:numa-pools=3:open-gop=0:scenecut=0:keyint=192:min-keyint=12:rc-lookahead=22:aq-mode=3:aq-strength=0.89:psy-rd=1.47:psy-rdoq=1.52:qcomp=0.709:deblock=-1,-1:repeat-headers=0'
  cmd+=['-c:v','libx265','-preset',preset,'-crf',str(quality),'-x265-params',par,'-tag:v','hvc1']
 else:
  cmd+=['-c:v','libx264','-threads','3','-preset','veryfast','-crf',str(quality),'-g','192','-keyint_min','12','-sc_threshold','0']
 return cmd+['-video_track_timescale','24000','-movflags','+faststart']
def render_shot(s,mode='master',force=False,crf=-1,preset='medium',tag='',span=None,save=True):
 n=shots[s]
 high=mode!='daily'
 w,h=(3840,2160) if high else (896,504)
 start,stop=span or (1,n)
 if not 1<=start<=stop<=n:raise ValueError((start,stop,n))
 length=stop-start+1
 if span and not tag:raise ValueError('Use a unique test tag for a partial encode')
 folder=ROOT/'work/cut'/(mode+('_'+tag if tag else ''))
 folder.mkdir(parents=True,exist_ok=True)
 reel=folder/(s+'.mp4');receipt=reel.with_suffix('.json')
 tmp=folder/('.tmp_'+s+'.mp4')
 params=opts(w,h,mode,crf,preset)
 paths=[src(s,f,mode) for f in range(start,stop+1)]
 missing=[p.stem for p in paths if not p.is_file()]
 if missing:raise FileNotFoundError('Missing %d frames from %s. First: %s'%(len(missing),s,missing[:2]))
 if shutil.disk_usage(folder).free<45*(1<<30):raise OSError('Disk reserve reached')
 sign=hashlib.sha256((str([s,mode,start,stop,recipe(s,start,LOOK.get(s,2)),params])+str([(p.stat().st_size,p.stat().st_mtime_ns) for p in paths])).encode()).hexdigest()
 if s=='S07':
  for name in ('windows.py','dawn.npz','lamp.npz'):
   sign=hashlib.sha256(sign.encode()+Path(__file__).with_name(name).read_bytes()).hexdigest()
 if not force and receipt.exists() and reel.exists():
  prev=json.loads(receipt.read_text())
  if prev.get('stamp')==sign and reel.stat().st_size==prev['bytes']:
   print(s,'already checked',mode,flush=True)
   return reel
 t0=time.monotonic()
 metrics=[];prev=None
 print(s,mode,start,stop,w,h,'frames from',paths[0].parent,'->',reel,flush=True)
 jpegs=ROOT/'work/preview'/('contact' if high else 'screen')
 if tag:jpegs=jpegs.with_name(jpegs.name+'_'+tag)
 with subprocess.Popen(params+[str(tmp)],stdin=subprocess.PIPE,bufsize=1048576) as mux:
  try:
   for f in range(start,stop+1):
    im=grade(s,f,mode)
    st,prev=inspect(im,prev)
    if not np.isfinite(st).all():raise ValueError('Bad grade')
    metrics.append(st)
    if save:
     if high:
      m=cv.resize(im,(960,540),interpolation=cv.INTER_AREA)
      cvsave(jpegs/('%s_%04d.jpg'%(s,f)),np.rint(m[:,:,::-1]*255).astype('uint8'),[cv.IMWRITE_JPEG_QUALITY,97])
     else:cvsave(jpegs/('%s_%04d.png'%(s,f)),np.rint(im[:,:,::-1]*255).astype('uint8'),[cv.IMWRITE_PNG_COMPRESSION,2])
    out=quantize(im)
    if sys.byteorder!='little':out.byteswap(inplace=True)
    for c in (1,2,0):
     payload=memoryview(np.ascontiguousarray(out[:,:,c])).cast('B')
     if mux.stdin.write(payload)!=w*h*2:raise IOError('short pipe')
    del im,out,payload
    if f==start or f%12==0 or f==stop:
     print('%s %d/%d elapsed %.2f s, %.3f s/frame, mean %.3f MAD %.3f'%(s,f,stop,time.monotonic()-t0,(time.monotonic()-t0)/(f-start+1),st[0],st[-3]),flush=True)
   mux.stdin.close()
  except BaseException:
   mux.terminate();raise
  if mux.wait()!=0:raise RuntimeError(str(tmp))
 stats=check(tmp,length,w,h,'hevc' if high else 'h264','yuv420p10le' if high else 'yuv420p')
 result=dict(shot=s,inFrame=start,outFrame=stop,stamp=sign,bytes=tmp.stat().st_size,
  encoding=params,grade=recipe(s,start,LOOK.get(s,2)),timing=round(time.monotonic()-t0,3),
  video=stats,fields='Y std p0015 median p9985 foot shoulder sharpness mad p985dy offset'.split(),metrics=metrics)
 tmp.replace(reel)
 write_data(receipt,result)
 print('CHECKED',reel,stats,'seconds',result['timing'],flush=True)
 return reel
def photo(s,f,path,grain=None,negative=None):
 im=grade(s,f,'master',grain,negative)
 q=quantize(im)
 # Embed the standard colour space in the RGB16 still without reducing precision.
 import zlib,struct
 pic=cv.imencode('.png',np.ascontiguousarray(q[:,:,::-1]),[cv.IMWRITE_PNG_COMPRESSION,5])[1].tobytes()
 def chunk(k,b):
  return struct.pack('>I',len(b))+k+b+struct.pack('>I',zlib.crc32(k+b))
 assert pic[12:16]==b'IHDR' and pic[24]==16 and pic[25]==2
 body=pic[:33]+chunk(b'sRGB',b'\x00')+chunk(b'gAMA',struct.pack('>I',45455))+pic[33:]
 tmp=path.with_name('.tmp_'+path.name)
 path.parent.mkdir(exist_ok=True,parents=True)
 tmp.write_bytes(body)
 test=cv.imread(str(tmp),cv.IMREAD_UNCHANGED)
 assert test is not None and test.dtype==np.uint16 and np.array_equal(test[:,:,::-1],q)
 tmp.replace(path)
 print('PHOTO',s,f,path,len(body),flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument('shots',help='e.g. 1,3-5,7 or all')
 a.add_argument('--daily',action='store_true')
 a.add_argument('--force',action='store_true')
 a.add_argument('--tag',default='')
 a.add_argument('--preset',default='medium')
 a.add_argument('--crf',type=float,default=-1)
 a.add_argument('--no-screen',action='store_true')
 a.add_argument('--span',nargs=2,type=int,metavar=('FIRST','LAST'))
 a.add_argument('--poster',type=int)
 args=a.parse_args()
 for s in shotlist(args.shots):
  if args.poster:photo(s,args.poster,ROOT/'delivery/Stills'/('%s_%04d.png'%(s,args.poster)))
  else:render_shot(s,'daily' if args.daily else 'master',args.force,args.crf,args.preset,args.tag,args.span,not args.no_screen)

