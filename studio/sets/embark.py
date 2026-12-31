"""Hearth, Nu shuttle • a shelter of warm light behind the astromechs.
Detail set built in shuttle coordinates. Landing shoe at Z0, left means port.
"""
from sets.fleet import *
from lib.ornament import inscription
from lib.masonry import panel

def lift(keys):
 # The first move follows the traffic lane, then cedes to the lead droid.
 move=[
  (0.,(.17,-15.16,1.461),(-5.668,8.372,5.388),(-6.716,6.561,3.47),28.71),
  (.089,(-.58,-13.469,1.307),(-5.454,7.565,4.949),(-6.314,6.401,3.27),28.34),
  (.173,(-1.299,-11.169,1.077),(-4.624,6.575,3.814),(-6.07,6.258,2.754),28.73),
  (.256,(-1.59,-8.381,.913),(-3.108,4.246,2.586),(-4.571,4.216,1.653),30.66),
  (.338,(-1.344,-6.112,.833),(-1.496,1.832,1.469),(-1.168,.271,.792),34.381),
  (.412,(-.762,-4.917,.896),(-.391,.747,1.02),(-.497,.361,.923),37.493),
  *keys[4:]]
 mode=sc().get('Variant','').split('+')
 if 'shore' in mode or 'rill' in mode:
  port='shore' in mode
  for i,w in enumerate((1.,.872,.589,.316,.085)):
   t,p,a,b,l=move[i]
   p=(p[0]+(-1.48 if port else 2.38)*w,p[1]-.393*w,p[2]+(.232 if port else -.284)*w)
   a=(a[0]+(.489 if port else -.148)*w,a[1],a[2]+.141*w)
   move[i]=(t,p,a,b,l-(1.899 if port else 1.641)*w)
 if 'outpost' in mode:
  low='cinder' in mode
  for i,w in enumerate((1.,.861,.622,.344,.087)):
   t,p,a,b,l=move[i]
   p=(p[0]+(-.36 if low else .911)*w,p[1]-(1.748 if low else 1.114)*w,p[2]+(-.277 if low else .244)*w)
   a=(a[0]+.253*w,a[1],a[2]+.14*w)
   move[i]=(t,p,a,b,l-(.811 if low else 1.111)*w)
 return move
def survey(co):
 def view(n,p,a,h):
  def to(q):return V(ANCHOR)+rot(BEARING)@V(q)
  o=db.objects['Apron • '+n]
  o.location=to(p);o.rotation_euler=look(o.location,to(a)).to_euler()
  o.data.lens=h;o.data.dof.use_dof=False
 view('receiving',(-20.,-30.6,7.33),(0.,-.491,5.967),31.867)
 view('step and latch',(-3.41,-15.296,2.793),(0.,-9.138,2.429),48.)
 view('painted trim',(-6.24,-12.824,8.41),(.0,-7.791,5.7),58.742)
 view('courier',(18.183,-26.788,8.246),(0.,-.451,6.0),29.21)
 if opt('drydock'):
  quay=((17.677,33.811,4.611),(4.231,5.571,6.358),25.88)
  edge=((-14.838,34.996,2.997),(1.922,5.058,7.696),27.257)
  if opt('ashfall'):edge=((-14.838,34.996,2.997),(2.969,5.281,7.631),27.257)
  view('stern',*(edge if opt('detailwing') else quay))
  view('aft',(11.32,33.67,2.297),(4.128,5.255,7.289),25.862)
 else:
  view('stern',(16.97,31.54,5.74),(0.,4.06,5.737),29.316)
 view('snout',(-8.611,-16.07,3.548),(0.,-7.595,3.626),47.624)
 if opt('capstan'):view('engine',(-9.54,15.42,5.311),(-4.047,8.69,4.588),43.347)
 elif opt('ashfall'):view('engine',(-9.54,15.42,5.311),(-3.429,8.69,4.577),44.641)
 else:view('engine',(-9.54,15.42,5.311),(-3.807,8.69,4.684),49.9)
 view('fan',(-1.85,-6.,2.06),(0,-9.91,1.933),35.0)
 if not opt('drydock'):view('aft',(-7.19,23.84,4.46),(.0,5.904,4.563),30.8)
 view('fairlead',(-16,-18.1,1.48),(-3.,-4.39,4.701),35.51)
 view('over the jetway',(-12.608,-20.22,11.31),(-.245,-5.6,3.667),39.)
def boxpath(w,z0,z1,top=.0,a=.136):
 return [(-w+a,z0),(w-a,z0),(w,z0+a),(w-top,z1-a),(w-top-a,z1),(-w+top+a,z1),(-w+top,z1-a),(-w,z0+a)]
def ribpath(w,h,c):
 return [(-w+c,-h),(w-c,-h),(w,-h+c),(w,h-c),(w-c,h),(-w+c,h),(-w,h-c),(-w,-h+c)]
def lampat(h,x,y,z,p,span=.242,shallow=False):
 with h.xf((x,y,z)):
  h.rounded((0.,0.,0.),(span+.051,.061,.088),.024,p.dark,'XZ')
  h.rounded((0.,-.033,0.),(span+.016,.02,.065),.022,p.steel,'XZ')
  h.rounded((0.,-.047,0.),(span,.012,.042),.014,p.wall if shallow else p.lantern,'XZ')
  for s in (-1,1):h.block((s*(span*.5-.021),-.053,0.),(.009,.007,.053),p.black)
