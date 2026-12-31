from lib.finish import *
from sets.skyline import *
from sets.temple import Temple
from sets.transit import *
def mark(a,feature):return feature in a.variant.split('+')
def views(a):
 close=a.shot=='S02';late=a.shot=='S22'
 co=collection("00 • Cinematography")
 theta=rad(27)
 def E(d,h,u=0):
  return (d*sin(theta)+u*cos(theta),-d*cos(theta)+u*sin(theta),h)
 if not close:
  # Lens shifts keep verticals vertical
  o=cam("I   /   the high road",E(5600,485),E(0,485),67,co,sx=-.073,sy=-.068,clip=(3,60000))
  if late:
   travel(o,[(0,E(5550,456,-85),E(0,456,-32)),(.6,E(5660,480,-15),E(0,480,-12)),(1,E(5680,487,5),E(0,487,-8))])
  else:travel(o,[(0,E(5910,441,-218),E(0,441,-119)),(.72,E(5660,473,-51),E(0,473,-12)),(1,E(5610,473,-6),E(0,473,0))])
 else:
  o=cam("II   /   sunlit eaves",(359,-398,472),(-20,-250,424),44,co,clip=(.4,60000))
  if not mark(a,'roam'):
   travel(o,[(0,(-714,437,581),(-305,20,330)),(.53,(-646,433,605),(-213,-9,390)),(1,(-576,408,608),(-132,-41,428))],linear=True)
  else:
   travel(o,[(0,(-517,451,553),(-65,-86,375)),(.49,(-481,525,572),(-6,-85,405)),(1,(-401,606,583),(49,-56,421))],linear=True)
 active=o
 cam('Check   /   NW',(-1240,2350,975),(0,0,378),46,co,clip=(1,60000))
 cam('Check   /   causeway',(146,-880,114),(0,-14,340),25,co,clip=(.2,60000))
 cam('Check   /   crown',(392,-338,683),(40,26,566),38,co,clip=(.2,60000))
 cam('Check   /   facade',(272,-522,230),(211,-404,225),52,co,clip=(.1,60000))
 cam('Check   /   council lantern',(207,-202,650),(142,-147,635),53,co,clip=(.3,62000))
 cam('Check   /   parapet',(240,-415,429),(50,-331,418),49,co,clip=(.3,62000))
 cam('Check   /   lintel',(8,-617,145),(-4,-543,123),35,co,clip=(.3,62000))
 cam('NW1',(-730,1060,645),(0,12,518),53,co,clip=(.3,62000))
 cam('NW2',(-498,681,503),(-76,190,416),52,co,clip=(.3,62000))
 cam('NW3',(-623,485,651),(-185,27,393),44,co,clip=(.3,62000))
 cam('NW4',(-201,341,572),(10,-9,549),44,co,clip=(.3,62000))
 cam('NW5',(-216,312,699),(-61,27,571),56,co,clip=(.3,62000))
 cam('NW6',(-453,-232,585),(17,15,499),47,co,clip=(.3,62000))
 cam('NW7',(-493,746,550),(-158,108,393),57,co,clip=(.3,62000))
 cam('NW8',(-510,492,573),(0,-89,408),50,co,clip=(.3,62000))
 cam('NW9',(-634,402,544),(-135,-310,451),58,co,clip=(.3,62000))
 cam('NW10',(-684,617,607),(-246,8,359),52,co,clip=(.3,62000))
 if mark(a,'links'):
  cam('Study / Northwest colonnade',(-1560,3094,1397),(0,0,308),48,co,clip=(.3,62000))
  cam('Study / Stone overlap',(-270,533,223),(-204,414,221),59,co,clip=(.1,62000))
  cam('Study / Council lantern',(106,-98,658.1),(147,-147,644.7),56,co,clip=(.1,62000))
  cam('Study / Curved sill',(129.189,-127.512,648.72),(147,-147,648.267),58,co,clip=(.1,62000))
  cam('Study / West ebb',(-459,225,514),(-239,132,403),65,co,clip=(.1,62000))
  cam('Study / Training roof',(-156,64,490),(-89,0,451.48),53,co,clip=(.1,62000))
  cam('Study / Ninth stair',(-177.35,222.6,457.28),(-154.,184.,446.),59,co,clip=(.06,62000))
  cam('Study / Western leaf',(-184.6,210.,446.23),(-154.82,184.21,446.26),67,co,clip=(.06,62000))
  cam('Study / Ring walk',(-189.185,197.,474.),(-146.,147.,461.),43,co,clip=(.06,62000))
  cam('Study / South aisle',(-10.37,-94.53,455.),(6.18,-59.,446.61),51,co,clip=(.06,62000))
  if mark(a,'summit'):
   cam('Study / Aerie',(-322.82,287.13,459.54),(-268.84,258.65,447.477),51.68,co,clip=(.04,62000))
  if mark(a,'pilgrimage'):cam('Study / Lintel',(.16 if mark(a,'summit') else 2.28,638.3,113.68),(0,568,114.277),38.7,co,clip=(.1,62000))
  else:cam('Study / Lintel',(4.2 if mark(a,'cloister') else 12,640,122),(0,567,116),40,co,clip=(.1,62000))
  if mark(a,'nave'):
   if mark(a,'pilgrimage'):cam('Study / North axis',(0.,600.,108.8),(0,553,110.06),51,co,clip=(.07,62000))
   else:cam('Study / North axis',(2.34,606.381,110.731),(0,558.1,111.29),64,co,clip=(.07,62000))
   cam('Study / Behind the bronze',(.621,572.031,104.48),(-.54,524.602,111.65),27.7,co,clip=(.048,62000))
 sc().camera=active
 sc().cycles.max_bounces=4;sc().cycles.diffuse_bounces=1;sc().cycles.glossy_bounces=2;sc().cycles.sample_clamp_indirect=3
 sky=next((s for s in SKIES if mark(a,s)),'blue' if late else 'saffron' if not close else 'copper')
 if late:
  world(sky,-35,6,.092,.285,ambient=('#5a80c5',.26),drama=.82,scale=2)
  light('Afterglow',sunvec(-46,7)*5000,'SUN',.44,'#ed908a',co,(0,0,0),7)
 else:
  world(sky,-35.6,1.92,.251 if close else .201,.82,ambient=('#90a9ce',.47),drama=.88,scale=1.82)
  light('Crown light',sunvec(-35.6,3.7)*5000,'SUN',3.45 if close else 5.15,'#ffc28e' if close else '#ffaf68',co,(0,0,0),.78)
