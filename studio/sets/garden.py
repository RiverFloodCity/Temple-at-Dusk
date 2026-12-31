"""At the foot of the central spire. The doors, podium and datum are shared with the schoolroom."""
from lib.arbor import *
from sets import practice
from lib.lookout import *
from cast.motion import *
from cast.props import *
LX=23.949
LY=.821
STEP=.148
CROWN=V((LX,LY,.205))
EDGE=3.297
def perimeter(g,h,r,z,d,m,rim=.079,corner=.176):
 g.surround(rounded(2*r,2*r,corner,4),rounded((r-rim)*2,(r-rim)*2,max(.02,corner-.4*rim),4),z,d,m,'XY')
def planter(h,co,v):
 g=Batch('Well • drift and storm drains',co,bv=.005)
 dry=stone('Weathered curb','#93826a',.498,'concrete_floor_worn_001',2.644,.036,.34)
 with g.xf((LX,LY,0)):
  rings=[(3.689,-.018,.077,.069,h.basalt),(3.583,-.014,.164,.044,h.bronze),(3.55,-.116,.179,.316,h.ink),(3.391,.044,.073,.391,h.umber),(3.376,.096,.031,.422,h.brass),(3.325,.11,.113,.391,dry),(3.312,.215,.072,.383,h.bronze),(3.273,.271,.057,.428,h.umber),(3.332,.308,.051,.538,h.brass),(3.307,.35,.078,.499,h.bone),(3.293,.428,.019,.079,h.bronze),(2.886,.423,.016,.047,h.copper),(2.866,.187,.184,.09,h.ink)]
  for r,z,d,w,m in rings:perimeter(g,h,r,z,d,m,w)
  for side in range(4):
   with g.xf(r=side*pi/2):
    for i in range(-29,30):
     x=.108*i
     g.block((x,-3.467,.072),(.076,.129,.018),h.forge)
     g.block((x,-3.467,.083),(.018,.077,.008),h.ink)
    for i in range(-8,9):
     x=.363*i
     g.block((x,-3.089,.428),(.009,.301,.003),h.sand)
     if i%4==0:
      g.block((x,-3.097,.431),(.14,.227,.003),h.bronze)
      g.block((x,-3.097,.434),(.097,.132,.003),h.umber)
      g.cyl((x,-3.087,.436),.031,.007,h.brass,15)
    with g.xf((0,-3.343,.192)):
     g.rounded((0,-.007,0),(1.71,.051,.19),.045,h.forge,'XZ')
     g.rounded((0,-.036,0),(1.641,.015,.163),.033,h.bronze,'XZ')
     inscription(g,(0,-.046,0),1.391,.071,.006,h.lightgold,384,13)
 g.finish()
 soil=surface('Woodland • damp soil','#36281b',.84,0,'bark_willow_02',.68,.69,.012)
 moss=surface('Moss • feather','#525321',.885,0,'white_plaster_02',.73,.31,.006,variation=.861)
 dust=surface('Earth • red','#502b15',.83,0,'granite_tile_03',.351,.48,.0031)
 g=Batch('Soil • water collected from the tower',co)
 g.block((LX,LY,.111),(5.752,5.752,.191),soil)
 R=random.Random(228);U=R.uniform
 for i in range(1354):
  p=radial(U(0,tau));k=U(.887,3.84)
  p=CROWN+p*k
  if abs(p.x-LX)>2.832 or abs(p.y-LY)>2.832:continue
  r=R.uniform(.013,.117)*(1.38 if k<1.753 else .882)
  g.oval(p,(r,r*.73,r*U(.322,.817)),R.choice((h.basalt,moss,moss,soil,dust,dry) if k<2.182 else (h.basalt,soil,dry,dust)),9,5)
 g.finish()
 tree=obj('Gnarled • branching point',None,co,p=CROWN)
 garden=OldTree(co,tree,winter='winter' in v,still='still' in v,rich='canopy' in v)
 # A root-side trail of new fronds, catching low backlight.
 green=surface('Salt fern • sap','#676631',.41,.024,'white_plaster_02',.214,.253,.00041,Sheen_Weight=.18)
 g=Batch('Root ferns',co)
 for i in range(53):
  a=U(-pi,pi);q=CROWN+radial(a)*U(1.382,2.625)
  for j in range(12):
   t=a+j*2.39;w=U(.009,.039);L=U(.037,.197)
   d=radial(t);b0=radial(t+pi/2)
   rows=[]
   for u in (0,.36,.72,1.):
    p=q+d*L*(u*u+.17*u)+Z*L*(sin(u*2.7)+.247*u)
    r=w*(.014+sin(u*pi))
    rows.append((p-b0*r,p-UP*r*.316,p+b0*r))
   g.rows(rows,green if j%2 else moss,False,sm=True)
 g.finish()
 return tree

