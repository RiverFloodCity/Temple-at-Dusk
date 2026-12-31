"""Rain screens, observation slots and the two levels of the inspection route.
Positions in metres, before the four cardinal rotations."""
from lib.finish import *

def make(t,a):
 co=collection('15   /   Keepers of the roof')
 pack=collection('Four piers • wind returns',False)
 g=Batch('Behind the screen • lintels and reveals',pack)
 h=Batch('Behind the screen • copper and glazed light slots',pack)
 r=Batch('Keepers • handrails, scuppers, and falls',pack)
 u=random.Random(8377661)
 for side in (-1,1):
  for j in range(9):
   y=-506+17.45*j
   with g.xf((side*54.26,y,412.7),pi/2*side), h.xf((side*54.26,y,412.7),pi/2*side):
    # The three pilasters split the gallery. Do not run glass through the downpipes.
    for k in range(5):
     if k==2 and not j%4:continue
     x=side*(k-2)*2.52
     with h.xf((x,0,0)):
      h.block((0,.057,.012),(2.488,.671,3.28),t.slit)
      h.block((0,-.319,.035),(2.241,.088,2.843),t.copper)
      h.block((0,-.38,.05),(2.027,.047,2.658),t.glass)
      mode=u.random()
      for f in (-1,1):
       xl=f*.481
       h.block((xl,-.42,-.165),(.827,.069,1.977),t.inter if mode<.169 else t.glass)
       h.block((xl,-.481,1.136),(.827,.075,.351),t.nite if mode<.076 else t.inter)
       h.block((xl,-.698,.992),(.602,.412,.063),t.bronze)
       if mode<.27:h.block((xl,-.617,-.974),(.43,.062,.12),t.panes)
      h.block((0,-.566,.156),(.084,.374,2.736),t.copper)
      h.block((0,-.657,.807),(2.136,.398,.149),t.ash)
      for dz in (-1.132,1.387):h.block((0,-.676,dz),(2.119,.751,.098),t.bronze)
     for dx in (-1.26,1.26):
      if k and dx<0:continue
      xx=x+side*dx
      g.block((xx,-.396,-.018),(.322,1.41,3.396),t.trava)
      h.block((xx,-1.111,.047),(.233,.244,2.925),t.bronze)
      h.block((xx,-1.256,.064),(.076,.115,2.486),t.rail)
    for z,w,d,thk,m in [(2.32,15.144,1.216,.203,t.copper),(2.14,15.073,1.676,.237,t.plates[4]),(1.962,14.839,1.783,.157,t.bronze),(1.633,13.551,1.316,.166,t.ash),(-1.781,14.674,1.353,.265,t.ash),(-1.921,14.984,1.817,.169,t.bronze),(-2.133,14.611,1.337,.345,t.plates[2])]:
     g.block((0,-d*.39,z),(w,d,thk),m)
    for v in (-1,1):
     g.block((v*6.769,-.48,.011),(.538,1.12,3.715),t.bronze)
     g.block((v*7.128,-.31,.041),(.361,.867,3.792),t.plates[2])
     for k in range(3):
      r0=.498-k*.083
      h.block((v*(6.923-k*.111),-.731+k*.147,-2.493-k*.286),(r0*1.751,r0*1.725,.341),t.ash)
    # Vent shade with a folded leading edge and splayed ends
    for k in (0,1):
     h.block((0,-1.711-.328*k,1.75-.128*k),(13.756,.37,.088),t.bronze,(.35,0,0))
    for x0 in (-6.446,-3.774,3.774,6.446):
     h.beam((x0,-.854,1.052),(x0,-2.082,1.654),.119,.102,t.copper)
    # A near-black soffit with recessed stainless baffles above the slit
    for i in range(3):
     h.block(((i-1)*3.498,-.408,22.231),(3.442,1.425,3.298),t.slit)
     for k in range(6):h.block(((i-1)*3.498,-1.465,20.963+.43*k),(3.349,1.193,.18),t.copper if i!=1 else t.ash,(.33,0,0))
    for v in (-1,1):
     h.block((v*5.353,-.628,22.222),(.32,2.721,3.577),t.bronze)
     h.block((v*5.733,-.473,21.376),(.211,2.842,.516),t.lime)
    h.block((0,-1.03,20.53),(11.637,2.28,.31),t.ash)
    h.block((0,-2.214,22.127),(11.032,.241,.149),t.bronze)
   if j%4==0:
    with g.xf((side*56.67,y,0),pi/2*side),h.xf((side*56.67,y,0),pi/2*side):
     # Fluted casting with individual bolted sections
     for x,d,w,m in [(0,.273,1.597,t.copper),(-1.422,.467,.297,t.bronze),(1.422,.467,.297,t.bronze),(-.434,.367,.178,t.rail),(.434,.367,.178,t.rail)]:
      g.block((x,-.215,347.81),(w,d+.13,166.637),m)
     for z in [277.,300.,318.,341.,363.,384.,401.,414.526,423.922,431.]:
      h.block((0,-.266,z),(4.532,.91,.53),t.ash)
      for xx in (-1.49,1.49):h.block((xx,-.697,z),(1.095,.433,.832),t.bronze)
     for z,w,d,k,m in [(434.851,4.276,1.923,1.66,t.trava),(436.092,5.088,2.131,.866,t.ash),(436.657,5.708,2.553,.36,t.rail),(437.536,6.01,2.948,1.445,t.copper)]:
      g.block((0,-.156,z),(w,d,k),m)
     for xx in range(-2,3):h.block((xx*.769,-1.21,434.199),(.399,1.135,2.69-.386*abs(xx)),t.bronze)
  # Narrow upper inspection ledge, tubular rail, drop chain, downpipe
  with r.xf((side*56.673,-430,444.68),pi/2*side):
   for k in range(4):
    yy=-487.186+40.926*k
    x=(yy+430)*side
    with r.xf((x,0,0)):
     w=40.913
     r.block((0,1.265,.084),(w,4.443,.22),t.ash)
     r.block((0,.717,.198),(w-.151,2.811,.081),t.trava)
     r.block((0,-.592,.31),(w,.16,.329),t.copper)
     for z,m,d in [(1.324,t.bronze,.123),(.688,t.copper,.099)]:
      r.block((0,-.595,z),(w,d,d),m)
     for ii in range(15):
      xx=(ii-7)*w/15
      r.block((xx,-.59,.807),(.119,.137,1.144),t.copper)
      if ii%5==2:
       r.block((xx,-.54,.584),(.388,.313,1.041),t.bronze)
       r.block((xx,-.58,1.239),(.327,.335,.355),t.panes)
       r.block((xx,-.587,1.46),(.482,.455,.145),t.copper)
      r.block((xx,1.521,.281),(.184,1.118,.132),t.ash)
     r.block((0,2.416,.23),(w,.636,.185),t.copper)
    for v in (2.529,2.749):r.block((x,v,.36),(w,.197,.148),t.bronze)
   for k in range(19):
    xx=side*(-77.765+k*8.212)
    r.block((xx,-1.317,-.04),(1.229,1.583,.527),t.bronze)
    r.block((xx,-2.184,-.105),(.778,.255,.355),t.slit)
    r.block((xx,-1.573,-.428),(1.025,2.103,.394),t.ash)
    if k%4==2:
     for v in (-1,1):
      r.beam((xx+v*.412,-1.128,-.318),(xx+v*.412,-.927,-2.817),.128,.315,t.bronze)
 # Each gallery typology is repeated once at each of the four gates.
 g.finish();h.finish();r.finish()
 for i in range(4):instance(pack,'North wind • return %i'%i,(0,0,0),co,r=pi*.5*i)
 return co

