"""Protocol. New articulated casting from 33/01–03 and the sectional
measurements of #096 (albertomarun). Gold panels of the Senate period.
Axes live in metres, stock lists and the lathe are given in millimetres."""
from atelier.company import *
from math import exp
def flag(s):return s in sc().get('Variant','').split('+')
def mm(p):return V(p)*.001
def polar(t,r,z):return V((r*sin(t),-r*cos(t),z))
def plaque(n,color,r,wear=.45):
 n='Chancery  •  '+n
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,color,r,.94)
 p=g.node('Attribute',attribute_name='cut').outputs['Vector']
 x,y,z=g.xyz(p)
 low=g.noise(p,8.714,5,.637,.327)
 lake=g.noise(p,37.72,4,.71,.423)
 line=g.noise(g.vec('MULTIPLY',p,(.451,.671,2.99)),497.31,2,.631,.43)
 spot=g.noise(p,622.,2,.672,.137)
 metal=g.noise(g.vec('MULTIPLY',p,(1.33,.515,2.41)),1876.,3,.548)
 edge=g.node('NewGeometry').outputs['Pointiness']
 grime=g.add(g.map(edge,.468,.264,.0,.973),g.mul(lake,.479),g.mul(low,.417),g.mul(spot,.411),g.madd(g.map(z,.382,.112,.0,1.),.087,-.014))
 contact=g.mul(g.map(grime,.683,.966,0.,.849),wear)
 chips=g.map(g.add(g.mul(spot,.52),g.mul(line,.514),g.mul(lake,.232),g.mul(low,.212),g.mul(metal,.207)),1.06,1.11,.0,.77)
 chip=g.mul(chips,g.map(edge,.433,.486,.117,.83))
 base=g.tint(color,g.add(.957,g.madd(low,.197,-.061),g.madd(spot,.124,-.056)))
 base=g.mix(base,'724026',contact)
 base=g.mix(base,'352016',chip)
 spec=g.add(r,g.madd(low,.117,-.067),g.madd(lake,.246,-.112),g.madd(line,.176,-.087),g.madd(metal,.112,-.053),g.mul(contact,.376),g.mul(chip,.31))
 n1=g.bump(spot,.000028,.247)
 n1=g.bump(line,.000016,.228,n1)
 n1=g.bump(chip,.000082,.316,n1,invert=True)
 n1=g.bump(lake,.000163,.161,n1)
 g.result(g.bsdf(base,spec,g.add(.938,g.mul(contact,-.419),g.mul(chip,-.146)),n1,Coat_Weight=.247,Coat_Roughness=.169))
 return m
class Parcel:
 def __init__(self):
  self.gilt=plaque('Burnished gold','ffd687',.211)
  self.sun=plaque('Hot gilt','ffce7b',.237,.61)
  self.flash=plaque('Cut bevel','ffdf9b',.174,.423)
  self.brass=plaque('Turned brass','c99447',.312,.54)
  self.shade=plaque('Oxidised joint','694424',.372,.961)
  self.awl=plaque('Bronze pin','b67739',.277,.806)
  self.steel=plaque('Tempered rod','bdc0c0',.243,.43)
  self.lip=mat('Chancery • crown seam','372414',.327,.534)
  self.black=mat('Chancery • iris','171422',.119,.678,Coat_Weight=.53)
  self.band=mat('Chancery • flexible bellows','14121a',.501,.174)
  self.deep=mat('Chancery • behind the jaw','07070b',.589,.041)
  self.chip=mat('Chancery • inner lamp','c46116',.26,.351,glow='ffc038',power=2.72)
  self.disk=mat('Chancery • flame','ffce7a',.229,.19,glow='ffd597',power=7.71)
  self.lens=mat('Chancery • dome','fee5c7',.113,.066,Transmission_Weight=.951,Coat_Weight=.311,IOR=1.43,Coat_Roughness=.091)
  self.copper=plaque('Copper loom','d67641',.312,.894)
class Die(Batch):
 def __init__(self,a,bone,label,bevel0=0,seg=2):
  super().__init__('Protocol • '+label,a.co,a.root,bevel0*.001,seg)
  self.a=a;self.bone=bone;self.c=a.c
  self.mx=M.Diagonal((.001,.001,.001,1.))
 def commit(self,bone=None,weights=None,subd=0):
  if not self.v:return
  o=self.finish(subd=subd)
  if self.bv:
   for m in o.modifiers:
    if m.type=='BEVEL':m.use_clamp_overlap=False
    if m.type=='WEIGHTED_NORMAL':m.name='Weighted faces'
  attr(o,'cut','FLOAT_VECTOR','POINT',self.v)
  bind(o,self.a.armature,(bone or self.bone) if weights is None else None,weights)
  return o
 def n0(self,n):return max(6,int(n*(.594 if self.a.lod else 1.)))
 def axis(self,p,v):return self.xf(p,V(v).to_track_quat('Z','Y'))
 def seam(self,line,r,ma=None):
  self.rope(line,r,ma or self.c.lip,self.n0(10))
 def trim(self,p,r,t,m=None,N=54):
  self.hoop(p,r,t,m or self.c.flash,self.n0(N),self.n0(9))
 def eyelet(self,p,v,r,m=None,angled=0):
  c=self.c
  with self.axis(p,v):
   n=self.n0(24)
   self.cyl((0,0,-.51*r),r,1.28*r,c.shade,n)
   self.cyl((0,0,.131*r),.794*r,.381*r,m or c.brass,n)
   self.block((0,0,.293*r),(1.07*r,.198*r,.137*r),c.lip,angled)
   self.trim((0,0,.091*r),.934*r,.091*r,m or c.flash,30)
 def hinge(self,p,v,r,length,m=None):
  c=self.c
  with self.axis(p,v):
   n=self.n0(39)
   self.cyl((0,0,0),r,length,m or c.gilt,n)
   for k in [-1.,1.]:
    z=k*length*.5
    self.cyl((0.,0.,z),r*.994,r*.23,c.shade,n)
    self.cyl((0.,0.,z+k*r*.123),r*.903,r*.214,c.sun,n)
    self.cyl((0.,0.,z+k*r*.223),r*.463,r*.176,c.brass,n)
    self.trim((0,0,z+k*r*.211),.773*r,.087*r,c.flash,44)
    self.trim((0,0,z+k*r*.251),.461*r,.016*r,c.lip,36)
 def raised(self,p,r,w,d,h):
  with self.xf(p,r):
   self.rounded((0,0,0),(w,d,h),min(w,d)*.224,self.c.shade,'XY',5)
   self.rounded((0,0,h*.417),(w*.86,d*.811,h*.54),min(w,d)*.179,self.c.sun,'XY',5)
   self.block((0,0,h*.667),(w*.66,d*.14,h*.124),self.c.lip)
def meridian(u,z,W,F,B,center=0,n=1.):
 def power(t):return math.copysign(abs(t)**n,t)
 return V((W*power(sin(u)),center-(F if cos(u)>0 else B)*power(cos(u)),z))
def sample(x,control):
 K=np.asarray(control,dtype=float)
 gap=K[1:,0]-K[:-1,0]
 p=K[:,1:]
 v=(p[1:]-p[:-1])/gap[:,None]
 slopes=np.vstack((v[0],(v[:-1]+v[1:])*.5,v[-1]))
 i=np.clip(np.searchsorted(K[:,0],x)-1,0,len(gap)-1)
 t=sat((x-K[i,0])/gap[i])
 return p[i]*(1.-3.*t*t+2.*t**3)+p[i+1]*(3.-2.*t)*t*t+gap[i]*(slopes[i]*t*(1.-t)**2-slopes[i+1]*t*t*(1.-t))