def interlock(co,p):
 # A local pair of tactile controls, bolted kickplates and night lane.
 # Never narrow the already clear rectangle between the two handrails.
 g=Batch('Hearth • 104 | Access and emergency release',co,bv=.0024)
 d=Batch('Hearth • 105 | Anti-slip trims and check paint',co,bv=.00068)
 v=Batch('Hearth • 106 | Seat for the seals',co,bv=.0041)
 for side in (-1,1):
  # Relief in the doors. Polished edge on the side most often touched.
  x=side*.072
  g.block((x,-4.109,2.86),(.019,.044,1.774),p.graphite)
  g.block((side*.093,-4.112,2.647),(.012,.03,1.251),p.alloy)
  for i in (-1,1):
   g.block((side*.129,-4.124,2.65+i*.167),(.118,.055,.074),p.grey)
   g.rod((side*.144,-4.129,2.65+i*.167),(side*.144,-4.201,2.65+i*.167),.023,p.brass,16)
  g.rod((side*.144,-4.201,2.473),(side*.144,-4.201,2.827),.025,p.steel,20)
  for i in range(6):
   z=2.569+.027*i
   d.rod((side*.144,-4.201,z),(side*.144,-4.201,z+.009),.026,p.rubber,18)
  for j in [-1,1]:
   g.rod((side*.643,-4.127,3.298+.271*j),(side*.643,-4.14,3.298+.271*j),.012,p.alloy,12)
   d.block((.444*side,-4.14,3.669+j*.004),(.459,.009,.005),p.ochre)
  g.rounded((side*.452,-4.114,2.15),(.521,.042,.344),.064,p.graphite,'XZ')
  for i in range(6):
   g.block((side*.452,-4.136,2.047+i*.039),(.424,.017,.015),p.grey)
  g.rounded((side*.442,-4.118,2.803),(.361,.028,.103),.025,p.sienna,'XZ')
  inscription(d,(side*.442,-4.137,2.803),.304,.052,.004,p.ochre,226,6)
  # Right-handed annunciator and recessed access card reader. The angular
  # grille pattern leaves one quiet surface between successive housings.
  for j in range(5):
   with g.xf((side*.855,-8.9+j*1.11,3.),-side*pi/2),d.xf((side*.855,-8.9+j*1.11,3.),-side*pi/2):
    # Local -Y faces the observer in each case.
    for side0 in (-1,1):
     for z0 in (-.22,.566):
      g.rod((.367*side0,.019,z0),(.367*side0,-.008,z0),.016,p.steel,14)
      d.block((.367*side0,-.009,z0),(.021,.004,.004),p.dark)
     g.block((.283*side0,-.014,.166),(.021,.036,.304),p.steel)
     for i in (0,1,2):
      d.block((.284*side0,-.035,.062+.103*i),(.018,.009,.061),p.black)
    g.rounded((0.,.006,-.226),(.428,.038,.115),.021,p.black,'XZ')
    d.block((.091,-.015,-.219),(.135,.011,.062),p.sienna if j==0 else p.steel)
    inscription(d,(.091,-.026,-.219),.113,.036,.003,p.ivory,730+2*j+side,4)
    for i in range(5):
     x0=-.167+.031*i
     g.rod((x0,-.014,-.218),(x0,-.024,-.218),.011,p.graphite,12)
     d.rod((x0,-.026,-.218),(x0,-.03,-.218),.0073,p.blue if i==j else p.glow if (i+side)%2 else p.black,11)
    if j in (0,4):
     g.rounded((.0,-.028,.604),(.359,.046,.137),.029,p.red,'XZ')
     inscription(d,(-.043,-.056,.602),.211,.058,.006,p.ivory,916,5)
     g.rod((.115,-.056,.602),(.115,-.067,.602),.033,p.black,18)
     d.rod((.115,-.067,.602),(.115,-.073,.602),.022,p.ruby if j==4 else p.lantern,18)
    # Resilient threshold protection.
    g.rounded((.0,-.009,-.996),(.727,.039,.212),.026,p.graphite,'XZ')
    for i in range(12):d.block(((i-5.5)*.052,-.031,-.996),(.014,.009,.142),p.grey)
    for i in range(3):d.block((.31-.05*i,-.035,-.553),(.021,.008,.062),p.ochre,(0.,.318,0.))
   y=-8.9+j*1.11
   for x in (.527,.612,.705):
    v.rod((x*side,y-.548,4.011),(x*side,y+.559,4.011),.028,p.graphite,14)
    g.rod((x*side,y-.392,4.011),(x*side,y-.338,4.011),.031,p.brass,17)
   v.rounded((.53*side,y,3.978),(.089,.677,.039),.031,p.black)
   for k in range(11):
    g.block((side*.53,y+(k-5)*.05,3.959),(.083,.018,.011),p.grey)
   for i in (-1,1):
    v.block((.727*side,y+i*.261,1.751),(.041,.453,.015),p.ochre)
    d.block((.695*side,y+i*.261,1.748),(.009,.383,.013),p.wall if j%2==0 else p.grey)
 for e in (v,g,d):e.finish()

