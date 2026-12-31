"""Synchronise the 43 independent Cycles plates, chapter time stamps, decoded
North Light movie and original stereo sound. Optional diagnostic flow operates
only on the downscaled luma series. It never changes a release image.

Run at project root with the studio Python. No render cache is required.
"""
from pathlib import Path
import sys,subprocess as sp,csv,json,hashlib,argparse,itertools,os
from collections import deque
import numpy as np
import cv2 as cv
from scipy.signal import correlate
import soundfile as sf
root=Path(__file__).resolve().parents[2]
sys.path[:0]=[str(root/'studio'),str(root/'studio/post')]
from northline import CHAPTERS,CONTACTS,FRAME_COUNT
import flicker
from flicker import W,H
cv.setNumThreads(1)
D=root/'delivery';A=D/'Documentation/Ledger'
wav=D/'Film/NorthLight.wav'
still=D/'Review/Architecture/North'
release=wav.with_suffix('.mp4')
out=root/'work/audit/lantern'
ff=['ffmpeg','-hide_banner','-loglevel','error','-xerror','-nostdin','-threads','2','-filter_threads','1']
def digest(p):
 with p.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def probe(p,n,full):
 r=json.loads(sp.check_output(['ffprobe','-v','error','-show_chapters','-show_streams','-of','json',p]))
 video,=[s for s in r['streams'] if s['codec_type']=='video']
 audio,=[s for s in r['streams'] if s['codec_type']=='audio']
 assert video['codec_name']=='h264' and video['pix_fmt']=='yuv420p'
 assert video['r_frame_rate']=='24/1' and video['avg_frame_rate']=='24/1'
 assert all(video['color_'+k]=='bt709' for k in ('space','primaries','transfer'))
 assert int(video['nb_frames'])==n and int(audio['sample_rate'])==48000 and audio['channels']==2
 assert all(abs(float(s['duration'])-n/24)<.003 and abs(float(s['start_time']))<.0001 for s in (audio,video))
 ts=sp.check_output(['ffprobe','-v','error','-threads','2','-select_streams','v:0','-show_entries','frame=pts','-of','json',p])
 pts=np.asarray([int(y['pts']) for y in json.loads(ts)['frames']],np.int64)
 a,b=map(int,video['time_base'].split('/'))
 assert np.array_equal(pts*24*a,np.arange(n)*b)
 if full:
  assert [video['width'],video['height']]==[1920,1080]
  assert len(r['chapters'])==len(CHAPTERS)
  for ((f,title),c,end) in zip(CHAPTERS,r['chapters'],[x[0] for x in CHAPTERS[1:]]+[FRAME_COUNT+1]):
   assert c['tags']['title']==title and abs(float(c['start_time'])-(f-1)/24)<.001 and abs(float(c['end_time'])-(end-1)/24)<.001
 return {'file':p.name,'sha256':digest(p),'size':[video['width'],video['height']],'frames':n,'timestamps_checked':len(pts),'chapters':len(r['chapters'])}
