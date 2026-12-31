"""The south-eastern lantern. Inner faces of a dozen battered buttresses surround a circular sun pavement."""
from lib.lookout import *
from lib.thrones import *
from cast.bench import *
from sets import landing
ORIGIN=(147.,-147.,646.23)
DIA=17.78
APOTHEM=8.878
BATTER=.285
def make_floor(h,co):
 # Limestone fields, red jasper, mother-of-pearl, rounded electrum fillets.
 h.shell=stone('Pavement • fossil ivory','#d0af85',.286,'marble_01',2.65,.17,.21,True)
 h.coral=stone('Pavement • bruised damson','#633439',.302,'marble_01',1.817,.18,.329,True,True)
 h.rose=stone('Pavement • red jasper','#93422d',.269,'marble_01',2.216,.213,.31,True)
 g=Batch('Ceremony   /   radial slabs',co)
 g.cyl((0,0,-.203),9.48,.342,h.ink,216,False)
 g.cyl((0,0,-.018),1.274,.036,h.coral,216,False)
 ringfloor(g,(0,0,0),[(1.262,h.lightgold),(1.285,h.russet),(1.351,h.ochre),(1.372,h.coral),(1.39,h.brass),(1.414,None)],216)
 fantrim(g,(0,0,0),1.412,3.68,-.023,24,[h.shell],0,gap=.0017,steps=11)
 ringfloor(g,(0,0,0),[(3.68,h.brass),(3.693,h.coral),(3.723,h.rose),(3.856,h.coral),(3.889,h.brass),(3.9,h.ochre),(3.97,None)],216)
 fantrim(g,(0,0,0),3.967,5.223,-.023,24,[h.tile,h.tile,h.shell,h.shell],0,gap=.0027,steps=10)
 ringfloor(g,(0,0,0),[(5.22,h.ochre),(5.273,h.brass),(5.292,h.russet),(5.349,h.coral),(5.487,h.brass),(5.506,h.russet),(5.64,None)],216)
 for ri,ro,m in [(5.636,7.127,h.ochre),(7.131,7.388,h.coral),(7.392,8.1,h.umber),(8.104,9.271,h.slate)]:
  fantrim(g,(0,0,0),ri,ro,-.023,36,[m],0,gap=.004,steps=7)
 for r,m in [(5.712,h.brass),(6.95,h.bronze),(7.036,h.brass),(7.245,h.brass)]:
  g.band((0,0,0),r-.017,r,.0011,m,216,False)
 g.finish()
 g=Batch('Sun compass   /   champlevé, 12 fronds and 48 stems',co)
 wheel(g,(0,0,.0002),1.246,.0011,h.brass,h.rose,24,True,pi/24)
 for i in range(12):
  with g.xf(r=tau*(i+.5)/12):
   g.extrude([(0,1.68),(-.042,2.11),(.0,3.48),(.042,2.11)],.0001,.001,h.coral,'XY')
   g.extrude(leafpath(0.,1.348,.223,.701),.0001,.0014,h.rose,'XY')
   g.extrude(leafpath(0.,1.471,.121,.391),.0015,.00055,h.brass,'XY')
   g.extrude(leafpath(0.,2.928,.112,.708),.0003,.00091,h.brass,'XY')
   for si in [-1,1]:
    for k in range(6):
     t=k/6
     a=V((.039+.013*t,1.979+.198*k))
     e=V((.529-.073*t,2.671+.147*k))
     path1=bez(a,a+V((.057,.344-.112*t)),e-V((.148,.245)),e,12)
     path2=bez(e,e-V((.274,.431-.057*t)),a+V((.039,.103)),a,12)
     g.extrude([(si*x,y) for x,y in path1[:-1]+path2[:-1]],.0001,.0012,h.rose if k%3 else h.coral,'XY')
    for r,sz,m in [(1.82,.041,h.coral),(2.002,.056,h.brass),(2.28,.082,h.coral)]:
     x=si*(.223+.393*(r-1.82))
     g.cyl((x,r,.0008),sz,.0011,m,24,False)
     g.cyl((x,r,.0014),sz*.43,.0012,h.lightgold,18,False)
   with g.xf(r=pi/12):
    for si in [-1,1]:
     g.extrude([(si*x,y) for x,y in [(0,2.67),(.022,2.596),(.259,3.613),(.137,3.622)]],.0002,.0011,h.ochre,'XY')
    g.extrude(leafpath(0,2.986,.14,.585),.0002,.0011,h.russet,'XY')
    for r,t in [(4.093,.2),(4.346,.312),(4.613,.48),(4.886,.67),(5.124,.77)]:
     g.extrude([(0,r-.105),(.074*t,r),(0,r+.107),(-.074*t,r)],.0001,.001,h.russet,'XY')
  for j in range(4):
   with g.xf(r=tau*(i+j*.25)/12):
    g.extrude(leafpath(.0,5.634,.104,.361),.0002,.0011,h.russet,'XY')
    g.extrude(leafpath(.0,6.959,.12,-.367),.0002,.0011,h.russet,'XY')
    g.extrude([(-.053,6.273),(0.,6.082),(.053,6.273),(0.,6.502)],.0002,.0011,h.brass,'XY')
 g.finish()
