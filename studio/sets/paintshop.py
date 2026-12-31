"""North workshop • optical paint, crew doors, heat shields and inspection panels.
Carry the moving wing's reference coordinates through the ninety-degree turn.
All decorative skin work is in object coordinates and true metre units."""
from lib.finish import *
from lib.ornament import inscription
from mathutils.bvhtree import BVHTree
from sets.embark import Hull

def sign(g,lo,x,hi,fall=.032):
 return g.mul(g.map(x,lo-fall,lo,0.,1.),g.map(x,hi,hi+fall,1.,0.))
def abs0(g,x):return g.val('ABSOLUTE',x)
def union(g,*vals):
 a=vals[0]
 for x in vals[1:]:a=g.val('MAXIMUM',a,x)
 return a
def square(g,x):return g.mul(x,x)
def joints(g,x,period,width=.016):
 v=g.val('PINGPONG',x,period*.5)
 return g.map(v,width,width*.199,0.,1.)
def panels(g,x,y,z,step,bulk=1.):
 # Joints follow the wing spars. Vary the number and pitch of the
 # small skin plates between them. Slightly soften narrow lines on flight.
 n=g.val('FLOOR',g.mul(x,1./step))
 v=g.madd(g.val('FRACT',g.mul(n,7.3713)),.947,1.657)
 q=g.val('DIVIDE',g.add(y,g.mul(n,.63)),v)
 joins=union(g,joints(g,x,step,.016*bulk),joints(g,q,1.,.0071*bulk))
 uv=g.combine(n,g.val('FLOOR',q),g.val('FLOOR',g.mul(z,.31)))
 mask=g.noise(uv,1.495,.65,.5,0.)
 return joins,g.map(mask,.216,.817,.774,1.129)
