"""XXIV • last transfer. Survey north points out over the edge of the landing deck.
All blocking is in metres. A take starts just south of the courier's starboard chin."""
from lib.lookout import *
from atelier.register import RUNWAY
from atelier.pilot import Navigator
from cast.motion import *
from cast.exchange import glance
from sets.wharf import apron
ORIGIN=(-29.88,754.40,98.328)
ANCHOR=(0.,7.6,100.37-ORIGIN[2])
YAW=3.751
def has(k):return k in sc().get('Variant','').split('+')
def player(co,j,p,yaw,lod=0):
 name,suit=RUNWAY[j]
 return Actor(name,co,p,yaw,suit=suit,edition=j,lod=lod)
def support(co):
 # A concrete and steel sector of the pad, assembled like the other parts of the pier.
 deck=surface('Landing plate • eggshell grey','#7a7064',.426,.214,'concrete_floor_worn_001',repeat=5.57,grain=.357,bump=.00253,variation=.542)
 dark=mat('Landing plate • dark rubber','#2a2422',.657)
 g=Batch('Hardstanding • radius of turn',co,bv=.006)
 g.block((0.,5.,-.19),(32.,23.7,.31),dark)
 for j in range(-3,7):
  for i in range(-6,6):
   g.block((2.61*(i+.5),2.17*(j+.5),-.047),(2.597,2.161,.094),deck)
 g.finish()
def commons(a):
 air=Air(-35.6,3.951,'gold',44,.000569,1.01)
 air.service=air.berth=True
 if has('streaks'):air.vapor=True;air.density=.00106;air.near=27
 if not has('unset'):
  # Leave the near approach for the shuttle and its returning escort.
  # Far courier lanes rise across the negative space over the pier.
  lanes=(-8,[(772,253,107,44,.096),(1335,441,80,-73,.107),(2078,464,105,98,-.055)]) if has('outpost') else None
  district(ORIGIN,24,air=air,lanes=lanes,approach=True)
  apron(a,None,air,ORIGIN)
 if has('streaks'):
  import sets.hardstanding as deck
  deck.support(collection('63  /  Landing deck • near'))
 else:support(collection('63  /  Landing deck • near'))
 if has('dockmaster'):
  from sets.fleet import transfer
  transfer(collection('64  /  The returning packet'))
 elif has('keel'):
  from sets.postboat import boat
  boat(collection('64  /  The returning packet'),ANCHOR,YAW)
 else:
  from sets.transit import ships
  instance(ships(air)[3],'Courier • distant',ANCHOR,collection('64  /  Broad silhouette'),r=YAW,s=.97)
def plates(co):
 # They share an origin, but answer different supervisors. The little red
 # machine travels along the back lane first. A hesitation at the junction.
 arena={}
 for j in [31,32]:
  blue=j==31
  r=Navigator(j,co,yaw=81.3 if blue else -77.)
  arena[j]=r
  for f in range(1,sc().frame_end+1):
   if blue:
    d=eased_distance(f,(None,72.),1.482,23.)+eased_distance(f,(97.,None),1.548,18.)
    if has('keel'):d=eased_distance(f,(None,72.),1.482,23.)+eased_distance(f,(84.,None),2.237,19.)
    x=-4.119+d
    y=.164-d*.126+.209*step(f,97.,158.)
    if has('keel'):y=-.048-.126*d+.20*step(f,99.,175.)
    view=cue(f,[(1,-31.),(24,-9.413),(36,-11.71),(53,24.),(72,56.4),(84,51.3),(98,112.3),(104,114.2),(130,-6.4),(145,-3.6),(172,-32.2)])
    r.cue(f,1.,view,rock=-3.44*pulse(f,68,13)+1.2*pulse(f,76,6)+2.*pulse(f,111,10),steer=5.71*pulse(f,111,14),wink=pulse(f,77,9))
   else:
    d=(f-(18. if has('cross') else 41.))/24.*1.719
    x=2.693-d
    y=1.238-d*.063
    if has('keel'):y=.719-d*.042
    view=cue(f,[(1,0.),(24,14.),(48,18.1),(65,53.),(88,81.72),(99,72.28),(122,2.),(140,-5.7)])
    r.cue(f,1.,view,rock=1.36*pulse(f,78,6)-.842*pulse(f,86,6),wink=pulse(f,69,9))
   key(r.root,'location',f,V((x,y,0.)))
  for o in r.controls.values():linear_keys(o)
 return arena
