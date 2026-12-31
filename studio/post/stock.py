"""Production grade. Half-float EXR input, actual Blender OCIO, float throughout, 16-bit handoff.
The one original C++ translation unit only fuses per-pixel arithmetic, with no image I/O.
"""
from develop import *
import ctypes as ct,subprocess
import csv,shutil
F=ct.c_float;I=ct.c_int;P=ct.c_void_p
@lru_cache(None)
def library():
 path=ROOT/'work/cache/finish.so'
 src=ROOT/'studio/post/finish.cc'
 if not path.exists() or src.stat().st_mtime>path.stat().st_mtime:
  path.parent.mkdir(parents=True,exist_ok=True)
  part=path.with_name('tmp-%s.so'%os.getpid())
  subprocess.run([os.getenv('CXX','g++'),'-std=c++17','-fPIC','-O3','-ffast-math','-shared',str(src),'-o',str(part)],check=True)
  part.replace(path)
 h=ct.CDLL(str(path))
 for fun,signature in [('softgate',[P,I,I]+[F]*5),('silver',[P,I,P,P,F,F]),('stock',[P,I]+[F]*8),('contact',[P,P,P,P,I]+[F]*4),('to16',[P,P,I])]:
  f=getattr(h,fun);f.argtypes=signature;f.restype=None
 return h
def ptr(x):
 if not x.flags.c_contiguous or x.dtype!=np.float32:raise ValueError(str((x.shape,x.dtype,x.strides)))
 return x.ctypes.data
def quantize(x):
 y=np.empty(x.shape,'uint16')
 library().to16(y.ctypes.data,ptr(x),x.size)
 return y