def finish(name,kind,code,air):
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,'a59e91')
 p=g.node('TexCoord').outputs['Object']
 x,y,z=g.xyz(p)
 v=code.startswith('06_')
 if code.startswith('06'):
  x=g.add(x,.095 if v else .025);z=g.add(z,-12.765 if v else -4.011)
  if kind=='Wing' and v:x,z=z,g.mul(x,-1.)
 q=abs0(g,x);h=abs0(g,z)
 a=g.combine(x,y,z)
 wear=g.noise(g.vec('MULTIPLY',a,(4.823,1.73,3.86)),1.,5.,.713,.231)
 scour=g.noise(g.vec('MULTIPLY',a,(77.,6.94,54.61)),1.,3.1,.664,.411)
 grit=g.noise(a,168.,2.46,.617,.148)
 st=g.add(g.mul(1.62,wear),g.mul(scour,.79),-1.219)
 iron='a09581';alabaster='c8c1af';hue='852024'
 hard=0.
 if kind=='Wing':
  d=g.val('MINIMUM',0.,g.add(y,-1.48))
  radius=g.val('SQRT',g.add(square(g,q),square(g,d)))
  sweep=g.madd(q,-.887,y)
  gate=g.add(radius,g.mul(st,.198))
  tip=g.map(gate,12.003,12.087,.0,1.)
  cut=union(g,sign(g,.426,q,4.811,.015),g.map(q,7.356,7.43,.0,1.))
  bands=g.mul(sign(g,-9.685,g.add(sweep,g.mul(st,.125)),-4.93),cut,g.map(h,1.234,1.044,.0,1.))
  stripe=union(g,tip,bands)
  fold=g.add(y,g.mul(q,-1.178),6.746)
  spoke=g.mul(g.val('ARCTAN2',g.add(y,-1.49),q),9.61)
  line,gain=panels(g,g.add(sweep,6.851),g.madd(y,.646,q),z,1.493)
  flange=g.mul(union(g,sign(g,11.893,radius,11.906,.014),sign(g,12.083,radius,12.091,.01),
                 g.mul(joints(g,spoke,.777,.021),g.map(radius,11.51,11.58,.0,1.))),g.map(y,2.1,1.5,.0,1.))
  line=union(g,line,flange,sign(g,1.551,fold,1.586,.024))
  # A dull metal strip along the knife edge, never a large black outline.
  hard=g.mul(g.map(h,.146,.078,.0,1.),g.map(radius,12.51,12.746,.0,1.))
  iron='827a70'
 elif kind=='Spar':
  stripe=g.mul(sign(g,5.998,y,6.941),g.map(q,3.054,2.67,.0,1.))
  line,gain=panels(g,g.madd(h,.406,y),g.madd(h,1.,q),x,1.791)
  line=union(g,line,sign(g,6.025,y,6.037,.009))
  alabaster='aba89b'
 elif kind=='Spindle':
  stripe=sign(g,-3.834,y,-2.868)
  line,gain=panels(g,y,q,h,.814)
  hard=sign(g,-4.13,y,-3.88)
 elif kind=='Bridle':
  strength=g.map(q,1.279,1.791,1.,.61)
  stripe=g.mul(sign(g,-5.484,y,-5.104,.012),g.map(h,.253,.471,0.,1.),strength)
  line,gain=panels(g,g.madd(q,.39,y),g.add(q,h),z,1.115)
  line=g.mul(line,g.map(z,.563,-.3,.0,1.))
 elif kind in ('Fighter','Insignia'):
  stripe=0. if kind=='Fighter' else 1.
  if code.startswith('02'):
   hue='d38e26';alabaster='596267'
   diagonal=g.madd(q,1.791,y)
   aft=g.madd(q,-1.935,y)
   spine=g.map(q,.283,.161,.961,.0)
   # Two interleaved strokes rejoin as the yellow surrounds of the canopy.
   a1=g.mul(sign(g,.17,q,1.48,.009),sign(g,-2.856,aft,-2.542,.007),g.map(y,.146,-.394,1.,0.))
   a2=g.mul(sign(g,1.181,diagonal,1.777,.009),g.map(q,.412,.603,1.,0.))
   a3=g.mul(sign(g,-1.803,aft,-1.429,.011),sign(g,.317,q,1.31,.016))
   a4=g.mul(sign(g,.123,q,.591,.009),sign(g,1.10,y,3.216,.009))
   a5=g.mul(sign(g,.421,q,.494,.008),sign(g,-.28,y,1.29))
   a6=g.mul(sign(g,.332,y,.653,.018),sign(g,.577,q,1.291))
   a7=sign(g,-3.518,g.madd(y,-.304,q),-3.417)
   stripe=union(g,g.mul(stripe,.142),a1,a2,a3,a4,a5,a6,g.mul(stripe,spine,.689),sign(g,1.588,q,1.78,.01),a7)
  else:
   hue='83282a'
   alabaster='ccc6b6'
   stripe=g.mul(stripe,g.map(y,3.406,3.473,1.,0.))
   white=g.mul(sign(g,-1.792,g.madd(q,-2.981,y),-1.594,.006),sign(g,.661,q,1.676,.016))
   stripe=g.mul(stripe,g.madd(white,-.943,1.))
  line,gain=panels(g,g.madd(q,-2.266,y),g.madd(y,.234,q),z,.662,.566)
  line=union(g,line,sign(g,-1.037,y,-1.025,.006),sign(g,1.688,y,1.7,.006))
  hard=g.mul(g.map(z,.326,.132,.0,1.),g.map(y,.213,1.676,.0,1.))
 elif kind in ('Courier','Insulator'):
  stripe=1. if kind=='Insulator' else 0.
  line,gain=panels(g,g.madd(y,.46,z),g.madd(q,1.,y),x,1.318)
  line=union(g,line,sign(g,10.117,z,10.13),sign(g,6.052,z,6.081))
  alabaster='cdc7b6'
  hard=g.mul(g.map(z,6.16,4.187,.0,1.),g.map(y,3.514,5.434,.0,1.))
 else:raise NameError(kind)
 flake=g.mul(g.map(wear,.379,.27,.0,1.),g.map(scour,.549,.378,.0,1.))
 pigment=g.mix(alabaster,hue,stripe)
 pigment=g.mix(pigment,iron,hard)
 pigment=g.mix(pigment,'c8bfab',g.mul(stripe,flake,.763))
 sharp=g.noise(g.vec('MULTIPLY',a,(13.561,2.494,19.617)),1.,4.41,.618,.147)
 chip=g.mul(g.map(sharp,.658,.756,0.,1.),g.map(grit,.497,.692,0.,1.))
 mask=g.mul(gain,g.madd(line,-.662,1.),g.madd(chip,-.577,1.),g.madd(st,.482,1.))
 hue=g.tint(pigment,mask)
 gloss=g.add(.163,g.mul(wear,.232),g.mul(scour,.183),g.mul(grit,.161),g.mul(line,.174))
 normal=g.bump(line,.00245,.531,g.bump(scour,.000597,.531,g.bump(grit,.000199,.373)),True)
 g.result(g.bsdf(hue,gloss,g.add(.306,g.mul(hard,.38),g.mul(flake,.107)),normal,Coat_Weight=.126,Coat_Roughness=.236))
 if air:air.apply(m)
 return m

class Skin(Hull):
 def __init__(self,objects,indices=None,transform=None):
  points=[];faces=[];trim=[]
  for num,o in objects.items():
   if indices is not None and num not in indices:continue
   n=len(points);me=o.data
   if transform is None:points.extend(v.co.copy() for v in me.vertices)
   else:points.extend(transform(v.co) for v in me.vertices)
   for t in me.loop_triangles:
    faces.append(tuple(n+x for x in t.vertices));trim.append(num)
  super().__init__(BVHTree.FromPolygons(points,faces,all_triangles=True),trim)
 def line(self,g,a,p,q,r,m,eps=.0,step=.133,n=6):
  d=V(q)-V(p)
  self.follow(g,a,[V(p)+d*t for t in np.linspace(0.,1.,2+int(d.length/step))],r,m,None,eps,n,step*1.65)
 def trace(self,g,a,path,r,m,eps=.0,step=.133,n=6):
  for q,w in zip(path,path[1:]):self.line(g,a,q,w,r,m,eps,step,n)
 def button(self,g,a,u,v,r,m,eps=.0):
  loc,k=self.hit(a,u,v,eps)
  if loc is None:return
  axis=V((0.,0.,0.));axis[abs(a)-1]=1 if a>0 else -1
  g.rod(loc-axis*r*.56,loc+axis*r*.28,r,m,12)
 def rim(self,g,a,x,y,w,h,r,m,eps=.0,step=.1):
  u=x-w*.5;l=y-h*.5;v=x+w*.5;k=y+h*.5;o=min(.07,w*.168,h*.168)
  self.trace(g,a,[(u,l+o),(u,k-o),(u+o,k),(v-o,k),(v,k-o),(v,l+o),(v-o,l),(u+o,l),(u,l+o)],r,m,eps,step)
