"""Unit-specific tailoring • the captain and the marshal.
27. Chest carrier, shoulder fan, open sidearms, canvas half-skirts.
28. Back unit, high-gain antenna and a belt attachment.
These parts travel separately from the body glove.
"""
from atelier.legion import *
def brevet(a):
 if a.edition==28:
  booster(a)
  aerial(a)
  dispatch(a)
 elif a.edition==27:
  captain(a)
def booster(a):
 c=a.c
 # The dark central assembly bolts to the recess of the standard shell.
 g=Mould(a,'Chest','Propulsion unit • louvered core',1.28)
 g.rounded((0.,175.,1324.),(167.,38.,207.6),11.,c.plug,'XZ')
 g.rounded((0.,188.4,1314.),(141.,37.,272.),16.,c.lime,'XZ')
 with g.xf((0.,223.,1134.)):
  g.lathe((0.,0.,0.),[(26.,.0),(31.,5.),(31.,11.),(22.,18.),(23.,29.),(28.,30.),(28.,43.),(25.,49.),(25.,253.),(22.,261.),(21.,272.),(22.,311.)],c.gun,44)
  g.cyl((0.,0.,-.3),21.,3.,c.core,44)
  g.trim((0.,0.,-.61),21.6,1.9,c.steel)
  for i in range(19):
   g.trim((0.,0.,57.+i*9.98),25.4,2.11,c.lime if i%4 else c.plug)
  g.extrude([(-18.,62.),(-12.,44.),(12.,44.),(18.,62.),(18.,202.),(12.,222.),(-12.,222.),(-18.,202.)],19.,10.,c.lime)
  g.rounded((0.,29.,131.),(24.,3.7,119.),3.7,c.core,'XZ')
  for z in range(82,181,8):g.block((0.,31.1,z),(21.,4.,2.66),c.gun)
  g.rounded((0.,9.,302.),(44.,57.,79.),7.,c.steel,'XZ')
  g.rounded((0.,38.,302.),(35.,4.31,69.),4.,c.chalk,'XZ')
  for i in range(3):g.block((0.,40.71,284.+16.*i),(31.,2.8,2.11),c.plug)
  g.pin((0.,40.1,323.),Y,5.84,c.gun)
  g.cyl((0.,0.,345.),15.,16.8,c.plug,33)
  g.cyl((0.,0.,353.),16.5,6.8,c.pearl,33)
 for s in (-1.,1.):
  g.block((s*57.,182.,1404.),(61.,52.,37.),c.steel,(0.,.22*s,0.))
  g.block((s*57.,182.,1229.),(68.,47.,39.),c.gun)
  for z in (1236.,1391.):
   with g.axis((s*47.,224.,z),s*X):
    g.cyl((0.,0.,0.),14.,69.,c.steel,28)
    g.trim((0.,0.,-12.),16.,1.5,c.gun)
 g.v=[(x,y+.0062,z*.933+.106) for x,y,z in g.v]
 g.commit()
 # Twin asymmetric fairings. Curved front edge, tight return to each hinge.
 g=Mould(a,'Chest','Propulsion unit • twin shields')
 U=g.wheel(94)
 for s in (-1.,1.):
  def at(t,i,e=0.):
   z,off,w,d,f,y=[(1108.,43.,4.,8.,9.,199.),(1113.,48.,15.,18.,27.,202.),
    (1129.,53.,23.,33.,39.,203.),(1169.,58.,32.,38.,51.,204.),
    (1233.,66.,43.,46.,62.,206.),(1317.,75.,52.,51.,64.,204.),
    (1389.,71.,48.,57.,61.,202.),(1436.,59.,35.,48.,54.,201.),
    (1461.,48.,26.,37.,46.,201.),(1476.,42.,19.,26.,32.,201.),
    (1482.,37.,11.,14.,19.,201.),(1483.,36.,9.,11.,13.,201.)][i]
   p=meridian(t,z,w+e,d+e,f+e,y,.815)
   p.x=(p.x+off)*s
   p.y-=max(.0,sin(t))*step(z,1154.,1311.)*20.34
   return p
  rows=[[at(t,i) for t in U] for i in range(12)]
  g.rows(rows,c.pearl,cap=True,sm=True,rev=s<0)
  for t in (1.51,2.13,-2.682):
   strip(g,chain([at(t,i,.1) for i in range(1,11)],6),.894,c.plug)
  for i in (2,7):
   strip(g,rows[i],1.24,c.chalk,True)
  for i in (3,6):
   g.pin(at(1.534,i,.8),s*X,4.41,c.steel)
  for i in range(7):
   t=1.744+.086*i
   path=chain([at(t,j,1.147) for j in (3,4,5)],7)
   strip(g,path,1.467,c.chalk)
 g.v=[(x,y+.0062,z*.933+.106) for x,y,z in g.v]
 g.commit()