def chain(points,j,loop=False):
 p=list(map(V,points))
 m=len(p)
 def at(i):return p[i%m] if loop else p[max(0,min(i,m-1))]
 out=[]
 for i in range(m if loop else m-1):
  a,b,c,d=map(at,range(i-1,i+3))
  for u in np.linspace(0.,1.,j,endpoint=False):
   out.append((b*2.+(c-a)*u+(2.*a-5.*b+4.*c-d)*u*u+(3.*(b-c)+d-a)*u**3)*.5)
 if not loop:out.append(p[-1])
 return out
def strip(g,line,radius,c,loop=False):
 g.rope(line,radius,c,g.n0(10),loop=loop)
def spool(g,p,q,radii,materials,n=31):
 with g.axis(p,V(q)-V(p)):
  k=(V(q)-V(p)).length
  g.lathe((0,0,0),[(r,t*k) for t,r in radii],materials,g.n0(n))


# Acorn shaped skull, the bridge line rises into two arches above
# the optics. Two cup pressings wrap into the lower cheek panels.
faceprofile=[
 (1495,19.,54.,46.,4.,.74),
 (1502,42.,86.,58.,6.,.762),
 (1511,61.,108.,68.,11.,.851),
 (1523,68.,118.,74.,14.,.884),
 (1542,74.,126.,81.,16.,.883),
 (1552,76.,127.,85.,16.,.909),
 (1573,81.,127.3,89.,15.,.93),
 (1592,86.,124.,95.,14.,.939),
 (1611,90.,121.,100.,14.,.944),
 (1633,94.,117.,103.,13.,.941),
 (1661,94.,118.,107.,12.,.975),
 (1680,92.,115.,106.,11.,1.),
 (1698,87.,108.,100.,12.,1.),
 (1716,78.,98.,92.,13.,1.),
 (1731,68.,84.,80.,14.,1.),
 (1745,51.,63.,57.,17.,1.),
 (1754,32.,43.,41.,17.,1.),
 (1760,17.,21.,22.,17.,1.),
 (1762,5.,6.,6.,17.,1.),
 (1762.7,.31,.21,.3,17.,1.)]
slip=[(1495.,21.,56.,47.,4.,.74),(1501.,32.,82.,62.,8.,.792),(1515.,59.,110.,69.,12.,.813),(1528.,71.,121.,74.,13.,.834)]+faceprofile[4:]
def skull_frame(z):
 W,F,B,C,n=sample(z,slip if 'flute' in sc().get('Variant','') else faceprofile)
 return W,F,B,C,n
def face_depth(x,z):
 W,F,B,C,n=skull_frame(z)
 q=min(.9998,abs(x/W)**(1./n))
 return C-F*max(.0001,1.-q*q)**(.5*n)
