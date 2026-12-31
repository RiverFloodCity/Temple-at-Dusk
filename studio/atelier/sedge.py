"""Asymmetric ivory beard. The underlying jaw is sampled before the
expressions are applied. A shorter down follows the cheek and the
sideburns. Longer locks break free below the chin."""
from atelier.brush import *
class Comb:
 def __init__(self,a,grey=.256):
  self.a=a;self.H=a.H;self.g=keratin(a,grey)
  self.R=np.random.default_rng(20831)
  self.tilt=np.array([0.,0.,a.j0('eye.L').z])
  self.small=a.lod>0
 def filaments(self,tag,p,weight=1.,fade=.861):
  width=.000137 if self.small else .0000743
  n,k=p.shape[:2]
  r=width*self.R.uniform(.581,1.372,(n,1))*weight*(1.-fade*np.linspace(0,1,k)**2.44)
  rooted(self.a,tag,p,r,self.g)
def ivory(a):
 c=Comb(a,.534)
 R=c.R
 p,N=scatter(c,62311 if a.lod<2 else 16388,-143.,52.,-53.)
 x,y,z=p.T;u=np.abs(x)
 crack=R.normal(0.,1.371,len(x))+.71*np.cos(.73*x+z*.293)
 brow=(np.abs(u-35.)<25.+crack)&(y < -114.)&(np.abs(z-12.8-7.6*ease(u,18.,48.))<3.91+.348*crack)
 lip=(z>-76.-11.*ease(u,8.,39.)+crack)&(z<-60.-4.6*ease(u,2.,26.)+crack)&(u<26.+crack)&(y< -143.+crack)
 lip&=(z< -62.33-4.2*ease(u,.93,6.61))|(u>7.2)
 jaw=(y<-96.)&(z> -141.)&(z<-91.7-3.8*ease(u,0.,9.)+crack+53.*ease(u,12.1,64.))
 jaw&=(u<41.+crack+13.*ease(z,-98.,-69.))&(y<-123.+crack+.391*u)&(N[:,1]<.061)
 # A short layer follows both mandibles, merging into the cheek whiskers.
 side=(u>56.+crack)&(y<-69.)&(y>-105.-crack)&(z<-8.+crack)&(z> -75.+crack)
 side&=(u<73.+crack)&(np.sign(x)*N[:,0]>.217)
 for i,(tag,choose) in enumerate([('Chin',jaw),('Moustache',lip),('Brush',brow),('Cheeks',side)]):
  root=p[choose];norm=N[choose];k=len(root)
  if not k:continue
  t=np.linspace(0.,1.,23 if not a.lod else 15)[None,:]
  v,w,h=root.T;v=v[:,None];w=w[:,None];h=h[:,None]
  def rd():return R.random((k,1))
  def rn():return R.standard_normal((k,1))
  a0=np.sign(v)
  r=np.abs(v)
  fray=rd()**11.
  phase=v*.267+.123*h+.81*np.sin(.281*w)+rn()*.74
  spin=t*.84+np.sin(t*pi*.64)
  ripple=np.sin(8.9*t+phase)*t
  curl=np.cos(11.3*t+phase)*np.sin(pi*t*.891)
  d=1.55*spin*fray+1.31*ripple+.733*curl
  if i==0:
   pull=1.-.67*ease(r,7.,42.)
   L=(.69+.265*rd()+.19*rn()+.177*np.sin(phase*.671))*pull
   L=np.clip(L,.187,1.08)
   tendril=rd()**.82
   foot=L*(81.+h+139.)*t
   inward=.74*ease(r,2.,23.)*ease(t,.132,.949)
   xx=-v*inward+3.77*ripple+3.9*curl+1.63*rn()*t
   yy=-(.533*t+.467*np.sin(t*1.946))*(53.+w+151.)*np.minimum(1.04,L+.16)
   yy-=6.42*curl+4.11*ripple
   zz=-foot+2.71*curl+1.23*d
   thick=1.193
  if i==1:
   # The middle part is just long enough to curl clear of the lip.
   L=.724+.321*rd()+.167*rn()
   u1=ease(r,3.,19.)
   xx=a0*(14.4+17.36*u1)*(1.33*t-.427*t*t)*L+1.7*ripple
   yy=-(8.+4.1*L)*np.sin(t*2.76)-3.45*t+12.6*u1*t**1.593+1.22*d
   zz=-t*(8.6+13.6*u1)-22.1*u1*t**2.71*L-1.90*curl
   thick=1.177
  if i==2:
   L=.748+.474*rd()
   xx=a0*t*L*(19.+2.41*rn())
   yy=-.537*t-5.676*np.sin(t*2.41)+.54*d+5.1*t*t
   zz=6.6*t+10.1*t*ease(r,13.,44.)+1.9*ripple
   thick=1.491
  if i==3:
   xx=a0*(3.61*np.sin(t*1.81)-7.64*t)+1.37*ripple
   yy=-t*(9.+4.71*rn())+1.31*curl
   zz=-t*(25.+6.73*rn())+1.167*d
   thick=1.12
  strand=root[:,None,:]+np.stack([xx,yy,zz],-1)
  strand+=norm[:,None,:]*(-1.+4.9*t+2.6*np.sin(t*2.86))[:,:,None]
  strand+=R.standard_normal((k,1,3))*(.961+1.631*fray)[:,:,None]*t[:,:,None]**2
  strand+=R.normal(0.,.137,strand.shape)*t[:,:,None]
  c.filaments('Silver • '+tag,strand*.001+c.tilt,thick,.891)
  print('SILVER',tag,k,flush=True)
 if a.lod>1:return
 for s in (-1,1):
  def paint(n,ctrl,what,r1,r2,u):
   layers=[[(s*x,y,z) for x,y,z in row] for row in ctrl]
   ribbon(c,n,layers,'Silver • '+what+str(s),r1,r2,u,.762,1.16,24,root=False)
  paint(38,[
    [(1,-151,-98),(1,-164,-119),(6,-181,-138),(9,-193,-160),(6,-193,-192),(11,-178,-217)],
    [(12,-143,-97),(23,-163,-119),(15,-185,-142),(18,-19*10,-159),(13,-183,-183),(18,-173,-201)],
    [(28,-132,-92),(30,-154,-111),(28,-164,-133),(30,-167,-156),(27,-161,-171),(26,-159,-181)],
    [(44,-115,-81),(45,-132,-109),(40,-153,-129),(36,-156,-142),(30,-149,-155),(37,-140,-174)]],
    'Cleaved beard ',6.1,7.23,1.721)
  paint(19,[
    [(4,-145,-62),(6,-161,-62),(13,-167,-66),(20,-167,-72),(29,-163,-78),(37,-154,-87)],
    [(17,-144,-64),(22,-158,-67),(28,-159,-73),(36,-156,-78),(40,-148,-86),(46,-144,-99)],
    [(22,-130,-66),(31,-146,-72),(36,-146,-75),(40,-145,-88),(43,-141,-106),(45,-140,-118)]],
    'Fall ',3.1,3.77,.763)

