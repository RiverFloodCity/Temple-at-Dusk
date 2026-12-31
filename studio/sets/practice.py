"""The western salle, opening directly onto the old tree court."""
from lib.masonry import *
from lib.lookout import *
from cast.motion import *
from cast.props import *
from types import SimpleNamespace
ORIGIN=(-97,0,442.20)
XH=10.83;YH=9.63;CORN=2.53
SPR=8.392
GATE=7.28
PUPILS=[('Kei',0.,-1.427,-2,'blue'),('Milo',3.779,-1.72,-7,'jade'),('Rani',-3.93,-1.55,12,'teal'),('Pell',-4.052,2.529,7,'jade'),('Nima',-.229,2.552,1,'teal'),('Tero',3.842,2.387,-9,'blue')]
def places():
 if 'eastlight' not in sc().get('Variant','').split('+'):return PUPILS
 shift=((0.,0.,0.),(-.316,.238,0.),(0.,0.,0.),(-.463,-.503,0.),(.721,.295,-6.),(.346,.152,-8.))
 if 'pivot' in sc().get('Variant','').split('+'):
  shift=((0,0,0),(-.363,.309,0),(0,0,0),(-.588,-.497,0),(.81,.307,-7),(.393,.145,-9))
 if 'chalk' in sc().get('Variant','').split('+'):
  shift=((0,0,0),(-.316,.247,0),(0,0,0),(-.525,-.489,0),(1.317,.278,-8),(.548,.184,-12))
 return [(n,x+dx,y+dy,a+az,c) for (n,x,y,a,c),(dx,dy,az) in zip(PUPILS,shift)]
def dojo_floor(h,co):
 # Facing inserts are flush, and a single controlled layer is visible at each radius.
 flush='inlaid' in sc().get('Variant','').split('+')
 g=Batch('Parquet de pierre • movement floor',co,bv=.0026)
 g.block((0,0,-.241),(21.93,19.76,.323),h.slate)
 for x in range(-6,6):
  for y in range(-6,6):
   if hypot(max(0,abs(x+.5)-.5)*1.821,max(0,abs(y+.5)-.5)*1.627)<7.75 and hypot((abs(x+.5)+.5)*1.821,(abs(y+.5)+.5)*1.627)<7.76:continue
   m=h.ochre if (x+3*y)%7==2 else h.tile
   floortile(g,(x+.5)*1.821,(y+.5)*1.627,-.0044,1.821,1.627,m,.103,.007)
 for s in [-1,1]:
  for i,r in enumerate([8.713,8.789,9.068]):
   g.block((0,s*r,-.0013),(18.281,[.026,.068,.191][i],.008),[h.brass,h.russet,h.slate][i])
   g.block((s*(r+1.11),0,-.00364 if flush else -.0013),([.026,.068,.191][i],16.114,.008),[h.brass,h.russet,h.slate][i])
 g.cyl((0,0,-.048),7.99,.081,h.ink,160,False)
 g.finish()
 hone=.051 if 'honed' in sc().get('Variant','').split('+') else .0
 if 'nacre' in sc().get('Variant','').split('+'):hone=.072
 elm=stone('Clay • hand scuffed','#b99270',.309+hone,'concrete_floor_worn_001',4.09,.171,.176,True)
 man=stone('Sand • hand scuffed','#b08b68',.29+hone,'marble_01',6.24,.155,.162,True)
 edge=stone('Iron • hand scuffed','#7f4736',.337+.67*hone,'granite_tile_03',4.07,.196,.17,True)
 g=Batch('Solar compass • radial floor cuts',co)
 ringfloor(g,(0,0,0),[(.002,h.slate),(.36,h.brass),(.385,h.umber),(.522,h.russet),(.728,h.brass),(.741,man),(2.155,h.ochre),(2.172,h.brass),(2.192,man),(4.47,h.umber),(4.493,edge),(4.585,h.brass),(4.604,h.umber),(4.625,man),(6.379,h.brass),(6.39,h.russet),(6.56,h.umber),(6.591,h.brass),(6.62,edge),(7.183,h.slate),(7.246,h.brass),(7.319,h.slate),(7.446,h.ochre),(7.831,h.brass),(7.877,h.umber),(7.99,None)],160)
 for lo,hi,n,off in [(.752,2.14,12,0),(2.203,4.452,18,pi/18),(4.648,6.378,24,0)]:
  fantrim(g,(0,0,0),lo,hi,-.02175,n,[elm,man,man,elm,man],off,gap=.0053,steps=12)
 for i in range(24):
  with g.xf(r=i*tau/24):
   for s in (-1,1):
    path=[(s*u,r) for u,r in [(0.,6.688),(.664,6.966),(.706,7.069),(.176,6.888),(.062,7.11),(.032,7.132)]]
    g.extrude(path,-.008,.0098,h.ochre if i%3 else h.brass,'XY')
   g.cyl((0,6.891,.0016),.048,.002,h.umber,16)
   if i%3==0:
    g.block((0,7.661,.0009),(.119,.086,.003),h.slate)
    g.block((0,7.661,.0023),(.055,.018,.001),h.amber)
   with g.xf(r=pi/24):
    for j in range(-2,3):g.block((j*.023,6.933,.0007),(.007,.255-abs(j)*.034,.002),h.umber)
 wheel(g,(0,0,.001),.339,.002,h.brass,h.bronze,12,False)
 # Individual childhood practice stations. Incomplete arcs, with toe lines and level marks.
 if 'chalk' in sc().get('Variant','').split('+'):
  from sets.orbit import marks
  marks(g,h,places());g.finish();return
 for _,x,y,az,col in places():
  with g.xf((x,y,.0017),rad(az)):
   for r0,w,a in [(1.364,.013,.07),(1.396,.024,.136),(.982,.008,.263)]:
    for j in range(4):g.band((0,0,0),r0,r0+w,.0024,h.russet if r0<1.39 else h.umber,27,False,pi*j/2+a,pi/2-2*a)
   for i in range(4):
    with g.xf(r=pi*i/2):
     g.extrude([(0,-1.47),(.062,-1.383),(0,-1.202),(-.062,-1.383)],-.001,.0023,h.bronze,'XY')
     g.cyl((0,-1.38,.0011),.022,.002,h.brass,12)
     g.block((0,.856,.001),(.233,.018,.0013),h.umber)
     g.block((0,.86,.001),(.022,.181,.0013),h.umber)
 g.finish()
def practice_pier(h):
 co=collection('School • battered pilaster',False)
 g=Batch('Shoulders • red ochre and cream',co,bv=.011)
 cornice(g,(0,0,0),.916,1.056,[(0,.344,h.ink),(.143,.346,h.bronze),(.181,.342,h.umber),(.229,.312,h.sand),(.37,.296,h.lime),(.431,.266,h.umber),(.469,.265,h.brass),(.489,.251,h.sand),(.903,.166,h.umber),(1.071,.179,h.bronze),(1.122,.17,h.sand),(1.219,.12,h.lime),(3.421,.071,h.lime),(3.442,.062,h.umber),(3.466,.075,h.lime),(5.498,.014,h.lime),(5.524,.008,h.umber),(5.541,.016,h.lime),(7.317,-.025,h.umber),(7.464,.03,h.bronze),(7.546,.155,h.lime),(7.667,.173,h.sand),(7.819,.219,h.brass),(7.859,.276,h.red),(8.079,.357,h.red),(8.191,.387,h.umber),(8.266,.404,h.bronze),(8.327,.391,h.lime),(8.456,.418,h.umber)],.061,3)
 for s in [-1,1]:
  g.taper(.353*s,-.611,1.193,7.368,.123,.197,.113,.099,h.red,-s*.054,.103)
  g.rod((.314*s,-.716,1.195),(.266*s,-.555,7.421),.015,h.brass,10)
  g.rod((.411*s,-.715,1.172),(.347*s,-.562,7.418),.013,h.bronze,9)
 g.taper(0,-.597,1.02,7.57,.531,.144,.464,.092,h.sand,0,.064)
 g.rounded((0,-.704,.869),(.549,.153,.466),.047,h.bronze,'XZ')
 with g.xf((0,-.772,.882),(pi/2,0,0)):
  g.cyl((0,0,0),.159,.056,h.umber,30)
  wing(g,(0,0,.041),.116,.012,h.brass,h.lime)
 # Raised navigation lights
 for j,z in enumerate([1.291,6.884]):
  low=(j==0 and 'louvers' in sc().get('Variant','').split('+'))
  bulb=emit('School • amber night lamp','#fea466',.718) if low else h.globe
  cove(g,(0,-.718 if j==0 else -.592,z),.243 if low else .289,.493,bulb,h.trim,h.brass)
  if low:
   for k in range(-3,4):
    with g.xf((0,-.781,z+k*.056),(.465,0,0)):
     g.block((0,0,0),(.227,.038,.012),h.bronze)
     g.block((0,-.019,0),(.212,.004,.009),h.umber)
  else:
   for k in range(3):
    g.block((0,-.774 if j==0 else -.651,z+(k-1)*.109),(.268,.032,.019),h.bronze)
 for s in [-1,1]:
  for k in range(4):
   g.taper(s*(k+.5)*.166,-.813,7.868,8.164,.078,.081,.124,.226,h.bronze)
 g.finish()
 return co