def crew(co):
 from atelier.earpiece import signal
 from atelier.sortie import ready
 a=player(co,25,(-.636,2.259,0.),-18.)
 def stop(q,t,f):
  k=step(f,18.,48.)*step(f,112.,79.)
  signal(a,q,k)
  x,y,z=q['head']
  q['head']=(x+17.*step(f,34.,62.)*step(f,113.,87.),y-2.1*pulse(f,53,23),z+33.83*step(f,29.,68.)-14.58*step(f,89.,116.))
  glance(a,q,(-.486,-.321,.967),step(f,27.,54.)*step(f,114.,97.),.72)
  q['express']=facecue(f,[39,87,155],.136,.176*k,.19,.054)
 quiet(a,acting=stop,phase=2.619,relax=.671,blinks=[39,87,155],every=2)
 b0=player(co,26,((1.43 if has('keel') else .937),3.719,0.),27.)
 def receiving(q,t,f):
  x,y,z=q['head'];arrive=step(f,89.,129.)
  q['head']=(x-1.76+8.737*pulse(f,116.,10),y-3.132*arrive,z+33.18-49.677*arrive)
  q['chest']=(.886,1.14,7.-9.11*arrive)
  glance(b0,q,(2.124,.91,1.674),step(f,88.,121.),.776)
 quiet(b0,acting=receiving,arms={k:ready(b0.H,s) for s,k in SIDES},phase=.32,every=2,blinks=[58,115,163])
def arrivals(co):
 # Unarmed crews returning from escort, not a garrison.
 def officer(j,x,y,w):
  if has('keel'):w=29.1 if j==27 else -41.38
  if has('recognition') and j==28:w=-12.5
  a=player(co,j,(x,y,0.),w)
  def watch(q,t,f):
   if has('answer'):
    from sets.marshalling import passed
    return passed(a,q,f,j)
   e=step(f,98.,132.)
   r=step(f,132.,157.)
   h=step(f,161.,187.)
   z=cue(f,[(1,-28.),(63,-26.),(91,-37.),(114,-27.),(148,40.69),(163,37.1),(191,-26.45)]) if j==27 else cue(f,[(1,26.),(72,37.),(97,11.67),(135,-32.62),(159,-34.91),(184,32.5)])
   if has('keel') and j==28:z+=26.67*step(f,143.,158.)*step(f,190.,167.)
   q['head']=(1.71+5.16*pulse(f,91.,14.)+6.68*pulse(f,157. if j==27 else 141.,9.),(-3. if j==27 else 4.)*r,z*.797)
   q['chest']=(.68*e,.797*e,z*.203)
   q['pelvis']=V((.008*e-.019*r,-.002,.0225-.0027*r))
   for s,k in SIDES:
    q['arms'][k]=dict(at=V((s*(.341-.019*e),-.139+.038*s,.97+.033*r)),pole=(s*.51,.61,-1.),thumb=(-s*.17,-1.,.271),fingers=(-s*.151,-.213,-1.),curl=(.218,.186,.221,.277,.319))
  quiet(a,arms=rest_arms(a),blinks=[],phase=1.238*j,acting=watch,ground=.012,relax=.44,every=2)
 officer(27,2.184,1.876,36.)
 officer(28,3.691,1.712,-51.3)
def glimpse(co):
 a=player(co,12,(6.311,4.937,0.),-19.21)
 def answer(q,t,f):
  if has('answer'):
   from sets.marshalling import sign
   return sign(a,q,f)
  k=step(f,123.,149.)*step(f,189.,169.)
  x,y,z=q['head']
  q['head']=(x+4.71*pulse(f,164,10.)-2.01,y+1.124*k,z-26.67*k+7.716*step(f,158.,189.))
  glance(a,q,(3.691,1.71,1.681),step(f,121.,142.)*step(f,169.,153.),.49)
  q['express']=facecue(f,[68,113,162],.143+.211*k,.093,.203,.021)
 walk(a,start=61.,speed=1.139,stepframes=12.73,phase=4.3,ease=15.,acting=answer,every=1)
