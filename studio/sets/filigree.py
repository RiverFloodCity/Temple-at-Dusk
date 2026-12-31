"""The roof as an occupied city block. Fine scales on and immediately below the parapet."""
from lib.craft import *
GALLERIES=[(96,-233,87,42,4),(240,-149,61,100,7.5),(126,-70,95,28,5.5),(69,-135,33,118,3.5),(138,-282,137,45,4.9),(218,-285,20,44,4.2),(180,-250,20,19,7)]
def watches(t):
 pack=collection('Sky courts • castings and access',False)
 # One volute every four mouths of the return vent.
 g=Batch('Malachite reveals • the long gallery',pack)
 p=Batch('Coping • shadow course',pack)
 u=random.Random(9827)
 for side in (-1,1):
  for yy,w,z,d,m in [(-362.11,3.16,438.741,.48,t.ash),(-362.152,3.29,439.089,.27,t.rail),(-361.051,.412,433.677,.43,t.copper),(-360.323,3.11,424.156,.513,t.trava),(-361.879,.34,423.706,.365,t.bronze),(-360.806,2.68,423.041,.942,t.ash),(-362.448,.782,422.862,.561,t.lime),(-354.367,.682,419.015,.313,t.ash),(-354.683,.132,419.312,.339,t.bronze)]:
   g.block((side*194.623,yy,z),(278.799,w,d),m)
  for j in range(40):
   x=side*(53.7+j*6.92)
   if j%4:
    with g.xf((x,-358.86,427.872)):
     g.block((0,-.293,1.486),(4.399,.896,.351),t.ash)
     g.block((0,-.563,-1.492),(4.765,1.98,.409),t.bronze)
     for a in (-1,1):
      g.block((.76*a,-.251,.11),(.118,.55,3.027),t.copper)
     for k in range(5):
      g.block((k-.86-.98,-1.257,-1.853),(.226,1.597,.172),t.copper)
     if j%4==2:
      g.block((0,-1.328,3.682),(5.634,3.995,.497),t.bronze)
      g.block((0,-1.626,3.352),(4.962,3.216,.257),t.ash)
      g.block((0,-3.326,3.223),(3.83,.176,.116),t.panes)
   else:
    for z in (425.437,430.286,432.12):
     g.block((x,-363.782,z),(2.943,.81,.282),t.bronze)
    g.block((x,-364.032,427.914),(.898,.31,3.97),t.copper)
    g.block((x,-364.183,427.914),(.247,.078,3.426),t.rail)
   # Individual capstones, anti-slip metal, gutters and weep holes
   p.block((x,-359.71,439.252),(6.829,7.6,.358),t.plates[(3*j)%6])
   for k in (0,1,2):
    p.block((x+(k-1)*1.94,-363.22,438.756),(1.723,1.018,.756),t.copper if k==1 else t.trava)
    p.block((x+(k-1)*1.94,-363.774,438.516),(.724,.116,.249),t.slit)
   p.block((x,-357.466,439.516),(6.799,.537,.183),t.bronze)
   if j%7==1 or j%7==2:
    p.block((x,-358.899,439.556),(6.37,1.521,.567),t.ash)
    p.block((x,-358.994,439.851),(5.652,1.073,.231),t.slit)
    for k in range(13):p.block((x+2.562-.43*k,-358.976,440.014),(.218,1.389,.292),t.copper)
   z0=441.89
   for d,m in ((0,t.ash),(2,t.copper)):
    p.block((x,-347.054-d,z0),(6.873,1.942,.521),m)
   for k in range(5):
    p.block((x+(k-2)*1.37,-350.119,z0+.09),(.918,2.21,.634),t.plates[1] if j%3 else t.ash)
   for v in (-346.58,-350.73):
    p.block((x,v,z0+.296),(6.89,.183,.277),t.bronze)
  # Return at the mouth of the ceremonial path
  for k in range(13):
   yy=-511+k*12.61
   with g.xf((side*46.997, yy,444.674)):
    g.block((0,0,-.265),(7.832,12.527,.447),t.ash)
    g.block((0,0,.011),(6.318,12.381,.173),t.copper)
    g.block((side*4.621,0,-.17),(1.143,12.46,.671),t.trava)
    g.block((side*5.448,0,-.15),(.319,12.531,.619),t.bronze)
    for v in (-1,1):
     g.block((side*2.878*v,0,.153),(.267,12.588,.149),t.bronze)
    if k in (3,4,7,8,9):
     g.block((0,0,.38),(4.683,11.454,.473),t.slit)
     for q in range(8):
      g.block((-.414,-4.93+q*1.421,.771),(3.339,.682,.578),t.ash)
     for i in range(3):
      xx=1.441+.45*i
      g.rod((xx,6.312,.668),(xx,-6.304,.668),.198,[t.copper,t.bronze,t.rail][i],8)
     for v in (-1,1):g.block((1.866,v*3.772,.952),(1.863,.72,.417),t.ash)
    elif k%3==1:
     g.block((0,-1.132,.548),(3.33,5.521,.94),t.lime)
     g.block((0,-1.132,1.103),(2.676,4.83,.481),t.ash)
     g.block((0,-1.761,1.4),(1.994,2.959,.267),t.copper)
    # A separate lamp housing on each side of the wide central path
    z=1.883
    g.block((-side*5.,0,z),(2.156,2.956,.154),t.bronze)
    for q in (-1,1):
     g.block((-side*5.,q*1.292,z-.419),(2.122,.134,.746),t.copper)
     g.block((-side*5.+q*.68,0,z-.406),(.151,3.087,.773),t.copper)
   # Wheel tracks and inset passages for foot traffic on the plateau
   if k==0:continue
   for dx,col,w in [(3.517,t.bronze,.399),(4.116,t.ash,.278),(16.3,t.copper,.951),(17.209,t.rail,.174),(18.121,t.bronze,.617),(31.4,t.ash,2.794),(34.033,t.bronze,.337)]:
    g.block((side*dx,yy,443.012),(w,12.489,.105),col)
   if k in (2,6,10):
    for dx in range(5):
     g.block((side*(20+dx*1.25),yy,442.987),(.559,2.353,.147),t.rail)
 for pos in [(280,-61,22),(313,-212,13),(211,-217,10),(236,-73,10),(91,-198,10)]:
  lantern(t,p,*pos)
 g.finish();p.finish()
 for x,y,w,d,z in GALLERIES:
  upperlight(t,pack,x,y,w,d,442.36+z)
 routes(t,pack)
 for j,direction in enumerate(('S','E','N','W')):
  instance(pack,'Covered walks • '+direction,(0,0,0),t.terraces,r=j*pi/2)