def hold(co,p):
 # A recessed five-bay vestibule, two sliding pressure leaves and an inner lobby.
 interlock(co,p)
 frame=Batch('Hearth • 101 | Pressure casing',co,bv=.011,seg=3)
 a=Batch('Hearth • 102 | Nested ribs',co,bv=.005)
 b0=Batch('Hearth • 103 | Behind the bulkhead',co,bv=.0021)
 front=BRIDGE
 track=[boxpath(1.433,1.501,4.604,.196,.17),boxpath(1.333,1.536,4.512,.167,.151),boxpath(1.242,1.561,4.403,.1,.103),boxpath(1.166,1.593,4.337,.078,.09),boxpath(1.081,1.674,4.185,.007,.067),boxpath(.993,1.731,4.084,.0,.126)]
 for j,(outside,inside) in enumerate(zip(track,track[1:])):
  y=front-(.009,.056,.068,.082,.027)[j]
  frame.surround(outside,inside,y,.47,(p.graphite,p.red,p.sienna,p.fog,p.black)[j])
 # Twin hoists under the rolled lip. Emergency release and perimeter seal.
 for side in [-1.,1.]:
  sg=side
  with a.xf((side*1.202,-9.608,2.922),r=(0.,-.044*side,0.)):
   a.rounded((0,0.,0.),(.124,.091,1.969),.036,p.steel,'XZ')
   for j in (-1,0,1):
    a.rounded((0,-.05,.581*j),(.087,.024,.511),.027,p.black,'XZ')
    for k in range(7):
     a.block((0,-.071,.581*j+.057*(k-3)),(.074,.027,.023),p.grey)
   for k in (-1,1):a.rod((.0,-.069,.958*k),(.0,-.039,.958*k),.018,p.brass,9)
  with b0.xf((side*.966,-9.44,2.892)):
   b0.block((0,0.,0.),(.045,.173,2.031),p.rubber)
   for k in range(11):
    b0.block((0.,-.079,(k-5)*.181),(.045,.034,.121),p.steel)
    if k in (2,8):b0.block((0.,-.103,(k-5)*.181),(.034,.011,.065),p.ruby)
  frame.block((side*1.036,-6.59,2.951),(.075,5.826,2.432),p.grey)
  frame.block((side*.969,-6.71,3.945),(.343,5.511,.216),p.graphite,(0.,-.77*side,0.))
  for j in range(5):
   y=-8.9+1.11*j
   a.block((side*.935,y,2.808),(.094,.993,1.969),p.graphite)
   a.rounded((side*.881,y,3.191),(.044,.91,.987),.082,p.fog,'YZ')
   a.rounded((side*.85,y,3.181),(.022,.746,.652),.117,p.grey,'YZ')
   a.rounded((side*.84,y,3.168),(.026,.609,.466),.079,p.graphite,'YZ')
   for k in range(8):
    a.block((side*.813,y,3.+k*.046),(.028,.437,.021),p.black)
   a.rounded((side*.913,y,2.166),(.161,.91,.692),.047,p.steel,'YZ')
   a.rounded((side*.824,y,2.31),(.031,.626,.033),.014,p.lantern,'YZ')
   a.block((side*.924,y-.567,2.872),(.176,.122,2.241),p.steel)
   b0.rod((side*.797,y-.533,2.448),(side*.797,y-.533,3.386),.028,p.brass,14)
   for z in (2.437,3.39):b0.rod((side*.797,y-.533,z),(side*.964,y-.533,z),.034,p.steel,17)
   a.rod((.874*side,y-.485,3.952),(.874*side,y+.467,3.952),.034,p.wall,12)
   for k in (-1,1):b0.rod((.77*side,y-.514,3.872+k*.047),(.77*side,y+.585,3.872+k*.047),.023,p.black,11)
  frame.block((side*.444,-3.913,2.844),(.878,.225,2.301),p.sienna)
  a.rounded((side*.4,-4.062,2.898),(.713,.081,1.977),.087,p.red,'XZ')
  a.rounded((side*.4,-4.11,3.298),(.536,.017,.725),.074,p.black,'XZ')
  a.rounded((side*.4,-4.124,3.298),(.458,.021,.643),.048,p.glass,'XZ')
  lampat(a,side*.532,-4.132,2.503,p,.216,True)
 frame.block((0.,-6.54,4.126),(2.056,5.89,.131),p.black)
 frame.block((0.,-6.64,1.678),(2.085,5.811,.092),p.graphite)
 for j in range(11):
  y=-9.23+j*.49
  a.rounded((0.,y,1.724),(1.627,.47,.024),.041,p.black if j%2 else p.steel)
  for k in range(6):b0.block((0.,y-.18+.073*k,1.736),(1.455,.027,.009),p.graphite)
  a.block((0.,y,4.035),(1.679,.174,.083),p.steel)
  if j%2==1:a.rounded((0.,y,3.983),(.869,.153,.051),.031,p.wall)
 lampat(a,0.,-9.61,4.246,p,.761,True)
 for k in (-1,1):
  a.block((k*.818,-9.61,4.235),(.447,.024,.123),p.red)
  inscription(b0,(k*.812,-9.632,4.236),.37,.069,.0064,p.ivory,827+(k>0),6)
 for g in (frame,a,b0):g.finish()
 panel(co,'Hearth • internal daylight',(0,-7.667,3.842),(0,-8.,1.72),1.24,2.59,173,'#ffc288',121,.658)
 panel(co,'Hearth • inner lock illumination',(-.478,-5.432,3.576),(.0,-3.986,3.01),.483,1.41,54,'#bcdaff',122)
 panel(co,'Hearth • bottom stair',(.0,-9.739,4.078),(0,-12.36,.88),1.41,.39,129,'#ffdca9',112,.721)
