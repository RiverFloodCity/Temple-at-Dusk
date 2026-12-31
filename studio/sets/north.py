"""North gate, interior and exterior share the same door assembly, threshold and datum.
One metre here is one survey metre, north (-Y) points toward the mooring. Threshold z=102.75.
"""
from lib.lookout import *
from lib.effigy import *
from sets.transit import ships,flight
ORIGIN=(0,568.,102.75)
NORTH=180.
AZ=144.4
D=0.456
Y0=-27.14
RISE=4.65/32
COURSE=[i for i in range(40) if i not in [11,12,13,14,26,27,28,29]]
YS=Y0+40*D
DR=5.495
CLEAR=20.76
# A radiused upper corner frames the track; it does not interrupt the lintel.
def level(j):return -4.65+RISE*sum(k<=j for k in COURSE)
def ground(y):return level(floor((y-Y0)/D))
def equip_gate(h):
 founding_materials(h)
 h.cha=stone('tea limestone','#bca484',.382,'grey_plaster_02',4.742,.096,.282)
 h.pale=stone('buff sandstone','#cab697',.379,'smooth_concrete_floor',5.163,.117,.41)
 h.grey=stone('agate • frost','#9a9284',.442,'concrete_floor_worn_001',3.325,.068,.364)
 h.stainstone=stone('wet lintel','#655945',.393,'granite_tile_03',3.821,.114,.214,dark=True)
 h.blueshale=stone('fire shale','#3b4241',.381,'granite_tile_03',2.95,.159,.28,dark=True)
 h.jasper=stone('wagon • jasper','#804e3d',.312,'marble_01',4.284,.169,.39,True,True)
 h.dune=stone('wagon • ivoried','#ac997c',.327,'concrete_floor_worn_001',4.563,.149,.43,True)
 h.quartz=emit('Opaline seam','#ffc776',3.75)
 h.reflect=emit('Light conductor','#b2f0ff',2.401)
 h.patina=alloy('enormous doors','#614932','#29433d',.358,.665,.916,2.159)
 h.acc=alloy('flame brass','#bc965d','#416459',.323,.753,.784,1.571)
 h.alabaster=emit('Welcome • fire in stone','#ffdd9b',6.58)
 return h