class Visage:
 def __init__(self,a):
  self.a=a;self.c=c=a.c
  g=Die(a,'Head','Jaw line and dome')
  N=g.n0(128)
  U=np.linspace(-pi,pi,N,endpoint=False)
  def ring(z,k=0):
   W,F,B,C,n=skull_frame(z)
   return [meridian(u,z,W+k,F+k,B+k,C,n) for u in U]
  rows=[ring(h) for h in np.linspace(1495.,1540.,g.n0(14))]+[ring(1541.9),ring(1542.57,-.23),ring(1543.,-2.1),ring(1544.1,-2.1)]
  g.rows(rows,c.sun,sm=True,cap=True)
  rows=[ring(1543.21,-1.6),ring(1544.54,-1.69),ring(1545.,0.),ring(1545.47,.287)]+[ring(h) for h in np.r_[np.linspace(1546.,1741.,g.n0(62)),np.linspace(1742.,1762.7,g.n0(19))]]
  g.rows(rows,c.gilt,sm=True,cap=True)
  strip(g,ring(1543.62,-.86),1.52,c.lip,True)
  strip(g,ring(1545.56,-.1),.829,c.flash,True)
  # Crown and nape meridian. A keyed stud and return just over the brow.
  for s in [-1,1]:
   for t,r,m in [(1.591,3.11,c.brass),(1.589,1.41,c.flash),(1.534,1.,c.lip),(1.64,1.14,c.sun)]:
    line=[meridian(t*s,z,*skull_frame(z)) for z in np.r_[np.linspace(1522,1739,42),np.linspace(1742,1761,9)]]
    line=[p+V((s*1.68 if m==c.flash else 0,0,0)) for p in line]
    strip(g,line,r,m)
   # Tapered cheek panel crease follows the vertical return.
   line=[]
   for j in range(22):
    t=j/21.
    z=1552.+t*75.
    v=meridian(s*(.842+.27*t),z,*skull_frame(z))
    line.append(v)
   g.rope(line,[.25+.687*j/21 for j in range(22)],c.shade,7)
  self.skull(g)
  g.commit()
  self.optics()
  self.voice()
  self.temples()
 def skull(self,g):
  c=self.c
  # A boss whose screw points forward over the parting.
  g.lathe((0.,17.,0.),[(19.,1757.),(19.5,1759.),(17.,1761.),(9.47,1764.),(6.,1768.),(3.,1770.)],c.sun,g.n0(59))
  with g.axis((0,-15.,1753.),(0.,-1.,.18)):
   g.cyl((0,0,0),9.91,14.6,c.awl,g.n0(38))
   g.cyl((0,0,6.07),7.21,8.,c.sun,g.n0(28))
   g.trim((0,0,9.72),5.11,.956,c.flash,27)
   g.cyl((0,0,9.88),4.29,1.163,c.shade,21)
  g.eyelet((48.,face_depth(48,1706.),1706.),(.498,-.751,.391),7.9,c.sun,.513)
  # Centre ridge: three fine lines follow the rolled edge from ear to ear.
  for offset,d,m in [(-3.,3.13,c.sun),(-5.5,1.11,c.lip),(.71,.759,c.flash)]:
   line=[]
   for v in np.linspace(-1.526,1.526,g.n0(72)):
    z=1645.42+offset
    line.append(meridian(v,z,*skull_frame(z)))
   strip(g,line,d,m)
 def optics(self):
  a=self.a;c=a.c;g=Die(a,'Head','Flared cheek plates and brow')
  h=1621.3
  e=34.46
  r=19.81
  for si in (-1,1):
   # Follow the inside of each eye from the centre seam to the temple.
   # The nose and separated arches share both end vertices.
   outer=[(92.1,1636.),(79.,1636.5),(68.,1641.),(53.,1653.),(36.,1657.),(21.,1656.),(7.,1649.),(.03,1645.7),(.02,1633.),(.02,1615.),(.03,1603.),(.07,1588.4),(9.,1581.),(21.,1575.),(35.,1577.),(47.,1584.),(56.,1596.),(63.,1614.),(70.,1627.),(82.,1632.)]
   ring=chain([(x,0,z) for x,z in outer],g.n0(7),True)
   A=[];B=[];C=[]
   for p in ring:
    x=max(0.,p.x);z=p.z
    # The boss is on a flatter plane. Form the ridge and the tilted
    # bridge between this plane and the skull with actual radial sections.
    t=atan2(z-h,x-e)
    lo=step(z,h,h-35.);side=step(x,52.,86.)
    ctr=step(x,29.,0.)
    k=1.+7.31*step(z,h-11.,h+21.)+4.34*lo
    rise=2.1+5.7*ctr+(.4+8.8*lo)*step(x,63.,9.)+k*(1-side)
    if flag('flute'):
     rise*=.593+.19*step(z,1617.,1640.)
    y=face_depth(x,z)-rise
    A.append(V((x*si,y,z)))
    B.append(V((si*(e+r*cos(t)),-120.36+1.63*cos(t)+.294*sin(t),h+r*sin(t))))
    C.append(V((si*(e+(r+4.41)*cos(t)),-117.2+3.54*cos(t),h+(r+4.41)*sin(t))))
   rows=[]
   rows.append([v+V((0,3.37,0)) for v in B])
   rows.append(B)
   for u in np.linspace(.063,1.,10):
    row=[]
    for j,(p,q,l) in enumerate(zip(A,B,C)):
     # Smooth sweep from socket rim.
     t=q*((1.-u)**2)+p*(u*u)+l*(2*u*(1.-u))
     t.y-=u*(1.-u)*2.93
     row.append(t)
    rows.append(row)
   rows.append([v+V((0.,1.66,0.)) for v in A])
   rows.append([v+V((0.,face_depth(abs(v.x),v.z)-v.y+1.88,0.)) for v in A])
   g.rows(rows,c.gilt,wrap=True,sm=True,rev=si>0)
   # Upper return. A narrow dark line sits just behind the glint.
   segment=A[0:g.n0(7)*7+1]
   strip(g,segment,1.384,c.flash)
   strip(g,[v+V((0.,2.46,.61)) for v in segment],.96,c.lip)
   with g.xf((si*e,-119.54,h),disk(0)):
    n=g.n0(74)
    g.cyl((0.,0.,-5.9),20.21,11.93,c.shade,n)
    for z,ri,ro,d,m in [(.37,17.02,20.32,1.61,c.lip),(.91,16.43,19.31,1.18,c.brass),(1.5,15.53,17.9,1.,c.shade)]:
     g.band((0.,0.,z),ri,ro,d,m,n)
    g.trim((0.,0.,.68),19.69,.782,c.flash,71)
    g.trim((0.,0.,1.8),16.51,.821,c.sun,59)
    g.cyl((0.,0.,.37),16.18,1.21,c.chip,n)
    for i in range(4):
     phi=.63+pi*.5*i
     g.oval((9.27*cos(phi),9.27*sin(phi),1.06),(4.89,5.61,1.1),c.disk,23,9)
    g.cyl((0,0,1.79),4.33,.81,c.awl,38)
    g.cyl((0,0,2.1),2.81,1.02,c.black,32)
    for i in range(-4,5):
     x=3.608*i
     k=sqrt(max(1,16.4**2-x*x))
     g.rod((x,-k,2.71),(x,k,2.71),.795,c.brass,10)
     g.rod((x-.337,-k,3.13),(x-.337,k,3.13),.19,c.flash,7)
    g.trim((0.,0.,2.961),16.81,.721,c.shade,61)
    g.oval((0.,0.,2.9),(16.3,16.3,1.673),c.lens,n,14)
  g.commit()
 def voice(self):
  a=self.a;c=a.c
  g=Die(a,'Head','Voice • aperture',.281,2)
  g.rounded((0,-111.3,1550.1),(30.,7.6,17.39),2.,c.awl,'XZ')
  g.rounded((0,-113.91,1551.),(29.1,5.4,13.4),1.31,c.deep,'XZ')
  g.rounded((0.,-116.1,1556.21),(27.83,4.4,3.06),1.,c.flash,'XZ')
  g.rounded((0.,-116.,1544.86),(27.91,4.27,1.68),.72,c.brass,'XZ')
  g.block((0.,-116.44,1550.13),(27.,1.11,6.843),c.deep)
  if flag('flute'):
   g.rounded((0.,-117.,1545.17),(28.73,3.5,3.133),1.34,c.flash,'XZ',6)
   g.rounded((0.,-117.1,1555.29),(29.1,4.3,3.78),1.31,c.gilt,'XZ',6)
  g.block((0.,-111.7,1540.1),(24.,3.4,2.),c.lip)
  if flag('flute'):
   # Small fold below the central bridge dies into the cheek at either end.
   rows=[]
   for u in np.linspace(-1,1,g.n0(46)+1):
    x=24.*u
    h=1579.8-abs(u)*17.12
    rise=(1.-abs(u))**.73
    row=[]
    for dz,k in [(-11,-1.7),(-7.,1.34),(-2.,2.33),(0.,3.41),(.418,3.19),(1.7,-1.7)]:
     row.append((x,face_depth(x,h+dz)+.91-k*rise,h+dz))
    rows.append(row)
   g.rows(rows,c.sun,wrap=False,sm=True,rev=True)
  else:
   line=chain([(-22.,-109.18,1565.8),(-14.,-112.5,1570.),(0.,-116.86,1582.06),(14.,-112.5,1570.),(22.,-109.18,1565.8)],7)
   strip(g,line,1.81,c.awl)
  g.commit()
 def temples(self):
  c=self.c
  g=Die(self.a,'Head','Lateral receivers and chin screws',.341,3)
  for s in (-1,1):
   with g.xf((s*93.1,11.4,1609.),(0.,s*rad(10.),pi if s<0 else 0.)):
    for x,r,m in [(0.,31.3,c.lip),(2.,29.1,c.sun),(5.,25.36,c.brass),(7.,19.7,c.shade),(7.66,15.77,c.awl)]:
     g.rod((x-3.,0.,0.),(x+1.6,0.,0.),r,m,g.n0(56))
    for u in [0.,pi/2,pi,1.5*pi]:
     g.block((9.,20.84*sin(u),-20.84*cos(u)),(5.,4.2,17.),c.sun,(u,0,0))
    for u in (-18.,0.,18.):
     g.block((8.,u,0.),(4.,3.8,40.1),c.brass)
   p=(s*72.,16.,1531.)
   g.hinge(p,(s,0.,0.),19.3,14.72,c.sun)
   g.rod((s*78.,25.,1543.),(s*93.,19.,1595.),5.6,c.awl,g.n0(26))
  g.commit()
def disk(a):return (rad(90),0.,a)