def edge_current(co,index,args,start,shift,turn,fly,phase):
 # A dry leaf pivots on its curled edge, lifts on the gust that precedes
 # the footfall, then settles on another rib. Keep the next take continuous.
 piece=spray(co,None,*[[p[index]] for p in args],ground=True,motion=False,nm='Autumn • little gust '+str(index))
 points=[v.co.copy() for v in piece.data.vertices]
 centre=sum(points,V())/len(points)
 for p in piece.data.vertices:p.co-=centre
 for f in range(start-1,start+21):
  u=step(f,start,start+12);v=step(f,start+7,start+18)
  sweep=u*.863+v*.137;lift=sin(pi*u)
  r=Euler((.54*lift-.113*v,.376*sin(2*pi*u)+.071*v,turn*(1.08*u-.08*v)))
  z0=min((r.to_matrix()@(p-centre)).z for p in points)
  p=centre+V(shift)*sweep
  p.z=.00116-z0+fly*lift
  key(piece,'location',f-phase,p)
  key(piece,'rotation_euler',f-phase,tuple(r))
def fall(h,co,v,shot):
 R=random.Random(225318)
 U=R.uniform
 vs=[];ds=[];bs=[];lengths=[];cols=[]
 def dry(x,y,z,l,v0=.4):
  a=U(-pi,pi);d=radial(a,U(-.541,.32));b=radial(a+pi/2,U(-.476,.363))
  vs.append((x,y,z));ds.append(tuple(d));bs.append(tuple(b));lengths.append(l);cols.append(U(.049,v0))
 # Eddy at the lee kerb, much thinner on the swept side.
 for side,c in enumerate([164,581,314,92]):
  for j in range(c):
   t=U(-3.464,3.467)
   x=3.497+.365*(.452+.548*abs(cos(t+.361)))*min(1.677,R.expovariate(2.917))
   if j%5==0:x+=U(.0,1.059)
   u=V((LX,LY,0))+qq(Z,90*side)@V((t,-x,0))
   dry(u.x,u.y,.003+max(0,.321-(x-3.5))*.112*R.random(),U(.073,.242),.754 if j%7 else .473)
 for i in range(407):
  x=U(-2.7,2.7);y=U(-2.71,2.73)
  if hypot(x,y)>1.237:dry(LX+x,LY+y,.213,U(.069,.20),.46)
 for j in range(344):
  x=U(10.89,30.169);y=U(-11.18,12.39)
  if max(abs(x-LX),abs(y-LY))<3.542:continue
  if -.73<y<1.85 and x<19.7 and R.random()<.716:continue
  if (x<16 or y>7) and R.random()<.372:continue
  dry(x,y,.002,U(.063,.204),.759)
 if 'draught' in v:
  data=(vs,ds,bs,lengths,cols)
  for j,t,d,turn,k in [(1647,78,(-.026,.267,0),1.756,.041),(1729,114,(.104,.137,0),-1.893,.052),(1540,131,(-.169,.101,0),2.228,.068)]:
   edge_current(co,j,data,t,d,turn,k,264 if 'followwind' in v else 120 if shot=='S13' else 0)
  for column in data:
   for j in (1729,1647,1540):del column[j]
 spray(co,None,vs,ds,bs,lengths,cols,ground=True,motion=False,nm='Autumn • lee drifts')
 contact='umberwind' in v
 if contact:
  from sets.ochre import Pavement,land,next_draught
  clock=354 if 'followwind' in v else 210 if shot=='S13' else 0
  ground=Pavement(co)
  if 'leafmould' in v:
   from sets.ochre import bank
   bank(ground)
 # Independent falling leaves are attached to air trajectories, then a short rolling settle.
 for i in range(29):
  p=V((U(17,28),U(-6.47,8.33),U(3.36,7.651)))
  if i in (3,7,14,16):p.x=U(10.201,14.27)
  if i in (3,16):p.z=U(1.684,2.341);p.y=U(-.47,1.31)
  phi=U(-pi,pi);rot=U(.914,3.174)
  length=U(.092,.195)
  o=spray(co,None,[(0,0,0)],[(0,1,0)],[(1,0,0)],[length],[U(.391,.95)],motion=False,nm='Loose leaf')
  kick=U(-62.,98.);speed=U(.712,1.65)
  if i in (3,7,16):kick=U(-3.,34.)
  if contact:
   land(ground,o,p,phi,rot,kick,speed,i,clock)
   continue
  for f in range(-4,sc().frame_end+10,4):
   t=(f-kick)/24
   z0=.449 if abs(p.x-LX)<3.463 and abs(p.y-LY)<3.463 else .079
   u=min((p.z-z0)/speed,t)
   z=max(z0,p.z-u*speed+.094*sin(5*u+phi))
   dx=.54*u+.272*sin(u*4.611+phi);dy=-1.027*u+.236*sin(3.78*u+phi)
   key(o,'location',f,(p.x+dx,p.y+dy,z))
   key(o,'rotation_euler',f,(.39*sin(u*4+phi),cos(u*6.715+phi)*.929,u*rot+phi))

 if contact and shot=='S13':next_draught(ground,clock,144 if 'followwind' in v else 0)