def aerial(co,obs,code,p):
 vertical=code.startswith('06_')
 z0=12.765 if vertical else 4.011
 x0=-.095 if vertical else -.025
 def to_wing(v):
  x,y,z=v.x-x0,v.y,v.z-z0
  return V((z,y,-x)) if vertical else V((x,y,z))
 H=Skin(obs,[14,15],to_wing)
 D=Skin(obs,[7,8,12,13,16,17,18,19],lambda v:V((v.x-x0,v.y,v.z-z0)))
 g=Batch('Crescent • continuous skin joints',co)
 h=Batch('Crescent • mount, intake, aft pressure ports',co)
 e=Batch('Crescent • gear doors and hinges',co,bv=.0067)
 for s in (-1,1):
  for k in (3,-3):
   for r in [10.78,11.981]:
    t=np.linspace(.046,1.392,112)
    H.follow(g,k,[(s*r*cos(u),1.47-r*sin(u)) for u in t],.018 if r>11 else .012,p.graphite,None,.004,6,.238)
   for x,y,w,t in ((8.261,-1.46,1.107,.477),(9.218,.432,.706,1.195),(4.91,-5.694,.427,.88),(11.137,3.938,.451,1.817)):
    H.rim(g,k,s*x,y,w,t,.013,p.graphite,.004)
    for dx in (-1,1):
     for dy in (-1,1):H.button(g,k,s*(x+dx*(w*.5-.069)),y+dy*(t*.5-.09),.025,p.steel,.016)
   for j in range(8):
    u=4.264+j*.106
    H.line(g,k,(s*11.45,u),(s*11.98,u+.14),.036,p.rubber,.011)
    H.line(g,k,(s*11.45,u-.015),(s*11.98,u+.125),.012,p.steel,.041)
   for x,y in [(2.126,-9.07),(3.358,-7.766),(6.209,-5.83),(10.643,-.99),(11.123,5.92)]:
    for r,m,o in [(.116,p.graphite,.014),(.082,p.grey,.047),(.031,p.steel,.069)]:H.button(g,k,s*x,y,r,m,o)
   for i in range(9):
    u=.085+i*.155
    H.line(g,k,(s*11.704*cos(u),1.47-11.704*sin(u)),(s*12.41*cos(u),1.47-12.41*sin(u)),.015,p.graphite,.005)
   H.line(g,k,(s*1.63,-4.398),(s*11.729,6.293),.0234,p.graphite,.014)
   H.line(g,k,(s*1.63,-4.48),(s*11.729,6.211),.011,p.alloy,.008)
   for j in range(14):
    X=s*(6.138+j*.317);u=1.058*abs(X)-6.497
    H.button(g,k,X,u,.033,p.steel,.023)
  for y in (-5.494,-5.413,-4.811):
   D.follow(h,s,[(y+.087*u,u) for u in np.linspace(-1.613,1.515,59)],.014,p.graphite,None,.006)
  for j in range(7):
   D.line(h,s,(-7.483+j*.153,-.273),(-7.624+j*.153,-.526),.027,p.black,.007)
  D.rim(h,s,-7.182,-.418,1.41,.503,.018,p.steel,.013)
  D.rim(h,s,-5.84,-.747,.562,.412,.017,p.graphite,.011)
  for y in (-10.,-9.1,-8.2,-7.3,-6.4,-5.5,-4.93):D.button(h,s,y,-.117,.039,p.steel,.016)
  D.trace(h,s,[(-10.946,-.029),(-7.719,-.067),(-6.394,-.068),(-5.406,-.12),(-4.778,-.117)],.026,p.graphite,.004,.061)
  for z in (1.416,1.559):
   D.line(h,s,(-1.002,z),(7.12,z),.024,p.graphite,.016)
  D.rim(h,s,3.281,2.77,3.854,1.885,.027,p.graphite,.006)
  for j in range(12):
   y=4.33+j*.165
   D.line(h,s,(y,2.034),(y-.193,3.49),.053,p.black,.024)
   D.line(h,s,(y+.037,2.034),(y-.156,3.49),.021,p.grey,.074)
  for k in [1,-1]:
   for y in (1.573,3.958,6.385):
    D.line(h,s,(y,k*1.676),(y,k*3.958),.014,p.steel,.013)
    for u in (1.853,2.394,2.733,3.838):D.button(h,s,y+.053,k*u,.03,p.alloy,.014)
   D.line(h,3*k,(s*.419,.217),(s*.419,6.598),.018,p.steel,.013)
   D.rim(h,3*k,s*2.221,3.687,1.074,1.283,.019,p.graphite,.006)
   for j in range(9):D.line(h,3*k,(s*1.814,3.19+.123*j),(s*2.678,3.19+.123*j),.036,p.steel,.018)
  for j in range(3):
   q,f=H.hit(3,s*12.112,6.232+j*.14)
   if q:g.oval(q,(.087,.048,.061),p.ruby if s<0 else p.blue,14,7)
 for i,u in enumerate((2.936,-2.701,.066)):
  with e.xf((u,0.,0.),(-pi/2,0.,0.)):
   for y,r,w,m in [(7.676,.996,.291,p.sienna),(8.133,.993,.073,p.steel),(8.274,1.036,.077,p.graphite),(9.522,1.021,.404,p.steel),(9.711,1.048,.078,p.black),(9.94,1.093,.279,p.graphite),(10.097,.996,.156,p.alloy)]:
    e.band((0.,0.,y),r-.117,r,w,m,42)
   for j in range(24):
    with e.xf(r=j*tau/24):
     e.block((.962,0.,8.728),(.089,.092,1.185),p.grey if j%4==2 else p.steel)
     e.block((1.08,0.,9.956),(.078,.161,.317),p.steel if j%3 else p.grey)
 for k in range(9):
  y=-4.511+.199*k
  with h.xf((-.008,y,.0),(-pi/2,0,0)):
   h.hoop((0.,0.,0.),1.662,.043 if k%4 else .065,p.graphite if k%4 else p.sienna,72,7)
 g.finish((x0,0.,z0),(0.,-pi/2,0.) if vertical else 0.)
 h.finish((x0,0.,z0));e.finish((x0,0.,z0))

