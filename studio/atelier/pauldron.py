"""Unit-specific equipment on a common helmet. Character references
27 and 28. The crown assembly is entirely separate from the optical shell."""
from atelier.legion import *
def tallies(g,p,dir,u,v,k=2,r=.57,h=12.):
 # Marks in groups of five. Break the fourth stroke in alternating runs.
 for j in range(k):
  for i in range(5):
   x=j*16.6+i*2.88
   p0=p+dir*x
   y=h*(1.+.061*sin(i*4.7+j*11.))
   if i==4:
    g.rod(p0-dir*14.+u*2.,p0+u*(y-2.),r,v,7)
   else:
    g.rod(p0-dir*.516,p0+u*y,r,v,7)
def prepare(a):
 if a.edition==27:rangegear(a)
 else:visor(a)
def rangegear(a):
 c=a.c
 g=Mould(a,'Head','Rangefinder • rotating yoke',.524)
 x=-137.
 with g.axis((x,-6.,1701.),-X):
  for d,r,h,m in [(-6.,19.,14.,c.lime),(1.,16.,8.,c.pearl),(4.,13.,5.,c.steel),(7.,11.,2.,c.plug)]:
   g.cyl((0,0,d),r,h,m,g.n0(43))
  g.pin((0,0,8.4),Z,6.17,c.chalk)
 g.rounded((x,-6.,1826.),(4.9,12.2,235.),.841,c.steel,'XY')
 g.rounded((x,-5.,1828.),(5.8,4.1,232.),.936,c.gun,'XY')
 g.rounded((x,-6.,1726.),(11.,22.,41.),2.,c.joint,'XY')
 g.rounded((x,-12.,1945.),(46.,43.,38.),3.,c.gun,'XZ')
 g.rounded((x,-20.,1950.),(42.,46.,16.),1.88,c.steel,'XY')
 g.extrude([(-125.,1957.),(-53.,1947.),(-67.,1934.),(-97.,1934.),(-118.,1920.)],-31.,32.,c.gun)
 g.extrude([(-118.,1952.),(-62.,1945.),(-71.,1938.),(-97.,1938.),(-111.,1929.)],-32.,35.,c.plug)
 for i in range(2):g.rounded((x,-44.,1948.-i*9.),(31.,2.,4.81),1.2,c.core,'XZ')
 with g.axis((x,-34.,1934.),-Y):
  g.cyl((0.,0.,.61),8.41,4.7,c.core,g.n0(32))
  g.trim((0.,0.,3.),7.769,1.16,c.gun,29)
  g.cyl((0.,0.,2.),4.311,3.1,c.wind,g.n0(23))
 g.commit()
 # Raised, mismatched welds around the lower return. Interleaved dabs
 # represent the heat-affected edge where another casting was joined on.
 g=Mould(a,'Head','Sealed seams • hybrid grille')
 from mathutils.bvhtree import BVHTree
 vs=[];fs=[]
 for ob in a.co.objects:
  if ob.type!='MESH' or not any(name in ob.name for name in ['Cheek','Filter bridge','Jaw tubes','Domed crown']):continue
  n=len(vs);verts=ob.data.vertices
  vs.extend([v.co*1000.-Z*13.8 for v in verts])
  fs.extend([tuple(n+j for j in t.vertices) for t in ob.data.loop_triangles])
 die=BVHTree.FromPolygons(vs,fs,all_triangles=True)
 def axis(p,r):
  hit,normal,i,d=die.ray_cast(p+r*430.,-r,522.)
  if hit is None:raise ValueError(tuple(p))
  if normal.dot(r)<0.:normal=-normal
  return hit,normal
 def seam(path,r):
  rows=[];ridge=[]
  R=random.Random(1231)
  for i,p in enumerate(path):
   p0,n=axis(p,r)
   tang=(path[min(i+1,len(path)-1)]-path[max(i-1,0)]).normalized()
   x=tang.cross(n).normalized()
   w=R.uniform(.89,1.18)
   p0+=x*R.uniform(-.386,.463)
   pts=[p0+x*(u*w)+n*(v*w) for u,v in [(-4.3,-1.32),(-3.62,.116),(-2.71,.34),(-2.32,1.08),(-1.11,1.38),(0.,1.14),(1.61,1.63),(2.17,.49),(2.73,.23),(4.,.112),(4.8,-1.23)]]
   if i:
    for k in range(10):
     idx=g.vid([rows[-1][k],rows[-1][k+1],pts[k+1],pts[k]])
     m=(burn if k<3 else light if k>6 else weld)
     g.face((idx,idx+1,idx+2,idx+3),m,True)
   rows.append(pts)
   if i%3==0:
    tang*=.614
    g.rope([pts[3]-tang,pts[4],pts[5]+tang,pts[6],pts[7]-tang],.374,light,6)
 burn=mat('Alloy • bronze temper','885436',.511,.321)
 weld=mat('Alloy • cooled weld','817674',.489,.649)
 light=mat('Alloy • blue heat','455b72',.561,.481)
 for s in [-1,1]:
  line=chain([(s*121.,-27.,1614.),(s*119.,-38.,1654.),(s*114.,-68.,1693.),(s*101.,-103.,1738.)],15)
  seam(line,X*s)
  path=chain([(s*101.,-99.,1585.),(s*84.,-135.,1591.),(s*73.,-147.,1600.),(s*55.,-159.,1607.)],9)
  seam(path,-Y)
  for j in range(3):
   for i in range(5):
    line2=[]
    for t in np.linspace(0.,1.,10):
     h=1774.+t*16.+2.14*sin(i*7.1+j)
     y=-84.+19.*j+3.51*(i if i<4 else -.4+t*4.)
     p,_=axis(V((s*112.,y,h)),X*s)
     line2.append(p+X*.21*s)
    strip(g,line2,.542,c.steel)
  # Small service ticks across the ear, clear of the rangefinder.
  tallies(g,V((s*128.26,-14.,1647.)),Y,Z,c.plug,2,.617,16.)
 g.commit()
