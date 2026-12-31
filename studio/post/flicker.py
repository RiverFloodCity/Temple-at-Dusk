"""Scan graded frames for outliers. Optical-flow compensation is used only for diagnosis.
There is no image interpolation or frame synthesis in the delivered footage.
"""
from pathlib import Path
import numpy as np,cv2 as cv,argparse,csv,json,os,sys
ROOT=Path(__file__).resolve().parents[2]
W,H=448,252
cv.setNumThreads(1)
grid=np.stack(np.meshgrid(np.arange(W),np.arange(H)),axis=-1).astype('f')
def flow(a,b):
 return cv.calcOpticalFlowFarneback(a,b,None,.5,4,14,3,5,1.17,0)
def compensate(cur,neighbor,f,g):
 q=f+grid
 anchor=cv.remap(neighbor,q,None,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
 v=cv.remap(g,q,None,cv.INTER_LINEAR,borderMode=cv.BORDER_CONSTANT,borderValue=100.)
 err=np.sum((f+v)**2,axis=-1)
 return cur.astype('f')-anchor,err<1.61
def stat(prev,src,after,ff,bf,fg,bg):
 dx,m=compensate(src,prev,bf,ff)
 dy,n=compensate(src,after,fg,bg)
 dis=np.sqrt(np.sum(fg**2,axis=2))
 good=m&n&(dis<4.667)
 delta=(dx+dy)*.5
 if np.mean(good)<.07:good=m&n
 if np.mean(good)<.01:good[:]=True
 use=good.astype('f')
 # Largest contiguous patch whose brightness jumps and then returns.
 avg=cv.boxFilter(delta*use,-1,(15,15),normalize=True)
 count=cv.boxFilter(use,-1,(15,15),normalize=True)
 worst=np.abs(avg)*(count>.65)/np.maximum(count,.1)
 worst[:6]=0;worst[-6:]=0;worst[:,:6]=0;worst[:,-6:]=0
 y,x=np.unravel_index(np.argmax(worst),avg.shape)
 return {'mean':float(np.mean(src)),'mad':float(np.mean(cv.absdiff(src,prev))),'speed':float(np.percentile(dis,75)),'valid':float(use.mean()),
 'bias':float(np.mean(delta[good])),'detail':float(np.mean(np.abs(delta[good]))),'p98':float(np.percentile(np.abs(delta[good]),98)),
 'patch':float(worst[y,x]),'x':float(x/W),'y':float(y/H)}
def evaluate(shot,count,folder):
 def load(i):
  ext='png' if folder=='screen' else 'jpg'
  name=ROOT/'work/preview'/folder/(shot+'_%04d.'%i+ext)
  v=cv.imread(str(name),cv.IMREAD_GRAYSCALE)
  if v is None:raise FileNotFoundError(name)
  return cv.resize(v,(W,H),interpolation=cv.INTER_AREA)
 prev=load(1);src=load(2);ff=flow(prev,src);bf=flow(src,prev);rows=[]
 for i in range(2,count):
  after=load(i+1)
  fg=flow(src,after);bg=flow(after,src)
  rows.append(dict(frame=i,**stat(prev,src,after,ff,bf,fg,bg)))
  prev,src,ff,bf=src,after,fg,bg
 dest=ROOT/'work/audit'/('flicker-'+folder)
 dest.mkdir(parents=True,exist_ok=True)
 with open(dest/(shot+'.csv'),'w',newline='') as stream:
  w=csv.DictWriter(stream,fieldnames=rows[0].keys());w.writeheader()
  w.writerows([{k:round(v,5) for k,v in r.items()} for r in rows])
 def field(k):return np.array([r[k] for r in rows])
 def top(k):
  idx=np.argmax(abs(field(k)))
  return '{:.2f}@{}'.format(rows[idx][k],rows[idx]['frame'])
 print(shot,'luma',round(float(field('mean').mean()),1),'speed',top('speed'),'average',round(float(np.mean(field('detail'))),2),'outlier',top('detail'),'delta',top('bias'),'patch',top('patch'),
       'stops',np.sum(field('mad')<.006),flush=True)
if __name__=='__main__':
 a=argparse.ArgumentParser()
 a.add_argument('ids',nargs='*')
 a.add_argument('--full',action='store_true')
 a=a.parse_args()
 N={r['id']:int(float(r['seconds'])*24) for r in csv.DictReader(open(ROOT/'studio/shots.csv',encoding='utf-8-sig'))}
 for s in a.ids or N:
  evaluate(s,N[s],'contact' if a.full else 'screen')