def steps(h,co):
 R=random.Random(880);choice=R.choice
 g=Batch('Bridge • paving, risers and nosings',co,bv=.0042)
 d=Batch('Bronze strips and drainage',co,bv=.00163)
 b=Batch('Platform edge, battered base',co,bv=.035)
 # Projection of the 43 m wide North bridge towards its round berth
 b.block((0,-122,-7.213),(43.,195.09,4.831),h.stainstone)
 b.block((0,-27,-8.183),(99.67,47.,5.17),h.umber)
 for i in range(-10,10):
  for j in range(17):
   x=(i+.5)*2.146;y=Y0-(j+.5)*2.59
   floortile(g,x,y,-4.65,2.146,2.59,h.jasper if i in (-4,3,-9,8) else choice([h.cha,h.dune,h.dune]),.218,.009)
 for s in [-1,1]:
  for i in range(17):
   y=Y0-(i+.5)*2.59
   g.block((20.746*s,y,-4.246),(1.044,2.577,.935),h.cha)
   g.block((20.746*s,y,-3.751),(1.133,2.578,.112),h.bronze)
   d.block((20.742*s,y,-3.677),(.744,2.572,.041),h.pale)
   if i%3==0:g.block((19.665*s,y,-4.59),(.207,1.651,.145),h.reflect)
 flutes='flutes' in sc().get('Variant','').split('+')
 peen='peen' in sc().get('Variant','').split('+')
 piecing='piecing' in sc().get('Variant','').split('+')
 if piecing:from sets.threshold import lip
 # Three easy flights with two landings, adjoining lateral flights have a slightly different gauge.
 for k in range(40):
  y=Y0+(k+.5)*D
  z=level(k)
  for j in range(-9,9):
   w=1.152;x=(.5+j)*w
   m=choice([h.dune,h.dune,h.dune,h.cha,h.grey]) if k in COURSE else h.pale
   g.block((x,y,z-.114),(w-.004,D-.005,.228),h.jasper if j in (-7,6) else m)
   if k in COURSE:
    if piecing:lip(g,h,h.grey if j%4 else m,x,y-D*.5,z,k,j)
    else:g.block((x,y-D*.5-.002,z-.021),(w-.005,.035,.041),h.grey if j%4 else m)
    if j in (-7,-2,1,6):
     d.block((x,y-D*.5-.019,z-.084),(w-.031,.009,.018),h.acc)
     if flutes:
      # Cast staples return into the stone. Two brass shanks either side
      # of a short oxidised line, set below the existing walking surface.
      for s0 in [-1,1]:
       end=x+s0*(w*.5-.058)
       if peen:
        d.block((end,y-D*.5-.014,z-.084),(.057,.023,.024),h.acc)
        d.rod((end,y-D*.5-.03,z-.084),(end,y-D*.5-.021,z-.084),.0068,h.cast,9,.0089)
       else:
        d.block((end,y-D*.5-.017,z-.084),(.081,.042,.041),h.wear)
        d.block((end-s0*.061,y-D*.5-.017,z-.084),(.018,.034,.029),h.cast)
        d.rod((end,y-D*.5-.045,z-.084),(end,y-D*.5-.028,z-.084),.0092,h.gilt,9,.011)
      if k in [0,15,30,39,10,25]:
       d.block((x,y-D*.5-.013,z-.084),(.49,.025,.026) if peen else (.586,.026,.035),h.acc if peen else h.wear)
       for s0 in [-1,1]:
        for r0 in [0,1]:d.block((x+s0*(.258+r0*.056),y-D*.5-.024,z-.084),(.015,.02,.036) if peen else (.021,.023,.051),h.gilt)
     if k in [0,15,30]:d.block((x,y-D*.5-.022,z-.081),(.465,.007,.011),h.quartz)
  if k%2==0:
   b.block((0,y+D*.5,z-1.603),(21,D*2.129,2.824),h.umber)
  for s in [-1,1]:
   for x,w in [(24.15,13.03),(40.95,19.63)]:
    g.block((x*s,y,z-.128),(w,D-.008,.25),choice([h.grey,h.dune,h.cha,h.dune]))
    g.block((x*s,y-.211,z-.031),(w,.085,.06),h.cha)
    b.block((x*s,y,z-1.745),(w,D,3.177),h.grey)
   for x,w,m in [(10.61,.42,h.stainstone),(11.71,1.831,h.cha),(13.193,1.47,h.umber),(15.523,3.346,h.pale),(17.365,.37,h.stainstone)]:
    z1=z+.256+(.387 if x>11 else 0.)
    if k==39:y1=Y0+(k+.99)*D
    else:y1=Y0+(k+1.)*D
    z2=z1+level(k+1)-level(k)
    g.extrude([(y-.5*D,-5.825),(y1,-5.825),(y1,z2),(y-D*.5,z1)],s*x-w*.5,w-.008,m,'YZ')
    if x==11.71:
     g.beam((s*11.489,y-D*.5,z1+.007),(s*11.489,y1,z2+.007),.103,.025,h.brass)
   if k in [0,10,25,39]:
    b.block((s*13.889,y,z-1.59),(6.056,.6,4.662),h.cha)
    g.block((s*13.889,y,z+.794),(6.071,.682,.123),h.stainstone)
    d.block((s*13.889,y,z+.865),(5.996,.636,.028),h.acc)
 # Inlay follows the path to the entrance.
 for s in [-1,1]:
  for j in range(2):
   x=s*(3.456-.134*j)
   for i in range(40):
    z=level(i)+.0016
    g.block((x,Y0+(i+.5)*D,z-.011),(.041 if j else .086,D-.008,.022),h.acc)
  for j in range(4):
   g.block((s*(7.133+j*.206),Y0-8.855,-4.649),(.09,17.716,.005),h.acc)
 b.finish();paving=g.finish();d.finish()
 if 'tufasill' in sc().get('Variant','').split('+'):
  from sets.threshold import well
  well(paving)
 post=lantern(h)
 for i in (0,10,25,39):
  for s in (-1,1):
   y=Y0+(i+.5)*D
   instance(post,'Vigil • stair %d'%i,(s*11.712,y,level(i)+.879),co,s=1.16)
   instance(post,'Outer stair %d'%i,(s*15.924,y,level(i)+.879),co,s=1.09)

