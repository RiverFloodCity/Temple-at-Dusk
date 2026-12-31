"""A drift at the drain. Work in metres in the tree court's local reference.
Use a common clock, not a freshly re-seeded flight at the second camera.
"""
from lib.arbor import *
from mathutils.bvhtree import BVHTree

class Pavement:
 def __init__(self,co):
  vs=[];fs=[];self.co=co
  for o in co.objects:
   if not o.name.startswith(('Court • twelve','Soil • water','Well • drift')):continue
   k=len(vs)
   vs.extend(v.co.copy() for v in o.data.vertices)
   fs.extend([i+k for i in poly.vertices] for poly in o.data.polygons)
  assert len(vs)>2000
  self.tree=BVHTree.FromPolygons(vs,fs)
 def z(self,x,y):
  hit=self.tree.ray_cast(V((x,y,.618)),V((0,0,-1)),.635)[0]
  return hit.z if hit is not None else -.00078
 def touch(self,p,rot,pts):
  # The pointed tip, the convex back of the curl and both edges can touch independently.
  m=rot.to_matrix();h=-100.
  for v in pts:
   u=m@v
   h=max(h,self.z(p.x+u.x,p.y+u.y)-u.z)
  return h+.00027

def slide(f,a,b):
 t=max(0.,min(1.,(f-a)/(b-a)))
 return t*t*(3.-2.*t)

def land(ground,ob,p,phi,rate,kick,drag,index,phase):
 vs=[v.co.copy() for v in ob.data.vertices];mid=sum(vs,V())/len(vs)
 for j,v in enumerate(ob.data.vertices):v.co-=mid
 pts=[v-mid for v in vs]
 pts.extend((pts[a]+pts[b])*.5 for a,b in [tuple(e.vertices) for e in ob.data.edges])
 p=p.copy()
 def drift(t):
  return p+V((.54*t+.272*sin(t*4.611+phi),-1.027*t+.236*sin(3.78*t+phi),0.))
 def cork(t):
  return Euler((.39*sin(t*4.+phi),.929*cos(t*6.715+phi),rate*t+phi))
 def free(t):return p.z-t*drag+.094*sin(5.*t+phi)
 # Avoid sliding over a tall vertical step on the last tumble.
 t0=p.z/drag
 for j in range(6):
  q=drift(t0)
  d=max(abs(q.x-23.949),abs(q.y-.821))
  if d>=4.133:break
  dx=q.x-23.949;dy=q.y-.821
  if abs(dx)>abs(dy):p.x+=math.copysign(4.232-d,dx)
  else:p.y+=math.copysign(4.246-d,dy)
 # Invert the monotonically descending flight against the relief of the court.
 lo=t0-1.26;hi=t0+.363
 for _ in range(19):
  t=(lo+hi)*.5
  q=drift(t);r=cork(t)
  if free(t)>ground.touch(q,r,pts):lo=t
  else:hi=t
 touch=(lo+hi)*.5;spot=drift(touch);angle=cork(touch)
 slip=V((.016+.037*sin(phi),-.043-.04*cos(6.*touch+phi),0))
 tick=kick+24*touch-phase
 # Three phases, soft terminal speed, two shorter bounces, then a slight turning drag.
 for f in range(-1,sc().frame_end+3):
  seconds=(f+phase-kick)/24.
  dt=seconds-touch
  if dt<0:
   q=drift(seconds);r=cork(seconds);q.z=free(seconds)
   if dt>-.58:q.z=max(q.z,ground.touch(q,r,pts))
  else:
   s=1.-math.exp(-14.*dt)
   k=slide(dt,.0,.419)
   q=spot+slip*s
   r=Euler((angle.x*(1.-k)+.113*sin(phi)*k,angle.y*(1.-k)+.061*cos(phi)*k,angle.z+.213*s))
   h=ground.touch(q,r,pts)
   q.z=h+.0282*max(0.,sin(pi*dt/.169))*(dt<.169)+.0062*max(0.,sin(pi*(dt-.169)/.1))*(.169<=dt<.269)
  key(ob,'location',f,q)
  key(ob,'rotation_euler',f,r)
  if dt>.719:break
 linear_keys(ob)
 ob['Rest, frame']=tick+17.25
 ob['Arrival, frame']=tick
 ob['Drift #']=index

def next_draught(ground,phase,elapsed=0):
 # A fresh gust reaches the boughs while the arc of the group opens out.
 R=random.Random(678418)
 U=R.uniform
 for i in range(31):
  if i<10:x,y,z=U(16.17,20.683),U(3.97,10.14),U(4.49,8.141)
  elif i<22:x,y,z=U(18.8,26.382),U(-3.167,5.39),U(4.241,8.74)
  else:x,y,z=U(25.34,31.8),U(-2.382,9.884),U(4.91,7.522)
  phi=U(-pi,pi);rate=U(.633,2.146)*R.choice((-1.,1.))
  size=U(.081,.162)
  if i==2:x,y,z,size=15.367,3.932,4.827,.167
  if i==12:x,y,z,size=18.711,.534,4.761,.181
  if i==27:x,y,z,size=26.721,-.631,5.823,.157
  kick=U(-86.,95.)
  drag=U(.739,1.54)
  if i==2:kick=-21.634;drag=.949
  if i==12:kick=-1.47;drag=.791
  if i==27:kick=-4.23;drag=1.189
  o=spray(ground.co,None,[(0,0,0)],[(0,1,0)],[(1,0,0)],[size],[U(.198,.934)],motion=False,nm='Loose leaf')
  land(ground,o,V((x,y,z)),phi,rate,phase+kick-elapsed,drag,29+i,phase)


