"""The Kel Dor councillor. New surfaces using study 06, dimensions in mm.
The gilt lattice of the breathing mask is made of crossed wires and an
inner dark baffle. The sensory organs are independent of the faceplate."""
from atelier.cutter import *
from atelier.ease import sf
from math import exp
def rind():
 name='Kel Dor • living bronze'
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,'b76943')
 p=g.node('Attribute',attribute_name='Scale bed').outputs['Vector']
 u,v,w=g.xyz(g.node('Attribute',attribute_name='Cartilage').outputs['Vector'])
 # Angle-dependent translucent keratin with darker fissures in the panel folds.
 line=g.noise(p,186.,3,.629,.537)
 salt=g.noise(p,826.,3,.71,.37)
 dent=g.noise(p,63.,5,.743,.317)
 base=g.mix('60241b','a7442d',g.map(dent,.183,.573,.0,1.))
 base=g.mix(base,'cb8143',g.map(line,.234,.796,.0,.593))
 delv=g.map(g.add(g.mul(u,.68),g.mul(v,.32)),-.511,.156,.093,1.)
 base=g.mix('501e14',base,delv)
 base=g.tint(base,g.madd(salt,1.063,.471))
 knobs=g.map(dent,.62,.769,.0,.73)
 base=g.mix(base,'dca77a',g.mul(knobs,delv))
 base=g.mix(base,'722b17',g.mul(w,.693))
 d=g.node('TexVoronoi',feature='DISTANCE_TO_EDGE')
 g.set(d,'Vector',p)
 g.set(d,'Scale',219.)
 wall=g.map(d.outputs['Distance'],.012,.066,0.,1.)
 base=g.tint(base,g.madd(wall,.117,.866))
 n=g.bump(salt,.000226,.456)
 n=g.bump(line,.00062,.696,n)
 n=g.bump(dent,.0014,.71,n)
 n=g.bump(wall,.00018,.263,n)
 r=g.add(g.madd(delv,-.109,.536),g.madd(dent,.196,-.119))
 g.result(g.bsdf(base,r,.014,n,Subsurface_Weight=.148,Subsurface_Radius=(1.,.572,.301),Subsurface_Scale=.0034,Sheen_Weight=.047,Specular_IOR_Level=.348,Coat_Weight=.117,Coat_Roughness=.326))
 return m
def tile(a,ob,pts,bed=None):
 attr(ob,'Scale bed','FLOAT_VECTOR','POINT',pts)
 if bed is not None:attr(ob,'Cartilage','FLOAT_VECTOR','POINT',bed)
def crease(a,ob,v,d,name):
 if not ob.data.shape_keys:ob.shape_key_add(name='Basis',from_mix=False)
 block=ob.shape_key_add(name=name,from_mix=False)
 block.slider_min=-.317;block.slider_max=1.37
 block.data.foreach_set('co',np.ascontiguousarray(v+d,dtype='f').ravel())
 a.add_expr(block,name)