def aerial(a):
 # Cant the aerial out from the visor. The mast belongs to the shoulder,
 # so it follows the left arm on the march.
 from atelier.rerebrace import elbow
 c=a.c;p,q,r=elbow(a,'L')
 g=Mould(a,'Arm.L','Spaulder • aerial',.529)
 P=(-Z).rotation_difference((q-p).normalized())
 with g.xf(p,P):
  with g.xf((51.,-56.,42.),Q(Y,.531)@Q(X,-.149)):
   g.lathe((0.,0.,0.),[(21.,-17.),(21.,8.),(19.,14.),(17.,16.),(17.,36.),(13.,52.),(11.,68.),(9.,71.)],c.enamel,38)
   g.trim((0.,0.,17.),17.,1.31,c.steel)
   g.trim((0.,0.,29.),17.,.927,c.chalk)
   g.lathe((0.,0.,0.),[(8.,62.),(8.,73.),(5.,74.),(4.61,160.),(3.63,174.)],c.gun,27)
   g.cyl((0.,0.,170.),4.41,18.,c.lip,27)
   for i in range(4):g.trim((0.,0.,85.+i*3.674),4.97,.916,c.steel,24)
 g.commit()
def dispatch(a):
 c=a.c
 g=Mould(a,'Base','Belt • pouch, dispatch receiver R',.917)
 with g.xf((-212.,-16.,1068.)):
  g.rounded((-.38,.0,-1.),(47.31,146.,107.),8.43,c.enamel,'YZ')
  g.rounded((-23.,.0,9.),(8.,135.,73.),5.81,c.enamel,'YZ')
  for y in [-49.,49.]:
   g.rounded((-28.,y,-8.),(7.,16.,58.),2.326,c.pearl,'YZ')
   g.pin((-31.,y,-26.),-X,4.)
  g.block((-27.3,0.,11.),(2.1,43.,4.),c.gun)
 g.commit()


def canvas(variant):
 name='Oilskin • '+variant
 if db.materials.get(name):return db.materials[name]
 lo,hi,edge={'black':('12131b','36333a','776c5e'),'piping':('142950','2f559f','647c96'),'flap':('181922','2d3647','655646'),'binding':('101017','2f2d34','847977'),'slate':('222b36','39445a','73675e')}[variant]
 m,g=startmat(name)
 p=g.node('Attribute',attribute_name='cut').outputs['Vector']
 x,y,z=g.xyz(p)
 b=g.noise(p,8.51,4,.731,.617)
 low=g.noise(p,37.8,5,.711,.418)
 grain=g.noise(p,441.,3,.71,.521)
 flecks=g.noise(p,1228.,2,.67)
 lines=g.val('SINE',g.madd(g.add(z,g.mul(.368,x),g.mul(.559,y)),5138.,g.mul(low,19.41)))
 dirt=g.add(g.mul(b,.491),g.mul(.383,low),g.mul(.411,grain),g.mul(flecks,.262),g.mul(.236,g.map(z,.754,.44,0.,1.)))
 bed=g.mix(lo,hi,g.map(g.add(g.mul(.61,b),g.mul(.39,low)),.271,.719,0.,1.))
 masked=g.mix(bed,edge,g.map(dirt,1.011,1.273,0.,.751))
 mask=g.tint(masked,g.add(.581,g.mul(grain,.527),g.mul(flecks,.31),g.mul(.064,lines)))
 n=g.bump(lines,.000118,.218)
 n=g.bump(low,.000638,.317,n)
 n=g.bump(grain,.00036,.66,n)
 n=g.bump(flecks,.000215,.515,n)
 rough=g.add(.332 if variant=='flap' else .424,g.mul(.112,low),g.mul(.196,grain),g.mul(.14,flecks))
 g.result(g.bsdf(mask,rough,.036,n,Sheen_Weight=.143,Sheen_Tint='#66606c',Specular_IOR_Level=.271))
 return m
