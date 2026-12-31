"""Coat clearance against moving thigh, knee, greave and scabbard.
Solve in pelvis space with neighbouring cloth curvature and temporal continuity.
Bake onto the armature's undeformed cage as conventional corrective shape keys.
"""
from atelier.ease import *
def hinge(D,T,point,H):return np.array(T@point)/H
class screen(ease):
 def capture(self,f,D):
  I=D['Base'].inverted()
  a,H=self.a,self.a.H;T={k:I@D[k] for k in self.n}
  w,r=skinning(self.n,self.weights,T,self.v)
  x=w/H
  n=self.aux[0]
  count=len(x)//n
  p0=x.copy();p0[:,1]+=.011
  # outward normal to the soft ellipse from the waist to each hem
  normal=p0[:,:2].copy()
  normal[:,1]*=1.284
  normal/=np.maximum(np.linalg.norm(normal,axis=1,keepdims=True),.006)
  z=x[:,2]
  req=np.zeros(len(z))
  for si,S in SIDES:
   hip=a.j0('upperleg01.'+S)/H
   knee=I@D['Thigh.'+S]@a.j0('lowerleg01.'+S)/H
   heel=I@D['Shin.'+S]@a.j0('foot.'+S)/H
   h,k,u=np.array((hip,knee,heel))
   T=(z-h[2])/(k[2]-h[2]);V2=(z-k[2])/(u[2]-k[2])
   v=np.maximum(0,(z-k[2])/(h[2]-k[2]))
   line=h[:2]+np.clip(T[:,None],-.22,1)*(k[:2]-h[:2])+np.clip(V2[:,None],0,1)*(u[:2]-k[:2])
   diag=sf(T,.83,1.13)[:,None]
   slope=((k[:2]-h[:2])/(k[2]-h[2]))*(1-diag)+((u[:2]-k[:2])/(u[2]-k[2]))*diag
   bias=np.sqrt(1.+np.sum(normal*slope,1)**2)
   scale=self.aux[1]
   broad=.041+scale*.0068+.005*sf(T,.01,.73)+.0066*sf(T,.21,.467)*sf(T,1.,.766)
   if a.edition==14:broad+=.0202*sf(T,.613,.836)
   if a.edition in (14,15,4) and 'rise' in sc().get('Variant','').split('+'):
    broad+=.0091*sf(T,.481,.147)
   if a.edition in (22,8) and 'clearpath' in sc().get('Variant','').split('+'):
    broad+=.0505*sf(z,.177,.068)*np.maximum(0.,-normal[:,1])*sf(heel.y if hasattr(heel,'y') else heel[1],-.041,-.177)

   if a.edition==16:
    broad+=.0121*sf(T,.584,.113)+.012*sf(T,.662,.988)
    broad+=.069*sf(z,.165,.092)*np.maximum(0.,-normal[:,1])
   facing=np.sqrt((.912*normal[:,0])**2+(1.146*normal[:,1])**2)
   # Upper darts tuck into the waist. They have a little room just inside the belt.
   limit=broad*facing*bias+np.sum((line-x[:,:2])*normal,1)
   req=np.maximum(req,limit*sf(T,-.128,.081))
   if a.edition in (35,9) and scale<1.7 or a.edition in (2,3,7,11,18,19,21) and scale>3:
    # Both the rotation of a planted heel and the moving vamp lead
    # the cloth. Support over two shallow ellipses along the sole.
    ankle=a.j0('foot.'+S)
    for along,radius in ((-.049,.059),(-.098,.05)):
     toe=np.array(I@D['Boot.'+S]@V((ankle.x,ankle.y+along*H,.013*H)))/H
     advance=(toe[0]-x[:,0])*normal[:,0]+(toe[1]-x[:,1])*normal[:,1]
     lift=sf(z,toe[2]+.132,toe[2]+.029)
     req=np.maximum(req,(advance+radius)*lift)
  # Satin wool gives only a little in tension. Let it spread across the folds.
  req=req.reshape(count,n)
  for j in range(16):
   tmp=.341*(np.c_[req[:,0],req[:,:-1]]+np.c_[req[:,1:],req[:,-1]])+.159*(np.r_[req[:1],req[:-1]]+np.r_[req[1:],req[-1:]])
   req=np.maximum(req,.985*tmp)
  req=(req.ravel()+.00171)*sf(z,a.bodice.mid-.005,a.bodice.mid-.038)
  d=np.c_[normal*req[:,None],req*.161*sf(z,.5,.33)]
  if a.edition in (2,3,7,11,18,19,21) and 'repose' in sc().get('Variant','').split('+'):
   if self.aux[1]>3:
    d=elbow_room(a,x,d,n,D,I)
    if hasattr(a,'linen_depth'):d=separate(a,x,d,n)
   elif self.aux[1] in (0,1):
    d=elbow_room(a,x,d,n,D,I,.79 if self.aux[1]==1 else .94)
    if self.aux[1]==1:remember(a,x+d,n)
  if a.edition==16 and 'palmfold' in sc().get('Variant','').split('+'):
   # Mantle lining, inner tabard, loose gilded outer panel.
   slack=(.783,.372,.061) if 'guardseam' in sc().get('Variant','').split('+') else (1.28,.691,.16)
   d=elbow_room(a,x,d,n,D,I,slack[self.aux[1]])
  if a.edition in (14,15) and 'tuck' in sc().get('Variant','').split('+'):
   d=elbow_room(a,x,d,n,D,I,1.026 if self.aux[1]==0 else .118)
  if a.edition in (8,22,13,20,17) and ('roundel' in sc().get('Variant','').split('+') or a.edition==8 and 'lesson' in sc().get('Variant','').split('+')) and self.o.name.split(' • ',1)[-1].startswith('Skirt'):
   lining_layer=self.aux[1] in ((0,) if a.edition in (8,22) else (1,))
   d=elbow_room(a,x,d,n,D,I,1.394 if lining_layer else .643)
  if a.child and a.edition not in (13,20) and 'phrase' in sc().get('Variant','').split('+') and self.o.name.split(' • ',1)[-1].startswith(('Inner facing','Wrap over hip')):
   d=elbow_room(a,x,d,n,D,I,1.381 if self.aux[1]==0 else .582)
  if not a.edition and a.name=='Nalo' and 'balance' in sc().get('Variant','').split('+'):
   d=elbow_room(a,x,d,n,D,I,1.31 if self.aux[1]==0 else .65)
  if a.edition==35 and 'gore' in sc().get('Variant','').split('+') and 'flowing train' in self.o.name:
   # Gather silk under travelling hands, keeping the train free.
   d=elbow_room(a,x,d,n,D,I,.312)
  if a.edition==6:
   if self.aux[1]<3:remember(a,x+d,n)
   else:d=separate(a,x,d,n)
  if a.edition in (8,9,13,17) and 'layover' in sc().get('Variant','').split('+'):
   d=lining(a,x,d,n,self.aux[1])
  dv=(r.transpose((0,2,1))@d[...,None])[:,:,0]*H
  self.frames[f]=dv
  if self.aux[1]==1:self.catch=w+d*H
