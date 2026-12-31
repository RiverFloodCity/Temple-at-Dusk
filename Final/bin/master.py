"""Native 1080p finishing for the 26 approved cameras. Run in Final with the parent venv."""
from print import *
from codec import check,opts
from stock import quantize
from PIL import Image,ImageFont,ImageDraw
from functools import lru_cache
import hashlib,subprocess as sp,time,fcntl,shutil
from datetime import datetime
assert root.name=='Final' and len(order)==26 and 'J36' not in order
advance={k:sum(shots[p]['frames']for p in order[:i]) for i,k in enumerate(order)}
total=sum(s['frames'] for s in shots.values())
assert total==3612 and advance['S10']==1488
sound=Path('sound/Temple_III_Ambience.wav')
film='Temple_at_Dusk_III'
hd=Path('media')/(film+'_HD.mp4')
def digest(p):
 with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def say(*args):print(datetime.now().isoformat(timespec='seconds'),*args,flush=True)
def listcut():
 rows=read('../Conform/cut/Shots.csv')
 lines=[';FFMETADATA1','title=塔影将暮 · III']
 reel=['ffconcat version 1.0']
 with open('cut/Shots.csv','w',encoding='utf-8-sig')as out:
  w=csv.writer(out);w.writerow(['顺序',*list(rows[0])])
  for i,k in enumerate(order):
   r=next(e for e in rows if e['镜号']==name(k))
   a=advance[k];N=shots[k]['frames'];b=a+N
   assert r['来源号']==k and int(r['帧数'])==N
   r['成片入点']=tc(a);r['成片出点不含']=tc(b)
   w.writerow([i+1,*list(r.values())])
   lines.extend(['[CHAPTER]','TIMEBASE=1/24','START='+str(a),'END='+str(b),'title='+name(k)+'   '+k+'   '+r['空间']])
   reel.extend(['file '+name(k)+'.mp4','duration %.9f'%(N/24)])
 Path('cut/Chapters.ffmeta').write_text('\n'.join(lines)+'\n')
 Path('reels/film.ffconcat').write_text('\n'.join(reel)+'\n')
def frame(k,f):return Path('frames')/(name(k)+'_%04d.exr'%f)
def render(k,f):
 raw=linear(frame(k,f))
 assert raw.shape==(1080,1920,3)
 subject,finish,ev=settings(k)
 rgb=process(raw,subject,f+1,version=2,fade=False,grain=.00385,trim=ev,principal=False)
 return printgrade(rgb,finish)
def store16(path,rgb):
 assert cv.imwrite(str(path),quantize(rgb)[:,:,::-1],[cv.IMWRITE_PNG_COMPRESSION,3])
def thumb(rgb,width):
 return np.rint(np.clip(cv.resize(rgb,(width,width*9//16),interpolation=cv.INTER_AREA)[:,:,::-1],0,1)*255).astype('uint8')
def reel(k):return Path('reels')/(name(k)+'.mp4')
def ready(k):return all(frame(k,i).is_file() for i in range(shots[k]['frames']))
def done(k):
 f=reel(k);receipt=f.with_suffix('.json')
 if not (f.is_file() and receipt.is_file()):return False
 data=json.loads(receipt.read_text())
 assert data['sha']==digest(f) and data['take']==k
 return True
def print_take(k,trial=False):
 dest=Path('cache/sample.mp4') if trial else reel(k)
 tmp=dest.with_name('.pending-'+dest.name)
 N=shots[k]['frames']
 seq=range(N-3,N) if trial else range(N)
 cmd=opts(1920,1080)+[str(tmp)]
 say('START',k,len(seq))
 metrics=[];prior=None;ts=time.monotonic()
 with sp.Popen(cmd,stdin=sp.PIPE,bufsize=1048576)as enc:
  try:
   for f in seq:
    rgb=render(k,f)
    assert np.isfinite(rgb).all()
    t=thumb(rgb,480);g=cv.cvtColor(t,cv.COLOR_BGR2GRAY)
    avg=g.mean();std=g.std();delta=None if prior is None else cv.absdiff(g,prior).mean()
    assert std>4 and (delta is None or delta>.005),(k,f,avg,std,delta)
    metrics.append([f+1,round(avg,4),round(std,4),round(delta,5)if delta is not None else None])
    prior=g
    if not trial and f in [0,N//2,N-1]:
     assert cv.imwrite('study/%s_%03d.jpg'%(name(k),f),thumb(rgb,960),[cv.IMWRITE_JPEG_QUALITY,96])
     if f==N//2:store16(Path('stills')/(name(k)+'_'+k+'.png'),rgb)
    q=quantize(rgb)
    for ch in (1,2,0):
     assert enc.stdin.write(memoryview(np.ascontiguousarray(q[:,:,ch])).cast('B'))==1920*1080*2
    del rgb,q
    if not (f+1)%24:say(name(k),f+1,N)
   enc.stdin.close()
  except BaseException:
   enc.terminate();raise
  assert enc.wait()==0
 record=check(tmp,len(seq),1920,1080,'h264','yuv420p')
 assert record['color_space']=='bt709'
 tmp.replace(dest)
 receipt=dict(take=k,sha=digest(dest),encode=record,data=metrics,seconds=round(time.monotonic()-ts,3))
 dest.with_suffix('.json').write_text(json.dumps(receipt,indent=1))
 say('PROVED',k,receipt['seconds'])
ff=['ffmpeg','-nostdin','-y','-v','error','-threads','3','-filter_threads','2','-filter_complex_threads','2']
cols='-color_range tv -color_primaries bt709 -color_trc bt709 -colorspace bt709 -chroma_sample_location left'.split()
def tags(label):
 return ['-movflags','+faststart','-video_track_timescale','24000','-metadata','title=塔影将暮 · III   /   '+label,'-metadata','comment=Temple at Dusk · 24 fps']
def publish():
 listcut()
 assert all(done(k) for k in order)
 tmp=Path('cache/online.mp4')
 if not hd.exists():
  say('ASSEMBLY')
  sp.run(ff+['-f','concat','-safe','1','-i','reels/film.ffconcat','-i',str(sound),'-map','0:v:0','-map','1:a:0','-map_chapters','-1','-c:v','copy','-tag:v','avc1','-c:a','aac','-b:a','320k','-ar','48000','-ac','2']+tags('1080p')+[str(tmp)],check=True)
  check(tmp,total,1920,1080,'h264','yuv420p')
  tmp.replace(hd)
 say('FILM READY')
def main(mode):
 lock=open('cache/finish.lock','a');fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
 listcut()
 if mode=='test':return print_take('J34',True)
 if mode=='list':return
 todo=[k for k in order if not done(k)]
 while todo:
  for k in todo[:]:
   if ready(k):
    assert shutil.disk_usage('.').free>40<<30
    print_take(k);todo.remove(k)
  if todo:
   if mode!='watch':return
   if (Path('cache/stop')).exists():return
   time.sleep(22)
 publish()
if __name__=='__main__':main(sys.argv[1])

