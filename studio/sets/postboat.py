"""Plover • a yard boat for the return of field parties. Resolution for a lens
within 1.5 m of the fairings. X forward, service door on +Y. All panels follow
the station drawing. The main deck and all three skids share one datum."""
from lib.lookout import *
from lib.ornament import inscription
from types import SimpleNamespace
from functools import lru_cache
def marked(tag,pigment,r=.43,s=.382,damage=1.,coat=.21):
 name='Plover • '+tag
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,pigment,r,s)
 p=g.node('TexCoord').outputs['Object']
 edge=g.node('NewGeometry').outputs['Pointiness']
 x,y,z=g.xyz(p)
 # Factory paint, heat below the chines, flaked lacquer on exposed edges.
 dirt=g.noise(p,1.55,5,.629,.236)
 wash=g.noise(g.vec('MULTIPLY',p,(6.,7.,.686)),5.64,3,.617,.43)
 pit=g.noise(p,78.,3,.588,.041)
 scuff=g.noise(g.vec('MULTIPLY',p,(.061,1.423,.78)),193.,2,.66)
 dull=g.noise(p,528.,2,.71)
 spec=g.mul(g.map(scuff,.685,.743,0.,1.),g.map(pit,.497,.643,0.,1.))
 radius=g.mul(g.map(edge,.509,.605,0.,1.),g.map(dirt,.36,.514,.211,1.))
 chip=g.mul(g.map(g.add(g.mul(.55,pit),g.mul(.19,wash),g.mul(.276,dull),g.mul(.322,radius)),.687,.764,0.,1.),damage)
 steel=g.add(chip,g.mul(.617,spec),g.mul(.365,radius))
 rough=g.add(g.madd(wash,.26,r-.13),g.madd(dirt,.274,-.137),g.mul(-.227,steel))
 soot=g.add(.588,g.mul(dirt,.372),g.mul(wash,.314),g.mul(pit,.206),g.mul(g.map(z,-1.112,.639,-.214,.0),damage))
 pigment=g.tint(pigment,soot)
 pigment=g.mix(pigment,'5d544e',g.mul(g.map(wash,.69,.797,0.,.6),g.map(dirt,.481,.356,.211,1.)))
 pigment=g.mix(pigment,'927e63',chip)
 pigment=g.mix(pigment,'b9b6a9',g.add(g.mul(.848,spec),g.mul(.472,radius)))
 n=g.bump(dull,.000094,.411)
 n=g.bump(g.add(chip,spec),.000263,.668,n,True)
 g.result(g.bsdf(pigment,rough,g.add(s,g.mul(steel,.32)),n,Coat_Weight=coat,Coat_Roughness=.249))
 return m
def enamel():
 c=SimpleNamespace()
 c.base=marked('Alclad','675849',.351,.8)
 c.primer=surface('Plover • primer','403839',.445,.633,repeat=.73,grain=.43)
 c.moon=marked('Sandstone','d0b894')
 c.light=marked('Limestone','e3cfac',.389,.288,.81)
 c.iron=marked('Reinforced','524d49',.412,.673,1.1)
 c.salt=marked('Reworked panel','a6927c',.407,.356)
 c.wine=marked('Fired slip','932f28',.387,.266,1.1)
 c.fawn=marked('Ochre','c98137',.373,.41,.91)
 c.white=marked('Ceramic stencil','f6e4c1',.549,.28,.482)
 c.dark=surface('Plover • corrugated','242029',.31,.769,repeat=.54,grain=.294)
 c.steel=surface('Plover • machined steel','aca297',.232,.897,repeat=.79,grain=.23)
 c.brass=surface('Plover • copper line','c58747',.263,.84,repeat=.72,grain=.34)
 c.rubber=surface('Plover • seal','18141a',.644,.063,repeat=.29,grain=.41)
 c.glass=mat('Plover • anti-glare coating','182933',.139,.496,Coat_Weight=.96,Coat_Roughness=.085)
 c.honey=emit('Plover • step lamps','ffc26d',5.11)
 c.work=emit('Plover • hold lamp','cbf5ff',7.161)
 c.nav=emit('Plover • lateral','ff3911',11.08)
 c.port=emit('Plover • parked','6fe0fa',6.91)
 return c

