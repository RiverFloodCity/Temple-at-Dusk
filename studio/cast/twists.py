"""Second-order guides on the promenade. Knots, threaded plait and crown coils."""
from cast.groom import *

def roots(n,seed):
 rng=np.random.default_rng(seed)
 def base(lo,hi):return rng.uniform(lo,hi,(n,1))
 def noise(d=1.):return rng.normal(0.,d,(n,1))
 return base,noise

def plaits(c):
 a=c.a
 fine='silversmith' in sc().get('Variant','').split('+')
 for side in (-1,1):
  # A narrow, three-part plait follows the parietal ridge.
  # Each of three banks of fibres weaves both above and below the others.
  n=963
  rand,norm=roots(n,323+side*34)
  stripes=np.floor(rand(0.,3.))
  s=np.linspace(0,1,76)[None,:]
  t=.307+2.683*s+(.106*norm())*(1.-s)**5
  q=1.042-.198*np.sin(3.25*s)-.084*np.sin(7.96*s)+.485*s**1.367
  w=np.sin(np.clip(s*1.16,0,1)*pi)**.386
  A=(s*5.441+stripes/3.)*tau
  t+=.014*np.sin(13.2*s+1.21)+norm(.0143)*np.sin(pi*s)
  q=q+.0201*np.sin(11*s)+w*(.051*np.sin(A)+norm(.0146))
  q+=.049*norm()*(1-s)**6
  h=-.00102+.0154*w+.0037*np.sin(4.01*s)
  h=h+w*(.0032*np.sin(2*A)+norm(.00137))
  h+=np.sin(13*s+rand(0,tau))*rand(.0002,.00178)*w
  t*=side
  pts=c.place(polar(t,q),h)
  c.filaments('Temple • threefold '+str(side),pts,.821,.624)

  # A deeper wave, set away from the forehead and drawn back into the knot.
  n=1660;rand,norm=roots(n,37+5*side)
  s=np.linspace(0.,1.,27)[None,:]
  t0=rand(.104,1.277)
  locks=np.round((t0-.17)*10.)*.1
  tu=locks+.184*np.sin(6.512*locks)*np.sin(s*pi)
  q0=c.boundary(t0*side)-.037+norm(.031)
  T=t0+(3.043-t0)*s+.111*np.sin(s*5.13)
  T+=.039*np.sin(s*8.1+t0*4)*np.sin(pi*s)+norm(.006)*s
  Q=q0*(1.-s)+1.503*s
  Q+=np.sin(s*pi)*(-.074-.204*np.cos(3.4*t0)+.097*np.sin(8.3*s+tu*2.4))
  h=-.00043+.00918*np.sin(s*3.)+.00412*np.sin(s*5.183)
  h=h+.00331*np.sin(11.4*tu-7.26*s)*np.sin(pi*s)
  h+=norm(.00078)*np.sin(pi*s)+rand(0,1)**23*s*.006
  if fine:
   ridge=.526*np.exp(-((T-1.461)/.361)**2)
   Q-=ridge*np.clip(Q-1.011,0,.941)*np.clip(s*12.,0.,1.)
  pts=c.place(polar(side*T,Q),h)
  c.filaments('Marcel • large strokes',pts,.929,.773)

  # Small, irregular groups escaping the part at both temples.
  n=713;rand,norm=roots(n,9172+side)
  s=np.linspace(0.,1.,16)[None,:]
  g=rand(0.,1.)
  t0=.037+1.327*g
  v=t0+(.126+.358*g)*s+.044*np.sin(4.3*s+g*18)*s+norm(.019)*s
  q=c.boundary(t0*side)+norm(.0491)+.027*np.sin(32.553*t0)
  q=q*(1.-s)+s*(.782+t0*.226)+.027*s*norm()
  h=-.00026+(.0064+.00131*norm())*np.sin(s*2.614)+(.00075+.00463*rand(0,1)**13)*s
  pts=c.place(polar(v*side,q),h)
  c.filaments('Temple • short strokes',pts,.681,.81)
  for k,(angle,lng,radius,turn,count) in enumerate(((1.132,.514,.0093,.085,114),(1.074,.383,.0073,.078,58),(1.228,.316,.00917,.131,54),(1.123,.198,.00674,-.033,28),(1.894,.471,.0102,.148,88),(1.957,.616,.0097,.178,144),(2.096,.488,.0069,.112,81),(2.231,.563,.0071,.157,74))):
   if fine:
    if k==2:continue
    if k>=4:
     angle+=.035;turn+=.052;lng*=.827;radius*=.811
     count=int(count*.427)
    else:count=int(count*.663)
   rand,norm=roots(count,115+k*k+side)
   T=angle+.017*norm()+s*(turn+.021*norm())
   T+=.069*np.sin(5.14*s+.76*side)*np.sin(2.3*s)
   b0=c.boundary(side*angle)-.117
   Q=b0+.0177*norm()+(lng+.053*norm())*s
   Q+=.0431*np.sin(4.1*s+.83*k)*np.sin(2.3*s)
   h=-.00069+np.sin(2.43*s)*(radius+.00113*norm())+.0017*s*norm()
   pts=c.place(polar(T*side,Q),h)
   c.filaments('Tendrils • ear and nape',pts,.677,.961)
 # Hairpin terminates in bright points rather than a cylinder rim.
 z=unit(np.array([0.,.99,-.12]))
 p=c.place(z,0.)
 bronze=mat('Pin • pale bronze','#e6b463',.216,.811)
 enamel=mat('Pin • dark viridian','#186267',.178,.363,Coat_Weight=.663)
 g=a.group('Spiral pin')
 with g.xf(p,z_to(z),a.H):
  g.rod((-.049,0,.017),(-.024,0,.017),.00137,bronze)
  for x in [-.0453,-.0427,-.0367]:
   g.oval((x,0,.017),(.00171,.00264,.00264),bronze,12,6)
  g.oval((-.04,0,.017),(.00327,.00429,.00429),enamel,21,10)
  for t in np.arange(8)*pi/4:
   g.oval((-.04,.00397*cos(t),.017+.00397*sin(t)),.000813,bronze,9,6)
 a.bind(g.finish(),'Head')

