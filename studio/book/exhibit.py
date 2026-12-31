"""Develop real spherical plates and package them for an offline viewer.
No extra highlights, clouds or background cards. The colour pipeline is shared
with the movie, but convolution wraps at the meridian, and lens effects such
as corner fall-off and channel displacement are not applied to longitudes."""
from panorama import *
import numpy as np, base64
sys.path.insert(0,str(ROOT/'studio/post'))
from cut import *
cv.setNumThreads(2)
def finish(p,opt,trim=0.):
 meta=json.loads(p.with_suffix('.json').read_text())
 name=meta['name']
 s=name if name!='Procession' else {'aisle':'S05','west':'S05','record':'S07','index':'S07'}.get(p.stem,'S03')
 x=linear(p)
 h,w=x.shape[:2]
 assert w==2*h==meta['width'] and np.isfinite(x).all()
 H=library();N=w*h;address=ptr(x)
 r=recipe(s,min(meta['frame'],shots[s]),2)
 H.softgate(address,w,h,meta['ev']+trim,0.,*r['gate'][1:])
 pad=(w//8)//16*16
 # Wrap light bleeding and optical softness at the just-behind-the-viewer seam.
 big=cv.copyMakeBorder(x,0,0,pad,pad,cv.BORDER_WRAP)
 veil,warm=lightbreath(big)
 del big
 veil=np.ascontiguousarray(veil[:,pad:-pad]);warm=np.ascontiguousarray(warm[:,pad:-pad])
 H.silver(address,N,ptr(veil),ptr(warm),r['glow'][0]*.718,r['glow'][1]*.82)
 del veil,warm
 display().applyRGB(x)
 H.stock(address,N,*r['stock'])
 l=luminance(x)
 y=cv.copyMakeBorder(l,0,0,16,16,cv.BORDER_WRAP)
 sh=np.ascontiguousarray(cv.GaussianBlur(y,(0,0),max(.493,w/7168))[:,16:-16])
 broad=np.ascontiguousarray(cv.GaussianBlur(y,(0,0),max(.93,w/1080))[:,16:-16])
 noise=np.random.default_rng(14779+meta['frame']).standard_normal((h,w),dtype='float32')
 cv.GaussianBlur(noise,(3,3),.588,dst=noise)
 H.contact(address,ptr(sh),ptr(broad),ptr(noise),N,*r['contact'],.0024,1.)
 # Round off the single-pixel sampling singularity exactly at the poles.
 for m in [x,x[::-1]]:
  n=max(2,w//1450)
  avg=m[0].mean(0)
  a=np.linspace(.0,1.,n).reshape(-1,1,1)
  m[:n]=avg+(m[:n]-avg)*a
 jpg=np.rint(x[:,:,::-1]*255.).astype('uint8')
 dest=p.with_suffix('.jpg')
 opts=[cv.IMWRITE_JPEG_QUALITY,96,cv.IMWRITE_JPEG_OPTIMIZE,1,cv.IMWRITE_JPEG_SAMPLING_FACTOR,cv.IMWRITE_JPEG_SAMPLING_FACTOR_444]
 cvsave(dest,jpg,opts)
 print(p.stem,w,round(meta['ev']+trim,4),round(dest.stat().st_size*1e-6,2),round(float(l.mean()),4),flush=True)
 if opt:
  TARGET.mkdir(exist_ok=True,parents=True)
  dest2=TARGET/dest.name
  shutil.copyfile(dest,dest2)
  src=dest.read_bytes()
  # file:// cannot fetch external textures via WebGL in most browsers.
  # Provide a lazy local script containing a single base64 JPEG per room.
  target=TARGET/(p.stem+'.js')
  target.write_bytes(b'window.TempleMap.load("'+p.stem.encode()+b'","data:image/jpeg;base64,'+base64.b64encode(src)+b'");\n')
  meta['ev']=round(meta['ev']+trim,4)
  (TARGET/(p.stem+'.json')).write_text(json.dumps(meta,ensure_ascii=False,indent=1)+'\n')
if __name__=='__main__':
 q=argparse.ArgumentParser(description=__doc__)
 q.add_argument('tag')
 q.add_argument('keys',nargs='?',default='all')
 q.add_argument('--trim',type=float,default=0.)
 q.add_argument('--public',action='store_true')
 a=q.parse_args()
 src=PATH/a.tag
 for key in rooms if a.keys=='all' else a.keys.split(','):
  p=src/(key+'.exr')
  if p.is_file():finish(p,a.public,a.trim)
  elif a.keys!='all':raise FileNotFoundError(str(p))