def flash(co):
 skyday(co,-35.6,4.119,3.977,'copper','#ffcd93',strength=.193,vis=1.,ambient=('#81adf5',.442),soft=.816)
 if has('answer'):
  from sets.marshalling import lantern
  if has('windscreen'):
   if has('reticle'):panel(co,'Aft gangway',(3.178,19.3,6.924),(.985,11.682,2.196),2.137,4.688,451,'#99beef',101,.766)
   panel(co,'Reflected tiger stripes',(-10.316,.14,7.618),(-6.848,6.096,3.776),4.197,1.24,629.,'#ffcfa2',81,.896)
   panel(co,'Craneside return',(-16.319,7.246,8.47),(-12.231,2.914,2.39),2.769,7.489,468.,'#ffd39b',74,.912)
  return lantern(co,panel)
 if has('glint'):
  panel(co,'Port edge',(5.38,5.429,2.44),(.716,1.096,1.374),1.287,2.384,629,'#ffbf71',96,.867)
  panel(co,'Wing root',(-1.358,2.982,3.374),(-1.882,-.824,1.138),1.527,.933,311,'#ffcc96',94)
  panel(co,'Bay return',(-2.912,-2.648,2.84),(3.207,1.783,1.507),2.66,1.814,167,'#9fbffa',121)
  panel(co,'Ledger',(6.713,-2.514,2.326),(4.108,.488,1.426),1.361,1.231,116,'#ffbc88',101)
  return
 panel(co,'Sun returned by the platform',(1.15,-3.91,3.6),(-.116,1.22,1.36),6.481,2.179,414,'#ffe2be',146,.732)
 panel(co,'Signal light on the fuselage',(-4.86,1.327,2.372),(-1.04,.18,1.099),2.182,1.311,104,'#ffc698',97,.773)
 panel(co,'Open blue horizon',(7.186,-.216,4.72),(2.338,1.84,1.579),4.967,5.36,361,'#95c1ff',143,.771)
def outside(o):
 def rail(keys):
  if has('window'):
   # Hold the wheel well in frame through the counter-move.
   keys=[(d,(p[0],p[1]-db,p[2]),(a[0],a[1],a[2]-da),q,l) for (d,p,a,q,l),db,da in zip(keys,[.053,.063,.077,.118,.166,.121,.037,0.,0.,0.,0.],[.009,.043,.059,.090,.158,.096,.024,0.,0.,0.,0.])]
  if has('dockmaster'):
   from sets.embark import lift
   keys=lift(keys)
  travel(o,keys)
 rail([(0.,(-3.518,-4.053,.637),(-3.227,.168,.734),(-4.09,.063,.728),45.67),
  (.174,(-2.689,-4.216,.726),(-1.456,.334,.836),(-2.09,-.116,.731),41.411),
  (.284,(-1.872,-4.281,.93),(-.425,.261,.869),(-.935,.057,.833),39.63),
  (.381,(-1.041,-4.447,.926),(-.327,.381,.817),(-.749,.147,.913),37.784),
  (.47,(-.067,-4.498,1.014),(-.154,.557,.964),(-.73,1.642,1.471),39.291),
  (.55,(.817,-4.37,1.161),(.983,1.136,1.139),(.613,1.891,1.43),41.58),
  (.654,(1.73,-4.181,1.31),(2.319,1.277,1.292),(2.13,1.69,1.539),48.716),
  (.741,(2.163,-3.951,1.396),(2.968,1.355,1.419),(2.784,1.556,1.655),56.52),
  (.81,(2.483,-3.832,1.417),(3.467,1.287,1.46),(3.711,1.684,1.622),57.47),
  (.91,(2.897,-3.731,1.433),(4.052,.911,1.48),(4.601,.32,1.482),52.53),
  (1.,(3.118,-3.871,1.395),(4.303,-.101,1.409),(4.297,-.531,1.467),53.43)])
 return o
