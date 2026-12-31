"""Surface contacts of the Nautolan. The local C++ kernel is optional for playback.
Compile the small source on the host when generating a new player. Smooth
the residual in the same armature space as all the other garment correctives."""
import ctypes,subprocess
from atelier.kelp import *
from functools import lru_cache
from pathlib import Path
@lru_cache
def kernel():
 src=Path(__file__).resolve().with_name('filaments.cpp')
 out=ROOT/'work/native'
 out.mkdir(parents=True,exist_ok=True)
 lib=out/'filaments.so'
 if not lib.exists() or lib.stat().st_mtime<src.stat().st_mtime:
  import os
  tmp=out/f'filaments.{os.getpid()}.building'
  subprocess.run(['g++','-std=c++17','-O3','-fPIC','-shared',str(src),'-o',str(tmp)],check=True)
  tmp.replace(lib)
 fn=ctypes.CDLL(str(lib)).settle
 p=ctypes.c_void_p;i=ctypes.c_int
 fn.argtypes=[i,i,p,p,p,p,i,p,i]
 fn.restype=i
 return fn
def hydra(a):
 if a.edition!=7 or 'strand' not in sc().get('Variant','').split('+'):return
 strands=[item for item in a.patterns if isinstance(item,Cord)]
 if not strands:return
 a.patterns=[item for item in a.patterns if not isinstance(item,Cord)]
 a.patterns.append(Fringe(a,strands))
def thin(points,res):
 # Rest-space voxel filter for the smaller rings and interior facings.
 ix=np.floor(points*res).astype(np.int64)
 idx=(ix[:,0]*1507+ix[:,1])*2627+ix[:,2]
 return np.unique(idx,return_index=True)[1]
class Gauge:
 def __init__(self,a,ob,group):
  self.a=a;self.group=group
  self.pattern=next((t for t in getattr(a,'patterns',[]) if getattr(t,'o',None)==ob),None)
  self.o=ob
  vs=np.empty((len(ob.data.vertices),3),'f');ob.data.vertices.foreach_get('co',vs.ravel())
  self.origin=origin(a)
  if group==2:
   # Seat 11 shares the chair-local coordinates used by the visitor.
   self.v=vs[vs[:,2]>.482]
   self.mode='fixed'
   return
  keep=(vs[:,2]>a.H*.397)&(abs(vs[:,0])<.413)
  if group==4:keep&=(vs[:,2]>a.H*.542)
  if group==3:keep&=(vs[:,2]>a.H*.607)
  vs=vs[keep];ids=thin(vs,268 if group!=4 else 182)
  self.ids=np.where(keep)[0][ids]
  self.v=vs[ids]
  self.mode='bound'
  self.n=[g.name for g in ob.vertex_groups]
  self.weight=np.zeros((len(self.v),len(self.n)))
  for k,j in enumerate(self.ids):
   for g in ob.data.vertices[int(j)].groups:self.weight[k,g.group]=g.weight
  self.weight/=np.maximum(1.e-12,self.weight.sum(1,keepdims=True))
 def get(self,T,f):
  q=self.v
  if self.mode=='fixed':
   B=T['world']
   q=q@np.array(B.to_3x3()).T+np.array(B.translation)
  else:
   if self.pattern and f in self.pattern.frames:q=q+self.pattern.frames[f][self.ids]
   if self.n!=['Chest']:
    if len(self.n)==1:
     B=T[self.n[0]];q=q@np.array(B.to_3x3()).T+np.array(B.translation)
    else:q=skinning(self.n,self.weight,T,q)[0]
  q=(q-np.array(self.origin))*1000.
  if self.group==2:q=q[(q[:,1]>.16*1000)&(q[:,1]<462.)&(abs(q[:,0])<353.)]
  if self.group==3:q=q[(abs(q[:,0])<331.)&(q[:,2]<-192.)]
  if self.group==4:q=q[(q[:,2]>-734.)&(q[:,1]<-169.)]
  return np.c_[q,np.full(len(q),self.group)]
def mapline(s,t,x):
 return np.stack([np.interp(t,s,c) for c in x.T],axis=1)
