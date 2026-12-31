"""Captain's side split rain apron. Informed by 27/01–03.
The two pieces move with the femur. A pelvis-space contact envelope
at the hip, kneecap and upper greave is baked as editable darts.
"""
from atelier.rank import *
from atelier.ease import ease,skinning,sf
class shield(ease):
 def capture(self,f,D):
  a=self.a;s=self.sign;k='L' if s>0 else 'R'
  I=D['Base'].inverted()
  T={b:I@D[b] for b in self.n}
  v,r=skinning(self.n,self.weights,T,self.v)
  h,q=[np.asarray(tuple(T['Thigh.'+k]@a.j0(n+'.'+k))) for n in ['upperleg01','lowerleg01']]
  foot=np.asarray(tuple(I@D['Shin.'+k]@a.j0('foot.'+k)))
  z=v[:,2];w=(z-h[2])/(q[2]-h[2]);u=(z-q[2])/(foot[2]-q[2])
  d=q-h;d0=foot-q
  L=h[:2]+np.minimum(w,1.)[:,None]*d[:2]+np.maximum(u,.0)[:,None]*d0[:2]
  mid=sf(w,.83,1.08)
  slope=d[:2]/d[2]+mid[:,None]*(d0[:2]/d0[2]-d[:2]/d[2])
  # Follow the outer contour of the trouser plate. Near the knee the
  # inboard corner of the shield follows the articulated knee guard.
  front=sf(L[:,1]-v[:,1],-.01,.08)
  y0=.012-.047*sf(w,.66,.96)*front
  L[:,1]+=y0
  radius=.112-.027*sf(w,.397,.88)
  R=np.column_stack((radius,radius+.018+.007*front))
  R*=np.sqrt(1.+slope*slope)
  nr=self.aux.reshape((-1,3))[:,:2]
  n=nr/np.maximum(.0001,np.linalg.norm(nr,axis=1,keepdims=True))
  # Intersection with a slightly rounded rectangular envelope, projected
  # along the local normal of the pattern.
  p=(v[:,:2]-L)/R
  t=n/R
  alpha=np.sum(t*t,axis=1)
  beta=np.sum(p*t,axis=1)
  gamma=np.sum(p*p,axis=1)-1.122
  disc=beta*beta-alpha*gamma
  move=np.minimum(.094,np.maximum(.0,(-beta+np.sqrt(np.maximum(.0,disc)))/alpha)*sf(disc,.0,9.))
  move*=sf(w,-.14,.067)
  # The centre vent is split. Each train has independent drag and a
  # five-frame phase delay between the knee and the free corner.
  drift=(.0039*np.sin(.141*f+1.173*s+z*8.3)+.0017*np.cos(.282*f+z*6.1))*sf(z,.883,.581)
  shift=np.column_stack((n*(move+drift)[:,None],.004*sf(move,.003,.052)))
  # Compress the oiled cloth below the hanger. Distances are in
  # the moving upper leg, corrected before the armature evaluates.
  thigh=T['Thigh.'+k]
  inv=thigh.inverted()
  local=(v+shift)@np.array(inv.to_3x3()).T+np.array(inv.translation)
  x,y,z=local.T
  wide=sf(np.abs(y-.016),.128,.064)*sf(z,1.034,.936)*sf(z,.631,.753)
  lim=.247-.091*(z-.818)
  shift-=np.maximum(.0,(x*s-lim)*wide)[:,None]*np.array(thigh.to_3x3()@X*s)
  self.frames[f]=(r.transpose((0,2,1))@shift[...,None])[:,:,0]
def dress(a):
 for s,k in SIDES:
  half(a,s,k)
  case(a,s,k)