def radius(z):return APOTHEM-z*BATTER
def win(h,co,a):
 # The angled panes sit behind the stone reveal. The south bay is a lift, the next two have shorter sills.
 h.glass=glass('Lantern glass','#ffd9b8',.059 if 'ghost' not in a.variant else .255,.042)
 h.grey=stone('Piers • warm alabaster','#c6b79e',.367,'grey_plaster_02',2.714,.113,.166)
 h.tusk=stone('Piers • shell','#d1c1a3',.289,'marble_01',3.562,.168,.207)
 h.green=stone('Piers • desaturated serpentine','#43403e',.319,'granite_tile_03',2.788,.082,.19,False,True)
 h.soft=emit('Practical • opaline fins','#ffddad',3.86)
 g=Batch('Ringwall   /   layered apron and seats',co,bv=.0051)
 f=Batch('Lantern   /   leaning jambs',co,bv=.0092,seg=3)
 j=Batch('Lantern   /   structural brass, setting rail, rain gaskets',co,bv=.00188)
 q=Batch('Lantern   /   11 optical flats',co)
 for i in range(12):
  ang=rad(30*i)
  w=2*tan(pi/12)
  def bar(B,x0,z0,z1,d,b,l,m):
   y=radius(z0)+b
   B.taper(x0,y,z0,z1,l,d,l,d,m,dx=-BATTER*x0*(z1-z0)/APOTHEM,dy=radius(z1)-radius(z0))
  with g.xf(r=ang),f.xf(r=ang),j.xf(r=ang),q.xf(r=ang):
   if i!=6:
    g.taper(0,8.91,-.18,.476,4.893,1.2,4.667,1.184,h.grey,dy=-.112)
    for z,wid,deep,H,m in [(.078,4.571,.438,.162,h.green),(.176,4.534,.438,.045,h.brass),(.255,4.545,.251,.134,h.lime),(.366,4.549,.329,.048,h.umber),(.433,4.547,.451,.101,h.tusk),(.498,4.642,.426,.034,h.bronze),(.562,4.701,.266,.109,h.ink),(.609,4.744,.239,.026,h.steel)]:
     g.block((0,8.32-deep*.21+.383*step(z,.5,.517),z),(wid,deep,H),m)
    # inlaid sill with occasional inspection ports
    g.block((0,8.12,.179),(4.39,.028,.022),h.bronze)
    for x0 in [-1.161,0,1.161]:
     g.rounded((x0,8.224,.487),(.974,.172,.008),.076,h.bronze)
     g.rounded((x0,8.224,.492),(.933,.152,.008),.067,h.green)
     for k in range(8):g.block((x0+.091*(k-3.5),8.222,.496),(.012,.119,.008),h.ink)
    for z,H,d,m in [(.633,.167,.167,h.trim),(.699,.079,.182,h.bronze),(.746,.025,.127,h.brass),(4.554,.108,.165,h.brass),(4.792,.459,.255,h.ink),(4.92,.129,.356,h.brass)]:
     bar(j,0,z-H/2,z+H/2,d,-.036,radius(z)*w+.08,m)
    z1=.701;z2=4.614
    q.add([(s*radius(z)*w*.5,radius(z),z) for s,z in [(-1,z1),(1,z1),(1,z2),(-1,z2)]],[(0,1,2,3)],h.glass)
    if 'last' in a.variant and i in (4,5,7,8,9,10):
     # An acoustically isolated, vertical inner pane protects the lower bay from city noise.
     W=1.878;D=7.884
     inn=glass('Inner pane — sound insulation' + (' / east' if i==10 else ''),'#fff1de',.186 if i==10 else .024,.014)
     q.add([(-W,D,.606),(W,D,.606),(W,D,3.363),(-W,D,3.363)],[(0,1,2,3)],inn)
     for H,U,Y,ma in [(.504,.202,.318,h.grey),(.623,.049,.141,h.bronze),(.665,.038,.097,h.brass),(3.356,.018,.063,h.bronze)]:
      g.block((0,D,H),(2*W+.11,Y,U),ma)
     for sign in (-1,1):
      j.block((sign*W,D,1.974),(.045,.061,2.789),h.bronze)
      j.block((sign*(W-.027),D,1.974),(.01,.036,2.791),h.lintel)
    # dark bronze fillet and narrow, curved corner gussets
    for s in [-1,1]:
     for dx,b,d,l,m in [(-.133,0,.287,.173,h.forge),(-.226,-.04,.087,.055,h.bronze),(-.26,-.049,.028,.019,h.steel)]:
      bar(j,(radius(.52)*w*.5+dx)*s,.52,4.825,d,b,l,m)
     pts=[(0,.708),(.933,.708),(.933,.753),(.81,.762),(.64,.791),(.542,.831),(.445,.883),(.376,.952),(.306,1.127),(.211,1.407),(0,1.513)]
     for top in (True,False):
      path=[(d,5.244-z if top else z) for d,z in pts]
      j.rows([[(s*(radius(z)*w*.5-u),radius(z)+shift,z) for u,z in path] for shift in (-.073,.103)],h.trim,cap=True,rev=(s<0)^top)
      j.rope([(s*(radius(z)*w*.5-u),radius(z)-.078,z) for u,z in path[2:-1]],.016,h.brass,9)
   # A continuous inner frieze carries each bay over the mullions.
   for z,H,d,b0,m in [(4.822,.381,.745,-.171,h.tusk),(4.926,.073,.663,-.349,h.bronze),(5.009,.084,.542,-.373,h.lightgold),(5.197,.352,.726,-.543,h.green),(5.346,.092,.764,-.712,h.bronze),(5.431,.105,.795,-.764,h.lime)]:
    bar(g,0,z-H/2,z+H/2,d,b0,(radius(z)+b0)*w+.234,m)
   for k in range(9):
    x0=(k-4)*.349
    with j.xf((x0,radius(5.182)-.957,5.185)):
     j.rounded((0,0,0),(.289,.074,.204),.097,h.bronze,'XZ')
     j.rounded((0,-.045,0),(.24,.063,.166),.078,h.forge,'XZ')
     j.rounded((0,-.076,0),(.155,.023,.097),.042,h.soft,'XZ')
  # Scroll in plan. A wide base becomes the slim, luminous face of the pier.
  with f.xf(r=ang+pi/12),j.xf(r=ang+pi/12):
   ribs=[(-.031,.886,7.373,9.579),(.069,.901,7.349,9.541),(.12,.864,7.367,9.5),(.231,.799,7.392,9.44),(.32,.79,7.458,9.383),(.765,.71,7.541,9.372),(1.563,.553,7.746,9.043),(2.766,.465,7.667,8.784),(3.723,.467,7.43,8.453),(4.551,.543,7.14,8.33),(4.919,.68,6.671,8.083),(5.432,.778,6.19,7.966),(5.672,.843,6.059,7.82)]
   rows=[]
   for z,r,y,b in ribs:
    path=rounded(2*r,b-y,min(.432,r*.767,(b-y)*.38),14)
    rows.append([(x,(b+y)/2+v,z) for x,v in path])
   f.rows(rows,[h.green,h.bronze,h.tusk,h.grey,h.grey,h.grey,h.grey,h.grey,h.grey,h.tusk,h.bronze,h.tusk],sm=True,cap=True)
   for l in [2,4,10,11]:j.rope(rows[l],.014,h.brass,8,loop=True)
   for shift,l,r,m in [(0.,-.002,.091,h.bronze),(0.,-.038,.069,h.brass),(0.,-.087,.042,h.soft),(-.184,.006,.021,h.bronze),(.184,.006,.021,h.bronze)]:
    points=[(shift,y+l,z) for z,b0,y,b in ribs[3:-1]]
    j.rope(points,r,m,16)
   j.oval((0,7.361,.389),(.113,.064,.211),h.bronze,36,17)
   j.oval((0,7.314,.376),(.064,.033,.142),h.umber,32,17)
   j.oval((0,7.288,.375),(.024,.027,.105),h.globe,24,18)
   for s in [-1,1]:
    j.rope([(s*(r+.0038),y+(b-y)*.552,z) for z,r,y,b in ribs[2:-1]],.026,h.bronze,8)
 for k in (g,q,j,f):k.finish()
