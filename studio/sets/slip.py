"""From the north gallery. Machinery terraces and maintenance of the flying dock."""
from lib.masonry import *

def cityfront(t,co,air):
 rng=random.Random(47629);u=rng.uniform;c=rng.choice
 g=Batch('Rail station • repair halls and lift shafts',co)
 nite=air.apply(emit('Landing • arc lamp','#82afed',.821))
 hot=air.apply(emit('Landing • service window','#f8ba73',1.43))
 low=air.apply(emit('Landing • night service','#ee8343',.427))
 slow=air.apply(emit('Landing • lift cabin','#bdcee9',.32))
 dark=t.slit
 from sets.skyline import fenestration
 occupied=getattr(air,'vapor',False)
 if occupied:
  bronze=fenestration(air,8,'#706054',14,99)
  steel=fenestration(air,7,'#65666f',24,127)
  lamp=air.apply(emit('Landing • office lights','#ffe6c1',1.63))
 # Nearby machines, partly buried in the slope of the district. A
 # trunkline runs across the work bays, beyond the flight paths.
 for ix,(x,y,h,r) in enumerate([(-289,1006,87,44),(-204,1010,60,23),(-173,1012,78,18),
           (-76,1023,61,37),(-20,1012,46,28),(61,1048,123,55),(132,1027,67,23),(174,1008,52,28)]):
  with g.xf((x,y,h)):
   n=32 if r>30 else 20
   g.lathe((0,0,0),[(r,-121-h),(r,-19),(r*.918,-14),(r*.92,-9),(r*.904,-4),(r*.784,0),(r*.77,.11)],
     [(bronze if ix%3 else steel) if occupied else t.copper,t.ash,t.slit,t.copper,t.trava,t.ash],n,False)
   if occupied:
    # A compressed cluster of late-running work bays between the fins.
    for k in range(-5,6):
     a=pi+pi*k/12.814
     for z0 in (-21,-42,-68,-102):
      if (k*3+int(z0/4)+ix)%4:continue
      with g.xf(r=a):
       g.block((0,r,z0),(r*.195,3.21,4.62),dark)
       for sign in (-1,1):
        g.block((0,r+1.73,z0+2.42*sign),(r*.213,4.6,.556),t.ash)
        for dx in (-2.,0.,2.):
         if (k+ix+sign+int(dx))%4:
          g.block((dx*.033*r,r+1.687,z0+sign*.83),(.04*r,.146,.451),lamp if (ix+k+sign)%3 else nite)
   for dz in (-14.,-32.,-63.,-64.,-93.,-127.,-156.):
    g.band((0,0,dz),r-.9,r+1.92,.84,t.copper,n,False)
    g.band((0,0,dz-2.6),r-.93,r+1.36,2.13,dark,n,False)
    for a in range(6):
     g.band((0,0,dz-2.61),r+1.32,r+1.47,.721,c([low,slow,nite if ix%3==1 else low,dark,dark]),5,False,pi+pi*(a+.078)/6,pi*.135*u(.33,1))
   for j in range(-6,7):
    angle=pi+j*pi/12.814
    with g.xf(r=angle):
     if j%2:
      g.taper(0,r+1,-141-h,-12,.193*r,6.,.112*r,3.21,t.ash,0,-1.64)
      g.block((0,r+3.1,-71),(.433,1.,93),dark)
      if j!=3:g.block((0,r+3.7,-106),(.661,.2,18),c([low,slow,dark]))
     if j%3==0:
      rz=.198*r
      g.cyl((0,r*.987,-71),rz,126,t.copper,14,False,rz*.862)
      for z in [-13,-16,-89]:
       g.cyl((0,r*.987,z),rz+1.13,1.81,t.ash,14)
   g.band((0,0,.349),.66*r,.75*r,.511,dark,n)
   for j in range(5):
    with g.xf(r=.97+tau*j/5):
     g.block((1,.58*r,.898),(4.,r*.233,3.4),t.copper)
     for d in range(3):g.block((0,.539*r+d*1.153,2.6),(3.89,.76,.51),dark)
   if ix in (0,3,5):
    g.cyl((0,0,6),r*.61,13,t.copper,n,False,r*.452)
    g.band((0,0,12),.42*r,.47*r,.732,t.bronze,n)
    for j in range(4):
     g.band((0,0,12.923),.38*r,.398*r,.43,nite if j%2 else low,10,False,pi*j*.5+.15,1.09)
    g.cyl((0,0,15.14),.371*r,5.832,t.ash,n,False,.351*r)
    for z in (21.,26.,30.):
     g.cyl((z-21,7.,23.3),.531,26,dark,9)
    g.cyl((9,7.,36.753),.441,.802,t.ruby,8)
 # Slab ends have buttressed seams, cable runs, and pods with their own window lights
 for j in range(39):
  x=-362+16.44*j
  g.block((x,1015.731,-12),(1.137,5.311,148),t.copper)
  for z in (-54,-18,24):
   g.block((x,1013.94,z),(1.76,5.911,2.49),t.ash)
   if j%2:g.block((x,1011.0,z),(.618,.512,1.87),hot)
 for y,z in [(969.,-37),(994.,49.27)]:
  g.block((-50,y,z),(1091,9,7.37),dark)
  g.block((-50,y-5,z-.681),(1091,1.72,1.8),t.ash)
  for i in range(-42,42):
   with g.xf((i*9.294,y,z)):
    g.block((0,-2,4.7),(9.11,.61,1.03),t.ash)
    g.block((0,-5.35,2.27),(5.881,.62,.553),c([nite,dark,low,slow,dark]))
    if i%4==0:
     g.block((0,7.16,-19),(7,9.761,41.55),t.copper)
     g.beam((0,25.6,3.122),(0,-2.,-2.73),2.14,2.8,t.trava)
     g.beam((0,1.65,-19),(0,-2.,-3.31),3,3,t.copper)
 # Lower lanes run under the berth and break the view into layers.
 for x,y,z in [(-97.,905.33,-31.77),(42.,904.19,-46.04),(148.,934.65,-26.94),(-156.,873.,4.)]:
  with g.xf((x,y,z)):
   g.lathe((0,0,0),[(22,-91),(26,26),(21,31),(21,41),(23,43),(23,44),(20,44.21)],[t.copper,t.ash,dark,t.bronze,t.trava,t.slit],28,False)
   for j in (27.,36.,40.):g.band((0,0,j),19,22.,1.,slow,32,False)
   for j in range(9):
    with g.xf(r=tau*j/9):
     g.block((0,18.,31.6),(7.,11.,27.),t.ash)
     g.block((0,15.,45.3),(2.31,6.,1.),low if j%2 else nite)
 # Pools of indirect spill at the edge of the upper and lower transit levels.
 for x,y,z,w,cr in [(138,961,53,14500,'#6f9ce8'),(-195,937,93,26120,'#5f83cb'),(-39,982,130,14440,'#e89763')]:
  panel(co,'Market • blue return',(x,y,z),(x-9.,1025,z-61),41,28,w,cr,135)
 g.finish()
