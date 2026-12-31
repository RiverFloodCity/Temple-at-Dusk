"""Same-time flight deck studies. Each input comes from the indicated 3D take.
Run in the workshop with the saved dailies and pre-revision shot in place.
"""
from cut import *
from wings import play
import argparse
first='S24'
def plate(negative,f):
 p=negative/(first+'_%04d.exr'%f)
 x=linear(p)
 h,w=x.shape[:2]
 assert (w,h) in ((896,504),(3840,2160))
 if w>896:x=cv.resize(x,(896,504),interpolation=cv.INTER_AREA)
 return process(x,first,f,2,grain=.0017)
def join(a,b,to,end):
 assert 1<=end<=shots[first]
 to.parent.mkdir(parents=True,exist_ok=True)
 tmp=to.with_name('.draft_'+to.name)
 ff=opts(896,1008,'daily',11.7,'fast')
 with subprocess.Popen(ff+[str(tmp)],stdin=subprocess.PIPE,bufsize=1048576) as mux:
  try:
   for f in range(1,end+1):
    im=np.concatenate([plate(path,f) for path in (a,b)])
    assert np.isfinite(im).all()
    out=quantize(im)
    if sys.byteorder!='little':out.byteswap(inplace=True)
    for c in (1,2,0):
     payload=memoryview(np.ascontiguousarray(out[:,:,c])).cast('B')
     if mux.stdin.write(payload)!=896*1008*2:raise IOError('short pipe')
    if f in (1,18,35,50,65):
     cvsave(ROOT/'work/preview/run'/(to.stem+'_%04d.png'%f),np.rint(im[:,:,::-1]*255.).astype('uint8'))
   mux.stdin.close()
  except BaseException:
   mux.terminate();raise
  if mux.wait()!=0:raise RuntimeError(str(tmp))
 print(check(tmp,end,896,1008,'h264','yuv420p'),flush=True)
 tmp.replace(to)
 play(to)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('top',type=Path);p.add_argument('bottom',type=Path)
 p.add_argument('result',type=Path)
 p.add_argument('--end',type=int,default=72)
 a=p.parse_args()
 join(a.top,a.bottom,a.result,a.end)