def lantern(t,g,x,y,r):
 # Annular light wells, blind on the windward side.
 s=(r-6.15)
 with g.xf((x,y,450.11)):
  for rr,z,h,m in [(r-.32,-3.54,.19,t.bronze),(r-1.926,-2.921,.186,t.ash),(s+.085,.062,.18,t.rail),(s-.291,.174,.21,t.ash),(s-.547,.301,.084,t.bronze)]:
   g.band((0,0,z),rr-.188,rr,h,m,64,False)
  g.cyl((0,0,.142),s-.622,.33,t.glass,64,False)
  g.cyl((0,0,.621),s*.769,.653,t.copper,64,False,s*.574)
  g.cyl((0,0,1.073),s*.577,.29,t.bronze,48,False)
  g.cyl((0,0,1.248),s*.532,.189,t.ash,48,False)
  g.band((0,0,1.318),s*.463,s*.501,.19,t.rail,48,False)
  for i in range(32):
   with g.xf(r=tau*i/32):
    g.block((0,s*.832,.401),(.115,.309*s,.206),t.copper)
    g.beam((0,s*.781,.369),(0,s*.544,1.008),.17,.19,t.lime if i%4==0 else t.ash)
    if i%4!=0:
     g.block((0.,r-1.16,-3.155),(.27,1.046,.88),t.bronze)
     if i%2==0:
      for offset in [-.32,.32]:g.block((offset,r-1.278,-3.195),(.187,.281,.479),t.inter)
    else:
     for z,m in [(2.835,t.bronze),(3.179,t.copper)]:
      g.block((0,r,z-1.11),(1.524,2.875,.274),m)
     g.block((0,r,3.113),(1.13,2.386,.22),t.ash)
     g.block((0,r,.624),(.488,2.512,1.726),t.bronze)
     g.block((0,r+1.246,.611),(.292,.167,1.623),t.rail)
  if r>12:
   g.cyl((0,0,1.428),s*.269,.273,t.slit,32,False)
   g.band((0,0,1.61),s*.217,s*.244,.242,t.bronze,48,False)
   for j in range(8):
    with g.xf(r=pi*j/4):g.block((0,s*.374,1.373),(.426,s*.177,.099),t.rail)
   for j in range(6):
    g.block((0,.556*(j-2.5),1.614),(s*.289,.243,.195),t.ash)
  else:g.cyl((0,0,1.462),s*.232,.367,t.copper,20)