def flagging(h,co):
 flush='inlaid' in sc().get('Variant','').split('+')
 clay=stone('Court • warm cast','#c2ad8f',.451,'concrete_floor_worn_001',4.84,.092,.337,True)
 buff=stone('Court • warm second','#ad886e',.388,'concrete_floor_worn_001',4.97,.092,.363,True)
 g=Batch('Court • twelve-foot course',co,bv=.0057)
 g.block((23,.0,-.163),(24.44,26.81,.139),h.ink)
 for i in range(12):
  x=11.353+i*2.021
  for j in range(16):
   y=(j-7.5)*1.634
   if abs(x-LX)<1.72 and abs(y-LY)<1.95:continue
   floortile(g,x,y,-.00078 if flush else -.004,2.021,1.634,clay if (11*i+2*j)%13 else buff,.103,.009)
 # Cross aisle; old shellstone rubbed smooth by generations of feet.
 for j in range(17):
  with g.xf((15.925,1.512*(j-8),0)):
   for s in (-1,1):
    for k in [-1,1]:
     g.block((s*(2.082+k*.142),0,-.01092 if flush else -.008),(.064,1.511,.022),h.umber)
     g.block((s*(2.082+k*.077),0,-.01142 if flush else -.008),(.031,1.511,.023),h.brass)
    g.block((s*2.082,0,-.00942 if flush else -.007),(.086,1.511,.019),h.russet)
   for k in range(2):
    x=(k-.5)*1.826
    g.block((x,0,-.007),(1.819,1.507,.014),buff if j%5 else clay)
   if not j%3:
    for s in [-1,1]:
     g.extrude([(2.089*s,-.426),(1.92*s,0),(2.089*s,.426),(2.253*s,0)],-.00879 if flush else 0,.009,h.brass,'XY')
     g.cyl((2.089*s,0,-.00464 if flush else .011),.066,.01,h.umber,22)
 for k in range(3):
  perimeter_at=[(4.18,.005,h.umber),(4.298,.004,h.brass),(4.354,.005,h.russet)][k]
  with g.xf((LX,LY,0)):
   perimeter(g,h,perimeter_at[0],-.018,perimeter_at[1]+.018,perimeter_at[2],(.076,.031,.018)[k],.166)
 for x in (10.964,11.136,11.585,11.704):g.block((x,0,-.02262 if flush else -.019),(.061,7.224,.046),h.bronze)
 g.finish()

def lantern(h):
 co=collection('Grove • low square lantern',False)
 g=Batch('Louvered step lantern',co,bv=.0041)
 cornice(g,(0,0,0),.271,.271,[(0,.101,h.bronze),(.053,.088,h.brass),(.071,.073,h.lime),(.141,.048,h.lime),(.352,.024,h.umber),(.381,.036,h.bronze),(.443,.073,h.brass),(.454,.073,h.forge),(.489,.019,h.umber)],.021)
 g.rounded((0,0,.624),(.304,.304,.263),.049,h.white)
 for t in range(4):
  with g.xf(r=t*pi/2):
   g.taper(.149,.137,.47,.78,.037,.049,.051,.061,h.bronze)
   for j in range(3):g.block((0,-.16,.53+.081*j),(.277,.026,.013),h.brass)
 cornice(g,(0,0,0),.303,.303,[(.742,.059,h.bronze),(.772,.074,h.brass),(.801,.052,h.forge),(.869,-.079,h.bronze),(.901,-.094,h.brass),(.918,-.094,h.bronze)],.017)
 g.finish()
 return co