def head(a):
 tier='hero' if a.lod==0 else 'player' if a.lod==1 else 'long'
 org=V((0.,0.,a.j0('eye.L').z))
 with np.load(AS/'cast'/('Dor_'+tier+'.npz')) as obj:
  v=obj['v'];fs=obj['f'];u,t=obj['cv'].T
 x,y,z=v.T
 c=np.abs(x)
 # Lower the back of the crown into the tendons of the neck.
 v[:,2]-=sf(z,42.,123.)*3.
 pos=v*.001+np.array(org)
 ob=a.mesh('Kel Dor • brow and lateral chambers',pos,fs.tolist(),a.rind,'Head',subd=1 if a.lod<2 else 0)
 # The quad contour has an extraordinary vertex beside each short crease.
 # A single finite Catmull-Clark split avoids the dense limit stencils.
 for m in ob.modifiers:
  if m.type=='SUBSURF':m.use_limit_surface=False;m.quality=1
 a.skin_surface=ob
 q=(1.,.376,.214)[min(a.lod,2)]
 tile(a,ob,v*.001,np.c_[u*q*1.74,t*q*.491,sf(z,-17.,-74.)])
 if a.lod<2:
  top=sf(y,-82.,-143.)*np.exp(-((z-26.)/35.)**2)
  b=np.exp(-((c-34.)/23.)**2)*top
  crease(a,ob,pos,np.c_[np.sign(x)*(-.0016*b),.0016*top,.0064*b+.0028*top],'brow')
  b=sf(y,-15.,-76.)*sf(c,54.,87.)*np.exp(-((z+11.)/46.)**2)
  crease(a,ob,pos,np.c_[np.sign(x)*(.0037*b),-.0028*b,-.0054*b],'part')
  crease(a,ob,pos,np.c_[np.sign(x)*(-.0016*b),-.0025*b,.0048*b],'blink')
 # Strong throat to bridge the narrow line under the filter and collar.
 rows=[];W=[]
 for z0,r,w,y0 in [(-216,86,77,-12),(-179,76,64,-12),(-152,66,58,-19),(-118,56,57,-26),(-86,59,62,-37),(-61,67,63,-33),(-39,69,70,-32),(-17,62,63,-31)]:
  row=[]
  for h in np.linspace(.0,tau,68,endpoint=False):
   fold=2.6*cos(7.*h+.038*z0)+1.9*cos(h*12.+.67)
   row.append(org+V(((r+fold)*sin(h),y0-(w+fold)*cos(h),z0))*.001)
   W.append(linear_combo('Chest','Head',step(z0,-184.,-70.)))
  rows.append(row)
 ob=surfaceloft(a,'Kel Dor • throat',rows,a.rind,weights=W,wrap=True)
 tile(a,ob,np.asarray(rows).reshape(-1,3))
 return org
def face(a):
 a.rind=rind()
 org=head(a)
 if 'filter' in sc().get('Variant','').split('+'):mask(a,org)
 if 'coronet' in sc().get('Variant','').split('+'):
  for ob in tuple(a.co.objects):
   if ob.type=='MESH' and 'throat' not in ob.name.split(' • ')[-1][:8] or ob.type=='MESH' and 'Mask •' in ob.name:
    me=ob.data
    src=([me.vertices]+[q.data for q in me.shape_keys.key_blocks]) if me.shape_keys else [me.vertices]
    for data in src:
     p=np.empty(len(data)*3,'f');data.foreach_get('co',p);p=p.reshape(-1,3)
     pos=(p-np.asarray(org))*np.array([1.113,1.108,1.079])+np.asarray(org)+[0.,-.0021,-.02191]
     data.foreach_set('co',pos.astype('f').ravel())
    me.update()
 if 'claws' in sc().get('Variant','').split('+'):
  from atelier.hands import kel
  kel(a)
 else:
  from cast.features import hands
  hands(a,a.rind)
  for o in a.co.objects:
   if 'Hand  /' in o.name:tile(a,o,np.array([p.co for p in o.data.vertices]))

class Filtration:
 def __init__(self,a):
  # A dark alloy in satin finish. Under the chamfer the passivated surface
  # is worn away, revealing the original nickel and a small amount of copper.
  self.black=surface('Seal • lignum','23181b',.482,.06,'brown_leather',.097,.329,.000211,variation=.113,locked=True)
  self.iron=surface('Kel Dor • hematite','474040',.306,.736,'grey_plaster_02',.114,.46,.000113,variation=.223,locked=True)
  self.brass=surface('Kel Dor • polished rim','a07145',.269,.823,'grey_plaster_02',.161,.239,.000084,variation=.162,locked=True)
  self.bronze=surface('Kel Dor • whaleback','795038',.451,.473,'brown_leather',.211,.37,.000173,variation=.261,locked=True)
  self.nickel=surface('Kel Dor • bezel','aa9a84',.261,.837,'grey_plaster_02',.079,.216,.000046,variation=.164,locked=True)
  self.soot=surface('Seal • graphite','181418',.371,.419,'grey_plaster_02',.073,.429,.000093,locked=True)
  self.lens=mat('Kel Dor • smoked glass','0d1016',.202,.294,Specular_IOR_Level=.378,Coat_Weight=.64,Coat_Roughness=.064)
  self.shell=a.rind
