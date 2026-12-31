"""Composite a Cycles re-exposure into an earlier full negative for the SAME frame.
The camera, sampling and light must first be compared. Use the complete 3D scene
in the new exposure, including overscan around shadows and reflections. All pixels
stay in their original location and scene linear space. No hold frames, warps,
scaling or interpolation in time. This is optional. Rendering the final .blend
full gate is the simplest path to a new master.
"""
from pathlib import Path
from functools import lru_cache
import argparse,os,time,json,shutil,sys
import cv2 as cv,numpy as np,OpenEXR as ex
ex.set_global_thread_count(2);cv.setNumThreads(1)
W,H=3840,2160
@lru_cache(8)
def ramp(x,y,w,h,b):
 if not (x>=0 and y>=0 and w>=2*b and h>=2*b and x+w<=W and y+h<=H):raise ValueError((x,y,w,h,b))
 def axis(p,l,limit):
  i=np.arange(l,dtype='f')
  t=np.minimum(i if p else b,l-1-i if p+l<limit else b)
  t=np.clip((t-8)/(b-8),0.,1.)
  return np.broadcast_to(t*t*t*(10.+t*(6.*t-15.)),(l,))
 return (axis(x,w,W)[None,:]*axis(y,h,H)[:,None])[:,:,None]
def compare(a,b,sel=None):
 # Difference between the log-compressed luminances. Small regions are
 # reduced before inspection so high frequency path noise is attenuated.
 def proxy(x):
  l=cv.transform(x.astype('f'),np.array([[.23,.70,.07]],'f'))
  return np.sqrt(np.clip(l/(l+.254),0,1))
 delta=proxy(a)-proxy(b)
 if sel is not None:delta*=sel
 t=cv.blur(delta,(18,18),borderType=cv.BORDER_REPLICATE)
 mn,mx,u,v=cv.minMaxLoc(t)
 return [round(float(np.mean(np.abs(delta)))*255,5),round(max(abs(mn),mx)*255,4),*(u if -mn>mx else v)]
def plate(s,f,base,change,window,border,out,full=None,analysis=None):
 t0=time.monotonic()
 if shutil.disk_usage(out).free<(45<<30):raise RuntimeError('Disk reserve')
 tag=f'{s}_{f:04d}.exr'
 src=base/tag;part=change/tag;dst=out/tag
 for path in (src,part):
  if path.resolve()==dst.resolve():raise ValueError('Use a new folder for output')
 x,y,w,h=window
 mix=ramp(x,y,w,h,border)
 a,c=[ex.File(str(fn)) for fn in (src,part)]
 ha,hc=a.header(),c.header()
 for k in ('Scene','Camera','Frame','Time','colorInteropID','cycles.ViewLayer.samples'):
  if ha[k]!=hc[k]:raise ValueError((tag,k,ha[k],hc[k]))
 if int(ha['Frame'])!=f or not ha['Scene'].startswith(s) or ha['colorInteropID']!='lin_rec709_scene':raise ValueError(tag)
 v=a.channels()['RGB'].pixels;p=c.channels()['RGB'].pixels
 if v.shape!=(H,W,3) or p.shape!=(h,w,3):raise ValueError((v.shape,p.shape,tag))
 if v.dtype!=np.float16 or p.dtype!=np.float16:raise ValueError('Need RGB half')
 ref=v[y:y+h,x:x+w];patch=p.astype('f')
 if not cv.checkRange(patch)[0]:raise ValueError('Nonfinite data')
 edge=compare(ref,patch,np.logical_and(mix[:,:,0]>.02,mix[:,:,0]<.923))
 result=dict(frame=f,shot=s,gate=window,margin=border,overlap=edge,samples=int(hc['cycles.ViewLayer.samples']))
 if full is not None:
  alt=ex.File(str(full/tag));g=alt.channels()['RGB'].pixels
  assert g.shape==v.shape
  result['inside']=compare(g[y:y+h,x:x+w],patch,mix[:,:,0])
  result['original']=compare(g,v)
 ref[:]=patch*mix+ref.astype('f')*(1.-mix)
 if full is not None:
  result['composite']=compare(g,v)
  if analysis:
   analysis.mkdir(exist_ok=True,parents=True)
   def compress(v):
    u=v.astype('f')
    return np.sqrt(np.clip(u/(.31+u),0.,1.))
   delta=compress(g)-compress(v)
   c0=np.abs(cv.blur(delta,(7,7)))*14
   cv.imwrite(str(analysis/(Path(tag).stem+'.png')),np.minimum(255.,c0[:,:,::-1]*255.).astype('uint8'))
 keys=('Camera','File','Frame','Scene','Software','Time','colorInteropID','cycles.ViewLayer.samples')
 header={k:hc[k] for k in keys}
 header.update(compression=ex.PIZ_COMPRESSION,type=ex.scanlineimage,
               exposureRegion=','.join(map(str,window)),overlapPixels=str(border))
 tmp=dst.with_name('.temp_'+tag)
 ex.File(header,{'RGB':v}).write(str(tmp))
 tmp.replace(dst)
 result['elapsed']=round(time.monotonic()-t0,3)
 return result

def main():
 p=argparse.ArgumentParser(description=__doc__)
 for k in ['shot','base','change','out']:p.add_argument(k,type=str if k=='shot' else Path)
 p.add_argument('--gate',type=int,nargs=4,required=True,metavar=('X','Y','W','H'))
 p.add_argument('--border',type=int,default=120)
 p.add_argument('--compare',type=Path,help='Controls rendered at the full gate with the new .blend')
 p.add_argument('--analysis',type=Path,help='Optional heat maps of error vs full-gate reference')
 p.add_argument('--frames',required=True,help='Comma separated, frame or first:last')
 opt=p.parse_args()
 s=opt.shot
 if not s.startswith('S') or len(s)!=3:raise ValueError(s)
 opt.out.mkdir(exist_ok=True,parents=True)
 for g in opt.frames.split(','):
  lo,hi=map(int,g.split(':')) if ':' in g else (int(g),int(g))
  for f in range(lo,hi+1):
   dst=opt.out/f'{s}_{f:04d}.exr'
   if dst.is_file() and not opt.compare:continue
   rec=plate(s,f,opt.base,opt.change,opt.gate,opt.border,opt.out,opt.compare,opt.analysis)
   print(json.dumps(rec),flush=True)
if __name__=='__main__':main()
