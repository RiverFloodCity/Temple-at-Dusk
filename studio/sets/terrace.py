"""North loggia. Successive bays from the reception court to the ship gallery."""
from lib.lookout import *
from lib.statuary import plinth
from cast.passage import *
from sets.transit import ships,flight
ORIGIN=(178.26,356.75,425.83)
PITCH=6.895
RAIL=3.121
COPING=1.061
CEIL=5.97
T=V((0,0,1))
def stonecut(h):
 h.curtain=stone('Linen cast • sea ash','#9e8e78',.421,'grey_plaster_02',2.387,.082,.111)
 h.plinth=stone('Indigo basalt','#393639',.323,'granite_tile_03',2.13,.137,.49,dark=True)
 h.moss=stone('Grove • serpentine','#334446',.254,'marble_01',3.48,.166,.285,True,True)
 h.onyx=stone('Gnomon • purple-grey','#483539',.211,'marble_01',3.21,.167,.38,True,True)
 h.polish=stone('Reception • Opal cream','#a59081',.278,'marble_01',4.14,.211,.201,True)
 h.el=emit('Column opal','#ffd094',3.276)
 h.flash=emit('Loggia alabaster','#ffe3ac',7.246)
 h.jewel=emit('Attendant • transit','#62f5f8',2.165)
def paving(h,co):
 # Two gauges of tile, thin dark joints, leaf bronzes through the threshold.
 g=Batch('Pavement / portico',co,bv=.0026)
 g.block((0,-4.56,-.281),(53.,16.364,.362),h.plinth)
 dx=PITCH/4
 for i in range(-14,14):
  for j in range(-9,3):
   x=(i+.5)*dx;y=(j+.5)*1.116
   floortile(g,x,y,.0,dx,1.116,h.onyx if j in (1,-3,-6) else h.moss if j==2 else h.polish if j>=-2 else h.tile,.12,.0043)
 for a,r,m in [(2.927,.136,h.plinth),(2.849,.024,h.brass),(2.512,.019,h.brass),(2.454,.068,h.umber),(2.153,.048,h.brass),(2.083,.041,h.russet),(2.036,.013,h.brass),(1.211,.067,h.russet),(1.102,.03,h.lightgold),(-.989,.016,h.copper),(-1.126,.036,h.brass),(-1.189,.019,h.brass),(-2.277,.085,h.brass),(-2.373,.012,h.brass),(-3.582,.14,h.bronze),(-5.93,.086,h.umber)]:
  g.block((0,a,-.006),(47.62,r,.014),m)
 for j in [-3,-2,-1,0,1,2]:
  x=PITCH*(j+.5)
  for s in [-1,1]:
   g.block((x+s*1.147,.03,-.003),(.013,4.398,.008),h.brass)
   g.block((x+s*1.206,.03,-.003),(.024,4.398,.008),h.copper)
 g.finish()
 g=Batch('Pavement   /   pectoral leaves',co)
 for j in range(-42,43):
  x=j*PITCH/12.
  for y,z in [(-2.048,.314),(1.986,-.314)]:
   g.extrude(leafpath(x,y,.093,z),.0002,.001,h.russet,'XY')
   for s in (-1,1):g.extrude(leafpath(x+.027*s,y+.26*z,.053,z*1.15,bend=.176*s),.0002,.001,h.ochre,'XY')
   g.extrude([(x,y+z*1.301),(x+.04,y+z*1.68),(x,y+z*2.136),(x-.04,y+z*1.68)],.0001,.0012,h.brass,'XY')
 for i in (-1,0,1):
  x=i*PITCH
  for s in [-1,1]:
   for r,b in [(.679,.011),(.713,.044),(.801,.023)]:
    g.band((x,s*1.571,.0005),r-b,r,.0011,h.bronze,81,False)
  for y in (-1.57,1.57):wheel(g,(x,y,.0012),.465,.0014,h.brass,h.trim,16,False)
 g.finish()
