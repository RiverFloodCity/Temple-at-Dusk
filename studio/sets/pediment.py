"""Plateau doorways and the service gallery on each of the five inhabited towers.

Two flights rise from the upper paving, z441.595, to the second ring, z444.8.
The back of each porch is a closed bulkhead. The west side has the garden instead.
"""
from lib.finish import *
PAVING=441.595
UPPER=444.8
RISE=(UPPER-PAVING)/19
TRAVEL=(.371,)*9+(1.756,)+(.371,)*8+(1.659,)
FLIGHT=sum(TRAVEL)
def place(t,co,it,R,main,location):
 g=Batch('Returns  /  nineteen risers and a half landing',co)
 p=Batch('Returns  /  embrasures',co,bv=.026,seg=2)
 h=Batch('Returns  /  hinged doors',co)
 r=Batch('Returns  /  side lamps and cast rails',co)
 start=R*1.86+2.059
 n=27 if main else 16
 entrances=[]
 for k in range(0,n,4):
  if main and k==20:continue
  a=(k+.5)*tau/n
  entrances.append(a)
  with g.xf((0,0,UPPER),a),r.xf((0,0,UPPER),a):
   stair(t,g,r,start,(k+it*3)%11)
  radius=start-.986
  pose=(radius*sin(a),-radius*cos(a),UPPER)
  with h.xf(pose,a),p.xf(pose,a),r.xf(pose,a):
   portal(t,p,h,r,radius-R*1.49,k//4+1)
   # Return the handrail to the projecting jamb.
   for s in (-1,1):
    r.beam((s*2.278,-.986-1.659,1.112),(s*2.449,-1.118,1.112),.099,.111,t.bronze)
    r.beam((s*2.278,-.986-1.659,.657),(s*2.474,-1.118,.657),.095,.083,t.copper)
 # Courses that run round the base, splayed where they meet the stairs.
 for rr,w,z,th,m in [(R*1.86-.22,.45,443.082,.329,t.bronze),(R*1.86-.18,.6,444.432,.251,t.trava),(R*1.86,.64,444.691,.16,t.bronze),(R*2.04-.137,.37,442.531,.27,t.copper),(R*2.04,.38,442.799,.179,t.bronze)]:
  g.band((0,0,z),rr-w*.66,rr+w*.51,th,m,128,False)
 for rr,m,w in [(2.18,t.ash,.551),(2.26,t.bronze,.317),(2.56,t.bronze,.466)]:
  R0=R*rr;delta=math.asin(3.62/(R0-w))
  for a,b in zip(entrances,entrances[1:]+[entrances[0]+tau]):
   b-=delta;a+=delta
   g.band((0,0,PAVING-.021),R0-w,R0,.069,m,round((b-a)*R0*.551),False,a-pi/2,b-a)
 # Upper walk pierced by the piers.
 R1=R*1.37
 for z,d,dr,w,m in [(452.034,.31,.134,.482,t.copper),(452.411,.26,.257,.582,t.bronze),(453.347,.532,.369,.885,t.plates[2]),(453.763,.398,.615,1.024,t.copper),(454.028,.162,.477,.948,t.lime)]:
  g.band((0,0,z),R1+dr-w,R1+dr,d,m,96,False)
 for k in range(n):
  alpha=(k+.5)*tau/n
  if main and -sin(alpha)>.878:continue
  gap=math.asin(2.119/R1)
  half=pi/n-gap
  with h.xf((0,0,454.023),alpha):
   for z,d,dr,w,m in [(.521,.082,.437,.097,t.copper),(1.157,.14,.433,.147,t.bronze)]:
    h.band((0,0,z),R1+dr-w,R1+dr,d,m,8,False,-pi/2-half,half*2)
   for i in range(5):
    angle=half*(i-2)/2.
    with h.xf(r=angle):
     h.block((0,-R1-.379,.636),(.123,.147,1.218),t.copper)
     if i==2:
      h.block((0,-R1-.379,1.26),(.368,.31,.21),t.bronze)
      h.block((0,-R1-.379,1.436),(.276,.28,.222),t.rail)
   if k%4:
    h.block((0,-R1-.661,-1.647),(1.084,.526,1.361),t.slit)
    for f in (-1,1):h.block((f*.19,-R1-.932,-1.493),(.133,.11,.616),t.inter)
 for b in (g,p,h,r):b.finish((*location,0))

def stair(t,g,r,start,seed):
 # The figures in the western classroom may enter via a separate stair. These are for staff.
 y=-start-FLIGHT
 z0=PAVING-UPPER
 floor=z0-.319
 for idx,w in enumerate(TRAVEL):
  rise=z0+(idx+1)*RISE
  yc=y+w*.5
  for dx,m in [(-1.399,t.plates[(seed+idx)%5]),(0,t.trava),(1.399,t.plates[(seed+idx+3)%6])]:
   g.block((dx,yc,(rise+floor)*.5),(1.387,w+.003,rise-floor),m)
   g.block((dx,y+.046,rise-.013),(1.399,.092,.043),t.bronze if idx in (0,9,18) else t.ash)
  for s in (-1,1):
   g.block((s*2.304,yc,(rise+floor)*.5),(.443,w+.031,rise-floor+.416),t.ash)
   g.block((s*2.312,yc,rise+.216),(.486,w+.023,.114),t.plates[1])
  if idx in (0,9,18):
   # A metal threshold with the wear concentrated along the centre.
   for i in range(4):r.block((0,y+.184+i*.054,rise+.007),(3.955,.026,.018),t.copper)
  if idx in (0,9,10,18):
   for s in (-1,1):
    with r.xf((s*2.419,y+.039,rise)):
     r.block((0,0,.42),(.732,.829,1.391),t.ash)
     r.block((0,0,.423),(.537,.961,1.152),t.bronze)
     r.block((0,0,1.105),(.874,.995,.199),t.lime)
     r.block((0,0,1.41),(.487,.523,.418),t.panes if idx in (0,18) else t.rail)
     r.block((0,0,1.687),(.636,.726,.128),t.copper)
  if idx<18:
   z=rise+1.112
   for s in (-1,1):
    for tz,m in [(0.,t.bronze),(-.422,t.copper)]:
     r.beam((s*2.278,y,z+tz),(s*2.278,y+w,z+tz+(RISE if idx!=9 else 0.)),.094,.099,m)
    if idx%2==0:r.block((s*2.278,y,.712+rise),(.097,.121,.946),t.copper)
  y+=w
 assert abs(y+start)<1e-4 and abs(rise)<1e-4

def portal(t,p,h,r,depth,number):
 # One continuous hood, including the closed rear volume that meets the existing spine.
 p.block((0,-.593,-1.42),(5.201,1.293,2.838),t.ash)
 p.block((0,-.553,-.096),(4.196,1.148,.191),t.plates[1])
 p.block((0,depth*.5,1.286),(6.512,depth,8.03),t.trava)
 p.block((0,-.105,2.344),(5.111,.247,4.747),t.ash)
 p.block((0,-.257,2.114),(4.279,.147,4.217),t.bronze)
 p.block((0,-.348,1.982),(3.884,.094,4.031),t.slit)
 for s in (-1,1):
  x=2.808*s
  # Screening fins continue down the cheek. The visor islands are smaller than the leaves.
  p.taper(x,-.443,-.376,4.946,.969,1.924,.733,.809,t.plates[3],-s*.189,.271)
  r.beam((x,-1.429,.064),(x-.184*s,-.573,4.914),.177,.193,t.bronze)
  for dx in (-.926,-.695):
   h.block(((2.97+dx)*s,-.564,2.216),(.135,.433,4.451),t.bronze if dx<-.8 else t.copper)
  h.block((1.946*s,-.554,2.117),(.141,.421,3.765),t.rail)
  h.block((1.725*s,-.539,2.164),(.104,.355,3.381),t.inter)
  for y in (-1.51,-1.64):r.block((x,y,.346),(.941,.519,.196),t.bronze)
  # Door pairs with a narrow return and a high strip of cobalt glass.
  x=s*.806
  h.block((x,-.433,1.937),(1.583,.165,3.847),t.copper)
  h.block((x,-.544,2.11),(1.368,.077,2.863),t.slit)
  h.block((x,-.621,2.145),(1.249,.104,2.639),t.glass)
  h.block((x,-.689,3.249),(1.112,.079,.227),t.inter)
  h.block((x,-.697,2.934),(1.164,.096,.062),t.bronze)
  h.block((x-s*.514,-.712,1.852),(.124,.084,1.824),t.rail)
  h.block((x,-.517,.325),(1.426,.171,.253),t.bronze)
  r.block((s*2.864,-1.127,3.507),(.626,.484,.536),t.copper)
  r.block((s*2.864,-1.369,3.531),(.271,.074,.316),t.nite)
  r.beam((s*2.864,-.416,3.955),(s*2.864,-1.104,3.565),.193,.194,t.bronze)
 for x,z,y,w,d,th,m in [(0,5.272,-.678,6.955,2.594,.48,t.ash),(0,4.971,-.889,7.219,2.774,.217,t.bronze),(0,4.734,-1.,6.482,1.975,.264,t.copper),(0,4.245,-.782,4.499,.857,.133,t.panes)]:
  p.block((x,y,z),(w,d,th),m)
 p.block((0,depth*.5,5.413),(6.671,depth+.012,.219),t.ash)
 p.block((0,depth*.5,5.621),(5.694,depth-.623,.235),t.copper)
 p.block((0,depth*.5,5.857),(4.791,depth-1.166,.269),t.trava)
 for i in range(8):
  h.block(((i-3.5)*.507,depth*.5,6.086),(.173,depth-1.774,.347),t.bronze)
 for i in range(number):
  h.block((.329*(i-.5*(number-1)),-1.774,5.63),(.237,.432,.413),t.bronze)