def landing(t,co,air):
 g=Batch('North berth • flight line and personnel catwalk',co,bv=.037)
 d=Batch('North berth • seams and mooring joints',co)
 j=Batch('North berth • repair gantry',co,bv=.016)
 rng=random.Random(56231);c=rng.choice;u=rng.uniform
 amber=air.apply(emit('Numbered trolley • indicator','#ffd47e',7.4))
 cyan=air.apply(emit('Wing • line checker','#83cde3',3.78))
 ion=air.apply(emit('Wing • violet','#5893cd',1.4))
 wear=air.apply(surface('Flight line • brake shadow','#29282a',.59,.38,'concrete_floor_worn_001',repeat=13.1,bump=.029,grain=.862,variation=.673))
 dark=t.slit;light=t.trava;ash=t.ash;brass=t.bronze
 ochre=air.apply(surface('Flight line • turn signal','#ce8432',.458,.217,'grey_plaster_02',repeat=6.12,variation=.536,bump=.013))
 rust=air.apply(surface('Flight line • ceramic tank','#763b37',.497,.236,'grey_plaster_02',repeat=5.469,variation=.49,bump=.006))
 # Stainless landing paws. The vehicle belly sits on two rear supports and one at the prow.
 pads=[(-41.46,819.36,101.83),(39.671,764.561,101.115),(36.28,828.81,101.39),(-29.88,762.,100.37)]
 for i,(x,y,z) in enumerate(pads):
  if 'dockmaster' in sc().get('Variant','').split('+'):continue
  if i==3 and getattr(air,'berth',False):continue
  r=-.572+i*1.441;h=z-98.2
  with j.xf((x,y,98.2),r),d.xf((x,y,98.2),r):
   for k in [-1,0,1]:
    px,py=[(-8.,4.),(-4.9,2.63),(-5.7,2.53),(-4.,1.645)][i]
    X=px if k else -px*.875;Y=k*py
    j.block((X,Y,.145),(2.263 if not i else 1.31,1.012,.367),dark)
    j.rod((X,Y,.231),(X*.857,Y*.71,h),.41,ash,12,.27)
    j.rod((X+1,Y,.231),(X*.872,Y*.633,h-.39),.161,brass,9,.197)
    d.cyl((X,Y,.61),.543,.154,t.rail,13)
   # Cartographic marks on the docking bays. None over the centre.
   for k in (-1,1):
    py=(13.45 if not i else 7.8 if i!=3 else 5.6)*k
    for x0 in range(-18 if not i else -11,17 if not i else 10,2):
     d.block((x0,py,.081),(1.51,.247,.045),ochre)
    for x0 in (-12.,0.,11.):
     with d.xf((x0,py+k*.527,.071)):
      for xx in (-.579,0,.579):d.block((xx,0,0),(.205,.68,.046),light,.51)
    if i==0:
     for x0 in range(-3,10):
      j.block((x0,2.12*k,h+3.-abs(x0*.106)),(.38,1.44,.285),brass if x0==-1 else t.ash)
     j.beam((-13,5.9*k,h+1.392),(4.,3.66*k,h+1.821),.293,.331,light)
     j.rod((-16.,7.6*k,h+1.34),(-12.,7.6*k,h+1.34),.77,wear,18)
     for x0 in [-15.65,-14.15,-13.66]:
      j.rod((x0,7.6*k,h+1.34),(x0+.267,7.6*k,h+1.34),.822,brass,16)
    elif i==1:
     for x0 in (-3.6,-1.94,.161):
      j.block((x0,.538*k,h+2.575),(.306,.828,.231),light)
 # Running gear of service and power vehicles; a few stanchions reveal the true scale.
 for i,(x,y,r) in enumerate([(-37,787,-.657),(-63,818,.65),(68,816,1.863),(22.,752.,.541),(-13.23,698.,.412)]):
  if i==0 and 'powercart' in sc().get('Variant','').split('+'):
   from sets.pump import tender
   tender(co,air,x,y,98.328,r,i)
   continue
  with j.xf((x,y,98.191),r),d.xf((x,y,98.191),r):
   j.block((0,0,.612),(5.1,2.702,.682),dark)
   j.block((0,0,1.074),(5.262,2.72,.53),ochre if i!=2 else light)
   j.block((1.52,.158,1.765),(1.768,2.095,.914),t.glass)
   j.block((1.52,.158,2.279),(1.927,2.186,.215),ash)
   d.block((1.478,1.049,2.466),(.41,.33,.168),amber)
   for k in (-1,1):
    for xx in (-1.591,1.708):
     j.rod((xx,k*1.064,.511),(xx,k*1.411,.511),.511,wear,12)
     d.rod((xx,k*1.405,.511),(xx,k*1.452,.511),.27,t.rail,8)
    j.cyl((-2.,.872*k,1.546),.469,.471,rust,12)
    d.block((2.642,.861*k,1.121),(.066,.35,.219),cyan)
    d.block((-2.672,.981*k,1.02),(.116,.24,.163),t.ruby)
   if i==1 or i==3:
    for n in range(2):
     x0=-5.669-5*n
     j.block((x0,0,.891),(4.29,2.172,1.394),light if not n else rust)
     for xx in (-1.62,-.42,1.33):
      j.block((x0+xx,0,1.43),(.185,2.31,.518),dark)
      j.block((x0+xx,0,.512),(.708,2.381,1.091),wear)
     d.block((x0+2.34,0,.493),(1.,.38,.349),t.copper)
 flush='quoin' in sc().get('Variant','').split('+')
 # The deck grows heavier towards the rim, around the turbolift hatches.
 with d.xf((0,793,97)),g.xf((0,793,97)):
  for i in range(32):
   a=i*math.tau/32
   with d.xf(r=a),g.xf(r=a):
    for xx in (-7.221,7.221):
     g.block((xx,78.92,1.45),(.737,9.61,.45),ash)
     d.block((xx,80.4,1.79),(.294,4.,.37),dark)
    for k in [-1,1]:
     g.block((6.14*k,89.95,1.783),(.76,7.921,1.086),t.copper)
     if i%4:
      d.block((5.36*k,92.921,1.83),(.39,2.419,.32),t.rail)
     for r0 in [38.,49.,56.5,71.9]:
      d.block((r0*.0967*k,r0,1.202 if flush else 1.257),(.13,.7,.053 if flush else .094),light)
    if i%8 not in [0,1,7]:
     g.taper(0,92.21,-12,1.17,7.,3.361,8.23,8.42,ash,0,-1.92)
     d.block((0,94.026,-4.41),(8.88,.652,1.59),t.copper)
     for xx in (-1.2,0,1.2):d.block((xx,94.61,-4.3),(.622,.583,.644),c([amber,ion,dark]))
    for r0 in (39.53,58.55,71.1,72.2):
     d.band((0,0,1.196 if flush else 1.228),r0,r0+(.16 if r0<59 else .29),.04,dark,10,False,.009,math.tau/32-.018)
    if i%2:
     d.band((0,0,1.189 if flush else 1.29),68.12,68.67,.059,ochre,9,False,.021,.157)
     for k in range(11):d.block((-5.491+1.049*k,65.,1.184 if flush else 1.402),(.524,1.438,.071),ash if k%2 else t.bronze,-.16)
   if i%4==0:
    d.band((0,0,1.204 if flush else 1.467),5.51,5.97,.168,brass,10,False,a+.114,math.tau/8-.228)
  # Segmented hatches and metal ribs running the whole length of the dock.
  for i in range(19):
   y=-196.9+i*5.94
   d.block((0.,y,1.168),(36.22,.17,.084),dark)
   d.block((0.,y+.19,1.162),(26.,.061,.12),t.rail)
   for k in [-1,1]:
    d.block((k*12.35,y+2.89,1.169),(4.724,5.336,.115),wear if i%4 else t.ash)
    d.block((k*12.218,y+.923,1.286),(2.62,.56,.211),dark)
    g.block((k*20.728,y,1.716),(1.111,5.367,1.236),ash)
    if i%4==1:
     g.cyl((k*17.98,y,2.73),.283,3.,dark,12,False,.202)
     d.cyl((k*17.98,y,4.293),.231,.421,amber,11)
   if i<16:
    d.block((0.,y,1.207),(.472,2.761,.106),light)
    d.block((7.975,y+.275,1.227),(.35,4.91,.095),ochre)
    d.block((-7.975,y+.275,1.227),(.35,4.91,.095),ochre)
 # Dock lamps cast elliptical pools. The guide lights come on later.
 for i in range(4):
  a=i*pi*.5+.777
  x=-sin(a)*75.;y=793+cos(a)*75.
  if getattr(air,'berth',False):continue
  panel(co,'Freight gantry',(x,y,105.),(x*.76,793.+(y-793.)*.77,98),5.61,2.51,718 if i%2 else 954,'#9bc9fc' if i%2 else '#f1a452',107)
 g.finish();d.finish();j.finish()

