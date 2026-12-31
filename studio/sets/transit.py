"""Air traffic • the hulls are deliberately asymmetrical in elevation to read in silhouette."""
from lib.air import *
def hull(g,rings,ma,n=14):
 rows=[]
 for x,y,z,w,h in rings:
  rows.append([(x,y+w*cos(j*tau/n),z+h*sin(j*tau/n)) for j in range(n)])
 g.rows(rows,ma,cap=True,sm=True)
def ships(air,hero=False):
 def finish(m):
  if air:return air.apply(m)
  return m
 cream=finish(mat("Shuttle / ceramic", "#c1b397",.28,.47))
 steel=finish(mat("Shuttle / plating","#777475",.27,.71))
 brown=finish(mat("Shuttle / vermilion","#af5d39",.33,.27))
 dark=finish(mat("Shuttle / drive","#272634",.34,.61))
 gold=finish(mat("Shuttle / ochre","#d2a369",.31,.68))
 gun=finish(mat("Shuttle / gunmetal","#535059",.24,.77))
 nav=finish(emit("Shuttle / ion blue","#70dbff",18.8))
 pale=finish(emit("Shuttle / whites","#ffdaa5",20.7))
 red=finish(emit("Shuttle / port","#fe452b",21))
 low=finish(emit("Shuttle / cabin","#ffb25c",3.73))
 parts=[cream,steel,brown,dark,gold,gun,nav,pale,red,low]
 veh=[]
 for i in range(5):
  co=collection("Transport   /   "+['Skimmer','Sleeper','Open bow','Courier','Tender'][i],False);veh.append(co)
  g=Batch("Hull • "+str(i),co)
  alloy=[steel,cream,brown,gold,gun][i];trim=[gold,gun,cream,steel,brown][i]
  if i==0:
   hull(g,[(-6,0,.3,1.45,.78),(-2,0,.33,2.25,1.02),(1,0,.05,1.94,1.01),(5,0,0,1.33,.76),(6.4,0,0,1,.38)],alloy,10)
   hull(g,[(-3,0,1.1,1.38,.2),(.73,0,1.15,1.7,.82),(3,0,.61,1,.2)],dark,9)
  elif i==1:
   g.block((-3,0,1.73),(16.6,3.63,1.75),trim)
   hull(g,[(-12,0,.2,2.13,1.12),(-9,0,0,3.6,1.86),(6,0,0,3.81,2.16),(11,0,.45,2.28,1.34),(13,0,.5,1.75,.44)],alloy,12)
   for n in range(6):g.block((-8+n*2.1,0,1.42),(1.57,6,1.15),gun)
   g.block((8,0,1.61),(3.88,4.67,1.14),dark)
  elif i==2:
   hull(g,[(-4,0,0,1.42,.7),(-1,0,0,2.3,1.14),(1,0,0,1.84,.93),(2.1,0,0,1.24,.81)],alloy,8)
   for k in [-1,1]:
    g.beam((1,k*1.5,0),(5.47,k*1.91,.15),.68,1.12,trim)
    g.block((5.36,k*1.86,.15),(.41,.62,.64),pale)
  elif i==3:
   hull(g,[(-7,0,.16,2.73,1.44),(-1,0,.36,2.89,1.53),(4,0,.31,2.51,1.09),(9.4,0,.86,.95,.31)],alloy,9)
   g.beam((-6,0,.7),(-8,0,3.5),.84,1.68,trim)
   g.block((2.1,0,1.3),(4.5,2.83,1.36),dark)
  else:
   hull(g,[(-10,0,.3,3.2,1.69),(-3,0,0,4.8,1.86),(7,0,0,3,1.39),(11,0,0,1.66,1.31)],alloy,12)
   g.block((-4,0,1.4),(8.42,5.4,2.29),trim)
   g.cyl((4.15,0,1.37),1.8,1.37,gun,9)
  for si in [-1,1]:
   j=[-4.4,-7.7,-3,-6,-7][i]
   y=si*[2.04,3.53,1.77,3.6,4.7][i];r=[.63,1.16,.51,1.,1.22][i]
   g.rod((j-r*2,y,0),(j+4.61*r,y,0),r,trim,9,r*.85)
   g.rod((j-r*2.2,y,0),(j-r*1.9,y,0),r*.93,nav if i%2==0 else red,8)
   g.block((j+1,y,.6*r),(1,.76,.57),red if si==1 else pale)
   if i==1:
    for k0 in range(7):g.block((-8+k0*2.32,si*3.65,.3),(1.06,.36,.75),low)
   if i!=2:g.block((-j*.88,y*.66,.04),(.84,.76,.58),pale)
  g.finish()
 if hero:
  veh.append(cutter(parts))
  if 'shipwright' in sc().get('Variant','').split('+'):
   from sets.airframe import fairings
   fairings(veh[-1],parts,air)
   if 'nozzles' in sc().get('Variant','').split('+'):
    from sets.airframe import propulsion
    propulsion(veh[-1],parts,air)
 return veh