def dojo_window(h):
 co=collection('Solar window • one embrasure',False)
 selection=sc().get('Variant','').split('+')
 if 'leaded' in selection:
  from sets.reedglass import insert
  insert(h,co,selection)
 g=Batch('School lights • sunbreaks',co,bv=.008)
 # broad first tier of unshaded lights, then a row of horizontal brise-soleil panels
 g.block((0,0,.33),(5.617,1.09,.66),h.lime)
 g.block((0,-.048,.67),(5.63,1.302,.134),h.bronze)
 g.block((0,-.124,.75),(5.67,1.43,.102),h.sand)
 g.block((0,-.514,.443),(5.427,.187,.294),h.umber)
 for s in [-1,1]:
  g.taper(s*2.578,.04,.771,7.833,.543,.587,.912,.774,h.sand,-s*.173,0)
  g.rod((s*2.248,-.286,.796),(s*1.892,-.336,7.628),.093,h.bronze,14)
  g.rod((s*2.221,-.339,.783),(s*1.857,-.376,7.601),.036,h.brass,10)
  g.rod((s*1.761,-.083,.76),(s*1.511,-.083,7.631),.061,h.trim,10)
  g.rod((s*1.698,-.069,.76),(s*1.442,-.069,7.631),.024,h.copper,9)
  for x in (.811,):
   g.block((s*x,.067,4.123),(.041,.146,6.798),h.bronze)
 for z,w,d,h0,m in [(.969,5.31,.151,.048,h.trim),(3.441,5.28,.176,.044,h.bronze),(3.506,5.356,.134,.02,h.copper),(6.16,4.962,.217,.104,h.trim),(6.25,4.962,.189,.061,h.brass),(7.597,5.441,.423,.222,h.bronze),(7.879,5.718,.634,.394,h.red),(8.213,5.719,.726,.348,h.umber),(8.393,5.738,1.15,.185,h.bronze)]:
  g.block((0,-.052,z),(w,d,h0),m)
 for i in range(7):
  with g.xf((0,.182,6.331+i*.181),(.37,0,0)):
   g.block((0,0,0),(4.82,.296,.075),h.copper)
   g.block((0,-.143,.008),(4.716,.028,.078),h.brass)
 for s in (-1,1):
  for k in range(5):g.block((s*(.517+k*.211),-.131,5.892),(.027,.117,.537-.065*(k%4)),h.brass)
  with g.xf((s*1.27,-.084,6.076),(.0,0,.0)):
   g.beam((-.461,0,0),(0,0,-.377),.041,.079,h.bronze)
   g.beam((0,0,-.377),(.461,0,0),.041,.079,h.bronze)
 # lower safety rails are recessed into the opening
 for i in range(8):
  x=(i-3.5)*.58
  g.block((x,-.479,1.03),(.036,.082,.513),h.bronze)
 g.block((0,-.489,1.272),(4.99,.091,.071),h.brass)
 g.finish()
 return co
def cellier(h):
 co=collection('Practice • equipment press',False)
 g=Batch('Rack • chambers',co,bv=.0059)
 g.rounded((0,0,1.417),(3.683,.514,2.834),.075,h.umber,'XZ')
 nested(g,0,-.27,1.443,3.62,2.696,[(0,0,h.red),(.043,.077,h.brass),(.066,.081,h.bronze),(.207,.069,h.walnut),(.279,0,h.walnut)],radius=.291)
 g.rounded((0,-.292,1.481),(3.041,.126,2.215),.147,h.ebony,'XZ')
 g.block((0,-.437,.699),(3.082,.414,.117),h.bronze)
 fitted='batten' in sc().get('Variant','').split('+')
 for z in ((1.145,1.867,2.176) if fitted else (1.137,1.799,2.176)):
  g.block((0,-.387,z),(3.078,.114,.079),h.forge)
  g.block((0,-.453,z+.022),(3.078,.014,.009),h.brass)
 if fitted:
  from atelier.batten import slots
  slots(g,co,h,'restrained' in sc().get('Variant','').split('+'))
 else:
  for i in range(11):
   x=(i-5)*.26
   for z in (1.145,1.867):
    g.rounded((x,-.494,z),(.186,.166,.066),.016,h.trim)
    g.block((x,-.578,z),(.062,.011,.014),h.jade if (i*7+int(z*3))%5 else h.amber)
   if i%4==0 or i==7:continue
   with g.xf((x,-.554,.794)):
    g.lathe((0,0,0),[(.048,0),(.051,.114),(.031,.147),(.029,.247),(.038,.269),(.038,.488),(.028,.514),(.021,1.246),(.04,1.261),(.044,1.409),(.035,1.446)], [h.forge,h.brass,h.steel,h.bronze,h.trim,h.bronze,h.copper,h.brass,h.umber,h.brass],16)
    for j in range(7):g.hoop((0,0,.312+j*.019),.037,.003,h.steel,14,5)
    g.oval((0,0,1.465),.041,h.sand,14,8)
 for x in (-1.171,-.541,.352,.778):
  g.rounded((x,-.417,.48),(.371,.186,.283),.039,h.forge,'XZ')
  g.block((x,-.528,.508),(.171,.039,.042),h.steel)
  g.block((x,-.551,.435),(.117,.014,.022),h.brass)
 inscription(g,(0,-.331,2.61),1.739,.119,.011,h.brass,92,11)
 g.finish()
 return co

