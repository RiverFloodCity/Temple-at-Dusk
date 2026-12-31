"""Scene-linear finishing. Glare and small-scale halation before the display transform."""
from pathlib import Path
import numpy as np, cv2 as cv, OpenEXR as exr
import PyOpenColorIO as ocio
import re, sys, os, json, glob, time
from functools import lru_cache
ROOT=Path(__file__).resolve().parents[2]
cv.setNumThreads(3)
@lru_cache(None)
def display(look='Medium High Contrast'):
 blender=Path(os.environ.get('BLENDER',Path.home()/'blender-5.2.1/blender')).resolve()
 config=Path(os.getenv('TEMPLE_OCIO',blender.parent/'5.2/datafiles/colormanagement/config.ocio'))
 if not config.is_file():raise FileNotFoundError('Set TEMPLE_OCIO to the Blender 5.2 color configuration: '+str(config))
 conf=ocio.Config.CreateFromFile(str(config))
 group=ocio.GroupTransform()
 if look:
  t=ocio.LookTransform();t.setSrc('Linear Rec.709');t.setDst('Linear Rec.709');t.setLooks('AgX - '+look);group.appendTransform(t)
 d=ocio.DisplayViewTransform();d.setSrc('Linear Rec.709');d.setDisplay('sRGB');d.setView('AgX')
 group.appendTransform(d)
 return conf.getProcessor(group).getDefaultCPUProcessor()
def linear(path):
 im=exr.File(str(path))
 chan=im.channels()
 color=next(v.pixels for k,v in chan.items() if k in ('RGB','RGBA'))
 return np.ascontiguousarray(color[:,:,:3],np.float32)
@lru_cache(None)
def falloff(h,w):
 x,y=np.meshgrid(np.linspace(-1,1,w,dtype='float32'),np.linspace(-1,1,h,dtype='float32'))
 r=x**2+.81*y**2
 return (.45*r+.27*r*r)[:,:,None]
@lru_cache(4)
def grid(h,w):
 return np.meshgrid(np.arange(w,dtype='float32'),np.arange(h,dtype='float32'))
def luminance(x):return cv.transform(x,np.array([[.23,.70,.07]],np.float32))[:,:,None]
def bloom(x,level,detail=1,cut=.67):
 h,w=x.shape[:2]
 m=cv.resize(x,(w//2,h//2),interpolation=cv.INTER_AREA)
 L=luminance(m)
 m=m*np.minimum(1.,9./(L+.01))*np.clip((L-cut*.57)/(L+cut*.67),0,1)
 m=cv.GaussianBlur(m,(0,0),max(.5,w*.00065))
 gain=(m*.08*detail)
 for scale,rad,wgt in [(4,.0028,.15),(8,.0076,.18),(16,.021,.22),(32,.056,.21),(48,.142,.16)]:
  sm=cv.resize(m,(max(1,w//scale),max(1,h//scale)),interpolation=cv.INTER_AREA)
  sm=cv.GaussianBlur(sm,(0,0),max(.6,w*rad/scale))
  gain+=cv.resize(sm,(w//2,h//2),interpolation=cv.INTER_LINEAR)*(wgt*detail if scale<=8 else wgt)
 return x+cv.resize(gain,(w,h))*level
def develop(x,shot,frame=1,ev=0,version=1,grain=0,ca=0):
 np.nan_to_num(x,nan=0,posinf=2048,copy=False)
 x=np.maximum(x,0)
 h,w=x.shape[:2]
 day=shot in ('S01','S02');eve=shot in ('S22','S21')
 V=falloff(h,w)
 val=2.**ev
 if version:
  vignette=.64 if day or eve else .4
  x*=val*np.exp2(-V*vignette)
  x=bloom(x,.133 if day else .16,cut=.49)
 else:x*=val
 display().applyRGB(x)
 if version:
  l=luminance(x)
  sat=1.19 if day else 1.13 if eve else 1.066
  x=cv.addWeighted(x,sat,cv.cvtColor(l,cv.COLOR_GRAY2RGB),1-sat,0)
  if day:
   x=x*np.array([1.012,1.008,.96],np.float32)+np.array([-.005,-.008,.016],np.float32)
   x+=np.array([.017,.008,-.028],np.float32)*l*(1-l)*3.71
  elif eve:
   x=x*np.array([.981,1.,1.015],np.float32)+np.array([.002,0,.003],np.float32)
  x=x*.988+.008
 if ca:
  gx,gy=grid(h,w)
  for ch,s in ((0,.6),(2,-.4)):
   disp=V[:,:,0]*s*ca/w
   x[:,:,ch]=cv.remap(x[:,:,ch],gx+(gx-w/2)*disp,gy+(gy-h/2)*disp,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
 if grain:
  rng=np.random.default_rng(frame+1789)
  grainmap=rng.standard_normal((h,w),dtype='float32')
  grainmap=cv.GaussianBlur(grainmap,(3,3),.52)*grain
  x+=grainmap[:,:,None]
 return np.clip(x,0,1)
def finish(path,out,ev=0,version=1,grain=0,ca=0,depth=8):
 sh=path.stem.split('_')[0]
 frame=int(path.stem.split('_')[-1])
 x=develop(linear(path),sh,frame,ev=ev,version=version,grain=grain,ca=ca)
 return cv.imwrite(str(out),np.rint(x[:,:,::-1]*(2**depth-1)).astype('uint16' if depth==16 else 'uint8'),[cv.IMWRITE_PNG_COMPRESSION,2])
if __name__=='__main__':
 import argparse
 a=argparse.ArgumentParser()
 a.add_argument('files',nargs='+');a.add_argument('--ev',type=float,default=0)
 a.add_argument('--tag',default='cine');a.add_argument('--version',type=int,default=1)
 a.add_argument('--out');a.add_argument('--depth',type=int,default=8);a.add_argument('--grain',type=float,default=0);a.add_argument('--ca',type=float,default=0)
 args=a.parse_args()
 for pat in args.files:
  for x in sorted(glob.glob(pat)):
   p=Path(x);t=time.perf_counter()
   where=Path(args.out) if args.out else p.parent;where.mkdir(exist_ok=True,parents=True)
   target=where/(p.stem+('_'+args.tag if args.tag else '')+'.png')
   assert finish(p,target,args.ev,args.version,args.grain,args.ca,args.depth)
   print(target,'%.2fs'%(time.perf_counter()-t),flush=True)

