"""North Light. One take in the linked stage. 24 fps.
The camera data in Ledger/NorthLight.csv comes from qa/route_index.py.
Use 'study' to make a nonuniform sample, 'proof' for a contact print,
'negative' for the uninterrupted version, 'develop' and then 'release'.
Separate output directories keep film frames and proof frames distinct.
"""
from cut import *
import wave,sys
sys.path.insert(0,str(ROOT/'studio'))
from northline import SHIFT,CHAPTERS,FRAME_COUNT
from contextlib import suppress

TITLE='North Light'
BASE='NorthLight'
CAMERA=SHIFT
ROOTDIR=ROOT/'work/trajectory'
SOURCE=ROOT/'delivery/Blender/NorthLight.blend'
BOOK=ROOT/'delivery/Documentation/Ledger'
RUN=ROOTDIR/'print'
FPS=24
LENGTH=FRAME_COUNT
LAST=LENGTH//FPS
STUDY=(1,2,3,78,137,230,312,409,507,604,701,920,1137,1342,1474,1571,1758,1846,1967,2105,
       2291,2434,2578,2753,2845,2921,3012,3108,3172,3290,3408,3528,3616,3696)
ISO=[(1,.108),(48,-.12),(113,-.149),(226,.027),(427,.092),(764,.02),(917,.105),
     (1215,.112),(1518,.31),(1663,.362),(1845,.497),(2015,.459),(2325,.478),
     (2565,.663),(2655,.594),(2836,.442),(2955,.342),(3144,.223)]

# Additional compensation on the film clock at the thresholds. The
# geometric survey and the travelling camera follow different time bases.
DOORS=[(1,0.),(1530,0.),(1755,.035),(1846,-.022),(1967,-.131),
       (2120,-.151),(2248,-.112),(2434,-.023),(2547,.145),
       (2650,.153),(2820,.115),(3030,.049),(3260,.011),(3696,-.014)]
@lru_cache(None)
def track():
 data=np.genfromtxt(BOOK/'NorthLight.csv',delimiter=',',skip_header=1)
 assert data.shape==(LENGTH,8) and (data[:,0]==np.arange(1,LENGTH+1)).all()
 assert np.min(np.diff(data[:,1]))>-.0001 and data[-1,1]==3144
 return data