def cutter(parts):
 cream,steel,rust,black,gold,gun,blue,light,red,amber=parts
 co=collection("Transport   /   Messenger • port authority",False)
 g=Batch('Tapered double chine',co,bv=.048)
 hull(g,[(-18,0,.22,3.3,1.5),(-15,0,.4,5.5,3.31),(-10,0,.17,6.3,3.67),(-1,0,.1,5.36,3.08),(8,0,.3,4.21,2.63),(14,0,.66,2.85,1.89),(18,0,1.,1.57,1.4),(20,0,1.1,.55,.69)],[black,cream,rust,cream,cream,gun,gold],28)
 hull(g,[(-9,0,2,3.3,.56),(-3,0,2.91,3.84,1.81),(5,0,2.97,3.1,1.62),(8,0,2.43,1.63,.73)],gun,18)
 for x in [-9,-4,-1,3,5]:
  with g.xf((x,0,2.65),(0,pi/2,0)):
   g.lathe((0,0,0),[(2.02,-.067,3.95),(2.02,.067,3.95)],steel,36,False)
 for s in [-1,1]:
  g.extrude([(-21,s*11),(-17,s*12),(5,s*3),(9,s*1),(-12,s*1)],-.37,1,gun,'XY')
  g.extrude([(-14,s*9),(-3,s*5),(4,s*3),(6,s*2),(-12,s*5)],.62,.44,cream,'XY')
  g.extrude([(-20,.2),(-24,6.31),(-21.7,6.31),(-11,1.13),(-8,.14)],s*7,.49,cream,'XZ')
  with g.xf((-13,8.4*s,.82),(0,pi/2,0)):
   g.lathe((0,0,0),[(1.3,-9),(1.51,-8.7),(1.57,-8.1),(1.33,-7),(2.11,-6.4),(2.2,-4.4),(2.01,-3.86),(1.98,1.13),(1.81,3.4),(1.4,6.8),(1.1,7.33)],[gun,gold,gun,black,steel,rust,cream,rust,cream,gun],36)
   for i in range(3):g.band((0,0,-8.92),.16+.29*i,.38+.29*i,.42,blue,28)
   for i in range(12):
    with g.xf(r=i*tau/12):g.block((0,2.16,-2.2),(.15,.4,4.2),steel)
  for i in range(5):g.block((-12+1.68*i,s*(6.3-.13*i),1.1),(1.03,.16,.79),amber)
  g.block((-16,10.88*s,1.08),(.8,.51,.61),red if s==1 else light)
  g.beam((-12,6*s,1.7),(14,2.63*s,1.94),.29,.53,gold)
 g.finish()
 return co
def flight(co,veh,name,start,end,scale=1,bank=0,frame=(0,1)):
 diff=V(end)-V(start);heading=atan2(diff.y,diff.x)
 o=instance(veh,name,start,co,r=(rad(bank),-atan2(diff.z,hypot(diff.x,diff.y)),heading),s=scale)
 key(o,'location',framepct(frame[0]),start);key(o,'location',framepct(frame[1]),end);linear_keys(o)
 return o