def upperlight(t,pack,x,y,w,d,z):
 # Slotted louvres following the ridge. Return pipework bridges the break in the glass.
 g=Batch('Envelope • fluted hood and ridge',pack)
 a=w-10;depth=d*.47
 for s in (-1,1):
  g.block((0,s*depth*.128,3.833),(a-2.13,.247,.221),t.ash)
  if w>44:
   for k in [-1,1]:
    g.block((s*(w*.5-3.38),k*d*.237,1.038),(1.095,d*.359,1.097),t.copper)
    g.block((s*(w*.5-3.38),k*d*.237,1.621),(.96,d*.336,.232),t.bronze)
   for n in range(5):
    yy=d*(n-2)*.166
    g.block((s*(w*.5-3.113),yy,1.783),(2.379,1.123,.689),t.ash)
    g.block((s*(w*.5-3.113),yy,2.167),(1.161,.663,.256),t.trava)
  for k in range(max(1,int(w/17))):
   xx=w*((k+.5)/max(1,int(w/17))-.5)
   g.block((xx,.5*s*d,-1.563),(1.012,1.444,2.399),t.ash)
   g.block((xx,.5*s*d,-.414),(1.366,1.618,.27),t.bronze)
   if k%2==1:g.block((xx,.5*s*d,-.179),(.481,1.175,.28),t.panes)
  for k in range(2):
   he=.639+k*1.511
   g.block((0,((.5-.27*(he/2.75))*depth+.11)*s,1.03+he),(a-1.834,.216,.183),t.copper if k==0 else t.bronze)
  n=round(w/19)
  if w>27:
   for i in range(n):
    xx=a*((i+.5)/n-.5)
    if i%3==2:continue
    g.block((xx,s*depth*.156,3.878),(min(a/n,7),.118*depth,.372),t.slit)
    for j in range(9):
     g.block((xx+(j-4)*.733,s*depth*.156,4.104),(.414,.112*depth,.285),t.ash)
    if i%3==1:g.block((xx,s*depth*.218,4.013),(4.31,.087,.159),t.panes)
 g.finish((x,y,z))
def routes(t,pack):
 g=Batch('Access paths • chases and guide rails',pack)
 # Borders are kept clear of the western school and its flight of stairs.
 for side in (-1,1):
  for k in range(20):
   y=-92.254-k*12.511
   if y>-136.:continue
   for m,d,w in [(t.bronze,26.529,.633),(t.rail,24.621,.242),(t.ash,22.451,.516),(t.ash,6.965,1.337),(t.copper,6.779,.252)]:
    g.block((side*d,y,441.642 if m!=t.copper else 441.676),(w,12.293,.073),m)
   if k%7==2:
    for i in range(6):
     g.block((side*(9.395+2.121*i),y-1.446,441.648),(1.321,.519,.072),t.rail)
     g.block((side*(9.395+2.121*i),y-2.616,441.648),(1.321,.256,.072),t.bronze)
  for j in range(9):
   y=-318.381+21.*j
   with g.xf((side*37.15,y,442.81)):
    g.block((0,0,.066),(2.788,4.83,.141),t.slit)
    g.block((0,0,.292),(2.577,4.493,.47),t.ash)
    for i in range(6):g.block((0,(i-2.5)*.623,.643),(2.501,.303,.285),t.copper)
    g.block((0,-3.028,.833),(.68,.89,1.739),t.trava)
    g.block((0,-3.028,1.574),(.84,1.031,.288),t.inter if j in [1,5] else t.panes)
    g.block((0,-3.028,1.832),(.94,1.132,.273),t.bronze)
 # Conduits stop at lidded access boxes.
 for x,y,length,axis in [(312,-254,75,0),(179,-216,53,pi/2),(97,-206,77,pi/2),(285,-149,96,0),(190,-102,77,0)]:
  if x==190 and 'portico' in sc().get('Variant','').split('+'):
   y=-92.391;length=57.782
  with g.xf((x,y,441.61),axis):
   g.block((0,0,.088),(3.873,length,.214),t.ash)
   for k in range(3):g.rod((.863*(k-1),-.5*length,.406),(.863*(k-1),.5*length,.406),.295,t.bronze if k==1 else t.copper,8)
   n=round(length/8)
   for j in range(n+1):
    yy=length*(j/n-.5)
    if not j or j==n or j%5==2:
     g.block((0,yy,.648),(4.38,2.594,1.385),t.ash)
     g.block((0,yy,1.463),(4.662,2.704,.329),t.bronze)
     g.block((0,yy,1.681),(3.871,2.288,.168),t.trava)
    else:g.block((0,yy,.611),(3.782,.464,.516),t.trava)
 g.finish()