def lowcloud(g,sh,p,inc,dist,dp,w):
 # Camera is in the loggia. Below it the upper face of the dock lies
 # at local Z -327.6. Sample the scatter along the ray below the berth.
 from lib.horizon import vector_scale
 z=g.xyz(p)[2];y=g.xyz(p)[1]
 viewz=g.val('MAXIMUM',g.xyz(inc)[2],.14)
 deck=g.val('DIVIDE',g.add(g.mul(z,-1.),-360),viewz)
 lens=g.val('MINIMUM',g.val('MAXIMUM',deck,0.),dist)
 field=g.vec('ADD',p,vector_scale(g,inc,lens))
 smear=g.vec('MULTIPLY',field,(.005,.0084,.0141))
 dens=g.noise(smear,1.,5.21,.583,.226)
 lace=g.noise(smear,3.314,4.,.524,.144)
 nu=g.add(g.mul(dens,.862),g.mul(lace,.321))
 band=g.map(g.add(z,g.madd(nu,-63,29)),-324.,-486.,0.,1.)
 far=g.mul(g.map(y,517.,673.,0,1),g.map(z,-193.,-362.,0.,1.))
 mask=g.val('MAXIMUM',g.mul(band,.417),g.mul(far,.227))
 factor=g.mul(dp.outputs['Is Camera Ray'],mask,g.map(nu,.326,.835,.286,1.418),w,cl=True)
 city=g.mix((.0098,.0225,.052),(.072,.051,.059),g.map(dens,.495,.763,0,1))
 return g.blend(factor,sh,g.em(city))