def canopy(h,co):
 g=Batch('Ceiling   /   segmented rings, oculus',co)
 for ri,ro,z,m in [(0.01,2.42,5.936,h.sand),(2.37,2.51,5.756,h.brass),(2.48,2.582,5.683,h.trim),(2.53,2.613,5.71,h.wick),(2.61,2.675,5.634,h.brass),(2.67,3.314,5.701,h.russet),(3.307,3.464,5.58,h.bronze),(3.454,4.889,5.446,h.lime),(4.887,5.022,5.31,h.umber),(5.021,5.211,5.27,h.brass),(5.208,5.27,5.224,h.soft),(5.264,5.553,5.13,h.green),(5.552,5.633,5.19,h.globe),(5.63,6.166,5.24,h.bronze),(6.163,7.367,5.398,h.lime),(7.362,9.1,5.54,h.umber)]:
  g.band((0,0,z+.25),ri,ro,.5,m,180,False)
 for i in range(24):
  with g.xf(r=i*tau/24):
   g.taper(0,4.18,5.378,5.574,.173,1.483,.221,1.522,h.lime)
   g.block((0,4.18,5.353),(.047,1.406,.068),h.brass)
   g.block((0,5.441,5.037),(.366,.402,.218),h.bronze)
   g.cyl((0,5.439,4.971),.134,.158,h.ink,48)
   g.cyl((0,5.439,4.878),.116,.031,h.white,48)
 with g.xf((0,0,5.922),(pi,0,0)):wheel(g,(0,0,0),2.28,.024,h.brass,h.umber,24)
 g.finish()