def arc_wall(h,co,lam):
 # Central tower skirt: the dressed skin stands proud of the far model's stepped cylinders.
 g=Batch('Central spire • covered walks',co,bv=.007)
 for n in range(-6,7):
  r=n*tau/96;len0=tau*63.76/96
  with g.xf((97,0,-.5),r):
   for z0,z1,w,d,ma in [(.44,.615,63.98,.448,h.ink),(.615,.711,63.945,.413,h.brass),(.711,.936,63.84,.47,h.umber),(.936,1.113,63.78,.379,h.sand),(1.113,1.218,63.85,.468,h.bronze),(1.218,1.26,63.81,.393,h.brass)]:
    g.block((-w+d/2,0,(z0+z1)/2),(d,len0-.005,z1-z0),ma)
   for z,w,d,h0,ma in [(1.239,61.731,4.621,.093,h.lime),(1.342,58.611,1.52,.147,h.umber),(1.458,58.672,1.301,.088,h.brass),(2.183,58.196,.609,1.387,h.sand),(2.943,58.298,.765,.146,h.umber),(3.057,58.43,.783,.094,h.brass),(3.113,58.422,.579,.048,h.lime)]:
    g.block((-w,0,z),(d,w*tau/96-.016,h0),ma)
   with g.xf((-58.426,.0,2.19),-pi/2):
    nested(g,0,0,.0,3.546,1.161,[(0,.014,h.umber),(.054,.058,h.trim),(.112,.059,h.brass),(.145,.053,h.umber),(.207,.029,h.red)],radius=.093)
    for i in range(7):
     g.taper((i-3)*.447,-.069,-.354,.363,.046,.037,.046,.034,h.bronze)
   for s in (-1,1):
    g.block((-63.938,s*1.947,.804),(.113,.036,.463),h.umber)
   for z,w,d,h0,ma in [(3.178,56.834,3.409,.146,h.lime),(3.461,55.845,.809,.559,h.sand),(3.786,55.664,.611,.112,h.umber),(3.877,55.734,.71,.076,h.brass),(4.121,55.429,.936,.391,h.lime),(4.336,55.723,.82,.063,h.bronze),(4.482,55.334,.869,.204,h.lime),(4.582,55.247,.802,.111,h.sand),(4.669,55.563,.778,.144,h.brass),(4.996,54.021,3.241,.545,h.lime),(5.397,51.181,2.623,.558,h.sand),(5.62,51.33,2.774,.139,h.umber),(5.872,51.183,2.803,.387,h.sand),(6.106,51.198,2.907,.063,h.brass),(6.163,51.15,2.764,.073,h.bone)]:
    g.block((-w,0,z),(d,w*tau/96-.009,h0),ma)
   if abs(n)<=4:
    x=-63.356
    g.taper(x,1.859,1.247,2.036,.203,.248,.161,.196,h.sand)
    g.block((x,1.859,1.983),(.316,.336,.119),h.bronze)
    g.block((x,1.859,2.069),(.354,.377,.052),h.brass)
    for i in range(8):
     g.block((x+.047,(i-3.5)*.464,1.598),(.038,.026,.694),h.bronze)
    g.block((x,0,1.945),(.095,4.162,.051),h.brass)
   for z,w,d,h0,ma in [(6.198,46.97,6.968,.097,h.umber),(6.269,46.968,6.943,.053,h.lime),(6.614,40.708,.389,.72,h.umber),(7.022,40.813,.542,.086,h.brass),(8.53,40.752,.377,2.42,h.red),(9.754,40.611,.374,.112,h.bronze),(9.973,41.19,1.624,.287,h.sand),(10.209,41.54,1.936,.209,h.umber),(10.534,42.165,1.72,.44,h.lime),(10.842,42.247,1.606,.1,h.brass),(10.941,42.212,1.631,.124,h.bronze),(11.5,41.776,2.285,.991,h.lime),(12.093,41.836,2.219,.108,h.sand)]:
    g.block((-w,0,z),(d,w*tau/96-.011,h0),ma)
   for s in (-1,1):
    with g.xf((-41.073,s*.632,8.352),-pi/2):
     g.rounded((0,0,.094),(.927,.319,2.381),.192,h.umber,'XZ')
     g.rounded((0,-.159,.094),(.627,.051,2.131),.291,h.ink,'XZ')
     g.rounded((0,-.187,.094),(.515,.014,2.021),.225,h.screen,'XZ')
     for j in (-1,1):g.block((j*.186,-.204,.1),(.062,.07,2.014),h.brass)
 g.finish()
 # Freestanding brackets rise between the tower's actual expanding radial piers.
 g=Batch('Spire • base trim',co,bv=.017)
 for i in range(-2,3):
  with g.xf((97,0,-.5),(i-.5)*tau/27):
   with g.xf((-48.345,0,6.063),-pi/2):
    cornice(g,(0,0,0),2.793,2.627,[(0,.48,h.umber),(.172,.422,h.brass),(.246,.369,h.lime),(1.344,.186,h.sand),(1.632,.203,h.bronze),(1.816,.112,h.brass),(1.89,.124,h.lime),(2.161,.039,h.umber)],.085)
    g.taper(0,0,2.058,15.344,2.929,2.616,2.338,1.599,h.sand,0,10.165)
    for s in (-1,1):
     g.rod((s*1.188,-1.233,2.091),(s*.986,9.361,15.437),.147,h.umber,12)
     g.rod((s*1.126,-1.358,2.051),(s*.92,9.236,15.374),.042,h.brass,9)
 g.finish()
 # broad staircases rising to the first walk
 for s in (-1,1):
  cy=s*8.761
  g=Batch('Processional stair • tower',co,bv=.0062)
  for j in range(5):
   z1=(j+1)*.151
   x=31.161+j*.593
   g.block((x,cy,z1*.5-.01),(.592,6.217,z1),h.lime)
   g.block((x-.231,cy,z1-.012),(.124,6.207,.019),h.sand)
   g.block((x-.231,cy,z1-.002),(.046,6.207,.009),h.brass)
  for d in (-1,1):
   y=cy+d*3.313
   g.beam((30.849,y,.051),(33.653,y,.924),.602,.253,h.sand)
   g.beam((30.88,y,.149),(33.661,y,1.022),.613,.086,h.bronze)
   instance(lam,'Light / steps',(30.895,y,.217),co)
  g.finish()

