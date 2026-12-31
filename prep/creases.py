"""Generate the small scale relief used by the two hands in the balcony insert.
Each line is laid out in millimetres in the local wrist frame. This program
has no image or biometric inputs. Red is depth, green is colour, blue is skin relief."""
from pathlib import Path
import numpy as np
import cv2,math
cv2.setNumThreads(1)
OUT=Path(__file__).resolve().parents[1]/'assets'/'derived'
W,H=1600,2240
N=10.
x,y=np.meshgrid(np.arange(W,dtype='f')*.1-80.,184.-np.arange(H,dtype='f')*.1)
def blend(a,b,t):return a+(b-a)*t
def ease(x,a,b):
 t=np.clip((x-a)/(b-a),0.,1.)
 return t*t*(3-2*t)
def segment(im,knots,a,b,power,weight=.65):
 # Pen, with pressure near the middle and slightly raised lips.
 knots=np.array(knots)*[N,-N]+[800,1840]
 t=np.linspace(0.,1.,95)
 z=t[:,None]
 p=(1.-z)**3*knots[0]+3*z*(1-z)**2*knots[1]+3*z*z*(1-z)*knots[2]+z**3*knots[3]
 x0,y0=np.floor(p.min(axis=0)-60).astype(int);x1,y1=np.ceil(p.max(axis=0)+60).astype(int)
 x0=max(0,x0);y0=max(0,y0);x1=min(W,x1);y1=min(H,y1)
 if y1<=y0 or x1<=x0:return
 P=np.zeros((y1-y0,x1-x0),'f')
 for (u,v),f in zip(p,t):
  r=a+(b-a)*(math.sin(f*math.pi)**.401)
  w=power*(.1+math.sin(f*math.pi)**weight*.87)
  i0=max(0,int(u-x0-4*r*N));j0=max(0,int(v-y0-4*r*N))
  i1=min(x1-x0,int(u-x0+4*r*N)+1);j1=min(y1-y0,int(v-y0+4*r*N)+1)
  if i0>=i1 or j0>=j1:continue
  k=(np.arange(i0,i1,dtype='f')[None,:]-(u-x0))**2+(np.arange(j0,j1,dtype='f')[:,None]-(v-y0))**2
  k=np.exp(-k/(r*N)**2)*w
  q=P[j0:j1,i0:i1];q[:]=np.maximum(q,k)
 im[y0:y1,x0:x1]+=P

