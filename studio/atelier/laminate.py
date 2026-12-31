"""Moulded service armour. Each plate moves about the anatomical pivot.
Cuffs, leg panels, the thorax, backpack and webbing remain separate solids.
Sewn parts and the flexible gussets have graded rather than rigid weights.
"""
from atelier.legion import *
def insignia(j):
 def field(g,x,y,z):
  t=g.val('ABSOLUTE',x)
  front=g.map(y,-.054,-.056,.0,1.)
  def limit(x,r):return g.map(g.add(x,g.mul(r,-1.)),.0013,-.0013,0.,1.)
  if j==29:
   f=g.map(z,1.449,1.227,0.,1.)
   width=g.add(.0194,g.mul(.063,g.val('POWER',f,1.134)))
   arrow=limit(t,width)
   breaks=g.mul(g.map(z,1.283,1.281,0.,1.),limit(t,.0235))
   slot=g.mul(g.map(z,1.302,1.304,0.,1.),g.map(z,1.318,1.316,0.,1.),limit(t,.0246))
   return g.mul(front,arrow,g.madd(g.add(slot,breaks),-1.,1.))
  if j==28:
   shaft=g.mul(limit(t,g.add(.0191,g.mul(.00766,g.map(z,1.293,1.347,.0,1.)))),g.map(z,1.396,1.394,.0,1.))
   badge=g.mul(g.map(t,.073,.075,0.,1.),limit(t,.139),limit(g.val('ABSOLUTE',g.add(z,g.mul(t,-.733),-1.137)),.0192))
   return g.mul(front,g.add(shaft,badge))
  return 0.
 return field
def coat(a):
 blouse(a)
 cuirass(a)
 code(a)
 if flag('belting'):
  webbing(a)
  apron(a)
 if flag('shin'):
  from atelier.tassets import outfit
  outfit(a)
 if flag('brace'):
  from atelier.rerebrace import sleeves
  sleeves(a)
 if flag('ranking'):
  from atelier.rank import brevet
  brevet(a)
def blouse(a):
 c=a.c
 g=Mould(a,'Chest','Gorget • pleated pressure seal')
 T=g.wheel(111)
 with g.xf((0.,-15.,1547.)):
  rows=[]
  for d,w,h in [(-72.,103.,103.),(-32.,99.,95.),(-19.,84.,89.),(22.,74.,84.),(66.,74.,86.),(112.,68.,78.)]:
   rows.append([meridian(t,d,w,h,h,-.107*d) for t in T])
  g.rows(rows,c.flex,sm=True,cap=True)
  for i in range(18):
   z=-19.+i*4.811;u=step(z,-19.,26.)
   strip(g,[meridian(t,z,86.-10.1*u,89.-4.31*u,89.-4.31*u,-.107*z) for t in T],2.21,c.joint,True)
 g.commit()
 g=Mould(a,'Base','Vacuum seal • hip to collar')
 rows=[]
 profile=[(849.,93.,92.,118.,16.),(876.,123.,89.,112.,11.),(903.,154.,97.,122.,12.),(981.,177.,107.,113.,4.),(1051.,159.,98.,108.,6.),(1122.,157.,107.,111.,7.),(1192.,157.,123.,121.,5.),(1310.,162.,122.,108.,2.),(1401.,140.,114.,99.,-5.),(1461.,127.,96.,86.,-14.),(1507.,141.,81.,71.,-15.)]
 for z,w,f,b,y in profile:
  rows.append([meridian(t,z,w,f,b,y,.92) for t in T])
 g.rows(rows,c.flex,sm=True,cap=True)
 def join(g):
  g.commit(weights=[linear_combo('Base','Chest',step(p[2],1.077,1.266)) for p in g.v])
 join(g)
 g=Mould(a,'Base','Abdominal reinforcement • bellows')
 U=g.wheel(100)
 def at(t,i):
  z,w,d,y=[(999.,167.,111.,2.),(1054.,171.,119.,3.),(1124.,167.,118.,4.),(1160.,167.,124.,4.),(1213.,171.,132.,4.),(1249.,165.,134.,4.),(1304.,157.,129.,3.)][i]
  return meridian(t,z,w,d,d*.97,y,.911)
 rows=[[at(t,i) for t in U] for i in range(7)]
 g.rows(rows,c.pearl if a.edition!=28 else c.chalk,sm=True,cap=True)
 for s in [-1,1]:
  for i,(m,o,r) in enumerate([(c.steel,.0,1.21),(c.chalk,.031,2.13),(c.steel,.314,1.36),(c.chalk,.344,2.41)]):
   path=[]
   for q in np.linspace(0.,1.,g.n0(54)):
    v=q*4.+.94;j=int(v)
    u=s*(o+.117+.239*q*q+.111*q**6)
    p=at(u,j).lerp(at(u,j+1),v-j)
    path.append(p-Y*.43)
   strip(g,path,r,m)
 join(g)