def fit(co,code,p,air):
 if code.startswith('01'):
  gunship(co,{i+1:o for i,o in enumerate(co.objects) if o.type=='MESH'},p,air)
  return
 obs={int(o.name.split(' / ')[1][:2]):o for o in co.objects if o.type=='MESH' and ' / ' in o.name}
 def paint(keys,kind):
  m=finish('North • '+code+' / '+kind,kind,code,air)
  for i in keys:obs[i].data.materials[0]=m
 if code.startswith('06'):
  paint([14,15],'Wing');paint([17,19],'Spar')
  paint([7],'Spindle');paint([13],'Bridle')
  aerial(co,obs,code,p)
 elif code.startswith('07'):
  paint([4,7,11],'Courier');paint([3,6,10,16,17],'Insulator')
  skiff(co,obs,p)
 elif code.startswith(('02','03')):
  paint([1 if code.startswith('02') else 2],'Fighter');paint([7],'Insignia')
  fighter(co,obs,p,code.startswith('02'),air)


def skiff(co,obs,p):
 # The hull is a ball. Frame the overhead windows with glass dividers
 # fitted to the surface of the actual cockpit, including the chin ports.
 H=Skin(obs,[15,25,26])
 d=Batch('Consular • bead and canopy',co)
 h=Batch('Consular • nacelles and scuttles',co,bv=.007)
 # Coordinate survey of the supplied sphere. Fit a smoked triplex cap
 # over the opaque centre rib. The new glazing shares a common pivot.
 def point(u,v,r=2.238):
  return (-.028+r*sin(u)*cos(v),-4.891-r*cos(u)*cos(v),3.901+r*sin(v))
 d.rows([[point(u,v) for u in np.linspace(-1.41,1.41,79)] for v in np.linspace(-.014,1.09,31)],p.glass,wrap=False,sm=True)
 def lattice(uv,r=.039,ma=p.ivory):
  d.rope([point(u,v,2.245) for u,v in uv],r+.023,p.rubber,8)
  d.rope([point(u,v,2.282) for u,v in uv],r,ma,10)
 for v,thick in [(0.,.057),(1.09,.041)]:
  lattice([(u,v) for u in np.linspace(-1.41,1.41,88)],thick,p.grey)
 for sign in (-1.,1.):
  lattice([(sign*u,.461) for u in np.linspace(0.,.387,19)])
  lattice([(sign*(.463-.076*t),.461*t) for t in np.linspace(0.,1.,22)])
  lattice([(sign*(.387+.462*t),.461+.263*t) for t in np.linspace(0.,1.,23)])
  lattice([(sign*u,.724) for u in np.linspace(.849,1.408,24)])
  for u0,u1 in [(1.054,.849),(1.402,1.402)]:
   lattice([(sign*(u0+(u1-u0)*t),.723*t) for t in np.linspace(0.,1.,26)])
  for u0,u1 in [(.849,.952),(1.402,1.402)]:
   lattice([(sign*(u0+(u1-u0)*t),.724+.366*t) for t in np.linspace(0.,1.,20)])
 lattice([(.0,v) for v in np.linspace(.461,1.09,32)])
 for side in [-1.,1.]:
  for x in (.132,.446,.744,1.021,1.308,1.57):
   H.line(d,-2,(x*side-.026,3.421),(x*.68*side-.026,2.042),.092,p.graphite,.011,.051)
   H.line(d,-2,(x*side-.026,3.396),(x*.68*side-.026,2.041),.063,p.steel,.068,.051)
  for z in [3.564,3.781]:
   H.line(d,-2,(-.013,z),(2.115*side,z),.037,p.steel,.019,.04)
  for j in range(14):
   x=side*(.064+.143*j)-.021
   H.button(d,-2,x,3.683,.025,p.steel,.007)
  for q in (-.239,.129,.424):
   y=-4.589+q
   H.line(d,int(side),(y,1.756),(y,5.953),.024,p.graphite,.0,.046)
  x=4.826*side
  for i,y in enumerate([-2.55,-1.828,-.416,1.51,3.35,4.1]):
   with h.xf((x,y,3.846),(-pi/2.,0.,0.)):
    for r,z,t,ma in [(.436,.0,.264,p.graphite),(.491,.119,.094,p.steel),(.475,.231,.062,p.grey)]:
     h.cyl((0.,0.,z),r,t,ma,38)
    for j in range(12):
     with h.xf(r=tau*j/12):h.block((.471,.0,.0),(.078,.14,.214),p.alloy)
  # Each wing gets a single signed set of projecting cooling vanes. Both
  # travel with the panels around the respective hinge when deployed.
  ids=(3,4,5) if side>0 else (6,7,8)
  W=Skin(obs,ids)
  w=Batch('Consular • wing casings',co)
  for ax in [1,-1]:
   for k in [.0,.135,.27]:
    W.line(w,ax,(-3.471,7.787+k),(4.686,7.787+k),.033,p.steel,.017)
   for z,y,u,v in [(10.68,2.967,2.624,4.78),(13.015,-.314,2.872,1.851),(5.48,2.38,1.644,.65),(6.424,-2.769,1.687,1.087)]:
    W.rim(w,ax,y,z,u,v,.023,p.graphite,.012)
   for j in range(26):
    z=8.581+j*.164
    W.line(w,ax,(1.87,z),(4.054,z),.078,p.graphite,.006)
    W.line(w,ax,(1.87,z+.024),(4.054,z+.024),.034,p.grey,.059)
   for k in range(26):
    W.button(w,ax,1.412,8.41+.18*k,.037,p.alloy,.012)
   for j in range(7):
    W.line(w,ax,(-.72+j*.119,12.37),(-.72+j*.119,13.36),.038,p.steel,.008)
   W.trace(w,ax,[(5.13,5.28),(4.864,10.415),(3.458,12.274),(2.665,15.871),(-2.737,15.871)],.027,p.steel,.017)
  ob=w.finish()
  if ob:ob['Fold']=side
  for j in ids:obs[j]['Fold']=side
 H.line(d,-2,(-1.791,2.736),(1.651,2.736),.053,p.grey,.028,.043)
 for i in (1,2,28,29,30):obs[i]['Service gear']=True
 d.finish();h.finish()
 # Twin shock absorbers, rubber sheet and locked legs at the stop.
 g=Batch('Consular • thrust jack',co,bv=.007)
 for s in (-1,1):
  x=s*1.743-.061
  g.rounded((x,-.25,.064),(1.24,1.479,.128),.19,p.rubber)
  g.rounded((x,-.25,.148),(.964,1.21,.092),.134,p.steel)
  for u in (-.329,.329):
   a=V((x+u,.19,.29));w=V((x+u*.46,.845,2.73))
   g.rod(a,w,.073,p.alloy);g.rod(a.lerp(w,.54),w,.119,p.graphite)
   for k in range(5):g.rod(a.lerp(w,.563+.053*k),a.lerp(w,.581+.053*k),.138,p.grey)
  for j in (1.42,1.617,2.173,2.323):
   g.cyl((x,-.25,j),.419,.104,p.steel if j!=1.617 else p.ochre,32)
 g.finish()['Service gear']=True

