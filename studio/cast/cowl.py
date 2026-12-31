"""The wool mantle. The loose edge follows the two supporting shoulders,
with three unequal folds collecting under the right collarbone.
Rest points are measured in units of the dressed height.
"""
from cast.costume import fabric,surfaceloft
from cast.rig import *
from lib.finish import *
from lib.ornament import *

def mantle(a):
 H=a.H;b=a.bodice
 body=fabric('644431','linen')
 binding=fabric('352325','jacquard')
 warp=fabric('9b7553','jacquard')
 braid=fabric('c49b60','braid')
 inside=fabric('56392d','linen')
 lining=fabric('785039','jacquard')
 def weight(t,u):
  return linear_combo('Chest','Arm.'+('R' if sin(t)<0 else 'L'),step(u,.651,.99)*step(abs(sin(t)),.735,1.)*.317)
 def bell(v,r):return math.exp(-(v*v)/(r*r))
 def edge(t,u):
  # Section of the moving cloth. A short, rolled throat then a longer
  # free fall over the arms and a slightly heavier bound hem.
  s=sin(t);q=cos(t);f=max(0.,q);h=max(0.,-q)
  half=1.571
  pin=bell(s+.735,.214)*f
  A=u+.047*sin(2*t+.6)*sin(pi*u)-.044*sin(t-1.33)*sin(2*pi*u)
  radial=.046+.1493*sin(1.46*A)
  depth=.0486+(.069+.02*abs(s)-.012*h)*sin(1.566*A)
  depth+=.009*f*(1.-bell(A-.843,.217))*sin(pi*A)
  fall=.075+.009*s+.028*h+.036*f+.035*f**7
  n=b.top+.0116-.0271*f**1.61+.0036*s-.0033*h
  z=n-fall*A**1.741
  z+=.0082*abs(s)*sin(A*pi)**1.11
  z-=.0196*f**4*sin(A*2.21)
  z+=.021*pin*step(A,.0,.369)+.00672*s*sin(A*pi)
  z-=.018*(1.-step(f,.21,.489))*step(A,.079,.547)
  # One side is pulled up to fix the lap. Other side rests on the sleeve.
  jog=.00186*sin(9.*t+1.78*A)+.0013*sin(13*t-.21+3.183*A)+.00067*sin(32*t+1.4*A)
  scoop=.131*sin(t+.042)*sin(pi*u)+.035*cos(2*t+1.6)*sin(tau*u)
  d=u+scoop+.0175*sin(4.1*t+.5+2.*u)*sin(u*pi)
  fold=.0
  for j,(c,width,height) in enumerate(((.201,.049,.00764),(.414,.061,.00961),(.661,.047,.00682))):
   loc=c+.0276*sin(3.*t+j*2.046)
   amp=.73+.254*sin(j*3.41+t*2.-.493)+.145*cos(j*2.88-3.*t)
   a0=(d-loc)/width
   fold+=height*amp*(bell(a0,1.)-.567*bell(a0+.997,.484)+.156*bell(a0-1.254,1.04))
  fold*=1.-.74*pin
  seam=.00168*bell(u-.025,.017)+.00096*bell(u-.861,.011)+.00129*bell(u-.977,.021)
  crease=fold+seam+jog*step(u,.07,.488)
  radial+=crease*(.279+.711*sin(half*u))
  depth+=crease*(.515+.427*sin(half*u))
  z+=crease*(.914-.823*sin(half*u))
  x=s*radial
  y=lerp(b.cy,-.0204,u)-q*depth
  return H*V((x,y,z))
 N=176;M=92
 rows=[];weights=[]
 for j in range(M+1):
  t0=j/M
  rows.append([edge(i*tau/N,t0) for i in range(N)])
  weights.extend([weight(i*tau/N,t0) for i in range(N)])
 def section(i,j):
  if i in (0,1,73,78,89,91):return 1
  if i in (2,5,76,81,88,90):return 2
  if i in (4,77,83,87):return 3
  if i in (3,74,75,82) or 84<=i<=86:return 5
  if 79<=i<=80:return 4
  return 0
 surfaceloft(a,'Quiet wool',rows,[body,binding,warp,braid,inside,lining],weights=weights,wrap=True,thick=.0047,subd=1,rev=True,sections=section)
 # The braid on the hanging edge is tied down with short pairs of stitches.
 # Weights are sampled from that same edge, including across each armhole.
 g=a.group('Alternating stitches • elder');anchor=[]
 def point(t,u,d):
  p=edge(t,u)
  x=(edge(t+.002,u)-edge(t-.002,u)).normalized()
  y=(edge(t,u+.001)-edge(t,u-.001)).normalized()
  normal=y.cross(x).normalized()
  return p+normal*d
 for i in range(N*2):
  t=tau*i/(2*N)
  for side in (1.,-1.):
   u=.924
   ln=len(g.v)
   e=t+.0074*side
   g.rope([point(e-.005, u+.012*side,.00039),point(e,u,.000838),point(e+.005,u-.012*side,.00046)],.00048,braid if (i%3) else warp,5)
   anchor.extend([weight(e,u)]*(len(g.v)-ln))
 ob=g.finish()
 attr(ob,'cut','FLOAT_VECTOR','POINT',g.v)
 bind(ob,a.armature,weights=anchor)