def ramp(co,p):
 g=Batch('Hearth • 110 | Eleven stair treads',co,bv=.006,seg=2)
 d=Batch('Hearth • 112 | Grating and lips',co,bv=.00145)
 h=Batch('Hearth • 114 | Gate cylinders',co,bv=.0037)
 slope=atan2(HIGH-.023,RUN)
 L=hypot(RUN,HIGH-.023)
 # The outer skin of the hinged door lies below the tread assembly.
 for part in (g,d):
  with part.xf((0.,BRIDGE,HIGH),(slope,0.,0.)):
   if part is g:
    g.rounded((0,-L*.5,-.116),(1.979,L,.195),.079,p.graphite)
    for i in [-1,1]:
     g.rounded((i*.934,-L*.5,-.049),(.163,L,.301),.033,p.steel)
     g.rounded((i*.943,-L*.5,.115),(.126,L-.071,.056),.032,p.sienna)
   else:
    for i in [-1,1]:
     d.block((.945*i,-L*.5,.144),(.031,L-.132,.006),p.ochre)
     for j in range(19):
      d.cyl((i*.911,-.134-j*.247,.145),.011,.009,p.black,8)
    for j,n in enumerate((3,4)):
     for index in range(n):
      # Original seven ports recut in the underside of the rotating plate.
      xy=(index-(n-1)*.5)*.377,-.567-j*.287
      d.band((*xy,-.222),.068,.092,.02,p.black,28)
      d.cyl((*xy,-.228),.066,.018,p.fog,32)
 y0=BRIDGE-RUN
 for j in range(11):
  y=y0+(j+.5)*RUN/11;z=(j+1)*HIGH/11
  g.rounded((0.,y,z-.106),(1.743,RUN/11-.005,.193),.022,p.grey)
  g.rounded((0.,y,z-.008),(1.739,RUN/11-.027,.016),.018,p.steel)
  for i in (-1.,1.):
   g.block((.836*i,y,z-.009),(.046,RUN/11-.019,.023),p.ochre)
   h.rounded((.721*i,y-.205,z-.061),(.129,.014,.039),.011,p.lantern,'XZ')
   for j2 in (0,1):d.cyl((i*.89,y-.021,z-.109+j2*.093),.017,.025,p.graphite,16)
  for k in range(8):
   d.block((.0,y-.133+.039*k,z+.001),(1.425,.016,.004),p.black if k%4 else p.graphite)
  d.block((0,y-.184,z+.001),(1.67,.018,.003),p.ochre if j in (0,10) else p.alloy)
 for i in (-1,1):
  def at(t,hgt=0,x=.923):return V((x*i,y0+t*RUN,HIGH*t+hgt))
  g.block((i*.928,y0+.102,.076),(.182,.207,.148),p.rubber)
  for t in (.065,.37,.671,.946):
   h.rod(at(t,.121),at(t,.961),.026,p.steel,18)
   h.rod(at(t,.137),at(t,.43),.041,p.fog,16)
   for z in (.149,.417,.472,.858):h.cyl(at(t,z),.049,.047,p.graphite,12)
   h.rod(at(t,.13),at(t-.041,.061),.031,p.black,14)
  path=[at(.065+.038*cos(j),.81+.157*sin(j)) for j in np.linspace(pi,pi/2,8)]
  path+=[at(.946+.038*cos(j),.81+.157*sin(j)) for j in np.linspace(pi/2,0.,8)]
  h.rope(path,.0371,p.fog,16)
  h.rod(at(.091,.958),at(.9,.958),.041,p.rubber,22)
  h.rod(at(.065,.617),at(.946,.617),.017,p.steel,13)
  for t in (.232,.59,.794):
   h.rod(at(t-.016,.958),at(t+.016,.958),.043,p.ochre,23)
  pt=at(.563,-.013,1.042);top=V((i*1.431,-8.979,2.046))
  mid=pt.lerp(top,.47)
  g.rod(pt,top,.062,p.alloy,22)
  g.rod(top,mid,.096,p.steel,22)
  g.rod(mid,mid.lerp(top,.083),.119,p.black,24)
  for p0 in (pt,top):
   h.rod(p0-V((.126,0,0)),p0+V((.126,0,0)),.13,p.grey,32)
   h.rod(p0-V((.136,0,0)),p0+V((.136,0,0)),.088,p.black,32)
   h.rod(p0-V((.148,0,0)),p0+V((.148,0,0)),.056,p.alloy,8)
 for o in (g,d,h):
  part=o.finish()
  if o is g and opt('sill'):
   from sets.sole import seat
   seat(part,shoe=True)


class Hull:
 def __init__(self,surf,palette):
  self.s=surf;self.palette=palette
 def hit(self,axis,u,v,offset=.0,limit=21):
  k=abs(axis)-1
  pos=V((u,v,0.) if k==2 else (u,0.,v) if k==1 else (0.,u,v))
  vec=V((0,0,0));vec[k]=1. if axis>0 else -1.
  a,n,i,d=self.s.ray_cast(pos+limit*vec,-vec,limit*2)
  if a is not None:return a+vec*offset,self.palette[i]
  return None,None
 def follow(self,h,axis,pts,r,m,ma=None,eps=.0,n=9,df=.14,wing=False):
  line=[]
  def end():
   if len(line)>1:h.rope(line,r,m,n)
  for x,y in pts:
   q,finish=self.hit(axis,x,y,eps)
   if q is None or (ma and finish not in ma) or (wing and abs(q.x)<8.09):
    end();line=[];continue
   if line and (q-line[-1]).length>df:end();line=[]
   line.append(q)
  end()
 def grid(self,g,axis,us,vs,m,limit=.131,eps=.027):
  points=[]
  for y in vs:
   row=[]
   for x in us:
    q,k=self.hit(axis,x,y,eps)
    row.append(q)
   points.append(row)
  for i in range(1,len(vs)):
   for j in range(1,len(us)):
    area=[points[v][u] for v,u in [(i-1,j-1),(i-1,j),(i,j),(i,j-1)]]
    if not all(t is not None for t in area):continue
    if max((a-b).length for a,b in zip(area,area[1:]+area[:1]))>limit:continue
    if (axis<0)^(abs(axis)==2):area.reverse()
    g.add(area,[(0,1,2,3)],m)