def rail(h,co):
 g=Batch('Balustrade   /   soffit and tapered cap',co,bv=.0047)
 k=Batch('Balustrade   /   openwork',co,bv=.0021)
 for i in range(-3,4):
  with g.xf((PITCH*i,RAIL,0)),k.xf((PITCH*i,RAIL,0)):
   for z,w,depth,m in [(-.438,1.226,.394,h.green if hasattr(h,'green') else h.moss),(-.201,1.07,.205,h.curtain),(-.11,.731,.167,h.lime),(-.012,.516,.146,h.plinth),(.091,.412,.074,h.umber),(.167,.361,.086,h.bronze),(.219,.284,.088,h.curtain),(.264,.196,.036,h.brass),(.889,.137,.043,h.bronze),(.924,.147,.052,h.ink),(.961,.181,.068,h.brass),(.989,.211,.042,h.umber),(1.038,.239,.071,h.ebony)]:
    g.block((0,0,z),(PITCH-.004,w,depth),m)
   k.rod((-PITCH/2,-.118,1.009),(PITCH/2,-.118,1.009),.0074,h.lightgold,14)
   k.rod((-PITCH/2,-.084,.901),(PITCH/2,-.084,.901),.011,h.amber,15)
   for j in range(-5,6):
    x=j*PITCH/12
    g.taper(x,0,.276,.873,.049,.094,.044,.078,h.trim)
    k.rod((x,-.047,.269),(x,-.041,.881),.009,h.brass,12)
    k.rounded((x,0,.319),(.089,.126,.116),.013,h.bronze)
    for s in (-1,1):
     k.extrude([(x+s*u,z) for u,z in [(.027,.274),(.027,.611),(.045,.603),(.076,.434),(.201,.279),(.174,.279),(.071,.381),(.041,.483)]],-.019,.044,h.bronze)
     k.rod((x+.033*s,0,.714),(x+.128*s,0,.877),.012,h.brass,8,.0143)
    k.oval((x,-.051,.648),(.025,.019,.064),h.brass,18,7)
   for s in (-1,1):
    x=2.297*s
    g.taper(x,0,.233,.983,.157,.158,.111,.147,h.lime)
    g.rounded((x,-.082,.595),(.076,.037,.514),.027,h.bronze,'XZ')
    g.rounded((x,-.101,.641),(.029,.016,.303),.013,h.el,'XZ')
    k.rounded((x,0,.947),(.176,.199,.112),.024,h.lightgold)
    k.rounded((x,0,1.1),(.234,.262,.066),.039,h.bronze)
 g.finish();k.finish()
def chisel(g,x,y,z,scale,h):
 # Recessed relief tile. The lower vertical returns on the raised sides form a channel.
 with g.xf((x,y,z),0,scale):
  g.rounded((0,.015,0),(.96,.123,.96),.046,h.sand,'XZ')
  g.rounded((0,-.016,0),(.86,.109,.851),.036,h.umber,'XZ')
  for i in range(3):
   w=.82-.183*i
   path=[(x,z+.034*i) for x,z in rounded(w,w,.067,4)]
   g.border(path,-.111-.023*i,.06+.023*i,.046,h.lime)
  with g.xf((0,-.167,.065),(pi/2,0,0)):wing(g,(0,0,0),.135,.039,h.brass,h.sand)
  g.block((.0,-.14,-.316),(.101,.161,.24),h.curtain)