# Long bones rest against the body. The elbow is kept half-closed
# on duty, giving the rigid casing the familiar slightly anxious attitude.
class Herald(Player):
 def __init__(self,*args,lod=0,**kw):
  super().__init__(33,'Orator',*args,suit='Senate gold',lod=lod,**kw)
  self.co['Study']='33/01 and 02, 33/03. Section measurements of #096, albertomarun. New articulated surfaces.'
  self.c=Parcel()
  self.define('Base',mm((0,0,921)),mm((0,0,1086)))
  self.define('Chest',mm((0.,0.,1086.)),mm((0,11.,1428.)),'Base')
  self.define('Neck',mm((0.,11.,1428.)),mm((0,14.,1512.)),'Chest')
  self.define('Head',mm((0.,14.,1512.)),mm((0.,10.,1675.)),'Neck')
  for s,k in SIDES:
   self.j['eye.'+k+'____head']=mm((s*34.46,-116.03,1621.3))
   self.define('Arm.'+k,mm((s*212.,11.,1387.)),mm((s*239.,9.,1098.)),'Chest')
   self.define('Sleeve.'+k,mm((s*239.,9.,1098.)),mm((s*248.,-27.,857.)),'Arm.'+k)
   self.define('Palm.'+k,mm((s*248.,-27.,857.)),mm((s*248.,-38.,758.)),'Sleeve.'+k)
   self.define('Thigh.'+k,mm((s*98.,3.,923.)),mm((s*116.,-8.,498.)),'Base')
   self.define('Shin.'+k,mm((s*116.,-8.,498.)),mm((s*124.,32.,76.)),'Thigh.'+k)
   self.define('Boot.'+k,mm((s*124.,32.,76.)),mm((s*124.,-144.,37.)),'Shin.'+k)
   if flag('salute'):self.digits(s,k)
  self.assemble()
  Visage(self)
  self.necklace()
  if flag('flightdeck'):self.hull()
  if flag('saddle'):self.breech()
  if flag('polish'):
   for s,k in SIDES:
    self.thighs(s,k);self.shins(s,k)
  if flag('salute'):
   for s,k in SIDES:self.arms(s,k);self.hands(s,k)
 def necklace(self):
  c=self.c
  g=Die(self,'Neck','Neck • stepped bearings')
  g.lathe((0.,14.,0.),[(58.,1411.),(57.,1428.),(58.,1443.),(63.,1450.),(64.,1451.),(64.4,1461.),(59.,1468.),(57.4,1476.),(57.,1528.)],c.gilt,g.n0(89))
  for z,r,m in [(1448.,67.,c.lip),(1452.,68.,c.sun),(1456.,67.,c.awl),(1460.,67.,c.brass),(1464.,68.,c.sun),(1468.,65.,c.awl),(1472.,68.,c.sun),(1476.,68.,c.flash)]:
   g.trim((0,14.,z),r,2.488,m,95)
  g.commit()
  g=Die(self,'Chest','Neck • catch')
  g.lathe((0.,11.,0.),[(78.,1409.),(76.,1426.),(71.,1435.),(63.,1448.)],c.sun,g.n0(79))
  g.trim((0.,11.,1428.),73.,2.,c.flash,86)
  g.trim((0.,11.,1442.),67.,2.,c.awl,68)
  g.eyelet((0.,-62.,1427.),(0.,-1.,.114),11.9,c.sun)
  g.commit()
 def hull(self):
  c=self.c
  g=Die(self,'Chest','Breastplate • rolled join')
  tt=np.linspace(-pi,pi,g.n0(144),endpoint=False)
  def curve(u,i,r=0):
   cf=cos(u);front=step(cf,.03,.773)
   x=sin(u)
   ring=math.sqrt(max(.00001,1.-min(1.,abs(x)*1.632)**2))
   ring*=front
   # The bottom hem drops away around the spiral boss at the sternum.
   z0=1159.-48.3*ring+6.21*sin(u)**2
   z1=1197.+85.*ring
   z2=1297.+26.3*front+8.21*cos(4*u)
   z3=1454.-46.*front+(7.1 if cf<.12 else 0.)*x*x
   data=[
    (z0+9.,151.,136.,107.,5.,.917),
    (z0+1.,152.,139.,107.,5.,.917),
    (z0,154.,142.,109.,5.,.917),
    (z0+3.6,157.,146.,111.,5.,.914),
    (z0+8.,157.1,146.,111.,5.,.914),
    (z0+11.,155.,144.,110.,5.,.914),
    (z0+18.,157.,144.,110.,5.,.92),
    (z1-6.,157.91,141.,111.,5.,.931),
    (z1,159.,141.,111.,5.,.931),
    (z1+4.1,160.,141.,112.,5.,.931),
    (z1+11.,160.21,140.,112.,6.,.941),
    (lerp(z1,z2,.51),161.,139.,111.,6.,.946),
    (z2-4.,164.,137.,109.,7.,.927),
    (z2-1.6,164.,136.,109.,7.,.927),
    (z2+1.,166.,138.,111.,7.,.93),
    (z2+6.71,170.,139.,111.,8.,.93),
    (z2+14.,175.,139.,111.,9.,.91),
    (lerp(z2,z3,.481),180.,135.1,107.,11.,.878),
    (z3-24.,181.31,129.33,100.,12.,.841),
    (z3-9.,181.,120.,94.91,13.,.841),
    (z3-3.,177.,113.,91.,14.,.831),
    (z3+2.,168.,102.,89.,13.,.856),
    (z3+7.,149.,94.,86.,11.,.888),
    (z3+13.,116.,88.,82.,10.,.934),
    (1449.,83.,76.,76.,9.,.977),
    (1450.,72.,72.,72.,11.,1.),
    (1448.,62.,61.,61.,11.,1.)]
   z,W,F,B,y,n=data[i]
   return meridian(u,z,W+r,F+r,B+r,y,n)
  rows=[[curve(u,i) for u in tt] for i in range(27)]
  g.rows(rows,[c.shade,c.brass,c.flash,c.sun,c.brass,c.sun,c.gilt,c.brass,c.sun,c.gilt,c.gilt,c.gilt,c.lip,c.awl,c.sun]+[c.gilt]*13,sm=True,cap=True)
  for i,m,r in [(4,c.flash,1.1),(5,c.shade,1.72),(8,c.awl,2.46),(10,c.shade,.771),(13,c.lip,1.41),(14,c.brass,2.4),(15,c.flash,1.37)]:
   strip(g,[curve(u,i,.32) for u in tt],r,m,True)
  # central tongue, slot and bridle. Two hinged links terminate at the neck.
  spine=chain([curve(0.,j,1.31) for j in range(14,25)],6)
  strip(g,spine,3.41,c.awl)
  strip(g,[p-Y*1.89 for p in spine],2.331,c.flash)
  for s in (-1,1):
   for j in [12,132]:
    u=s*rad(j+.722)
    line=chain([curve(u,i,.41) for i in range(14,24)],5)
    strip(g,line,.861,c.shade)
   ca=curve(s*.166,18)
   g.eyelet(ca,(s*.17,-1,.34),6.71,c.brass,s*.71)
   u=1.518*s
   strip(g,chain([curve(u,i,1.41) for i in range(3,16)],5),1.733,c.lip)
   strip(g,chain([curve(u+.023,i,1.83) for i in range(3,16)],5),1.278,c.flash)
   for z,d in [(1179.,8.4),(1216.,7.6)]:
    g.eyelet((s*157.,-6.,z),(s,-.14,.11),d,c.awl,s)
   # angled pile between the collar and the catch.
   p=curve(s*.512,18,2.41);q=(s*43.7,-40.6,1468.)
   g.eyelet(p,(s*.41,-.52,.64),11.76,c.sun,.278*s)
   g.oval(p,(8.13,8.13,9.37),c.brass,23,14)
   spool(g,p,q,[(0.,9.7),(.09,9.7),(.1,7.9),(.22,7.),(.24,5.41),(.86,5.41),(.89,6.7),(1.,6.7)],[c.brass,c.flash,c.sun,c.shade,c.sun,c.flash,c.brass],31)
   with g.axis(p,V(q)-V(p)):
    for k in [.26,.39,.52,.72,.846,.888]:g.trim((0.,0.,k*(V(q)-p).length),5.27,1.152,c.awl,23)
  p=(-51.,-112.,1374.)
  v=V((-.231,-1.,.417)).normalized()
  with g.axis(p,v):
   g.lathe((0,0,0),[(19.,-11.),(19.,4.),(17.,4.3),(16.,11.),(14.,11.4),(13.3,24.),(11.3,25.)],[c.sun,c.brass,c.shade,c.awl,c.brass,c.shade],51)
   for z,r,m in [(1.,17.41,c.flash),(6.7,16.1,c.awl),(18.,13.,c.shade),(24.,12.71,c.steel)]:
    g.trim((0,0,z),r,1.4,m)
   g.cyl((0.,0.,25.),7.,3.,c.lip,36)
   g.cyl((0.,0.,27.),4.3,1.,c.brass,23)
  g.commit()
  self.lock()
  self.dorsal()
 def lock(self):
  c=self.c;g=Die(self,'Chest','Radial buckle • eight bands')
  with g.xf((0.,-136.,1196.),disk(0)):
   n=g.n0(100)
   g.cyl((0.,0.,-14.2),76.,31.,c.gilt,n)
   rings=[(78.,2.,4.4,c.awl),(76.,2.,4.6,c.sun),(72.,-1.,7.,c.gilt),(65.,6.,1.5,c.shade),
          (62.,7.,3.,c.flash),(58.,6.,2.,c.brass),(54.,4.,2.,c.lip),(52.,5.,4.91,c.flash),
          (46.,3.,3.7,c.sun),(41.,3.,1.773,c.shade),(39.,5.,3.2,c.sun),(34.,5.,1.4,c.brass),
          (31.,6.71,2.48,c.flash),(27.,5.,2.4,c.shade),(24.,4.,3.18,c.sun),(19.,7.,2.14,c.awl),
          (15.,7.,1.41,c.flash),(13.,8.,1.77,c.brass),(10.,10.,1.83,c.sun),(6.,12.,1.81,c.flash)]
   g.cyl((0.,0.,1.68),68.,4.11,c.sun,n)
   for i,(r,z,t,m) in enumerate(rings):
    g.hoop((0,0,z),r,t,m,n if r>31 else g.n0(51),g.n0(12))
   g.cyl((0.,0.,6.11),14.,7.,c.shade,g.n0(57))
   g.oval((0.,0.,11.8),(6.1,6.1,2.77),c.gilt,44,13)
   for i in range(4):
    g.eyelet(polar(tau*i/4.+.627,69.,5.11),(0,0,1),2.06,c.awl,i)
  g.commit()
 def dorsal(self):
  c=self.c;g=Die(self,'Chest','Power module and latch',.813,3)
  # The back pack is a shallow taper. A bank of five separate cast louvres.
  for y0,w,d,h,r,m in [(86.,256.,46.,156.,27.,c.shade),(103.,247.,37.,151.,23.31,c.sun),(119.,222.,22.,126.,17.,c.flash),(126.,211.,10.,116.,14.,c.brass),(131.,204.,8.,106.,11.,c.gilt)]:
   g.rounded((0.,y0,1345.),(w,d,h),r,m,'XZ',8)
  for i in range(-2,3):
   x=i*35.
   path=[(129.,1307.),(137.,1307.),(154.,1364.),(152.,1382.),(146.,1386.),(129.,1386.)]
   g.extrude(path,x-12.9,25.8,c.sun,'YZ')
   g.block((x,144.,1381.),(19.,17.,3.61),c.brass)
  for s in [-1,1]:
   g.block((s*91.,136.,1336.),(8.,9.,69.),c.awl)
   g.block((s*91.,136.2,1339.),(5.5,9.,46.),c.gilt)
   for k in [-1,1]:g.eyelet((s*92.,136.,1346.+46.*k),(0,1,0),4.6,c.awl)
  g.commit()
 def breech(self):
  c=self.c
  g=Die(self,'Base','Lower casting • folded V')
  tt=np.linspace(-pi,pi,g.n0(155),endpoint=False)
  def curve(u,i,r=0):
   sf=sin(u);cf=cos(u)
   side=abs(sf)
   u0=step(side,.0,.983)
   f=step(cf,.0,.9)
   top=986.+93.*max(.0,side)**1.34+49.*step(-cf,.21,1.)-9.*f*exp(-(sf/.243)**2)
   W=163.+4.7*side
   h=764.+170.*step(side,.09,.679)+31.*step(side,.681,.991)
   data=[
    (741.,39.,61.,64.,9.,.74),
    (756.,52.,93.,83.,9.,.714),
    (h-6.,W,117.,112.,4.,.81),
    (h-1.7,W+.3,124.,114.,4.,.792),
    (h+3.,W+.4,126.,116.,4.,.81),
    (h+9.,W+.7,125.,116.,4.,.809),
    (lerp(h,top,.317),W,123.,121.,3.,.8),
    (top-62.,W-.21,136.,121.,3.,.82),
    (top-51.,W,139.,121.,3.,.86),
    (top-46.,W-1.2,137.,119.,3.,.856),
    (top-38.,W,136.,119.,4.,.914),
    (top-16.,W,132.,121.,4.,.927),
    (top-11.,W+1.,133.,121.,4.,.927),
    (top-4.,W,131.,121.,4.,.927),
    (top-1.6,W+1.,133.,122.,4.,.927),
    (top,W+1.,133.,122.,4.,.927),
    (top,W-6.,126.,113.,4.,.927),
    (top-24.,W-9.,119.,104.,4.,.927)]
   z,W,F,B,y,n=data[i]
   if i in (2,3,4,5):
    # Hem returns inside the thigh casings rather than projecting a point
    return meridian(u,z,W+r,F+r,B+r,y,n)
   return meridian(u,z,W+r,F+r,B+r,y,n)
  rows=[[curve(u,i) for u in tt] for i in range(2,18)]
  # Narrow the saddle where it folds under the pelvis. Leave a circular
  # raised lip where each thigh turns, and connect to the rear at centre.
  base=[]
  for u,p in zip(tt,rows[0]):
   t=step(abs(sin(u)),.376,.756)
   base.append(V((p.x*.876,p.y*(.34+.466*t),p.z-9.+3.*t)))
  g.rows([base]+rows,[c.shade,c.brass,c.sun,c.awl,c.gilt,c.gilt,c.gilt,c.sun,c.awl,c.gilt,c.gilt,c.gilt,c.awl,c.sun,c.flash,c.shade,c.awl],sm=True,cap=True)
  for i,r,m in [(3,1.861,c.lip),(4,1.472,c.flash),(8,1.717,c.flash),(9,1.354,c.shade),(12,1.661,c.brass),(14,2.132,c.awl),(15,1.41,c.flash)]:
   strip(g,[curve(t,i,.716) for t in tt],r,m,True)
  for s in [-1,1]:
   g.hinge((162.*s,2.,972.),(s,0,0),13.41,21.,c.brass)
  g.commit()
  self.looms()
 def looms(self):
  c=self.c;g=Die(self,'Base','Abdominal flex • backing')
  N=g.n0(97);T=np.linspace(-pi,pi,N,endpoint=False)
  rows=[]
  for j in range(41):
   k=j/40.;z=928.+k*264.
   r=133.811-9.712*sin(k*pi)+1.1*cos(j*pi)
   rows.append([meridian(t,z,r,r*.781,r*.711,3.) for t in T])
  g.rows(rows,c.band,sm=True,cap=True)
  def bindflex(g):
   g.commit(weights=[linear_combo('Base','Chest',step(p[2],.991,1.168)) for p in g.v])
  bindflex(g)
  # Separate multicoloured cores in a dark braided sleeve, split at
  # both grommets. The bundle bends as the upper body rotates.
  g=Die(self,'Base','Signal and power looms')
  black=mat('Chancery • charcoal sheath','1c1d23',.453,.361)
  blue=mat('Chancery • data blue','2b4a78',.423,.293)
  ivory=mat('Chancery • ceramic fibre','e5d8b8',.446,.198)
  liver=mat('Chancery • red sheath','811e14',.386,.147)
  lead=mat('Chancery • dark mesh','373337',.417,.511)
  R=random.Random(1112)
  for i,t in enumerate(np.linspace(-pi,pi,86,endpoint=False)):
   # A few larger signal wires, bound in a second course.
   ca=cos(t);d=R.uniform(-.135,.104);phase=R.random()*tau
   k=R.choice([black,black,c.band,black,lead])
   if i in (7,24,37,41,50,63):k=ivory
   if i in (49,56,17,66,76):k=blue
   if i in (25,32,47,11,68):k=liver
   if i in (58,70,3,29,33,46):k=c.copper
   thick=k not in (black,c.band,lead)
   rw=(R.uniform(3.613,5.234) if thick else R.uniform(2.337,4.))*(.91 if ca<0 else 1.)
   path=[]
   for j in range(23):
    x=j/22.;z=939.+x*238.
    a=t+d*(x-.5)*(2.34 if thick else 1.48)+.081*sin(x*3.53+phase)+.016*cos(x*11.1+phase)
    w=137.7-7.45*sin(x*pi)
    k0=1.97*sin(x*6.31+phase)
    r=(9.61 if thick else 1.92)+k0+1.413*sin(x*8.14+phase)
    y=meridian(a,z,w+r,.773*w+8.+r,w*.68+r,2.37)
    if ca>0:y.y+=step(z,1116.,1189.)*9.31
    path.append(y)
   g.seam(path,rw,k)
   if (i%3==0 or i in (41,47)) and not self.lod:
    for s in [-1,1]:
     h=[]
     for j in range(22*5):
      t0=j//5
      p=path[t0].lerp(path[t0+1],j%5*.2)
      a=phase+s*j*.71
      h.append(p+V((rw*cos(a),rw*sin(a),0.)))
     g.rope(h,.41,lead if thick else black,5)
  bindflex(g)

 def thighs(self,s,k):
  c=self.c;g=Die(self,'Thigh.'+k,'Upper leg '+k)
  U=np.linspace(-pi,pi,g.n0(85),endpoint=False)
  def at(t,j,r=0):
   sx=s*sin(t);ca=cos(t)
   out=step(sx,-.78,.963)
   seam=sin(t+.57*s)**2
   hip=813.+140.*out+18.*ca+37.*step(ca,.061,-1.)
   band=621.+79.*step(ca*sx,-.091,.486)+13.*sx+46.*step(ca,0.,-1.)
   prof=[
    (494.,116.,53.,61.,59.,-1.),(501.,116.,55.,62.,59.,-1.),
    (539.,114.,58.,69.,65.,-2.),(557.,113.,58.,71.,64.,-3.),
    (569.,113.,59.,76.,67.,-4.),(band-8.,111.,62.,82.,73.,-5.),
    (band,111.,63.,82.,74.,-5.),(band+4.,111.,65.,83.,75.,-5.),
    (band+21.,111.,65.,87.,79.,-5.),(band+25.,111.,64.,87.,79.,-5.),
    (lerp(band,hip,.558),109.,69.,98.,86.,-5.),
    (hip-42.,104.,76.,104.,86.,-5.),(hip-18.,102.,78.,106.,86.,-5.),
    (hip-8.,102.,78.,107.,86.,-5.),(hip-5.,102.,77.,107.,85.,-5.),
    (hip-.18,102.,78.,107.,87.,-5.),(hip+1.,102.,79.,107.,88.,-5.),
    (hip+2.,101.,70.,96.,75.,-4.)]
   z,x,W,F,B,y=prof[j]
   h=meridian(t,z,W+r,F+r,B+r,y,.911)
   h.x+=x*s
   return h
  g.rows([[at(t,j) for t in U] for j in range(18)],[c.awl,c.sun,c.sun,c.sun,c.gilt,c.gilt,c.awl,c.sun,c.awl,c.gilt,c.gilt,c.gilt,c.gilt,c.shade,c.sun,c.flash,c.awl],sm=True,cap=True)
  for i,t,r in [(6,c.shade,1.61),(8,c.brass,1.41),(9,c.flash,1.16),(14,c.lip,1.47),(15,c.flash,1.29),(16,c.brass,1.88)]:
   strip(g,[at(u,i,.65) for u in U],r,t,True)
  for i in (1.,2.,3.):
   strip(g,[at(u,7,1.14).lerp(at(u,8,1.14),i/4.) for u in U],1.11,c.awl,True)
  for t in (.138,-.036,1.286,1.438,2.936):
   phi=s*t
   line=chain([at(phi,j,.275) for j in (2,3,6,8,10,12,15)],6)
   strip(g,line,.897,c.shade)
  # External hydraulics lie proud of the knee. A fixed calliper
  # on the femur meets a second one when the shin straightens.
  g.rod((s*110.,-6.,781.),(s*98.,3.,936.),48.,c.shade,g.n0(47))
  g.oval((s*98.,3.,923.),(66.,69.,66.),c.shade,g.n0(36),g.n0(29))
  g.commit()
  self.knee(s,k)
 def knee(self,s,k):
  c=self.c
  g=Die(self,'Shin.'+k,'Patella and actuator '+k)
  with g.axis((s*116.,-8.,498.),(s,0,0)):
   n=g.n0(75)
   g.cyl((0,0,0),61.,124.,c.sun,n)
   for z in (-49.,-32.,-23.,-16.,14.,22.,43.,51.,59.):
    g.cyl((0.,0.,z),62.34,4.,c.brass if z in (-49.,51.) else c.sun,n)
    g.trim((0.,0.,z+2.11),61.61,.964,c.lip,n)
   for j in (-1,1):
    for r,z,h,m in [(63.,62.,4.,c.gilt),(58.,65.1,3.,c.brass),(57.,68.1,4.,c.sun),(51.,69.,4.,c.shade),
                    (46.,71.3,4.,c.gilt),(38.,72.,6.,c.sun),(24.,74.7,2.,c.shade),(18.,75.1,5.,c.awl)]:
     g.cyl((0.,0.,z*j),r,h,m,n)
    for r,z in [(59.,64.),(53.,69.41),(48.,72.),(35.,75.6),(29.,75.61),(21.,76.)]:
     g.trim((0,0,z*j),r,.94,c.awl,n)
  p=(187.64*s,11.,426.)
  q=(187.64*s,-1.,548.)
  spool(g,p,q,[(0,4.36),(.112,7.43),(.523,7.71),(.813,8.33),(.92,7.71),(1.,5.21)],[c.awl,c.sun,c.brass,c.sun,c.awl],31)
  for j in [0,.277,.627,.91,1.]:
   point=V(p).lerp(V(q),j)
   g.hinge(point,(s,0,0),8.37,12.,c.awl)
   g.rod(point,point-X*(s*17.),5.,c.brass,17)
  g.commit()
 def shins(self,s,k):
  c=self.c
  g=Die(self,'Shin.'+k,'Tapered gaiter '+k)
  U=np.linspace(-pi,pi,g.n0(81),endpoint=False)
  def at(u,i,r=0):
   h=79.+22.73*step(cos(u),.0,.999)+5.7*s*sin(u)
   notch=416.+24.37*step(cos(u),-.56,.516)+31.13*step(abs(sin(u)),.72,.96)
   p=[(h-4.,124,41.,48.,48.,29.),(h,124.,43.,52.,54.,29.),
      (h+4.,124.,41.,51.,53.,29.),(h+8.,124.,41.,51.,51.,29.),
      (h+14.,124.,39.,48.,50.,29.),(149.,123.,37.,45.,46.,27.),
      (206.,122.,36.,47.,51.,23.),(259.,121.,41.,51.,57.,19.),
      (309.,120.,47.,55.,66.,14.),(351.,120.,52.,59.,73.,12.),
      (392.,119.,54.,62.,76.,9.),(notch-11.,118.,54.,62.,71.,6.),
      (notch-5.,118.,55.,64.,74.,5.),(notch,117.,56.,64.,73.,4.),
      (notch+5.,117.,54.,61.,71.,3.),(475.,116.,51.,53.,57.,-.04)]
   z,x,W,F,B,y=p[i]
   a=meridian(u,z,W+r,F+r,B+r,y,.866)
   a.x+=x*s
   return a
  g.rows([[at(t,j) for t in U] for j in range(16)],[c.brass,c.gilt,c.awl,c.sun,c.sun,c.gilt,c.gilt,c.gilt,c.gilt,c.gilt,c.gilt,c.sun,c.awl,c.sun,c.shade],sm=True,cap=True)
  for i,r,m in [(1,1.74,c.flash),(3,1.356,c.shade),(4,1.144,c.sun),(12,1.07,c.lip),(13,2.223,c.gilt)]:
   strip(g,[at(u,i,.1) for u in U],r,m,True)
  for t in [-.083,.0,.091,1.011,1.094,3.141]:
   strip(g,chain([at(t*s,j,.43) for j in (3,5,6,7,8,9,10,13)],5),1.469 if t==0. else .996,c.shade if t else c.flash)
  # small squarish return just below the knee
  path=[]
  for t in [-.231,.231]:
   side=[at(t,i,1.06) for i in (12,10,9)]
   path+=side if t<0 else side[::-1]
  strip(g,path,2.438,c.awl)
  g.hinge((s*124.,32.,76.),X,22.68,97.6,c.awl)
  g.commit()
  self.shoes(s,k)
 def shoes(self,s,k):
  c=self.c
  g=Die(self,'Boot.'+k,'Overlapping foot spats '+k)
  U=np.linspace(0,tau,g.n0(51),endpoint=False)
  with g.xf((s*124.,32.,0.),s*rad(6.9)):
   # Sole sits on Z=0 through the metatarsal and the heel.
   def shoe(u,v,w,h):
    f=cos(u)
    W=w*(1.-.12*step(f,.37,-1.))
    return meridian(u,h,W,v,107.6,-42.,.641)
   rows=[[shoe(u,L,W,z) for u in U] for L,W,z in [(144.,55.,0.),(149.,56.41,2.),(149.3,56.8,5.),(148.,57.,7.13),(146.,57.65,8.17),(145.,55.,10.)]]
   g.rows(rows,[c.band,c.band,c.shade,c.awl,c.sun],cap=True,sm=True)
   for j in [1,4]:strip(g,rows[j],1.2,c.flash if j==4 else c.lip,True)
   prof=[(-188.,28.,20.),(-185.,42.,29.),(-176.,51.,36.),(-154.,55.,43.),(-132.,55.,47.),(-109.,54.,52.),(-91.,51.,61.),(-63.,47.,74.),(-41.,46.,96.),(-28.,45.,104.),(11.,42.,91.),(37.,41.,81.),(54.,41.,69.),(61.,32.,51.),(64.,19.,31.)]
   def section(y,w,h):
    return [(w*math.copysign(abs(cos(u))**.811,cos(u)),y,6.88+(h-6.88)*max(0.,sin(u))**.813) for u in U]
   rows=[section(y,w,h) for y,w,h in prof]
   g.rows(rows,c.gilt,sm=True,cap=True,rev=True)
   for i in (2,3,4,5,6,7,9):
    half=rows[i][:len(U)//2+1]
    strip(g,half,1.67,c.brass)
    strip(g,[V(p)+Y*2.441 for p in half],.966,c.flash)
   for u in (1.,-1.):
    strip(g,[(u*w,y,10.) for y,w,h in prof],1.51,c.sun)
  g.commit()
 def digits(self,s,k):
  # Short barrel and plunger of the elbow strut are children of their
  # respective castings. The two axes stay collinear at every bend.
  self.define('Clevis.'+k,mm((s*311.,9.,1178.)),mm((s*311.,3.,1086.)),'Arm.'+k)
  self.define('Ram.'+k,mm((s*311.,-1.,999.)),mm((s*311.,3.,1089.)),'Sleeve.'+k)
  for j in range(5):
   parent='Palm.'+k
   if j==0:
    track=[(237.,-59.,822.),(229.,-81.,804.),(229.,-93.,783.),(230.,-103.,762.)]
   else:
    length=[0.,78.1,84.23,78.,66.7][j]
    y=-65.+(j-1)*20.
    z=[0,767.,761.,764.,772.4][j]
    track=[(248.-3.72*u,y-9.4*u+(j-2.5)*2.42*u,z-u*length) for u in [0.,.424,.739,1.]]
   for i in range(3):
    n=f'finger{j+1}-{i+1}.'+k
    self.define(n,mm(track[i])*1. if s>0 else mm((-track[i][0],*track[i][1:])),mm((s*track[i+1][0],*track[i+1][1:])),parent)
    parent=n
 def solve(self,angles=None,travel=None,world=None):
  D=super().solve(angles,travel,world)
  for s,k in SIDES:
   i='Clevis.'+k;j='Ram.'+k
   if i not in D:continue
   a=self.j0(i);b=self.j0(j)
   u=D['Arm.'+k]@a;v=D['Sleeve.'+k]@b
   # Two separate sliding pieces, no change in cross-section.
   for n,p,q in [(i,u,v),(j,v,u)]:
    O=D[self.parents[n]].to_quaternion()
    ray=O@(self.j1(n)-self.j0(n))
    R=ray.rotation_difference(q-p)@O
    D[n]=about(self.j0(n),p,R)
  return D
 def arms(self,s,k):
  c=self.c;n='Arm.'+k
  g=Die(self,n,'Shoulder cap and lateral grille '+k)
  p=self.j0(n)*1000.;q=self.j1(n)*1000.
  # The ball sits inside two truncated shells. The seam tips outwards
  # while the arm turns, with a second ring around the shoulder axis.
  g.oval(p,(70.,78.,80.),c.shade,g.n0(61),g.n0(34))
  with g.axis(p,V((.637*s,-.053,.83))):
   ring=g.n0(79)
   g.lathe((0.,0.,0.),[(81.,-12.),(83.,-8.),(83.,-3.),(81.,2.)]+[(81.*cos(t),81.*sin(t)+2.) for t in np.linspace(.051,pi*.497,g.n0(34))],c.sun,ring)
   for h,r,d,m in [(-12.,80.,2.,c.lip),(-9.,82.6,1.91,c.flash),(-3.,82.,1.15,c.shade),(3.,81.,2.41,c.flash),(7.,80.1,1.41,c.awl)]:
    g.trim((0.,0.,h),r,d,m,82)
   g.eyelet((0.,0.,82.),(0,0,1),16.,c.sun,.4*s)
   g.trim((0.,0.,80.41),18.,1.,c.brass)
  with g.axis(p-X*s*32.,s*X):
   for r,h,d,m in [(83.,1.,11.,c.awl),(82.,6.,7.,c.gilt),(83.,10.,3.3,c.brass),(82.,11.,2.13,c.flash)]:
    g.cyl((0.,0.,h),r,d,m,g.n0(81))
   for i in range(17):
    ang=tau*i/17
    g.rod(polar(ang,82.,-3.),polar(ang,82.,6.),2.37,c.sun,10)
  v=q-p
  O=Z.rotation_difference(v.normalized())
  with g.xf(p,O):
   arm=[(51.,18.),(56.,38.),(58.,58.),(58.,74.),(59.,80.),(57.,83.),(58.,88.),(55.,178.),(53.,214.),(51.,235.),(48.,241.),(46.,252.),(39.,267.)]
   g.lathe((0.,0.,0.),arm,c.gilt,g.n0(77))
   for d,r,m in [(72.,58.27,c.lip),(74.,58.7,c.flash),(81.,59.24,c.awl),(89.,57.7,c.flash),(225.,52.,c.lip),(228.,53.,c.flash),(238.,49.36,c.awl)]:
    g.trim((0.,0.,d),r,1.66,m,68)
   for u in [-.54,.61,2.,2.9]:
    line=[polar(u*s,r+.31,h) for r,h in arm[4:11]]
    strip(g,line,.996,c.awl)
   # Long raised bar and three ducts
   for i in range(3):
    u=(1.27+.197*i)*s
    line=[polar(u,r+.61,h) for r,h in arm[5:-2]]
    g.rope(line,3.43,c.sun,11)
   if not self.lod:
    for j in range(16):
     h=113.46+j*5.17;r=57.-(h-113.)*.034
     g.rod((s*r,-11.,h),(s*r,11.,h),1.871,c.brass,11)
  g.hinge(q,X,44.26,99.,c.sun)
  g.commit()
  n='Sleeve.'+k
  g=Die(self,n,'Vaned forearm '+k)
  p=self.j0(n)*1000.;q=self.j1(n)*1000.
  v=q-p;length=v.length
  O=Z.rotation_difference(v.normalized())
  with g.xf(p,O):
   g.oval((0.,0.,23.),(43.,44.,28.),c.shade,g.n0(41),g.n0(26))
   arm=[(44.,21.),(48.,34.),(51.24,61.),(52.,68.),(51.,72.),(46.,151.),(42.,201.),(41.,215.),(43.,224.),(38.,226.),(32.,232.)]
   g.lathe((0.,0.,0.),arm,c.gilt,g.n0(73))
   for d,r,m in [(34.,48.,c.shade),(38.,49.,c.flash),(64.,52.1,c.awl),(68.,52.31,c.shade),(217.,42.,c.awl),(224.,43.,c.flash)]:
    g.trim((0.,0.,d),r,1.62,m,71)
   for i in range(11):
    u=tau*i/11.
    path=[polar(u,r+.63,h) for r,h in arm[3:-2]]
    strip(g,path,1.67,c.awl)
    if i%3:strip(g,[polar(u+.113,r+.43,h) for r,h in arm[3:-2]],1.23,c.flash)
   for i in range(3):
    z=124.2+i*38.
    x=s*(51.-i*3.)
    g.cyl((x,3.,z),7.63,31.,c.sun,g.n0(27))
    g.trim((x,3.,z+2.66),7.76,1.612,c.brass,26)
    g.rod((x,3.,z+11.),(x,3.,z+24.),3.61,c.shade,12)
   g.hinge((0.,0.,length),(0.,1.,0.),23.4,47.,c.awl)
  g.commit()
  for i,label in enumerate(('Clevis.','Ram.')):
   n=label+k
   d=Die(self,n,'Elbow strut • '+label+k)
   start=self.j0(n)*1000.;end=self.j1(n)*1000.
   d.hinge(start,(1,0,0),10.7,17.,c.sun)
   with d.axis(start,end-start):
    if i==0:
     d.lathe((0,0,0),[(9.2,9.),(8.,13.),(8.,78.),(10.,81.),(10.,85.),(7.,87.),(7.,95.)],c.sun,d.n0(34))
     for z in (13.,16.,71.,78.,85.,93.):d.trim((0.,0.,z),8.23,1.331,c.awl,32)
    else:
     d.cyl((0.,0.,49.),4.56,94.,c.steel,d.n0(27))
     d.cyl((0.,0.,13.),8.,14.,c.sun,d.n0(32))
     d.trim((0,0,21.),7.9,1.3,c.brass)
   d.commit()
   d=Die(self,'Arm.'+k if not i else 'Sleeve.'+k,'Anchor • '+label+k)
   d.rod(start+V((-s*41.,0.,0.)),start,8.3,c.awl,d.n0(27))
   d.rod(start+V((-s*33.,0.,0.)),start-X*s*16.,12.7,c.sun,d.n0(29))
   d.rod(start-X*s*18.,start-X*s*15.,13.,c.brass,d.n0(23))
   d.commit()
 def hands(self,s,k):
  c=self.c;g=Die(self,'Palm.'+k,'Glove and knuckles '+k)
  with g.xf((s*248.,-27.,857.)):
   g.lathe((0.,0.,0.),[(23.,-35.),(30.,-24.),(32.,-14.),(30.,-9.),(26.,-4.)],c.sun,g.n0(41))
   g.trim((0.,0.,-11.),31.,1.81,c.flash,38)
   g.trim((0.,0.,-17.),31.61,2.,c.brass,38)
   U=np.linspace(0,tau,g.n0(38),endpoint=False)
   rows=[]
   for z,w,d,y0 in [(-97.,9.,32.,-13.),(-92.,15.,39.,-12.),(-85.,18.,42.,-11.),(-69.,21.,43.,-8.),(-55.,22.,41.,-8.),(-31.,26.,36.,-5.),(-22.,23.,29.,-1.)]:
    rows.append([meridian(t,z,w,d,d,y0,.783) for t in U])
   g.rows(rows,c.awl,sm=True,cap=True)
   for j in range(4):
    y=-38.+j*20.
    line=chain([(s*12.,y,-93.),(s*19.,y*.941,-66.),(s*21.,y*.769,-45.),(s*18.,y*.641,-25.)],4)
    strip(g,line,5.731,c.gilt)
    g.rod((s*7.,y,-94.),(s*7.,y,-66.),6.,c.shade,13)
  g.commit()
  for j in range(5):
   for i in range(3):
    n=f'finger{j+1}-{i+1}.'+k
    g=Die(self,n,'Phalanx • '+n)
    p=self.j0(n)*1000.;q=self.j1(n)*1000.
    d=(p-q).length
    r=[9.18,9.19,8.1][i]*(1.111 if not j else .947)
    g.hinge(p,Y,r*.77,r*1.53,c.awl)
    with g.axis(p,q-p):
     g.lathe((0.,0.,0.),[(.791*r,2.),(.857*r,4.),(r,6.),(r*.947,d-3.7),(.84*r,d-.2),(.717*r,d+.147)],c.sun,g.n0(26))
     g.trim((0.,0.,d-4.),r*.936,.63,c.lip,25)
     g.trim((0.,0.,6.),r,.74,c.flash,25)
     if i==2:g.oval((0.,0.,d),(r*.72,r*.72,r*.43),c.gilt,18,9)
     if not self.lod:
      for a in [0.,pi]:g.block((sin(a)*r,cos(a)*r*.969,.526*d),(4.,.871,d*.441),c.awl)
    g.commit()
 def gesture(self,f,a,n,sway):
  A={}
  for s,k in SIDES:
   u=(a-n*.53) if s<0 else n*.35
   A['Arm.'+k]=(4.94-13.64*u+1.56*sway,-s*(11.13+4.73*u),-s*(9.92+20.3*u))
   A['Sleeve.'+k]=(-43.7-44.17*u-3.82*sway,0.,0.)
   A['Palm.'+k]=(14.23-27.*u,4.13*s,-s*(17.1+11.*u))
   for i in range(5):
    for j in range(3):
     angle=(15.+9.*j+5.*i)*(1.-.837*u)
     if i==0:angle=[-8.,14.,25.][j]*(1.-.541*u)
     A[f'finger{i+1}-{j+1}.'+k]=(((i-2.5)*3.372*u if not j else 0.),s*angle*(.531 if not j else 1.),s*(1.94*i if j==0 else 0.))
  return A
 def recital(self):
  for f in range(1,97,2):
   a=step(f,5.,44.)
   n=step(f,49.,78.)
   g=step(f,57.,66.)*step(f,94.,72.)
   key0=dict(Chest=(2.73*a,-3.1*a,-8.*a),Neck=(2.71*g,.46*a,2.99*a-5.8*n),Head=(-6.66*a+13.26*g,7.33*n,27.*a-43.*n))
   if flag('salute'):key0.update(self.gesture(f,a,n,g))
   self.cue(f,key0)
  linear_keys(self.armature)
def figure(lod):
 a=Herald(lod=lod)
 a.recital()
 return a
