"""Two-sided pressure field around a child's leather belt.

Capture the moving sash, the leather, the stitch and the rigid loops in the
same frame. The facing of the wide sleeve can flatten and gather over the
hard edge. Work in the pelvis, then bake through inverse skinning to ordinary
Blender relative keys. No dynamics service or run-time code.
"""
from atelier.ease import ease,skinning,sf,sc
import numpy as np

class Waist:
 step=.004
 def __init__(self,a,objects):
  self.patterns=[ease(a,o,1,(),None) for o in objects]
  self.a=a
  self.in_front='tierce' in sc().get('Variant','').split('+')
  self.at_corner='guardfold' in sc().get('Variant','').split('+')
  self.rim='edgefold' in sc().get('Variant','').split('+')
  self.frame=None
 def record(self,t,D):
  if t==self.frame:return
  self.frame=t
  a=self.a
  self.base=D['Base'].inverted()
  cloth=[]
  for piece in self.patterns:
   m={j:self.base@D[j] for j in piece.n}
   x,r=skinning(piece.n,piece.weights,m,piece.v)
   cloth.append(x/a.H)
  vv=np.vstack(cloth)
  self.fields={}
  if self.in_front and self.at_corner:
   self.flank={}
   for si in (-1,1):
    # In the final turn the left cuff comes down beside the buckle.
    # Capture the wrap from a direction between the belt's local
    # normal and its lateral axis to allow the fold to roll off.
    out=np.c_[.73135*si*vv[:,0]-.681998*vv[:,1],.681998*si*vv[:,0]+.73135*vv[:,1],vv[:,2]]
    x,y,z=out[out[:,0]>.015].T
    u=(y/self.step+43).round().astype(int).clip(1,84)
    v=((z-a.bodice.mid)/self.step+27).round().astype(int).clip(1,52)
    field=np.zeros((86,54))
    np.maximum.at(field,(u,v),x)
    for j in range(12):
     d=.00028 if j<2 else .00198+.00028*j
     e=.00011 if j<2 else .00376+.0003*j
     field[1:-1]=np.maximum(field[1:-1],np.maximum(field[:-2],field[2:])-d)
     field[:,1:-1]=np.maximum(field[:,1:-1],np.maximum(field[:,:-2],field[:,2:])-e)
    self.flank[si]=field
    if self.rim:
     x,y,z=vv[si*vv[:,0]>.02].T
     u=(y/self.step+43).round().astype(int).clip(1,84)
     v=((z-a.bodice.mid)/self.step+27).round().astype(int).clip(1,52)
     q=np.zeros((86,54))
     np.maximum.at(q,(u,v),si*x)
     for k in range(10):
      r=.00021 if k<2 else .00218+.00026*k
      t=.00013 if k<2 else .00367+.00032*k
      q[1:-1]=np.maximum(q[1:-1],np.maximum(q[:-2],q[2:])-r)
      q[:,1:-1]=np.maximum(q[:,1:-1],np.maximum(q[:,:-2],q[:,2:])-t)
     self.flank[si*2]=q
  if self.in_front:
   # A guard is held in front of the buckle with both hands. Work in
   # the frame turned 90 degrees on the belt so that x follows the
   # outward facing normal while y spans both iliac crests.
   vv=np.c_[-vv[:,1],vv[:,0],vv[:,2]]
  for sign in ((1,) if self.in_front else (-1,1)):
   x,y,z=vv[sign*vv[:,0]>.019].T
   u=(y/self.step+43).round().astype(int).clip(1,84)
   v=((z-a.bodice.mid)/self.step+27).round().astype(int).clip(1,52)
   field=np.zeros((86,54))
   np.maximum.at(field,(u,v),x*sign)
   for n in range(10):
    # Vary the resistance at a loop and on the broad leather face.
    d=.00049 if n<2 else .0026+.00017*n
    e=.00014 if n<2 else .0039+.00035*n
    field[1:-1]=np.maximum(field[1:-1],np.maximum(field[:-2],field[2:])-d)
    field[:,1:-1]=np.maximum(field[:,1:-1],np.maximum(field[:,:-2],field[:,2:])-e)
   self.fields[sign]=field
 def imprint(self,p,sign,slack,grid=None):
  x,y,z=p.T
  u=np.clip(y/self.step+43.,.01,84.99)
  v=np.clip((z-self.a.bodice.mid)/self.step+27.,.01,52.99)
  i=u.astype(int);j=v.astype(int);u-=i;v-=j
  if grid is None:grid=self.fields[sign]
  edge=((1-u)*((1-v)*grid[i,j]+v*grid[i,j+1])+
      u*((1-v)*grid[i+1,j]+v*grid[i+1,j+1]))
  dx=edge+slack-sign*x
  return sf(sign*x,.018,.076)*.5*(dx+np.sqrt(dx*dx+2.5e-6))

