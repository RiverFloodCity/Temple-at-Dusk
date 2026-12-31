"""Compare two prints from studio/printshot.py.
Usage from the unpacked project folder
    .venv/bin/python studio/qa/reprints.py FIRST.png SECOND.png
Both images must be the same shot and frame. Compare EXR channels separately,
if supplied at each print's side. Never edit a frame or mark it approved.
"""
import argparse,json,hashlib
from pathlib import Path
import cv2 as cv,numpy as np
cv.setNumThreads(1)
def read(p):
 a=cv.imread(str(p),cv.IMREAD_UNCHANGED)
 if a is None or a.dtype not in (np.uint8,np.uint16) or a.ndim!=3 or a.shape[2]!=3:raise ValueError(p)
 return a
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def image(p):
 return {'name':p.name,'sha256':digest(p)}
def compare(first,second):
 if first.samefile(second) or first.stem!=second.stem:raise ValueError('Expected the same frame from two independent renders')
 a,b=map(read,(first,second))
 if a.dtype!=b.dtype or a.shape!=b.shape:raise ValueError('Use the same output size and bit depth')
 h,w,c=a.shape
 scale=255./np.iinfo(a.dtype).max
 delta=cv.absdiff(a,b)
 worse=np.max(delta,axis=2)
 count=int(cv.countNonZero(worse))
 err=np.asarray(delta,dtype=np.float32)*scale
 report=dict(frame=first.stem,width=w,height=h,channels=c,bits=8*a.itemsize,
             first=image(first),second=image(second),
             identical_codes=not bool(count),different_pixels=count,
             different_channels=int(np.count_nonzero(delta)),
             metric='absolute graded RGB difference on a 0 to 255 scale',
             mean=float(np.mean(err,dtype=np.float64)),rms=float(np.sqrt(np.mean(err**2,dtype=np.float64))),
             p99=float(np.percentile(err,99)),peak=float(np.max(err)))
 del a,b,delta,worse,err
 ex1,ex2=[p.with_suffix('.exr') for p in (first,second)]
 if ex1.is_file() and ex2.is_file():
  import OpenEXR as ex
  ex.set_global_thread_count(1)
  def src(p):
   with ex.File(str(p)) as f:
    pix=f.channels()['RGB'].pixels[:,:,:3].astype(np.float32,copy=True)
    if pix.shape!=(h,w,c) or not np.isfinite(pix).all():raise ValueError(p)
    head=f.header()
    return pix,{k:str(head.get(k,'')) for k in ['Scene','Frame','Camera','cycles.ViewLayer.samples','colorInteropID']}
  a,pa=src(ex1);b,pb=src(ex2)
  if pa!=pb:raise ValueError((pa,pb))
  report['raw']=dict(header=pa,different_channels=int(np.count_nonzero(a!=b)),
     peak_scene_referred=float(np.max(cv.absdiff(a,b))))
 return report
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('first',type=Path)
 parser.add_argument('second',type=Path)
 a=parser.parse_args()
 print(json.dumps(compare(a.first,a.second),indent=2,ensure_ascii=False))