def plaza(h,co):
 g=Batch('The threshold • tesserae',co,bv=.0036)
 d=Batch('The threshold • chased bronze and porphyry',co,bv=.00098)
 R=random.Random(190)
 g.block((0,YS*.5,-1.176),(103,abs(YS)+.029,2.056),h.umber)
 for i in range(-27,27):
  w=46.656/27
  for j in range(7):
   x=(i+.5)*w;y=YS*(-(j+.5)/7+1)
   m=R.choice([h.dune,h.dune,h.cha,h.tile]) if abs(x)<6 else h.cha
   if j in (0,5):m=h.grey
   if i in (-5,-3,2,4):m=h.jasper
   floortile(g,x,y,0,w,-YS/7,m,.196,.0066)
 for j in (0,1,5,6,7):
  y=YS*(1-j/7)
  for dy in [-.128,-.07,.07,.128]:
   d.block((0,y+dy,-.003),(87.,.027,.008),h.brass if dy<0 else h.lightgold)
 for s in [-1,1]:
  for x,w,m in [(3.322,.041,h.acc),(3.456,.086,h.acc),(5.131,.034,h.lightgold),(5.234,.026,h.bronze),(6.21,.278,h.blueshale),(6.436,.026,h.bronze)]:
   d.block((s*x,YS/2,-.005),(w,-YS,.013),m)
  for j in range(69):
   x=6.19*s;y=(j+.5)*YS/69
   d.block((x,y,.003),(.176,.021,.003),h.gap)
 # Concentric mineral inclusions with only 2 mm of relief.
 P=(0,-4.116,.003)
 d.cyl((0,-4.116,.001),2.537,.005,h.slate,112)
 ringfloor(d,(0,-4.116,.006),[(1.297,h.acc),(1.343,h.jasper),(1.459,h.ochre),(1.52,h.forge),(2.097,h.acc),(2.148,h.tile),(2.313,h.lightgold),(2.364,h.jasper),(2.44,h.acc),(2.535,h.umber)],112)
 fantrim(d,(0,-4.116,0),1.58,2.035,-.015,48,[h.tile,h.jasper,h.jasper,h.tile,h.acc,h.acc],steps=6)
 wheel(d,(0,-4.116,.005),1.24,.0065,h.lightgold,h.jasper,16)
 g.finish();d.finish()

def leaf(h):
 co=collection('Metalwork   /   interlocking leaves',False)
 g=Batch('Open leaf   /   forged bronze',co,bv=.009)
 d=Batch('Key channels   /   running edge',co,bv=.002)
 # Moves along X, local X goes from the abutting edge towards the pocket.
 g.block((4.147,0,10.37),(8.294,.872,20.74),h.patina)
 for view in [0,1]:
  with g.xf((0,0,0),s=(1,1-2*view,1)),d.xf(s=(1,1-2*view,1)):
   g.block((.164,-.448,10.26),(.226,.164,20.51),h.trim)
   d.block((.087,-.498,10.26),(.048,.105,20.52),h.acc)
   g.block((.358,-.466,10.26),(.078,.118,20.49),h.gilt)
   for i in range(8):
    z=(i+.5)*2.537
    g.block((1.72,-.429,z),(2.319,.12,2.514),h.patina if i%2 else h.wear)
    for x in (.671,1.783,2.821):
     for dz in (-1.164,1.164):
      with d.xf((x,-.489,z+dz),(pi/2,0,0)):
       d.cyl((0,0,.017),.032,.036,h.trim,12)
       d.cyl((0,0,.036),.017,.016,h.lightgold,6)
   for x in [.525,.558,1.097,1.197,2.79]:
    d.block((x,-.508,10.221),(.023,.059,20.314),h.acc)
   for j in range(5):
    z=2.161+3.57*j
    g.rounded((1.916,-.497,z),(1.266,.137,3.477),.379,h.stain,'XZ')
    nested(g,1.916,-.547,z,1.218,3.319,[(0.,0.,h.bronze),(.022,.052,h.acc),(.093,.072,h.trim),(.113,.063,h.gilt),(.124,.004,h.wear)],radius=.302)
    with d.xf((1.916,-.57,z),(pi/2,0,0)):
     wing(d,(0,0,.0),.514,.037,h.bronze,h.gilt)
     for si in [-1,1]:d.extrude(leafpath(0,si*.499,.17,si*.761),0,.039,h.cast,'XY')
   for k in range(49):
    z=.13+k*.407
    d.block((.78,-.514,z),(.328,.085,.239),h.trim)
    d.block((.79,-.556,z),(.234,.026,.093),h.bronze)
    if k%7==2:d.block((.791,-.57,z),(.137,.021,.034),h.quartz)
 for z in [.56,1.74,7.27,11.57,15.72,20.15]:
  g.block((.026,0,z),(.142,.435,.53),h.forge)
  for k in range(7):d.block((-.056,0,z+(k-3)*.067),(.045,.316,.038),h.bronze)
 g.finish();d.finish()
 return co