def unmoor(source,air):
 # The local hinge is the horizontal Y pin in the short side pods.
 # The moving panels keep their original local coordinates for shading.
 co=collection('Fleet / 07A_Eta • deployed',False)
 co['Orientation']='Nose -Y, centre of thrust +3.846m'
 co['Source']=source.get('Source','')
 co['Fold from vertical']=127.5
 exhaust=emit('Consular • starboard exhaust','b8dcff',11.2)
 charge=emit('Consular • cooling bleed','a5d7ff',4.62)
 charcoal=mat('Consular • recess','232938',.357,.462)
 if air:
  for m in (exhaust,charge,charcoal):air.apply(m)
 for item in source.objects:
  if item.get('Service gear'):continue
  if item.get('Fold'):
   s=item['Fold'];pivot=(s*4.826,0.,3.846)
   g=item.copy();co.objects.link(g)
   g.matrix_world=M.Translation(V(pivot))@M.Rotation(rad(127.5*s),4,'Y')@M.Translation(-V(pivot))@item.matrix_world
  elif ' • glow' in item.name:
   g=item.copy();g.data=item.data.copy();g.data.materials[0]=exhaust;co.objects.link(g)
  else:co.objects.link(item)
 d=Batch('Consular • drive chambers',co,bv=.019)
 for s in (-1,1):
  for j in range(5):
   with d.xf((s*(3.376+.182*j),4.606,3.804),(0.,-s*.19,0.)):
    d.rounded((.0,.0,.0),(.123,.198,.987-.069*j),.044,charcoal,'XZ')
    d.rounded((.0,.1,.0),(.04,.029,.37-.046*j),.017,charge,'XZ')
  d.rounded((s*1.336,1.536,2.631),(.909,3.314,.198),.21,charcoal)
 d.finish()
 return co