def half(a,s,k):
 c=a.c
 g=Mould(a,'Base','Kama • storm flap '+k)
 # The band binding follows the rounded corner of the whole pattern.
 U=np.r_[.0,.007,.017,.03,.033,.044,np.linspace(.052,.922,g.n0(46)),.945,.962,.966,.972,.986,.994,1.]
 T=np.r_[.0,.006,.014,.024,.031,.035,np.linspace(.043,.961,g.n0(65)),.965,.971,.981,.992,1.]
 def at(u,t,over=0.):
  edge=step(u,.686,1.)
  ridge=.91+.08*sin(u*3.31)
  corner=(1.-step(t,-.088,.109))**1.75
  hem=511.+5.*cos(t*3.11)-10.7*sin(t*6.26+s*.71)+76.*corner+41.*step(t,.927,1.063)
  z=lerp(1046.,hem,u)+step(u,.692,1.)*(24.*step(t,.559,.184)+26.*step(t,.551,.923))
  mouth=.214+.115*u+.027*s*u*u
  split=pi-.036-.138*u
  theta=lerp(mouth,split,t)+u**26*(.122*step(t,.194,.0)-.087*step(t,.826,1.))
  a1=step(u,.0,.214)
  w=191.+34.*a1+42.*u+17.3*edge
  d=142.+22.*a1+24.*u
  b=159.+27.*a1+18.*u
  x=sin(theta);y=cos(theta)
  ripple=3.67*sin(12.71*theta+.37*s+.54*cos(4.*u))+4.91*cos(theta*6.56-.873*s+1.671*u)
  ripple+=2.31*cos(theta*22.64+sin(u*4.81+t*1.71)+.441*s)
  r=over+ripple*step(u,.017,.272)*(.541+u*.734)
  p=meridian(theta,z,w+r,d+r,b+r,6.-24.*u,.812)
  p.x*=s
  return p
 rows=[[at(u,t) for t in T] for u in U]
 g.rows(rows,c.vest,wrap=False,sm=True,rev=s>0)
 for j in range(len(U)-1):
  for i in range(len(T)-1):
   if U[j]>=.962 or T[i]<.035 or T[i]>=.965:g.mi[j*(len(T)-1)+i]=g.mid(c.blue)
 # Separate topstitch lines and a rounded rolled hem.
 for t in (.002,.029,.973,.998):
  strip(g,[at(u,t,.48) for u in U],1.546 if t in (.002,.998) else .671,c.blue if t in (.002,.998) else c.band)
 for u in (.969,.997):
  strip(g,[at(u,t,.48) for t in T],1.433 if u>.99 else .729,c.blue if u>.99 else c.band)
 for t in (.056,.459,.463,.946):
  strip(g,[at(u,t,.22) for u in U],.719,c.binding)
 # Sew the two upper corners beneath the belt, leaving the outside
 # edge stiff and the bottom third loose.
 W=[];directions=[]
 for x,y,z in g.v:
  f=step(z,1.018,.737)
  side=step(abs(x),.091,.24)
  W.append(linear_combo('Base','Thigh.'+k,f*(.701+.236*side)))
  directions.append((x*(.493+.6*side),1.227*(y+.003),0.))
 obj=g.commit(weights=W)
 mod=obj.modifiers.new('Two millimetre oiled cloth','SOLIDIFY')
 mod.thickness=.0024;mod.offset=-.35
 if not hasattr(a,'patterns'):a.patterns=[]
 a.patterns.append(shield(a,obj,s,np.array(directions),None))
def case(a,s,k):
 c=a.c
 g=Mould(a,'Base','Hip • twin belt suspension '+k)
 for d in [-29.,31.]:
  profile=[(209.,1052.),(218.,1029.),(222.,1014.),(230.,988.),(242.,958.),(246.,939.),(253.,915.),(260.,879.)]
  rows=[]
  for x,z in profile:
   rows.append([(s*(x+u),9.+d+v,z) for u,v in [(-6.,-11.),(6.,-11.),(9.,-8.),(9.,8.),(6.,11.),(-6.,11.)]])
  g.rows(rows,c.case,sm=True,cap=True,rev=s>0)
  for i in (1,4):strip(g,chain([r[i] for r in rows],4),1.62,c.binding)
  for z,x in [(1008.,233.),(954.,252.)]:g.pin((s*x,9.+d,z),X*s,4.12,c.gun)
 g.commit(weights=[linear_combo('Base','Thigh.'+k,step(z,1.016,.886)) for x,y,z in g.v])
 # Only a holstered silhouette is required. The grip ends inside the case.
 g=Mould(a,'Thigh.'+k,'Pistol • closed drop holster '+k,1.284)
 with g.xf((s*286.,15.,819.),Q(Y,-.107*s)@Q(X,-.158)):
  g.rounded((-s*28.,0.,.0),(19.,98.,181.),6.4,c.case,'YZ')
  g.rounded((0.,0.,.0),(58.,111.,201.),9.21,c.pearl,'XY')
  g.rounded((0.,.0,91.),(59.,112.,21.),8.,c.chalk,'XY')
  g.rounded((0.,.0,103.),(49.,103.,9.),7.,c.lime,'XY')
  g.rounded((0.,.0,-93.),(55.,103.,23.),9.,c.chalk,'XY')
  g.rounded((0.,-6.,-104.),(42.,83.,12.),7.,c.plug,'XY')
  g.rounded((s*29.,.0,-3.),(4.,99.,174.),8.71,c.pearl,'YZ')
  for d in [-1.,1.]:
   g.pin((s*32.,27.*d,70.),s*X,4.63)
   g.block((s*31.,42.*d,-19.),(2.9,2.1,121.),c.chalk)
  g.rounded((0.,-19.,129.),(31.,54.,66.),6.,c.gun,'XY')
  with g.xf((0.,33.,133.),Q(X,.418)):
   g.rounded((0.,0.,.0),(34.,78.,44.),8.4,c.lime,'YZ')
   for i in range(7):
    g.rounded((0.,-9.+i*6.71,.0),(37.,3.61,46.),3.,c.joint,'XZ')
   g.rounded((0.,42.,0.),(38.,7.,52.),4.,c.gun,'XZ')
   g.block((0.,41.,0.),(31.,11.,26.),c.steel)
  g.rounded((0.,-14.,156.),(41.,47.,14.),5.,c.lime,'XY')
  for d in (-1.,1.):
   g.pin((19.*d,-26.,137.),d*X,5.811,c.steel)
 g.commit()