def pier(h,name,inner=False):
 co=collection(name,False)
 g=Batch('Stanchion   /   mouldings',co,bv=.0037)
 j=Batch('Stanchion   /   chased reveals',co,bv=.00165)
 s=.878 if not inner else 1.
 with g.xf(s=(s,s,1)),j.xf(s=(s,s,1)):
  cornice(g,(0,0,0),1.174,1.114,[(0,.221,h.plinth),(.113,.221,h.plinth),(.136,.204,h.trim),(.156,.203,h.brass),(.183,.183,h.bronze),(.307,.118,h.umber),(.329,.118,h.curtain),(.412,.084,h.curtain),(.441,.074,h.ink),(1.21,.067,h.umber),(1.263,.081,h.bronze),(1.31,.093,h.brass),(1.366,.068,h.lime),(1.404,.062,h.curtain),(1.416,.042,h.umber),(1.457,.026,h.bronze),(1.49,.017,h.umber),(4.78,-.061,h.curtain),(4.81,-.061,h.lime),(4.977,-.058,h.bronze),(5.031,-.018,h.trim),(5.08,.013,h.brass),(5.117,.058,h.curtain),(5.201,.122,h.lime),(5.477,.197,h.lime),(5.507,.23,h.umber),(5.563,.242,h.brass),(5.63,.292,h.umber),(5.792,.377,h.curtain),(6.188,.365,h.lime)],.144,6)
  for r in range(4):
   b=.559 if r%2==0 else .588
   with g.xf(r=r*pi/2),j.xf(r=r*pi/2):
    g.rounded((0,-b-.083,.804),(.936,.09,.694),.052,h.plinth,'XZ')
    g.rounded((0,-b-.132,.798),(.853,.031,.677),.037,h.umber,'XZ')
    chisel(g,0,-b-.151,.823,.55,h)
    for ix in [-1,1]:
     g.block((ix*.368,-b-.147,.791),(.043,.069,.651),h.bronze)
     g.taper(ix*.426,-b-.045,1.437,5.107,.167,.167,.153,.132,h.sand,-ix*.035,.062)
     j.rod((ix*.427,-b-.136,1.423),(ix*.391,-b-.044,5.116),.0181,h.brass,13)
    g.taper(0,-b-.046,1.449,4.877,.653,.12,.571,.142,h.umber,0,.056)
    g.taper(0,-b-.098,1.477,4.841,.57,.12,.462,.141,h.trim,0,.061)
    g.taper(0,-b-.139,1.519,4.801,.498,.102,.381,.142,h.plinth,0,.055)
    for lx in (-1,1):
     j.rod((lx*.216,-b-.193,1.577),(lx*.157,-b-.153,4.748),.009,h.lightgold,12)
    if (r%2==0)==inner:
     g.rounded((0,-b-.215,2.922),(.293,.18,2.576),.125,h.bronze,'XZ')
     g.rounded((0,-b-.319,2.922),(.236,.151,2.489),.093,h.trim,'XZ')
     g.rounded((0,-b-.39,2.933),(.174,.109,2.361),.078,h.el,'XZ')
     for side in (-1,1):
      j.rod((side*.079,-b-.414,1.796),(side*.079,-b-.414,4.097),.008,h.lightgold,9)
     for z in [1.871,1.946,3.937,4.012]:j.rounded((0,-b-.434,z),(.208,.086,.028),.017,h.brass)
    else:
     g.taper(0,-b-.196,1.682,4.61,.332,.048,.21,.043,h.bronze,0,.047)
     g.taper(0,-b-.226,1.769,4.552,.259,.034,.153,.034,h.sand,0,.053)
     g.taper(0,-b-.243,1.778,4.501,.121,.035,.089,.023,h.lime,0,.049)
     for s0 in (-1,1):j.rod((s0*.05,-b-.266,1.858),(s0*.029,-b-.209,4.452),.008,h.brass,12)
    for ix in [-1,0,1]:chisel(j,ix*.365,-b-.169,5.312,.35,h)
    for r0,z in [(.25,1.307),(.264,4.901)]:
     for ix in (-1,0,1):j.oval((r0*ix,-b-.122,z),(.029,.022,.033),h.copper,12,6)
 g.finish();j.finish()
 return co
def columns(h,co):
 outer=pier(h,'Cantilevered pier')
 inner=pier(h,'Pier of the inner arcade',True)
 for i in range(-3,3):
  x=(i+.5)*PITCH
  instance(outer,'Outboard %d'%i,(x,2.201,0),co)
  instance(inner,'Inboard %d'%i,(x,-2.684,0),co)
 g=Batch('Ceiling   /   superposed beams',co,bv=.012)
 k=Batch('Ceiling   /   light chambers',co,bv=.0032)
 g.block((0,-3.887,6.168),(46.72,15.286,.524),h.umber)
 for y in (-9.116,-2.684,2.201):
  for z,dh,w,m in [(5.839,.343,2.439,h.curtain),(5.681,.124,2.13,h.umber),(5.603,.091,2.041,h.brass),(5.381,.342,1.931,h.sand),(5.232,.074,1.769,h.umber),(5.118,.146,1.573,h.lime),(4.989,.194,1.23,h.basalt)]:g.block((0,y,z),(44.783,w,dh),m)
  for dy in (-.385,.385):k.block((0,y+dy,4.884),(44.78,.026,.028),h.el)
 for i in range(-3,3):
  x=(i+.5)*PITCH
  for z,dx,dz,m in [(5.741,1.922,.47,h.lime),(5.469,1.843,.078,h.bronze),(5.29,1.421,.265,h.curtain),(5.138,1.357,.082,h.brass)]:
   g.block((x,-3.627,z),(dx,12.54,dz),m)
  for dy in (-.498,.498):k.block((x+dy,-3.642,5.113),(.041,12.559,.151),h.el)
 for i in range(-2,3):
  for y in (-5.956,-.191):
   with k.xf((i*PITCH,y,5.817)):
    k.cyl((0,0,.041),1.361,.216,h.curtain,64)
    k.cyl((0,0,-.082),1.124,.154,h.umber,64)
    k.cyl((0,0,-.171),1.072,.052,h.bronze,64)
    k.cyl((0,0,-.26),.994,.154,h.el,64)
    k.cyl((0,0,-.29),.967,.16,h.bronze,64)
    with k.xf((0,0,-.39),(pi,0,0)):wheel(k,(0,0,0),.74,.022,h.lime,h.copper,16,True)
 g.finish();k.finish()