@lru_cache(None)
def curves(corrected=True):
 x,ev=zip(*ISO)
 times=track()[:,1]
 z=np.interp(times,x,ev)
 if corrected:
  p,v=zip(*DOORS);z+=np.interp(np.arange(1,LENGTH+1),p,v)
 k=np.arange(-99,100,dtype=float);w=np.exp(-.5*(k/24.)**2)
 f=np.convolve(np.pad(z,len(k)//2,mode='edge'),w/w.sum(),'valid')
 assert len(f)==LENGTH
 return f

def negative(folder,f):return folder/('S03_%04d.exr'%f)
def sourcecheck(a):
 p=a.path/'print.json'
 width=a.w
 opts=dict(space=[width,width*9//16],samples=a.s,minimum=a.minimum,threshold=a.noise_target,
           model='delivery/Blender/'+SOURCE.name,camera=CAMERA,clock=LENGTH,
           release_frames=FPS,files={})
 for name in ['NorthLight','S02','S24','S05','S07']:
  f=SOURCE.with_name(name+'.blend')
  with f.open('rb') as src:opts['files'][name]=hashlib.file_digest(src,'sha256').hexdigest()
 if p.is_file():
  if json.loads(p.read_bytes())!=opts:raise ValueError('Previous settings differ. Use a new --path.')
 else:
  if any(a.path.glob('*.exr')):raise ValueError('Unmarked negatives exist in this directory')
  write_data(p,opts)

def render(a):
 sample=a.job=='study'
 sourcecheck(a)
 first,last=a.first,a.last
 assert 0<first<=last<=LENGTH
 schedule=[f for f in (STUDY if sample else range(first,last+1)) if first<=f<=last]
 if not schedule:return
 missing=[f for f in schedule if not negative(a.path,f).is_file()]
 if not missing:
  print('Already on disk',len(schedule),flush=True)
  return
 if shutil.disk_usage(a.path).free<(45<<30):raise OSError('Disk reserve')
 spec=','.join(str(x) for x in schedule) if sample else str(first)+':'+str(last)
 cmd=['bash',str(ROOT/'studio/render'),'S03','--batch','--load','--blend',str(SOURCE),'--camera',CAMERA,
      '--format','exr','-w',str(a.w),'-s',str(a.s),'--minimum',str(a.minimum),
      '--noise-target',str(a.noise_target),'-f',spec,'-o',str(a.path)]
 if not a.gpu:cmd+=['--cpu']
 print('Need',len(missing),'of',len(schedule),'positions.',flush=True)
 status=subprocess.run(cmd,cwd=ROOT).returncode
 if status:raise SystemExit(status)
 for f in schedule:
  if not negative(a.path,f).is_file():raise FileNotFoundError(str(f))

def smoothstep(t):
 k=float(np.clip(t,0,1))
 return k*k*(3.-2.*k)

def filtration(f):
 """Linear RGB printer lights. A continuous cool correction on the apron
 retreats over the threshold. Keep some of the window colour on the gold
 and leave the light inside the shuttle as metered. Match the listening book."""
 yard=smoothstep((f-55)/316.)*smoothstep((1760-f)/371.)
 hall=smoothstep((f-1200)/601.)*smoothstep((2820-f)/515.)
 mix=yard+.29*hall+.213*smoothstep((f-2380)/330.)
 return np.exp2(np.asarray((-.245,.044,.602),dtype='f')*mix)

# An optical grad on the lower part of the image in the west corridor.
# Distance from the top is normalized by the physical gate. R, G and B
# share a single multiplier. Hue is preserved before the print transform.
WEST_GRAD=dict(enter=2550,full=2723,leave=2888,out=2989,
               begin=.531,end=.917,stops=1.992,knee=.151)

def west_weight(f):
 g=WEST_GRAD
 return smoothstep((f-g['enter'])/(g['full']-g['enter']))*smoothstep((g['out']-f)/(g['out']-g['leave']))

@lru_cache(8)
def west_rows(h):
 g=WEST_GRAD
 y=np.clip((np.arange(h,dtype='f')+.5-h*g['begin'])/(h*(g['end']-g['begin'])),0.,1.)
 return (y*y*(3.-2.*y))[:,None]

def incidence(rgb,f):
 a=cv.transform(rgb,np.diag(filtration(f)))
 weight=west_weight(f)
 if not weight:return a
 g=WEST_GRAD
 L=np.maximum(0.,cv.transform(a,np.array([[.2126,.7152,.0722]],'f')))
 ev=-weight*west_rows(a.shape[0])*(g['stops']*L/(g['knee']+L))
 return a*np.exp2(ev[:,:,None])

def print_lights():
 table=np.asarray([filtration(i) for i in range(1,LENGTH+1)],dtype='<f4')
 return dict(before='film response',space='linear RGB',frames=LENGTH,
        coefficients=[-.245,.044,.602],columns='red, green, blue, float32 LE',
        sha256=hashlib.sha256(table.tobytes()).hexdigest(),
        largest_step=float(np.max(abs(np.diff(table,axis=0)))),
        downward_grad=WEST_GRAD,
        grad_weight_sha256=hashlib.sha256(np.asarray([west_weight(f) for f in range(1,LENGTH+1)],dtype='<f4').tobytes()).hexdigest())

def picture(folder,f,screen=False,trim=0.,filtered=True):
 p=negative(folder,f)
 original=linear(p)
 if filtered:original=incidence(original,f)
 h,w,c=original.shape
 assert w*9==h*16 and c==3
 ev=float(curves()[f-1])+trim
 im=process(original,'S03',f,2,trim=ev-expose('S03'),fade=False,grain=.00215,ca=.31,principal=False)
 if screen:im*=smoothstep((f-1)/19.)*smoothstep((LENGTH-f)/43.)
 return im

def proof(a):
 dest=a.path.parent/('look'+a.label)
 dest.mkdir(exist_ok=True,parents=True)
 prev=None
 print('frame metres survey EV mean sd low high black white')
 for f in range(a.first,a.last+1):
  path=negative(a.path,f)
  if not path.is_file():continue
  im=picture(a.path,f,trim=a.trim)
  stats,prev=inspect(im,prev)
  _,base,m,*_=track()[f-1]
  print('%04d %6.1f %6.1f %5.2f '%(f,m,base,curves()[f-1]+a.trim),' '.join('%.4f'%v for v in stats[:7]),flush=True)
  cvsave(dest/('North_%04d.png'%f),np.rint(np.clip(im[:,:,::-1]*255,0,255)).astype('uint8'))
def sign(params):
 return hashlib.sha256(json.dumps(params).encode()).hexdigest()

def develop_film(a):
 info=json.loads((a.path/'print.json').read_bytes())
 w,h=info['space']
 start,last=a.first,a.last
 n=last-start+1
 full=n==LENGTH
 settings=opts(w,h,'daily',13.3,'slow')
 settings[settings.index('veryfast')]='medium'
 settings[settings.index('-g')+1]='96'
 stamp=BASE if full else 'Sample_%04d_%04d'%(start,last)
 partial=a.path.parent/(stamp+'.incoming.mp4')
 final=partial.with_name(stamp+'.mp4')
 if not full and a.follow:raise ValueError('Follow is intended for a full take')
 refs=a.path.parent/'scans'
 t0=time.monotonic()
 prev=None
 metrics=[]
 with subprocess.Popen(settings+[str(partial)],stdin=subprocess.PIPE,bufsize=1048576) as mux:
  try:
   for f in range(start,last+1):
    path=negative(a.path,f)
    if a.follow:
     t=time.monotonic()
     while not path.is_file():
      if time.monotonic()-t>2400:raise TimeoutError('No new image in 40 minutes')
      time.sleep(6)
    im=picture(a.path,f,full)
    assert im.shape==(h,w,3),[path,im.shape]
    stats,prev=inspect(im,prev)
    metrics.append([f,float(curves()[f-1]),*stats])
    assert np.isfinite(stats).all()
    if f%8==1 or stats[-1]>.08:
     small=cv.resize(im,(512,288),interpolation=cv.INTER_AREA)
     cvsave(refs/('North_%04d.jpg'%f),np.rint(small[:,:,::-1]*255).astype('uint8'),[cv.IMWRITE_JPEG_QUALITY,94])
    out=quantize(im)
    if sys.byteorder!='little':out.byteswap(inplace=True)
    for c in (1,2,0):
     if mux.stdin.write(memoryview(np.ascontiguousarray(out[:,:,c])).cast('B'))!=w*h*2:raise IOError('short pipe')
    if f%96==0 or f in (start,last):
     print(f,'of',last,'at',round(time.monotonic()-t0,2),'luma',round(stats[0],4),flush=True)
   mux.stdin.close()
  except BaseException:
   with suppress(OSError):mux.kill()
   raise
 if mux.returncode:raise ValueError('Encoding failed')
 receipt=check(partial,n,w,h,'h264','yuv420p')
 partial.replace(final)
 with final.with_suffix('.csv').open('w',newline='') as file:
  table=csv.writer(file)
  table.writerow('index ev mean dev low median high toe clip acuity mad p98 step'.split());table.writerows(metrics)
 write_data(final.with_suffix('.json'),dict(start=start,last=last,image=receipt,source=info,exposure=ISO,thresholds=DOORS,filtration=print_lights(),unit='SDR 709'))
 print('Mean luma',np.mean(np.asarray(metrics)[:,2]),'frames',n)
 print(final)

def release(a):
 folder=a.path.parent
 src=folder/(BASE+'.mp4')
 sound=ROOT/'delivery/Film'/(BASE+'.wav')
 info=json.loads(src.with_suffix('.json').read_text())
 assert info['start']==1 and info['last']==LENGTH and info['source']['camera']==CAMERA
 assert info['filtration']==print_lights()
 for key,identity in info['source']['files'].items():
  with SOURCE.with_name(key+'.blend').open('rb') as fp:
   if hashlib.file_digest(fp,'sha256').hexdigest()!=identity:raise ValueError('Geometry differs from recorded take: '+key)
 w,h=info['source']['space']
 check(src,LENGTH,w,h,'h264','yuv420p')
 with wave.open(str(sound),'rb') as wav:
  assert (wav.getnframes(),wav.getsampwidth(),wav.getframerate(),wav.getnchannels())==(LENGTH*2000,3,48000,2)
 book=[';FFMETADATA1','title=北门回声　North Light','album=塔影将暮']
 for (f,title),end in zip(CHAPTERS,[v[0] for v in CHAPTERS[1:]]+[LENGTH+1]):
  book.extend(['[CHAPTER]','TIMEBASE=1/24','START='+str(f-1),'END='+str(end-1),'title='+title])
 slate=folder/'NorthLight.ffmetadata';slate.write_text('\n'.join(book)+'\n')
 stage=folder/'NorthLight.check.mp4'
 cmd=['ffmpeg','-hide_banner','-y','-loglevel','error','-nostdin','-threads','2','-i',src,'-i',sound,
      '-f','ffmetadata','-i',slate,'-map','0:v:0','-map','1:a:0','-map_metadata','2','-map_chapters','2',
      '-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-ac','2','-movflags','+faststart',
      '-video_track_timescale','24000',stage]
 subprocess.run(cmd,check=True)
 detail=check(stage,LENGTH,w,h,'h264','yuv420p')
 data=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-show_chapters','-of','json',stage]))
 audio=next(st for st in data['streams'] if st.get('codec_type')=='audio')
 assert audio['sample_rate']=='48000' and audio['channels']==2 and abs(float(audio['duration'])-LAST)<.003
 assert len(data['chapters'])==len(CHAPTERS)
 for v,(f,title) in zip(data['chapters'],CHAPTERS):
  assert abs(float(v['start_time'])-(f-1)/FPS)<.002 and v['tags']['title']==title
 target=ROOT/'delivery/Film'/src.name
 if target.exists() and not a.replace:raise FileExistsError(target)
 stage.replace(target)
 with sound.open('rb') as fp:score=hashlib.file_digest(fp,'sha256').hexdigest()
 write_data(BOOK/'Passage.json',dict(picture=detail,chapters=CHAPTERS,source=info['source'],ev=ISO,thresholds=DOORS,filtration=info['filtration'],audio_sha256=score))
 print(target,detail)

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('job',choices=['study','proof','negative','develop','release','plan'])
 p.add_argument('--path',type=Path,default=RUN)
 p.add_argument('--gpu',action='store_true')
 p.add_argument('--follow',action='store_true')
 p.add_argument('--replace',action='store_true')
 p.add_argument('--label',default='')
 p.add_argument('--trim',type=float,default=0.)
 p.add_argument('--first',type=int,default=1);p.add_argument('--last',type=int,default=LENGTH)
 p.add_argument('-w',default=1920,type=int);p.add_argument('-s',default=56,type=int)
 p.add_argument('--minimum',default=10,type=int);p.add_argument('--noise-target',type=float,default=.019)
 args=p.parse_args()
 assert 0<args.first<=args.last<=LENGTH and args.w%32==0
 args.path=args.path.resolve()
 if not args.path.is_relative_to(ROOT/'work'):raise ValueError('Use a path below work')
 args.path.mkdir(exist_ok=True,parents=True)
 cv.setNumThreads(2)
 if args.job=='plan':
  for i in STUDY:print('%d %4.1f %5.3f'%(i,track()[i-1,2],curves()[i-1]))
 elif args.job=='proof':proof(args)
 elif args.job=='develop':develop_film(args)
 elif args.job=='release':release(args)
 else:render(args)