def top(co,p,H):
 # Lights and spars ride on the actual curved windscreen, retaining the
 # glazing from the source hull. Recessed gasket under a second metal band.
 h=Batch('Hearth • 121 | Cockpit mullions',co)
 a=Batch('Hearth • 122 | Cockpit cheeks',co,bv=.0041)
 if opt('laminated'):
  from sets.visor import panels,chairs
  panels(co,p,opt('iceclear'));chairs(co,p)
  if opt('dormer'):
   from sets.visor import surround
   surround(co,p,H)
 for y in ([] if opt('laminated') else [-8.647,-7.891,-6.98,-6.243]):
  points=[(x,y+.13*x*x) for x in np.linspace(-.769,.839,81)]
  H.follow(h,3,points,.047,p.rubber,['glass'],.011)
  H.follow(h,3,points,.034,p.sienna,['glass'],.033)
 for s in [-1.,1.]:
  line=[(.042+s*dx,y) for y,dx in [(-8.841,.249),(-8.61,.364),(-8.242,.543),(-7.863,.641),(-7.414,.702),(-7.01,.71),(-6.544,.593),(-6.164,.399),(-5.943,.244)]]
  pts=[tuple(np.asarray(q)*(1.-t)+np.asarray(v)*t) for q,v in zip(line,line[1:]) for t in np.arange(0.,1.,.037)]
  if not opt('laminated'):
   H.follow(h,3,pts,.051,p.black,None,.0)
   H.follow(h,3,pts,.04,p.red,None,.024)
  for i in range(5):
   y=-8.512+i*.555;w=.103 if i else .214
   q,k=H.hit(3,s*1.376,y)
   if q is None:continue
   with a.xf(q,(.617 if i<2 else .376 if i<4 else .291,0.,0.)):
    a.rounded((0,0,0),(.211,w,.041),.04,p.graphite)
    a.rounded((.0,0,.026),(.143,w*.66,.021),.014,p.fog if i else p.ochre)
    for x in [-.076,.076]:a.cyl((x,0,.031),.012,.028,p.alloy,7)
  # Diagonal belt of red porcelain beneath the windscreen.
  if opt('laminated'):
   if not opt('dormer'):H.grid(h,3,np.linspace(.0,1.265*s,51),np.linspace(-9.038,-8.974,4),p.red,eps=.008)
  else:H.grid(h,3,np.linspace(.053*s,1.433*s,29),np.linspace(-9.047,-8.439,17),p.red,eps=.029)
  for x in (() if opt('dormer') else (.941,1.418)):
   H.follow(h,3,[(s*x,y) for y in np.linspace(-8.46,-5.49,68)],.009,p.graphite,['red','ivory','steel'],.012)
  # Shoulder fillets, fastenings and aft handhold above the weather strip.
  for j,(l,y) in enumerate(((1.034,-5.633),(.564,-4.732),(1.038,-3.707),(.764,-2.572))):
   with a.xf((1.602*s,y,5.056)):
    a.rounded((0.,0.,.0),(.059,l,1.083),.122,p.graphite,'YZ')
    a.rounded((s*.03,0.,.0),(.031,l-.038,1.046),.11,p.ivory if j!=1 else p.fog,'YZ')
    a.rounded((s*.051,-.041,.079),(.016,l-.18,.631),.044,p.grey if j==2 else p.bone,'YZ')
    for m in (-1,1):
     for t in (-1,1):
      a.rod((.043*s,m*(l*.5-.064),.397*t),(.058*s,m*(l*.5-.064),.397*t),.018,p.black,9)
    if j==2:
     for n in range(9):
      a.rounded((s*.069,-.04,-.158+n*.058),(.023,.639,.036),.014,p.black,'YZ')
      a.block((s*.085,-.04,-.151+n*.058),(.021,.561,.015),p.steel)
   if j==3:
    a.rod((s*1.742,y-.21,4.794),(s*1.742,y+.21,4.794),.044,p.steel,16)
    for d in (-.21,.21):a.rod((s*1.74,y+d,4.794),(s*1.565,y+d,4.794),.044,p.grey)
  # Instrument panel for the low-mounted turret. Use the stored
  # asymmetry of the source pods, not a mirror offset on the world grid.
  x=2.242 if s>0 else -2.135
  z=2.981 if s>0 else 2.914
  with a.xf((x,-7.67,z),(pi/2,0,0)):
   a.band((0,0,0.),.36,.397,.051,p.steel,36)
   a.band((0,0,.064),.267,.352,.12,p.black,36)
   for i in range(8):
    with a.xf(r=tau*i/8):a.rounded((.291,0,.123),(.061,.094,.046),.01,p.grey)
   for i in [-1,1]:
    with a.xf((0.,.128*i,0)):
     a.lathe((0.,0.,0.),[(.117,.04),(.119,.214),(.087,.231),(.083,.288),(.092,.303),(.091,.351),(.071,.364),(.064,1.324),(.087,1.353),(.084,1.509),(.061,1.535),(.05,1.541),(.048,1.427)], [p.graphite,p.black,p.alloy,p.black,p.steel,p.fog,p.black,p.black,p.grey,p.black,p.steel,p.dark],24)
     for j in range(6):a.band((0,0,.403+j*.077),.064,.091,.027,p.steel if j==5 else p.graphite,22)
     a.cyl((0.,0.,1.441),.051,.013,p.dark,24)
 # Periscope on the trailing spine.
 for j in range(6):
  pt,k=H.hit(3,.043,-5.661+j*.646)
  if pt:
   a.rounded(pt,(1.084,.5,.071),.057,p.fog if j!=3 else p.grey)
   for i in range(5):a.block((pt.x,pt.y-.14+.061*i,pt.z+.039),(.713,.031,.014),p.graphite)
 for g in (a,h):g.finish()