def reception(h,co):
 g=Batch('Consular reception   /   service wall',co,bv=.006)
 for p,r,L in [((0,-10.24,0),pi,43.),((-20.686,-3.452,0),pi/2,13.226),((20.686,-3.452,0),-pi/2,13.226)]:
  with g.xf(p,r):
   g.block((0,.186,2.968),(L,.491,6.413),h.sand)
   n=round(L/2.669)
   for k in range(n):
    x=(k+.5)*L/n-L*.5
    g.block((x,-.044,2.876),(L/n-.039,.227,5.644),h.curtain if k%4 else h.sand)
    g.rounded((x,-.169,2.642),(L/n-.222,.126,4.416),.179,h.lime,'XZ')
    g.rounded((x,-.211,2.652),(L/n-.347,.147,4.275),.139,h.umber,'XZ')
    g.rounded((x,-.278,2.658),(L/n-.571,.114,4.043),.116,h.sand,'XZ')
    for z in (.271,.767,4.613,4.749):g.block((x,-.351,z),(L/n-.139,.116,.063),h.bronze)
    if k%3:
     with g.xf((x,-.342,2.771),(pi/2,0,0)):wing(g,(0,0,0),.867,.061,h.lime,h.lightgold)
    else:
     g.rounded((x,-.391,2.21),(1.633,.443,3.868),.364,h.ink,'XZ')
     for s in (-1,1):
      g.rounded((x+.376*s,-.632,2.122),(.713,.078,3.73),.058,h.walnut,'XZ')
      g.block((x+.331*s,-.687,2.198),(.041,.043,2.466),h.brass)
 # A pair of inner archways marking arrival passage from the visitors' lifts.
 for x in (-8.771,9.142):
  with g.xf((x,-.617,0),pi/2 if x<0 else -pi/2):
   for s in (-1,1):
    g.block((s*2.655,0,2.224),(1.293,.645,4.611),h.curtain)
    g.block((s*2.087,-.331,2.119),(.376,.331,4.357),h.sand)
    g.block((s*2.001,-.502,1.859),(.159,.143,4.129),h.bronze)
    g.rounded((s*2.004,-.579,2.011),(.061,.04,3.823),.028,h.el,'XZ')
   g.rounded((0,0,4.823),(6.744,.619,1.65),.446,h.curtain,'XZ')
   g.block((0,0,4.186),(5.422,.742,.208),h.lintel if hasattr(h,'lintel') else h.bronze)
 g.finish()
 co2=collection('Reception   /   clearance and ledger')
 for i in (-1,1):
  x=i*6.897
  g=Batch('Rounded desk   /   credentials',co2,bv=.0049)
  with g.xf((x,-1.751,0),pi*.21*i):
   for z,w,d,off,b,m in [(.068,2.495,1.024,.033,.138,h.plinth),(.158,2.372,1.01,.03,.071,h.brass),(.51,2.316,.958,.049,.677,h.moss),(.804,2.44,.996,.03,.193,h.bronze),(.927,2.511,1.095,0,.172,h.sand),(1.028,2.56,1.119,0,.081,h.onyx),(1.089,2.596,1.138,.001,.029,h.brass),(1.133,2.632,1.209,0,.084,h.moss)]:
    g.rounded((0,off,z),(w,d,b),d*.445,m,n=14)
   for s in [-1,1]:
    g.rounded((0,s*.488,.511),(1.247,.032,.468),.145,h.umber,'XZ')
    g.rounded((0,s*.518,.496),(1.132,.036,.382),.106,h.brass,'XZ')
    g.rounded((0,s*.542,.487),(1.032,.027,.297),.091,h.moss,'XZ')
    for k in range(-6,7):g.block((k*.067,s*.563,.482),(.036,.022,.144),h.copper)
   if 'warrant' in sc().get('Variant','').split('+'):
    from sets.register import reader
    reader(h,co2,g,i)
    g.finish()
    instance(plinth(h,int(3+i)),'Sentinel',(i*9.352,1.724,0),co2,r=i*.362)
    continue
   with g.xf((-.316,-.103,1.194),(rad(17),0,0)):
    g.rounded((0,0,.0),(.773,.51,.107),.064,h.trim)
    g.rounded((0,0,.061),(.739,.462,.021),.059,h.screen)
    for k in range(6):
     g.block((.158,-.148+.052*k,.077),(.238-.012*k,.007,.004),h.jewel if k%3 else h.white)
    g.band((-.178,.015,.078),.113,.123,.004,h.blue,56)
    g.band((-.178,.015,.078),.064,.078,.004,h.amber,46)
   for l in range(4):g.rounded((.46,-.046,1.201+l*.036),(.383,.35,.032),.017,h.ebony if l%2 else h.bronze)
   g.cyl((.788,.178,1.271),.091,.224,h.steel,32)
   g.cyl((.788,.178,1.399),.101,.046,h.jewel,32)
  g.finish()
  instance(plinth(h,int(3+i)),'Sentinel',(i*9.352,1.724,0),co2,r=i*.362)
 # A bench beyond the arrival point, separate cushions, shoe rail below.
 g=Batch('West gallery   /   waiting bench',co,bv=.014)
 for i in range(-2,3):
  with g.xf((PITCH*i,-8.126,0),pi):
   g.rounded((0,0,.132),(3.533,.917,.264),.104,h.umber)
   g.rounded((0,0,.288),(3.431,.848,.071),.09,h.brass)
   g.rounded((0,0,.334),(3.522,.879,.044),.089,h.plinth)
   for n in range(-2,3):
    x=n*.668
    g.rounded((x,0,.418),(.644,.808,.133),.059,h.padding)
    g.rounded((x,.381,.688),(.653,.136,.734),.149,h.walnut,'XZ')
    g.rounded((x,.347,.727),(.593,.16,.601),.126,h.padding,'XZ')
 g.finish()