def guard(a,org,M):
 g=a.group('Mask • pierced oculars',.000161)
 def oval(t,r):
  # Flat at the bridge, upswept near the hinge.
  x=28.78*cos(t)*r
  z=17.4*sin(t)*r+.157*x+.836*cos(t*2.)*r+.71*cos(t*3)*r
  z-=2.74*step(x,14.,28.)*step(z,6.,13.)
  return 32.+x,z
 def line(x,z,d):
  return -166.+.00755*x*x+.0061*z*z+d
 with g.xf(org,0,.001):
  for s in [-1,1]:
   n=68 if a.lod<2 else 39
   rows=[];seams=[]
   profile=[(.017,-8.6),(.16,-8.4),(.416,-7.61),(.69,-6.41),(.759,-5.68),(.762,-6.14),(.817,-6.36),(.839,-6.87),(.866,-6.91),(.91,-6.59),(.954,-6.84),(1.03,-4.92),(1.082,-2.76),(1.139,-2.11),(1.165,-2.94),(1.191,-2.69),(1.227,-.91),(1.232,3.7),(1.274,12.1),(1.191,20.),(1.216,32.)]
   m=[M.lens]*4+[M.soot,M.soot,M.iron,M.nickel,M.iron,M.brass,M.iron,M.iron,M.bronze,M.brass,M.brass,M.brass,M.black,M.black,M.bronze,M.black]
   for r,d in profile:
    row=[]
    for t in np.linspace(0.,tau,n,endpoint=False):
     x,z=oval(t,r)
     if x<.86:x=x*.498+.316
     row.append((s*x,line(x,z,d),z))
    rows.append(row)
   g.rows(rows,m,sm=True,cap=True,rev=s>0)
   for k in (5,9,14):
    g.rope(rows[k],.44 if k!=9 else .667,M.nickel if k!=9 else M.iron,7,loop=True)
   # Fine physical cross-bars over the dark lens. Inside shadow material.
   if a.lod<2:
    for u in [-1,1]:
     for b in np.arange(-.694,.761,.151):
      # family of 45-degree chords across a unit disc
      q=np.sqrt(.741**2-b**2)
      path=[]
      for v in np.linspace(-q,q,13):
       xh,zh=(b+v)*.707,u*(b-v)*.707
       r=hypot(xh,zh)
       x,z=oval(atan2(zh,xh),r)
       path.append((s*x,line(x,z,-9.134+r*r*4.271+u*.171),z))
      g.rope(path,.311 if a.lod==0 else .369,M.iron if u>0 else M.soot,6)
   if 'biconvex' in sc().get('Variant','').split('+'):
    # A replaceable, optically polished shield over the actual weave of
    # the filter. Seat its perimeter in the front of the nickel rebate.
    cover=[]
    for r in (.012,.091,.178,.268,.361,.46,.545,.621,.684,.739,.764,.778,.781):
     row=[]
     for t in np.linspace(0.,tau,n,endpoint=False):
      x,z=oval(t,r)
      depth=-12.67+8.45*r*r+2.644*step(r,.764,.781)
      row.append((s*x,line(x,z,depth),z))
     cover.append(row)
    optic=glass('Kel Dor • replaceable filter shield','#e5f2f8',.128,.116)
    first=len(g.v)
    g.rows(cover,optic,sm=True,rev=s>0)
    g.face(tuple(range(first,first+n))[::1 if s>0 else -1],optic,True)
   for t in [.16,1.12,1.91,4.611,5.73]:
    x,z=oval(t,1.119)
    g.oval((s*x,line(x,z,-2.74),z),(1.147,.816,1.16),M.nickel,14,7)
   g.rope(spline([(s*68,-135,7),(s*66,-131,13),(s*68,-121.,24),(s*73,-112,28),(s*75,-103.,27)],8),2.61,M.bronze,15)
   with g.xf((s*66.,-132.,8.),(1.571,0.,s*.541)):
    g.cyl((0,0,0),5.54,8.61,M.bronze,28)
    g.cyl((0,0,4.34),4.41,1.26,M.iron,32)
    g.cyl((0,0,5.42),2.51,1.52,M.brass,28)
    g.block((0,0,6.29),(3.88,.93,.691),M.soot)
   g.oval((s*73,-113.,26.),(4.21,5.34,4.97),M.bronze,18,11)
  g.rope(spline([(-13,-169,8),(-7,-172,12),(0,-172,13),(7,-172,12),(13,-169,8)],6),2.31,M.iron,13)
  g.oval((0,-167.,-5.),(8.1,6.8,12.3),M.black,28,16)
 applied(a,g,'Head')