def texture(name,seed):
 rng=np.random.default_rng(seed);u=rng.uniform
 def noise(period):
  return cv2.resize(rng.normal(size=(max(3,int(H/(N*period))),max(3,int(W/(N*period))))).astype('f'),(W,H),interpolation=cv2.INTER_CUBIC)
 def warp(dx,dy,fx=.57):
  return dx*noise(.386)+dy*noise(1.219)+fx*noise(4.61)
 # Slight differences in the span of the palm, not mirrored linework.
 p=name=='Vela'
 sm=noise(2.64);fine=noise(.436)
 center=np.zeros_like(x)
 def stroke(path,b=.492,w=.793,a=.113,target=None):
  segment(center if target is None else target,path,a,b,w)
 # Distal, proximal and radial folds. Split the deep grooves at the edge of the pad.
 stroke([(-43,66),(-25,66),(8,66),(18,89)],.739,.834)
 stroke([(-39,63),(-31,66),(-8,65),(2,74)],.321,.584)
 stroke([(-15,68),(-5,68),(5,72),(15,77)],.257,.436)
 stroke([(-22,64),(-9,72),(-5,64),(8,79)],.212,.413)
 stroke([(38,69),(15,72),(1,52),(-35,46 if p else 39)],.636,.868)
 stroke([(35,66),(16,72),(9,57),(2,52)],.283,.584)
 stroke([(-16,45),(-8,48),(8,59),(12,58)],.277,.446)
 stroke([(39,68),(21,66),(-2,46),(10 if p else 5,7)],.663,.914)
 stroke([(33,63),(17,61),(8,39),(10,20)],.368,.54)
 stroke([(8,43),(8,53),(24,68),(28,72)],.219,.46)
 stroke([(-4,4),(-12,22),(2,45),(-4,65)],.316,.426)
 stroke([(-23,7),(-13,10),(5,5),(29,10)],.584,.549)
 stroke([(-24,4),(-1,3),(7,6),(14,2)],.331,.368)
 stroke([(-25,-4),(-11,-6),(14,1),(28,-3)],.431,.418)
 stroke([(15,17),(11,29),(13,41),(39,53)],.272,.407)
 stroke([(12,19),(15,34),(15,47),(44,56)],.28,.33)
 stroke([(36,34),(42,46),(29,53),(30,58)],.284,.43)
 for k in range(126):
  cx=u(-41,39);cy=u(6,94)
  A=u(.3,2.78)
  if cx<0:A-=1.16
  length=u(3,16)
  dx=length*math.cos(A);dy=length*math.sin(A)
  stroke([(cx,cy),(cx+.27*dx+u(-.6,.6),cy+dy*.29),(cx+.79*dx+u(-.5,.5),cy+.72*dy+u(-.6,.6)),(cx+dx,cy+dy)],u(.112,.234),u(.071,.242),.046)
 def spot(x0,y0,sx,sy):
  return np.exp(-((x-x0)/sx)**2-((y-y0)/sy)**2)
 # Low relief. The soft pad of the thumb falls away into the hollow at the centre.
 flush=.5+.028*sm+.033*noise(9.72)
 flush+=.117*spot(26,39,16,23)+.146*spot(-28,44,14,29)-.082*spot(-4,49,16,27)
 u0=x+.361*sm+.11*fine;y0=y+.193*noise(2.71)
 ridge=np.sin(2*np.pi*(np.hypot(.94*u0+19.,.728*y0-9.)*1.892+.726*np.sin(.056*x-.11*y)))
 # Across each interphalangeal joint the fold follows an arc, with 
 # different lengths on either side of its center rather than a uniform ring.
 joints=[[(44,44),(55,64),(60,73),(66,87)],[(25,98),(28,121),(31,141),(32,162)],[(0,98),(-4,128),(-6,151),(-8,172)],[(-18,92),(-27,118),(-32,139),(-39,159)],[(-35,83),(-44,100),(-49,112),(-55,126)]]
 for finger,J in enumerate(joints):
  for i in range(3):
   a,b=J[i];t=np.subtract(J[i+1],J[i]).astype('f');t/=np.linalg.norm(t)
   side=np.array([t[1],-t[0]],'f')
   if i==0:a+=t[0]*2.8;b+=t[1]*2.8
   if i==2 and finger==0:continue
   if i==1 and finger==0:a+=1.74;b+=1.6
   r=([11.13,9.227,9.78,8.676,7.06][finger])*(.88 if i==2 else 1.)
   def arc(offset,lo,hi,amplitude,dep):
    def knot(dx,dy):return np.array([a,b])+dx*r*side+(dy+offset)*t
    dd=u(-.5,.554)
    stroke([knot(lo,-.16),knot(lo*.18,1.24+dd),knot(hi*.31,1.7-dd),knot(hi,.04)],amplitude,dep)
   arc(-.77,-1.07,1.04,.481 if i else .597,.872)
   if i!=2:arc(1.31,-.962,.936,.419,.683)
   else:arc(.91,-.8,.576,.231,.543)
   for k in range(6):
    pos=u(-1.,.61);arc(u(-3.,3.),pos,pos+u(.3,.911),u(.12,.24),u(.138,.371))
   flush+=spot(a,b,9.,5.5)*.092
  a,b=J[3];a-=5.2*t[0];b-=5.2*t[1]
  flush+=.267*spot(a,b,8.71,10.76)
  A=.5*sm+x-a;B=.39*noise(3.6)+y-b
  ridge=blend(ridge,np.sin(13.13*np.hypot(.923*A,.823*B)+2.*np.sin(.356*A-.226*B)),spot(a,b,8.12,14.154))
 # Offset field for the creases and low-contrast microrelief.
 xx=(x+80.)*N+warp(.174,.514,2.43)
 yy=(184.-y)*N+warp(.12,.478,2.11)
 center=cv2.remap(center,xx.astype('f'),yy.astype('f'),interpolation=cv2.INTER_CUBIC)
 center=np.clip(center,0.,1.3)
 rim=cv2.GaussianBlur(center,(0,0),7.7)-cv2.GaussianBlur(center,(0,0),16.1)
 top=np.clip(.532-.411*center+.171*rim+.026*ridge+.019*fine,0.,1.)
 power=(center+.27*cv2.GaussianBlur(center,(0,0),8.4))*(.799+.176*sm+.073*fine)
 rgb=np.stack([power,flush,top],axis=-1)
 rgb=np.clip(rgb*65535,0,65535).astype('uint16')
 f=OUT/('engrave_'+name+'.png')
 assert cv2.imwrite(str(f),rgb[:,:,::-1],[cv2.IMWRITE_PNG_COMPRESSION,3])
 print(f,f.stat().st_size)
if __name__=='__main__':
 for name,seed in [('Eran',629),('Vela',171)]:
  texture(name,seed)