def portal(h,co):
 # Wall is 3.92 m thick with sliding pockets and a genuine return on the inside.
 g=Batch('Gate • jambs',co,bv=.026)
 d=Batch('Gate • layers and tracery',co,bv=.008)
 scribe=Batch('Gate • keys and engraving',co,bv=.0014)
 L=leaf(h)
 for side in [-1,1]:
  instance(L,'Great gate • 540 t',(side*DR,.336,.024),co,s=(side,1,1))
  with g.xf(s=(side,1,1)),d.xf(s=(side,1,1)),scribe.xf(s=(side,1,1)):
   g.block((30.178,.481,16.34),(43.02,4.018,33.67),h.grey)
   for y in (-1.53,2.482):
    g.block((8.403,y,10.62),(2.712,1.157,21.65),h.pale)
    g.block((6.896,y,10.234),(.331,1.286,20.61),h.wear)
    g.block((6.793,y,10.234),(.211,1.343,20.649),h.acc)
    for fi in range(2):
     d.block((6.621,y+fi*.231-.115,10.227),(.193,.117,20.453),h.patina)
   for j in range(6):
    d.block((6.465,-.365-j*.199,10.245),(.236,.071,20.477),h.gilt if j in (1,3,5) else h.trim)
    d.block((6.465,1.011+j*.199,10.245),(.236,.071,20.477),h.trim)
   for y in [-2.074,3.009]:
    g.block((7.396,y,10.223),(.457,.818,20.574),h.cha)
    d.block((7.397,y,10.257),(.239,.899,20.51),h.bronze)
    for i in [1,-1]:d.block((7.395+.068*i,y,10.317),(.029,.941,20.51),h.lightgold)
   d.block((7.038,-2.231,10.316),(.081,.143,20.533),h.reflect)
   d.block((7.069,3.106,10.316),(.056,.151,20.533),h.quartz)
   for j in range(8):
    z=1.343+2.553*j
    g.block((8.485,-2.182,z),(.69,.648,2.535),h.pale if j%4 else h.cha)
    g.block((8.03,-2.341,z),(.13,.342,2.538),h.stainstone)
    studs(d,(7.188,-2.471,z),5,(0,0,1),.436,.033,h.bronze)
   # Hand-scale access, shielded on the exterior face.
   g.rounded((7.431,-2.612,1.303),(.442,.29,1.226),.126,h.patina,'XZ')
   plate(d,7.431,-2.761,1.303,.378,1.162,h.forge,h.acc,h.trim,.032)
   scribe.rounded((7.431,-2.792,1.411),(.281,.029,.496),.042,h.screen,'XZ')
   for i in range(5):
    scribe.block((7.431,-2.814,1.613-i*.046),(.158,.012,.011),h.reflect if i==0 else h.jade)
   for i in range(4):
    for k in range(3):
     scribe.rounded((7.362+k*.069,-2.806,1.117-i*.071),(.043,.055,.031),.008,h.gilt if i%2==k else h.steel,'XZ',3)
   for x in [6.99,7.843,8.411]:
    cornice(d,(x,-1.972,0),.624,1.011,[(0,.059,h.grey),(.148,.059,h.chalk if hasattr(h,'chalk') else h.lime),(.212,.02,h.trim),(.261,.024,h.acc),(.29,.018,h.umber),(.472,0,h.cha)],.04,3)
 # Header, the high horizontal controls frame the crowns.
 g.block((0,.427,27.37),(20.3,4.051,13.146),h.pale)
 for y in (-2.421,3.039):
  for z,w,dep,high,m in [(20.596,17.819,.976,.334,h.patina),(20.892,17.885,1.3,.282,h.forge),(21.172,18.2,1.514,.3,h.gilt),(21.446,18.3,1.758,.28,h.stainstone),(22.26,18.4,1.891,1.37,h.pale),(22.951,18.7,2.17,.096,h.acc)]:
   g.block((0,y,z),(w,dep,high),m)
  for s in [-1,1]:
   path=[(s*6.824,19.009),(s*6.877,20.939),(s*4.766,20.939),(s*5.961,20.134)]
   d.extrude(path,y-.441,.882,h.gilt,'XZ')
 with d.xf((0,-3.35,21.87),(pi/2,0,0)):
  wheel(d,(0,.49,0),1.619,.129,h.sun,h.wear,16)
 for s in (-1,1):
  for j in range(4):
   spline=bez((s*1.618,-3.414,21.658+j*.237),(s*3.788,-3.414,21.716+j*.286),(s*6.121,-3.414,22.007+j*.076),(s*7.315,-3.414,22.653+j*.046),24)
   d.rope(spline,[.076*(1-.65*u) for u in np.linspace(0,1,len(spline))],h.gilt,9)
 d.block((0,-2.597,20.198),(12.242,.266,.078),h.reflect)
 for j in range(14):
  d.block((0,-.881+j*.153,20.518),(13.67,.084,.172),h.bronze if j%4 else h.forge)
  if j%2==0:d.block((0,-.816+j*.153,20.601),(13.56,.046,.083),h.gap)
 g.finish();d.finish();scribe.finish()