def follow(co):
 if has('reticle'):
  cam('Apron • stern',(.417,24.985,3.511),(-3.323,8.312,2.494),33.4,co)
  cam('Apron • engine',(-5.213,.113,2.517),(-1.839,4.169,2.076),51.2,co)
  cam('Apron • snout',(-16.35,.124,3.573),(-11.54,3.124,2.899),61.,co)
 if has('windscreen'):
  cam('Apron • courier',(-10.804,-13.713,4.338),(-5.28,6.11,2.51),33.,co)
  cam('Apron • receiving',(-15.736,-7.877,6.559),(-5.959,6.47,2.516),33.178,co)
  cam('Apron • painted trim',(-13.538,1.223,7.147),(-6.643,6.631,3.836),52.185,co)
  cam('Apron • aft',(-1.541,23.613,4.838),(-5.721,7.765,2.574),29.3,co)
 if has('window'):
  cam('Apron • fairlead',(-20.11,-6.45,2.41),(-5.52,7.51,2.68),34.5,co)
  cam('Apron • over the jetway',(-10.06,-14.47,7.126),(-4.138,6.116,2.636),36.6,co)
  cam('Apron • step and latch',(-5.66,.669,2.213),(-3.674,5.341,2.446),50.,co)
  cam('Apron • fan',(-4.222,.937,1.612),(-1.18,4.884,2.41),57.42,co)
 cam('Apron • dock 03',(-9.636,-9.321,2.166),(-1.11,5.654,2.034),31.,co)
 cam('Apron • incoming',(-17.1,14.,9.466),(-2.921,4.838,2.214),35.,co)
 cam('Apron • traffic',(1.234,-2.741,.787),(.216,5.388,1.236),32.,co)
 o=cam('XXIV   /   Coming in',(-3.,-3.,1.),(0,0,1.),39.,co,5.18,4.36)
 if has('answer'):
  for f,w in [(1,6.36),(32,6.31),(58,6.82),(84,6.714),(111,4.5),(132,3.677),(166,3.63),(191,4.21)]:key(o.data.dof,'aperture_fstop',f,w)
 if has('dockmaster'):
  from sets.embark import survey
  survey(co)
  sc().camera=o
 if has('cross'):return outside(o)
 travel(o,[(0.,(-2.863,-3.763,.722),(-3.369,.101,.783),(-4.091,0.,.774),45.38),
  (.193,(-1.381,-3.679,.815),(-1.62,.051,.846),(-1.788,-.164,.781),41.55),
  (.371,(.054,-3.78,.986),(-.511,.289,.913),(-.487,-.314,.887),40.636),
  (.458,(1.062,-3.85,1.013),(-.135,.398,.967),(-.569,.211,.924),39.1),
  (.543,(2.321,-3.86,1.147),(.819,.432,1.098),(-.052,1.562,1.284),40.92),
  (.647,(3.494,-3.817,1.236),(2.381,.737,1.271),(2.154,1.724,1.578),45.14),
  (.759,(4.351,-3.533,1.417),(3.01,1.049,1.424),(3.06,1.548,1.522),53.44),
  (.84,(4.878,-3.466,1.438),(3.578,1.208,1.551),(3.576,1.41,1.611),57.46),
  (1.,(5.336,-3.671,1.434),(4.312,.766,1.556),(4.213,-.588,1.488),61.13)])
 return o
def relief(co):
 for j,x,y,heading,phase,tempo,speed in [(29,10.63,6.716,-84.1,11.7,13.68,1.121),(30,12.174,7.771,-83.7,18.24,12.83,1.156)]:
  if has('window'):
   x+=1.37 if j==30 else -.379
  a=player(co,j,(x,y,0.),heading,1)
  def aside(q,t,f):
   u=step(f,73. if j==29 else 129.,112. if j==29 else 151.)*step(f,174. if j==29 else 213.,135. if j==29 else 178.)
   q['head']=(2.931+.696*sin(f*.071),2.817*u,28.89*u+2.34*sin(.074*f+.59*j))
  walk(a,blinks=[],stepframes=tempo,speed=speed,phase=phase,sway=.843,every=1,acting=aside)
def build(a):
 if has('cross'):
  global ORIGIN,ANCHOR
  ORIGIN=(-24.64,754.40,98.328)
  ANCHOR=(-5.24,7.6,100.37-ORIGIN[2])
 commons(a)
 flash(collection('65  /  Sundown'))
 cast=collection('66  /  The last passenger')
 if not has('plain'):
  plates(cast);crew(cast);arrivals(cast)
  if has('blueguest'):glimpse(cast)
  if has('unload'):relief(cast)
  if has('gangway'):
   from cast.gangway import board
   board(cast)
 follow(collection('00  /  Across the bay'))

