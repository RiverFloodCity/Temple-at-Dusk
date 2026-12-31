"""A downy white halo follows the contours over a lightly pebbled skin.
The very fine hair changes direction across the crown and again behind
the ear. The ear rim, which has its own joint, is groomed separately."""
from atelier.cobnut import *
def shape(v):
 p=v.copy()*1000.
 x,y,z=p.T;u=np.abs(x)
 axis=np.sign(x)
 # A low triangular pinna with a rounded leading corner. Lift its crest
 # just above the outside corner of the eyebrow. Flatten the cheeks.
 w=sf(u,60.,133.)
 z0=294.+.081*(u-66.)
 p[:,2]+=w*(.512*(z-z0)+4.83+5.46*sf(u,111.,164.))
 p[:,0]-=axis*w*sf(u,128.,166.)*7.16
 p[:,1]-=w*.174*(y+8.)
 p[:,1]+=3.14*sf(y,-37.,-63.)*sf(u,22.,52.)*sf(z,286.,265.)
 # Round the cheek up towards the inner corner and soften the frown.
 p[:,2]+=1.85*sf(u,5.,18.)*sf(u,34.,23.)*sf(np.abs(z-267.),19.,5.)*sf(y,-41.,-61.)
 # The small hollow and the two alar notches beside the nose.
 p[:,1]+=np.exp(-((u-3.67)/1.76)**2-((z-282.14)/1.98)**2)*sf(y,-61.,-68.)*2.03
 p[:,1]-=1.48*np.exp(-((u-6.8)/1.74)**2-((z-283.12)/1.96)**2)*sf(y,-59.,-67.)
 # Crest of the central fold inclines towards the inner end of the eyebrow.
 p[:,1]-=2.876*np.exp(-((u-13.-.41*(z-311.))/7.9)**2-((z-311.)/8.67)**2)*sf(y,-24.,-55.)
 p[:,2]+=1.27*np.exp(-((u-33.)/22.)**2-((z-311.)/9.7)**2)*sf(y,-18.,-45.)
 # Roll out the narrow ridge left by the original bilateral cage.
 bridge=sf(z,291.,306.)*sf(z,337.,326.)*sf(y,-33.,-47.)
 p[:,1]-=bridge*np.exp(-(u/2.67)**2)*(.43+.463*sf(z,319.,329.))
 # The eyelid rounds up at its outer end.
 w=sf(y,-45.,-59.)*sf(u,7.,21.)*sf(u,54.,42.)
 h=z-288.17
 p[:,2]+=w*(.486*np.exp(-((h-8.)/5.)**2)-.85*np.exp(-((h+9.)/6.)**2))
 p[:,1]-=w*(.22*np.exp(-((h-9.)/6.)**2))
 return p*.001
def eyelids(v,d):
 # After remodelling the cheeks, preserve a 1.25–2 mm layer of skin
 # around the sclera. Use a second correction for the half-closed pose.
 x,y,z=(v*1.e3).T
 dx=np.abs(x)-32.125
 old=z-288.167
 front=sf(y,-48.,-56.)
 domain=sf(abs(dx),20.8,15.)*sf(abs(old),24.,16.)*front
 def close(full):
  p=1.e3*(v+full*d['blink']+4.*full*(1.-full)*d['wrap'])
  h=p[:,2]-288.167
  top=old>-.941-.06*dx
  lift=np.where(top,-2.72,.83)
  central=sf(abs(dx),17.38,2.17)
  p[:,2]+=domain*central*lift*sf(abs(old),22.,13.)*full
  # Protect the water line as both lids pass over the corneal bulge.
  height=p[:,2]-288.167
  R=21.91+np.where(top,.473,-.081)*full
  y0=-45.48-np.sqrt(np.maximum(R*R-dx*dx-height*height,.01))
  p[:,1]+=domain*np.minimum(0.,y0-p[:,1])
  return p*.001
 v0=close(0.)
 v1=close(1.)
 vh=close(.5)
 d['blink']=v1-v0
 d['wrap']=vh-.5*(v1+v0)
 return v0