def sandy(a):
 c=Scalp(a)
 c.tilt=V((0.,0.,a.j0('eye.L').z))
 # A wave from the high forehead down towards the nape. At the nape
 # separate the two wings before tying the remaining hair low on the neck.
 for s in (-1,1):
  def reach(k,chart,part,d,w,u,anchor=True):
   source=[[(s*x,y,z) for x,y,z in line] for line in chart]
   ribbon(c,k,source,'Copper • '+part+str(s),d,w,u,.746,1.11,31,root=anchor)
  reach(51,[
   [(1,-121,75),(0,-85,111),(3,-33,121),(0,19,111),(7,59,89),(4,81,40),(9,84,0),(4,78,-54),(3,66,-101)],
   [(36,-113,75),(42,-83,99),(44,-33,111),(46,12,92),(45,56,62),(42,73,21),(39,77,-12),(29,72,-63),(27,69,-106)],
   [(60,-84,55),(66,-69,72),(65,-33,77),(66,3,67),(67,36,38),(57,55,5),(49,64,-34),(47,63,-66),(38,71,-112)],
   [(68,-86,34),(78,-66,41),(81,-37,38),(79,-4,35),(73,19,17),(69,25,-9),(65,31,-43),(62,48,-69),(51,54,-106)]
   ],'Crown ',4.,5.4,.518)
  reach(24,[
   [(69,-79,11),(73,-69,25),(79,-43,31),(79,-25,22),(79,-11,16),(75,9,1),(73,17,-24),(72,21,-47)],
   [(64,-72,-12),(75,-61,4),(78,-43,19),(79,-22,16),(78,-6,9),(76,11,-7),(73,16,-31),(71,10,-63)]],
    'Temples ',3.25,3.9,.346)
  reach(68,[
   [(-1,56,27),(3,82,-2),(7,82,-53),(6,72,-108),(3,68,-157),(4,94,-194),(1,122,-235),(6,123,-262),(9,115,-308)],
   [(21,53,22),(25,75,-12),(27,75,-58),(25,69,-95),(23,68,-151),(26,92,-192),(21,116,-233),(25,116,-265),(32,101,-307)],
   [(42,37,16),(49,55,-21),(49,58,-56),(43,57,-102),(38,61,-144),(42,83,-189),(43,113,-224),(41,122,-252),(43,111,-277)],
   [(51,21,0),(63,29,-26),(61,39,-51),(58,44,-99),(55,57,-131),(53,81,-165),(54,110,-199),(51,106,-226),(61,99,-258)]],
    'Rapids ',7.21,9.5,1.567,False)
  reach(19,[
   [(49,21,-18),(62,32,-52),(60,35,-95),(50,54,-124),(42,61,-151),(38,81,-178),(31,99,-202),(21,116,-236)],
   [(13,50,-14),(23,66,-56),(27,63,-99),(23,62,-126),(21,69,-151),(24,96,-189),(28,119,-222),(36,112,-257)]],
    'Reeds ',5.29,8.31,1.861,False)