def mass(a):
 co=collection('01 • Foundation')
 ash=mat('limestone','#b7a590',.4)
 g=Batch("Spires",co)
 for x,y in [(-147,-147),(147,-147),(-147,147),(147,147)]:
  g.lathe((x,y,436),[(20,0),(15,189),(13,206),(7,219),(2,223)],ash,40)
 g.lathe((0,0,436),[(32,0),(20,319),(39,326),(39,350),(15,351),(8,374),(2,379)],ash,40)
 g.finish()
def build(a):
 if mark(a,'vestry'):
  from sets.lantern import build as interlude
  return interlude(a)
 views(a)
 late=a.shot=='S22'
 air=Air(state='blue' if late else 'gold',near=(240 if a.shot=='S02' else 2820),density=.000177 if late else (.000488 if a.shot=="S02" else .000294),amp=.96 if late else .74)

 if a.shot=='S02' and mark(a,'links'):
  air.rim=True
  air.schemes['gold'][0]=(.156,.129,.127)
 if mark(a,'strata') or mark(a,'drift'):
  air.strata=.525 if mark(a,'drift') else 1.
 if mark(a,'veil'):
  air.strata=1.524
  if not late:air.schemes['gold']=[(.138,.123,.195),(.297,.148,.11),(.784,.31,.113),(1.41,.676,.317),(3.06,1.77,.69)]
  else:air.schemes['blue']=[(.024,.037,.109),(.068,.086,.184),(.136,.135,.211),(.184,.127,.198),(.203,.127,.151)]
 if mark(a,'stillair'):
  air.strata=1.184
  if late:air.density=.000208
 if mark(a,'mute'):
  air.city_r=.16
 if mark(a,'arch') or mark(a,'cirri') or mark(a,'bank'):
  from lib.horizon import weather
  weather(sc().world,-35. if late else -35.6,6. if late else 1.92,late,.52 if mark(a,'cirri') else 1.,bank=mark(a,'bank'))
 if mark(a,'loess') or mark(a,'shafts'):
  from lib.horizon import overcast
  air.loess=1 if mark(a,'loess') else 2
  overcast(sc().world,-35. if late else -35.6,6. if late else 1.92,late,air.loess)
 air.meridian=mark(a,'meridian')
 if mark(a,'fen') or mark(a,'rivulet'):
  air.tide=.634 if mark(a,'rivulet') else 1.078
 if mark(a,'incense'):air.tide=.851
 if mark(a,'storm') or mark(a,'lined'):
  from sets.meridian import wind
  wind(sc().world,late,.617 if mark(a,'lined') else .947)
 air.districts=mark(a,'districts')
 air.mistin=1.47 if mark(a,'wisps') else 1. if mark(a,'luminous') else .63 if mark(a,'mistin') else 0.
 T=Temple(air,a.shot=='S02',late)
 T.integrated=mark(a,"links")
 T.watch=mark(a,"watch")
 T.through=T.integrated and mark(a,'nave')
 T.vents=mark(a,'vents')
 if mark(a,'rainfall'):
  from sets.coping import exposure
  exposure(T,a)
 T.foundation();T.mass();T.gate();T.spires();T.roof();T.moorings()
 if T.integrated:
  from sets.precinct import extensions
  extensions(T,a)
 if T.watch:
  from sets.filigree import watches,council,entrance_returns
  watches(T);entrance_returns(T)
  council(T,a)
 if late and (mark(a,"fiery") or mark(a,"vesper") or mark(a,"trace")):
  from sets.evening import bell
  bell(T,a)
 if T.vents:
  from sets.coping import make
  make(T,a)
  if mark(a,'culvert'):
   from sets.coping import waterspouts
   waterspouts(T)
 elements=city(air,full=a.shot!='S02')
 if any(mark(a,t) for t in ('needle','drum','joint')):
  from sets.boulevard import flank
  flank(air,*elements,a.variant.split('+'))
 if air.meridian:
  from sets.meridian import banks
  banks(air,*elements,a.variant.split('+'))
  if mark(a,'junction'):
   from sets.meridian import standardize
   standardize(T)
  if mark(a,'waterworks'):
   from sets.meridian import runoff
   runoff(air,*elements)
 if a.shot!='S02':highway(air,int(a.shot[1:]))
 else:
  co,veh,loc=towerlanes(air,(0,0,473),149,2,[(1010,-53,108,89,.03),(1730,41,190,-135,.064),(2470,116,108,161,-.056)])
  if mark(a,'wingbeat'):
   from sets.fleet import pilot
   o=flight(co,pilot(air),'Outbound',(-520,237,461),(-93,-535,488),1.,-24.)
   key(o,'rotation_euler',1,o.rotation_euler);o.rotation_euler.x=rad(-3.8);key(o,'rotation_euler',64,o.rotation_euler)
  else:flight(co,veh[-1],'Outbound',(-520,237,461),(-93,-535,488),1.04,6)

 if T.through:
  from sets.nave import through
  through(T,a)