def lightchamber(a,h,co):
 night='deep' in a.variant or 'late' in a.variant
 veil=.43 if 'late' in a.variant else 1.
 warm='coral' in a.variant
 world('blue' if night else 'rose' if warm else 'violet',-35,5,.119 if night else .149,.546 if 'late' in a.variant else .32 if night else .472,ambient=('#658cdc',.26),drama=.82,scale=1.78)
 light('Dying coda',sunvec(-31,7)*4800,'SUN',.61 if not warm else 2.21,'#ff9180',co,(0,0,0),6)
 # A little afterlight through the west bays, warm light from the oculus, cooler open sky.
 panel(co,'Cloud bank',(-6.774,3.467,2.936),(3.07,-.661,1.02),3.71,3.6,288 if not night else 204,'#ff9875',121)
 panel(co,'Cool horizon',(6.136,.479,2.979),(-1.419,-.311,.965),3.811,3.12,92,'#97bdff',137,.654)
 light('Oculus',(0,.12,5.482),'AREA',268*veil,'#ffcb92',co,(0,0,.207),4.22)
 for i in range(12):
  p=where(i,6.449,3.91)
  dest=where(i,4.32,.23)
  pool(co,'Downlight %02d'%i,p,dest,(91 if i%3==0 else 67)*veil,'#ffbe87',33,.8,.322)
  panel(co,'Linear return %02d'%i,where(i,7.27,2.56),dest,.19,3.419,22*veil,'#ffe2af',119,.39)
 if 'last' in a.variant:
  # Gentle floor return, prioritising the gesturing hand and the eyes.
  for i,mag,col in [(11,22,'#ffe0b9'),(0,9,'#ffd7ae'),(1,13,'#fff0d1'),(9,24,'#ffba79'),(10,11,'#ffe0c8')]:
   p=point(i,1.43 if i==1 else -1.29,-1.726,2.456)
   panel(co,'Ivory return '+str(i),p,point(i,0,0,1.126),1.03,1.489,mag,col,81)
   panel(co,'Lantern return '+str(i),point(i,-1.002 if i==1 else 1.088,.482,2.036),point(i,0,0,1.143),.38,1.164,11 if i==1 else 13,'#ffd893' if i in (0,10) else '#89bfff',86)
  panel(co,'Cool side spill',(-1.595,1.711,1.303),(-3.165,3.391,1.187),1.478,1.51,6.36,'#a9caf4',101)
  # Keep the back of the room in silhouette.
  for o in co.objects:
   if o.type=='LIGHT' and any(o.name.startswith(x) for x in ('Oculus','Downlight','Cloud bank')):o.data.energy*=.696
 if 'pearl' in a.variant:
  # An ivory pier reflecting the sunset and a small slit of open sky
  # high enough to give a second, sharper point on the upper cornea.
  for i,s,z,pwr in ((0,1.,1.136,11.16),(11,-1.,1.35,6.13)):
   if 'alabaster' in a.variant:pwr=1.884 if not i else 2.91
   y=-.118
   target=point(i,-.018,y,z)
   panel(co,'Western bounce '+str(i),point(i,.893*s,-1.166,z+.548),target,.608,.897,pwr,'#ffddad',35 if 'alabaster' in a.variant else 54)
   panel(co,'Reflected pane '+str(i),point(i,-.638*s,-1.306,z+.303),target,.089,.493,pwr*.276,'#9dc9ff',33 if 'alabaster' in a.variant else 58)
   panel(co,'Lintel '+str(i),point(i,-.18,-1.36,z+.157),target,.138,.044,.094 if 'alabaster' in a.variant else .31,'#fff1d1',17)
 if 'sarga' in a.variant:
  # A narrow return for the glistening plane of the eye and cyan on the lower lip.
  mark=point(10,-.023,-.143,1.333)
  panel(co,'Dark water',point(10,-1.406,-.823,1.715),mark,.116,.711,1.311,'#cddff9',31)
  panel(co,'Painted pier',point(10,.783,-1.28,1.876),mark,.384,.627,2.451,'#ffd2a1',43)
  panel(co,'Writing slit',point(10,-.321,-1.019,1.492),mark,.054,.122,.351,'#fce9cb',24)
  panel(co,'Evening arch',point(10,-.658,.496,1.976),mark,.315,.544,5.92,'#ffb671',50)
  panel(co,'Southern vent',point(10,-.98,-.327,1.612),mark,.052,.148,.292,'#a4d3ff',23)
 if 'coronet' in a.variant:
  mark=point(1,.011,-.194,1.308)
  panel(co,'Side door • filigree',point(1,.673,-1.831,1.848),mark,.551,.85,5.31,'#ffd7ab',37)
  panel(co,'Cool upright • nickel',point(1,-.681,-1.511,1.496),mark,.077,.668,1.047,'#a3ccff',34)
  panel(co,'Narrow edge • frieze',point(1,.564,.475,1.817),mark,.177,.928,1.83,'#ffdab6',58)
 if 'edged' in a.variant:
  # Thin ribbons of sky reflected in the metal inlay, amber off the opposite pier.
  p=point(10,-.23,-1.609,.938)
  soften='anemone' in a.variant
  panel(co,'Azurite • inner return',p,point(10,-.294,-.379,.684),.578,.321,.862 if soften else 2.23,'#9ad3ff',59)
  panel(co,'Brush gold • under rail',point(10,-1.051,.233,1.612),point(10,-.321,-.354,.733),.278,.381,1.141 if soften else 4.13,'#ffe1a1',41)
 if 'afterlight' in a.variant:
  from sets.returnlight import prepare
  prepare(a,h,co)
 if a.shot=='S17' and 'mullion' in a.variant.split('+'):
  from sets.relay import mirrors
  mirrors(co,'arctic' in a.variant.split('+'))