def reception_cast(h,co,period=None):
 # The duty officer puts the permits away. A guard paces at the edge of the guest corridor.
 a=Actor('Dari',co,(-7.383,-2.601,0),142.205,suit='page',lod=1)
 def note(q,t,f):
  e=step(f,7,49)
  q['head']=(22*e+5.23,1.81,-3.4+18.3*e)
  q['arms']['L']=dict(at=(.156+.066*e,-.463,1.401-.076*e),pole=(.78,.649,-1.),fingers=(.33,-.921,-.447),thumb=(-.612,.573,.614),curl=.118)
  q['arms']['R']=dict(at=(-.34,-.124,1.018),pole=(-.48,.649,-1.),fingers=(-.01,-.58,-1),thumb=(.4,-1,.12),curl=.261)
  q['gaze']=(4.,-6.+8.*e)
 if 'warrant' in sc().get('Variant','').split('+'):
  from sets.register import clearance
  clearance(a,h,co)
 else:quiet(a,blinks=[41],acting=note)
 watch='watchman' in sc().get('Variant','').split('+')
 a=Actor('Kesen',co,(-7.365,1.671,0),53,suit='vigil',lod=1,prop='pike',grasp=watch)
 if watch:
  from cast.arrival import vigilance
  vigilance(a,-1,False,period=period)
  return
 from cast.props import hold
 def standby(q,t,f):
  r=hold(a,(-.337,-.227,1.05),(-.056,-.039,1.))
  q['arms']['R']=r['arms']['R'];q['prop']=r['prop']
  q['head']=(2.86+.76*sin(3*t),0.,17.39-9.4*step(f,32,81))
 quiet(a,blinks=[],acting=standby)