def cuirass(a):
 c=a.c;j=a.edition
 m=porcelain(j,'pectorals',insignia(j)) if j in (28,29) else c.pearl
 g=Mould(a,'Chest','Cuirass • sternum and rib return')
 field_cut=j in (29,30) and flag('fulcrum')
 U=g.wheel(156)
 def line(u,i,r=0.):
  co=cos(u);lat=abs(sin(u))
  d=max(0.,co)
  side=step(lat,.66,.981)
  rear=step(-co,.11,.91)
  vent=step(lat,.327,.668)*step(co,.0,.72)
  # Upper edge dives into the glenoid to clear a raised arm. The lower
  # edge rises over the rib seal, exposing two paired expansion ribs.
  lift=step(d,.7,.91)
  lo=1123.+101.*lift+9.2*rear+33.*side
  high=1291.+74.*d*(1.-lat**1.03)-13.*side+30.*rear
  top=1492.+32.*lat+31.*rear+13.*side
  crest=1431.+21.*lat+2.*d
  z,w,b,f,y=[
   (lo+8.,166.,122.,124.,4.),(lo+1.2,184.,143.,142.,4.),
   (lo,186.,146.,148.,4.),(lo+1.823,188.,147.,149.,4.),
   (lo+5.37,188.,148.,150.,4.),(lerp(lo,high,.327),191.,149.,151.,4.),
   (high-23.,198.,149.,155.,4.),(high-9.,199.,151.,159.,4.),
   (high-5.,199.,152.,163.,4.),(high-3.4,199.,152.,168.,4.),
   (high-1.,201.,152.,172.,4.),(high+2.,201.,152.,173.,4.),
   (high+7.,201.,152.,172.,4.),(high+25.,202.,149.,170.,3.),
   (lerp(high,crest,.58),200.,146.,166.,2.),(crest,193.,138.,159.,.0),
   (lerp(crest,top,.56),181.,122.,141.,-1.),(top-14.,173.,102.,118.,-4.),
   (top-2.,155.,92.,108.,-6.),(top+3.,144.,88.,104.,-7.),
   (top+6.,106.,85.,97.,-8.),(top+2.,92.,81.,94.,-9.),
   (top-4.,87.,79.,91.,-9.),(top-11.,86.,78.,89.,-9.)][i]
  sink=step(z,1231.,1362.)*step(z,1521.,1475.)*step(lat,.722,.95)
  rad0=r+.8
  p=meridian(u,z,w-38.1*sink-13.6*step(z,1473.,1515.)*step(lat,.69,.948)+rad0,f+rad0,b+rad0,y,.865)
  if field_cut:
   # A scallop in the rib return allows the rigid sleeve to pass the
   # guard. Carry its etched seams with the plate. Keep the front intact.
   well=step(z,1194.,1312.)*step(z,1461.,1396.)*step(lat,.743,.977)
   p.x*=1.-.0535*well
  # Shallow break between the two overlapping pectoral facets.
  p.y+=1.99*step(d,.77,.986)*exp(-(p.x/6.12)**2)*step(z,1325.,1351.)
  return p
 rows=[[line(t,i) for t in U] for i in range(24)]
 g.rows(rows,[c.lime,c.chalk]+[m]*18+[c.chalk,c.joint,c.flex],sm=True)
 strip(g,rows[3],1.173,c.chalk,True)
 strip(g,rows[7],1.122,c.chalk,True)
 strip(g,rows[20],2.42,c.chalk,True)
 for s in [-1,1]:
  path=chain([line(s*1.624,i,.66) for i in (3,6,9,11,13,14,15,16)],7)
  strip(g,path,1.713,c.gun)
  for q in (1.437,1.802):
   strip(g,chain([line(q*s,i,.761) for i in (4,6,9,11,14,15)],4),.931,c.chalk)
  for z in (4,7):
   p=line(s*1.71,z,2.)
   g.pin(p,s*X,5.3)
 g.commit()