def audio(p,f0,f1):
 n=(f1+1-f0)*2000
 original,hz=sf.read(wav,start=(f0-1)*2000,frames=n,dtype='float32',always_2d=True)
 raw=sp.check_output([*ff,'-i',p,'-map','0:a:0','-vn','-f','f32le','pipe:1'])
 y=np.frombuffer(raw,dtype='<f4').reshape(-1,2)
 assert np.all(np.isfinite(y)) and 0<=len(y)-n<1024 and hz==48000 and original.shape==(n,2)
 scores=[]
 for i in range(0,n,48000):
  for j in range(2):
   a=original[i:i+48000,j].astype(float)
   if np.mean(a*a)<1.e-12:continue
   b=y[i:i+len(a),j].astype(float)
   x=correlate(b,a,method='fft')
   g=float(np.sqrt(np.sum(a*a)*np.sum(b*b)))
   scores.append([i//48000,j,int(np.argmax(x)-len(a)+1),float(x[len(a)-1]/g)])
 result=dict(channels=2,tested_channel_seconds=len(scores),samples_per_channel=n,padding=len(y)-n,
             max_lag_samples=max(abs(i[2]) for i in scores),min_r=round(min(i[3] for i in scores),6),median_r=round(float(np.median([i[3] for i in scores])),6),
             wave_sha256=digest(wav))
 assert result['max_lag_samples']<=4 and result['min_r']>.93,result
 print('STEREO',result,flush=True)
 return result
def book():
 take=json.loads((A/'Passage.json').read_text())
 photos=json.loads((A/'Walk/Contact.json').read_text())
 assert photos['filtration']==take['filtration']
 assert photos['source']['optic']==take['source']['camera']
 assert photos['source']['files']=={k+'.blend':v for k,v in take['source']['files'].items()}
 for key,s in photos['source']['files'].items():assert digest(D/'Blender'/key)==s
 assert take['audio_sha256']==digest(wav)
 frames={p['frame']:p for p in photos['plates']}
 assert tuple(frames)==CONTACTS
 with (A/'NorthLight.csv').open(encoding='utf-8-sig') as f:
  clock=list(csv.DictReader(f))
 assert len(clock)==FRAME_COUNT
 masks={}
 for k,m in frames.items():
  origin=clock[k-1]
  assert int(origin['frame'])==k and abs(float(origin['s_metres'])-m['metres'])<=.0001
  pic=still/m['filename']
  assert digest(pic)==m['picture'] and digest(pic.with_suffix('.jpg'))==m['screen']
  im=cv.imread(str(pic));assert im.shape==(1440,2560,3)
  q=cv.resize(im,(W,H),interpolation=cv.INTER_AREA)
  # The motion picture fades at both ends. The photographs remain at full exposure.
  masks[k]=(q@np.array([.0722,.7152,.2126],dtype='f')).astype('f')
 print('STILLS',len(masks),'matching scene, clock, optics and colour',flush=True)
 return masks
def series(p,first,last):
 cmd=[*ff,'-i',p,'-an','-vf',f'scale={W}:{H}:flags=area:in_range=tv:out_range=tv,format=yuv420p,extractplanes=y','-pix_fmt','gray','-f','rawvideo','pipe:1']
 with sp.Popen(cmd,stdout=sp.PIPE) as render:
  try:
   for index in range(first,last+1):
    frame=render.stdout.read(W*H)
    if len(frame)!=W*H:raise EOFError(index)
    m=np.frombuffer(frame,'uint8').reshape(H,W)
    q=(m.astype('f')-16.)*(255./219.)
    yield index,np.rint(q.clip(0,255)).astype('uint8')
   assert not render.stdout.read(1)
  except BaseException:
   render.kill()
   raise
 if render.returncode:raise RuntimeError(render.returncode)
def match(p,first,last,marks,flow):
 hist=deque(maxlen=3)
 fits={k:[] for k in marks}
 lumas=[]
 track=[];ff0=bf0=None
 for i,frame in series(p,first,last):
  lumas.append([i,float(frame.mean()),float(frame.std()),float(cv.absdiff(frame,hist[-1]).mean()) if hist else 0])
  if i%480==0:print('FRAME',i,round(float(frame.mean()),2),flush=True)
  for k in marks:
   if abs(i-k)>4:continue
   fits[k].append([i,round(float(np.abs(frame.astype('f')-marks[k]).mean()),5)])
  hist.append(frame)
  if flow and len(hist)>1:
   future=flicker.flow(hist[-2],frame)
   past=flicker.flow(frame,hist[-2])
   if len(hist)==3:
    rec=flicker.stat(*hist,ff0,bf0,future,past)
    track.append(dict(frame=i-1,**rec))
   ff0,bf0=future,past
 lo=np.asarray(lumas,dtype=float)
 inside=lo[21:-44] if first==1 and last==FRAME_COUNT else lo[1:]
 result=dict(luma=[round(float(x),4) for x in (inside[:,1].min(),inside[:,1].mean(),inside[:,1].max())],
             largest_mean_change_frame=int(inside[abs(np.gradient(inside[:,1])).argmax(),0]),largest_frame_difference=int(inside[inside[:,3].argmax(),0]),
             identical_pairs=[int(f) for f in inside[inside[:,3]==0,0]])
 with (out/(p.stem+'_cadence.csv')).open('w') as file:
  np.savetxt(file,lo,fmt='%d,%.5f,%.5f,%.5f',header='frame,mean,sd,mad',comments='')
 if track:
  with (out/(p.stem+'_movement.csv')).open('w',newline='') as file:
   t=csv.DictWriter(file,list(track[0]))
   t.writeheader()
   for r in track:t.writerow({k:round(v,6) for k,v in r.items()})
  for key in ('bias','patch','detail','speed'):
   best=max(track,key=lambda r:abs(r[key]))
   result[key]={'worst':round(best[key],4),'frame':best['frame']}
  print('DIAGNOSTIC',result,flush=True)
 checks=[]
 for k,found in fits.items():
  if k<21 or k>FRAME_COUNT-44:
   checks.append(dict(frame=k,comparison='omitted for fade'))
   continue
  e=dict(found)[k]
  best,loss=min(found,key=lambda x:x[1])
  checks.append(dict(frame=k,mae=e,best_frame=best,best_mae=loss))
 print('MOVEMENT',len(lumas),'plate fits',len(checks),flush=True)
 return result,checks
def run():
 g=argparse.ArgumentParser(description=__doc__)
 g.add_argument('--publish',action='store_true')
 g.add_argument('--flow',action='store_true')
 g.add_argument('--short',nargs=3,metavar=('MOVIE','FIRST','LAST'))
 a=g.parse_args()
 out.mkdir(exist_ok=True,parents=True)
 if a.short:
  assert not a.publish
  path=Path(a.short[0]);first,last=map(int,a.short[1:])
  assert 0<first<last<=FRAME_COUNT
  reference={}
 else:
  path=release;first=1;last=FRAME_COUNT;reference=book()
 v=probe(path,last-first+1,not a.short)
 y=audio(path,first,last)
 result,keys=match(path,first,last,reference,a.flow)
 record=dict(movie=v,sound=y,movement=result,checks=keys,
             method='Rec. 709 luma, 0-255, 448x252, absolute difference at each contact and search +/-4 motion frames. AAC measured per channel per second against PCM. Flow diagnostics do not alter the picture.')
 dst=out/(path.stem+'_proof.json')
 dst.write_text(json.dumps(record,indent=1,ensure_ascii=False)+'\n')
 if keys:
  dif=[k for k in keys if 'mae' in k]
  print('PLATES',len(dif),'exact best',sum(k['best_frame']==k['frame'] for k in dif),'max difference',max(k['mae'] for k in dif))
  assert max(k['mae'] for k in dif)<7. and max(k['mae']-k['best_mae'] for k in dif)<.6
 if a.publish:
  assert not result['identical_pairs']
  (A/'Walk/Conform.json').write_bytes(dst.read_bytes())
 print('VERIFIED',path,flush=True)
if __name__=='__main__':run()
