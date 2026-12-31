"""Brow vault, optical glass, floating jaw and two filter bodies.
Dimensions in millimetres in the neutral, unposed space of the wearer.
The visor is the negative space between the rolled edges of two castings.
"""
from atelier.legion import *
from atelier.protocol import sample
def markings(j):
 def val(g,x,y,z):
  # The crown stripe continues over the dome. The arrow is in negative
  # paint and stays straight in a head-on view across the bulged brow.
  def ax(t):return g.val('ABSOLUTE',t)
  def over(t,k,d=.00091):return g.map(t,k-d,k+d,0.,1.)
  def under(t,k,d=.00091):return g.map(t,k+d,k-d,0.,1.)
  def less(x,w):return under(g.add(x,g.mul(w,-1.)),0.)
  u=ax(x)
  if j==29:
   v=g.add(z,g.mul(g.add(y,.154),.281))
   wt=g.add(.032,g.mul(.021,over(v,1.814,.089)))
   band=less(u,wt)
   # Chevron, interrupted by a white vertical stroke.
   arrow=g.mul(less(u,g.madd(v,.646,-1.13725)),under(v,1.823))
   stem=g.mul(under(u,.0139),over(v,1.816))
   white=g.mul(over(v,1.76),under(v,1.873),g.add(arrow,stem),under(y,-.08))
   return g.mul(band,g.madd(white,-1.,1.,True))
  if j==27:
   # Splayed blue eyes. Three separate brush marks above each brow.
   h=g.add(z,-1.758)
   vane=g.add(u,g.mul(h,-.54))
   top=less(h,g.madd(u,.211,.066))
   side=g.mul(less(g.madd(h,-.043,.011),vane),less(vane,g.madd(h,.106,.0131)),over(h,.0),top)
   blade=g.mul(less(u,g.madd(h,-.086,.066)),less(g.madd(h,.137,.0428),u),over(h,.031),top)
   inside=g.mul(over(g.add(u,g.mul(h,-.303)),-.002),less(u,g.madd(h,.372,.00087)),over(h,.014),under(h,.042))
   i=g.add(g.mul(h,.491),u)
   sweep=g.mul(over(i,.070),under(i,.078),under(h,.037),over(u,.049),under(u,.066))
   return g.mul(under(y,-.066),g.add(side,blade,inside,sweep))
  if j==28:
   return g.mul(over(u,.037),under(u,.073),under(y,-.03),over(z,1.79))
  return 0.
 return val
def surface(u,z,width=115.,depth=139.,slip=0.):
 # Shot Y radii are deeper at the level of the filter block.
 return meridian(u,z,width+slip,depth+slip,122.+slip,-28.,.953)
def loft(g,U,spec,A,cap=True):
 return g.rows([[surface(u,*row) for u in U] for row in spec],A,sm=True,cap=cap)