def flared_door(h,co,shot):
 # West face; both leaves run all the way into wall pockets.
 g=Batch('Through to the old tree • returns',co,bv=.012)
 with g.xf((XH,0,0),-pi/2):
  for s in [-1,1]:
   g.block((s*5.614,-.127,4.119),(3.961,.397,8.624),h.sand)
   g.block((s*5.637,-.267,3.856),(3.484,.129,6.846),h.red)
   for z,dz,ma in [(.179,.358,h.ink),(.616,.613,h.lime),(1.01,.183,h.bronze),(7.558,.63,h.umber),(7.993,.181,h.brass),(8.181,.155,h.umber)]:
    g.block((s*5.633,-.456,z),(4.393,.562,dz),ma)
   for j in [-1,1]:
    x=s*(5.672+j*.771)
    g.taper(x,-.37,1.12,7.138,1.358,.206,1.22,.093,h.umber)
    nested(g,x,-.468,4.179,1.087,5.324,[(0.,0,h.bronze),(.043,.037,h.brass),(.084,.031,h.trim),(.121,.004,h.umber)],radius=.439)
    with g.xf((x,-.475,4.18),(pi/2,0,0)):
     for k in [-2,-1,0,1,2]:
      z=k*.883
      g.extrude(leafpath(0,z-.312,.581,.764),0,.034,h.sand,'XY')
      g.extrude(leafpath(0,z-.249,.407,.517),.034,.013,h.brass,'XY')
      g.block((0,z-.087,.052),(.032,.481,.012),h.bronze)
   x=s*3.763
   g.taper(x,-.263,.0,6.328,.53,.819,.53,.797,h.lime,-.19*s)
   for i,(u,ma) in enumerate([(-.235,h.bronze),(-.163,h.brass),(.18,h.umber)]):
    g.taper(x+s*u,-.642,.0,6.381,.06,.061,.06,.061,ma,-.196*s)
   g.taper(s*3.32,-.249,5.4,6.681,.226,.76,1.087,.77,h.umber,.13*s)
   with g.xf((s*3.823,-.684,1.284)):cove(g,(0,0,0),.236,.477,h.globe,h.trim,h.brass)
  g.block((0,.156,7.361),(8.32,.653,2.31),h.red)
  for z,dz,w,d,m in [(6.292,.133,6.921,.433,h.trim),(6.462,.202,7.191,.517,h.brass),(6.661,.196,7.721,.664,h.umber),(6.81,.108,8.352,.69,h.lime),(7.914,.118,8.121,.672,h.bronze),(8.164,.37,8.731,.518,h.umber)]:
   g.block((0,-.31,z),(w,d,dz),m)
  for s in (-1,1):
   for i in range(9):
    g.taper(s*(.671+i*.327),-.407,6.94,7.742,.14,.166,.193,.218,h.bronze,s*.173)
  with g.xf((0,-.56,7.339),(pi/2,0,0)):
   g.cyl((0,0,0),.747,.21,h.umber,48)
   g.band((0,0,.127),.619,.689,.067,h.brass,48)
   wing(g,(0,0,.121),.563,.054,h.brass,h.bronze)
  for j,ma in enumerate([h.brass,h.gap,h.trim,h.bronze,h.gap,h.trim,h.brass]):
   g.block((0,-.113+.054*j,-.00158 if 'inlaid' in sc().get('Variant','').split('+') else .002),(7.327,.047,.004),ma)
 g.finish()
 for s in (-1,1):
  g=Batch('Courtyard • sunlight leaf',co,bv=.006)
  with g.xf((0,0,0),-pi/2):
   g.block((s*1.93,0,3.156),(3.853,.326,6.312),h.forge)
   for face in [-1,1]:
    with g.xf(r=0 if face==1 else pi):
     x=s*1.79*face
     g.block((x,-.168,3.181),(3.371,.082,6.113),h.red)
     nested(g,x,-.215,3.179,3.229,5.956,[(0,0,h.umber),(.067,.047,h.brass),(.096,.047,h.bronze),(.154,.006,h.umber)],radius=.429)
     for i in range(-3,4):
      xx=x+i*.344
      g.rounded((xx,-.231,3.171),(.274,.036,4.895-.367*abs(i)),.132,h.umber,'XZ')
      g.rounded((xx,-.264,3.171),(.131,.022,4.578-.487*abs(i)),.063,h.brass,'XZ')
     g.block((s*.051*face,-.183,3.16),(.062,.124,6.257),h.bronze)
  o=g.finish()
  if shot=='S12':
   for f,t in [(1,.044),(12,.081),(24,.245),(52,.833),(67,.996),(73,1),(120,1)]:
    key(o,'location',f,(XH+.513,-s*3.784*t,0))
  else:o.location=(XH+.513,-s*3.784 if shot=='S13' else 0,0)
def walls(h,co,shot):
 col=practice_pier(h)
 win=dojo_window(h)
 training=cellier(h)
 # Four robust corner anchors.
 g=Batch('Training gallery · chamfered corners',co,bv=.012)
 for s in (-1,1):
  for j in (-1,1):
   x=s*(XH-CORN*.5)
   y=j*(YH-CORN*.5)
   r=-atan2(s,j)
   with g.xf((x,y,0),r):
    g.block((0,.466,4.127),(3.936,1.134,8.541),h.sand)
    g.block((0,.014,4.139),(3.65,.494,8.452),h.umber)
    g.block((0,-.244,4.052),(3.04,.177,7.323),h.red)
    for k in range(-3,4):
     g.taper(k*.377,-.321,.431,7.617,.184,.241,.094,.077,h.umber)
    for z,d,w,m in [(.205,.41,4.,h.ink),(.579,.316,3.87,h.lime),(.77,.093,3.69,h.bronze),(7.64,.491,3.76,h.lime),(7.955,.113,3.867,h.brass),(8.244,.493,4.08,h.umber)]:g.block((0,-.294,z),(w,.686,d),m)
    with g.xf((0,-.548,5.39),(pi/2,0,0)):
     g.cyl((0,0,0),1.167,.24,h.trim,60)
     g.cyl((0,0,.117),1.053,.156,h.red,60)
     wheel(g,(0,0,.216),.963,.053,h.brass,h.bronze,12)
    if 'linen' in sc().get('Variant','').split('+'):
     from sets.reedglass import wall_light
     wall_light(h,g)
    else:cove(g,(0,-.437,2.503),.524,2.462,h.globe,h.bronze,h.brass)
   panel(co,'Cast light • corner',(x-s*.68,y-j*.68,2.51),(0,0,1.2),.45,2.284,21.,'#ffb765',119)
 g.finish()
 # Three full height windows on the sunset side.
 for i in range(3):
  x=(i-1)*5.534
  instance(win,'Sun court • light',(x,YH,0),co)
 for i in range(4):
  x=(i-1.5)*5.534
  for s in [-1,1]:
   instance(col,'Piers of the morning',(x,s*YH,0),co,r=0 if s==1 else pi)
 for s in [-1,1]:
  for j in [-1,1]:instance(col,'Piers of the afternoon',(s*XH,j*(YH-CORN),0),co,r=-s*pi/2)
 instance(col,'West window • division',(-XH,0,0),co,r=pi/2)
 for s in [-1,1]:
  instance(win,'West • light',(-XH,s*3.55,0),co,r=pi/2,s=(1.283,1,1))
 # Exercise paraphernalia and the training entrance
 g=Batch('Wall • inner bearing',co,bv=.0086)
 with g.xf((0,-YH,0),pi):
  g.block((0,.324,4.166),(16.91,.911,8.48),h.lime)
  for j in (-1,1):
   x=j*5.534
   for z,d,m in [(.138,.276,h.umber),(.55,.55,h.lime),(.869,.167,h.brass),(1.194,.481,h.red),(4.34,5.839,h.sand),(7.69,.862,h.red),(8.221,.295,h.umber)]:
    g.block((x,-.16,z),(5.621,.496,d),m)
   for i in range(-3,4):
    t=x+i*.623
    g.taper(t,-.447,3.184,7.527,.492,.123,.33,.113,h.lime)
    g.rod((t,-.534,3.37),(t,-.529,7.426),.027,h.umber,10)
   with g.xf((x,-.542,5.493),(pi/2,0,0)):
    g.cyl((0,0,.041),1.529,.169,h.umber,60)
    g.band((0,0,.128),1.295,1.427,.089,h.brass,64)
    wing(g,(0,0,.16),1.16,.046,h.brass,h.bone)
  g.block((0,-.251,3.163),(4.882,.606,6.326),h.umber)
  for s in [-1,1]:
   g.block((s*1.056,-.62,2.839),(2.066,.246,5.701),h.trim)
   plate(g,s*1.051,-.737,2.812,1.911,5.313,h.walnut,h.brass,h.umber,.074,.33)
   g.block((s*.114,-.775,2.816),(.069,.087,5.53),h.brass)
   cove(g,(s*2.274,-.542,2.72),.274,3.781,h.white,h.trim,h.bronze)
  with g.xf((0,-.527,6.552),(pi/2,0,0)):wheel(g,(0,0,0),.756,.057,h.brass,h.red,12)
 g.finish()
 for s in [-1,1]:
  instance(training,'Sparring equipment',(5.534*s,-YH+.677,0),co,r=pi)
  g=Batch('Settle • gallery seat',co,bv=.012)
  with g.xf((XH-1.015,5.538*s,0),-pi/2):
   for j in [-1,1]:g.taper(j*.771,0,0,.443,.321,.427,.249,.473,h.umber)
   g.rounded((0,0,.418),(2.13,.621,.088),.056,h.walnut)
   g.rounded((0,0,.5),(2.05,.592,.099),.044,h.padding)
  g.finish()
 flared_door(h,co,shot)