# Centre line, half beam, half depth and power of the rounded rectangle.
LINES=[
 (-7.36,.188,2.113,1.178,.67),(-6.914,.193,2.567,1.347,.715),
 (-5.311,.243,2.846,1.496,.576),(-3.333,.31,2.879,1.563,.542),
 (-1.208,.317,2.888,1.582,.563),(1.633,.317,2.864,1.471,.577),
 (3.824,.369,2.553,1.154,.642),(5.331,.448,2.186,.991,.67),
 (7.425,.624,1.664,.644,.71),(8.862,.786,1.113,.431,.793),
 (9.281,.847,.897,.314,.911),(9.393,.853,.782,.281,.982)]
@lru_cache(None)
def spans(x):
 for (u,*a),(v,*b) in zip(LINES,LINES[1:]):
  if x<=v:return tuple(lerp(i,j,sat((x-u)/(v-u))) for i,j in zip(a,b))
 return LINES[-1][1:]
def skin(x,a,d=0.):
 z,w,h,p=spans(x)
 def curve(t):return math.copysign(abs(t)**p,t)
 return V((x,(w+d)*curve(cos(a)),z+(h+d)*curve(sin(a))))
def shell(co,c,root):
 h=Batch('Plover • weather hull',co,root)
 g=Batch('Plover • removable panels',co,root)
 b=Batch('Plover • coamings',co,root,bv=.008)
 j=Batch('Plover • on-deck service',co,root,bv=.00237)
 h.rows([[skin(x,t,-.033) for t in np.linspace(0,tau,132,endpoint=False)] for x,*_ in LINES],c.primer,cap=True,sm=True)
 def patch(a,b,u,v,d,m,spoil=0.):
  X=sorted(set([a,b]+[x for x,*_ in LINES if a<x<b]+[a+.52*(b-a)]))
  n=max(6,int((v-u)*30.))
  ts=sorted(set(list(np.linspace(u,v,n+1))+[k*.5*pi for k in range(-4,6) if u<k*.5*pi<v]))
  def at(x,t,q):
   # A fixed angular seam opens up as the beam grows around the keel.
   # Cut these two joins to a constant 11 mm instead.
   if abs(abs(t-(pi*.5 if t<pi else pi*1.5))-.0023)<.00001 and 'rivet' in sc().get('Variant','').split('+'):
    z,w,h,p=spans(x)
    centre=pi*.5 if t<pi else pi*1.5
    t=centre+math.copysign(math.asin((.0055/w)**(1./p)),t-centre)
   return skin(x+spoil*(t-u)/(v-u),t,q)
  g.rows([[at(x,t,d) for t in ts] for x in X],m,wrap=False,sm=True)
  for x in [a,b]:
   g.rows([[at(x,t,q) for t in ts] for q in [-.045,d]],c.iron,wrap=False,rev=x==b,sm=True)
  for t in [u,v]:
   g.rows([[at(x,t,q) for q in [-.043,d]] for x in X],c.base,wrap=False,rev=t==u,sm=False)
 # Preserve quiet, uninterrupted panels between the repairs. Very small yield
 # in end gaps as the sheet crosses the cabin corners.
 R=random.Random(2431);mix=R.choice
 width=[-7.36,-6.782,-5.41,-2.617,-1.253,1.633,2.941,4.68,5.111,6.68,8.224,8.82,9.273,9.393]
 seams=[-.895,-.426,-.188,-.082,.058,.287,.931,pi/2,pi-.931,pi-.287,pi-.058,pi+.082,pi+.188,pi+.426,pi+.895,pi*1.5,tau-.895]
 for k,(x,x1) in enumerate(zip(width,width[1:])):
  z,w,r,_=spans(x1)
  for i,(v,v1) in enumerate(zip(seams,seams[1:])):
   m=mix((c.moon,c.moon,c.moon,c.moon,c.light,c.salt)) if i not in (14,15) else mix((c.iron,c.base,c.base))
   if i in (0,13):m=c.salt if k%4 else c.base
   if k in [0,12]:m=c.iron
   if k==7 and i not in (14,15):m=c.wine
   if i in (1,2,11,12):m=c.wine if 2<=k<=10 else c.iron
   if i in (3,10) and k<=5:m=c.wine
   if i in (6,7) and k in [2,3]:m=c.salt
   if k==11:m=c.fawn
   depth=R.uniform(.005,.0083)
   patch(x+.005,x1-.005,v+.0023,v1-.0023,depth,m)
   if i in (1,4,9,12) and 1<k<11:
    t=v1-.022 if i in (1,9) else v+.014
    patch(x+.009,x1-.009,t,t+.0086,depth+.004,c.white if k!=7 else c.fawn)
   if x1-x>.769 and k%3!=1:
    for t in [v+.018,v1-.018]:
     start=skin(x+.067,t,depth+.001)
     normal=V((0.,cos(t),sin(t)))
     g.rod(start-.017*normal,start+.004*normal,.013,c.base,14)
 # Raised tail and landing thermals.
 b.extrude([(-8.132,3.481),(-7.238,3.633),(-5.118,2.086),(-3.031,1.624),(-6.519,1.16),(-7.39,1.014)],-.217,.434,c.moon)
 for si in (-1,1):
  b.extrude([(-8.,3.477),(-7.258,3.571),(-6.041,2.683),(-7.738,2.776)],si*.218,.013*si,c.wine)
  b.extrude([(-7.596,2.64),(-5.939,2.57),(-5.762,2.454),(-7.537,2.496)],si*.219,.018*si,c.base)
  j.block((-7.68,si*.24,3.396),(.496,.041,.047),c.nav,-.04)
  b.taper(-4.03,si*2.72,-.21,.396,4.27,1.396,3.862,1.51,c.salt,.274,si*.34)
 # Flight deck louvres and cabin roof.
 if 'windscreen' in sc().get('Variant','').split('+'):
  from sets.canopy import launch
  launch(co,c,root)
 else:
  b.taper(1.746,0.,1.224,1.869,6.28,3.714,4.425,2.876,c.salt,-.348,0.)
  b.taper(1.458,0.,1.682,2.429,4.93,2.963,3.337,2.498,c.iron,-.312,0.)
  b.taper(1.758,0.,1.722,2.336,4.601,2.997,3.522,2.569,c.glass,-.584,0.)
  b.taper(.97,0.,2.361,2.52,4.093,2.727,3.59,2.57,c.moon,-.143,0.)
  for side in [-1,1]:
   for x in [.367,1.778,2.889]:
    b.beam((x+.124,side*1.516,1.68),(x-.34,side*1.251,2.434),.089,.088,c.iron)
   b.beam((4.077,side*1.46,1.71),(2.918,side*1.25,2.334),.089,.091,c.iron)
   for y in [0.,.919]:b.beam((4.06,side*y,1.693),(2.892,side*y,2.371),.084,.089,c.base)
 for side in [-1,1]:
  for k in range(14):
   x=-6.27+k*.183
   b.block((x,side*.679,1.743+.114*step(x,-6.27,-3.)),(.134,.912,.136),c.iron,(0.,-.25,0.))
 # Slotted fore vents are actual plates and an intake running around the bow.
 for a0 in [-.124,pi-.192]:
  for z in [0.,.164]:
   t=a0+z
   patch(5.62,7.54,t,t+.079,.034,c.dark)
   for k in range(19):
    t0=5.721+k*.096
    patch(t0,t0+.056,t+.005,t+.073,.066,c.base,.032)
  patch(7.619,8.497,a0,a0+.227,.043,c.iron)
  patch(7.66,8.426,a0+.059,a0+.149,.059,c.work)
 # Long hydraulic channel underneath the port side.
 for s in [-1,1]:
  t=-.631 if s==1 else pi+.631
  path=[skin(x,t,.038) for x in np.linspace(-5.738,4.993,114)]
  g.rope(path,.027,c.brass,14)
  g.rope([p-V((0,0,.092)) for p in path],.041,c.iron,16)
  for k in range(19):
   p=path[k*6+1]
   j.rounded(p-V((0,0,.041)),(.109,.113,.194),.024,c.iron,'XZ',4)
   g.rod(p,p+V((0,s*.068,0)),.021,c.steel,10)
 h.finish();g.finish();b.finish();j.finish()