def exposure(t,a):
 # A duplicate material leaves the same limestones usable on cornices and tower crowns.
 def one(source,pier):
  m=source.copy()
  m.name=('Runoff • pier  ' if pier else 'Runoff • slope  ')+source.name.split(' • ')[-1]
  g=Graph(m.node_tree,False)
  sh=next(n for n in g.ns if n.type=='BSDF_PRINCIPLED')
  old=lambda key:sh.inputs[key].links[0].from_socket
  p=g.node('NewGeometry').outputs['Position']
  x,y,z=g.xyz(g.vec('ABSOLUTE',p))
  if pier:
   w=g.map(g.val('MAXIMUM',x,y),358.,522.,.0,1.,False)
   h=g.map(z,269.,433.,.0,1.)
  else:
   w=g.map(g.val('MINIMUM',x,y),34.,414.,.0,1.)
   h=g.map(z,166.,413.,.0,1.)
  inp=g.tex(AS/'derived'/('drip_return.png' if pier else 'drip_slope.png'),g.combine(w,h,0.),'Non-Color')
  inp.extension='EXTEND'
  d,wash,r=g.xyz(inp.outputs[0])
  film=g.noise(g.vec('MULTIPLY',p,(1.526,1.526,.277)),1.011,3,.616)
  var=g.noise(p,.0782,4,.61,.84)
  flake=g.noise(p,7.893,3,.6)
  spots=g.map(g.add(g.mul(film,.48),g.mul(var,.52)),.497,.793,0,.352)
  fade=g.map(z,267.,277.,0.,1.) if pier else g.map(g.val('MAXIMUM',x,y),432.,401.,0.,1.)
  gain=1.
  if 'vellure' in a.variant.split('+'):
   # Let the western return read as stone kept in repair. At the
   # upper edge of the raking face the afternoon sun brings up relief.
   gain=.793 if pier else .923
   d=g.val('DIVIDE',d,g.madd(d,1.733 if pier else .426,1.))
  reach=g.mul(fade,gain)
  shaded=g.mul(g.add(g.mul(d,.97),spots),g.madd(flake,.337,.821),reach,cl=True)
  colour=g.mix(old('Base Color'),(.054,.048,.042),shaded)
  exposed=g.add(g.mul(.648,wash),g.madd(var,.427,-.309))
  colour=g.tint(colour,g.add(1.,g.mul(reach,exposed)))
  g.set(sh,'Base Color',g.tint(colour,g.add(1.,g.mul(shaded,-.147))))
  g.set(sh,'Roughness',g.add(old('Roughness'),g.mul(shaded,.188),g.madd(film,.194,-.093)))
  g.set(sh,'Normal',g.bump(g.mul(r,fade),.112*gain,.857,old('Normal')))
  g.set(sh,'Metallic',g.madd(shaded,-.076,.154))
  g.arrange(next(n for n in g.ns if n.type=='OUTPUT_MATERIAL'))
  return m
 t.face={m:one(m,False) for m in t.plates}
 t.face90={m:one(m,True) for m in t.plates}