def walkwall(h,co,lam):
 # West face of the training room and jambs of the opening, from outside.
 g=Batch('Training hall • outer skin',co,bv=.011)
 with g.xf((11.663,0,0),pi/2):
  for s in [-1,1]:
   g.block((s*6.788,-.122,4.178),(5.92,.223,8.33),h.lime)
   x=s*3.735
   g.taper(x,-.286,0,6.55,.414,.523,.684,.541,h.sand,.094*s)
   g.taper(s*3.72,-.394,.971,6.101,.137,.069,.154,.049,h.umber)
   g.rod((s*3.671,-.424,.773),(s*3.718,-.431,6.178),.02,h.brass,9)
   for z,w,d,m in [(.216,2.901,.432,h.umber),(.564,2.731,.287,h.sand),(.799,2.678,.152,h.brass),(3.694,2.597,5.634,h.lime),(6.211,2.83,.511,h.umber),(6.573,3.154,.241,h.bronze)]:
    g.block((s*6.515,-.124,z),(2*w,.222,d),m)
   nested(g,s*6.621,-.31,3.623,4.16,4.876,[(0,0,h.umber),(.096,.11,h.bronze),(.182,.147,h.brass),(.23,.11,h.umber),(.412,.011,h.sand)],radius=.671)
   with g.xf((s*6.62,-.34,3.636),(pi/2,0,0)):
    g.cyl((0,0,0),1.491,.071,h.red,64)
    wing(g,(0,0,.051),1.32,.038,h.brass,h.bone)
   cove(g,(s*4.131,-.446,3.433),.309,3.82,h.globe,h.umber,h.brass)
   g.taper(s*3.618,-.227,5.568,6.381,.121,.521,1.06,.531,h.lime,s*.076)
  for z,d,w,m in [(6.364,.287,.428,h.umber),(6.59,.218,.614,h.brass),(6.98,.683,.717,h.sand),(7.307,.081,.728,h.brass),(7.442,.18,.686,h.bronze),(7.924,.814,.62,h.lime),(8.429,.273,.872,h.umber),(8.67,.206,.981,h.sand),(8.87,.089,1.327,h.brass),(9.306,.789,1.073,h.sand),(9.77,.198,1.311,h.umber),(9.976,.127,1.438,h.brass),(10.58,1.213,1.106,h.lime),(11.238,.114,1.234,h.sand),(11.463,.282,1.349,h.bronze)]:
   g.block((0,.157,z),(20.771,w,d),m)
  inscription(g,(0,-.208,6.976),6.944,.32,.042,h.bronze,412,22)
  for i in range(-15,16):g.block((i*.635,-.28,8.022),(.253,.264,.867),h.red)
 g.finish()
 col=practice.practice_pier(h)
 for s in (-1,1):
  instance(col,'Door • court',(11.683,s*9.557,0),co,r=pi/2)
 for s in (-1,1):
  g=Batch('Rail • heights of the city',co,bv=.0062)
  # connect a slightly higher parapet over the public court to the service roof outside
  for j in range(11):
   x=11.74+j*2.158
   with g.xf((x,12.786*s,0),0 if s==1 else pi):
    for z,d,w,m in [(.132,.283,.631,h.umber),(.304,.092,.728,h.brass),(.547,.411,.683,h.sand),(.782,.063,.773,h.bronze),(.852,.099,.826,h.bone)]:
     g.block((0,0,z),(2.152,w,d),m)
    g.block((0,-.344,.542),(1.851,.031,.24),h.umber)
    for k in range(5):g.block((.327*(k-2),-.361,.549),(.057,.04,.234),h.bronze)
    for i in [-1,1]:g.block((.781*i,-.21,1.054),(.049,.041,.392),h.bronze)
    g.block((0,-.21,1.21),(2.159,.068,.048),h.brass)
    if j%2:instance(lam,'A light along the wall',(x+1.039,12.787*s,.906),co)
  g.finish()
 for x in [14.33,18.08,26.19]:
  for sy in (-1,1):
   g=Batch('Pilgrim • stone bench',co,bv=.011)
   with g.xf((x,sy*11.63,0)):
    for j in (-1,1):
     cornice(g,(j*.836,0,0),.224,.516,[(0,.061,h.umber),(.056,.043,h.brass),(.08,.034,h.lime),(.326,.001,h.umber),(.407,.047,h.bronze)],.018)
    g.rounded((0,0,.431),(2.71,.696,.114),.064,h.sand)
    for k in range(4):g.rounded((0,.153*(k-1.5),.502),(2.674,.136,.054),.023,h.walnut)
   g.finish()