def dojo_roof(h,co):
 g=Batch('Hall • chamfered tie beams',co,bv=.018)
 for s in (-1,1):
  for i in (0,1):
   with g.xf(r=i*pi/2):
    span=2*(XH if not i else YH)
    edge=(YH if not i else XH)
    for z,w,d,m in [(8.461,1.256,.37,h.umber),(8.708,1.556,.174,h.lime),(8.899,1.847,.188,h.brass),(9.123,2.469,.232,h.red),(9.346,2.758,.291,h.bronze),(9.71,2.993,.445,h.umber)]:
     g.block((0,edge*s,z),(span,w,d),m)
    for k in range(-14,15):
     g.block((k*.535,s*(edge-1.403),9.209),(.171,.292,.367),h.sand)
    g.block((0,s*(edge-1.538),9.371),(span-.8,.068,.047),h.globe)
 g.block((0,0,10.749),(XH*2+1,YH*2+1,.63),h.sand)
 g.finish()
 g=Batch('Hall • lotus ceiling')
 for r,w,d,z,m in [(9.455,.466,.538,9.938,h.red),(9.026,.24,.425,9.76,h.umber),(8.807,.102,.204,9.624,h.brass),(8.658,.097,.298,9.554,h.umber),(8.527,.09,.175,9.482,h.white),(8.347,.066,.098,9.581,h.brass),(6.957,.191,.238,9.744,h.bronze),(6.711,.071,.128,9.721,h.brass),(4.783,.269,.242,10.03,h.red),(4.538,.123,.213,9.83,h.brass),(4.353,.086,.136,9.848,h.wick),(3.561,.258,.317,9.613,h.umber),(3.273,.092,.289,9.568,h.bronze)]:
  g.band((0,0,z),r-w,r,d,m,128)
 g.lathe((0,0,0),[(8.51,9.603),(4.607,10.272),(3.542,9.858),(3.316,10.404),(4.628,10.423),(9.213,10.416)],h.sand,128,True,False,True)
 for i in range(48):
  with g.xf(r=i*tau/48):
   g.beam((0,4.553,10.078),(0,8.546,9.514),.161 if i%4==0 else .081,.223,h.red if i%4==0 else h.umber)
   g.beam((0,4.512,9.976),(0,8.507,9.421),.042,.063,h.brass)
   g.beam((0,3.424,9.702),(0,4.517,9.968),.112,.178,h.bronze)
   if i%4==2:
    g.rod((0,3.541,9.686),(0,8.604,9.453),.039,h.bronze,8)
   g.block((0,3.411,9.481),(.121,.34,.262),h.brass)
 g.cyl((0,0,10.166),3.453,.097,h.globe,80)
 with g.xf((0,0,9.997),(pi,0,0)):
  wheel(g,(0,0,0),3.211,.197,h.bronze,h.umber,16)
 g.finish()
def light_dojo(co,shot,v):
 sc().cycles.max_bounces=5;sc().cycles.diffuse_bounces=2
 side='slant' in v
 if side and 'nacre' in v:
  skyday(co,-35.6,7.416,8.23,'copper','#ffca8d',.127,.734,ambient=('#6897de',.298),soft=.633,drama=.813)
 elif side:
  skyday(co,-35.6,7.416,9.763,'copper','#ffca8d',.121,.767,ambient=('#6897de',.284),soft=.578,drama=.813)
 elif 'strip' in v:
  skyday(co,-32.15,4.92,5.03,'copper','#ffbb77',.106,.83,ambient=('#698fd7',.244),soft=.829,drama=.835)
  O=V((-.183,.367,.0))+sunvec(-30.15,14.6)*34.8
  pool(co,'Last window • reflected line',O,(.37,-.468,.32),79421,'#ffd397',19.71,.69,.142)
 else:skyday(co,-32.15,4.92,8.83,'copper','#ffbb77',.133,.83,ambient=('#698fd7',.26),soft=.829,drama=.835)
 if shot=='S10' and 'returning' in v:
  panel(co,'Ochre • last return of the sun',(4.243,-6.198,3.717),(-3.331,-.72,1.034),2.414,1.841,26.8 if 'honey' in v else 201,'#ffe0bf',83,.422)
  panel(co,'The lower glass • blue return',(.683,-4.383,4.893),(3.172,-1.678,1.056),5.336,2.741,29.61 if 'honey' in v else 162,'#9dbeed',124,.381)
 if shot=='S10':
  fence=V((-4.704,7.792,2.857))
  panel(co,'East • last daylight',fence,(1.61,-1.336,.43),4.425,.68,326,'#ffb872',92,.26)
 if shot=='S11':
  if 'shard' in v or 'mica' in v:
   strong='mica' in v
   # A strip of skylight between the warm west bay and its reflected band in the stone.
   # Keep the lower reflection warm and very narrow at the eyeline.
   panel(co,'Clerestory • glint over the eyebrow',(.343,-1.906,1.659),(.969,-1.074,1.612),.334,.172,1.26 if strong else .549,'#dce5f6',49)
   panel(co,'Returned in the pupil • gilded lower sill',(.281,-.802,1.46),(.966,-1.08,1.566),.162,.027,.091 if strong else .053,'#fff1d5',45)
  if 'reed' in v:
   # Light returned into the sockets from the pale floor and facing windows.
   panel(co,'Paper • on the floor',(.194,-1.796,1.461),(.931,-1.082,1.63),.47,.276,.128,'#ffddc4',58,.478)
   panel(co,'Sky • classroom',(.202,-2.042,2.117),(.929,-1.074,1.605),.854,.569,1.311,'#c4dcff',87,.33)
  elif 'spun' in v:
   panel(co,'Stole • cold return',(.052,-1.948,1.832),(.949,-1.087,1.639),1.16,.631,6.96,'#bfdbff',62,.405)
   panel(co,'Reflection off the blade fitting',(-.326,-1.767,1.169),(.913,-1.121,1.657),.468,.183,1.286,'#fce9d1',27,.669)
  panel(co,'Reflected sun • edge',(-1.91,.764,1.677),(.089,-1.432,1.181),.41,1.543,71,'#ffad66',81,.416)
  panel(co,'West return • eyelight',(.713,-3.57,2.224),(.051,-1.5,1.014),1.365,1.013,7,'#bccfe8',95,.59)
 panel(co,'Zenith • burnished lantern',(0,0,9.31),(0,0,1.32),6.155,6.155,63 if side else 88,'#ffcb85',140)
 for x in [-5.5,0,5.5]:
  panel(co,'North / cool air',(x,YH-.474,4.97),(x+.91,2.435,1.167),4.36,5.31,121 if side else 102,'#87bbfc',161)
 for y in [-3.55,3.55]:
  panel(co,'West / silk',(-XH+.596,y,4.359),(1.2,y-2.57,.438),4.248,5.429,69 if side else 109,'#ffd7a7',137)
 panel(co,'Plaster return',(3.982,-7.831,3.582),(-.762,-1.496,1.102),3.18,4.61,77 if side else 62,'#bbc1fc',133)
 if 'dry' not in v:
  haze(co,(0,0,5.17),(22.74,19.583,10.62),.00584,.446,'#d3dbe1',0)
  motes(co,(-6.517,-3.267,.3),(7.331,6.768,5.782),310,78,1.11)
