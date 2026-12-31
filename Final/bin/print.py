from board import *
from stock import linear,process
from daylight import printgrade
def settings(k):
 original=book.get(k,{})
 subject=original.get('stock',shots[k]['scene'])
 finish=0
 if subject in ('S02','S03','S05','S06','S24'):finish=1
 if subject in ('S01','S10','S11','S12','S13'):finish=2
 if subject in ('S15','S17','S26'):finish=3
 if subject in ('S21','S23','S22'):finish=5
 ev=original.get('ev',0.)
 ev+=dict(S02=-.129,J28=-.11,S23=.09,J50=-.06,J46=-.05,S21=.15,J54=-.07,S22=-.06,S07=-.037).get(k,0.)
 return subject,finish,ev
def pic(k,n,extra=0.,style=None):
 subject,finish,ev=settings(k)
 frame=Path('frames')/(name(k)+'_%04d.exr'%n)
 buf=linear(frame);assert buf.shape==(1080,1920,3)
 rgb=process(buf,subject,n+1,version=2,fade=False,grain=.00385,trim=ev+extra,principal=False)
 rgb=printgrade(rgb,finish if style is None else style)
 return np.rint(np.clip(rgb[:,:,::-1],0,1)*255).astype('uint8')
def test(name_out,ids,count,width):
 cards=[]
 for i in ids:
  k=order[i-1];N=shots[k]['frames']
  idx=sorted(int(f.stem[-4:])for f in Path('frames').glob(name(k)+'_????.exr'))
  if not idx:continue
  for j in np.linspace(0,N-1,count):
   f=min(idx,key=lambda q:abs(j-q))
   cards.append((pic(k,f),name(k)+' / '+k+'    '+str(f)))
 if cards:table(name_out,width,count,cards)
if __name__=='__main__':
 if len(sys.argv)>1:test(sys.argv[1],list(map(int,sys.argv[4:])),int(sys.argv[2]),int(sys.argv[3]))
 else:
  for j in range(3):test('New%d'%(j+1),range(j*9+1,j*9+10),5,264)