def restrain(a,cord,cx,H):
 # Use one twist field shared by all roots. Per-tendril interpolation
 # of the end positions would collapse the fan at large turns.
 p=cord.row.copy()
 z=p[:,2].copy()
 j=cord.j
 s=cord.s
 isFront=j==4
 yaw=atan2(H[1][0],H[0][0])
 T=np.array(H.to_3x3())
 d=np.array(H@V(cord.base))-cord.base;d*=1000.
 anchor=np.array(a.j0('head')-V(cord.base))*1.e3
 soft=sf(z,-278. if isFront else -236.,-87. if isFront else -52.)
 # Outer shafts lie a little higher and do not displace the roots below.
 tilt=H.to_quaternion().to_euler('XYZ')
 for i,w in enumerate(soft):
  if w<=0.:continue
  R=Euler(tuple(w*t for t in tilt),'XYZ').to_matrix()
  p[i,:3]=np.array(R@V(p[i,:3]-anchor))+anchor
 if isFront:
  # The forward lobes skim the notch above the clavicle then travel down the
  # sternum. Lift is shared by both shoulders when the head turns away.
  lateral=abs(yaw)*sf(z,-63.,-152.)*sf(z,-256.,-152.)
  p[:,0]+=s*(21.+45.*s*yaw)*lateral
  p[:,1]-=(23.+11.*s*yaw)*lateral
  p[:,2]+=37.6*np.exp(-((z+158.)/51.)**2)
  p[:,1]-=14.2*np.exp(-((z+169.)/71.)**2)
  if cord.chair:
   p[:,2]+=26.*sf(z,-488.,-606.)
   p[:,0]-=s*27.*sf(z,-311.,-486.)*sf(z,-702.,-586.)
   p[:,0]-=s*(14.7 if s<0 else 3.5)*np.exp(-((z+607.)/63.)**2)
 else:
  p[:,3]*=(1.-.191*sf(z,-39.,-125.))
  p[:,0]*=1.-.14*sf(z,-121.,-238.) if cord.chair else 1.
  if j<=2:
   p[:,1]+=sf(z,-31.,-136.)*sf(z,-539.,-249.)*(5. if not cord.chair else -8.)
   p[:,2]+=24.*np.exp(-((z+213.)/139.)**2)
  if cord.chair:
   p[:,1]-=sf(z,-118.,-198.)*sf(z,-475.,-259.)*19.5
   p[:,1]-=max(0.,yaw*s)*sf(z,-106.,-257.)*sf(z,-514.,-321.)*18.8
   p[:,1]+=14.83*sf(z,-357.,-477.)*sf(z,-644.,-574.)
  p[:,2]+=28.*np.exp(-((z+129.)/59.)**2)
 progress=sf(cord.b[0],276.,cord.b[0][-1])
 gravity=np.array(cx.to_3x3())@np.array((0.,0.,-1.))
 p[:,0]+=progress*((34. if cord.chair else 219.)*gravity[0]+yaw*(13. if isFront else -7.7))
 p[:,1]+=progress*((41. if cord.chair else 127.)*gravity[1]+yaw*s*6.5)
 return p
class Fringe:
 def __init__(self,a,cords):
  self.a=a;self.c=cords;self.surface=[]
  self.m=57
  self.fn=kernel()
  tags=[('Cloak • neck binding',1),('Cloak • back and turned front',0),('Cloak • sleeve',3),
    ('Fall • ',4),('Weapon • hanging hilt',6),('Travel • turned',0),('Shirt •',0),('Sash',5)]
  for o in a.co.objects:
   if o.type!='MESH':continue
   for txt,num in tags:
    if txt in o.name and 'seam' not in o.name:
     self.surface.append(Gauge(a,o,num));break
  if a.form=='chair':
   for o in sc().objects:
    if o.type=='MESH' and o.name.startswith('Seat 11 ') and '• hide' in o.name:
     self.surface.append(Gauge(a,o,2))
  self.samples=[]
  self.last=None;self.samples_logged=[]
  for c in self.c:
   self.samples.append(np.linspace(0.,c.b[0][-1],self.m))
 def capture(self,f,D):
  a=self.a
  cx=D['Chest'].inverted()
  T={k:cx@v for k,v in D.items()};T['world']=cx
  cloud=np.ascontiguousarray(np.concatenate([g.get(T,f) for g in self.surface]),dtype=np.float64)
  pts=[];radii=[];w=[];rest=[]
  for c,t in zip(self.c,self.samples):
   q=restrain(a,c,cx,T['Head'])
   g=drift(q,(c.b[0],t))
   pts.append(g[:,:3])
   r=g[:,3]+np.interp(t,c.b[1],c.peaks)
   pad=(3.7 if c.j==4 else 1.63)*sf(t,47.,91.)*sf(t,416.,223.)
   if c.j==4:pad+=4.74*sf(t,352.,428.)*sf(t,643.,564.)
   radii.append(np.maximum(3.,r*1.05+pad))
   w.append(sf(t,36.,117.) if c.j==4 else sf(t,41.,136.))
   rest.append(np.r_[0.,np.diff(t)])
  base=np.ascontiguousarray(pts)
  x=base.copy()
  if self.last is not None:
   # Warm start only the compliant sections. The rigid contact area
   # is reset so there is no lag when the actor takes another look.
   mix=sf(np.array(w),.12,.951)*.634
   x+=mix[:,:,None]*self.last
  R=np.ascontiguousarray(radii)
  W=np.ascontiguousarray(w);L=np.ascontiguousarray(rest)
  err=self.fn(len(x),self.m,x.ctypes.data,R.ctypes.data,W.ctypes.data,L.ctypes.data,len(cloud),cloud.ctypes.data,75 if self.last is None else 39)
  if err:raise RuntimeError(('kernel failure',err,len(cloud)))
  self.last=x-base
  self.samples_logged.append(np.linalg.norm(self.last,axis=2).max())
  for i,(c,t) in enumerate(zip(self.c,self.samples)):
   v=x[i].copy()
   for _ in range(4):v[1:-1]+=.179*(v[2:]+v[:-2]-2.*v[1:-1])
   xyz=c.xyz.copy();xyz[:,:3]=drift(v,(t,c.b[1]))
   if c.j!=4:xyz[:,3]*=1.-.191*sf(xyz[:,2],-39.,-125.)
   ideal=c.form(xyz).reshape(-1,3)
   std,rot=skinning(c.n,c.weights,T,c.v)
   c.frames[f]=(rot.transpose((0,2,1))@(ideal-std)[...,None])[:,:,0]
 def set(self):
  print('BED',len(self.surface),'colliders',len(self.samples_logged),'poses',round(max(self.samples_logged),3),'mm',flush=True)
  for c in self.c:c.set()