def heaters(co,c,root):
 # Two counter-rotating cold turbopumps. There is a strong layer of
 # darks behind the flightline, and a small warm pool within each cowl.
 for s in (-1,1):
  mount=obj('Plover • pod %s'%('courtyard' if s==1 else 'sun'),None,co,root,p=(0.,s*3.642,.026),r=(0.,pi/2,0.))
  def new(n,bv=0.):return Batch('Drive • '+n,co,mount,bv)
  g=new('burner, intake and vanes')
  h=new('exhaust shroud',.0074)
  p=new('lines and coolant')
  d=new('small panels',.0031)
  def at(a,r,x):return (cos(a)*r,sin(a)*r,x)
  def casing(batch,r,r1,x0,x1,start,angle,m,count=20):
   batch.lathe((0.,0.,0.),[(r,x0),(r,x1),(r1,x1),(r1,x0)],m,count,True,False,True,start,angle)
   for k,t in enumerate([start,start+angle]):
    batch.add([at(t,q,x) for q,x in [(r,x0),(r,x1),(r1,x1),(r1,x0)]],[(3,2,1,0) if k else (0,1,2,3)],m)
  g.lathe((0.,0.,0.),[(.684,-7.94),(.779,-7.19),(.841,-6.657),(.849,-3.795),(.901,-3.24),(.908,-2.11),(.743,-1.912),(.748,-1.784)],c.iron,112)
  g.lathe((0.,0.,0.),[(.68,-1.798),(.696,-1.525),(.817,-1.332),(.851,-1.331),(.914,-1.432),(.943,-1.797),(.957,-2.21)],c.base,106,True,False,True)
  for r,x,w,m in [(.868,-7.044,.034,c.steel),(.872,-6.798,.112,c.iron),(.916,-6.64,.057,c.steel),(.915,-6.111,.163,c.base),
                     (.954,-3.778,.063,c.steel),(.973,-3.138,.145,c.dark),(.986,-3.081,.069,c.steel),(.977,-2.872,.41,c.wine),
                     (.98,-2.638,.047,c.white),(.967,-2.56,.083,c.iron),(.972,-1.997,.201,c.base),(.943,-1.734,.046,c.steel),(.914,-1.428,.026,c.fawn)]:
   h.band((0.,0.,x),r-.177,r,w,m,104)
  h.cyl((0.,0.,-1.77),.716,.037,c.dark,86)
  for k in range(38):
   a=tau*k/38
   v=[at(a,.237,-1.696),at(a-.041,.681,-1.711),at(a+.115,.686,-1.568),at(a+.119,.234,-1.596)]
   p.add(v,[(0,1,2,3)],c.iron)
   p.rod(v[2],v[3],.0056,c.steel,8)
  g.lathe((0.,0.,0.),[(.242,-1.744),(.267,-1.638),(.263,-1.549),(.246,-1.494),(.177,-1.416),(.13,-1.388),(.041,-1.377)],c.salt,66)
  p.hoop((0.,0.,-1.538),.261,.013,c.brass,66,11)
  p.band((0.,0.,-1.623),.183,.275,.057,c.iron,61)
  for i in range(9):
   a0=i*tau/9+.051;w=tau/9-.014
   casing(h,.968,.821,-2.49,-2.116,a0,w,c.moon,19)
   casing(h,.951,.867,-3.863,-3.187,a0,w,c.salt if i%3 else c.moon,19)
   casing(h,.912,.793,-6.003,-5.243,a0,w,c.salt if i%4 else c.light,18)
   casing(h,.867,.793,-6.603,-6.184,a0,w,c.iron,19)
   for v in (-.333,-.171,.017,.182):
    a=a0+w*.5+v
    p.rod(at(a,.829,-6.627),at(a,.859,-6.155),.016,c.brass if v>0 and i%2 else c.iron,10)
   for j0,x0,x1 in [(0,-5.17,-3.917),(1,-3.756,-3.28),(2,-2.444,-2.163)]:
    if j0 and i%3==0:continue
    dep=[.944,.993,.992][j0]
    # Open bay between two pressure vessels
    if j0==0 and i in (1,2,4,6):
     for z in range(5):
      a=a0+.096*z+.117
      t=[at(a,.826,-5.324),at(a,.836,-5.144),at(a+.013,.886,-5.051),at(a+.037,.906,-4.847),at(a-.063,.89,-4.237),at(a-.068,.856,-3.992),at(a-.068,.821,-3.661)]
      g.rope(t,.014+z*.005,[c.brass,c.steel,c.iron,c.brass,c.dark][z],14)
      for x in [-4.833,-4.357]:
       p.cyl(at(a-.024,.903,x),.046,.077,c.iron,16)
     casing(h,.973,.802,-4.679,-4.594,a0+.058,w-.113,c.base,18)
     continue
    casing(h,dep,dep-.073,x0,x1,a0+.027,w-.055,c.wine if i in (0,1,8) and j0==0 else c.moon if j0==0 else c.salt,18)
    if j0==0 and i%2==0:
     for k in range(6):
      casing(d,dep+.021,dep-.016,x0+.208+.116*k,x0+.263+.116*k,a0+.162,w-.311,c.iron,11)
    for x in [x0+.066,x1-.066]:
     for a in [a0+.081,a0+w-.081]:
      p.rod(at(a,dep-.01,x),at(a,dep+.009,x),.018,c.steel,9)
  for k in range(41):
   a=.022+tau*k/41.
   v=lambda t,r,x:at(a+t,r,x)
   g.rows([[v(t,r,x) for t in [-.065,.065]] for r,x in [(.742,-7.04),(.824,-7.139),(.94,-7.847),(.94,-8.064),(.848,-8.144)]],c.steel if k%2 else c.base,wrap=False)
   p.rod(v(0,.818,-7.112),v(0,.94,-7.939),.021,c.iron,13)
  p.band((0.,0.,-7.922),.842,.956,.041,c.steel,104)
  g.cyl((0.,0.,-7.96),.817,.05,c.dark,83)
  for r in [.32,.527,.677,.725]:g.hoop((0,0,-8.046),r,.018 if r>.65 else .024,c.nav if r==.677 else c.brass,86,11)
  # Long scarlet fairing at the flank, interrupted with tools and small labels.
  a=s*1.334
  casing(h,1.016,.871,-3.749,-3.333,a-.186,.367,c.wine,18)
  casing(h,1.086,.912,-4.887,-4.297,a-.146,.311,c.iron,18)
  for j1 in range(3):
   x=-4.748+j1*.156
   casing(d,1.112,1.052,x,x+.092,a-.102,.25,c.honey if j1==1 else c.steel,11)
  for j1 in [0,1,2]:
   casing(p,.979,.943,-3.554,-3.267,s*pi*.5+1.73+.019*j1,.0093,c.white,7)
  for j0 in [g,h,d,p]:j0.finish()