def captain(a):
 c=a.c
 c.vest=canvas('black');c.blue=canvas('piping');c.binding=canvas('binding');c.band=canvas('slate');c.case=canvas('flap')
 c.stitch=mat('Oilskin • stitch','484953',.69,.012)
 collar(a)
 fan(a)
 bandolier(a)
 if flag('skirts'):
  from atelier.kama import dress
  dress(a)
def collar(a):
 c=a.c
 g=Mould(a,'Chest','Mantle • dark yoke')
 T=g.wheel(136)
 def at(t,f,h=0.):
  right=step(sin(t),.03,-.93);left=step(sin(t),-.016,.77)
  side=step(abs(sin(t)),.26,.947)
  front=step(cos(t),.05,.861)
  back=step(-cos(t),.1,.776)
  y=-6.-6.1*(1.-f)
  head=1539.+11.7*side+4.2*left
  base=1532.-108.*front-51.*back+14.*left+14.*side
  p=meridian(t,lerp(head,base,f)+h+13.*sin(f*pi),88.+f*(104.+33.*left-29.*right),94.+79.*f,91.+64.*f,y,.84)
  p.x-=13.*side*right
  p.y+=12.*f*side*front-9.34*f*front*step(abs(sin(t)),.214,.71)
  p.z+=4.71*front*step(abs(sin(t)),.23,.7)*f
  p.z-=12.*step(abs(sin(t)),.49,.96)*step(f,.987,.213)
  return p
 layers=[(0.,-13.),(.0,-1.),(.03,3.),(.08,5.),(.167,5.),(.41,4.),(.561,4.6),(.87,6.),(.928,6.1),(.982,4.3),(1.,.41),(.991,-8.),(.971,-12.),(.461,-14.)]
 rows=[[at(t,u,d) for t in T] for u,d in layers]
 g.rows(rows,c.case,sm=True,loop=True,rev=True)
 for j in [3,7,10]:
  strip(g,rows[j],2.1 if j==10 else 1.32,c.binding,True)
 for t in (-1.27,-.34,.14,.83,2.473,-2.38):
  strip(g,chain([at(t,u,d+.237) for u,d in layers[3:10]],6),1.52,c.binding)
 for d in (.21,.33):
  strip(g,[at(t,d,4.89) for t in T],.687,c.stitch,True)
 g.commit()