def bogies(co,p):
 g=Batch('Hearth • 130 | Stance',co,bv=.006)
 d=Batch('Hearth • 131 | Retaining pins',co,bv=.0024)
 for X,Y,top in [(0.103,-2.201,.94),(-3.24,4.064,1.59),(3.457,4.064,1.59)]:
  with g.xf((X,Y,0)),d.xf((X,Y,0)):
   g.rounded((0,0,.051),(1.418,2.336,.102),.249,p.rubber)
   g.rounded((0,0,.13),(1.336,2.23,.103),.221,p.steel)
   for side in (-1.,1.):
    with g.xf((side*.465,0,.118)),d.xf((side*.465,0,.118)):
     g.extrude([(-1.004,.041),(-.485,.309),(.441,.317),(.998,.048),(.877,.016),(-.911,.016)],-.129,.258,p.fog,'YZ')
     for j in range(8):
      d.rounded((side*.127,-.49+j*.139,.139),(.041,.096,.119),.023,p.grey,'YZ')
     g.rod((0,.667,.216),(0.,.27,top),.092,p.alloy,24)
     g.rod((.0,.468,.216+.417*(top-.216)),(0.,.27,top+.08),.142,p.steel,24)
     g.rod((.0,-.485,.178),(0,.011,.491),.13,p.grey,20)
     g.rod((0,.011,.491),(0,-.4,top),.104,p.grey,20)
     for a,y,z in [(.21,.011,.491),(.181,.667,.216),(.17,-.49,.208)]:
      g.rod((-a,y,z),(a,y,z),a*.69,p.graphite,24)
      d.rod((side*(a-.005),y,z),(side*(a+.02),y,z),a*.523,p.alloy,20)
      d.rod((side*(a+.019),y,z),(side*(a+.044),y,z),a*.324,p.steel,7)
     d.rope([(.05,-.531,.285),(.089,-.569,.356),(.122,-.589,.414),(.143,-.576,top*.575),(.126,-.49,top*.766),(.11,-.331,top)],.033,p.black,12)
    for i in [-1,1]:
     with g.xf((side*.363,.954*i,.207)):
      g.cyl((0,0,0),.078,.048,p.graphite,25)
      g.cyl((0,0,.034),.047,.057,p.alloy,7)
 g.finish();d.finish()
def detail(co,p,surface,items):
 H=Hull(surface,items)
 hold(co,p)
 ramp(co,p)
 top(co,p,H)
 bogies(co,p)
 surface_work(co,p,H)
 if opt('fireclay'):
  from sets.keel import upper,housings
  upper(co,p,H);housings(co,p)