def piers(h,co,simple=False):
 g=Batch('Four guardians   /   alabaster, ash and verdigris',co,bv=.039)
 d=Batch('Temple stone   /   return, frames and casting',co,bv=.012)
 j=Batch('The four arts   /   chasing',co,bv=.0036)
 for i,x in enumerate([-36.,-13.19,13.19,36.]):
  si=1 if i<2 else -1
  with g.xf((x,0,0)),d.xf((x,0,0)),j.xf((x,0,0)):
   cornice(g,(0,-5.543,-.174),8.191,5.032,[(0,.419,h.blueshale),(.471,.419,h.cha),(.517,.38,h.grey),(.648,.348,h.umber),(.765,.301,h.bronze),(.793,.285,h.grey),(.846,.277,h.dune),(1.31,.171,h.blueshale),(1.36,.14,h.acc),(1.418,.12,h.trim),(1.49,.109,h.pale),(1.838,.235,h.cha),(1.869,.262,h.wear),(1.978,.277,h.acc),(2.104,.292,h.cha),(2.392,.294,h.grey),(2.422,.289,h.trim),(2.568,.236,h.gilt),(2.697,.12,h.blueshale),(2.787,.03,h.stainstone)],.313,8)
   d.block((0,-8.371,.659),(7.909,.065,.036),h.quartz)
   d.block((0,-8.388,1.911),(7.909,.055,.062),h.alabaster)
   j.block((0,-8.367,2.121),(7.81,.064,.293),h.patina)
   if not simple:inscription(j,(0,-8.401,2.125),6.318,.213,.036,h.gilt,23+i,31)
   # The relief is set deep into the face. The plate behind it is divided into offset courses.
   g.block((0,-2.64,17.62),(8.45,3.68,33.896),h.stainstone)
   for k in range(8):
    z=3.817+k*2.615
    g.block((0,-4.494,z),(7.52,.266,2.589),h.grey if k in (2,6) else h.stainstone)
    d.block((0,-4.619,z-1.287),(7.291,.031,.064),h.stain)
   for s in [-1,1]:
    cornice(g,(3.952*s,-4.563,1.34),.899,3.067,[(0,.216,h.pale),(.819,.138,h.wear),(1.024,.166,h.acc),(1.126,.143,h.grey),(1.263,.074,h.cha),(19.461,-.048,h.pale),(19.832,-.008,h.cha),(20.912,.186,h.bronze),(21.514,.249,h.trim),(21.751,.25,h.grey),(23.7,.269,h.pale),(30.42,.244,h.cha)],.07,3)
    d.block((3.731*s,-6.118,12.61),(.13,.116,19.894),h.patina)
    d.block((3.731*s,-6.175,12.61),(.054,.108,19.894),h.gilt)
    for a in [0,1,2]:
     d.block((s*(3.102+.138*a),-4.728-.347*a,12.539),(.17,.597,19.4),[h.cast,h.stain,h.acc][a])
    for k in range(21):
     z=3.1+k*.913
     path=[(4.37*s,z-.46),(4.391*s,z+.46),(3.915*s,z+.46),(3.915*s,z+.133),(4.145*s,z+.061),(4.128*s,z-.34),(3.991*s,z-.344),(3.991*s,z-.46)]
     d.extrude(path,-6.25,.316,h.gilt if k%3==0 else h.cast)
     if not simple:
      j.block((s*4.196,-6.253,z+.257),(.262,.108,.065),h.sun)
      j.block((s*4.28,-6.247,z-.011),(.074,.105,.437),h.wear)
    for k in range(1,10):
     d.block((s*4.414,-4.508,3.516+k*1.93),(.106,2.897,.061),h.patina)
    d.block((4.451*s,-4.753,12.644),(.173,1.27,17.713),h.patina)
    d.block((4.542*s,-4.753,12.666),(.078,.249,17.09),h.acc)
    d.block((4.585*s,-4.753,12.666),(.052,.112,16.84),h.quartz)
   g.block((0,-3.589,28.6),(8.939,5.344,11.971),h.pale)
   for k,(z,dz,dep,m) in enumerate([(22.44,.327,2.176,h.umber),(22.695,.097,2.377,h.gilt),(22.838,.18,2.526,h.wear),(23.023,.229,2.59,h.cha),(23.644,.991,2.724,h.pale),(24.224,.124,2.727,h.bronze),(24.405,.197,2.899,h.trim),(24.604,.179,3.18,h.acc),(24.829,.247,3.27,h.wear)]):
    g.block((0,-5.588,z),(8.949+.09*k,dep,dz),m)
   for k in range(4):
    g.block((0,-6.229,25.931+k*2.077),(8.728,.269,2.053),h.pale if k%2 else h.cha)
    for s in [-1,1]:d.block((s*4.011,-6.424,25.931+k*2.077),(.317,.29,2.063),h.bronze)
   with d.xf((0,-4.715,14.228),(pi/2,0,0)):
    d.cyl((0,0,0),3.096,.221,h.patina,80)
    for k in range(4):
     d.hoop((0,0,.08+.026*k),2.928-k*.141,.067,h.acc if k%2 else h.wear,80,8)
    if not simple:
     for k in range(32):
      with j.xf((0,-4.873,14.228),(pi/2,0,0)),j.xf(r=tau*k/32):
       j.extrude([(0,2.277),(-.046,1.874),(0,1.093),(.046,1.874)],.0,.076,h.gilt,'XY')
   # Semicircle of grazing lights under the baldachin
   for k in range(-4,5):
    d.cyl((k*.742,-6.316,22.27),.082,.146,h.alabaster,16)
    d.hoop((k*.742,-6.316,22.243),.114,.029,h.gilt,18)
   g.cyl((0,-5.956,2.681),2.162,.184,h.wear,56)
   d.band((0,-5.956,2.707),2.132,2.227,.143,h.gilt,56)
  if not simple:
   scale=(12.88 if i in [0,3] else 13.592)/CAST[['Tisse','Voll','Salme','Una'][i]].H
   instance(founder(h,i),'Ancient • '+str(i+1),(x,-5.966,2.772),co,r=si*rad(3.07),s=(scale*.924,scale*.568,scale))
  # Lateral clerestory and processional shims.
 for s in [-1,1]:
  with g.xf((s*24.67,0,0)),d.xf((s*24.67,0,0)),j.xf((s*24.67,0,0)):
   for i in range(-2,3):
    for k in range(11):
     g.block((2.63*i,-1.66,1.644+k*3.206),(2.611,.596,3.181),h.pale if (k+i)%4 else h.cha)
   for k in (-1,1):
    x=5.616*k
    cornice(g,(x,-2.009,0),1.43,1.272,[(0,.581,h.grey),(.679,.58,h.acc),(.79,.39,h.cha),(2.07,.26,h.grey),(2.18,.36,h.gilt),(2.39,.33,h.pale),(27.1,-.146,h.grey),(27.99,.311,h.pale),(31.3,.354,h.pale)],.264,5)
    d.block((x,-2.794,15),(.313,.225,24.),h.bronze)
    d.block((x,-2.915,15),(.113,.155,23.948),h.quartz)
   g.rounded((0,-1.94,10.92),(7.454,.619,23.851),1.437,h.wear,'XZ')
   nested(d,0,-2.195,10.935,7.468,23.846,[(0.,0.,h.gilt),(.154,.238,h.patina),(.371,.288,h.cast),(.567,.154,h.wear),(.688,.151,h.gilt),(.734,.166,h.acc),(.833,.04,h.stain)],radius=1.457)
   for i in range(-5,6):
    d.block((i*.486,-2.251,10.289),(.321,.292,21.14),h.patina)
    j.block((i*.486,-2.409,10.289),(.026,.13,21.141),h.gilt)
   with j.xf((0,-2.531,10.402),(pi/2,0,0)):wing(j,(0,0,0),2.961,.148,h.acc,h.wear)
   for i in [-1,1]:
    g.block((1.174*i,-2.512,3.449),(2.314,.543,7.098),h.stain)
    d.block((1.174*i,-2.758,3.392),(2.199,.228,6.801),h.patina)
    nested(d,1.174*i,-2.862,3.409,2.087,6.553,[(.0,.0,h.gilt),(.051,.141,h.cast),(.177,.142,h.wear),(.226,.012,h.stain)],radius=.451)
 g.block((0,-1.445,28.152),(21.088,1.59,9.539),h.stainstone)
 for k in range(-16,17):
  g.block((k*.582,-2.54,27.17),(.497,1.008,7.653),h.pale)
  d.block((k*.582,-3.096,26.279),(.121,.202,4.991),h.acc)
  if k%2==0:d.block((k*.582,-3.207,26.087),(.057,.053,3.724),h.reflect)
 for z,dy,dz,m in [(30.718,8.571,.361,h.stain),(31.132,9.04,.41,h.acc),(31.725,9.917,.795,h.cha),(32.673,10.71,1.152,h.grey),(33.495,11.22,.434,h.bronze),(34.611,10.6,1.779,h.pale),(35.842,11.11,.491,h.acc),(36.118,11.378,.372,h.blueshale)]:
  g.block((0,-1.866,z),(104.2,dy,dz),m)
 d.block((0,-6.008,30.673),(86.533,.131,.37),h.alabaster)
 for k in range(-28,29):d.block((1.84*k,-7.172,32.587),(1.443,.392,.95),h.cha)
 if not getattr(h,"site",False):
  g.block((0,47.9,158.475),(92.,29.486,245.),h.grey)
  for i in range(-6,7):
   for k in range(5):g.block((6.9*i,31.423,43.35+14.322*k),(6.885,4.32,14.283),h.cha)
 g.finish();d.finish();j.finish()

def gate(a,h,co,detail=True):
 steps(h,co);plaza(h,co);portal(h,co);piers(h,co,simple=not detail)