def fan(a):
 c=a.c
 # u is the cross-section from the neck, t the sweep over the shoulder.
 def curve(u,t,h=0):
  f=sin(t);up=cos(t)
  x=144.+221.*u-130.*abs(f)**1.67*u
  x+=8.7*up+24.*u*(1.-u)
  y=-10.6+(101.+65.*u)*f-7.72*step(-f,.2,.89)
  z=1575.-83.*u*u+32.*sin(pi*u)
  z-=abs(f)**1.94*(66.+13.6*u+17.*(1.-u))
  z+=11.37*sin(pi*u)
  z+=12.*f
  return V((x+u*.281*h,y+f*.532*h,z+h*up+.271*h*abs(f)))
 def lay(label,matl,dx,dt,levels):
  g=Mould(a,'Chest',label)
  U=g.arc(32,dx,1.-dx);T=g.arc(62,-1.414+dt,1.441-dt)
  rows=[]
  for u in U:
   row=[]
   for t in T:row.append(curve(u,t,levels[0]))
   rows.append(row)
  g.rows(rows,matl,wrap=False,sm=True)
  under=[[curve(u,t,levels[1]) for t in T] for u in U]
  g.rows(under,matl,wrap=False,sm=True,rev=True)
  P=rows[0][:-1]+[r[-1] for r in rows[:-1]]+rows[-1][:0:-1]+[r[0] for r in rows[:0:-1]]
  Q0=under[0][:-1]+[r[-1] for r in under[:-1]]+under[-1][:0:-1]+[r[0] for r in under[:0:-1]]
  g.rows([P,Q0],matl,sm=True,rev=True)
  strip(g,P,2.72 if dx==0. else 1.71,c.binding,True)
  strip(g,Q0,2.27,c.binding,True)
  if dx>0.:
   for f0 in (.29,.752):
    strip(g,[curve(t,f0-.832+.275*t,levels[0]+.39) for t in U],.69,c.blue)
   for t in (0,-1):
    path=[curve(u,T[t]+(.034 if not t else -.034),levels[0]+.33) for u in U]
    strip(g,path,.59,c.band)
  g.commit()
 lay('Pauldron • rolled leather',c.case,.0,.0,(4.,-14.1))
 lay('Pauldron • blue insert',c.blue,.091,.137,(7.8,1.))
 g=Mould(a,'Chest','Mantle • retaining band')
 for u in (.019,.031,.956,.968):
  strip(g,[curve(u,t,4.446) for t in g.arc(73,-1.4,1.42)],.732,c.stitch)
 for t in (-1.36,1.38):
  for u in (.053,.952):
   p=curve(u,t,4.1)
   g.pin(p,(.211,sin(t),.43+cos(t)),3.761,c.gun)
 g.commit()
def bandolier(a):
 c=a.c
 g=Mould(a,'Chest','Mantle • signal cartridge rack',1.063)
 # Lift the right hand side to follow the pectoral facet.
 with g.xf((-89.,-169.,1396.),Q(Z,-.211)@Q(Y,.076)@Q(X,-.118)):
  g.rounded((0.,0.,0.),(99.,24.,159.),8.,c.case,'XZ')
  g.rounded((0.,-11.,-5.),(96.,8.,149.),7.,c.band,'XZ')
  for s in (-1.,1.):
   g.rounded((46.11*s,-17.,-6.),(5.,6.,139.),1.81,c.binding,'YZ')
  for n in (-1.,0.,1.):
   x=n*28.
   with g.xf((x,-22.,-3.)):
    g.rounded((0.,2.,0.),(26.,31.,138.),6.18,c.vest,'XZ')
    g.rounded((0.,-2.7,-7.),(25.,26.,113.),4.,c.case,'XY')
    g.rounded((0.,-3.,46.),(26.,30.,43.),2.,c.band,'XY')
    for z in (-33.,24.):
     g.block((0.,-15.7,z),(24.,3.1,3.6),c.lime)
    for sign in (-1.,1.):
     g.rod((sign*8.77,-15.73,-52.),(sign*8.77,-15.73,18.),.636,c.stitch,7)
    g.pin((0.,-18.1,41.),-Y,5.181,c.steel)
    g.pin((0.,-15.7,-52.),-Y,2.63,c.gun)
   g.rounded((x,-4.,85.),(22.,19.,23.),2.3,c.case,'XY')
   g.pin((x,-13.,85.),-Y,3.551,c.steel)
 g.commit()