def shoot(a,co):
 cam('Loggia • along the wall',(-9.129,1.374,1.492),(1.122,-.368,1.743),32,co)
 cam('Loggia • inward',(1.953,2.682,1.414),(-3.397,-2.104,1.777),23,co)
 cam('Loggia • brass',(-1.029,2.216,1.142),(-2.153,3.118,.811),52,co,10.4)
 cam('Loggia • close fillets',(-1.516,2.682,1.207),(-2.284,3.105,.951),55,co,14.6)
 cam('Loggia • chisel',(-1.332,.911,1.571),(-3.555,1.363,1.187),44,co,17.)
 cam('Loggia • sweep',(.442,1.682,.964),(-1.908,3.006,.787),47,co,15.4)
 cam('Welcoming committee',(-4.291,-5.041,1.976),(-6.899,-1.096,1.373),36,co)
 cam('Earrings',(-.319,-1.43,1.622),(-.359,-.108,1.594),77,co)
 if a.shot=='S19':
  o=cam('XIX   /   west passage',(-.731,-4.764,1.453),(-4.197,.762,1.504),39,co,3.19,5.5)
  if 'register' in a.variant:
   # Let the console stay in the foreground until the pulse has finished.
   travel(o,[(0,(-6.346,-5.725,1.641),(-6.394,.26,1.348),(-6.63,-1.863,1.361),34),
             (.098,(-6.131,-5.648,1.671),(-5.889,.419,1.314),(-6.615,-1.713,1.353),35),
             (.223,(-5.079,-5.218,1.614),(-4.298,.561,1.199),(-4.26,.538,1.4),36.44),
             (.375,(-3.068,-4.833,1.471),(-2.416,.492,1.164),(-2.808,.721,1.354),39.56),
             (.575,(-1.495,-4.393,1.361),(-1.224,.474,1.191),(-1.584,.611,1.368),39.91),
             (.754,(-.802,-3.95,1.339),(-.342,.386,1.207),(-.862,.36,1.493),38.21),
             (1,(-.371,-3.672,1.382),(-.018,-.078,1.347),(-.377,-.065,1.476),44)])
   for f,k in [(1,5.161),(16,5.077),(29,3.195),(53,3.343)]:key(o.data.dof,'aperture_fstop',f,k)
  elif 'warrant' in a.variant:
   travel(o,[(0,(-6.243,-5.759,1.687),(-6.437,.287,1.342),(-6.741,-1.834,1.364),34),(.117,(-5.563,-5.513,1.666),(-4.978,.47,1.274),(-5.13,.293,1.431),36.7),(.233,(-4.161,-5.105,1.601),(-3.993,.642,1.266),(-3.773,.705,1.397),39),(.479,(-2.093,-4.681,1.388),(-1.948,.543,1.178),(-2.221,.791,1.317),40),(.75,(-.807,-3.946,1.339),(-.335,.392,1.203),(-.857,.362,1.497),38),(1,(-.371,-3.672,1.382),(-.018,-.078,1.347),(-.377,-.065,1.476),44)])
  elif 'desk' in a.variant:
   travel(o,[(0,(-5.846,-5.657,1.657),(-6.149,.358,1.336),(-5.19,.522,1.42),35),(.184,(-4.764,-5.387,1.625),(-4.137,.731,1.257),(-3.93,.795,1.41),39),(.479,(-2.093,-4.681,1.388),(-1.948,.543,1.178),(-2.221,.791,1.317),40),(.75,(-.807,-3.946,1.339),(-.335,.392,1.203),(-.857,.362,1.497),38),(1,(-.371,-3.672,1.382),(-.018,-.078,1.347),(-.377,-.065,1.476),44)])
  elif 'pillar' in a.variant:
   travel(o,[(0,(-4.885,-4.972,1.508),(-5.024,.532,1.241),(-4.7,.815,1.42),47),(.317,(-3.324,-4.41,1.578),(-3.332,.526,1.279),(-3.04,.781,1.471),41),(.71,(-1.04,-3.585,1.391),(-.479,.303,1.218),(-1.394,.431,1.532),36),(1,(-.319,-3.239,1.396),(-.041,.02,1.351),(-.353,-.058,1.488),39)])
  else:
   travel(o,[(0,(-.668,-5.65,1.363),(-4.707,.497,1.472),(-4.83,.78,1.433),55),(.327,(-.519,-5.037,1.443),(-3.224,.601,1.375),(-3.11,.797,1.49),49),(.751,(-.261,-4.238,1.327),(-.271,.157,1.291),(-1.06,.331,1.507),38),(1,(-.205,-3.811,1.235),(-.012,-.072,1.229),(-.41,-.158,1.432),43)])
  return o
 if a.shot=='S20':
  o=cam('XX   /   Passing',(.047,-1.84,1.151),(0.,-.193,1.068),69,co,4.16,1.61)
  if 'bridge' in a.variant:
   from sets.vigil import bridge
   return bridge(o,False)
  if 'still' in a.variant:
   travel(o,[(0,(-.367,-2.829,1.373),(-.055,0,1.317),(0,-.19,1.06),47),(.367,(-.194,-2.531,1.276),(.0,-.074,1.264),(0,-.204,1.036),47),(.621,(.04,-2.342,1.411),(.01,-.145,1.591),(.12,-.064,1.593),56),(1,(.304,-2.788,1.542),(.061,-.146,1.427),(-.297,-.072,1.6),49)])
  else:
   travel(o,[(0,(-.18,-1.868,1.085),(.014,-.124,1.06),(0.,-.091,.951),64),(.259,(-.122,-1.667,1.073),(.009,-.201,1.007),(.011,-.241,.957),68),(.341,(-.082,-1.702,1.098),(.003,-.192,1.023),(.014,-.253,.949),68),(.448,(-.036,-1.974,1.229),(-.044,-.16,1.281),(-.171,-.147,1.354),56),(.553,(.013,-2.256,1.458),(-.047,-.137,1.553),(-.356,-.112,1.622),52),(.712,(.092,-2.466,1.562),(-.008,-.13,1.585),(-.371,-.104,1.634),55),(.851,(.146,-2.791,1.537),(.037,-.088,1.471),(.317,-.082,1.639),52),(1,(.193,-3.19,1.443),(.034,-.069,1.341),(.338,-.086,1.55),48)])
  return o
 # The last four seconds of the balcony lead into the exterior with one uninterrupted perspective move.
 o=cam('XXI   /   last flight',(.22,-3.521,1.424),(0,0,1.246),47,co,5.,3.61)
 if 'bridge' in a.variant:
  from sets.vigil import bridge
  return bridge(o,True)
 keys=[(0,(.229,-3.401,1.441),(.043,.0,1.314),(.32,-.075,1.443),47),(.199,(.177,-3.243,1.476),(-.01,.17,1.287),(-.23,-.31,1.48),43),(.323,(.086,-2.28,1.573),(-.059,.767,1.302),3.211,36),(.481,(-.146,.221,2.317),(-1.021,4.26,.581),6.677,32),(.651,(-.383,2.648,2.629),(-7.804,20.088,-12.506),197.,45),(.877,(-.542,3.541,2.772),(-175.48,426.64,-319.7),542.,56),(1,(-.61,3.827,2.815),(-178.41,435.32,-326.725),561.,58)]
 travel(o,keys)
 return o