def casque(a):
 j=a.edition;c=a.c
 g=Mould(a,'Head','Domed crown and rear rim')
 T=g.wheel(153)
 crown=porcelain(j,'vault',markings(j)) if j in (27,29) else c.pearl
 rows=[]
 for t in np.r_[[-.066,-.047,-.019],np.linspace(.011,pi*.4997,g.n0(48))]:
  r=cos(t)
  rows.append([meridian(u,1748.6+122.*sin(t)+6.*step(cos(u),.415,-.941),114.*r,135.2*r,125.*r,-28.,.972) for u in T])
 g.rows(rows,crown,sm=True,cap=True)
 # Return beneath the vault and its gasket.
 for r,h,d,ma in [(115.,-5.,4.,c.lip),(116.,.5,8.,c.enamel if j==27 else c.pearl),(115.,6.5,6.,crown)]:
  rows=[]
  for dr,dz in [(-3.,-d/2),(-.8,-d/2),(0.,1.-d/2),(0.,d/2-1.),(-.8,d/2),(-3.,d/2)]:
   rows.append([meridian(u,1741.13+6.*step(cos(u),.415,-.941)+h+dz+3.*sin(u)**2,r+dr,r+21.+dr,r+10.+dr,-28.,.962) for u in T])
  g.rows(rows,ma,sm=True,loop=True)
 g.commit()
 g=Mould(a,'Head','Crown rib and top catch',.814)
 with g.xf((0,-28.,1748.6)):
  for n,y0,y1,r,k,ma in [(0,.516,1.871,123.,13.,c.pearl),(1,.593,1.847,128.,9.41,c.chalk)]:
   rows=[]
   for t in g.arc(46,y0,y1):
    y=-cos(t)*(135.2 if t<pi/2 else 125.)
    z=sin(t)*122.+6.*step(cos(t),.415,-.941)
    rows.append([(x*w,y-cos(t)*h,z+sin(t)*h) for x,w,h in [(-1,k,-4.),(-1,k,r-117.),(1,k,r-117.),(1,k,-4.)]])
   g.rows(rows,ma,sm=False,cap=True)
  if j in (27,28):g.block((0,-107.,73.),(21.,11.,28.),c.pearl,(-.539,0.,0.))
 g.commit()
 # True recessed dark shell. The black T is left exposed only in front.
 g=Mould(a,'Head','Optical wrap')
 loft(g,T,[(1612.,49.,129.),(1623.,55.,135.),(1651.,65.,139.),(1662.,64.,139.),(1674.,81.,139.),(1685.,108.,139.),(1693.,111.8,139.),(1738.,112.,138.),(1747.,111.,134.)],c.jet)
 g.commit()
 # Rear cap, collar and rounded return. Same side flange as in the kit.
 g=Mould(a,'Head','Nape and ear cutouts')
 U=g.arc(114,1.074,tau-1.074)
 rows=[]
 for z,w,d,B in [(1577.,92.,121.,114.),(1581.,101.,127.,135.),(1589.,106.,129.,145.),(1602.,113.,130.,150.),(1613.,113.,129.,147.),(1624.,107.,128.,141.),(1627.,103.,128.,134.),(1632.,111.,131.,145.),(1663.,111.,138.,147.),(1674.,112.,133.,145.),(1678.,114.,136.,149.),(1694.,114.,139.,147.),(1701.,114.,139.,137.),(1736.,116.,137.,132.),(1742.,114.,137.,127.)]:
  rows.append([meridian(u,z+6.31*max(0.,-cos(u)),w,d,B,-28.,.947) for u in U])
 g.rows(rows,c.pearl,wrap=False,sm=True)
 for i in (6,9,12):strip(g,rows[i],.861,c.chalk)
 g.commit()
 g=Mould(a,'Head','Rear service tab',.97)
 rows=[]
 for z,w,y in [(1623.,23.,112.),(1627.,24.,112.),(1645.,25.,123.),(1680.,31.,126.),(1701.,34.,123.),(1714.,31.,116.),(1738.,24.,108.),(1744.,17.,101.)]:
  rows.append([(-w,y-32,z),(w,y-32,z),(w,y,z),(-w,y,z)])
 g.rows(rows,c.pearl,cap=True)
 with g.axis((0.,119.,1713.),Y):
  for d,r,h,m in [(-5.,25.,10.,c.chalk),(0.,23.,7.,c.pearl),(4.,19.,3.,c.chalk),(5.,17.,3.,c.pearl)]:
   g.cyl((0,0,d),r,h,m,g.n0(52))
  g.block((0.,-.81,6.7),(35.,1.423,1.26),c.steel)
 g.commit()
 # Side sections span the opening between the rear cap and cheek.
 cheeks(a)
 airway(a)
 if j in (27,28):
  from atelier.pauldron import prepare
  prepare(a)