class Facing(ease):
 def capture(self,f,D):
  waist,ring,slack=self.aux
  waist.record(f,D)
  transforms={name:waist.base@D[name] for name in self.n}
  actual,rot=skinning(self.n,self.weights,transforms,self.v)
  H=self.a.H
  p=actual/H
  if waist.in_front:
   forward=np.c_[-p[:,1],p[:,0],p[:,2]]
   shift=waist.imprint(forward,1,slack)
  else:shift=waist.imprint(p,self.sign,slack)
  if ring:
   # Share the fold over adjacent yarns, including the wrap seam.
   q=shift.reshape(-1,ring)
   for _ in range(17):
    folded=.266*(np.roll(q,1,1)+np.roll(q,-1,1))+.234*(np.r_[q[:1],q[:-1]]+np.r_[q[1:],q[-1:]])
    q=np.maximum(q,folded*.978)
   shift=q.ravel()
  normal=-rot[:,1,:] if waist.in_front else rot[:,0,:]*self.sign
  dv=normal*(shift*H)[:,None]
  if waist.in_front and waist.at_corner:
   si=self.sign
   x,y,z=p.T
   y=y-shift
   out=np.c_[.73135*si*x-.681998*y,.681998*si*x+.73135*y,z]
   extra=waist.imprint(out,1,slack+.0028,waist.flank[si])
   extra*=sf(si*x,.015,.052)*sf(y,.021,-.012)
   if ring:
    v=extra.reshape(-1,ring)
    for _ in range(21):
     v=np.maximum(v,.976*(.267*(np.roll(v,1,1)+np.roll(v,-1,1))+.233*(np.r_[v[:1],v[:-1]]+np.r_[v[1:],v[-1:]])))
    extra=v.ravel()
   dv+=(rot[:,0,:]*si*.73135-rot[:,1,:]*.681998)*(H*extra)[:,None]
   if waist.rim:
    # The last few centimetres of the return take the left sleeve
    # past the outside of the rolled edge as the body turns away.
    post=np.c_[x+.73135*si*extra,y-.681998*extra,z]
    turn=waist.imprint(post,si,slack+.0022,waist.flank[si*2])
    turn*=sf(post[:,1],-.093,-.055)*sf(si*post[:,0],.044,.084)
    if ring:
     v=turn.reshape(-1,ring)
     for _ in range(16):
      v=np.maximum(v,.978*(.269*(np.roll(v,1,1)+np.roll(v,-1,1))+.231*(np.r_[v[:1],v[:-1]]+np.r_[v[1:],v[-1:]])))
     turn=v.ravel()
    dv+=rot[:,0,:]*(si*H*turn)[:,None]
  self.frames[f]=dv

def fit(a):
 parts=[(o,o.name[len(a.name)+3:]) for o in a.co.objects if o.type=='MESH' and o.name.startswith(a.name+' • ')]
 belt=[o for o,n in parts if n.startswith(('Wound sash','Waist leather','Belt •','Fastenings'))]
 assert len(belt)>=3,a.name
 waist=Waist(a,belt)
 if not hasattr(a,'patterns'):a.patterns=[]
 for o,n in parts:
  if not n.startswith(('Draped sleeve','Under sleeve','Cuff •')):continue
  side=next(g.name[-1] for g in o.vertex_groups if g.name.startswith('Sleeve.'))
  sign=1 if side=='L' else -1
  cord=n.startswith('Cuff')
  room=.0042 if n.startswith('Under') else .0074
  if 'narrowband' in sc().get('Variant','').split('+') and a.edition!=13:
   # The outside of the bell touches the hard loop first. The inner
   # layer sits farther from the lateral face of the belt.
   room=.0157 if n.startswith('Under') else .00565
  if waist.in_front:
   room=.0147 if n.startswith('Under') else .0083
  ncol=0 if cord else (56 if a.lod<2 else 28)
  a.patterns.append(Facing(a,o,sign,(waist,ncol,room),None))