def skids(co,c,root,datum):
 for i,s in enumerate((0.,1.,-1.)):
  x=4.03 if not i else -4.631
  y=s*2.31
  g=Batch('Plover • landing arm %d'%i,co,root,bv=.007)
  d=Batch('Plover • landing leg %d'%i,co,root)
  with g.xf((x,y,datum)),d.xf((x,y,datum)):
   g.rounded((0.,0.,.071),(1.553,.898,.142),.213,c.rubber,'XY')
   g.rounded((0.,0.,.163),(1.693,.967,.107),.247,c.iron,'XY')
   g.extrude([(-.602,.19),(.613,.19),(.317,.357),(-.228,.356)],-.177,.354,c.base)
   g.rod((0.,-.281,.308),(0.,.281,.308),.121,c.iron,28)
   for k in [-1,1]:
    d.rod((0.,k*.263,.308),(0.,k*.297,.308),.081,c.steel,27)
    for x0 in [-.529,.529]:d.cyl((x0,k*.284,.227),.046,.044,c.brass,6,False)
   d.rod((.007,0,.348),(-.283,-s*.367,1.36),.161,c.steel,34)
   g.rod((.0,0,.341),(-.106,-s*.1,.713),.234,c.iron,28)
   g.rod((-.106,-s*.1,.709),(-.117,-s*.112,.768),.238,c.salt,28)
   g.rod((-.199,-s*.245,.963),(-.391,-s*.482,1.65),.293,c.base,34)
   g.rod((-.199,-s*.246,.942),(-.222,-s*.269,1.018),.312,c.wine,34)
   g.beam((0.,0.,.393),(.849,-s*.167,1.476),.24,.184,c.salt)
   for k in [-1,1]:
    d.rod((.054,k*.172,.36),(.661,k*.246-s*.164,1.21),.031,c.brass,14)
    d.rope([(-.221,k*.196,.987),(-.267,k*.316,.741),(-.14,k*.346,.487),(.049,k*.175,.393)],.022,c.rubber,13)
  g.finish();d.finish()