def surface_work(co,p,H):
 h=Batch('Hearth • 142 | Drain channels and jointing',co)
 g=Batch('Hearth • 144 | Breather plates',co,bv=.007)
 d=Batch('Hearth • 147 | Stencilled livery',co,bv=.0016)
 a=Batch('Hearth • 149 | Ground handling',co,bv=.012)
 rng=random.Random(4012)
 # Folded panel margins. Follow the two overlapping skins and break
 # the decal at openings and ports. Sparse glints on abraded edges.
 def run(ax,start,end,kind=None,thick=.009,raised=.002,under=None,wing=False):
  q0=V(start);q1=V(end)
  count=max(11,round((q1-q0).length/.073))
  line=[tuple(q0.lerp(q1,j/count)) for j in range(count+1)]
  H.follow(h,ax,line,thick,kind or p.graphite,under,raised,7,.197,wing)
 def hardware(ax,start,end,n=6,distance=.03,wing=False):
  sign=1 if ax>0 else -1;normal=V((0.,0.,0.));normal[abs(ax)-1]=sign
  for k in range(n):
   q=V(start).lerp(V(end),k/max(1,n-1))
   pt,typ=H.hit(ax,*q)
   if not pt or typ in ('glass','glow') or (wing and abs(pt.x)<8.09):continue
   d.rod(pt-normal*.008,pt+normal*.012,.017,p.grey,11)
   d.rod(pt+normal*.009,pt+normal*.016,.011,p.black,7)
 def rectangle(ax,center,u,v,mat0,depth=.032,bead=.02):
  x,z=center
  line=ribpath(u*.5,v*.5,min(.053,u*.169,v*.169))
  for i,point in enumerate(line):
   l=(x+point[0],z+point[1]);m=(x+line[i-1][0],z+line[i-1][1])
   run(ax,l,m,p.graphite,bead,.014)
  H.grid(h,ax,np.linspace(x-u*.48,x+u*.48,2+round(u*10)),np.linspace(z-v*.48,z+v*.48,2+round(v*10)),mat0,.184,depth)
 if opt('transom'):
  from sets.transom import pressure
  pressure(co,p,H,run,hardware)
 for s in (-1.,1.):
  sign=int(s)
  # The armour on each leading edge follows the bevel of the cockpit
  # and has separate emergency release and replenishment ports.
  if opt('chine'):
   from sets.keel import chine
   chine(co,p,H,s)
  else:
   for y in [-8.928,-8.337,-7.88,-6.894]:
    if opt("louvre") and -7.72<y<-6.91:
     run(sign,(y,3.989),(y,4.441),p.graphite,.0081,.008)
     run(sign,(y,5.395),(y,5.442),p.graphite,.0081,.008)
    else:run(sign,(y,3.989),(y,5.442),p.graphite,.0095,.009)
   for z in [3.817,4.014,4.335,4.912,5.46]:
    stop=-7.72 if opt('louvre') and 4.46<z<5.389 else -6.653
    run(sign,(-9.314,z),(stop,z),p.graphite,.009,.012,('steel','ivory','red'))
   for z in [2.143,2.265,2.58]:
    run(sign,(-9.25,z),(-8.032,z),p.sienna if z<2.55 else p.black,.012,.008,('steel','ivory'))
   rectangle(sign,(-8.78,3.507),.39,.467,p.grey)
   rectangle(sign,(-7.31,4.933),.694,.81,p.sienna)
   hardware(sign,(-8.712,4.072),(-6.757,4.072),8)
   hardware(sign,(-9.051,3.691),(-9.019,2.336),6)
   for y0 in (-8.02,-7.476,-6.972):
    H.grid(h,sign,np.linspace(y0,y0+.457,8),np.linspace(4.116,4.24,4),p.red if y0< -7. else p.ochre,eps=.02)
  for y0 in ((-4.921,-4.168,-3.421) if opt('dormer') else (-8.609,-7.666,-4.921,-4.168,-3.421)):
   run(3,(s*.72,y0),(s*1.614,y0),p.graphite,.01,.007)
  # Large separated legal hatches over wing-root machinery, followed by
  # small drain plugs and supporting brackets. Keep large areas quiet.
  for j,(x,z,w,r) in enumerate([(2.246,4.385,.894,1.632),(3.379,4.255,1.139,.791),
                  (3.369,3.324,1.135,.889),(4.517,4.143,.834,.504),(5.978,5.25,.574,.741),
                  (2.572,5.475,1.104,.291),(3.704,5.176,.844,.428),(5.337,5.224,.76,.333)]):
   if opt('louvre'):break
   x*=s
   rectangle(-2,(x,z),w,r,[p.grey,p.fog,p.fog,p.red,p.sienna,p.ivory,p.grey,p.ochre][j],.035)
   for u in (-1.,1.):hardware(-2,(x+u*(w*.5-.081),z-r*.36),(x+u*(w*.5-.081),z+r*.36),3 if r>.5 else 2)
   if j<3:
    for k in range(5 if j else 11):
     t=z+(k-(2 if j else 5))*.103
     # A separate return on the bottom of each fin catches the deck.
     run(-2,(x-.29,t),(x+.29,t),p.dark,.034,.048)
     run(-2,(x-.29,t+.029),(x+.29,t+.029),p.steel,.019,.063)
  if opt('louvre'):
   from sets.keel import cassettes
   cassettes(co,p,s)
   for z in (2.642,2.715,5.817,6.191):
    run(-2,(s*1.733,z),(s*(4.55 if z<3 else 3.178),z),p.sienna if z<2.65 else p.graphite,.007,.007,('ivory','steel','red'))
   hardware(-2,(s*2.026,2.799),(s*4.379,2.799),9)
   hardware(-2,(s*2.063,4.958),(s*4.316,4.958),11)
  elif opt('fireclay'):
   # Isolate the removable panels from each other. Do not carry a weld
   # over a vent, an access door or the circular projection head.
   for z in (2.582,2.663,4.673,5.788,6.223):
    left=2.825 if z==4.673 else 1.737
    right=4.595 if z<3. else 4.628 if z<5. else 3.306 if z<6. else 2.843
    run(-2,(s*left,z),(s*right,z),p.sienna if z==2.663 else p.graphite,.0076,.006,('steel','ivory','red'))
   for x,z,w in [(2.732,2.44,4.839),(4.008,2.478,4.674),(4.285,2.524,3.744),(3.192,5.451,5.773)]:
    run(-2,(s*x,z),(s*x,w),p.graphite,.009,.006,('ivory','steel'))
   hardware(-2,(s*4.321,2.747),(s*4.319,3.69),4)
   hardware(-2,(s*2.751,4.886),(s*4.727,4.883),9)
  for z in ([] if opt("fireclay") else [2.946,3.005,4.733,5.738,6.294]):
   run(-2,(s*1.524,z),(s*6.416,z),p.black if z!=3.005 else p.red,.012,.007,('steel','ivory','red'))
  for x in ([] if opt("fireclay") else (2.724,4.057,4.138,5.896)):
   run(-2,(s*x,1.122),(s*x,6.231),p.graphite,.014,.011,('ivory','red','steel'))
  # Corners protected by emergency colour panels; folded wing root
  # fasteners, torsion tubes and hydraulic lines.
  for k in range(5):
   H.grid(h,-2,np.linspace(s*(2.021+k*.387),s*(2.244+k*.387),6),np.linspace(2.414,2.599,6),p.red if k!=4 else p.ochre,eps=.036)
  for i in [0,1]:
   with g.xf((s*2.884,-1.716,5.812+i*.141)):
    g.rod((-.591,0,0),(.551,0,0),.055,p.steel if i else p.black,17)
    for x in (-.552,0,.511):
     g.block((x,.144,0.),(.096,.372,.141),p.grey)
     g.rod((x-.064,.0,.0),(x+.064,.0,.0),.069,p.alloy,14)
  # Hinges run parallel to the ground and wrap into the return of the wing.
  for y0,y1 in [(2.393,4.167),(4.314,5.664),(5.713,7.318),(7.516,8.755)]:
   with a.xf((s*8.331,y0,3.928)),g.xf((s*8.331,y0,3.928)):
    l=y1-y0
    a.rod((0,0,0),(0,l,0),.353,p.graphite,32)
    a.rod((0,.178,0),(0,l-.163,0),.386,p.grey,28)
    for y in (.0,.185,l-.263,l-.071):g.rod((0,y,.0),(0,y+.074,.0),.428,p.steel,32)
    for k in range(5):
     g.block((s*.363,.317+k*(l-.667)/4,.0),(.105,.072,.218),p.black)
    for q in [-.477,.472]:g.beam((s*q*.376,.543,.03),(-s*.911,.536,-.842),.277,.183,p.red)
  a.rod((8.354*s,1.922,3.834),(8.354*s,8.852,3.834),.175,p.alloy,26)
  for j in range(3):
   a.rod((s*8.35,1.918+j*.095,3.834),(s*8.35,2.002+j*.095,3.834),.267,p.sienna if j==1 else p.steel,24)
  for y in (2.688,3.343,4.288,5.706,6.953,8.339):
   run(sign,(y,4.11),(y,15.526),p.graphite,.014,.011,('ivory','brass','red'),opt('rivetcaps'))
   if y>4:hardware(sign,(y+.071,8.368),(y+.071,12.416),7,wing=opt('rivetcaps'))
  for z in (4.937,5.17,6.964,7.448,8.224,9.272,10.886,11.582,12.606,13.721,14.662):
   run(sign,(-.137,z),(8.77,z),p.sienna if z>12 else p.grey,.017,.008,('ivory','brass','red'),opt('rivetcaps'))
  for z in (6.19,7.14,11.037,14.366):
   rectangle(sign,(7.531,z),.966,.493,p.fog if z<13 else p.sienna)
  # Angular chevrons are painted on the vertical panels, both faces,
  # with a small separation between the two layers of a service mark.
  for j in range(3):
   path=[(5.13+j*.702,8.532),(5.763+j*.702,8.532),(6.026+j*.702,9.363),(5.43+j*.702,9.363)]
   g.extrude(path,8.623*s,.008*s,p.ochre,'YZ')
  for x in (-8.658,8.658):
   if s*x<0:continue
   for y in [6.771,8.016]:
    for z in (14.59,15.241):
     pt,ty=H.hit(sign,y,z)
     if pt and abs(pt.x)>8.:
      g.rounded(pt,(.114,.432,.114),.037,p.graphite,'YZ')
      pt.x+=s*.063
      g.rounded(pt,(.031,.286,.069),.028,p.ruby if s<0 else p.blue,'YZ')
  if opt('thruster'):
   from sets.thruster import mouths
   mouths(co,p,s)
  else:
   # Aft drive is a cluster of three nozzle petals, with no exposed fan.
   xx=-3.908 if s<0 else 3.66
   z=4.476 if s<0 else 4.453
   for k in range(3):
    q=pi*.5+k*tau/3
    off=.733
    with a.xf((xx+off*cos(q),9.41,z+off*sin(q)),r=(-pi/2,0,0)),g.xf((xx+off*cos(q),9.41,z+off*sin(q)),r=(-pi/2,0,0)):
     a.band((0.,0.,.041),.439,.598,.154,p.graphite,38)
     a.band((0.,0.,.109),.469,.494,.137,p.steel,38)
     a.cyl((0,0,.12),.458,.05,p.dark,40)
     a.cyl((0,0,.146),.338,.046,p.glow,38)
     a.cyl((0,0,.168),.172,.031,p.black,20)
     for j in range(13):
      with g.xf(r=tau*j/13):
       g.block((.491,0,.169),(.108,.121,.114),p.grey)
       g.block((.361,0,.165),(.059,.031,.071),p.steel)
  for x in (() if opt('drydock') else (-.385,.385)):
   with g.xf((s*1.709+x,8.93,3.383),(pi,0,0)):
    g.rounded((0,0,0),(.412,.116,.909),.038,p.grey,'XZ')
    for i in range(11):g.block((.0,-.068,-.303+i*.061),(.31,.061,.034),p.steel)
 # Chipped enamel, sparse and directional. Follow sharp edges of the
 # machine beneath the colour instead of laying down uniform noise.
 for i in range(691):
  if i<224:
   axis=-2;x=rng.choice((-1,1))*rng.uniform(1.572,6.322);y=rng.choice((2.91,4.72,5.736))+rng.gauss(.01,.073)
  elif i<362:
   axis=rng.choice((-1,1));x=rng.uniform(-9.102,-6.739);y=rng.choice((4.093,4.332,4.939))+rng.gauss(0.,.089)
  else:
   axis=rng.choice((-1,1));x=rng.uniform(2.756,8.737);y=rng.choice((4.533,4.951,8.213,12.646,14.663))+rng.gauss(0.,.072)
  pt,typ=H.hit(axis,x,y,.0134)
  if not pt or typ not in ('steel','ivory','red','brass'):continue
  if x>0 and abs(axis)==1 and abs(pt.x)<8.34:continue
  w=rng.uniform(.004,.056);thick=rng.uniform(.019,.126)*w
  r=pi/2 if abs(axis)==1 else 0.
  with h.xf(pt,r):
   h.add([(-w*.911,0,.001),(w*.71,0,-thick),(w,0,-thick*.759),(.208*w,0,thick*.615),(-.547*w,0,thick)],[(0,1,2,3,4)],p.steel if i%3 else p.grey)
 for k in [g,d,h,a]:k.finish()
 mode=sc().get('Variant','').split('+')
 power=363 if 'cinder' in mode else 428 if 'outpost' in mode else 312 if 'shore' in mode else 583 if 'rill' in mode else 1772
 panel(co,'Hearth • sky wrap',(-8.77,-12.651,6.173),(-4.,-.44,3.788),6.788,5.3,power,'#cad7ec' if power<1200 else '#adc9ef',90,.63)
 panel(co,'Hearth • second bounce',(-2.666,-10.26,1.206),(-1.476,-7.17,3.256),2.739,.673,184,'#ffb56b',89,.666)