def lightbreath(x):
 h,w=x.shape[:2]
 m=cv.resize(x,(w//2,h//2),interpolation=cv.INTER_AREA)
 L=luminance(m)
 # A soft knee in scene light. A few hot samples must not flood the image.
 v=m*np.minimum(1.,10./(L+.01))*np.clip((L-.29)/(L+.38),0,1)
 red=np.minimum(6.1,np.maximum(0.,L-1.36))
 near=cv.GaussianBlur(red,(0,0),max(.45,w*.00074))
 far=cv.GaussianBlur(cv.resize(red,(w//8,h//8),interpolation=cv.INTER_AREA),(0,0),max(.69,w*.00426/8))
 q=cv.addWeighted(near,.72,cv.resize(far,(w//2,h//2)),.28,0)
 m=cv.GaussianBlur(v,(0,0),max(.45,w*.000573))
 wide=m*.083
 for d,r,u in [(4,.00276,.169),(8,.0076,.172),(16,.0209,.215),(32,.056,.21),(48,.142,.151)]:
  sm=cv.resize(m,(max(1,w//d),max(1,h//d)),interpolation=cv.INTER_AREA)
  sm=cv.GaussianBlur(sm,(0,0),max(.6,w*r/d))
  cv.addWeighted(wide,1,cv.resize(sm,(w//2,h//2)),u,0,dst=wide)
 return cv.resize(wide,(w,h)),cv.resize(q,(w,h))
def expose(shot):
 return [0.,0.,-.065,-.19,-.03,.17,-.15,-.32,-.14,-.16,-.19,-.15,-.075,.12,-.148,-.063,-.096,-.075,-.055,-.012,-.081,.0,-.063,-.061,-.075,-.012][int(shot[1:])-1]
def recipe(shot,frame=1,version=2):
 n=int(shot[1:])
 ev=expose(shot);balance=(0.,0.,0.)
 contrast=.075;sat=1.094;cool=.024;warm=.011;amber=.083;sky=.016
 toe=.001;noir=.016
 vig=.406;scatter=.14;halo=.033;micro=.097;clarity=.077
 if n in (1,2):
  vig=.579;sat=1.16;contrast=.053;warm=.036;cool=.024;amber=.028
  balance=(.026,.019,-.097)
  scatter=.127;halo=.049;sky=.006;clarity=.094
 if 3<=n<=6 or n==24:
  sat=1.112;cool=.031;warm=.008;amber=.082;balance=(-.053,.041,.106)
  if n==3:balance=(0,.038,.061)
  if n in (4,6):scatter=.125;micro=.065;clarity=.053
 if 7<=n<=9:
  scatter=.153;halo=.029;contrast=.078;cool=.018;sky=.025;balance=(.012,.036,.009)
  if n==8:sat=1.078;clarity=.043;micro=.061
 if 10<=n<=13 or n==25:
  sat=1.137;amber=.103;balance=(-.033,.053,.137);cool=.034;contrast=.082
  scatter=.129;halo=.038;warm=.013
  if n in (10,11):scatter=.175;halo=.016
  if n in (11,25):clarity=.042;micro=.061
 if n==14:
  sat=1.092;scatter=.15;halo=.048;cool=.021;toe=-.003;warm=.016
 if 15<=n<=18 or n==23:
  cool=.024;contrast=.057;balance=(-.073,.021,.116)
  sat=1.042;warm=.008;scatter=.134;halo=.026;sky=.019;amber=.067
  if n in (17,18):clarity=.056;micro=.067
 if 19<=n<=21 or n==26:
  cool=.023;contrast=.047;balance=(-.036,.042,.026)
  sat=1.081;warm=.015;amber=.08;sky=.019;halo=.025;vig=.36;clarity=.059;micro=.067
 if n==22:
  cool=.012;balance=(-.021,.006,.034);sat=1.117;sky=.013;vig=.501;warm=.011;toe=.003
  contrast=.043;amber=.028;halo=.038;scatter=.16
 if version==3:
  cool*=1.51;warm*=1.36;contrast+=.089;sat+=.071;vig+=.169;noir=.021;halo*=1.667;scatter+=.027
 if version==4:
  cool*=.781;warm*=.44;contrast-=.035;sat-=.041;vig-=.117;noir=.022;halo*=.591;scatter-=.013;micro*=.85
 return dict(ev=ev,gate=(vig,*balance),stock=(contrast,sat,toe,cool,warm,amber,sky,noir),glow=(scatter,halo),contact=(micro,clarity))
def process(x,shot,f,version=2,fade=True,grain=.00385,trim=0.,ca=.49,principal=True):
 h,w=x.shape[:2]
 if x.dtype!=np.float32 or not x.flags.c_contiguous:x=np.ascontiguousarray(x,dtype='float32')
 if not np.isfinite(x).all():raise ValueError('Non-finite radiance '+shot+'/'+str(f))
 if version<2:return develop(x,shot,f,expose(shot)+trim,version,grain,.0)
 if principal and shot=='S07' and w*9==h*16 and 1<=f<=144:
  from windows import archive
  archive(x,f)
 H=library();N=h*w;address=ptr(x)
 r=recipe(shot,f,version)
 H.softgate(address,w,h,r['ev']+trim,*r['gate'])
 veil,amber=lightbreath(x)
 H.silver(address,N,ptr(veil),ptr(amber),*r['glow'])
 del veil,amber
 display().applyRGB(x)
 H.stock(address,N,*r['stock'])
 if ca and w>=1536:
  gx,gy=grid(h,w)
  for ch,s in ((0,.58),(2,-.42)):
   k=falloff(h,w)[:,:,0]*s*ca/w
   x[:,:,ch]=cv.remap(x[:,:,ch],gx+(gx-w/2)*k,gy+(gy-h/2)*k,cv.INTER_LINEAR,borderMode=cv.BORDER_REFLECT)
 l=luminance(x)
 sh=cv.GaussianBlur(l,(0,0),max(.54,w/3440))
 broad=cv.resize(cv.GaussianBlur(cv.resize(l,(w//4,h//4),interpolation=cv.INTER_AREA),(0,0),max(.61,w/1370)),(w,h))
 noise=np.random.default_rng(427658+1000*int(shot[1:])+f).standard_normal((h,w),dtype='float32')
 cv.GaussianBlur(noise,(3,3),.538,dst=noise)
 opacity=1.
 if fade and shot=='S22' and f>153:
  a=np.clip((191.-f)/38.,0.,1.);opacity=a*a*(3.-2.*a)
 H.contact(address,ptr(sh),ptr(broad),ptr(noise),N,*r['contact'],grain,opacity)
 return x
def raw(n,f):
 name=f'S{n:02d}';p=name+'_%04d.exr'%f
 for q in [ROOT/'work/render'/name/p,ROOT/'work/preview/anim'/p]:
  if q.exists():return q
 raise FileNotFoundError(p)
if __name__=='__main__':
 import argparse
 a=argparse.ArgumentParser()
 a.add_argument('frames',nargs='+',help='01.96 07.112 etc')
 a.add_argument('-v','--versions',default='1,2,3,4')
 a.add_argument('-w','--width',type=int,default=1120)
 a.add_argument('--resize-first',action='store_true')
 a.add_argument('--crop',type=int,nargs=4)
 a.add_argument('--trim',type=float,default=0.)
 a.add_argument('--tag',default='print')
 args=a.parse_args()
 out=ROOT/'work/preview'/args.tag;out.mkdir(exist_ok=True)
 for item in args.frames:
  n,f=map(int,item.split('.'))
  path=raw(n,f);X=linear(path)
  if args.resize_first and args.width<X.shape[1]:X=cv.resize(X,(args.width,round(args.width*9/16)),interpolation=cv.INTER_AREA)
  for v in args.versions.split(','):
   t=time.perf_counter()
   im=process(X.copy(),path.name[:3],f,int(v),trim=args.trim)
   if args.crop:
    x,y,w,h=args.crop;im=im[y:y+h,x:x+w]
   elif 0<args.width<im.shape[1]:im=cv.resize(im,(args.width,round(args.width*9/16)),interpolation=cv.INTER_AREA)
   file=out/(path.stem+'_'+v+'.png')
   assert cv.imwrite(str(file),np.rint(im[:,:,::-1]*255).astype('uint8'))
   print(file.name,'%.2f'%(time.perf_counter()-t),flush=True)