def waterspouts(t):
 """Access along the hanging sill and the rainwater collector at the return."""
 co=collection('16   /   Cleaning the clerestory')
 pack=collection('Run of copper',False)
 g=Batch('Scuppers • the hanging rail',pack)
 h=Batch('Scuppers • birdsmouth and shadow joint',pack)
 for s in (-1,1):
  # Small drop into the gutter. Divided stone and folded flashing leave a shadow line.
  for k in range(19):
   x=s*(66.33+14.602*k)
   for y,z,w,d,th,m in [(-355.796,419.602,14.515,1.783,.312,t.ash),(-355.21,418.585,14.497,.376,1.742,t.plates[k%5]),(-355.974,418.124,14.549,1.341,.221,t.bronze),(-356.256,418.126,14.417,1.299,.117,t.rail),(-359.023,414.225,14.467,1.554,.248,t.ash),(-358.234,413.240,14.521,1.42,.231,t.copper),(-359.411,402.545,14.572,1.617,.245,t.bronze),(-359.39,401.392,14.538,1.662,.274,t.ash)]:
    g.block((x,y,z),(w,d,th),m)
   for f in (-.5,0):
    xx=x+14.602*f
    h.block((xx,-359.522,414.773),(.165,.136,1.411),t.ash)
    for j in (.295,.884):h.block((xx+3.651,-359.575,414.569+j),(7.347,.122,.109),t.copper if j<.5 else t.bronze)
    h.beam((xx,-353.427,410.866),(xx,-359.229,413.034),.363,.39,t.ash)
    for u in (-1,1):h.block((xx+u*.313,-359.017,413.696),(.091,.87,1.214),t.bronze)
    h.block((xx,-359.402,413.387),(.853,.855,.761),t.copper)
    h.block((xx,-359.852,413.494),(.581,.111,.379),t.slit)
    if k%3 and f<0:
     h.block((xx,-359.903,414.232),(.423,.226,.171),t.panes)
  angle=math.atan(144/274)
  with h.xf((s*201,-497.1,130),(-angle,0,0)):
   for dx in (-1,1):
    for j in (14.97,29.26):
     # Brackets for the last three rungs of the buttress.
     h.block((dx*j,-5.723,300.371),(.558,3.127,13.214),t.copper)
     for z in (297.,302.,306.):
      h.block((dx*j,-7.233,z),(1.773,1.692,2.282),t.plates[3])
      h.block((dx*j,-8.062,z),(.805,.32,1.193),t.bronze)
     h.block((dx*j,-7.319,300.483),(.21,.272,14.571),t.rail)
    for x,w in [(36.632,.664),(37.693,.361),(43.529,.234),(47.327,.836)]:
     h.block((dx*x,-2.43,173.478),(w,1.094,258.62),t.ash if w<.661 else t.bronze)
    for z in (120.,164.,211.,240.,267.,283.,301.):
     h.block((dx*40.621,-1.115,z),(9.922,2.268,.544),t.ash)
     h.block((dx*38.371,-6.471,z),(2.133,.671,.348),t.bronze)
   for j in (-1,0,1):
    x=j*15.3
    for z in (238.26,265.91,293.67):
     h.block((x,-4.298,z),(12.592,.76,.272),t.copper)
     for k in range(14):
      xx=x+.841*(k-6.5)
      h.block((xx,-4.041,z-1.181),(.611,1.147,1.446),t.slit)
      h.block((xx,-4.611,z-.598),(.777,.719,.322),t.bronze)
    for v in (-1,1):h.block((x+v*5.971,-4.135,251.),(.252,.483,91.796),t.ash)
  # Stone cap to the lintel. Set back the grout slightly to read only in grazing light.
  with g.xf((s*58.142,-430.,443.17),pi/2*s):
   for k in range(23):
    x=s*(86.947-7.816*k)
    g.block((x,0,0),(7.759,.824,2.958),t.plates[(3*k+4)%5])
    g.block((x,-.282,1.293),(7.703,.543,.197),t.ash)
    g.block((x,-.413,-1.437),(7.673,.449,.313),t.bronze)
    if k%3==2:
     for j in range(5):g.block((x+.742*(j-2),-.423,.014),(.501,.211,.472),t.ash)
     g.block((x,-.463,.321),(4.168,.384,.139),t.bronze)
 g.finish();h.finish()
 for i in range(4):instance(pack,'Four turns • flashings %i'%i,(0,0,0),co,r=pi*.5*i)
