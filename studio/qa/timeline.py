"""Verify the final video and sound against the contact positives and premix.
Run in the studio Python. The comparison against the working contact prints is
optional. The consistency check among the three distribution movies works
entirely in the portable package.
"""
import csv,os,json,sys,hashlib,subprocess as sp,argparse
from pathlib import Path
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np,cv2 as cv
from scipy.signal import correlate
cv.setNumThreads(1)
ROOT=Path(__file__).resolve().parents[2]
D=ROOT/'delivery';base='Temple_at_Dusk_'
movies={'UHD':D/'Film'/(base+'UHD.mp4'),'HD':D/'Film'/(base+'HD.mp4'),'TC':D/'Review'/(base+'TC.mp4')}
sound=D/'Film'/(base+'Soundscape.wav')
SETTINGS={'UHD':('hevc',3840,2160,'yuv420p10le'),'HD':('h264',1920,1080,'yuv420p'),'TC':('h264',1920,1080,'yuv420p')}
ff=['ffmpeg','-v','error','-xerror','-nostdin','-threads','3','-filter_threads','2']
with (ROOT/'studio/shots.csv').open(encoding='utf-8-sig') as f:
 records=list(csv.DictReader(f))
shots={x['id']:int(x['seconds'])*24 for x in records}
timeline=[(s,k+1) for s,length in shots.items() for k in range(length)]
N=len(timeline)
out=ROOT/'work/audit/conform'
W,H=320,180
def metadata(p,edition,frames):
 props=json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream','-of','json',p]))['streams']
 video=next(t for t in props if t['codec_type']=='video')
 assert tuple(video[k] for k in ['codec_name','width','height','pix_fmt'])==SETTINGS[edition],str(props)
 assert all(video[k]=='bt709' for k in ['color_primaries','color_space','color_transfer']),str(video)
 assert video['color_range']=='tv' and video['sample_aspect_ratio']=='1:1'
 assert video['avg_frame_rate']=='24/1' and video['r_frame_rate']=='24/1'
 assert int(video['nb_frames'])==frames and abs(float(video['duration'])-frames/24)<.001
 assert float(video['start_time'])==0.
 # Verify all presentation timestamps, including the first B-frames after each edit.
 seek=sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts_time','-of','csv=p=0',p],text=True)
 stamps=sorted(float(row.split(',')[0]) for row in seek.splitlines() if row and row[0] in '-0123456789')
 assert len(stamps)==frames and max(abs(t-i/24) for i,t in enumerate(stamps))<.00001
 return {k:video[k] for k in ['codec_name','width','height','pix_fmt','color_range','color_space','avg_frame_rate','nb_frames','duration','bit_rate']}
def select_sound(p):
 raw=sp.check_output(ff+['-i',p,'-map','0:a','-vn','-f','f32le','-'])
 return np.frombuffer(raw,dtype='<f4').reshape(-1,2)
def listen():
 premix=select_sound(sound)
 assert len(premix)==2000*N
 digest=None;result={}
 for name,p in movies.items():
  a=sp.check_output(ff+['-i',p,'-map','0:a:0','-vn','-c:a','copy','-f','adts','-'])
  check=hashlib.sha256(a).hexdigest()
  if digest is not None:assert digest==check
  digest=check
  props=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','a:0','-show_entries','stream','-of','json',p]))['streams'][0]
  assert props['codec_name']=='aac' and props['sample_rate']=='48000' and props['channels']==2 and abs(float(props['duration'])-N/24)<.005
  assert abs(float(props['start_time']))<.0001
 output=select_sound(movies['UHD'])
 assert 0<=len(output)-len(premix)<1024
 assert np.isfinite(output).all()
 m=output[:len(premix)]
 def rms(x):return np.sqrt(np.mean(np.square(x,dtype=np.float64)))
 def db(x):return round(float(20*np.log10(max(1e-12,x))),4)
 result=dict(aac_sha256=digest,samples=len(m),decoder_pad=len(output)-len(m),peak_dbfs=db(np.max(abs(m))),rms_dbfs=db(rms(m)),error_dbfs=db(rms(premix-m)))
 offsets=[];corr=[]
 for i in range(0,len(premix),48000):
  x,y=[a[i:i+48000].mean(1) for a in (premix,m)]
  if rms(x)<1.e-5:continue
  c=correlate(y,x,method='fft')
  offsets.append(int(c.argmax())+1-len(x))
  corr.append(float(c[len(x)-1]/(len(x)*rms(x)*rms(y))))
 result.update(minimum_r=round(min(corr),6),median_r=round(float(np.median(corr)),6),worst_lag_samples=max(map(abs,offsets)))
 print('Sound',result,flush=True)
 assert result['worst_lag_samples']<=4
 return result