def fighter(co,obs,p,b,air):
 # Both single-seat variants share the cockpit glass but the maintenance
 # droid's mounting moves from one shoulder to a full-depth centre well.
 H=Skin(obs)
 X,Y,Z=(.002,1.053,1.051) if b else (.704,.737,.749)
 r=.216 if b else .186
 d=Batch('Arrow • access seams',co)
 a=Batch('Arrow • retention plates',co,bv=.0027)
 hue=mat('Arrow • astromech blue','193c79',.29,.58) if b else p.red
 if air:air.apply(hue)
 with d.xf((X,Y,Z)):
  # Conformal cobalt or oxblood enamel around the existing silver housing.
  for j,(z,span,m) in enumerate([(-.031,.072,hue),(.025,.019,p.steel),(-.072,.014,p.graphite)]):
   d.band((.0,.0,z),.959*r,r+.012,span,m,54)
  for j in range(12):
   with d.xf(r=tau*j/12):
    d.block((0.,-r-.012,-.037),(.059,.017,.043),p.grey if j%3 else p.ochre)
   u=j*tau/12+.044
   if j==9:continue
   vs=np.linspace(u,u+.369,9)
   ring=[[((r+.007)*sin(t)*cos(v),(r+.007)*sin(t)*sin(v),(r+.007)*cos(t)) for v in vs] for t in np.linspace(.278,1.059,8)[::-1]]
   d.rows(ring,hue,wrap=False,sm=True)
  with d.xf(r=(1.053,0.,.134)):
   d.rounded((.0,.0,r-.012),(.129,.112,.048),.031,hue)
   d.cyl((0.,0.,r+.021),.049,.037,p.graphite,24)
   d.oval((.0,.0,r+.038),(.041,.041,.021),p.glass,24,10)
   d.cyl((.065,-.052,r+.003),.016,.024,p.ruby,16)
  d.cyl((0.,0.,r),.057,.024,hue,30)
  d.hoop((0.,0.,r+.013),.053,.004,p.alloy,30,6)
 # Canopy ring seals, three latches and a high arched pressure rib.
 t=np.linspace(0.,tau,93)
 ring=[(.455*cos(i),1.921+.586*sin(i)) for i in t]
 H.follow(d,3,ring,.0142,p.black,None,.002,8,.14)
 H.follow(d,3,ring,.008,p.grey,None,.014,8,.14)
 for y in [2.318,2.46]:
  H.follow(d,3,[(x,y+.18*x*x) for x in np.linspace(-.534,.534,43)],.018,p.graphite,None,.003,8,.08)
  H.follow(d,3,[(x,y+.18*x*x) for x in np.linspace(-.534,.534,43)],.009,p.steel,None,.018,8,.08)
 H.rim(d,3,.0,2.892,.446,.473,.01,p.graphite,.003,.047)
 for i in range(8):
  y=2.713+i*.046
  H.line(d,3,(-.178,y),(.178,y),.016,p.black,.004,.035)
  H.line(d,3,(-.167,y+.01),(.167,y+.01),.007,p.steel,.017,.035)
 for s in (-1.,1.):
  for y in [1.688,1.919,2.169]:
   q,k=H.hit(3,s*.52,y)
   if q is not None:
    with a.xf(q,(.0,s*.57,0.)):
     a.rounded((0.,0.,0.),(.096,.139,.043),.023,p.graphite)
     a.rounded((0.,0.,.023),(.068,.123,.012),.018,p.ochre if b else p.ivory)
  H.line(d,3,(s*.043,-3.55),(s*.122,-1.285),.006,p.graphite,.005,.04)
  H.trace(d,3,[(s*.494,-1.849),(s*.436,-1.617),(s*.784,-.6),(s*1.389,.748)],.007,p.grey,.005,.04)
  H.trace(d,3,[(s*.131,-2.117),(s*.234,-.674),(s*.344,.076),(s*.596,1.513)],.007,p.black,.004,.037)
  for x,y,w,h in [(.914,-.245,.179,.303),(.411,-.242,.161,.211),(.683,-.85,.247,.766),(1.072,1.253,.389,.668)]:
   H.rim(d,3,x*s,y,w,h,.008,p.graphite,.004,.036)
   for u in (-.31,.31):
    for v in (-.362,.362):H.button(d,3,s*(x+w*u),y+h*v,.013,p.alloy,.008)
  for j in range(14):
   y=.997+j*.041
   H.line(d,3,(s*.938,y),(s*1.174,y+.018),.019,p.graphite,.008,.043)
   H.line(d,3,(s*.938,y+.011),(s*1.174,y+.029),.008,p.steel,.025,.043)
  for j in range(6):
   y=-.421+.056*j
   H.line(d,3,(s*.481,y),(s*.573,y),.013,p.black,.006,.02)
  for j in range(21):
   y=-1.887+j*.157;u=s*(.271*y+.922)
   H.button(d,3,u,y,.0126,p.steel,.005)
  for k in range(2):
   H.line(d,3,(s*.402,-2.541+.12*k),(s*1.67,1.154+.12*k),.0088,p.graphite,.005,.033)
  # Profile the recesses at the front of the two existing wing fairings.
  q,o=H.hit(3,.742*s,-.685)
  if q:
   with a.xf(q,(1.672,0.,0.)):
    for l,span,ra,typ in [(0.,.224,.071,p.black),(.113,.086,.067,p.steel),(.232,.186,.047,p.graphite),(.351,.077,.041,p.sienna),(.425,.087,.031,p.black)]:
     a.cyl((0.,0.,l),ra,span,typ,20)
    for j in range(9):a.cyl((0.,0.,.135+j*.019),.054,.008,p.steel,18)
  for x,y in [(1.532,.921),(1.27,1.639),(.494,-1.241),(.477,.124)]:
   H.button(d,3,x*s,y,.041,p.black,.011)
   H.button(d,3,x*s,y,.029,p.alloy,.018)
  H.button(d,3,1.532*s,.921,.017,p.ruby if s<0 else p.blue,.027)
  with a.xf((s*.544,2.306,.364),(-pi/2,0.,0.)):
   for j in range(18):
    with a.xf(r=tau*j/18):a.block((.218,0.,-.188),(.047,.039,.443),p.steel if j%3 else p.black)
   a.band((.0,.0,.022),.199,.241,.049,p.grey,36)
   a.band((.0,.0,.058),.195,.22,.028,p.black,36)
 d.finish();a.finish()
 h=Batch('Landing locks • internal jack and torque arms',co,bv=.0061)
 for x,y in [(0,-2.03),(-.834,1.52),(.834,1.52)]:
  with h.xf((x,y,-.536)):
   for s0 in [-1.,1.]:
    A=V((s0*.113,-.037,.143));B=V((s0*.113,-.168,.447));C=V((s0*.113,.0,.615))
    h.beam(A,B,.034,.033,p.steel);h.beam(B,C,.034,.027,p.grey)
    h.rod(B+V((.016,0,0)),B-V((.016,0,0)),.032,p.steel,12)
    h.rod(A,V((.123*s0,.402,.905)),.031,p.alloy,12)
    h.rod((.121*s0,.239,.532),(.123*s0,.402,.948),.045,p.graphite,12)
    h.rope([(s0*.094,.105,.276),(s0*.122,.181,.472),(s0*.123,.237,.652),(s0*.124,.356,.882)],.012,p.rubber,7)
   h.rounded((.0,.0,.902),(.365,.477,.089),.066,p.grey)
   h.rounded((.0,.0,.946),(.405,.577,.123),.066,p.black)
 h.finish()

