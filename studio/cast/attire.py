"""Costume changes for the western loggia."""
from cast.rig import *
from cast.costume import fabric,surfaceloft
from cast.regalia import applied
from lib.ornament import *
def pin_clasp(a,g,position,orient):
 H=a.H
 with g.xf(position,orient,H):
  g.cyl((0,0,0),.0178,.006,a.gold,38)
  g.cyl((0,0,.0032),.0162,.004,a.black,38)
  g.band((0,0,.0056),.014,.0156,.002,a.gold,38)
  g.band((0,0,.0059),.0099,.0102,.003,a.gold,32)
  g.oval((0,0,.0071),(.0088,.0088,.0038),a.gem,22,9)
  for k in range(9):
   with g.xf(r=k*tau/9):
    g.oval((0,.0121,.0067),.00092,a.gold,10,6)
def stole(a):
 if 'fluting' in sc().get('Variant','').split('+'):
  from cast.drape import travel_wrap
  return travel_wrap(a)
 # The long selvedge is folded once over the right arm. At the opposite shoulder it is caught by a stud.
 H=a.H;B=a.bodice;N=161;J=47
 tweed=fabric('403333','linen');bark=fabric('533b35','jacquard')
 def sample(t,u):
  front=max(0,cos(t));rear=max(0,-cos(t));d=sin(t)
  load=.5-.5*d
  outer=.178+.011*load
  c=u+.069*sin(t*2+.2)*sin(pi*u)
  bulge=sin(u*pi*.468)
  fold=(.00347*sin(c*17.23+t+.388*sin(t))+.00154*sin(31*c-2*t)+.00168*cos(45*c+sin(4*t))+.00071*sin(98*c+.24*cos(t*5)))
  fold+=.00053*sin(72*c+3*t+5.2*sin(t*3))+.00138*sin(t*16+u*3.442)*u
  w=lerp(.0385,outer,bulge)+fold
  depth=lerp(.041,.12+.011*cos(t),bulge)+fold
  x=w*d
  y=lerp(B.cy,-.019,u)-cos(t)*depth
  drop=.046+.078*load**1.2+.084*front**5+.041*rear
  z=B.top+.008-.012*front-.002*cos(4*t)+.011*sqrt(d*d+.008)-drop*u**1.742+fold*.79
  z-=.014*sin(2.*t-.98)*front*u**1.921
  return H*V((x,y,z))
 def weight(t,u):return linear_combo('Chest','Arm.'+('L' if sin(t)>0 else 'R'),step(abs(sin(t)),.561,1.)*step(u,.43,1.)*.494)
 rows=[];ws=[]
 for k in range(J):
  row=[]
  for i in range(N):
   t=i*tau/N;u=k/(J-1)
   row.append(sample(t,u));ws.append(weight(t,u))
  rows.append(row)
 def sel(i,j):
  if i in (1,41,44):return 1
  if i in (37,43):return 2
  if i in (38,39,40,45):return 3
  return 0
 surfaceloft(a,'Linen • weighted stole',rows,[tweed,bark,a.coat,a.mantle],weights=ws,wrap=True,rev=True,thick=.0045,sections=sel)
 g=a.group('Stole • binding');wg=[]
 for k in (39,42,44):
  points=[p+V((sin(i*tau/N),-cos(i*tau/N),.4))*.0018 for i,p in enumerate(rows[k])]
  g.rope(points,.00108,a.band if k==39 else a.mantle,6,loop=True)
  wg.extend([weight(i*tau/N,k/(J-1)) for i in range(N) for _ in range(6)])
 applied(a,g,w=wg)
 g=a.group('The crossing • plain clasp')
 pin_clasp(a,g,sample(.66,.765),(.953,-.161,.677));applied(a,g,'Chest')
def neck(a):
 B=a.bodice;H=a.H
 # Separate raised collar, folded under at the back.
 tex=fabric('203443','silk')
 layers=[(-.028,.051),(-.018,.0491),(.002,.048),(.01,.047),(.012,.046),(.013,.044),(.014,.043),(.015,.039),(.016,.037),(.016,.034),(.015,.031),(.014,.028),(.007,.025),(.002,.024)]
 rows=[]
 for i,(up,r) in enumerate(layers):
  row=[]
  for k in range(103):
   t=tau*k/103
   y=B.cy-r*cos(t)
   drop=.009*cos(t)+.0055*max(0,cos(t))**8
   row.append(V((r*sin(t),y,B.top+up-drop))*H)
  rows.append(row)
 surfaceloft(a,'Fitted collar • pearl grey silk',rows,[tex,a.band,a.coat],bone='Chest',wrap=True,thick=.0021,sections=lambda i,j:1 if i in (4,6) else 2 if i in (0,5,10) else 0)
 # Four pairs of hammered beads on the edge of the collar.
 g=a.group('Collar • drops')
 for j in [8,12,16,20,83,87,91,95]:
  g.oval(rows[6][j],.0021,a.gold,12,7)
 applied(a,g,'Chest')