def press(a,ob,n,layer):
 if not hasattr(a,'patterns'):a.patterns=[]
 a.patterns.append(screen(a,ob,1,(n,layer),None))


def lining(a,x,h,n,layer):
 # Depth raster in pelvic space. As a knee travels, the exposed tongue of
 # brocade must bear on the outer pleats, not directly on the breeches.
 # Shoulder corrections are handled by the armature upstream.
 lay=8 if a.edition==9 else 13 if a.edition==17 else a.edition
 base=lay==8 and layer in (0,1) or lay==13 and layer in (1,2)
 if not (base or lay==8 and layer==2 or lay==13 and layer in (3.21,4.74)):return h
 step=.0083
 nobs=39;size=(nobs,108)
 def pix(v):return (np.maximum(1,np.minimum((v[:,0]/step+nobs*.5).astype(int),nobs-2)),np.maximum(1,np.minimum((v[:,2]/step+9).astype(int),106)))
 basted=a.edition==8 and 'basting' in sc().get('Variant','').split('+')
 if basted and layer==0:
  # Keep the slit facing on the outside of the ink lining as the lead
  # knee advances. Only the portion trapped behind the facing yields.
  xx,yy,zz=(x+h).T
  tuck=sf(abs(xx),.024,.053)*sf(abs(xx),.121,.089)
  shoe='buskin' in sc().get('Variant','').split('+')
  tuck*=sf(zz,.522,.443)*sf(zz,.183 if shoe else .056,.254 if shoe else .151)
  tuck*=sf(yy,-.086,-.165)
  h[:,1]+=.0108*tuck
  if 'fell' in sc().get('Variant','').split('+'):
   # Turn under the lining at the return folds of the front slit.
   # A hand can also press the dark overdress against the side gore.
   band=sf(zz,.533,.457)*sf(zz,.206,.255)
   h[:,1]+=.0057*band*sf(yy,-.052,-.125)*sf(abs(xx),.124,.099)*sf(abs(xx),.014,.046)
   h[:,0]-=np.sign(xx)*.0038*band*sf(abs(xx),.075,.112)
   if 'returnpleat' in sc().get('Variant','').split('+'):
    # At the back of the hip the fold turns. Pinching straight inwards
    # can expose the lining on the return, so draw it toward the knee.
    arc=sf(abs(xx),.054,.084)*sf(yy,-.016,.023)*sf(yy,.085,.041)
    h[:,1]-=.0037*arc*sf(zz,.51,.454)*sf(zz,.273,.344)
 t=x+h
 if layer==0 or layer==1 and lay==13:a.depths=np.full(size,10.)
 if not base and hasattr(a,'depths'):
  i,k=pix(t)
  y=a.depths
  bound=np.minimum.reduce([y[i+u,k+v]+.0011*abs(u)+.0025*abs(v) for u in (-1,0,1) for v in (-1,0,1)])
  dz=np.maximum(0.,t[:,1]-bound+.0041)
  tail=dz.reshape(-1,n)
  for _ in range(19):
   tail=np.maximum(.986*(.323*(np.c_[tail[:,0],tail[:,:-1]]+np.c_[tail[:,1:],tail[:,-1]])+.177*(np.r_[tail[1:],tail[-1:]]+np.r_[tail[:1],tail[:-1]])),tail)
  d=tail.ravel()
  start,end=.038,.065
  if basted:
   # The starflower falls over the two long panels. The top section
   # remains sewn inside the lower of the two curved leather welts.
   start=.028;end=.0475
  h[:,1]-=sf(x[:,2],a.bodice.mid-start,a.bodice.mid-end)*np.minimum(d,.102)
 # Additional samples in the long direction prevent pinholes in the contact surface.
 grid=(x+h).reshape(-1,n,3)
 out=a.depths
 for q in (grid,(grid[:-1]+grid[1:])*.5):
  v=q.reshape(-1,3)
  w=v[(np.abs(v[:,0])<.14)&(v[:,1]<-.034)]
  np.minimum.at(out,pix(w),w[:,1])
 return h