def gunship(co,obs,p,air):
 # Keep all six UV-painted pieces and both seated crew. The old hull has
 # separate lips but no glazing. The symmetry plane is yawed by 2.48°.
 m,g=startmat('Kite • laminated shields','203a4b',.108,.417)
 coat=g.bsdf('162a40',.122,.491,Coat_Weight=.58,Coat_Roughness=.104)
 glass=g.wire(g.node('BsdfTransparent'),'b4c6da')
 thick=g.wire(g.node('Fresnel'),1.496)
 g.result(g.blend(g.madd(thick,.349,.638),glass,coat))
 if air:air.apply(m)
 H=Skin(obs,[3,4,6])
 d=Batch('Kite • forward armour seals and cleats',co)
 c=Batch('Kite • two curved pressurised shields',co)
 a=Batch('Kite • access handles and locks',co,bv=.0036)
 # Each row describes the unwrapped leading and trailing lips of a blister
 # with separate height, width and fore/aft location on the rails.
 def body(x,y,z):
  return V((.0909+.999051*x-.04351*y,y+.04351*x,z))
 def curve(t,angle,rear):
  ca=cos(angle);sa=sin(angle)
  swell=4*t*(1.-t)
  if rear:
   z0=4.032+.329*t
   z1=4.609+.339*t+.118*swell
   y=(-4.61+1.077*t)*ca+(-4.557+1.293*t)*(1.-ca)
   r=.534+.015*swell-.024*t
  else:
   z0=3.104+.502*t-.046*swell
   z1=3.401+.767*t+.166*swell
   y=(-7.109+1.546*t)*ca+(-6.96+1.285*t)*(1.-ca)
   r=.438+.084*swell+.016*t
  return body(r*sa,y,z0+ca*(z1-z0))
 T=np.linspace(.0,1.,57);U=np.linspace(-pi*.51,pi*.51,57)
 for rear in (False,True):
  c.rows([[curve(t,u,rear) for u in U] for t in T],m,wrap=False,sm=True)
  for v in (0.,1.):
   d.rope([curve(v,u,rear) for u in U],.044 if v else .036,p.sienna,11)
   d.rope([curve(.024+.95*v,u,rear) for u in U],.019,p.graphite,10)
   d.rope([curve(.029+.94*v,u,rear) for u in U],.009,p.steel,8)
  for sg in [-1.,1.]:
   d.rope([curve(t,sg*1.568,rear) for t in T],.059,p.sienna,10)
   d.rope([curve(t,sg*1.507,rear) for t in T],.021,p.black,8)
   d.rope([curve(t,sg*1.479,rear) for t in T],.012,p.steel,8)
   if rear:
    # Retain the narrow centre spine on the rear blister.
    if sg<0:
     c.rows([[curve(t,u,rear)+V((0.,0.,.009)) for u in np.linspace(-.279,.279,11)] for t in T],p.red,wrap=False,sm=True)
    d.rope([curve(t,sg*.272,rear) for t in T],.02,p.sienna,10)
   for t in [.151,.743,.88]:
    q=curve(t,sg*1.561,rear)
    with a.xf(q,(0.,0.,.04351)):
     a.rounded((sg*.027,0.,.0),(.112,.127,.066),.018,p.grey,'YZ')
     a.rounded((sg*.081,0.,.0),(.019,.068,.038),.011,p.steel,'YZ')
     if t<.2:a.rounded((sg*.091,.0,.0),(.014,.036,.017),.004,p.ochre,'YZ')
 c.finish()
 # Pressure seals along the two moving doors. Short traces stop before
 # the top fairing. The port and starboard units retain their saved UVs.
 for s in (-1,1):
  for e in [-.293,.216]:
   start=body(1.91*s,e,1.01);end=body(1.2*s,e+.421,3.29)
   H.line(d,s,(start.y,start.z),(end.y,end.z),.014,p.graphite,.002,.05)
  for y in [-2.153,-1.984,.834,.967]:
   for i in range(11):
    z=.983+.198*i
    H.button(d,s,y+.04351*1.81*s+.215*(z-1.),z,.014,p.steel,.005)
  for y,z,w,h in [(-4.03,1.516,.639,.499),(-4.122,2.899,.433,.239),(-5.124,1.854,.972,.447),(-5.18,2.436,.367,.177)]:
   v=y+.054*s
   H.rim(d,s,v,z,w,h,.0097,p.graphite,.004,.036)
   H.line(d,s,(v-.29*w,z+h*.308),(v+.29*w,z+h*.308),.009,p.fog,.008,.028)
   for j in [-1,1]:H.button(d,s,v+.361*w*j,z,.019,p.grey,.004)
  for j in range(11):
   y=-5.086+.047*j+.056*s
   H.line(d,s,(y,2.718),(y+.026,2.897),.017,p.black,.004,.023)
   H.line(d,s,(y+.005,2.718),(y+.031,2.882),.006,p.fog,.019,.023)
  for j in range(17):
   H.button(d,s,-6.05+.156*j+.06*s,1.372+.175*j/17,.0177,p.steel,.005)
  # Fixed optical housings and the gimbals under the chin.
  with d.xf(body(s*.739,-7.008,1.003),(pi/2,0.,.04351)):
   d.band((0.,0.,.032),.108,.139,.143,p.graphite,36)
   d.cyl((0.,0.,.171),.088,.183,p.steel,28,True,.07)
   d.band((0.,0.,.242),.039,.069,.198,p.black,28)
   for j in range(7):d.cyl((0.,0.,.226+.026*j),.073,.013,p.steel,24)
   for k in [.428,1.453,1.676]:
    d.cyl((0.,0.,k),.048,.058,p.graphite,24)
    d.cyl((0.,0.,k+.013),.051,.009,p.grey,24)
   d.band((.0,.0,1.803),.026,.044,.089,p.steel,24)
   d.cyl((.0,.0,1.827),.028,.012,p.black,24)
  # Tapered rims on the dorsal launch pods. The remainder is painted.
  with d.xf(body(s*1.566,-3.105,6.319),(pi/2,0.,.04351)):
   d.band((.0,.0,.0),.129,.196,.097,p.grey,48)
   d.cyl((.0,.0,.041),.139,.018,p.black,40)
   for j in range(4):
    d.hoop((.0,.0,-.096-.03*j),.193,.013,p.graphite,40,7)
   d.hoop((0.,0.,.049),.163,.014,p.alloy,40,7)
  # Panel lines follow the real break between spars and upper wing skin.
  for u in [2.916,3.017,4.779,6.989,7.083]:
   top=body(s*u,-.718+(u-2.89)*.637,4.);bottom=body(s*u,3.413+(.211*u),4.)
   H.line(d,3,top.xy,bottom.xy,.0087,p.grey,.002,.05)
   for j in range(13):
    y=top.y+.183*j
    H.button(d,3,top.x*(1-j/15)+bottom.x*j/15+.034*s,y,.013,p.grey,.003)
  for v in [.561,1.492]:
   H.line(d,3,body(s*3.02,v,0.).xy,body(s*6.988,v+1.04,0.).xy,.008,p.fog,.003,.053)
  # The wing stations are visible from both above and below. A continuous
  # thin smoked shell overlaps the stepped, nearly spherical UV cage.
  with d.xf(body(s*8.366,2.196,2.4186),(pi/2,0.,.04351)):
   d.oval((.0,.0,.0),(.667,.666,.676),p.glass,64,36)
   for k in [0.,.966,2.18]:
    with d.xf(r=(.0,.0,k)):
     d.rope([(.673*sin(t),.0,.681*cos(t)) for t in np.linspace(.0,tau,84)],.022 if k!=pi else .014,p.grey if k else p.fog,9)
   for z,r in [(0.,.672),(.409,.54),(-.409,.54)]:
    d.hoop((0.,0.,z),r,.025,p.steel,52,8)
   d.cyl((.0,.0,.629),.217,.091,p.fog,36)
   d.cyl((.0,.0,.683),.146,.023,p.graphite,32)
   d.hoop((.0,.0,.695),.112,.014,p.steel,30,8)
   d.oval((.0,.0,.694),(.089,.089,.046),p.dark,28,10)
   for j in range(8):
    with d.xf(r=tau*j/8):d.cyl((.174,0.,.677),.014,.012,p.steel,10)
  with a.xf(body(.738*s,-6.716,1.),(pi/2,0.,.04351)):
   a.hoop((0.,0.,.249),.465,.013,p.grey,52,8)
   a.hoop((0.,0.,.384),.358,.016,p.steel,52,8)
   for j in range(21):
    with a.xf(r=tau*j/21):
     a.rod((.356,.0,.373),(.369,.0,.397),.014,p.grey,8)
  for k in range(4):
   v=-4.076+.145*k
   H.line(d,s,(v,.981),(v+.077,1.26),.019,p.black,.002,.025)
   H.line(d,s,(v+.013,.978),(v+.09,1.262),.007,p.fog,.018,.022)
  # A serviceable set of broad short skids. Small running lights sit in
  # the nose armour, separate from the dark blue optical surface.
  q,k=H.hit(s,-6.248+.046*s,2.377)
  if q is not None:
   with a.xf(q):
    a.rounded((0.,0.,0.),(.086,.173,.069),.031,p.black,'YZ')
    a.rounded((.044*s,0.,0.),(.017,.126,.039),.013,p.ruby if s<0 else p.blue,'YZ')
 a.finish();d.finish()