def years(g,col,gloss,bump,p,tone):
 # One set of discolorations and pathways shared between two rates of quarried stone.
 x,y,z=g.xyz(p)
 path=g.val('ABSOLUTE',g.add(x,-15.943))
 ed=g.val('MAXIMUM',g.val('ABSOLUTE',g.add(x,-23.949)),g.val('ABSOLUTE',g.add(y,-.821)))
 screen=g.noise(p,1.064,6.171,.666,.451)
 rain=g.noise(g.vec('MULTIPLY',p,(.931,1.128,1.)),9.146,5.244,.635,.352)
 lane=g.map(g.add(path,g.madd(screen,.845,-.423)),.46,1.95,1.,0.)
 foot=g.map(g.add(g.val('ABSOLUTE',g.add(y,.213)),g.madd(tone,.645,-.281)),.43,2.,1.,0.)
 worn=g.val('MAXIMUM',g.mul(lane,.91),g.mul(foot,.614))
 metal=g.map(g.val('ABSOLUTE',g.add(path,-2.082)),.167,.313,1.,0.)
 res=g.map(g.add(ed,g.madd(rain,.511,-.234),g.madd(screen,1.316,-.73)),3.823,4.854,1.,0.)
 dec=g.map(g.add(g.mul(rain,.46),g.mul(screen,.54),g.mul(res,-.131),g.mul(metal,-.069),g.mul(worn,.059)),.272,.536,1.,0.)
 discolor=g.add(g.mul(metal,.086),g.mul(res,.169),g.mul(dec,.43))
 patina=g.mix('#432f19','#686840',g.map(rain,.364,.53,0.,1.))
 col=g.mix(g.tint(col,g.add(.915,g.madd(tone,.244,-.122),g.madd(rain,.273,-.136))),patina,discolor)
 n=g.noise(g.vec('MULTIPLY',p,(.187,1.519,.713)),56.69,3.87,.611,.861)
 scratch=g.map(n,.615,.81,0,1)
 gloss=g.add(gloss,g.mul(dec,-.077),g.mul(scratch,.179),g.mul(worn,-.101),g.madd(rain,.257,-.123))
 bump=g.bump(rain,.00154,.568,bump)
 bump=g.bump(scratch,.000517,.463,bump)
 return col,gloss,bump

def bank(ground):
 # Accumulation in broken rows outside the rain channels and a second windrow to the SE.
 R=random.Random(654103);U=R.uniform
 pos=[];dirs=[];sides=[];sizes=[];cols=[]
 def add(x,y,density):
  heading=U(-pi,pi) if R.random()<.58 else U(-1.78,-.18)
  amp=U(.068,.153)
  if R.random()<.161:amp*=.716
  t=V((x,y,0))
  d=radial(heading,U(-.636,.281))
  b=radial(heading+pi*.5,U(-.386,.338))
  h=ground.z(x,y)
  if h<-.0013 or h>.092:return
  u=t+d*amp*.874
  h=max(h,ground.z(u.x,u.y),ground.z(.5*(x+u.x),.5*(y+u.y)))
  if h>.092:return
  lift=R.expovariate(138.)
  t.z=h+.00023+min(.025,lift)*density
  pos.append(tuple(t));dirs.append(tuple(d));sides.append(tuple(b))
  sizes.append(amp)
  cols.append(U(.103,.824) if R.random()<.724 else U(.517,.902))
 for side,n in enumerate([315,480,460,418]):
  ca=cos(side*pi*.5);sa=sin(side*pi*.5)
  k0=[.083,.93,.423,1.5][side]
  for i in range(n):
   a=U(-3.681,3.678)
   k=.573+.221*sin(a*2.+k0)+.133*sin(a*3.-k0)
   if R.random()>k+.318:continue
   d=3.764+min(R.expovariate(8.313/k),.577)
   add(23.949+ca*a+sa*d,.821+sa*a-ca*d,k)
 for cx,cy,dx,dy,num in [(20.223,-2.937,.341,.613,191),(21.58,-3.047,.386,.381,118),
                         (27.675,-3.024,.726,.657,297),(23.29,-3.038,.751,.151,121),
                         (27.63,4.861,.246,.612,231),(19.613,5.226,.409,.514,142),
                         (25.473,-3.891,1.144,.364,51),(23.01,-4.513,.822,.654,43),
                         (18.534,-6.01,1.411,.541,48),(25.431,-9.301,1.81,.466,72)]:
  for i in range(num):
   x=cx+R.gauss(0,dx);y=cy+R.gauss(0,dy)
   if max(abs(x-23.949),abs(y-.821))<3.74:continue
   if 14.1<x<19.533 and -4.931<y<6.86:continue
   add(x,y,min(1.,.008*num))
 spray(ground.co,None,pos,dirs,sides,sizes,cols,ground=True,motion=False,nm='Swept gold • on the lee side')
 print('Leaves against the drain',len(pos),flush=True)