def highway(air,shot):
 co=collection("74  /  Night mail, local and transplanetary")
 veh=ships(air,True);rng=random.Random(781 if shot!=22 else 271)
 u=rng.uniform;c=rng.choice
 def E(x,d,z):return (.891*x+.454*d,.454*x-.891*d,z)
 dur=sc().frame_end/24
 # x extent, depth, absolute height, spacing, signed speed, rise per 1000
 lanes=[(2300,-530,538,65,97,-.028),(2650,-1870,658,109,-138,.103),(2700,-3520,441,103,143,.023),(1620,1340,358,99,-119,-.021),(1610,1550,326,159,88,-.023),(1250,2550,163,94,-86,.028),(2220,770,182,120,95,.021)]
 for i,(w,d,z,stepx,v,k) in enumerate(lanes):
  x=-w-540
  while x<w+540:
   depth=d+u(-13,13);z0=z+u(-4,4)
   if not(i==0 and abs(x)<350) and rng.random()<.88:
    size=rng.triangular(.52,1.43,.88)
    t0=x-v*dur/2;tf=x+v*dur/2
    flight(co,c(veh[:5]),'L%02d'%i,E(t0,depth,z0+t0*k),E(tf,depth,z0+tf*k),size)
   x+=stepx*rng.uniform(.46,1.66)
 # Diagonal express lane. Camera close enough to hear only one.
 for j in range(17):
  def loc(t):return E(1302-1582*t,-682+2830*t,646-464*t)
  t=j*.09-.5
  flight(co,c(veh[:5]),'Inbound • Dock Six',loc(t),loc(t+.32),u(.64,1.14))
 soaring='wingbeat' in sc().get('Variant','').split('+')
 if soaring:
  from sets.fleet import pilot
  # A turn across the avenue, risers vertical. At blue hour it
  # has returned on the further lane going the other way.
  returning=pilot(air)
  if shot==1:
   o=flight(co,returning,'First messenger',E(-438,5060,431),E(1010,5060,287),1.,-27.)
   key(o,'rotation_euler',1,o.rotation_euler);o.rotation_euler.x=rad(-8.4);key(o,'rotation_euler',59,o.rotation_euler)
  else:
   o=flight(co,returning,'The last courier',E(745,4313,403),E(-1053,4250,375),1.,-13)
   if 'afterhours' in sc().get('Variant','').split('+'):
    # Reflections of long skytrain windows. The banks remain in the
    # city frame, catching different parts of the wing as she turns.
    from lib.masonry import panel
    rows=[(218.,-7.,103.,-35.,224.,22.,49881,'#feb377'),(-55.,22.,92.,55.,257.,30.,89664,'#99c3ff'),(-302.,-4.,98.,-29.,158.,16.,34196,'#ef9366')]
    if 'glassline' in sc().get('Variant','').split('+'):
     rows=[(232.,-6.,103.,-35.,229.,21.,35310,'#ffd5b3'),(-55.,22.,92.,55.,257.,31.,69522,'#b0d3ff'),(-302.,-4.,98.,-29.,189.,17.,27144,'#ffbb90')]
    for x,dx,d,z,w,h,p,c in rows:
     at=4313.+(x-745.)*63./1798.
     alt=403.+(x-745.)*28./1798.
     l=panel(co,'Reflected stations • express',E(x+dx,at+d,alt+z),E(x,at,alt),w,h,p,c,118.)
     l.data.use_custom_distance=True;l.data.cutoff_distance=318.
     l.visible_glossy=False
   key(o,'rotation_euler',20,o.rotation_euler);o.rotation_euler.x=rad(-30);key(o,'rotation_euler',142,o.rotation_euler)
 elif shot==1:
  o=flight(co,veh[-1],'First messenger',E(-438,5060,431),E(1010,5060,287),.93,-5)
  key(o,'rotation_euler',1,o.rotation_euler);o.rotation_euler.x=rad(-12);key(o,'rotation_euler',40,o.rotation_euler)
 else:flight(co,veh[-1],'The last courier',E(745,4313,403),E(-1053,4250,375),.64,3)
 return co
def towerlanes(air,origin,az,shot,ranges=None):
 co=collection("76 / Aerolanes, seen through glass");veh=ships(air,True)
 rng=random.Random(299);u=rng.uniform;c=rng.choice;az=rad(az)
 def loc(x,d,z):
  return tuple(V(origin)+V((sin(az)*d+cos(az)*x,cos(az)*d-sin(az)*x,z)))
 # Each family of shots shares one clock. Zero is the cut into the
 # portrait, the council wide, or the lovers' insert. The last frame
 # precedes the next cut by 1/24 s, including during a reverse.
 # About five metres elapse off-screen between the companions and
 # the reception desk. Advance the aerolanes by the same 91 frames.
 approach=-10.-(91./24 if 'longway' in sc().get('Variant','').split('+') else 0.)
 origin_time={10:-6,11:0,12:5,13:10,23:-5-sc().frame_end/24,15:-5,16:0,17:6,18:13,
              26:approach,19:-5,20:0,21:7}.get(shot,0.)
 dur=(sc().frame_end-1)/24
 span={10:(-6,16),11:(-6,16),12:(-6,16),13:(-6,16),
       23:(-5-sc().frame_end/24,18),15:(-5,18),16:(-5,18),17:(-5,18),18:(-5,18),
       26:(approach,11),19:(-5,11),20:(-5,11),21:(-5,11)}.get(shot,(0.,dur))
 for i,(di,z,spacing,v,k) in enumerate(ranges or [(430,-64,114,66,.08),(1070,-32,136,-113,-.03),(1850,25,95,118,.04),(2250,67,106,-103,-.064),(3030,-120,126,91,-.035)]):
  x=-di*1.1-590
  while x<di*1.1+590:
   D=di+u(-10,10);H=z+u(-3,3);vx=v*u(.91,1.11)
   if rng.random()<.83:
    vehicle=c(veh[:5]);scale=u(.63,1.22)
    # Lanes run at different speeds but preserve headway on a given lane.
    # Make space for traffic approaching the edges during a long shot.
    anchor=x+(vx-v)*1.65
    extent=di*1.10+174.
    for turn in (-1,0,1):
     base=anchor+turn*(2*(di*1.1+590)+spacing)
     if turn:
      if min(base+v*t for t in span)>extent or max(base+v*t for t in span)<-extent:continue
     x0=base+v*origin_time;x1=x0+dur*v
     flight(co,vehicle,'Air transit',loc(x0,D,H+x0*k),loc(x1,D,H+x1*k),scale)
   x+=u(.78,1.41)*spacing
 return co,veh,loc