def secondary_garden(h,co):
 # The foliage casting shadows back into the salle grows outside its north windows.
 m=surface('Bark • service court','#574943',.817,0,'bark_willow_02',1.416,.552,.013,scales=(1.58,1.64,.991))
 g=Batch('Betula • window espalier',co,bv=.0013)
 g.rounded((4.82,11.79,.057),(5.037,2.026,.542),.244,h.sand)
 g.rounded((4.82,11.79,.325),(4.719,1.721,.081),.324,h.ink)
 R=random.Random(11)
 vs=[];ds=[];bs=[];ls=[];colors=[]
 for i in range(3):
  z0=V((4.73+(i-1)*1.346,11.618,.356))
  stem=[z0,z0+V((-.2,0,.884)),z0+V((-.016,.046,1.048)),z0+V((.207,.068,1.59)),z0+V((.255,-.1,2.694)),z0+V((.528,.129,3.834))]
  for j,(p,q) in enumerate(zip(stem,stem[1:])):
   g.rod(p,q,.112/(1+j*.391),m,10,.112/(1+(j+1)*.391))
   if not j:continue
   for k in range(5):
    d=radial(k*2.39,R.uniform(-.377,.63));v=p.lerp(q,R.random())
    a=v+d*.78
    g.rod(v,a,.038,m,8,.021)
    for l in range(4):
     b0=a+radial(l*2.39,R.uniform(-.187,1.08))*.532
     g.rod(a,b0,.022,m,8,.007)
     for f in range(28):
      vs.append(tuple(a.lerp(b0,R.uniform(.336,1))))
      ds.append(tuple(radial(f*2.399,R.uniform(-.46,1.26))))
      bs.append(tuple(radial(f*2.399+pi/2,R.uniform(-.71,.81))))
      ls.append(R.uniform(.11,.317));colors.append(R.uniform(.223,.659))
 g.finish()
 spray(co,None,vs,ds,bs,ls,colors,False,True,'Window boughs')
def courtyard(h,a,v):
 co=collection('12    /    The old court')
 col=lantern(h)
 planter(h,co,v);flagging(h,co);fall(h,co,v,a.shot)
 if 'noarc' not in v:arc_wall(h,co,col)
 walkwall(h,co,col)
 if a.shot=='S12':secondary_garden(h,co)
 if 'noaug' not in v:
  panel(co,'Open arch • returning gold',(13.28,11.77,5.378),(23.93,.36,2.261),1.324,3.892,1029,'#ffbc70',76)
  panel(co,'Spill • pearl sky',(17.423,-4.457,6.79),(23.34,.46,3.48),5.346,7.199,186,'#8daaff',144)
  panel(co,'Low sun across the branches',(26.31,8.671,8.72),(22.89,-.174,5.091),2.081,4.112,639,'#ffb757',93)
 panel(co,'Tower return',(32.773,2.826,6.051),(22.77,.557,2.016),10.,7.44,822,'#ffe1b5',142)
 panel(co,'Open sky',(20.36,-.59,14.99),(20.854,.623,1.794),16.028,13.81,1172,'#94baff',135)
 if a.shot=='S13':panel(co,'Warm stone • bounce',(13.62,-4.682,3.533),(18.,1.226,1.141),3.261,3.524,77,'#ffdfa9',129,.38)
 if 'dry' not in v:
  haze(co,(29.25,0,8.72),(35.636,26.65,18.77),.00246,.479,'#dbdfde',0)
  motes(co,(11.47,-7.16,.24),(29.437,8.337,8.621),448,221,2.71)