def beak(a,org,M):
 # Tapered ventilator, with the seal broad at the cheekbone. Each ring
 # is drawn back behind the cheek until it vanishes inside the flesh.
 g=a.group('Mask • throatpiece and filters',.000193)
 with g.xf(org,0,.001):
  profile=[(-131.,11.,-128.,31.),(-127.,17.,-126.,35.),(-118.,24.,-124.,42.),
   (-108.,28.,-122.,49.),(-95.,34.,-124.,54.),(-82.,41.,-123.,60.),
   (-72.,44.,-128.,59.),(-66.,47.,-131.,58.),(-63.,51.,-131.,58.),
   (-57.,57.,-128.,58.),(-54.,59.,-122.,60.),(-49.,61.,-119.,59.),
   (-44.,63.,-114.,61.),(-41.,65.,-113.,61.),(-36.,66.,-110.,60.),
   (-32.,66.,-109.,59.),(-28.,61.,-110.,56.),(-24.,55.,-112.,53.),
   (-21.,47.,-116.,49.),(-17.,31.,-121.,44.),(-12.,21.,-126.,42.),
   (-7.,16.,-127.,41.),(0.,10.,-136.,29.),(8.,7.,-146.,18.)]
  rows=[]
  for j,(z,rx,cy,ry) in enumerate(profile):
   row=[]
   for k in range(96):
    t=tau*k/96
    u=sin(t);v=cos(t)
    jaw=(.39*exp(-((abs(u)-.83)/.116)**2)+.27*exp(-((abs(u)-.54)/.066)**2))
    cheek=step(z,-69.,-40.)*step(z,-18.,-32.)
    x=(rx+2.41*jaw)*u
    y=cy-ry*v-8.1*jaw*step(v,.1,.34)-1.83*cos(6*t)*step(v,.93,1.)
    y+=7.6*step(z,-37.,-84.)*step(abs(u),.544,.973)
    h=z+abs(u)*9.*cheek+4.*cos(2*t)*step(z,-91.,-127.)
    row.append((x,y,h))
   rows.append(row)
  g.rows(rows,[M.soot,M.iron,M.black,M.iron,M.iron,M.soot,M.soot,M.iron,M.iron,M.iron,M.iron,M.bronze,M.bronze,M.bronze,M.brass,M.bronze,M.bronze,M.black,M.black,M.iron,M.black,M.iron,M.black],sm=True,cap=True)
  for j in (1,3,5,8,10,14,16):
   g.rope(rows[j],.747,M.nickel if j in (1,5,14) else M.bronze if j==3 else M.soot,8,loop=True)
  # Front grille. Diamond border with slightly concave sides.
  knit=[(0,38),(16,16),(29,5),(30,-5),(21,-12),(14,-19),(8,-32),(0,-39),(-8,-32),(-14,-19),(-21,-12),(-30,-5),(-29,5),(-16,16)]
  outline=spline(knit,6,True)
  def surface_point(x,z,delta=0.):
   return V((x,-195.4+.0096*x*x+.0106*z*z+.071*z+delta,z-51.))
  rows=[]
  for f,k in [(.031,.6),(.68,.32),(.81,-.69),(.861,-1.),(.89,-1.83),(.93,-1.96),(.97,-1.78),(1.,-1.),(1.021,.41),(1.051,3.3),(1.086,7.01),(1.112,11.),(1.017,26.),(.973,45.)]:
   rows.append([surface_point(p.x*f,p.y*f,k) for p in outline])
  g.rows(rows,[M.black,M.black,M.soot,M.iron,M.bronze,M.nickel,M.iron,M.iron,M.bronze,M.bronze,M.iron,M.iron,M.black],sm=True,cap=True,rev=False)
  for i in [2,4,8,9]:
   g.rope(rows[i],.581 if i<6 else .733,M.nickel if i==4 else M.iron if i==8 else M.brass,8,loop=True)
  for j in [-1,1]:
   for k in np.arange(-26.,28.,4.31):
    # Clip each wire against the chamfer instead of drawing the screen as an image.
    path=[]
    for x in np.linspace(-25,25,65):
     y=k+j*x
     if abs(y)/31.7+abs(x)/26.1<.954:path.append(surface_point(x,y,-1.25+.424*j+.216*sin(x*1.642)))
    if len(path)>1:g.rope(path,.514 if j==1 else .471,M.iron if j<0 else M.nickel,6)
  for s in [-1,1]:
   def cable(pts,rad,ma):
    path=spline([(s*x,y,z) for x,y,z in pts],5)
    g.rope(path,rad,ma,16)
   cable([(0,-168,9),(9,-168,6),(17,-165,-2),(29,-158,-11),(46,-146,-15),(62,-129,-9),(64,-114,3)],4.72,M.bronze)
   cable([(4,-178,-13),(18,-176,-24),(35,-164,-30),(47,-158,-25),(55,-147,-18),(64,-133,-12),(69,-113,-19)],3.08,M.iron)
   cable([(16,-159,-119),(29,-152,-102),(42,-147,-78),(56,-147,-62),(62,-138,-46),(59,-131,-28)],4.16,M.black)
   cable([(9,-166,-116),(16,-173,-92),(29,-169,-67),(36,-163,-51),(39,-162,-44)],2.22,M.bronze)
   cable([(19,-157,-110),(27,-157,-101),(41,-152,-71),(57,-145,-59),(64,-133,-51)],1.31,M.nickel)
   # Ferrules seal both free ends at the cheek and clamp the lower lines.
   for x,y,z,r,t in [(15.9,-158.,-117.,5.3,.61),(58.,-130.,-28.7,5.14,-.29),(9.,-166.,-116.,3.1,.351),(38.,-164.,-43.,3.45,.33)]:
    with g.xf((x*s,y,z),(.191,t*s,0.)):
     g.lathe((.0,.0,.0),[(r*.77,-5.),(r*1.1,-4.),(r*1.1,-3.),(r,-2.),(r,2.4),(r*1.28,3.),(r*1.28,4.),(r,5.)],[M.bronze,M.nickel,M.iron,M.bronze,M.nickel,M.iron,M.iron],27)
    g.rod((s*x,y,z),(s*x,y+19.,z+2.),r*.8,M.iron,19)
   # Two conical atmospheric probes, not solid teeth.
   z0=V((s*36.,-133.,-88.))
   direc=V((-s*.143,-.393,-1.)).normalized()
   with g.xf(z0,direc.to_track_quat('Z','Y')):
    q=[(8.,-13.),(11.,-9.),(11.,-3.),(10.,22.),(8.2,26.),(7.9,32.),(7.1,36.),(6.5,41.),(5.7,52.),(3.4,78.),(1.56,100.),(.62,105.)]
    g.lathe((0,0,0),q,[M.iron,M.bronze,M.iron,M.black,M.brass,M.nickel,M.brass,M.nickel,M.bronze,M.nickel,M.brass],40)
    for t in (22.,25.,28.,36.,44.):g.hoop((0.,0.,t),9.94-.146*(t-22.),.862,M.iron if t==28 else M.nickel,34,9)
    g.hoop((0.,0.,2.),11.34,1.43,M.bronze,31,8)
    for j in range(8):
     with g.xf(r=j*tau/8.):
      g.rounded((0.,9.74,11.),(3.1,1.97,13.3),1.45,M.soot,'XZ')
   # Three inset ventilation channels pressed onto the actual side of the mask.
   for i in (10,11,12):
    path=[]
    for k in range(10,20):
     z,rx,cy,ry=profile[i]
     t=tau*(k+.41)/96.
     d=sin(t);c=cos(t)
     jaw=.39*exp(-((d-.83)/.116)**2)+.27*exp(-((d-.54)/.066)**2)
     y=cy-ry*c-8.1*jaw+7.6*step(z,-37.,-84.)*step(d,.544,.973)
     h=z+d*9.*step(z,-69.,-40.)*step(z,-18.,-32.)
     path.append((s*(rx+2.41*jaw+.58)*d,y-c*.47,h))
    g.rope(path,.921,M.soot,9)
   for z in (-81.,-70.,-64.):
    g.oval((s*(21+(z+81)*.733),-172.7,z),(2.22,2.39,2.14),M.nickel,16,9)
  # asymmetrical knurled adjustment wheel below the bridge
  for t in (-.778,.778):
   with g.xf((t*16.3,-166.,-121.),r=(1.174,-.46*t,.33*t)):
    g.cyl((0,0,0),3.1,9.,M.iron,27)
    g.hoop((0,0,4.),2.91,.677,M.nickel,22,6)
    g.cyl((0,0,5.),1.73,1.43,M.brass,22)
  # One recessed rotary inlet ahead of the throat.
  with g.xf((0.,-166.,-109.),r=(1.71,0,0)):
   g.lathe((0,0,0),[(8.,-8.),(10.,1.),(10.,5.),(9.,8.),(7.,9.),(6.,9.),(6.,7.),(4.8,6.)],[M.bronze,M.black,M.bronze,M.nickel,M.iron,M.black,M.soot],48)
   g.cyl((0,0,7.24),2.84,1.72,M.brass,24)
   for t in range(8):
    with g.xf(r=t*tau/8):
     g.rounded((0.,5.,7.1),(1.4,5.,1.6),.61,M.iron,'XY')
 applied(a,g,'Head')

def mask(a,org):
 M=Filtration(a)
 guard(a,org,M)
 beak(a,org,M)
 g=a.group('Mask • sensor tubes',.000123)
 with g.xf(org,0,.001):
  for s in [-1,1]:
   p=spline([(s*x,y,z) for x,y,z in [(94,-78,-20),(95,-84,-34),(87,-87,-49),(78,-94,-62),(79,-111,-78),(82,-125,-89),(76,-136,-96),(52,-139,-103),(37,-135,-105)]],7)
   rs=[13.4-8.38*step(t,0.,.51)+2.*sin(pi*t)*sin(t*8.1)**4 for t in np.linspace(0.,1.,len(p))]
   j=43
   g.rope(p[:j+1],rs[:j+1],M.shell,22)
   g.rope(p[j-1:],5.76,M.nickel,22)
   for j in [13,26,28,36,38,40,41,44,46,49,52,53]:
    with g.xf(p[j],(p[j+1]-p[j-1]).to_track_quat('Z','Y')):
     g.cyl((0,0,0),rs[j]+1.223,2.81,M.brass if j in (28,44,49,53) else M.iron,27)
 ob=applied(a,g,'Head')
 tile(a,ob,g.v)