def decode(p,name,items,contacts=False,use=None):
 frames=len(items)
 result=metadata(p,name,frames)
 f='crop=1792:1008:64:0,' if name=='TC' else ''
 # Convert BT.709 legal-range luma directly to full range for comparisons.
 f+='scale=320:180:flags=area+accurate_rnd:in_range=tv:out_range=full,format=gray'
 err=[];series=[];cache=out/('Y_'+name+'.y8')
 prev=None
 with sp.Popen(ff+['-i',p,'-map','0:v:0','-an','-sn','-vf',f,'-fps_mode','passthrough','-f','rawvideo','pipe:1'],stdout=sp.PIPE) as proc,cache.open('wb') as file:
  for i,(s,k) in enumerate(items):
   buf=proc.stdout.read(W*H)
   if len(buf)!=W*H:raise IOError('missing frame '+str(i))
   file.write(buf)
   frame=np.frombuffer(buf,dtype=np.uint8).reshape(H,W)
   change=float(cv.absdiff(frame,prev).mean()) if prev is not None else 0.
   prev=frame
   ref=None
   if use is not None:ref=use[i]
   elif contacts:
    src=ROOT/'work/preview/contact'/(s+'_%04d.jpg'%k)
    rgb=cv.resize(cv.imread(str(src)),(W,H),interpolation=cv.INTER_AREA)
    ref=np.rint(rgb[:,:,0]*.0722+rgb[:,:,1]*.7152+rgb[:,:,2]*.2126).astype('uint8')
   diff=cv.absdiff(frame,ref) if ref is not None else None
   err.append(float(diff.mean()) if diff is not None else 0.)
   series.append((s,k,i,round(float(frame.mean()),4),round(float(frame.std()),4),round(change,4),round(err[-1],4)))
   if i%240==0:print(name,i,s,k,'Y',series[-1][-4],'err',round(err[-1],3),flush=True)
  if proc.stdout.read(1):raise ValueError('extra data')
  if proc.wait():raise ValueError('decode error')
 with (out/(name+'.csv')).open('w') as h:
  w=csv.writer(h);w.writerow(['shot','f','offset','Y','sd','change','difference']);w.writerows(series)
 result.update(bytes=p.stat().st_size,mean_abs_difference=round(float(np.mean(err)),4),max_mean_abs_difference=round(max(err),4),worst=items[int(np.argmax(err))],references='UHD' if use is not None else 'contact' if contacts else None)
 print(name,result,flush=True)
 if ref is not None:assert max(err)<3.5,(name,result)
 return result,np.memmap(cache,dtype='uint8',mode='r',shape=(frames,H,W))
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('--contacts',action='store_true')
 parser.add_argument('--shot',choices=list(shots))
 args=parser.parse_args()
 out.mkdir(parents=True,exist_ok=True)
 if args.shot:
  out=out/args.shot;out.mkdir(exist_ok=True)
  decode(ROOT/'work/cut/master'/(args.shot+'.mp4'),'UHD',[r for r in timeline if r[0]==args.shot],True)
 else:
  report={'sound':listen()};ref=None
  for label,movie in movies.items():
   report[label],arr=decode(movie,label,timeline,args.contacts,ref)
   if label=='UHD':ref=arr
  (out/'Conform.json').write_text(json.dumps(report,indent=2)+'\n')
  print('All editions, frame count',N,flush=True)