def hatch(co,c,root):
 # Surface-mounted pressure hatch with a second hinged sill.
 h=Batch('Plover • boarding hatch',co,root,bv=.0124,seg=3)
 g=Batch('Plover • hatch outline',co,root,bv=.0027)
 d=Batch('Plover • grabrails',co,root)
 def opening(w,r,b,t):
  return [(.178+x,z+.5*(b+t)) for x,z in rounded(w,t-b,r,9)]
 h.extrude(opening(2.443,.331,-1.008,1.436),1.912,1.049,c.moon)
 h.extrude(opening(2.398,.311,-1.017,1.391),2.869,.133,c.iron)
 h.border(opening(2.34,.311,-.99,1.358),3.,.041,.052,c.base)
 g.border(opening(2.167,.259,-.938,1.315),3.002,.029,.018,c.wine)
 h.extrude(opening(2.067,.251,-.858,1.267),2.933,.113,c.rubber)
 h.extrude(opening(1.882,.23,-.788,1.202),2.967,.11,c.salt)
 g.border(opening(1.765,.21,-.707,1.131),3.076,.018,.024,c.moon)
 g.block((.146,3.079,.181),(.021,.019,1.942),c.iron)
 for s in [-1,1]:
  x=.146+s*.421
  h.rounded((x,3.089,.623),(.641,.061,.629),.152,c.iron,'XZ')
  g.rounded((x,3.132,.623),(.55,.041,.528),.136,c.glass,'XZ')
  g.rounded((x,3.092,-.244),(.666,.031,.519),.061,c.moon,'XZ')
  for i in range(4):d.rod((x+(i-1.5)*.126,3.11,-.112),(x+(i-1.5)*.126,3.11,-.396),.0131,c.salt,13)
  for z in [-.371,.18,.764]:
   x1=.146+s*1.009
   g.rounded((x1,3.075,z),(.201,.151,.114),.021,c.iron,'XZ')
   d.cyl((x1-.081*s,3.157,z),.036,.154,c.base,18)
  x1=.146+s*1.11
  h.block((x1,3.187,-.801),(.083,.749,.116),c.iron)
  d.rope([(x1,3.015,.168),(x1,3.49,.168),(x1,3.597,.141),(x1,3.663,.085),(x1,3.694,.017),(x1,3.71,-.936)],.035,c.base,14)
  g.block((x1,3.09,1.044),(.071,.047,.201),c.honey)
 h.rounded((.178,3.377,-.88),(2.312,1.042,.159),.098,c.base,'XY')
 g.block((.178,3.912,-.852),(1.474,.061,.031),c.honey)
 inscription(g,(.481,3.125,.163),.463,.103,.02,c.brass,438,6)
 # Shallow recessed boarding ladder. Folded, well clear of the marshaller.
 for i in range(3):
  h.rounded((.178,3.297,-1.042-.171*i),(1.717,1.017,.123),.044,c.iron)
  d.block((.178,3.817,-1.051-.171*i),(1.639,.057,.046),c.fawn)
  for s in [-1,1]:h.rod((.178+s*.741,3.451,-1.46),(.178+s*.741,3.451,-.877),.062,c.steel,18)
 for x,w in [(1.732,.617),(2.539,.827),(3.519,.872)]:
  z=spans(x)[1]
  t=.321
  with h.xf((x,z-.171,.412),-.151),g.xf((x,z-.171,.412),-.151):
   h.rounded((0,0,.1),(w,.484,.772),.058,c.base,'XZ')
   g.rounded((0,.239,.1),(w-.114,.079,.661),.042,c.salt,'XZ')
   if x>2:
    for i in range(11):g.block((0,.288,-.141+i*.047),(w-.243,.044,.029),c.iron)
   else:
    g.rounded((0,.291,.144),(.339,.034,.276),.032,c.iron,'XZ')
    for i in range(4):g.block((.016,.313,.083+i*.044),(.081 if i%2 else .134,.024,.016),c.work if i==0 else c.wine)
    inscription(g,(.0,.298,-.138),.32,.077,.018,c.wine,76,6)
 h.finish();g.finish();d.finish()
def boat(co,p,yaw):
 c=enamel()
 rt=obj('Courier • parked',None,co,p=p,r=yaw,s=.97)
 rt['Deck height']=-p[2]/.97
 rt['Registration']='North. Position 03. Plover.'
 shell(co,c,rt)
 heaters(co,c,rt)
 skids(co,c,rt,-p[2]/.97)
 hatch(co,c,rt)
 if 'reticle' in sc().get('Variant','').split('+'):
  from sets.canopy import fittings
  fittings(co,c,rt)
 return rt