def evening(a,h,co):
 twilight=('plum' in a.variant or 'mauve' in a.variant)
 world('violet' if twilight else 'blue',-35.6,4.81,.102 if twilight else .085,.283 if twilight else .318,ambient=('#638dd4',.39),drama=.87,scale=1.952)
 light('Stolen dusk',sunvec(-32.77,6.2)*4489,'SUN',.52,'#fc937d',co,(0,0,0),5.)
 # Reflections from two vertical bronzes, a little overhead sky and distant taxiways.
 for i in range(-2,2):
  x=(i+.5)*PITCH
  for s in (-1,1):
   panel(co,'Ivory core', (x+.919*s,2.17,2.833),(x+2.68*s,1.327,1.693),.151,2.002,28,'#ffc27c',122)
   panel(co,'Portal sconce',(x,-2.677+s*.958,2.811),(x,-2.697+s*2.88,1.376),.178,2.01,24,'#f9b783')
  for dy in (-1.163,1.062):
   pool(co,'Pier cap',(x,2.143+dy,5.016),(x,2.127+dy*.6,2.131),74,'#ffba78',37,.698,.267)
 for i in range(-2,3):
  x=i*PITCH
  panel(co,'Sky through the arch',(x,3.62,2.966),(x,-1.719,1.153),4.41,2.745,85,'#8bafff',121)
  panel(co,'Top return',(x,-5.748,4.934),(x,-5.631,.153),1.672,1.671,91,'#ffd4aa',117)
  if i:panel(co,'Waiting lamp',(x,0.,4.925),(x+.29,.001,.963),1.492,1.512,76,'#ffcca4',139)
 panel(co,'Pool of apricot',(-2.001,1.614,2.561),(-.398,-.146,1.467),.769,1.651,55,'#ffb778',83)
 panel(co,'Edge of the highway',(1.369,2.047,2.798),(.408,-.096,1.35),.691,1.349,51,'#a3c1f1',80)
 panel(co,'Copper across the floor',(-2.596,-1.829,1.722),(.314,.113,1.415),.868,2.098,31,'#ffbb85',76)
 panel(co,'Shaft of moonlight',(2.371,-1.892,2.421),(-.333,.191,1.426),1.751,2.181,27,'#b8d7ff',122)
 panel(co,'Cold feather',(-.295,-2.119,2.663),(.113,-.059,1.113),2.622,.676,6,'#9fbed5',127)
 if a.shot=='S19':panel(co,'Coatroom',(-6.747,-3.881,2.902),(-4.193,.556,1.507),1.75,2.29,59,'#ffca91',78)
 for o in co.objects:
  if o.type=='LIGHT' and o.data.type=='AREA':
   o.visible_glossy=False;o.data.specular_factor=0.
