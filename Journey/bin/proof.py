"""Frame scan of the moving cut. Decode sequentially, never seek across splices."""
from show import *
import subprocess,json,csv,statistics
from collections import Counter
p=argparse.ArgumentParser()
p.add_argument('book');p.add_argument('path')
p.add_argument('--stride',type=int,default=1)
p.add_argument('--tag',default='motion')
p.add_argument('--width',type=int,default=288)
a=p.parse_args()
m=cv.VideoCapture(a.path,cv.CAP_FFMPEG,[cv.CAP_PROP_N_THREADS,3])
assert m.isOpened()
rows=list(rowset(a.book).values())
f=0
summary=[]
table=[]
nms=[];cards=[];edges=[]
for r in rows:
 k=r['id'];N=round(r['sec']*24)
 gray=None
 lum=[];deltas=[];flows=[];ims=[];med=[]
 for j in range(N):
  ok,x=m.read()
  if not ok:raise RuntimeError(f'incomplete at {f}')
  if j in [min(max(8,int(N*.148)),N-1),N//2,int(N*.86)]:
   thumb=cv.resize(x,(a.width,a.width//2),interpolation=cv.INTER_AREA)
   table.append(thumb);nms.append(k+'  '+str(j)+'   '+str(int(f/24)//60)+':%02d'%int(f/24%60))
   if j==N//2:cards.append(thumb)
  if j%a.stride==0:
   v=cv.resize(x,(240,120),interpolation=cv.INTER_AREA)
   l=cv.cvtColor(v,cv.COLOR_BGR2GRAY)
   mean,std=cv.meanStdDev(l)
   lum.append((float(mean[0][0]),float(std[0][0])))
   if gray is not None:
    d=cv.absdiff(gray,l)
    deltas.append(d.mean())
    if j%max(a.stride,4)==0:
     flow=cv.calcOpticalFlowFarneback(gray,l,None,.5,3,15,3,5,1.1,0)
     m0=np.linalg.norm(flow,axis=2)
     flows.append([np.median(m0),np.percentile(m0,95)])
   gray=l
  f+=1
 mu,sig=np.array(lum).T
 fd=np.array(flows)
 item=[k,r['scene'],f-N,round(np.min(mu),2),round(np.median(mu),2),round(np.min(sig),2),round(np.max(deltas),3),int(np.argmax(deltas)+1)*a.stride,round(np.mean(deltas),3),round(np.max(fd[:,0]),3),round(np.max(fd[:,1]),3)]
 summary.append(item)
 if len(table)>=30 or r==rows[-1]:
  make_table(table,nms,a.width,3,'lab/'+a.tag+'_%02d.jpg'%len(summary))
  table.clear();nms.clear()
assert not m.read()[0]
m.release()
make_table(cards,[r['id'] for r in rows],a.width,5,'lab/'+a.tag+'all.jpg')
with open('log/'+a.tag+'.csv','w') as ff:
 w=csv.writer(ff)
 w.writerow(['id','scene','cut','low','median','contrast','step','where','mean_step','speed','p95'])
 w.writerows(summary)
print('decoded',f,'frames',len(summary),'takes')
for item in summary:
 if item[0] not in [rows[0]['id'],rows[-1]['id']] and (item[3]<9 or item[5]<9 or item[6]>max(4.,item[8]*2.45) or item[10]>max(7.,3*a.stride)): print('check',item)
print('fast',[(i[0],i[6])for i in sorted(summary,key=lambda x:-x[6])[:6]])
print('held',[(i[0],i[8])for i in sorted(summary,key=lambda x:x[8])[:6]])