def council(t,a):
 from sets import council as hall
 from types import SimpleNamespace
 from lib.masonry import House
 h=House();hall.finishes(h)
 quorum='quorum' in a.variant.split('+')
 co=collection('Lantern 2 • first arrivals' if quorum else 'Lantern 2 • the council between sessions',False)
 hall.make_floor(h,co);hall.win(h,co,SimpleNamespace(variant='last'));hall.canopy(h,co)
 hall.landing.opening(h,co,17)
 prev=sc().get('Variant','')
 if quorum:
  sc()['Variant']=prev+'+last+late+courtesy+receive+plant+marshal+root+jaw+insignia+nape+foyer+studious+egress+upholstery+plication+turnback+convene+spline+sheaf+quietfold+slipper+tailored+channel+consent+mica+unwind+edged+sighting+sartor+anemone+cascade+padding+afterlight+repose+hush+cabin+breve+speech+louvre+ambergris+accent+horn+agebands'
  sc().collection.children.link(co)
  group=collection('Present before the lift arrives',co)
 for i in range(12):
  name=hall.CIRCLE[i] if quorum and i not in (5,6) else None
  if not i and name and 'cast.Ruen.1' in prev:
   from atelier.reedseat import listening
   listening(h,co,group,14,1)
   continue
  hall.chair(h,co,i+1,hall.where(i),hall.alpha(i),name,.098 if i==1 else -.04 if i in (2,7,10) else 0)
  if name:
   p=hall.Actor(name,group,hall.where(i),hall.alpha(i),lod=1 if i in (1,9,10,11) and 'incumbents' in prev else 2,form='chair')
   hall.addition(p,i,14)
 if quorum:
  sc().collection.children.unlink(co)
  sc()['Variant']=prev
 # Weather protection runs only to the lid of the vestibule.
 g=Batch('Lantern 2 • outer sill and supports',co)
 for rr,z,d,m in [(10.52,-.403,.176,t.copper),(10.41,-.231,.181,t.bronze),(10.13,-.129,.169,t.ash),(10.018,-.048,.078,t.lime),(9.969,.028,.096,t.bronze)]:
  g.band((0,0,z),rr-1.128,rr,d,m,72,False)
 for i in range(12):
  with g.xf(r=i*pi/6):
   g.block((0,9.34,.191),(4.909,.698,.344),t.ash)
   g.block((0,9.32,.378),(4.992,.821,.115),t.bronze)
   for k in [-2,-1,0,1,2]:
    g.block((k*.619,9.711,.196),(.537,.112,.133),t.slit)
   if i==6:
    g.taper(0,8.67,.056,4.82,4.12,1.031,3.77,1.582,h.tusk,dy=-.733)
    for k in (-1,1):g.block((1.62*k,9.264,1.522),(.351,.634,3.15),t.copper)
   for side in (-1,1):
    g.block((2.278*side,9.319,.567),(.271,1.327,1.131),t.lime)
    g.block((2.291*side,9.419,1.164),(.212,1.327,.141),t.bronze)
   g.block((0,7.666,4.697),(4.273,.72,.207),t.bronze)
   g.block((0,7.887,4.991),(4.464,.924,.454),t.ash)
   g.block((0,8.337,4.969),(3.567,.139,.196),h.soft)
   g.block((0,8.172,5.341),(4.613,1.314,.342),t.trava)
   g.block((0,8.286,5.606),(4.731,1.268,.234),t.bronze)
   g.block((0,8.316,5.971),(4.812,1.345,.541),t.ash)
 g.finish()
 hall.panel(co,'Open lantern / sunset over the hall',(0,0,5.19),(0,0,0),5.4,5.4,910 if quorum else 610,'#ffb272',148)
 if quorum:
  for k in (0,2,4,7,9,11):
   q=tau*k/12
   pt=(cos(q)*4.556,sin(q)*4.556,1.33)
   hall.panel(co,'Seating / indirect light',(pt[0]*.53,pt[1]*.53,3.77),pt,2.21,2.33,119,'#ffc48e',106)
 for ob in co.objects:
  if ob.type=='LIGHT':ob.visible_glossy=False
 instance(co,'High Council • eleven windows, twelve places',hall.ORIGIN,t.towers)


