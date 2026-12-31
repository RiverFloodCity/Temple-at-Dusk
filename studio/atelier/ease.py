"""Pose-space cloth clearances. Work on the control cage in chest space.
Use the same dual quaternion weight blend as the armature, invert just the
rotation for displacements, and store the residual as ordinary shape keys.
No cache reader, simulation clients, drivers or application callbacks."""
from cast.rig import *
def vectorize(x):
 w,a,b,c=x.T
 return np.array([
  (1-2*b*b-2*c*c,2*(a*b-c*w),2*(a*c+b*w)),
  (2*(a*b+c*w),1-2*a*a-2*c*c,2*(b*c-a*w)),
  (2*(a*c-b*w),2*(b*c+a*w),1-2*a*a-2*b*b)
 ]).transpose(2,0,1)
def skinning(n,weights,F,verts):
 x=[];d=[]
 for k in n:
  T=F[k];r=T.to_quaternion()
  if r.w<0:r.negate()
  x.append(tuple(r))
  d.append(tuple(Q((0.,*T.translation))@r))
 v=weights@x
 scale=np.maximum(1.e-7,np.linalg.norm(v,axis=1,keepdims=True))
 v/=scale;u=weights@d/scale
 r=vectorize(v)
 offset=v[:,0,None]*u[:,1:]-u[:,0,None]*v[:,1:]+np.cross(v[:,1:],u[:,1:])
 pt=(r@verts[...,None])[:,:,0]+offset
 return pt,r
def sf(t,lo,hi):
 u=np.clip((t-lo)/(hi-lo),0.,1.)
 return u*u*(3.-u*2.)
def front_a(a,data,ob,sign,P):
 # Let the arm roll around the edge of the embroidered shield.
 zcuts,edges,front=data
 x,y,z=P.T
 u=x*sign
 high=np.interp(z,zcuts,edges)
 low=np.interp(z,zcuts,front)
 # cloth can slide again once the forearm has cleared the plastron
 blend=sf(z,.824,.761)*sf(z,.554,.648)*sf(u,.038,.076)
 active=sf(y,low-.055,low-.004)*sf(y,low+.067,low+.019)
 margin=np.maximum(0.,high+.0108-u)
 rear=sf(y,-.012,.014)*sf(y,.098,.054)*sf(z,.817,.754)*sf(z,.615,.676)*sf(u,.047,.076)
 normal=margin*np.maximum(active*blend,rear)
 # Avoid a fold pinching tight across the arm and distribute the
 # correction over a larger area, leaving room to move at the elbow.
 nr,nc=len(P)//56,56
 g=normal.reshape((nr,nc))
 for j in range(16):
  tmp=(np.roll(g,1,1)+np.roll(g,-1,1)+np.r_[g[:1],g[:-1]]+np.r_[g[1:],g[-1:]])*.25
  g=np.maximum(g,tmp)
 displacement=g.ravel()
 out=np.zeros_like(P)
 out[:,0]=displacement*sign
 # Dress underarm and bell share a continuous centreline. Bring the bells
 # back towards that centre before easing the lining over the shoulder.
 rows=(out+P).reshape(nr,nc,3)
 c=rows.mean(1)
 mid=c.copy()
 for k in range(11):
  mid[1:-1]=.27*(mid[:-2]+mid[2:])+.46*mid[1:-1]
 indices=np.arange(nr)
 radius=sf(indices,1,6)*sf(indices,20,14)
 diff=(mid-c)*radius[:,None]
 diff[:,0]*=sf(diff[:,0]*sign,-.01,.0)
 out+=.846*np.repeat(diff,nc,axis=0)
 return out