def box(h,a,v):
 co=collection('11  /  Salle of the setting sun')
 dojo_floor(h,co)
 walls(h,co,a.shot)
 dojo_roof(h,co)
 light_dojo(collection('01 / Clerestory'),a.shot,v)
 if a.shot in ('S12','S13'):
  from sets.garden import courtyard
  courtyard(h,a,v)
 floor_delta=7.46 if 'raised' in v else 0.
 datum=tuple(V(ORIGIN)+Z*floor_delta)
 sc()['Position of court']=datum
 district(datum,int(a.shot[1:]),hour='peach',lanes=(-26,[(1378,59,180,88,.02),(881,24,119,-67,-.052),(1841,-12,176,109,.011)]),spires=True,roof='tiles' in v,quick='test' in v)
 podium(h,co,v,floor_delta)
def podium(h,co,v,floor_delta):
 # podium outside the windows
 g=Batch('Outboard curve • podium',co)
 if 'tiles' in v:
  # Local service walk gives way to the full exterior model. Its expansion
  # joints are surveyed off the spire plinth, not the indoor flooring.
  g.block((6.466,0,-1.19-floor_delta*.5),(81,48.7,1.51+floor_delta),h.umber)
  if floor_delta:
   for z,x,y,hz,m0 in [(-.493,81.9,53.448,.23,h.copper),(-1.01,81.62,52.496,.82,h.lime),(-1.534,81.193,51.821,.272,h.brass),(-2.546,80.793,50.849,1.787,h.umber)]:
    g.block((6.466,0,z),(x,y,hz),m0)
   for s in (-1,1):
    for i in range(-10,14):
     x=3.09*i
     g.taper(x,s*24.121,-7.49,-1.42,1.299,2.812,1.33,2.73,h.sand)
     g.block((x,25.55*s,-3.171),(.743,.061,.631),h.bronze)
     if i%3==1:g.block((x,25.59*s,-3.15),(.616,.054,.218),h.globe)
  for side in (-1,1):
   for i in range(-11,14):
    for j in range(5):
     x=2.775*i;y=side*(14.982+2.831*j)
     g.block((x,y,-.341),(2.754,2.81,.177),h.lime if (3*i+j)%11 else h.sand)
    g.block((x,side*19.468,-.208),(2.761,.086,.101),h.copper)
    g.block((x,side*19.663,-.208),(2.761,.219,.103),h.bronze)
    g.block((x,side*23.54,-.162),(2.746,.867,.211),h.umber)
    if i%4==2:
     with g.xf((x,side*23.54,-.052)):
      g.taper(0,0,0,.77,.758,.626,.53,.49,h.sand)
      for z,r,m in [(.724,.45,h.umber),(.83,.36,h.brass),(.913,.278,h.globe),(.996,.28,h.copper)]:
       g.cyl((0,0,z),r,.088,m,20)
    if i%4==0:
     g.block((x,side*21.869,-.211),(.42,3.05,.113),h.brass)
     for k in (-1,1):
      g.block((x+k*.324,side*21.869,-.203),(.094,3.06,.157),h.ink)
 else:g.block((0,0,-1.02),(474,593,1.487),h.sand)
 for s in [-1,1]:
  for j in range(-8,9):
   g.block((j*3.221,s*13.349,.133),(3.216,.57,.686),h.lime)
   g.block((j*3.221,s*13.349,.523),(3.222,.72,.079),h.bronze)
   if j%3==0:g.block((j*3.221,s*13.349,.56),(.374,.721,.123),h.umber)
 g.finish()
def school_camera(a,v):
 co=collection('00   /   lenses')
 cam('Sala • rear',(8.338,6.132,2.33),(-.857,-2.483,2.537),23,co)
 cam('Sala • fitted',(-4.324,-6.971,1.111),(-5.662,-8.728,1.416),49,co)
 cam('Sala • sunward',(2.351,-6.716,1.353),(-3.276,4.819,3.471),26,co)
 cam('Sala • threshold',(13.39,.184,1.48),(0,.416,2.146),21,co)
 if a.shot=='S10':
  o=cam('X   /   before the last bell',(-6.8,-7.775,1.663),(0,0,1.906),26,co,5.,11.)
  if 'eastlight' in v:
   from sets.orbit import sunline
   sunline(o,v)
  elif 'crane' in v:
   travel(o,[(0,(-7.48,-7.113,4.218),(-.488,-.778,.99),8.56,25.81),(.41,(-5.257,-7.729,2.652),(-.199,-.635,1.229),8.26,24.29),(.739,(-2.638,-8.259,1.549),(-.145,-.391,1.413),7.446,23.61),(1,(-1.616,-8.558,1.374),(-.144,-.368,1.476),7.09,24.23)])
  else:travel(o,[(0,(-7.48,-7.113,4.218),(-.488,-.778,.99),8.56,25.81),(.43,(-5.963,-7.565,2.568),(-.144,-.656,1.241),8.22,24.29),(1,(-3.139,-8.025,1.321),(.076,-.41,1.559),7.29,22.87)])
 elif a.shot=='S11':
  o=cam('XI   /   catch',(.381,-3.689,1.081),(-.048,-1.477,1.043),71,co,4.35 if 'grasp' in v else 2.36,2.023)
  travel(o,[(0,(1.09,-4.047,1.232),(-.117,-1.49,1.031),(0,-1.55,1.199),61),(.444,(.567,-3.83,1.051),(-.129,-1.545,1.063),(-.013,-1.578,1.167),65),(.623,(.311,-3.791,1.057),(-.074,-1.573,1.087),(-.011,-1.578,1.187),63),*([(.797,(.104,-3.981,1.032),(.31,-1.36,1.311),(.946,-1.054,1.635),54.8),(1,(.037,-4.068,1.028),(.462,-1.32,1.345),(.944,-1.069,1.631),55.8)] if 'isolate' in v else [(.797,(-.021,-3.946,1.032),(.308,-1.355,1.311),(.943,-1.056,1.644),54.5),(1,(-.079,-4.092,1.041),(.468,-1.293,1.336),(.942,-1.079,1.638),55.95)] if 'rise' in v else [(.795,(.171,-3.982,1.127),(.314,-1.362,1.298),(.946,-1.054,1.63),55.1),(1,(.074,-4.061,1.19),(.468,-1.336,1.364),(.944,-1.069,1.637),56.4)] if 'reply' in v else [(.797,(-.027,-3.946,1.131),(.308,-1.355,1.32),(.943,-1.056,1.644),54),(1,(-.141,-4.092,1.209),(.468,-1.293,1.366),(.942,-1.079,1.638),55.6)] if 'turning' in v else [(.795,(-.132,-3.806,1.081),(.271,-1.348,1.225),(.961,-.957,1.652),55),(1,(-.478,-3.816,1.081),(.421,-1.291,1.308),(.954,-.962,1.658),52)])])
  if 'reach' in v:
   # Hold a little more depth across both wrists, ease out before the eye-line match.
   for f,ap in [(1,6.02),(25,6.56),(41,7.16),(68,7.341),(79,6.85),(99,5.52),(120,5.277)]:
    key(o.data.dof,'aperture_fstop',f,ap)
  cam('Kei • hands',(-.39,-2.459,.831),(.13,-1.689,.93),62,co)
  cam('Kei • heel',(.477,-3.335,.287),(-.023,-1.45,.247),57,co)
  sc().camera=o
 else:
  o=cam('XII   /   the last exercise',(5.,-2.33,1.64),(13.42,2.1,1.941),43,co,4.,5.)
  travel(o,[(0,(4.786,-2.914,1.48),(12.15,1.442,1.617),4.4,45),(.52,(6.817,-1.63,1.528),(15.371,.984,2.56),9.78,42),(1,(10.754,-.387,1.712),(23.328,.68,3.058),14.25,38)])