def urban(a):
 district(ORIGIN,int(a.shot[1:]),-35.6,'indigo',(-19,[(488,-19,76,55,.027),(1020,-78,121,-101,.043),(1540,5,103,89,-.019),(2260,124,116,-96,.037),(3120,47,123,111,-.03)]),spires=True,skip=(2,),quick='flat' in a.variant,air=Air(az=-35,near=118,density=.000341,state='indigo',amp=1.12))
 if 'last' in a.variant and 'flat' not in a.variant:
  towerlanes(Air(az=-35,near=118,density=.00032,state='indigo',amp=1.09),(0,0,0),83,int(a.shot[1:]),[(248,13,57,-36,-.023),(528,32,103,54,.043),(776,63,133,-71,.086),(1039,-15,62,93,-.011)])
def build(a):
 if a.variant=='main':a.variant='last+late'
 h=House();finishes(h)
 co=collection('50  /  The high council lantern')
 make_floor(h,co);win(h,co,a);canopy(h,co)
 landing.opening(h,co,int(a.shot[1:]))
 throne=collection('51  /  Twelve places at the table')
 heads=collection('52  /  The session')
 for i,name in enumerate(CIRCLE):
  if 'single' in a.variant and f'place.{i}.' not in a.variant:name=None
  if a.shot=='S15' and i in (5,6):name=None
  if name and not i and 'cast.Ruen.1' in a.variant:
   from atelier.reedseat import listening
   listening(h,throne,heads,int(a.shot[1:]),0 if a.shot=='S17' else 1)
   continue
  chair(h,throne,i+1,where(i),alpha(i),name,.098 if name=='Thenn' else -.04 if i in (2,7,10) else 0)
  if name and 'clear' not in a.variant:
   actor=Actor(name,heads,where(i),alpha(i),suit='rest' if name=='Oren' else None,lod=0 if ((a.shot=='S17' and i in (0,1,11)) or (a.shot=='S18' and i==10)) else 1 if i in (0,1,11,10,5,6) or i==9 and 'cast.Salme.5' in a.variant else 2,form='chair',ceremonial=i in (5,6))
   if i in (5,6):
    from cast.ceremony import formal_visit
    formal_visit(actor)
   addition(actor,i,int(a.shot[1:]))
   if name=='Thenn' and 'cincture' in a.variant.split('+'):
    from atelier.tuck import weave
    weave()
 photo=collection('54  /  The high sun, below the horizon')
 lightchamber(a,h,photo);urban(a)
 if 'veiled' in a.variant:
  from sets.returnlight import veil_sources
  veil_sources(a,h,photo)
 if 'hush' in a.variant:
  from sets.returnlight import hush
  hush(a)
 if 'louvre' in a.variant:
  from sets.returnlight import louvre
  louvre(photo)
 if 'cabin' in a.variant:
  from sets.returnlight import cabin
  cabin(a,h)
 if a.shot=='S15':landing.disembark(heads,"courtesy" in a.variant)
 for O in list(photo.objects)+list(co.objects):
  if O.type=='LIGHT' and O.data.type=='AREA':O.visible_glossy=False;O.data.specular_factor=0.
 if a.shot=='S17' and 'spectacle' in a.variant.split('+'):
  # Keep the reflections of the high windows out of the lacquered
  # armrest and the circular floor. Link only to the opaque mask shell
  # and its clear filter covers, after excluding the general bounces.
  from sets.relay import restrict_to_mask
  restrict_to_mask(photo,co)
 if 'spangle' in a.variant and a.shot=='S15':
  landing.private_light(photo)
 if 'brine' in a.variant:
  # The light on the forehead changes quality as he turns towards
  # the cold panes. Only the reflected cards see the skin of the visitor.
  isolate=collection('Reflectors • brackish water',False)
  for O in sc().objects:
   if O.name.startswith('Ilu • ') and O.type=='MESH':isolate.objects.link(O)
  for O in list(photo.objects):
   if O.type!='LIGHT':continue
   if O.name in ('Dark water','Painted pier','Evening arch','Writing slit','Southern vent'):
    O.light_linking.receiver_collection=isolate
    O.visible_glossy=True;O.data.specular_factor=1.
    O.data.energy*={'Dark water':.276,'Painted pier':.644,'Writing slit':.103,'Southern vent':.831,'Evening arch':1.318}[O.name]
   if O.name in ('Dark water','Southern vent'):O.data.color=hexa('#89bfff')
   if O.name in ('Ivory return 10','Downlight 10','Linear return 10'):O.data.energy*=.29
  target=point(10,.021,-.071,1.321)
  rim=panel(photo,'Northern opening',point(10,.17,.692,1.772),target,.29,.768,4.612,'#90beff',36)
  rim.light_linking.receiver_collection=isolate
  rim.visible_volume_scatter=False
 if 'plication' in a.variant:
  close=collection('55   /   Cast, seams and seats')
  for i,side,lens in [(1,.691,47),(11,-.41,45),(6,-.603,53),(5,.493,49),(2,.417,49),(0,-.315,46),(3,.513,48),(9,.642,47),(7,-.542,47),(10,-.573,53)]:
   cam('Audition • '+str(CIRCLE[i]),point(i,side,-2.19,1.247),point(i,.0,-.219,.948 if i==0 else .849),lens,close)
  cam('Audition • raised',point(0,.607,-1.694,1.131),point(0,0.,-.123,.976),64,close)
  cam('Audition • profile',point(0,-1.258,-.913,.977),point(0,0.,-.135,.917),59,close)
  cam('Lantern • upholstery',point(10,-1.279,-1.421,1.106),point(10,-.249,-.206,.739),62,close)
  cam('Lantern • vacant',point(4,-1.297,-1.854,1.148),point(4,0,-.05,.741),43,close)
  cam('Lantern • raised seam',point(1,1.05,-1.646,1.035),point(1,.06,-.324,.563),51,close)
 cam('Reverse',(1.039,6.923,2.011),(0.,1.21,1.01),21,photo)
 cam('Copper',(-2.11,4.138,.823),(-2.93,3.612,.884),54,photo)
 o=cam('S16 • twelve seats',(.4,-8.408,2.369),(0,0,.939),20,photo,5.6,8)
 travel(o,[(0,(.472,-8.28,2.284),(-.448,0,1.039),7.988,21.5),(.736,(.059,-6.072,2.049),(0.,0.,1.003),6.846,18.),(1,(.046,-5.78,2.026),(0,0,1.011),6.776,17.)])
 if a.shot=='S15':landing.picture(a,photo)
 if a.shot=='S16' and not 'first' in a.variant:
  o=cam('XVI  /  full chamber',(.5,-8.54,2.883),(0,0,1.4),21.1,photo,6.3,9)
  if 'lastrow' in a.variant:
   from sets.returnlight import last_row
   last_row(o)
  elif 'disclosure' in a.variant:
   from sets.returnlight import disclosure
   disclosure(o)
  elif 'meridian' in a.variant:
   from sets.returnlight import invitation
   invitation(o)
  else:travel(o,[(0,(-.791,-8.332,2.629),(-.246,0.,1.413),8.9,23),(.312,(-.381,-8.079,2.455),(-.079,.0,1.346),8.1,20.5),(.759,(-.044,-7.824,2.334),(.0,.0,1.014),7.81,18.46),(1,(.013,-7.59,2.198),(.0,.0,.98),7.75,17.82)])
 if a.shot=='S17':
  o=cam('XVII  /  the reply',(-.54,-.158,1.213),(1.,3.92,1.039),67,photo,3.811,4.7)
  succession=[(0,(-.341,-.674,1.268),(.832,4.373,1.149),(1.192,4.399,1.243),69),(.184,(-.302,-.607,1.256),(.71,4.396,1.133),(1.093,4.361,1.249),68),(.326,(-.315,-.566,1.252),(-.964,4.33,1.186),(-1.171,4.332,1.24),64),(.432,(-.332,-.508,1.246),(-1.373,4.34,1.171),(-1.194,4.346,1.221),64),(.594,(-.354,-.479,1.229),(-2.81,3.552,1.196),(-3.149,3.12,1.302),66),(.745,(-.346,-.433,1.223),(-3.12,3.369,1.18),(-3.098,3.131,1.293),72),(1,(-.256,-.354,1.272),(-3.148,3.343,1.178),(-3.115,3.11,1.294),74)]
  if 'listen' in a.variant:
   # Hold the rising eye-line through the pan while moving closer to the final speaker.
   succession=[(t,p,(x+dx,y,z+dz),focus,mm) for (t,p,(x,y,z),focus,old), (dx,dz,mm) in zip(succession,[(.059,-.077,81),(.074,-.068,83),(-.004,-.072,75),(-.001,-.058,77),(.025,-.036,76),(-.026,-.041,83),(.001,-.031,88)])]
  if 'listener' in a.variant:
   succession=[
    (0,(-1.483,-.746,1.225),(.792,4.413,1.075),(1.093,4.415,1.278),92),
    (22/167,(-1.436,-.721,1.237),(.702,4.422,1.066),(1.092,4.421,1.277),91),
    (51/167,(-1.343,-.671,1.241),(-1.046,4.367,1.043),(-1.103,4.423,1.217),82),
    (77/167,(-1.235,-.569,1.236),(-1.364,4.378,1.055),(-1.294,4.384,1.226),83),
    (105/167,(-1.136,-.522,1.219),(-2.911,3.277,1.164),(-3.167,3.237,1.34),78),
    (128/167,(-1.006,-.464,1.20),(-2.993,3.269,1.157),(-3.162,3.235,1.343),80),
    (1,(-.741,-.388,1.253),(-3.047,3.273,1.146),(-3.147,3.236,1.342),84)]
  if 'carrier' in a.variant:
   sweep=[(-2.171,96),(-1.895,93),(-.82,85),(-.667,84),(-.649,82),(-.637,83),(-.521,87)]
   succession=[(t,(x,p[1],p[2]),to,focus,mm) for (t,p,to,focus,k),(x,mm) in zip(succession,sweep)]
  if 'answer' in a.variant:
   # Clear a little more time for the listener and pull focus onto the eyes.
   # He sits a head below the shoulder of the first speaker.
   centres=[(1.057,4.397,1.326),(1.103,4.375,1.357),(-1.134,4.392,1.132),(-1.297,4.389,1.136),(-3.097,3.196,1.327),(-3.16,3.225,1.356),(-3.149,3.214,1.351)]
   marks=[(0,99,1.141),(21,96,1.156),(47,96,1.034),(80,103,1.038),(107,87,1.171),(129,87,1.168),(167,93,1.183)]
   succession=[(f/167,p,(x,y,cz),centre,long) for (_,p,(x,y,z),_,_),centre,(f,long,cz) in zip(succession,centres,marks)]
  travel(o,succession)
  if 'rejoinder' in a.variant:
   from sets.relay import rail
   rail(o,'modulation' in a.variant)
 if a.shot=='S18':
  I=lambda x,y,z:point(10,x,y,z)
  p=I(-1.439,-1.321,1.233)
  o=cam('XVIII  /  interlude',p,I(-.08,.01,1.203),66,photo,3.753,2.)
  if 'sarga' in a.variant:
   travel(o,[
    (0,I(-1.898,-1.94,1.312),I(-.459,.032,1.427),10.844,68),
    (14/119,I(-1.847,-1.862,1.32),I(-.402,.003,1.395),8.419,67),
    (32/119,I(-1.739,-1.697,1.305),I(-.191,-.062,1.302),I(-.083,-.128,1.332),71),
    (49/119,I(-1.546,-1.583,1.312),I(-.052,-.082,1.298),I(.012,-.114,1.355),78),
    (56/119,I(-1.455,-1.532,1.293),I(-.023,-.106,1.272),I(.049,-.092,1.355),77),
    (71/119,I(-1.278,-1.424,1.172),I(-.152,-.208,1.013),I(-.114,-.22,1.047),63),
    (88/119,I(-1.112,-1.341,1.078),I(-.231,-.287,.758),1.277,66),
    (1,I(-1.042,-1.197,.991),I(-.235,-.309,.731),1.108,82)])
   if 'pewter' in a.variant:
    for f,d in [(32,2.308),(33,2.29),(42,2.212),(50,2.155),(57,2.073),(63,1.989)]:
     key(o.data.dof,'focus_distance',f,d)
   key(o.data.dof,'focus_distance',99,1.168)
   for f,stop in [(1,4.49),(63,4.52),(85,5.23),(120,5.74)]:
    key(o.data.dof,'aperture_fstop',f,stop)
   return
  if 'dwelling' in a.variant:
   close='anemone' in a.variant
   travel(o,[
    (0,I(-1.89,-1.944,1.263),I(-.457,.032,1.402),10.844,68),
    (14/119,I(-1.834,-1.849,1.254),I(-.387,.023,1.357),8.619,67),
    (33/119,I(-1.708,-1.701,1.212),I(-.123,-.051,1.18),I(-.032,-.14,1.225),64),
    (50/119,I(-1.544,-1.582,1.178),I(-.013,-.084,1.167),I(.044,-.096,1.225),66),
    (58/119,I(-1.453,-1.529,1.157),I(-.015,-.102,1.151),I(.071,-.066,1.225),65),
    (71/119,I(-1.278,-1.424,1.114),I(-.16,-.201,.958),I(-.145,-.139,.961),63),
    (86/119,I(-1.113,-1.341,1.068),I(-.23,-.28,.751) if close else I(-.299,-.263,.787),1.276 if close else I(-.318,-.322,.699),68 if close else 66),
    (1,I(-1.042,-1.197,.991),I(-.235,-.309,.731) if close else I(-.312,-.29,.751),1.108 if close else I(-.315,-.327,.722),82 if close else 72)])
   if close:
    key(o.data.dof,'focus_distance',99,1.168)
    for f,stop in [(1,3.753),(64,3.753),(86,5.2),(120,5.6)]:
     key(o.data.dof,'aperture_fstop',f,stop)
   return
  travel(o,[(0,I(-1.89,-1.944,1.263),I(-.457,.032,1.402),10.844,68),(.161,I(-1.796,-1.802,1.243),I(-.353,.012,1.322),9.296,63),(.39,I(-1.577,-1.621,1.178),I(-.201,-.064,1.161),I(-.048,-.06,1.211),62),(.565,I(-1.293,-1.474,1.132),I(-.268,-.162,.933),I(-.076,-.05,1.227),61),(.704,I(-1.118,-1.344,1.071),I(-.299,-.263,.786),I(-.318,-.322,.701),65),(1,I(-1.042,-1.197,.991),I(-.312,-.29,.751),I(-.315,-.327,.723),72)])