def elbow_room(a,x,d,n,D,I,inside=0.):
 # Compress the wool over the rigid facing and behind the hanging hilt.
 # Capsules follow the cuff and a fan under the thumb, palm and fingertips.
 H=a.H
 cloth=x+d
 x,y,z=cloth.T
 for si,S in SIDES:
  el=np.array(I@D['Sleeve.'+S]@a.j0('lowerarm01.'+S))/H
  w=np.array(I@D['Palm.'+S]@a.j0('wrist.'+S))/H
  bound=np.zeros(len(x))
  def push(p,r,wide):
   u=si*x
   dz=z-p[2]
   dy=y-p[1]
   r+=inside*.012
   zone=((dy/(r*wide))**2+(dz/(r*1.49))**2)
   offset=(u-p[0]*si)+r*(1.-.52*zone)
   return np.maximum(0.,offset)*sf(zone,4.,2.)*sf(u,.04,.117)
  allow=.00745 if a.child and 'linethread' in sc().get('Variant','').split('+') else 0.
  # In the atrium neither hand carries a training hilt. Both sleeves
  # can release with the same allowance as the free hand in the garden.
  cues=sc().get('Variant','').split('+')
  relaxed=a.child and (si>0 or 'handsfree' in cues) and 'tang' in cues
  for t in (.116,.33,.55,.804,1.):
   p=(1.-t)*el+t*w
   # Pressure travels to the upper belt, where the outer sleeve is
   # folded against the leather. Ease over the narrower wristband
   # below it. The free hand passes without cinching the coat.
   width=.0435-.01*t+allow
   if relaxed:width-=.0034+.0074*t
   bound=np.maximum(bound,push(p,width,1.424))
  for fi in (1,2,5):
   for k in (1,3):
    n0='finger%d-%d.'%(fi,k)+S
    pos=(a.j0(n0) if k==1 else a.j1(n0))
    p=np.array(I@D[n0]@pos)/H
    size=.0214 if k==3 else .0257
    if relaxed:size-=.0108
    bound=np.maximum(bound,push(p,size,1.611))
  # The fabric can fall behind the hand as well as towards the hip.
  l=bound.reshape(-1,n)
  for _ in range(32):
   l=np.maximum(.985*(.318*(np.c_[l[:,0],l[:,:-1]]+np.c_[l[:,1:],l[:,-1]])+.182*(np.r_[l[1:],l[-1:]]+np.r_[l[:1],l[:-1]])),l)
  inward=l.ravel()
  if (a.edition==8 and 'baton' in cues) or (a.edition==16 and 'palmfold' in sc().get('Variant','').split('+')) or (a.edition==35 and 'gore' in sc().get('Variant','').split('+')) or (a.edition in (8,22,13,20,17) and 'roundel' in sc().get('Variant','').split('+')) or (not a.edition and a.name=='Nalo' and 'balance' in sc().get('Variant','').split('+')) or (a.child and 'phrase' in sc().get('Variant','').split('+')):
   if a.child and 'linethread' in sc().get('Variant','').split('+'):
    pressure=inward*sf(z,.621,.548)*sf(si*x,.036,.097)
   else:pressure=inward*sf(z,.592,.503)*sf(si*x,.038,.106)
   d[:,0]-=si*pressure
   d[:,1]+=pressure*.096
   continue
  ease0=sf(z,.647,.541)*sf(z,.298,.387)*sf(abs(x),.174,.104)
  if not inside:inward*=1.-ease0*.412
  else:inward*=sf(z,.562,.509)
  ease=sf(si*x,.132,.096)*sf(y,-.033,-.091)
  d[:,0]-=si*inward*(1.-.87*ease)
  d[:,1]+=inward*(.147+.731*ease)
 return d