def relays(co,factor):
 def response(lamp,start,watts):
  for k,v in [(-1,.001),(1,.92),(3,1.06),(7,1.)]:
   key(lamp.data,'energy',int(start+k),v*watts*factor)
  lamp.visible_glossy=False
 # The raised housings graze the plates and the skids inward of them.
 for i in range(32):
  a=tau*i/32
  if abs(sin(a))<=.254 and cos(a)<=0:continue
  def at(r,h):return (-sin(a)*r,793.+cos(a)*r,h)
  warm=i%4==0
  s=panel(co,'Switch • boundary',at(88.413,100.12),at(74.38,97.65),5.64,.883,141,'#ffbc64' if warm else '#8ed6ff',94)
  response(s,59+1.303*abs(i-16),284 if warm else 206)
 for i in range(8):
  a=tau*(i+.5)/8
  p=(-sin(a)*52.1,793+cos(a)*52.1,98.939)
  s=light('Switch • ID',p,'POINT',84,'#91dcfa',co,size=2.37)
  response(s,83+abs(4-abs(i-3.5)),203)
 for j in range(0,14,2):
  y=-197+793+j*7.89
  for k in (-1,1):
   s=panel(co,'Switch • aisle',(k*16.13,y,99.226),(k*9.87,y,97.53),6.713,.715,71,'#88d1ff',96)
   response(s,50+j*.693,109)