def camera(a,v):
 co=collection('00   /   Garden • lenses')
 cam('Court • reverse',(35.618,4.96,4.196),(13.944,-2.459,3.084),24,co)
 cam('Court • wood',(20.763,-1.17,1.176),(24.1,.85,1.604),38,co)
 cam('Court • branches',(18.881,-2.885,6.181),(22.363,-4.468,6.185),37,co)
 cam('Court • drifts',(20.773,-4.697,.683),(22.713,-1.107,.275),46,co)
 cam('Court • approach',(13.049,9.927,2.546),(23.28,-.94,3.861),25,co)
 o=cam('XIII   /   gold and umber',(13.11,-10.94,2.322),(23.698,1.697,4.117),28,co,6.4,13.)
 if 'crane' in v:
  travel(o,[(0,(13.123,-8.584,1.133),(21.776,.867,3.412),12.34,23.6),(.449,(13.491,-10.281,1.443),(22.392,.121,4.108),13.56,22.96),(1,(14.944,-13.611,2.723),(22.636,-.014,4.391),15.274,21.95)])
 elif 'sweep' in v:
  travel(o,[(0,(13.261,-11.863,1.672),(22.345,.839,4.214),16.33,23.4),(.558,(13.753,-9.741,1.372),(22.968,.335,4.096),14.36,21.18),(1,(13.416,-8.111,1.108),(23.306,.31,3.821),12.35,19.975)])
 elif 'south' in v:
  travel(o,[(0,(13.793,11.06,3.821),(23.168,.08,3.462),12.86,26),(.51,(13.401,8.612,3.177),(23.216,-.631,3.875),12.43,24.8),(1,(13.161,6.193,2.83),(23.73,-.877,4.163),11.98,23.4)])
 elif 'backlit' in v:
  travel(o,[(0,(32.267,-11.036,2.67),(23.321,.689,3.742),13.03,26),(.51,(32.636,-7.752,2.479),(23.14,1.111,3.78),11.976,23.3),(1,(32.862,-4.279,2.133),(23.032,1.382,4.07),10.773,21)])
 else:
  travel(o,[(0,(13.06,-11.116,1.242),(23.462,.709,3.464),15.459,25.241),(.51,(13.354,-8.468,1.422),(23.128,.687,4.185),13.548,21.95),(1,(13.19,-5.833,1.564),(23.651,.714,4.674),12.611,19.75)])
 return o
def build(a):
 if a.shot=='S12':
  return practice.build(a)
 h=House();v=a.variant.split('+')
 practice.box(h,a,v)
 camera(a,v)
 if 'blank' not in v:departure(h,a,v)

def stow(a,q,f,alpha=1.,phase=0.):
 # The shut-off hilt is carried at the outer hip. Follow the surviving stride rather than the world.
 H=a.H
 wrist=q['arms']['R']
 pos=V(wrist['at'])
 pos+=V((-.013,-.033,-.026))*H
 aim=(.11,-.924,.52+.24*sin(phase+.21*f))
 grip0=hold(a,pos,aim,forward=(-.29,-.275,-1.),pole=(-.576,.495,-.514))
 if 'stride_arc' in wrist:
  grip0['arms']['R']['stride_arc']=wrist['stride_arc']
 if a.style.get('grasp') or 'stride_arc' in wrist:
  # Preserve the original step and attach the new, longer hilt to the solved palm.
  a.solve(arms={'R':grip0['arms']['R']},**{k:q[k] for k in ('hip','chest','pelvis')})
  grip0['prop'].translation+=a.anchors['R']-grip0['arms']['R']['at']
 q['arms']['R']=grip0['arms']['R'];q['prop']=grip0['prop']
 # In the last part of the arc the blade handle is already under the belt hook.
 if alpha<1.:
  at=V((-.117,-.043,.539))*H+q['pelvis']
  rot=euler(q['hip'])@qq(X,-12.)
  locked=basis(at,rot)
  q['prop']=locked.lerp(q['prop'],alpha)