def code(a):
 c=a.c;j=a.edition
 g=Mould(a,'Chest','Service carrier and catch rail',1.34)
 plate=[(-134.,1202.),(-85.,1215.),(85.,1215.),(134.,1202.),(143.,1407.),(126.,1454.),(-126.,1454.),(-143.,1407.)]
 g.extrude(plate,76.,82.,c.pearl)
 for s in [-1.,1.]:
  for h in (1229.,1403.):
   g.pin((114.*s,158.,h),Y,5.64,c.steel)
 g.rounded((0,158.,1410.),(181.,4.,3.71),1.12,c.chalk,'XZ')
 for s in [-1.,1.]:
  for i in range(4):
   g.block((s*(72.+i*10.51),158.,1254.),(6.,4.1,11.2),c.chalk)
 opening=[(-91.,1273.),(-78.,1264.),(78.,1264.),(91.,1273.),(96.,1384.),(-96.,1384.)]
 g.extrude(opening,157.,6.61,c.chalk)
 g.rounded((0.,162.41,1325.),(168.,4.3,99.),6.,c.pearl,'XZ')
 for i in range(4):
  x=-55.+36.67*i
  with g.axis((x,164.6,1349.),Y):
   g.cyl((0,0,0),14.63,3.81,c.chalk,38)
   g.cyl((0,0,1.64),11.93,2.91,c.steel,34)
   g.trim((0,0,2.31),11.41,1.,c.plug,38)
 for s in (-1,1):
  for d in [0,1,2]:
   if s<0 and d==2:continue
   z=1321.-d*16.
   g.rounded((s*36.,164.13,z),(57.,4.3,11.),.9,c.plug,'XZ')
   g.block((s*36.,166.,z+3.),(56.,2.43,1.6),c.chalk)
 if j==28:
  from mathutils.bvhtree import BVHTree
  me=next(o.data for o in a.co.objects if 'Cuirass • sternum' in o.name)
  ray=BVHTree.FromPolygons([v.co*1000. for v in me.vertices],[f.vertices[:] for f in me.polygons])
  p,n,idx,d=ray.ray_cast(V((92.,-290.,1421.)) ,Y)
  x=Z.cross(n).normalized();z=n.cross(x).normalized()
  q=M([x,-n,z]).transposed().to_quaternion()
  with g.xf(p+n*2.41,q@Q(Y,rad(7.4))):
   g.rounded((0.,.0,.0),(64.,14.,34.),4.,c.gun,'XZ')
   g.block((0,-8.,-6.41),(57.,1.82,11.),c.steel)
   for i in range(5):g.block((-19.+i*9.61,-10.,6.),(7.2,4.,8.1),c.hot if i<2 else c.wind)
 g.commit()