def build(a):
 h=House();v=a.variant.split('+')
 box(h,a,v)
 school_camera(a,v)
 if 'blank' not in v:classes(h,a,v)
 if a.shot=='S10' and 'counter' in v:
  from sets.riposte import counter
  counter()
 if a.shot in ('S10','S11') and 'slatecap' in v and 'blank' not in v:
  from atelier.enamel import treatment
  treatment()
 if a.shot=='S10' and 'dismiss' in v and 'blank' not in v:
  from atelier.release_drill import dismiss
  dismiss(sc(),'liftfloat' in v)

def training_guard(a):
 if 'domes' in sc().get('Variant','').split('+') and a.edition!=13:
  from atelier.helmet import schoolcap
  return schoolcap(a)
 if 'auricle' in sc().get('Variant','').split('+'):
  from cast.school import cushion
  return cushion(a)
 # Padded training band with a flared cheek protector, leaving the eyes unobstructed.
 g=a.group('Sparring band • earpieces',.00036)
 H=a.H;y=a.j0('head').y+.002*H;z=a.j0('eye.L').z
 clay=surface('School • cream enamel','#e3d1ae',.338,.144,'white_plaster_02',.078,.23,.000095,Coat_Weight=.28)
 with g.xf((0,y,z),s=H):
  for s in (-1,1):
   with g.xf((s*.053,.0,-.007),(0,s*pi/2,0)):
    g.cyl((0,0,0),.027,.018,a.strap,28)
    g.cyl((0,0,.009),.026,.011,clay,28)
    g.band((0,0,.015),.019,.023,.002,a.gold,28)
    g.cyl((0,0,.016),.0156,.004,a.black,24)
    g.cyl((0,0,.018),.0102,.004,a.trim,20)
    for j in range(5):
     with g.xf(r=tau*j/5):
      g.block((0,.009,.021),(.0011,.009,.002),clay)
   g.rod((s*.055,.007,-.013),(s*.042,-.017,-.047),.008,a.strap,12,.004)
   g.rod((s*.058,.007,-.012),(s*.047,-.017,-.046),.0047,clay,10,.002)
   g.oval((s*.05,-.016,-.042),.00428,a.gold,14,7)
  # hard raised band on the crown
  for j,(u,v,m) in enumerate([(.058,.0013,a.strap),(.06,.0021,clay),(.063,.00148,a.gold)]):
   q=[(u*cos(t),.007-.014*sin(t),.091*sin(t)) for t in np.linspace(0,pi,36)]
   g.rope(q,v,m,7)
 ob=g.finish()
 attr(ob,'cut','FLOAT_VECTOR','POINT',g.v);a.bind(ob,'Head')
def trainer(h,co,ink):
 if 'marksman' in sc().get('Variant','').split('+'):
  from atelier.machines import target
  return target(co)
 g=Batch('Practice float • aperture and gimbals',co,bv=.00059,seg=2)
 g.oval((0,0,0),(.094,.081,.087),h.steel,30,15)
 g.band((0,0,0),.088,.097,.025,h.forge,30)
 for z in [-.016,.016]:
  g.hoop((0,0,z),.09,.0049,h.brass,32,6)
  g.cyl((0,0,3.76*z),.063,.031,h.forge,24)
  g.hoop((0,0,4.76*z),.048,.004,h.bronze,22,6)
  g.cyl((0,0,5.*z),.043,.009,h.trim,22)
 for i in range(5):
  with g.xf((0,0,0),tau*i/5):
   with g.xf((0,-.078,0),(pi/2,0,0)):
    g.cyl((0,0,.007),.027,.04,h.umber,16)
    g.cyl((0,0,.028),.024,.017,h.trim,16)
    g.band((0,0,.038),.019,.022,.005,h.brass,18)
    g.oval((0,0,.038),(.015,.015,.006),ink,16,8)
   g.block((.023,-.092,.004),(.01,.017,.005),h.amber)
  with g.xf((0,0,0),tau*(i+.5)/5):
   for s in (-1,1):
    g.rope([(-.018,-.085,s*.031),(.001,-.094,s*.025),(.021,-.084,s*.032)],.003,h.bronze,6)
 return g.finish()
def form(frame,close):
 # dominant hand contact in units of stature, blade vector, low stance, hip, chest turn, aim, effort
 if close:
  keys=[
   (1,(-.065,-.244,.578,-.591,-.471,.73,.44,-8.,-3.,-1.,.16)),
   (14,(-.067,-.237,.589,-.545,-.558,.767,.349,-10.,-1.,-3.,.232)),
   (26,(-.108,-.219,.565,-.83,-.581,.164,.69,-14.7,-5.,-8.4,.58)),
   (33,(-.066,-.266,.613,-.972,-.464,.119,.91,-8.5,-4.1,-11.3,.746)),
   (39,(.05,-.279,.697,-.953,-.46,.339,1.,4.8,-.5,-10.8,.872)),
   (44,(.117,-.249,.739,-.883,-.246,.554,1.,6.4,2.4,-10.1,.94)),
   (47,(.105,-.235,.728,-.867,-.256,.591,.967,6.1,2.26,-9.7,.94)),
   (52,(.097,-.241,.707,-.887,-.224,.517,.942,6.08,2.01,-9.1,.94)),
   (61,(.081,-.251,.711,-.9,-.256,.567,.923,5.8,1.6,-8.7,.894)),
   (73,(.079,-.248,.714,-.892,-.265,.555,.872,4.7,1.1,-8.1,.734)),
   (82,(.078,-.248,.705,-.908,-.277,.522,.81,3.8,.3,-7.1,.671)),
   (95,(.019,-.244,.667,-.881,-.267,.603,.54,-2.333,0.,5.9,.28)),
   (108,(-.066,-.231,.579,-.658,-.547,.53,.245,-5.6,.76,19.,.12)),
   (120,(-.082,-.237,.569,-.597,-.413,.427,.16,-5.1,1.,22.,.071))]
 else:
  keys=[
   (-68,(-.087,-.211,.546,-.57,-.639,.419,.133,-8.,-2.,3.,.034)),
   (0,(-.083,-.215,.554,-.52,-.561,.536,.18,-8.,-3.,-2.,.054)),
   (16,(-.046,-.22,.605,-.417,-.421,.833,.244,-8.44,-3.,-4.,.16)),
   (26,(-.123,-.182,.637,-.63,-.239,.768,.443,-13.,-6.65,-14.,.29)),
   (37,(-.112,-.22,.588,-.897,-.261,.278,.825,-16.,-6.,-12.3,.61)),
   (44,(-.062,-.267,.614,-.983,-.373,.159,.913,-9.96,-4.,-11.2,.71)),
   (51,(.084,-.266,.729,-.845,-.517,.411,.99,3.3,.39,-10.1,.9)),
   (56,(.108,-.232,.735,-.78,-.288,.663,1.,6.7,.569,-9.,.98)),
   (61,(.097,-.241,.722,-.811,-.266,.552,.956,6.,.4,-8.19,.904)),
   (78,(.094,-.233,.729,-.832,-.251,.612,.886,5.8,-.69,-8.,.794)),
   (94,(.042,-.247,.668,-.486,-.4,.895,.547,2.6,-2.,-6.,.48)),
   (110,(-.061,-.251,.58,-.60,-.456,.746,.43,-8.3,-3.,-3.,.239)),
   (127,(-.062,-.24,.578,-.565,-.457,.733,.34,-9.,-3.7,-1.4,.187)),
   (180,(-.07,-.239,.578,-.58,-.471,.73,.42,-9.,-3.,-1.,.16))]
 # Nonuniform Catmull-Rom, velocities in scene frames and clamped at extrema
 if frame<=keys[0][0]:return keys[0][1]
 if frame>=keys[-1][0]:return keys[-1][1]
 for k in range(1,len(keys)):
  if keys[k][0]>=frame:break
 i0,i1,i2,i3=[keys[n] for n in [max(0,k-2),k-1,k,min(len(keys)-1,k+1)]]
 t=(frame-i1[0])/(i2[0]-i1[0]);h=i2[0]-i1[0]
 x,y,z,w=[np.array(j[1]) for j in [i0,i1,i2,i3]]
 a=(z-x)/(i2[0]-i0[0]);b0=(w-y)/(i3[0]-i1[0])
 a[(z-y)*(y-x)<=0]=0;b0[(w-z)*(z-y)<=0]=0
 return y*(1-smooth(t))+z*smooth(t)+a*h*t*(1-t)**2-b0*h*t*t*(1-t)