def departure(h,a,v):
 co=collection('41   /   Out into the air')
 if a.shot=='S12':
  roster=[('Sora',7.956,.163,93.5,1.132,8,14.236),('Kei',7.051,1.213,88.5,1.011,4,11.44),('Rani',6.352,2.099,90.9,.984,8,11.717),('Issa',5.871,2.781,91,1.058,3,14.47)]
  for i,(name,x,y,w,speed,ph,period) in enumerate(roster):
   kid=name in ('Rani','Kei')
   ob=Actor(name,co,(x,y,.002),w,lod=0 if i<=1 else 1,prop='idle' if kid else None,grasp=kid and 'grasp' in v)
   if kid:practice.training_guard(ob)
   def look(q,t,f):
    watch=step(f,10,60)
    turn=step(f,42,68)*step(f,94,71)
    u=sin((f-ph)*pi/period)
    q['head']=(-3.-12.11*watch+2.664*i,1.379*u,2+6*watch+turn*(39 if not kid else -26))
    if name=='Sora':q['head']=(-3.-3.1*watch+turn*13,1.234*u,14.7+turn*26)
    q['express']=facecue(f,[39+i*16],smile=.09)
    if 'traverse' in v:
     from cast.classroom import walking
     walking(ob,q,f,kid)
    if kid:stow(ob,q,f,phase=ph)
   walk(ob,phase=ph,stepframes=period,speed=speed,acting=look,every=1 if ob.style.get('grasp') else 2)
   if ob.style.get('grasp'):
    from cast.pressure import fitwrap
    fitwrap(ob,sides=SIDES[:1])
 else:
  roster=[('Sora',16.705,1.093,11.,1.057,4.02,14.201,-3.23),
          ('Kei',18.221,2.464,6.7,1.032,8.31,11.91,-2.217),
          ('Rani',17.243,2.917,3.43,1.006,2.67,11.421,-3.938),
          ('Milo',16.257,3.826,9.241,.914,6.1,12.097,-2.091),
          ('Issa',16.977,5.158,7.13,.98,2.091,14.83,-2.476)]
  if 'braid' in v:
   # Lead the right-hand pair around the tree. The others leave space for the master.
   delta=[(-.305,.287,-.139,0.),(.214,-.317,-.68,.143),(-1.153,-.159,5.87,.044),(-1.178,.04,2.46,.079),(-2.667,-.478,5.343,.106)]
   roster=[(n,x+dx,y+dy,w+dw,s,p,T,a+da) for (n,x,y,w,s,p,T,a),(dx,dy,dw,da) in zip(roster,delta)]
  for i,(name,x,y,w,speed,ph,period,arc) in enumerate(roster):
   kid=name in ('Rani','Kei','Milo')
   ob=Actor(name,co,(x+.655,y+.941,.00064 if 'inlaid' in v else .0),w,lod=1,prop='idle' if kid else None,grasp=kid and 'grasp' in v)
   if kid:practice.training_guard(ob)
   def look(q,t,f):
    watch=step(f,27,54)*step(f,119,91)
    turn=step(f,62,88)*step(f,125,98)
    b=sin((f-ph)*pi/period)
    if i==1:
     w0=step(f,16,47)
     pivot=12.638*w0
     q['head']=(-1.3-35.766*w0+19.713*step(f,82,126),b*.831+1.733*w0,4.472+42.4*w0+4.692*turn)
     q['gaze']=(-1.3-3*w0,5.7*w0)
     q['chest']=tuple(q['chest'][j]+(-5.*w0,1.316*w0,pivot)[j] for j in range(3))
    elif i==0:
     q['head']=(1.347+watch*8.-6.17*turn,b*.9,3.2+watch*50.1)
     q['chest']=tuple(q['chest'][j]+(0,1.,31.*watch)[j] for j in range(3))
     q['gaze']=(.6,step(f,20,32)*step(f,108,97)*6.3)
    elif i==2:
     q['head']=(-2.94-7.17*turn,1.139*b,-13.33+34.8*turn)
    elif i==3:q['head']=(2.+turn*6.,1.344*b,14.11+turn*24.59)
    elif i==4:q['head']=(8.594-9.63*watch,2.*b,4.53+watch*26.2)
    q['express']=facecue(f,[24+14*i],smile=.067+.13*turn)
    if 'traverse' in v:
     from cast.classroom import walking
     walking(ob,q,f,kid)
    if kid:stow(ob,q,f,phase=ph)
   walk(ob,phase=ph,stepframes=period,speed=speed,turn=arc,acting=look,every=1 if ob.style.get('grasp') else 2)
   if ob.style.get('grasp'):
    from cast.pressure import fitwrap
    fitwrap(ob,sides=SIDES[:1])

