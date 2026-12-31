"""Three shutter samples per take, grouped by camera rather than set."""
from show import *
def atproof(a,n,f):
 if a.cut:
  a.stream.set(cv.CAP_PROP_POS_FRAMES,n+f)
  ok,im=a.stream.read()
  return im if ok else None
 for roll in a.roll.split(','):
  src=Path('exposures')/roll/(r['id']+'_%04d.exr'%f)
  if src.exists():return picture(src,r,f)
def origin(a,n,N):
 return sorted(set((int(round((N-1)*i/max(1,n-1)/a.step))*a.step if i<n-1 else N-1) if n>1 else int(round(N/2/a.step))*a.step for i in range(n)))
if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('book');p.add_argument('roll');p.add_argument('start',type=int);p.add_argument('end',type=int)
 p.add_argument('--name',default='probe');p.add_argument('--take',type=int,default=3)
 p.add_argument('--width',type=int,default=302);p.add_argument('--cols',type=int,default=3);p.add_argument('--step',type=int,default=8);p.add_argument('--cut',default='')
 p.add_argument('--occupied',action='store_true')
 a=p.parse_args()
 frames=[];labels=[];n=0
 if a.cut:a.stream=cv.VideoCapture(a.cut)
 for i,r in enumerate(rowset(a.book).values(),1):
  N=round(24*r['sec'])
  if a.start<=i<=a.end and (not a.occupied or r.get('live')):
   for j in origin(a,a.take,N):
    im=atproof(a,n,j)
    frames.append(im if im is not None else np.zeros((40,80,3),'uint8'));labels.append('%s   %03d  /  %g s'%(r['id'],j,r['sec']))
  n+=N
 if frames:make_table(frames,labels,a.width,a.cols,'lab/'+a.name+'.jpg')