def cheeks(a):
 c=a.c;j=a.edition;g=Mould(a,'Head','Cheek • left and right')
 def dash(h,x,y,z):
  x=h.val('ABSOLUTE',x)
  t=h.add(z,h.mul(x,-.39))
  return h.add(h.map(t,1.675,1.677,0.,1.),h.map(x,.024,.022,0.,1.))
 paint=porcelain(j,'brow',dash) if j==27 else c.pearl
 for s in (-1,1):
  def xy(t,z,dr=0):
   # The sides of the vertical slot narrow toward the breather.
   inner=.049+.114*sat((z-1644.)/77.)**1.17
   u=s*(inner+(1.024-inner)*t)
   w=116.-3.76*step(z,1683.,1643.)+5.3*step(z,1621.,1581.)
   d=144.+7.3*step(z,1651.,1572.)
   p=surface(u,z,w,d,dr)
   p.y+=25.43*step(t,.147,.701)*step(z,1690.,1651.)+1.*step(t,.801,.996)
   p.y+=step(z,1651.,1591.)*25.46*step(t,.946,.54)
   return p
  U=g.arc(56)
  rows=[]
  for j0,h0 in enumerate((0.,.104,.18,.29,.34,.397,.45,.5,.56,.621,.71,.813,.912,.975,.993,1.)):
   line=[]
   for t in U:
    top=1701.6+26.33*t**1.5 if j==27 else 1718.1-25.61*t**1.6
    z=lerp(1592.-8.*t,top,h0)
    line.append(xy(t,z,0. if j0!=15 else -.74))
   rows.append(line)
  g.rows(rows,paint,wrap=False,sm=True,rev=s<0)
  lip=rows[-1]
  edge=[q.lerp(V((0,-28.,q.z)),.114) for q in lip]
  g.rows([lip,edge],c.chalk,wrap=False,sm=True,rev=s<0)
  strip(g,lip,1.81,c.enamel if j==27 else c.pearl)
  for t in (0,-1):
   side=[k[t] for k in rows]
   deep=[q.lerp(V((0,-28.,q.z)),.141) for q in side]
   g.rows([side,deep],c.chalk,wrap=False,sm=True,rev=(s>0)==(t==0))
   strip(g,side,1.13,c.chalk)
  # White upright, at the lateral edge of the visor.
  V0=g.arc(43)
  back=[]
  for z0,w,d in [(1591.,117.,145.),(1622.,119.,143.),(1652.,119.,142.),(1668.,117.,141.),(1696.,116.8,141.),(1727.,116.,140.),(1736.,116.,140.),(1742.,113.,137.)]:
   a0=.979+.08*step(z0,1696.,1658.)
   back.append([surface(s*lerp(a0,1.826,t),z0,w,d) for t in V0])
  g.rows(back,c.pearl,wrap=False,sm=True,rev=s<0)
  rim=[u[0] for u in back]
  g.rows([rim,[p.lerp(V((0,-28.,p.z)),.127) for p in rim]],c.chalk,wrap=False,rev=s>0)
  strip(g,rim,1.,c.pearl)
 g.commit()
 g=Mould(a,'Head','Ear plates and comm studs',.84)
 for s in (-1,1):
  rows=[]
  for z,y,h,x in [(1608.,-2.,34.,120.),(1615.,-3.,53.,125.),(1643.,-1.,64.,125.),(1667.,-2.,71.,127.),(1718.,-1.,59.,124.),(1728.,1.,38.,122.),(1735.,1.,23.,119.)]:
   rows.append([(s*(x-33.),y-h*.5,z),(s*x,y-h*.5,z),(s*x,y+h*.5,z),(s*(x-33.),y+h*.5,z)])
  g.rows(rows,c.pearl,rev=s<0,cap=True)
  with g.axis((123.*s,-5.,1701.),X*s):
   for d,r,t,m in [(-3.,26.,6.,c.chalk),(1.,24.,7.,c.pearl),(5.,21.,3.,c.chalk),(6.,19.,3.,c.pearl)]:
    g.cyl((0,0,d),r,t,m,g.n0(53))
   for i in range(3):
    g.block((0.,(i-1)*7.,7.94),(26.,4.,2.13),c.chalk)
    g.block((0.,(i-1)*7.,8.96),(21.,1.763,.33),c.steel)
  g.block((s*126.,-4.,1656.),(3.,34.,29.),c.chalk)
  for i in range(5):g.block((s*127.,-17.+i*6.4,1657.),(4.41,3.3,22.6),c.pearl)
  for z in (1634.,1724.):g.pin(((126.8 if z<1700. else 123.)*s,-13.,z),X*s,2.391)
 g.commit()