class ease:
 def __init__(self,a,o,sign,data,fun):
  self.a=a;self.o=o;self.fun=fun;self.sign=sign;self.aux=data
  self.n=[g.name for g in o.vertex_groups]
  self.weights=np.zeros((len(o.data.vertices),len(self.n)))
  for v in o.data.vertices:
   for g in v.groups:self.weights[v.index,g.group]=g.weight
  self.weights/=self.weights.sum(1,keepdims=True)
  self.v=np.asarray([tuple(p.co) for p in o.data.vertices])
  self.frames={}
 def capture(self,f,D):
  chest=D['Chest'].inverted()
  forward={k:chest@D[k] for k in self.n}
  x,r=skinning(self.n,self.weights,forward,self.v)
  d=self.fun(self.a,self.aux,self.o,self.sign,x/self.a.H)
  if self.sign>0 and self.a.edition==10 and 'keyring' in sc().get('Variant','').split('+') and self.o.name.startswith('Maela • Draped sleeve'):
   # The key pouch moves with the pelvis. Slide the inner edge of the
   # silk bell over the metal retaining loop in that frame, and distribute
   # the compression to adjacent threads along the sleeve.
   H=self.a.H
   space=D['Base'].inverted()@D['Chest']
   R=np.asarray(space.to_3x3())
   xx,y,z=((x/H+d)@R.T+np.asarray(space.translation)/H).T
   belt=self.a.bodice.mid
   keyring=sf(y,-.153,-.097)*sf(y,.024,-.012)
   keyring*=sf(z,belt-.154,belt-.091)*sf(z,belt+.06,belt+.016)
   h=np.maximum(0.,.173-xx)*keyring*sf(xx,.056,.094)*step(f,55.,78.)
   v=h.reshape((-1,56))
   for i in range(19):
    v=np.maximum(v,.25*(np.roll(v,1,1)+np.roll(v,-1,1)+np.r_[v[:1],v[:-1]]+np.r_[v[1:],v[-1:]]))
   d+=v.ravel()[:,None]*R[0]
  dv=(r.transpose((0,2,1))@d[...,None])[:,:,0]*self.a.H
  self.frames[f]=dv
 def set(self):
  k=sorted(self.frames)
  if not k:return
  h=np.asarray([self.frames[f].ravel() for f in k])
  # 3-tap temporal coherence; most adjustments evolve slowly.
  if len(k)>3:h=.56*h+.22*np.r_[h[:1],h[:-1]]+.22*np.r_[h[1:],h[-1:]]
  if abs(h).max()<.0004:return
  if self.o.data.shape_keys is None:self.o.shape_key_add(name='Rest pattern',from_mix=False)
  e,u=np.linalg.eigh(h@h.T)
  residual=h.copy()
  strength=0
  terms=57 if self.a.edition in (2,3,9,35) and 'repose' in sc().get('Variant','').split('+') else 25
  if 'roundel' in sc().get('Variant','').split('+') and self.a.edition in (8,22,13,20,14,15):terms=64
  if self.a.edition==8 and 'basting' in sc().get('Variant','').split('+') and self.o.name.startswith(self.a.name+' • Skirt •'):terms=88
  for i in range(len(k)-1,max(-1,len(k)-terms),-1):
   if abs(residual).max()<.00036 or e[i]<1e-11:break
   y=u[:,i];l=np.max(np.abs(y))
   form=(y@h)*l
   amplitude=y/l
   keydata=self.o.shape_key_add(name='Ease • %02d'%(1+strength),from_mix=False)
   keydata.slider_min=-1.;keydata.slider_max=1.
   keydata.data.foreach_set('co',(form+self.v.ravel()).astype('f'))
   for f,val in zip(k,amplitude):key(keydata,'value',f,float(val))
   residual-=amplitude[:,None]*form[None,:]
   strength+=1
  print('DARTS',self.o.name,len(k),strength,'max mm',round(1000*abs(h).max(),3),'residual',round(1000*abs(residual).max(),4))
def fit(a,ob,si,jig,fun):
 if a.lod>=2:return
 hook=ease(a,ob,si,jig,fun)
 if not hasattr(a,'patterns'):a.patterns=[]
 a.patterns.append(hook)
def resolve(a):
 for hook in getattr(a,'patterns',[]):hook.set()

