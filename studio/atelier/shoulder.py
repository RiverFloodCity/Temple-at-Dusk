"""A polar fitting surface for the outer cape.
A radial guard on the upper sleeve stays independent of the twill weave.
The outer roll of each arm is tauter than the cloth over the sternum.
Control values are metres in chest space, baked before release."""
from atelier.ease import *
class Spread(ease):
 def __init__(self,a,o,n):
  super().__init__(a,o,0,n,None)
  self.B=a.bodice;self.N=n
  self.pieces=[ease(a,p,0,None,None) for p in a.co.objects if p.type=='MESH' and any(u in p.name for u in ('Robes • russet','Robes • narrow','Robes • bishop sleeve','Robes • rolled facing'))]
  self.centre=np.array([0.,-.013,self.B.top-.123])*a.H
  self.basis=np.array((1.,1.382,1.1))
 def capture(self,f,D):
  a=self.a;n=self.N
  Tc=D['Chest'].inverted()
  T={k:Tc@v for k,v in D.items()}
  c=self.centre;ratio=self.basis
  w,rot=skinning(self.n,self.weights,T,self.v)
  src=np.concatenate([skinning(p.n,p.weights,T,p.v)[0] for p in self.pieces])
  full='runoff' in sc().get('Variant','').split('+')
  src=src[src[:,2]>c[2]-(.207 if full else .174)]
  # Lateral width is normalised before determining the latitude, so the
  # weft at the neck is not pulled open by a few vertices at the deltoid.
  def polar(x):
   p=(x-c)*ratio
   u,v,h=p.T
   angular=np.mod(np.arctan2(u,-v)*198/tau,198.)
   lat=np.clip(30*(np.arctan2(h,np.hypot(u,v))+.838),.5,74.5)
   rad=np.linalg.norm(p,axis=-1)
   return angular,lat,rad
  aa,al,ar=polar(src)
  if full:
   # Fade contributions from the forearm below the sleeve head. The
   # envelope has a continuous derivative when a hand slips downwards.
   fall=sf(src[:,2]-c[2],-.205,-.135)
   ar=np.minimum(ar,.281*(1.-fall)+fall*ar)
  reach=np.zeros((198,76))
  ax=np.int32(np.round(aa))%198
  ay=np.int32(np.round(al))
  np.maximum.at(reach,(ax,ay),ar)
  for _ in range(3):
   r=.0064 if _==0 else .0096
   reach=np.maximum(reach,np.maximum(np.roll(reach,1,axis=0),np.roll(reach,-1,axis=0))-r)
   reach=np.maximum(reach,np.maximum(np.roll(reach,1,axis=1),np.roll(reach,-1,axis=1))-r)
  for i in range(4):
   reach=.522*reach+.1195*(np.roll(reach,1,0)+np.roll(reach,-1,0)+np.roll(reach,1,1)+np.roll(reach,-1,1))
  xx,yy,rho=polar(w)
  i,j=np.int32(xx),np.int32(yy)
  u,v=xx-i,yy-j
  i2=(i+1)%198
  y=((1.-u)*reach[i,j]+u*reach[i2,j])*(1.-v)+((1.-u)*reach[i,j+1]+u*reach[i2,j+1])*v
  # Sliding envelope preserves the displaced weave, upper and lower
  # bound edges, and the changing shadow thrown by each diagonal tuck.
  req=np.maximum(0.,y-rho+.019)
  req=req.reshape(-1,n)
  for k in range(35):
   m=np.maximum(np.roll(req,1,1),np.roll(req,-1,1))-.00241
   z=np.maximum(np.r_[req[:1],req[:-1]],np.r_[req[1:],req[-1:]])-.00181
   req=np.maximum(req,np.maximum(m,z))
   req=.487*req+.12825*(np.roll(req,1,1)+np.roll(req,-1,1)+np.r_[req[1:],req[-1:]]+np.r_[req[:1],req[:-1]])
  dist=req.ravel()*np.repeat(sf(np.arange(len(req)),.3,11.5),n)
  tilt=(w-c)/rho[:,None]
  d=tilt*dist[:,None]
  self.frames[f]=(rot.transpose((0,2,1))@d[...,None])[:,:,0]

def stretch(a,o,n):
 if not hasattr(a,'patterns'):a.patterns=[]
 a.patterns.append(Spread(a,o,n))