def hold_stable(a,p,axis,pose,other,mode=.0):
 # Project the paired grip on to the common reach volume. Both hands follow the corrected hilt.
 z=axis.normalized();H=a.H
 base=a.solve(**pose)
 fingers=(-.21-mode*.18,-1.,-.052)
 support=(-.513,-1,.015)
 offset=(-.0561 if a.style.get('grasp') else -.0509)*H if other else 0
 for it in range(6):
  q=hold(a,p,z,fingers,other=offset,forward2=support,pole=(-.71,.079,-.893),pole2=(.65,.147,-1.))
  for s,g in q['arms'].items():
   x=a.j0('upperarm01.'+s);e=a.j0('lowerarm01.'+s);w=a.j0('wrist.'+s)
   length=(e-x).length+(w-e).length-.0034
   src=base['Chest']@x
   v=g['at']-src
   if v.length>length:p=p-v.normalized()*(v.length-length)
 # No tracking pole singularity when the blade reaches vertical.
 q=hold(a,p,z,fingers,other=offset,forward2=support,pole=(-.71,.079,-.893),pole2=(.65,.147,-1))
 q['prop']=basis(p,Z.rotation_difference(z))
 if not other:q['arms']['L']=dict(at=V((.168,.06,.466))*H,pole=(.76,.48,-1),thumb=(0,-1,0),curl=.211)
 return q
def pupil(a,co,h,idx,close,finish=False):
 lag=(0,6,-4,36,33,41)[idx]
 pace=(1.,1.085,.963,1.028,.952,1.071)[idx]
 H=a.H
 eye=0 if idx==0 else idx*.23
 R=a.rng;cycle=9.147*idx
 # Shift the moving targets between the silhouettes as the camera descends.
 track=[(0,(-.16,-1.36,1.08)),(.233,(-.414,-1.611,1.29)),(.42,(-.51,-1.328,1.366)),(.55,(-.372,-1.284,1.349)),(.748,(-.131,-1.427,1.22)),(1.,(-.31,-1.769,1.151)),(1.37,(-.26,-1.4,1.32))]
 watch=not close and not finish and 'buoys' in sc().get('Variant','').split('+')
 if watch and idx==1 and 'recall' in sc().get('Variant','').split('+'):
  # Break the tangent between the second float and the instructor's signal.
  track=[(u,(p[0]+dx,p[1]+dy,p[2]+dz)) for (u,p),(dx,dy,dz) in zip(track,[
   (.41,-.008,-.091),(.427,-.014,-.111),(.21,-.027,-.094),(.042,0.,-.031),(-.025,.011,-.003),(-.257,-.049,-.046),(-.23,-.04,-.039)])]
 if watch and 'cadence' in sc().get('Variant','').split('+'):
  adjust={
   0:[(.196,.014,.0),(.382,.066,-.015),(.226,.027,.02),(.018,-.024,.0),(-.104,-.059,-.009),(-.236,-.021,-.017),(-.201,-.021,.033)],
   3:[(-.064,.005,0.),(-.026,.01,.01),(-.046,.0,.035),(-.097,.0,.031),(-.187,.0,.091),(-.229,-.006,.09),(-.153,.0,.075)],
   4:[(.0,.0,.01),(.01,.006,.108),(.042,.0,.117),(.0,.0,.113),(-.046,.0,.142),(-.058,.0,.158),(-.013,.0,.089)],
   5:[(.0,.0,.038),(.0,.0,.062),(.0,.0,.113),(.041,.0,.183),(.098,.0,.249),(.054,.0,.234),(.017,.0,.087)]}
  if 'hangtime' in sc().get('Variant','').split('+'):
   # Keep both rear discs in the narrow band of negative space above the arcs.
   adjust[4]=[(-.01,0.,.012),(-.004,.006,.111),(.017,-.001,.124),(-.048,-.005,.128),(-.142,-.017,.176),(-.13,-.01,.182),(-.058,-.002,.102)]
   adjust[5]=[(-.03,-.003,.059),(-.045,-.009,.097),(-.023,-.002,.129),(.03,0.,.19),(.092,0.,.252),(.051,0.,.236),(.015,0.,.088)]
   if 'lifted' in sc().get('Variant','').split('+'):
    adjust[4][3:]=[(-.039,-.005,.153),(-.021,-.016,.467),(.015,-.01,.521),(.072,-.002,.441)]
  if idx in adjust:
   track=[(u,(p[0]+dx,p[1]+dy,p[2]+dz)) for (u,p),(dx,dy,dz) in zip(track,adjust[idx])]
 def target(p):
  ofs=(-.057,.026,-.05),(0.,0.,0.),(.652,.015,-.137),(.519,.036,.11),(.186,0.,.03),(.06,.035,.04)
  if 'crane' in sc().get('Variant','').split('+'):
   ofs=(.290,.029,-.092),(0.,0.,0.),(.729,.015,-.164),(.639,.036,.166),(.332,0.,.072),(.174,.035,.088)
  if 'chalk' in sc().get('Variant','').split('+'):
   ofs=(-.298,-.063,-.239),(.197,.144,-.297),(.377,.015,-.048),(.258,.003,.066),(.009,-.018,-.018),(.300,.039,.145)
  offset=V(ofs[idx]) if watch else V((0,0,0))
  return a.p+qq(Z,a.yaw)@(V((p[0],p[1],p[2]*H/1.29))+offset)
 mx=0;minheight=4.;acc=[]
 blinks=[20,90] if close else [R.randint(6,13)+lag,R.randint(85,110)+lag]
 def stance(t,f):
  nonlocal mx,minheight
  seconds=(f-1)/24
  stage=(f-lag)*pace
  if close:stage=f
  if finish:
   # The other children have already powered down. Keep the end of
   # their own drill, delay the slight shift of weight between rows.
   settle=step(f,2+idx*5,91+idx*3)
   stage=123.+13.5*settle+2.4*sin(cycle+seconds*2.24)
  x,y,z,i,j,k,bend,yaw,turn,focus,load=form(stage,close)
  breathe=.0023*sin(phase+seconds*5)
  if idx:
   x+=.012*sin(cycle+seconds*3);z+=.015*sin(cycle+seconds*2);i+=.118*cos(phase+seconds);j+=.102*sin(cycle+seconds);k+=.1*sin(cycle+seconds*.6)
  if close:
   shudder=step(stage,42,47)*step(stage,68,55)
   k+=shudder*.073*sin(1.17*stage);z+=shudder*.0041*cos(1.37*stage);x+=shudder*.00313*sin(1.18*stage)
  center=V((.016*yaw/10,-.022*bend,.008-.049*bend+breathe))*H
  hip=(1.927*bend,.512*bend,yaw)
  legs={}
  for si,S in SIDES:
   base=V((si*(.104+.014*(idx%2)),si*(.094+.008*(idx%3)),0))*H
   legs[S]=ground_foot(a,S,base,0,18*si)
   legs[S]['pole']=(si*.48,-1.,.044)
  if close:
   glance=step(f,77,113)
   turn+=glance*26.5
   yaw+=glance*13.61
   focus=lerp(focus,96.,glance)
  else:glance=0.
  bio=step(stage,32,43)*step(stage,67,52)
  wink=facecue(f,blinks,smile=.019+.212*glance,brow=.08+.121*bio-.024*load,squint=.071+.226*load,part=.056+.12*bio-.038*glance)
  pitch=2.55+2.6*load-6.326*bio-20.4*glance
  q=dict(pelvis=center,hip=hip,chest=(2.34*bend+sin(f/12+idx)*.446,-1.44*load,turn),head=(pitch-4.2*bend,.883-.84*load,focus-yaw-turn),gaze=(-2*bio-1.57*glance,glance*13.52-.8),legs=legs,hem=4.1*bend,folds={'R':(-17*bend-3.1,.51,.61),'L':(-.6,0,-.681)})
  pos=qq(Z,glance*38)@(H*V((x,y,z+breathe)))
  axis=qq(Z,glance*19)@V((i,j,k)).normalized()
  if 'balance' in sc().get('Variant','').split('+') and a.style.get('grasp'):
   from cast.duet import contact
   guard='front' in sc().get('Variant','').split('+')
   if close and 'attuned' in sc().get('Variant','').split('+'):
    from cast.classroom import catch,observe
    if 'tension' in sc().get('Variant','').split('+'):observe(a,q,wink,f)
    catch(a,q,f)
   if watch:
    from cast.exchange import glance
    focus=target(cue((f+1.7-lag)*pace/127,track))
    glance(a,q,focus,.918,.76,bias=(.091*sin(stage*.247),.37*cos(stage*.127)))
   grab,axis=contact(a,close,144 if finish else f,'front' if guard else 'balance')
  else:grab=hold_stable(a,pos,axis,q,True,bend)
  if finish:
   # Draw the resting grip a little nearer the chest on the back row.
   # Displace the prop and both palms together. The paired frame
   # and the pressure imprint on the leather remain fixed.
   relax=V((0.,.0115 if idx==4 else .0017,.0065 if idx==4 else .0021))
   relax+=V((.00123*sin(cycle+seconds*1.741),.00104*sin(cycle+seconds*2.141),breathe*H))
   grab['prop'].translation+=relax
   for arm in grab['arms'].values():arm['at']+=relax
  pivot=grab['prop'].translation
  q.update(grab)
  a.solve(**q)
  for S in ['R','L']:mx=max(mx,(V(q['arms'][S]['at'])-a.anchors[S]).length)
  minheight=min(minheight,pivot.z+axis.z*H*.559)
  q['express']=wink
  acc.append((f,pivot.copy(),axis.copy()))
  return q
 phase=R.random()*tau
 a.plan(stance,1 if idx==0 or a.style.get('grasp') else 2,blinkkeys(blinks)+[33,39,43,46,47,48,51,55,56,58,59])
 if a.style.get('grasp'):
  from cast.pressure import fitwrap
  fitwrap(a)
 print('EXERCISE',a.name,'worst wrist miss mm',round(mx*1000,3),'min tip m',round(minheight,3),flush=True)
 if not finish:
  keys=[(1,1.),(87,1.),(91,.859),(96,.291),(99,0.),(120,0.)] if close else [(1,.0),(max(2,5+lag),.0),(max(4,8+lag),.28),(max(7,12+lag),.93),(15+lag,1.),(144,1.)]
  for f,r in keys:power(a,f,r)
 # The study floats teach distance. They never strike the class.
 if not close and not finish:
  q=trainer(h,co,h.amber)
  for t,p in track:
   f=t*127/pace+lag
   loc=target(p)
   key(q,'location',f,loc);key(q,'rotation_euler',f,(.06*cos(t*9),.21*sin(7*t),.11+cycle+2.44*t))
 return acc