def arcmap(p):
 x,y,z=p.T
 return (np.arctan2(x,-y)*(120./tau)+60.).astype(int)%120,np.clip((z*100.).astype(int),2,75),np.hypot(x,y)
def remember(a,p,n):
 grid=p.reshape(-1,n,3)
 depth=np.zeros((120,78))
 for row in (grid,(grid[:-1]+grid[1:])*.5):
  r,t,g=arcmap(row.reshape(-1,3))
  np.maximum.at(depth,(r,t),g)
 a.linen_depth=depth
def separate(a,x,d,n):
 D=a.linen_depth
 p=x+d
 i,k,r=arcmap(p)
 lower=np.maximum.reduce([D[(i+u)%len(D),k+v]-.0032*abs(u)-.0031*abs(v) for u in (-1,0,1) for v in (-1,0,1)])
 req=(np.maximum(0.,lower+.0058-r)*sf(p[:,2],.586,.533)).reshape(-1,n)
 for _ in range(18):
  req=np.maximum(.98*(.321*(np.c_[req[:,0],req[:,:-1]]+np.c_[req[:,1:],req[:,-1]])+.179*(np.r_[req[1:],req[-1:]]+np.r_[req[:1],req[:-1]])),req)
 d[:,:2]+=p[:,:2]*(req.ravel()/np.maximum(.001,r))[:,None]
 return d