def skin_tone(g,t,c,norm):
 x,y,z=g.xyz(g.vec('MULTIPLY',t,(1.e3,)*3))
 u=g.val('ABSOLUTE',x)
 front=g.map(y,-24.,-51.,0.,1.)
 v=g.val('SUBTRACT',u,32.1)
 dark=g.noise(t,227.,3,.681,.137)
 summer=g.noise(t,423.,4,.687,.537)
 fleck=g.map(summer,.517,.836,0.,.693)
 e=g.map(u,71.,116.,0.,1.)
 def bell(t,w,r):
  return g.map(g.val('ABSOLUTE',g.val('SUBTRACT',t,w)),r,.12*r,0.,1.)
 def spots(h,k,w,r):
  dx=g.mul(g.add(u,-h),1./w);dz=g.mul(g.add(z,-k),1./r)
  return g.map(g.add(g.mul(dx,dx),g.mul(dz,dz)),1.,.01,0.,1.)
 # Cage colour, a slight blue over olive, warmer at the nostrils,
 # nose pad, the translucent ears and the pressure under the eyes.
 c=g.mix(c,g.tint('86a59b',g.madd(dark,.42,.774)),.295)
 c=g.tint(c,(.81,.957,.964))
 warmth=g.mul(front,g.add(g.mul(spots(4.,282.,9.,6.),.415),g.mul(spots(26.,274.,31.,14.),.331)))
 c=g.mix(c,g.tint('b78971',g.madd(summer,.52,.653)),warmth)
 pin=g.mul(g.map(y,25.,-15.,0.,1.),e,bell(z,291.,22.))
 c=g.mix(c,g.tint('c76b62',g.madd(summer,.667,.554)),g.mul(pin,.496))
 nostril=g.mul(spots(3.76,282.14,2.136,1.68),g.map(y,-63.,-67.,0.,1.))
 c=g.mix(c,'20160f',nostril)
 # Brow furrows and puffed bags. Lay three uneven concentric creases
 # below the eye and short radiating folds towards the temple.
 top=g.add(z,g.mul(g.val('SINE',g.add(g.mul(x,.277),g.mul(z,.063))),.67),g.madd(summer,.552,-.276))
 bowl=g.add(top,g.mul(v,v,-.01574))
 val=g.mul(g.add(bell(bowl,274.9,.816),g.mul(bell(bowl,272.12,.923),.769),g.mul(bell(bowl,269.32,1.13),.514)),bell(v,4.,26.),front,g.map(z,288.,281.,0.,1.))
 forehead=g.mul(front,g.map(z,300.,316.,0.,1.),g.map(u,48.,21.,0.,1.))
 path=g.add(top,g.mul(u,u,.00432),g.mul(g.val('COSINE',g.mul(x,.239)),.571))
 rip=g.add(*[g.mul(bell(path,316.25+5.24*i,.846+i*.165),.583-i*.091) for i in range(5)])
 frowns=g.mul(forehead,rip)
 kink=g.add(u,g.madd(z,-.34,105.),g.mul(g.val('SINE',g.madd(z,.311,1.21)),.615))
 fold=g.mul(bell(kink,9.,1.61),bell(z,311.,11.),front)
 stroke=g.mul(1.,g.add(val,g.mul(frowns,g.madd(dark,1.174,.176)),g.mul(fold,.424)),cl=True)
 c=g.tint(c,g.add(1.,g.mul(stroke,-.29)))
 c=g.tint(c,g.add(1.,g.mul(fleck,-.371)))
 norm=g.bump(stroke,.000632,.671,norm,True)
 norm=g.bump(fleck,.000163,.412,norm)
 return c,norm
def breeze(a):
 if a.lod>1:return
 R=np.random.default_rng(73559)
 mat=keratin(a,.3)
 h=a.src;v=shape(h['v'])
 # Use the normals of the control cage, averaged across triangle seams.
 f=h['f'];t=v[f]
 cross=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0])
 area=np.linalg.norm(cross,axis=1)
 norm=np.zeros_like(v)
 for k in range(3):np.add.at(norm,f[:,k],cross)
 norm=unit(norm)
 x,y,z=t.mean(1).T;u=abs(x)
 def sow(tag,bone,freq,n,length,scale,kind,steps=10):
  if a.lod:n=int(n*.374)
  weights=area*freq
  ix=R.choice(len(t),n,p=weights/weights.sum())
  q=R.dirichlet([1.,1.,1.],n)[:,:,None]
  N=unit((norm[f[ix]]*q).sum(1))
  p=(t[ix]*q).sum(1)
  def rnd():return R.random((n,1,1))
  def noise():return R.normal(0,1,(n,1,1))
  lane=R.normal(0.,.31,(n,1,3))
  if kind==2:
   look=V((1. if p[:,0].mean()>0 else -1.,.03,.19))
  else:look=V((-.38,.936,-.17 if kind else -.97))
  tangent=np.array(look)+lane[:,0,:]
  tangent=unit(tangent-(tangent*N).sum(1)[:,None]*N)
  side=unit(np.cross(N,tangent))
  w=np.linspace(0.,1.,steps)[None,:,None]
  a0=p[:,None,:];N=N[:,None,:];side=side[:,None,:];tangent=tangent[:,None,:]
  l=length*(.337+.837*rnd()+.45*rnd()**6)
  lift=1.382-1.1*w+.16*noise()
  step0=tangent*w*(.594+.596*w)+N*w*lift
  phase=13.*rnd()
  step0+=side*(.147*noise()*w+.12*np.sin(w*6.1+phase)+.071*np.sin(w*11.81+phase*.718))*w
  v0=a0+step0*l-N*(.000421 if kind!=2 else .000291)
  radius=scale*(.741+.496*rnd())*(1.-.93*w**1.31)
  rooted(a,'Down • '+tag,v0,radius[:,:,0],mat,bone)
 brow=sf(z,.293,.326)*sf(u,.071,.05)
 cheek=sf(z,.246,.275)*sf(u,.021,.052)*sf(u,.065,.053)*sf(z,.297,.274)
 front=sf(y,-.051,-.006)
 plumes=sf(z,.319,.338)*sf(u,.062,.033)
 sow('fine temples','Head',brow+cheek+front*.48*sf(u,.061,.044)*sf(z,.249,.278),13656,.00148,.000031,0,7)
 sow('lifted tufts','Head',plumes,2763,.00748,.000034,1,14)
 sow('silver','Head',plumes,559,.01163,.000027,1,17)
 for si,S in SIDES:
  band=sf(si*x,.082,.136)*sf(z,.281,.302)*sf(unit(cross)[:,2],-.16,.39)
  sow('ear rim '+S,'Pinna.'+S,band,1583,.00176,.000031,2,7)