def classes(h,a,v):
 if a.shot in ('S12','S13'):
  from sets.garden import departure
  return departure(h,a,v)
 co=collection('40   /   Circle of students')
 close=a.shot=='S11'
 for i,(name,x,y,w,col) in enumerate(places()):
  if close and i and 'vista' not in v:continue
  if 'solo' in v and i:continue
  ob=Actor(name,co,(x,y,.002),w,prop=col if i==0 or not close else 'idle',lod=0 if close and not i else 1,grasp='grasp' in v)
  if 'bare' not in v:training_guard(ob)
  pupil(ob,co,h,i,close if not i else False,finish=close and i)
 if 'solo' in v:return
 if close:
  attuned='attuned' in v
  m=Actor('Sora',co,(1.074,-1.016,0) if attuned else (1.008,-.88,0),-68 if attuned else -58,lod=0)
  def assent(q,t,f):
   j=cue(f,[(1,(0,1)),(32,(3,-5)),(49,(.61,-.8)),(70,(1,.7)),(86,(-.6,1.5)),(99,(7.4,.6)),(113,(1.5,1.8)),(120,(2.26,2.3))])
   q['head']=(19.72+j[0],-.826+j[1]*.48,-3+j[1])
   q['gaze']=(1.2+step(f,46,69),-1.6)
   q['express']=facecue(f,[39,97],smile=.047+step(f,64,104)*.319,brow=.095*step(f,28,44))
   if attuned:
    from cast.classroom import approve
    approve(m,q,f)
  arms=rest_arms(m,across=True)
  arms['R']['fingers']=(.89,.002,-.28)
  arms['R']['thumb']=(.078,-.228,.903)
  arms['R']['pole']=(-1.,.278,-.743)
  arms['L']['pole']=(1.,.145,-.633)
  arms['L']['curl']=(.24,.237,.286,.32,.36)
  arms['R']['curl']=(.21,.215,.236,.266,.29)
  arms['L']['fingers']=(-.941,.014,-.379)
  arms['R']['at']=V((-.031,-.151,.582))*m.H
  arms['L']['at']=V((.033,-.178,.601))*m.H
  quiet(m,arms=arms,acting=assent,blinks=[39,97],every=3)
 else:
  m=Actor('Sora',co,(2.251,-2.275,0),-140,lod=1)
  def signal(q,t,f):
   up=step(f,6,28)*step(f,64,39)
   q['head']=blend3(q['head'],(11.,-.633,-12.),.67)
   q['head']=blend3(q['head'],(8.,.318,-28.),up)
   q['gaze']=(.48,-3.4)
   arm=q['arms']['R']
   # indicate the far rank with an open palm before releasing them
   aim=cue(f,[(0,(-.2,-.101,.506)),(19,(-.248,-.286,.701)),(29,(-.192,-.348,.792)),(36,(-.171,-.346,.771)),(48,(-.172,-.267,.671)),(67,(-.189,-.106,.51))])
   arm['at']=V(arm['at']).lerp(V(aim)*m.H,up)
   arm['fingers']=blend3(arm['fingers'],(-.061,-.81,.776),up)
   arm['thumb']=blend3(arm['thumb'],(.847,-.155,.153),up)
   arm['curl']=tuple(lerp(c,.094,up) for c in arm['curl'])
   arm['pole']=blend3(arm['pole'],(-.79,-.03,-.78),up)
   watch=step(f,69,134)
   q['chest']=blend3(q['chest'],(1.31,.747,36.),watch)
   q['head']=blend3(q['head'],(17.,-.811,39.),watch)
   q['gaze']=(2.,watch*6.4-3)
   q['express']=facecue(f,[31,103],part=step(f,18,27)*step(f,38,32)*.29)
   if 'attuned' in v:
    from cast.classroom import teach
    teach(m,q,f)
  walk(m,phase=14,start=49,stop=123 if 'attuned' in v else 129,ease=14,speed=.699,stepframes=15.1,acting=signal,blinks=[31,103])
  ia=Actor('Issa',co,(6.862,1.828,.0),-86,lod=1)
  def oversee(q,t,f):
   side=step(f,59,88)
   q['head']=(10+side*3+5*pulse(f,105,12),-.681+side*2,-14+side*34)
   q['gaze']=(.8,step(f,55,66)*4.-.1)
   if 'attuned' in v:
    from cast.classroom import visit
    visit(ia,q,f)
  walk(ia,phase=4,stop=45,speed=.719,look=-20,across=True,acting=oversee)

