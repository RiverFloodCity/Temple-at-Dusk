"""Sunwheel, iris, and split-leaf inlays for the Temple's craftspeople."""
from lib.craft import *
def leafpath(x,y,w,h,k=0,bend=0):
 a=V((x,y));z=V((x+bend,y+h))
 l=bez(a,(x-w*.62,y+h*.13),(x-w*.42+bend,y+h*.62),z,10)
 r=bez(z,(x+w*.4+bend,y+h*.63),(x+w*.58,y+h*.28),a,10)
 return [tuple(v) for v in (l[:-1]+r[:-1])[::1 if k>=0 else -1]]
def wheel(g,p,r,d,metal,deep,N=12,full=True,rot0=0):
 """Face normal +Z. For a vertical medallion rotate the part about X by pi/2."""
 x,y,z=p
 with g.xf((x,y,z),rot0):
  g.band((0,0,d*.5),r*.965,r,d,metal,96,False)
  g.band((0,0,d*.45),r*.901,r*.947,d*.88,deep,96,False)
  g.band((0,0,d*.5),r*.875,r*.889,d,metal,96,False)
  g.band((0,0,d*.5),r*.185,r*.223,d,metal,64,False)
  g.cyl((0,0,d*.32),r*.12,d*.62,deep,48)
  for i in range(N):
   with g.xf(r=i*tau/N):
    h=.82 if i%2==0 else .68
    def inlay(pts,m,b=.95):
     g.extrude([(x*r,y*r) for x,y in pts],.001*d,d*b,m,'XY')
    inlay([(-.026,.235),(-.053,.343),(0,h),(.053,.343),(.026,.235)],metal)
    if full:
     for s in [-1,1]:
      inlay([(s*.038,.247),(s*.097,.323),(s*.095,h*.68),(s*.069,.396)],deep,.86)
     with g.xf(r=pi/N):
      inlay([(0,.451),(.041,.615),(0,.834),(-.041,.615)],deep,.93)
      g.cyl((0,.331*r,d*.46),r*.026,d*.9,metal,12)
def wing(g,p,r,d,metal,deep):
 with g.xf(p):
  for s in [-1,1]:
   for k in range(4):
    w=k*.083
    path=bez((.068+w,-.54+w*.6),(.322+w,-.44+w),(.50+w,-.1+w*.6),(.55+w,.42+w),18)[:-1]+bez((.55+w,.42+w),(.69+w,-.03+w*.45),(.59+w,-.575+w*.9),(.09+w,-.66+w*.62),18)
    g.extrude([(s*r*x,r*y) for x,y in path],0,d,metal if k!=2 else deep,'XY')
  g.extrude([(x*r,y*r) for x,y in [(0,-.93),(-.046,-.35),(-.033,.235),(-.24,.28),(-.034,.32),(0,.97),(.034,.32),(.24,.28),(.033,.235),(.046,-.35)]],0,d,metal,'XY')
def flutes(g,p,r,z0,z1,count,w,dep,m,lean=0):
 with g.xf(p):
  for i in range(count):
   with g.xf(r=tau*i/count):
    g.taper(0,-r,z0,z1,w,dep,w*.9,dep,m,0,lean)
def archpath(w,spring,r,z0=0,n=20,slope=0):
 """Battered doorway with radiused shoulders and a flat lintel."""
 x=w/2;pts=[(-x-slope,z0),(x+slope,z0)]
 for i in range(n+1):
  t=i*pi*.5/n;pts.append((x-r+r*cos(t),spring+r*sin(t)))
 if r==x:pts.pop()
 for i in range(n+1):
  t=pi/2+i*pi*.5/n;pts.append((-x+r+r*cos(t),spring+r*sin(t)))
 return pts
def inscription(g,p,w,h,d,ma,seed=8,n=12,plane='XZ'):
 rng=random.Random(seed)
 with g.xf(p,(0,0,0) if plane=='XZ' else (pi/2,0,0)):
  for i in range(n):
   x=(i-n/2+.5)*w/n
   k=w/n*.285
   for j in rng.sample(range(8),rng.randint(2,4)):
    u,v,o,z=[(-1,-.78,-1,.78),(1,-.78,1,.78),(-1,.78,1,.78),(-1,0,1,0),(-1,-.78,1,-.78),(-1,-.78,1,.78),(-1,.78,1,-.78),(0,-.78,0,.78)][j]
    g.beam((x+u*k,0,v*h*.5),(x+o*k,0,z*h*.5),k*.27,d,ma)