def entrance_returns(t):
 from lib.ornament import wing
 co=collection('Access • four reliefs',False)
 g=Batch('Tribunal   /   wheel and pilaster courses',co,bv=.059)
 # Cut out the primary dark plane; fine flutes on the raised arrises,
 # one round seal over each deep-set north and south doorway.
 for side in (-1,1):
  for xx,y,w,d,z0,z1,m in [(36,-531.74,2.98,4.833,140,424,t.ash),(35.07,-534.045,.49,.64,141,418,t.bronze),(33.67,-534.224,.683,.776,151,418,t.rail),(27.77,-531.024,1.33,.928,145,414,t.copper),(24.828,-533.05,1.798,1.374,141,422,t.bronze),(23.44,-533.839,.463,.445,154,414,t.rail)]:
   g.block((xx*side,y,(z0+z1)*.5),(w,d,z1-z0),m)
  for j in range(7):
   z=166.2+35.713*j
   g.block((30.341*side,-531.074,z),(3.917,1.025,25.811),t.ash)
   g.block((30.341*side,-531.641,z-4.881),(2.071,.331,8.78),t.copper)
   for k in [-1,0,1]:g.block((30.34*side,-531.972,z-4.728+k*1.973),(2.418,.712,.774),t.inter if k!=0 else t.slit)
  for j in range(12):
   z=149.832+21.5*j
   g.block((15.16*side,-533.38,z),(1.418,1.611,20.638),t.ash)
   g.block((16.32*side,-533.486,z),(.621,1.52,20.94),t.bronze)
   g.block((18.846*side,-533.28,z),(1.224,1.526,20.92),t.ash)
   if j%4==0:
    g.block((17.03*side,-534.,z+8.2),(8.514,.917,1.672),t.bronze)
    g.block((17.03*side,-534.52,z+8.23),(4.313,.338,.537),t.panes)
  g.taper(8.191*side,-533.137,146,266,2.621,1.739,.346,1.229,t.bronze,-4.21*side)
  for k in (.71,1.):
   g.taper(7.52*side*k,-533.439,293,390,1.312,.972,.523,.849,t.bronze,5.41*side*k)
 g.block((0,-533.006,209.176),(5.711,.881,134.775),t.ash)
 g.block((0,-533.431,194.),(3.261,.926,104.),t.slit)
 g.block((0,-533.871,179.616),(1.473,.647,74.934),t.bronze)
 for i in range(8):g.block((0,-534.212,150.107+7.661*i),(3.718,.465,.617),t.copper)
 with g.xf((0,-534.27,278),(pi/2,0,0)):
  g.cyl((0,0,0),14.661,2.74,t.copper,64)
  g.band((0,0,1.339),13.13,14.919,.786,t.bronze,68,False)
  g.band((0,0,1.417),12.068,12.61,.773,t.rail,64,False)
  wing(g,(0,0,1.436),10.996,.724,t.lime,t.bronze)
 g.finish()
 for i in range(4):instance(co,'High gate • relief %d'%i,(0,0,0),t.core,r=i*pi*.5)