def airway(a):
 c=a.c;j=a.edition
 g=Mould(a,'Head','Bell and cheek tubes')
 U=g.wheel(113)
 loft(g,U,[(1557.,56.,89.),(1564.,79.,103.),(1577.,94.,111.),(1595.,101.,112.),(1628.,82.,107.)],c.joint)
 g.commit()
 # The flange under the lens is a second casting. Three rows are
 # recessed under it and support the individual vanes of the inlet.
 g=Mould(a,'Head','Filter bridge • ribbed air scoop')
 def bridge(g,x,y,z):
  return g.mul(g.map(g.val('ABSOLUTE',x),.016 if j==27 else .0089,.015 if j==27 else .0077,0.,1.),g.map(z,1.56,1.577,0.,1.))
 jaw=porcelain(j,'mandible',bridge) if j in (27,29) else c.pearl
 T=g.arc(102,-1.,1.)
 def mand(u,i):
  t=abs(u);v=t**1.423
  a=1656.3-46.1*v
  back=28.11*t**2.18+5.1*step(t,.18,.956)
  lower=1546.+5.031*t**2
  h=[(56.,-131.,lower+3.),(57.,-145.,lower),(58.,-155.,lower+2.),
     (62.,-164.,lower+9.),(67.,-172.,lower+17.),(71.,-177.5,lower+24.),
     (75.,-180.3,lerp(lower+24.,a-18.,.58)),(78.,-179.6,a-18.),(78.,-179.6,a-16.),
     (78.,-176.,a-14.),(78.,-175.4,a-1.),(78.,-178.7,a-.2),
     (78.,-178.8,a+1.81),(71.,-173.6,a+7.),(69.,-141.7,a+6.)][i]
  width,y,z=h
  b=1. if i>=7 else (1.436 if i<=4 else 1.24)
  return V((width*u,y+b*back,z))
 rows=[[mand(t,i) for t in T] for i in range(15)]
 g.rows(rows,[c.lime,c.lime,jaw,jaw,jaw,jaw,jaw,jaw,c.chalk,c.lime,c.chalk,jaw,jaw,jaw],wrap=False,sm=True)
 for i in (0,-1):
  line=[row[i] for row in rows]
  g.rows([line,[q+Y*31. for q in line]],c.pearl,wrap=False,sm=True,rev=i==0)
 for z in (7,12):strip(g,rows[z],.834,c.chalk)
 for u in [-.82,-.613,-.384,-.155,.155,.384,.613,.82]:
  g.rod(mand(u,8)+Y*2.,mand(u,12)+Y*1.4,1.65,c.chalk,12)
 g.commit()
 # The filters are seated in two U-section side tubes which lift
 # around the user's jaw on both sides, up to the nape bearing.
 g=Mould(a,'Head','Jaw tubes • sprung return')
 def tube(v,u,d=0.):
  x,y,z,r,w=path[v]
  return V((x,y,z))+(A[v]*cos(u)*(r+d)+B[v]*sin(u)*(w+d))
 for s in [-1,1]:
  h=[(41.,-162.,1560.,18.,18.),(43.,-157.,1561.,21.,21.),(49.,-144.,1566.,29.,29.),
     (63.,-121.,1577.,37.,35.),(84.,-90.,1584.,38.,37.),(96.,-57.,1594.,36.,35.),
     (100.,-25.,1600.,34.,33.),(98.,12.,1600.,32.,32.),(87.,53.,1598.,31.,31.),
     (63.,80.,1597.,31.,31.),(31.,97.,1597.,27.,32.),(0.,100.,1597.,26.,31.)]
  L=g.n0(10)
  ctr=chain([p[:3] for p in h],L)
  gauges=chain([(p[3],p[4],0.) for p in h],L)
  path=[];A=[];B=[]
  for i,p in enumerate(ctr):
   q0=ctr[max(i-1,0)];q1=ctr[min(i+1,len(ctr)-1)]
   t=(q1-q0).normalized()
   if i==len(ctr)-1:t=-X.copy()
   u=t.cross(Z).normalized()
   v=t.cross(u)
   if s<0:u.x*=-1;v.x*=-1
   A.append(u);B.append(v)
   path.append((p.x*s,p.y,p.z,*gauges[i][:2]))
  rows=[[tube(i,u) for u in g.wheel(52)] for i in range(len(ctr))]
  g.rows(rows,c.pearl,sm=True,rev=s<0)
  strip(g,rows[L],.942,c.chalk,True)
  for i in [L*4+2,L*7+1]:
   strip(g,rows[i],.617,c.chalk,True)
  # Nine narrow slotted recirculation ports.
  for i in range(9):
   v=round(L*(4.52+i*.2))
   strip(g,[tube(v,u+.026*i,.089) for u in np.linspace(-.42,.036,11)],1.91,c.steel)
  start=V(path[0][:3])
  ray=V((-.182*s,-.946,-.233)).normalized()
  with g.axis(start,ray):
   n=g.n0(52)
   g.lathe((0,0,0),[(16.,-13.),(21.,-7.),(22.,-4.),(21.,-2.),(20.,1.),(19.,2.)],c.pearl,n)
   g.cyl((0,0,2.),16.,4.,c.lip,n)
   g.band((0,0,5.),10.41,16.7,6.,c.joint,n)
   g.trim((0,0,8.),15.976,.963,c.gun)
   g.band((0,0,9.),10.21,14.,3.,c.lime,n)
   g.band((0,0,11.),9.7,12.66,2.,c.core,n)
   g.cyl((0,0,6.67),8.,8.3,c.steel,n)
   g.trim((0,0,11.),7.1,1.03,c.chalk,41)
   g.cyl((0,0,11.),5.41,1.,c.core,n)
   g.trim((0,0,11.6),3.11,.43,c.steel,24)
   for i in range(19):
    u=i*tau/19
    p=polar(u,16.61,3.)
    g.rod(p,p+Z*4.,.523,c.gun,7)
 g.commit()
 g=Mould(a,'Head','Vocoder • chin catch',.311)
 g.rounded((0.,-167.,1556.4),(44.,16.3,17.),3.6,c.pearl,'XZ')
 g.rounded((0.,-176.,1558.3),(33.,2.6,8.4),1.83,c.gun,'XZ')
 for u in range(9):g.block((-12.+u*3.,-177.91,1558.4),(1.,1.1,4.14),c.steel)
 g.block((0.,-164.,1547.),(38.,16.,4.),c.joint)
 g.commit()