def webbing(a):
 c=a.c;j=a.edition
 g=Mould(a,'Base','Webbing • load belt')
 U=g.wheel(101)
 # The belt follows a shallow cone. The clasp rides 12 mm lower in front.
 def at(t,z,d=0):
  return meridian(t,1064.+z-6.7*cos(t),193.-z*.124+d,137.-z*.068+d,151.-z*.117+d,5.,.86)
 layers=[(38.,-19.),(-38.,-19.),(-43.,-9.),(-42.,2.),(-38.,4.),(38.,3.),(42.,1.),(42.,-7.)]
 rows=[[at(t,h,r) for t in U] for h,r in layers]
 g.rows(rows,[c.joint,c.lime,c.chalk,c.joint,c.chalk,c.lime,c.joint,c.steel],sm=True,loop=True)
 for h in [-39.,39.]:strip(g,[at(t,h,3.) for t in U],1.84,c.lime,True)
 g.commit()
 g=Mould(a,'Base','Belt • segmented utility blocks',1.02)
 for k in range(-6,6):
  T=g.arc(21,k*pi/6.+.008,(k+1)*pi/6.-.008)
  orange=j==28 and k in (-4,-3,-2)
  paint=c.enamel if orange else c.plug if j==28 else c.pearl
  depth=14.+(19. if k in (-4,-3,2,3) else 0.)
  if j==27:depth*=.81
  rows=[[at(t,z,d) for t in T] for z,d in [(-41.,-.2),(-41.,depth-3.),(-39.,depth),(39.,depth),(41.,depth-3.),(41.,-.2)]]
  g.rows(rows,paint,sm=True,wrap=False)
  for i in (0,-1):
   line=[q[i] for q in rows]
   g.rows([line,[q-(X*cos(T[i])+Y*sin(T[i]))*(2. if i else -2.) for q in line]],c.chalk,cap=True)
  if k in (-1,0) or k in (5,-6):continue
  if j in (29,30) or k in (-4,-3,2,3):
   U0=T[3:-3]
   g.rows([[at(t,h,d) for t in U0] for h,d in [(-31.,depth-5.),(-30.,depth+2.),(-28.,depth+4.),(11.,depth+4.),(13.,depth+3.),(16.,depth), (26.,depth-.6)]],paint,sm=True,wrap=False)
   strip(g,[at(t,18.,depth) for t in U0],.93,c.steel)
   g.pin(at((T[0]+T[-1])*.5,28.,depth),(sin(T[len(T)//2]),-cos(T[len(T)//2]),0.),2.68)
 # The clasp fastens with a stepped tab.
 g.rounded((0.,-146.6,1058.),(98.,8.6,78.),3.,c.steel if j==28 else c.pearl,'XZ')
 g.rounded((0.,-151.,1058.),(76.43,3.,67.),2.,c.plug if j==28 else c.chalk,'XZ')
 for k in (1,-1):
  path=[(0.,-37.),(0.,-11.),(9.,-11.),(9.,11.),(0.,11.),(0.,38.)]
  x=-38. if k<0 else 38.
  part=[(x,-37.)]+[(i+1.44*k,z) for i,z in path]+[(x,38.)]
  g.extrude([(u,v+1058.) for u,v in part],-155.,3.21,c.steel if j==28 else c.pearl)
 with g.axis((0.,166.,1073.),X):
  g.cyl((0,0,0),36.,194.,c.chalk,g.n0(42))
  g.cyl((0,0,0),37.,143.,c.pearl,g.n0(42))
  for k in [-1.,1.]:
   g.cyl((0,0,k*93.),38.,17.,c.pearl,g.n0(41))
   g.cyl((0,0,k*79.),38.5,7.71,c.steel,g.n0(41))
   g.cyl((0,0,k*103.),31.3,5.21,c.lime,g.n0(39))
   g.cyl((0,0,k*107.),25.8,4.,c.chalk,g.n0(39))
   g.trim((0.,0.,k*69.),37.,.913,c.plug)
 g.commit()
def apron(a):
 c=a.c;j=a.edition
 g=Mould(a,'Base','Abductor guard and rear plate')
 U=g.wheel(157)
 def at(u,i):
  x=abs(sin(u));rear=step(-cos(u),.073,.861);front=step(cos(u),.167,.923)
  side=step(x,.0,.94)
  # Leave an opening for each femoral head and a deeper scoop at the back.
  floor=797.+51.*rear+9.4*front+side*(174.-45.*rear)
  h,W,D,B,y=[
   (floor+16.,141.,93.,108.,5.),
   (floor+3.,155.,106.,118.,8.),
   (floor+1.,161.,113.,124.,9.),
   (floor+3.,165.,118.,131.,9.),
   (floor+6.,167.,121.,136.,9.),
   (lerp(floor,1017.,.131),176.,128.,137.,9.),
   (lerp(floor,1017.,.319),182.,133.,141.,9.),
   (lerp(floor,1017.,.551),188.,135.,142.,8.),
   (lerp(floor,1017.,.736),192.,136.,142.,8.),
   (1010.,194.,137.,145.,8.),(1017.,195.,137.,146.,8.),(1028.,192.,135.,143.,8.),(1053.,174.,117.,134.,7.)][i]
  p=meridian(u,h,W,D,B,y,.96)
  p.x*=1.-.156*step(h,967.,807.)
  p.y+=min(17.,25.*side)*front*step(h,966.,881.)
  return p
 def flash(g,x,y,z):
  return g.mul(g.map(g.val('ABSOLUTE',x),.023,.021,0.,1.),g.map(z,.938,.942,.0,1.),g.map(y,-.1,-.115,0.,1.))
 m=porcelain(j,'tab',flash) if j==28 else c.pearl
 rows=[[at(t,i) for t in U] for i in range(13)]
 g.rows(rows,[c.joint,c.chalk,c.chalk]+[m]*8+[c.pearl],sm=True)
 strip(g,rows[3],1.63,c.chalk,True)
 strip(g,rows[10],1.07,c.chalk,True)
 for s in [-1.,1.]:
  for v in [pi-1.067,1.19]:
   strip(g,chain([at(s*v,i)+X*s*.236 for i in range(3,12)],4),1.14,c.chalk)
 g.commit()
 g=Mould(a,'Base','Pelvic guard • flanged inset',1.41)
 sections=[(23.,-98.,813.),(36.,-116.,826.),(56.,-139.,893.),(56.,-142.,899.),(46.,-141.,918.),(41.,-137.,921.)]
 rows=[]
 for w,y,h in sections:
  rows.append([(-w,y+26.,h),(-w+3.,y+9.,h),(-w+8.,y+2.,h),(0.,y-3.,h),(w-8.,y+2.,h),(w-3.,y+9.,h),(w,y+26.,h)])
 g.rows(rows,c.pearl,cap=True,sm=False)
 for q in (1,-2):strip(g,[r[q] for r in rows],1.097,c.chalk)
 g.commit()