def visor(a):
 c=a.c;g=Mould(a,'Head','Sun visor • orange return')
 orange=porcelain(28,'brim',True)
 tan=porcelain(28,'aged field plates',True)
 # Project a brim with a deeper prow over the centre slot. Both side
 # plates have a chamfered vertical face and a small bevel at the boot.
 T=g.arc(84,-1.,1.)
 def row(u,i):
  w=abs(u)
  front=-217.+81.*w**2.21
  back=-155.+73.*w**2.76
  h=1745.+17.*(1.-w)**.741
  z=1746.+41.*(1.-w)**.9
  x,y,l=[(99.,back,1745.),(108.,front,1745.),(108.,front-1.41,1747.3),(106.,front-1.,h+8.31),(105.,front+2.,h+11.13),(102.,lerp(front,back,.5),z+4.6),(97.,back,z+6.),(95.,back+9.,z+3.),(95.,back+11.,1748.)][i]
  return V((x*u,y,l))
 rows=[[row(u,i) for u in T] for i in range(9)]
 g.rows(rows,[c.gun]+[orange]*8,wrap=False,sm=True,loop=True)
 for i in (2,4):strip(g,rows[i],1.144,c.enamel)
 for i in (0,-1):
  side=[r[i] for r in rows];g.rows([side,[p-X*(6.31 if i else -6.31) for p in side]],c.enamel,cap=True)
 g.commit()
 g=Mould(a,'Head','Sun visor • cheek guards',.89)
 for s in (-1,1):
  profile=[(-159.,1660.),(-152.,1657.),(-98.,1669.),(-27.,1718.),(5.,1737.),(-3.,1751.),(-104.,1761.),(-145.,1750.)]
  g.extrude(profile,s*96.,s*15.,orange,'YZ')
  g.extrude([(-139.,1672.),(-106.,1679.),(-76.,1701.),(-60.,1747.),(-119.,1751.),(-135.,1744.)],s*110.,s*3.31,orange,'YZ')
  for y,z in [(-132.,1692.),(-91.,1727.)]:g.pin((s*113.4,y,z),s*X,3.471)
  g.beam((s*96.,-141.,1662.),(s*96.,-134.,1744.),5.,6.,c.gun)
  # The two outer sheets on top of the dome follow its changing normal.
  R=[]
  for theta in g.arc(39,.272,1.17):
   row=[]
   for rad0,r in [(.529,-3.),(.529,5.),(.282,5.),(.282,-3.)]:
    row.append((s*(114.+r)*sin(rad0)*cos(theta),-28.-(135.+r)*cos(rad0)*cos(theta),1748.6+(122.+r)*sin(theta)))
   R.append(row)
  g.rows(R,tan,sm=True,cap=True,rev=s<0)
  for phi in np.linspace(.49,.98,5):
   line=[]
   for w in np.linspace(.281,.527,13):
    line.append((s*119.6*sin(w)*cos(phi),-28.-140.6*cos(w)*cos(phi),1748.6+127.54*sin(phi)))
   strip(g,line,1.27,c.chalk)
  for i in [1,2]:strip(g,[row[i] for row in R],1.16,c.chalk)
 # Raised unit stencil over the centre.
 for x,z,w,d in [(-15.,1751.,14.,2.1),(-9.,1758.,2.1,14.),(-15.,1764.,11.,2.),(0.,1757.,2.41,16.),(8.,1755.,2.,9.),(15.,1751.,12.,2.),(16.,1763.,13.,2.)]:
  g.block((x,-218.86+.0051*x*x,z),(w,2.71,d),c.pearl,rad(x*.691))
 g.commit()
 g=Mould(a,'Head','Long and short range aerials',.83)
 p=V((-132.,-17.,1702.));q=V((-156.,-41.,1879.))
 g.rounded((-129.,-14.,1696.),(15.,39.,73.),2.,c.gun,'YZ')
 g.rounded((-137.,-16.,1702.),(16.,31.,51.),2.,c.steel,'YZ')
 with g.axis(p,q-p):
  g.lathe((0,0,0),[(11.,3.),(11.,43.),(6.,57.),(4.,68.),(2.61,173.),(3.83,181.)],c.gun,g.n0(26))
  for d in [38.,46.,58.,168.]:g.trim((0.,0.,d),4.10 if d>50 else 10.,1.,c.steel,23)
 g.rounded((131.,-14.,1739.),(34.,48.,107.),3.,c.lime,'YZ')
 g.rounded((127.,-24.,1788.),(36.,57.,61.),2.,c.pearl,'YZ')
 g.extrude([(107.,1807.),(150.,1821.),(151.,1788.),(111.,1773.)],-51.,53.,c.pearl)
 with g.axis((125.,-58.,1794.),-Y):
  for h,d,r,m in [(0.,26.,18.,c.steel),(7.,24.,16.,c.gun),(17.,11.,13.,c.core),(20.,8.,9.,c.glass)]:
   g.cyl((0,0,h),r,d,m,g.n0(41))
  g.trim((0.,0.,24.),11.3,1.41,c.lime,37)
  g.cyl((0.,0.,23.),3.1,3.,c.wind,18)
 g.rounded((148.,-14.,1735.),(4.71,43.66,92.),3.2,c.gun,'YZ')
 g.rounded((150.31,-13.,1754.),(3.16,31.66,38.),3.,c.core,'YZ')
 g.pin((151.,-13.,1756.),X,9.27,c.steel)
 for y in (-33.,4.8):g.block((150.,y,1733.),(2.5,2.1,62.8),c.plug)
 for i in range(3):
  g.block((150.,-18.,1705.+i*11.),(4.41,25.,5.71),c.chalk)
 for s in [-1,1]:
  for i in range(6):
   p=V((s*6.,-181.,1631.-i*8.7))
   q=V((s*(26.-1.336*i),-175.-i*.291,1617.-i*8.7))
   g.beam(p,q,2.8,3.1,c.gun)
 for s in [-1.,1.]:
  with g.axis((s*40.,-162.,1560.),(-.182*s,-.946,-.233)):
   g.band((0.,0.,1.),17.6,20.67,3.,orange,g.n0(58))
   g.trim((0.,0.,3.13),18.61,1.61,orange,59)
  g.pin((s*136.,-14.,1723.),(s,0.,0.),4.,c.steel)
 g.rounded((0.,-180.,1606.),(11.4,5.,67.),2.,c.lime,'XZ')
 g.commit()