def surroundings(a,h):
 air=Air(-35.6,3.96,'indigo' if 'plum' in a.variant else 'blue',71,.000338,1.167)
 air.service='apron' in a.variant or 'slip' in a.variant
 air.vapor='river' in a.variant
 air.harbour=1. if 'harbour' in a.variant else .58 if 'tidal' in a.variant else 0.
 if 'flat' in a.variant:return
 paths=[(326,-6,84,43,-.021),(611,15,103,-69,.012),(981,46,107,91,-.037),(2184,98,98,-112,.023),(3011,181,123,93,.041)]
 if 'transit' in a.variant:
  if 'register' in a.variant:paths[0]=(326,-10.36,84,43,-.021)
  paths[1]=(611,11.,103,-69,.012)
  paths[2]=(981,-8.8,107,91,-.037)
  paths[3]=(2184,146.,98,-112,.023)
  paths[4]=(3011,271.,123,93,.041)
 lane_shot=26 if 'headway' in a.variant.split('+') else int(a.shot[1:])
 district(ORIGIN,lane_shot,-35.6,'blue',(-8,paths),air=air)
 if a.shot=='S19':
  root=sc().collection;before=set(root.children)
  t=Temple(air,True,True);t.gate()
  bank=collection('Threshold • beyond',False)
  for col in set(root.children)-before:
   bank.children.link(col);root.children.unlink(col)
  instance(bank,'Pier at dusk',-V(ORIGIN))
 if a.shot=='S21':
  from sets.wharf import apron
  apron(a,h,air,ORIGIN)
def build(a):
 h=House();stonecut(h)
 shell=collection('59  /  Structural bays')
 paving(h,shell);columns(h,shell);rail(h,shell);reception(h,shell)
 cast=collection('60  /  The last guests')
 if 'clear' not in a.variant:
  pair=duet(cast)
  if a.shot=='S19':crossing(pair);reception_cast(h,cast)
  if a.shot=='S20':touching(pair)
  if a.shot=='S21':crossing(pair,True)
  if hasattr(pair[0],'pendant_path'):
   from cast.jeweller import settle
   settle(pair[0],a.shot)
 lights=collection('61  /  Late-running lights')
 evening(a,h,lights);surroundings(a,h)
 if 'silk' in a.variant:
  from sets.vigil import silk
  silk(lights)
 if 'arcade' in a.variant:
  from sets.vigil import arcades
  arcades(lights)
 if a.shot=='S20' and 'convergence' in a.variant.split('+'):
  from atelier.convergence import near_field
  near_field(lights)
 if a.shot in ('S19','S20','S21') and 'lanternlight' in a.variant.split('+'):
  from sets.crossreturn import arch_returns
  arch_returns(a.shot)
 shoot(a,collection('00  /  An aside'))

