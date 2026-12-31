"""Exposure, runoff and masonry keys for the upper north return and the inclined shell.
Bake in metres at the actual outlets. RGB = deposition, washed streaks, ashlar relief.
No photographic input."""
from pathlib import Path
import numpy as np
import cv2 as cv
cv.setNumThreads(1)
out=Path(__file__).resolve().parents[1]/'assets/derived'

def atlas(pier):
 rng=np.random.default_rng(4113 if pier else 1113)
 u=rng.uniform
 size,x0,x1,z0,z1=((13,358.,522.,269.,433.) if pier else (10,34.,414.,166.,413.))
 nx=round(size*(x1-x0));nz=round(size*(z1-z0))
 xx=x0+(.5+np.arange(nx,dtype='f'))/size
 zz=z1-(.5+np.arange(nz,dtype='f'))/size
 def px(x):return round((x-x0)*size)
 def row(z):return round((z1-z)*size)
 def noise(w,h):
  return cv.resize(rng.normal(0.,1.,(max(3,round((z1-z0)/h)),max(3,round((x1-x0)/w)))).astype('f'),(nx,nz),interpolation=cv.INTER_CUBIC)
 def smear(x,z,width,drop,weight=1.,kernels=10,wash=.2,shelter=0.):
  # Broad catchment and broken exterior fingers. The sides of a sheet gather in ribs.
  xa=max(0,px(x-3.*width));xb=min(nx,px(x+3.*width)+1)
  ia=max(0,row(z+.21));ib=min(nz,row(z-drop*2.856)+1)
  if xa>=xb or ia>=ib:return
  dx=xx[None,xa:xb]-x
  dy=np.maximum(z-zz[ia:ib,None],0)
  fac=dy/drop
  A=dx+u(-.06,.11)*width*fac**1.15
  d=abs(A)/width
  signal=np.exp(-1.83*d**2-1.49*fac)
  c=float(u(.44,1.2));amount=signal*c
  scour=signal*.164
  for i in range(kernels):
   p=u(-1.33,1.33)
   a=max(.055,width*u(.013,.16))
   b=u(.12,2.1)
   reach=np.maximum(0,1-fac/b)
   d=abs(A-(p+u(-.092,.074)*fac)*width)/a
   # Silt stays below the drip, cleaner stone in the centre of the heaviest streams.
   s=(np.exp(-1.33*d**1.56)*reach)
   washed=i%4==2
   if not washed:amount+=s*u(.187,.93)
   else:scour+=s*u(.42,.911)
  amount*=weight
  slit=np.s_[ia:ib,xa:xb]
  soil[slit]=soil[slit]+amount*.848
  clean[slit]+=scour*wash
  if shelter>0:
   b=max(0,row(z+.29))
   soil[b:ia+1,xa:xb]+=shelter*signal[:1,:]
 shape=(nz,nx)
 soil=np.zeros(shape,'f');clean=np.zeros(shape,'f')
 height=np.full(shape,.72,'f')
 slab=np.zeros(shape,'f')
 joint=np.zeros(shape,'f')
 def hor(x,z,x2,a=.7):
  if not z0<z<z1:return
  iy=row(z);ix=max(0,px(x));jx=min(nx,px(x2))
  if jx<=ix:return
  joint[iy,ix:jx]=a
 def course(x,x2,y,y2,sizes,v):
  if y>z1 or y2<z0 or x>x1 or x2<x0:return
  Y=np.linspace(y,y2,v+1)
  for k,(l,h) in enumerate(zip(Y,Y[1:])):
   sx=np.array(sizes if k%2==1 else list(reversed(sizes)))
   if k%2==0 and len(sx)>2:sx=np.roll(sx,k//2+1)
   X=np.r_[x,x+(x2-x)*sx.cumsum()/sx.sum()]
   ia=max(0,row(h));ib=min(nz,row(l))
   if k:hor(x,l,x2,u(.236,.474))
   if ia>=ib:continue
   for i,(xA,xB) in enumerate(zip(X,X[1:])):
    xa=max(0,px(xA));xb=min(nx,px(xB))
    if xa>=xb:continue
    # Subtle change in pitch and exposure, occasional inserts of younger stone.
    peak=(rng.random()<.047)
    dw=u(.067,.23) if peak else u(-.068,.068)
    slab[ia:ib,xa:xb]=dw
    if i and xa>0:
     joint[ia:ib,xa]=u(.319,.536)
     smear(xA,h,u(.23,.714),u(.87,3.92),u(.075,.196),3,.13)
    if peak and xb-xa>26:
     hor(xA,h,xB,.489)
     hor(xA,l,xB,.376)
     xa+=int(u(.19,.68)*(xb-xa))
     ya=ia+round(.62*(ib-ia))
     add=round(size*u(.11,.32))
     joint[ya:ya+add,xa:xa+3*add]+=.3
     joint[ya+1:ya+add,xa+1:xa+3*add-1]-=.264
 if pier:
  for j in range(9):
   x=506-17.45*j
   for k in range(20):
    z=141+k*15.2
    course(x-8.595,x+8.595,z-7.55,z+7.55,[1,2,1.52] if (j+k)%3 else [2,1,1],4)
    for s in (-1,1):
     if not z0<=z<=z1:continue
     smear(x+s*8.559,z+7.448,.58,u(5,10),.199,5,.236)
    if 401.+7>z and z>358.:smear(x+u(-8.,8.),z+7.36,u(.25,1.46),u(4,14),u(.077,.163),8,.211)
   for s in (-1,1):
    smear(x+s*6.958,410.521,u(.561,1.12),u(5.39,16.76),u(.495,.741),12,.729)
    smear(x+s*6.35,414.28,.462,u(2,7),.28,6,.43)
    smear(x+s*5.73,433.145,1.,6.584,.287,8,.27)
    if not j%4:
     for z in (431.,422.,410.,401.,384.,363.,341.,318.,300.,277.):
      smear(x+s*2.36,z,u(.77,2.415),u(8.,20.),u(.238,.437),17,.368)
   for z in (401.,420.,424.,375.,316.):
    smear(x+u(-4,4),z-.44,u(3.,5.88),u(1.8,4.11),u(.111,.184),19,.29)
   for k in range(5):
    if not j%4 and k==2:continue
    smear(x+(k-2)*2.516,410.446,u(.284,.683),u(.85,6.85),u(.185,.382),6,.219)
  for k in range(19):smear(507.765-k*8.212,432.438,1.2,u(3,12),.193,8,.391)
  ledges=(431.58,424.,420.,410.43,401.,375.,316.)
 else:
  for j in range(18):
   z=130+j*274/18+.12;zt=z+274/18-.25
   xA=49;xB=495-(z-130)*(144/274)-.46
   w=40.4;offset=(j%4)*10
   edges=sorted(set([xA,xB]+[k*w+offset for k in range(1,14) if xA+4<k*w+offset<xB-11]))
   for lo,hi in zip(edges,edges[1:]):
    if hi-lo>28:sizes=[1.,2.,2.,.944,1.26]
    elif hi-lo>19:sizes=[1.,1.472,1.914]
    else:sizes=[1.161,1.]
    course(lo+.115,hi-.115,z,zt,sizes,4 if j%3 else 3)
    if zt<z0:continue
    for v in (0,1):
     smear(u(lo+1.,hi),zt-.08,u(.72,2.34),u(2.116,9.8),u(.11,.222),6,.21)
    smear(lo+.111,zt-.13,.88,u(6,15),u(.2,.314),9,.413)
    if hi>384:continue
    smear(u(lo,hi),zt-.08,u(3.,9.),u(.75,3.6),.09,11,.115)
  for j in range(43):
   x=53.7+j*6.92
   if j%4==0:
    smear(x,403.,u(1.885,5.12),u(11.,27.),u(.19,.398),19,.691)
   for dx in (-1.94,0,1.94):
    smear(x+dx,402.013,u(.38,1.041),u(4.7,21.9),u(.162,.373),6,.58)
  for x in (53.,147.8,157.9,244.1,254.2,291.,296.2,302.4,308.6,314.8,321.):
   smear(x,403.,u(1.81,3.56),u(44.,139.),.29,11,.213)
   for z in (400.,376.,358.,331.,324.,286.,255.):
    smear(x+u(-2.,1.9),z,u(.664,2.045),u(8,31),.274,9,.481)
  ledges=(402.,)
 for z in ledges:
  dy=z-zz[:,None]
  soil+=np.exp(-np.maximum(0.,dy)*.578)*(dy>=0)*(.135 if z!=410.43 else .089)
 streaks=noise(.133,3.7)
 weather=noise(.743,11.437)
 patina=noise(9.59,2.253)
 # Allow capillary spread at a vertical joint. The trajectory is never periodic.
 path=np.arange(nx,dtype='f')[None,:]+noise(.663,4.933)*.248+noise(3.288,7.414)*.592
 bendy=np.arange(nz,dtype='f')[:,None]+patina*.187
 def advection(q):return cv.remap(q,path,bendy,interpolation=cv.INTER_LINEAR,borderMode=cv.BORDER_REPLICATE)
 soil=advection(soil)
 clean=advection(clean)
 soil*=np.clip(1.+streaks*.276+weather*.335+patina*.129,.096,2.18)
 clean*=np.clip(1.+streaks*.13+weather*.211,.179,1.819)
 soil=soil+.039+.043*noise(.273,3.174)+.034*patina+.039*weather-slab*.54
 clean=clean+.149+slab*.685+.083*noise(2.737,6.127)
 # Tiny interruptions in the joint disappear before the principal ashlar joint.
 grit=noise(.127,.114)
 joint=np.clip(joint*(.982+np.maximum(-.46,grit*.303)),0.,1.)
 joint=joint*.589+cv.GaussianBlur(joint,(3,3),.614)*.92
 pitting=noise(.39,.27)*.5+grit*.374
 chips=joint*np.maximum(.0,pitting)*2.11
 chips=cv.dilate(chips,np.array([[0,1,0],[1,1,1],[0,1,0]],'uint8'))
 chips=np.clip(chips-.58,0.,.731)
 height=height+slab*.193-joint*.74-chips*.611-soil*.091+grit*.017
 soil=soil+joint*.519+chips*.286
 data=np.dstack((height,clean,soil))
 dst=out/('drip_return.png' if pier else 'drip_slope.png')
 assert cv.imwrite(str(dst),np.clip(data*255.,0,255).astype('uint8'))
 print(dst,x0,x1,z0,z1,size,data.shape,np.round(data.mean((0,1)),3),flush=True)
if __name__=='__main__':
 out.mkdir(exist_ok=True,parents=True)
 atlas(True)
 atlas(False)
