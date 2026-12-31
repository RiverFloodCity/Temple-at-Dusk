"""Seat 7. Hold both tapered lobes against the embroidered lap.
Track the actual hem and seam heights in pelvis space, over a collar
of samples along each taper. Solve signed displacements along gravity,
preserving arc length to first order and distributing each contact over
a short span instead of making dents at the contact vertices.
"""
from atelier.ease import *
class Lap(ease):
 def __init__(self,a,o,arc):
  super().__init__(a,o,0,None,None)
  self.idx=np.where((arc[:,2]<-432.)&(arc[:,1]<-45.))[0]
  self.samples=-arc[self.idx,2]
  self.sign=arc[self.idx,0]>0
  self.lap=None
  self.t=np.arange(419,937,7.)
  self.bin=np.int32(np.round((self.samples-self.t[0])/7.))
  self.free=sf(self.t,489.,621.)
 def support(self):
  floor=np.full((102,106),-.26)
  for o in self.a.co.objects:
   if ' • Fall • ' not in o.name or o.type!='MESH':continue
   v=np.empty((len(o.data.vertices),3),'f');o.data.vertices.foreach_get('co',v.ravel())
   # Bilinear samples between rings and at the raised border of the panel.
   edge=np.empty((len(o.data.edges),2),'i');o.data.edges.foreach_get('vertices',edge.ravel())
   p=np.r_[v,v[edge].mean(1)]
   p=p[(p[:,1]<-.172)&(p[:,0]<.38)&(p[:,0]>-.38)]
   p=p[p[:,1]>-.739]
   i,j=self.pixel(p)
   np.maximum.at(floor,(i,j),p[:,2])
  for _ in range(3):
   z=floor.copy()
   for k in (0,1):
    z=np.maximum(z,np.maximum(np.roll(z,1,k),np.roll(z,-1,k))-.00346)
   floor=z
  self.lap=floor
 def pixel(self,v):
  return np.int32(np.clip(np.rint(v[:,0]*131.+51.),1,100)),np.int32(np.clip(np.rint(-v[:,1]*131.+1.),1,104))
 def capture(self,f,D):
  if self.lap is None:self.support()
  root=D['Base'].inverted()
  local={k:root@D[k] for k in self.n}
  ix=self.idx
  p,r=skinning(self.n,self.weights[ix],local,self.v[ix])
  i,j=self.pixel(p)
  gap=self.lap[i,j]-p[:,2]+.0068
  # Gravity can lower an unsupported tip by up to three centimetres.
  out=np.zeros(len(p))
  for s in [False,True]:
   w=self.sign==s;u=self.t
   req=np.full(len(u),-.033)
   np.maximum.at(req,self.bin[w],gap[w])
   req*=self.free
   for _ in range(24):
    req=np.maximum(req,np.maximum(np.r_[req[:1],req[:-1]],np.r_[req[1:],req[-1:]])-.00167)
   bound=req.copy()
   for _ in range(18):
    req=.28*(np.r_[req[:1],req[:-1]]+np.r_[req[1:],req[-1:]])+.44*req
    req=np.maximum(req,bound-.0011)
   out[w]=np.interp(self.samples[w],u,req)
  v=np.zeros_like(self.v)
  v[ix]=r[:,2,:]*out[:,None]
  self.frames[f]=v
def support(a,hair,original):
 if not hasattr(a,'patterns'):a.patterns=[]
 a.patterns.append(Lap(a,hair,original))


class Swing(ease):
 """Support of the two mobile tips on an advancing skirt.
 A point reaching the moving folds follows their convex envelope,
 without following every single pleat."""
 def __init__(self,a,o):
  super().__init__(a,o,0,None,None)
  self.sheet=[p for p in a.patterns if ' • Skirt • ' in p.o.name]
  h=a.j0('eye.L').z-self.v[:,2]
  self.idx=ix=np.where((h>.519)&(self.v[:,1]<-.055))[0]
  self.side=self.v[ix,0]>0
  self.weight=sf(h[ix],.535,.933)
  self.value={}
 def capture(self,f,D):
  P=D['Chest'].inverted()
  T={k:P@D[k] for k in D}
  ix=self.idx
  v,r=skinning(self.n,self.weights[ix],T,self.v[ix])
  surface=[]
  for piece in self.sheet:
   pos=piece.v+piece.frames[f]
   region=(pos[:,2]<1.051)&(pos[:,2]>.604)&(pos[:,1]<-.033)
   surface.append(skinning(piece.n,piece.weights[region],T,pos[region])[0])
  # A 1.2 cm raster in x and z, with smooth shoulders.
  def pix(v):
   return (np.clip(np.rint(v[:,0]/.012+38.),2,73).astype(int),np.clip(np.rint((v[:,2]-.493)/.012),2,58).astype(int))
  field=np.ones((76,61))
  q=np.concatenate(surface);np.minimum.at(field,pix(q),q[:,1])
  for it in range(3):
   for ax in [0,1]:
    field=np.minimum(field,np.minimum(np.roll(field,1,ax),np.roll(field,-1,ax))+(.0027 if ax==0 else .0051))
  x,k=pix(v)
  d=np.maximum(0.,v[:,1]+.0141-field[x,k])/np.maximum(.43,self.weight)
  self.value[f]=np.array([d[self.side==which].max() for which in [False,True]])
  self.frames[f]=r[:,1,:],r[:,2,:]
 def set(self):
  fs=sorted(self.value)
  W=np.stack([self.value[f] for f in fs])
  # A broad leading correction, followed by a slower fall.
  raw=W.copy()
  # Bound curvature in time. Let the advancing tip begin to lift before
  # it hits the knee and keep the trailing half of each wave a little longer.
  T=np.arange(len(fs));delta=T[:,None]-T[None,:]
  envelope=np.where(delta<0,.00347,.00231)*delta**2
  W=np.max(raw[None,:,:]-envelope[:,:,None],axis=1)
  for _ in range(8):
   W=.242*np.r_[W[1:],W[-1:]]+.242*np.r_[W[:1],W[:-1]]+.516*W
  W+=.0097*sf(W,.008,.047)
  for f,q in zip(fs,W):
   d=q[self.side.astype(int)]*self.weight
   y,z=self.frames[f]
   v=np.zeros_like(self.v,dtype='f')
   v[self.idx]=-d[:,None]*y+(1.11*d*d)[:,None]*z
   self.frames[f]=v
  print('TAIL',np.round(W.max(0),4))
  return super().set()
def carry(a):
 o=next(o for o in a.co.objects if o.name.endswith(' • Montrals and lekku'))
 a.patterns.append(Swing(a,o))

