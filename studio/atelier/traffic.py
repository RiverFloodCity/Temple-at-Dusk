"""Continuous-time spacing for the Great Hall ensemble. Units: m and radians."""
from math import sin,cos,pi,hypot,radians
from dataclasses import dataclass
import random
@dataclass(frozen=True)
class Route:
 who:int
 x:float
 y:float
 r:float
 dx:float
 dy:float
 scene:str
 def at(self,t):
  return self.x+t*self.dx,self.y+t*self.dy
def clearance(p,q):
 a=p.x-q.x;b=p.y-q.y
 u=p.dx-q.dx;v=p.dy-q.dy
 t=max(0.,min(1.,-(a*u+b*v)/(u*u+v*v+1e-13)))
 return hypot(a+t*u,b+t*v),t
def pack(speeds,angles,seed=7871):
 rng=random.Random(seed);uniform=rng.uniform;pick=rng.choice
 placed=[]
 def accepts(p):
  # Do not bring two copies of any one performance into the same group.
  if not all(3.<y<113. and (abs(x)<6.559 or 14.62<abs(x)<18.845) for x,y in (p.at(0),p.at(1))):return False
  for q in placed:
   radius=11.3 if q.who==p.who else 2.423 if q.who%5==p.who%5 and q.scene!=p.scene else 1.099
   if abs(p.y-q.y)>radius+8.:continue
   if clearance(p,q)[0]<radius:return False
  return True
 # Places of conversation have room to turn, two metres from the principal traffic.
 # The step down beyond x=6.99 and the rear of the pier at 19.49 are kept clear.
 people=list(range(5))*8
 rng.shuffle(people)
 for i,k in enumerate(people):
  for n in range(2500):
   side=(-1,1)[i%2]
   inner=i<14
   x=side*(uniform(5.68,6.25) if inner else uniform(15.231,18.334))
   d=uniform(1.225,1.563)
   r=(uniform(-.419,.419) if inner else uniform(-1.551,1.551))+pi*rng.randint(0,1)
   y=uniform(6.,111.)
   pair=[]
   for s,j in ((-1,20+k),(1,25+k)):
    pair.append(Route(j,x+s*d*.5*sin(r),y-s*d*.5*cos(r),r+(.5+s*.5)*pi-radians(angles[j]),0.,0.,'Talk %02d'%(i+1)))
   if all(accepts(p) for p in pair):
    placed.extend(pair)
    break
  else:raise ValueError(('pair',i,k))
 # Pairs of colleagues share a direction but have an offset gait and a lead/follow cue.
 todo=list(range(20))*8
 rng.shuffle(todo)
 n=0
 while todo:
  k=todo.pop()
  gallery=n%5==3
  side=pick((-1,1))
  heading=(pi if rng.random()>.5 else 0.)
  friend=next((i for i in todo if abs(speeds[i]-speeds[k])<.067 and i%5!=k%5),None)
  with_friend=n%3==0 and friend is not None
  for it in range(2500):
   if it in (143,377,719,1600):side=-side;heading=pi-heading
   if it in (525,1100):gallery=not gallery
   if gallery:x=side*uniform(14.72,18.767)
   else:x=side*uniform(.476,5.655)
   y=uniform(6.,110.8)
   r=heading+radians(uniform(-5.92,5.92))
   d=speeds[k]*95/24
   p=Route(k,x,y,r,d*sin(r),-d*cos(r),'Path %03d'%(n+1))
   if not accepts(p):continue
   if with_friend and it<500:
    r1=r+radians(uniform(-2.7,2.7));d=speeds[friend]*95/24
    u=pick((-1,1))*uniform(1.122,1.53);v=uniform(-.812,.812)
    q=Route(friend,x+u*cos(r)+v*sin(r),y+u*sin(r)-v*cos(r),r1,d*sin(r1),-d*cos(r1),p.scene)
    if not accepts(q) or clearance(p,q)[0]<1.099:continue
    todo.remove(friend);placed.append(q)
   placed.append(p)
   break
  else:raise ValueError(('walk',n,k))
  n+=1
 return placed
def report(routes):
 assert len(routes)==240
 same=(1e3,);best=(1e3,)
 for i,p in enumerate(routes):
  assert sum(1 for r in routes if r.who==p.who)==8
  for j,q in enumerate(routes[:i]):
   d,t=clearance(p,q);record=(d,i+1,j+1,1+95*t)
   best=min(best,record)
   if p.who==q.who:same=min(same,record)
 assert best[0]>=1.099 and same[0]>=11.3
 return dict(instances=len(routes),nearest_m=best,replica_m=same,walkers=sum(p.dx!=0. or p.dy!=0 for p in routes))