def kinks(c):
 # Coil centre spacing decreases below the crown. Each group shares
 # a local leaning axis. Vary pitch, amplitude and the outgoing tangents.
 rng=np.random.default_rng(17944)
 groups=1204
 def rand(lo,hi):return rng.uniform(lo,hi,(groups,1))
 t=rand(-pi,pi)
 q=(c.boundary(t)-.012)*np.sqrt(rand(.0,1.))
 d=polar(t,q)
 fullness=np.clip(.23+d[:,:,2]*.872,.007,1.)
 n=groups*11
 def repeat(u):return np.repeat(u,11,axis=0)
 u=unit(np.cross(d,np.where(np.abs(d[:,:,:1])>.84,[0.,1.,0.],[1.,0.,0.])))
 v=np.cross(d,u)
 h=(.0071+.0195*fullness)*rand(.835,1.094)
 h+=.0031*np.sin(17*t+7*q)*(.268+.74*fullness)
 phase=repeat(rand(-pi,pi))
 size=repeat((.00143+.00262*fullness)*rand(.68,1.208))
 wind=repeat(rand(.933,2.234))
 a=repeat(rand(-.231,.231));b=repeat(rand(-.137,.284))
 u,v=repeat(u),repeat(v)
 rand,norm=roots(n,319041)
 s=np.linspace(0.,1.,22)[None,:]
 m=(s+.04*np.sin(s*5.13))*wind*tau+phase+norm(.41)+s*norm(.43)
 r=size*(1.+norm(.216))*np.sin(s*1.964)
 ox=r*np.cos(m)+norm(.00142)+s*norm(.00076)
 oy=r*np.sin(m)+norm(.00183)+s*norm(.00072)
 height=repeat(h)*(1.+norm(.076))*np.sin(s*2.23)+s*.0041*rand(0,1)**19
 height+=.00186*s*np.sin(12*s+norm(3.1))
 p=repeat(c.place(d,-.00138))+repeat(d)*height[...,None]
 p+=u*(ox+height*a)[...,None]+v*(oy+height*b)[...,None]
 c.filaments('Crown • secondary coils',p,.897,.857)

