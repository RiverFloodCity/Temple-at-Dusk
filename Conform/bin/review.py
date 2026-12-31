"""Build a portable local index. No server, uploads or third-party scripts."""
from mapcut import *
import html,base64
from collections import defaultdict
def group(path):
 g=defaultdict(list)
 for a in read(path):g[a['来源号']].append(a)
 return g
def series(a,f):return [float(r[f])for r in a]
def chart(entry,k,cam,old,film):
 x=cam[k]
 paths=[]
 for tag in ['米每秒','度每秒','镜头对数变焦率']:
  paths.append([series(x,'原'+tag),series(x,tag)])
 if film:
  assert len(x)==len(old[k])==len(film[k])==entry['n']-1
  paths.append([series(old[k],'P50'),series(film[k],'P50')])
 entry['motion']=paths
def generate(test=False):
 import cv2 as cv
 cv.setNumThreads(2)
 now=0;records=[];elements=[]
 cam=group('cut/Samples.csv')
 prior=group('log/OriginSamples.csv')
 result=group('cut/ScreenSamples.csv') if not test else None
 cards=read('cut/Shots.csv')
 if not test:
  movie=cv.VideoCapture('media/Temple_III_Preview.mp4',cv.CAP_FFMPEG,[cv.CAP_PROP_N_THREADS,2])
 else:from print import pic
 for i,(s,k) in enumerate(zip(cards,order)):
  assert s['成片入点']==tc(now) and s['来源号']==k
  N=int(s['帧数'])
  item=dict(id=name(k),k=k,at=now,n=N,title=s['空间'],src=s['来源'],start=s['原片入点'],end=s['原片出点不含'],
            file=s['分场文件'],f0=int(s['现场首帧']),note=s['运镜处理'],camera=s['原摄影机'],lens=[float(s[x]) for x in ['初焦距mm','末焦距mm']])
  chart(item,k,cam,prior,result)
  records.append(item)
  center=N//2
  if test:
   frames=[int(p.stem[-4:])for p in Path('frames').glob(name(k)+'_????.exr')]
   f=min(frames,key=lambda x:abs(x-center),default=0)
   image=pic(k,f) if frames else pic('S01',0)
  else:
   movie.set(cv.CAP_PROP_POS_FRAMES,now+center)
   ok,image=movie.read();assert ok
  icon=cv.resize(image,(176,99),interpolation=cv.INTER_AREA)
  data=base64.b64encode(cv.imencode('.jpg',icon,[cv.IMWRITE_JPEG_QUALITY,89])[1]).decode()
  t=tc(now)[3:]
  elements.append(f'<button type="button" class="entry" data-i="{i}"><img width="88" height="49" alt="" src="data:image/jpeg;base64,{data}"><span><strong><i>{name(k)}</i> {html.escape(s["空间"])}</strong><small>{t} &nbsp;·&nbsp; {k} &nbsp;·&nbsp; {N/24:g} s</small></span></button>')
  now+=N
 assert now==3756 and len(records)==27
 page=Path('bin/review.template').read_text().replace('@@LIST@@','\n'.join(elements)).replace('@@DATA@@',json.dumps(records,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c'))
 if test:
  page=page.replace('media/Temple_III_Preview.mp4','demo.mp4').replace('media/Temple_III_Review.mp4','timer.mp4').replace('<button data-m="3">画面位移</button>','')
 out=Path('cache/Trial.html' if test else 'Review.html')
 out.write_text(page)
 print(out.stat().st_size,len(records),tc(now))
if __name__=='__main__':generate('--trial'in sys.argv)
