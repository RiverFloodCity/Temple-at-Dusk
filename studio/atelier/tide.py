"""Cranial skin patterns and articulated head tails. Units of the clay are mm from the eye line."""
from atelier.cutter import *
from atelier.ease import sf
def features(a):
 # Widen the bony orbit with the lid, cornea, tear duct and proxy fit.
 # Work on the neutral vertex set, before fitting the eye and eyelash proxies.
 v=a.v.copy();e=a.j0('eye.L')
 x,y,z=((v-np.array([0,e.y,e.z]))*1000).T
 u=np.abs(x)
 w=e.x*1000
 mask=sf(np.sqrt(((u-w)/35.)**2+(z/29.)**2),1.087,.558)*sf(y,25,5)
 gain=.143 if a.edition==4 else .215 if a.edition==9 else .063
 v[:,0]+=np.sign(x)*mask*(u-w)*gain*.001
 v[:,2]+=mask*(z*gain*1.24+(u-w)*.058)*.001
 v[:,1]+=mask*y*gain*.00082
 if a.edition==9:
  v[:,2]+=(np.tanh((z+1.5)*.37)*1.472-.71+1.32*np.tanh((u-w)/11.))*mask*.001*sf(abs(z),22.,8.)
  v[:,1]-=.00162*sf(y,21.,-5.)*sf(z,-18.,-5.)*sf(z,39.,13.)*mask
  if 'basin' in sc().get('Variant','').split('+'):
   lower=sf(z,-91.,-76.)*sf(z,-68.92,-70.12)*sf(y,-9.,-26.)*sf(u,24.,13.)
   v[:,1]-=.00181*lower
   v[:,2]+=.00084*lower+.00187*sf(u,10.,23.)*sf(u,38.,27.)*sf(abs(z+68.),19.,5.)*sf(y,-4.,-24.)
 a.v=v
 a.raw=(v/a.scale+a.center)[:,[0,2,1]]*np.array((1.,1.,-1.))
def earth(a,g,p,diff,rough,bump,soft,warm,frac):
 e=a.j0('eye.L')
 x,y,z=g.xyz(g.vec('MULTIPLY',g.vec('SUBTRACT',p,(0.,e.y,e.z)),(1000.,)*3))
 X=g.val('ABSOLUTE',x)
 front=g.mul(g.map(y,66,31,0.,1.),g.map(z,-131,-103,0.,1.))
 warp=g.add(g.madd(soft,2.271,-1.1355),g.madd(warm,.84,-.42),g.madd(frac,.92,-.46))
 # Curve the outer white slashes around the cheek. The same continuous
 # rest coordinates carry the design through eyebrow and mouth actions.
 uv=g.combine(g.madd(g.add(x,warp),.005,.5),g.madd(g.add(z,g.mul(warp,-.63)),.005,.5),0)
 ink=g.tex(AS/('cast/Alabaster.png' if a.edition==9 else 'cast/Mercury.png'),uv,'Non-Color')
 ink.extension='CLIP'
 ivory,kohl,lid=g.xyz(ink.outputs[0])
 light=g.wire(g.node('RGBToBW'),diff)
 base=g.tint('#ce582c',g.madd(light,1.167,.528))
 base=g.mix(base,g.tint(diff,(1.24,.393,.211)),.407)
 base=g.tint(base,g.madd(soft,.208,.902))
 lips=.5e3*(a.j1('oris05').z+a.j1('oris01').z-2*e.z)
 q=g.mul(front,g.map(g.val('ABSOLUTE',g.add(z,-lips)),18,7,0,1),g.map(X,27,17,0.,1.),g.map(y,-17,-27,0.,1.))
 base=g.mix(base,g.tint(diff,(.366,.119,.184)),q)
 if a.edition==9:
  base=g.tint('#c6413a',g.add(g.mul(light,1.55),g.mul(soft,.249),.327))
  base=g.mix(base,g.tint(diff,(1.58,.204,.272)),.327)
  if 'basin' not in sc().get('Variant','').split('+'):
   base=g.mix(base,g.tint(diff,(.288,.186,.196)),q)
 base=g.tint(base,(.787,.758,.791))
 base=g.mix(base,g.tint(base,(.441,.249,.349)),g.mul(lid,front,.9))
 base=g.mix(base,'#321821',g.mul(kohl,front,.919))
 white=g.mul(ivory,front,g.map(frac,.179,.332,.746,.987))
 if a.edition==9:
  # Keep the white off the vermilion border and allow the dark-lined
  # eyes to remain visible through the pale, almost porcelain pigment.
  white=g.mul(white,g.add(g.map(z,-31.,-23.,0.,1.),g.map(z,-73.,-78.,0.,.788)))
  if 'basin' in sc().get('Variant','').split('+'):
   white=g.mul(white,g.map(z,-45.,-31.,0.,1.))
  base=g.tint(base,(.717,.739,.835))
 base=g.mix(base,g.tint('#eae0ce',g.add(.395,g.mul(light,.854),g.mul(frac,.417))),white)
 if a.edition==9:
  top=g.add(g.map(X,7.,16.,1.,0.),g.map(X,3.,8.,0.,1.),g.map(X,12.,23.,1.,-2.))
  mid=g.add(z,68.1,g.mul(X,-.057))
  sig=g.mul(front,g.map(mid,g.madd(top,1.51,6.496),g.madd(top,1.51,3.856),.0,1.),g.map(mid,-10.39,-7.,.0,1.),g.map(X,23.7,18.3,.0,1.))
  sig=g.mul(sig,g.map(y,11.,-3.,.0,.993))
  if 'basin' in sc().get('Variant','').split('+'):
   # Split vermilion in the centre, extend over the lower roll and
   # round the corners according to the underlying mouth contour.
   corner=g.map(X,13.,26.,0.,1.)
   peak=g.map(g.val('ABSOLUTE',g.add(X,-6.3)),0.,7.,1.,0.)
   ztop=g.add(-63.18,g.mul(peak,1.487),g.mul(corner,-5.21))
   foot=g.add(-79.73,g.mul(corner,11.23))
   lipfall=g.map(z,foot,g.add(foot,3.74),0.,1.)
   sig=g.mul(g.map(z,g.add(ztop,1.406),g.add(ztop,-1.437),0.,1.),lipfall,front,g.map(y,5.,-8.,0.,1.),g.map(X,23.76,18.92,0.,1.))
   mauve=g.mix('#552235','#802f3b',g.map(z,-69.6,-73.,.0,1.))
   base=g.mix(base,g.tint(mauve,g.add(g.mul(light,1.359),g.mul(soft,.12),.5)),sig)
  else:
   base=g.mix(base,g.tint('#452532',g.add(g.mul(light,1.526),g.mul(soft,.317),.369)),sig)
  base=g.mix(base,g.tint(base,(.122,.103,.132)),g.mul(lid,front,.784))
  base=g.mix(base,'#21131b',g.mul(kohl,front,.862))
  base=g.tint(base,g.mix((1.,1.,1.),(.835,.817,.791),white))
  rough=g.add(rough,g.mul(sig,-.084),g.mul(kohl,-.074))
 rough=g.add(rough,g.mul(white,.054),g.mul(q,-.132))
 bump=g.bump(white,.000118,.322,bump)
 return base,rough,bump
def indigo(a):
 tag='Togruta • soft ivory and indigo' if a.edition==4 else 'Togruta • ink on alabaster'
 if db.materials.get(tag):return db.materials[tag]
 m,g=startmat(tag,'#e3d5be')
 p=g.node('Attribute',attribute_name='shell').outputs['Vector']
 x,y,z=g.xyz(p);ax=g.val('ABSOLUTE',x)
 mask=g.node('Attribute',attribute_name='mottles').outputs['Vector']
 wave,tip,flow=g.xyz(mask)
 grain=g.noise(p,1.244,3.11,.682,.168)
 pore=g.noise(p,2.231,2.8,.659,.24)
 mar=g.noise(p,.0597,5.1,.627,.194)
 age=g.noise(p,.0121,4.1,.596,.48)
 lines=g.noise(g.vec('MULTIPLY',p,(1.,.84,7.21)),.0446,3.4,.637,.37)
 d=g.add(wave,g.madd(grain,.0083,-.00415),g.madd(mar,.0617,-.03085),g.madd(age,.099,-.0495))
 if a.edition==9:d=g.add(d,g.mul(.0,flow))
 h=g.val('SINE',g.mul(d,tau))
 blue=g.map(h,-.252,.037,0.,1.)
 blue=g.mix((0,0,0),(1,1,1),blue)
 blue=g.wire(g.node('RGBToBW'),blue)
 blue=g.val('MAXIMUM',blue,tip)
 if a.edition==9:blue=g.map(g.add(h,g.mul(flow,-1.161)),-.066,.154,0.,1.)
 ink=g.mix('#17253a','#526881',g.map(age,.227,.794,0.,1.))
 if a.edition==9:ink=g.mix('#162035','#444f6a',g.map(age,.234,.781,0.,1.))
 color=g.mix('#ebdfc9',ink,blue)
 color=g.tint(color,g.madd(mar,.326,.829))
 color=g.tint(color,g.madd(grain,.282,.86))
 color=g.tint(color,g.mix((1.,1.,1.),(.53,.629,.816),g.mul(tip,.69)))
 rou=g.add(g.madd(age,.171,.342),g.mul(pore,.083),g.mul(blue,-.058),g.mul(lines,.051))
 normal=g.bump(pore,.00012,.336)
 normal=g.bump(grain,.00029,.546,normal)
 normal=g.bump(lines,.000416,.356,normal)
 normal=g.bump(mar,.000471,.268,normal)
 g.result(g.bsdf(color,rou,.008,normal,Subsurface_Weight=.137,Subsurface_Scale=.0034,Subsurface_Radius=(1.,.633,.445),Specular_IOR_Level=.321,Sheen_Weight=.062))
 return m
def crown(a):
 adult=a.edition==9
 tier='hero' if a.lod==0 else 'player' if a.lod==1 else 'long'
 with np.load(AS/('cast/Tide_%02d_%s.npz'%(a.edition,tier))) as q:
  v=q['v'];fs=q['f']
 org=V((0.,0.,a.j0('eye.L').z))
 origin=v.copy()
 x,y,z=v.T;u=np.abs(x)
 # The stripe flows from the temples into a pointed chevron on the nape.
 rear=sf(y,-27.,104.)
 phase=sf(z,-18.,71.)
 front=sf(y,53.,-52.)
 wav=(-z-.316*u+.162*y+9.25*np.sin(.034*u+.006*y)+np.sin(.026*y+.4)*6.+5.1*np.sin(.043*z))/84.+.424
 back=(-z+.69*u-3.1*np.cos(u*.076+y*.014))/83.+.069
 wave=wav*(1.-rear)+rear*back
 tip=sf(z,136.,155.)+sf(z,-194.,-258.)*front+sf(z,-250.,-326.)*rear
 w=sf(z,-52.,-225.)*front
 # Taper from anchored at the skull to hanging at the shoulder.
 anchor=sf(z,-29.,-191.)*.803
 v[:,1]-=sf(z,-114.,-197.)*front*13.4
 v[:,1]+=sf(z,-48.,-186.)*rear*(19.6+8.1*sf(z,-221.,-302.))
 v[:,0]+=np.sign(x)*sf(z,-113.,-142.)*sf(z,-203.,-165.)*.614
 v[:,0]+=np.sign(x)*sf(z,-15.,-136.)*front*5.3
 if adult:
  # Pale central arch. Expose the white raking up over the forward
  # planes of both horns, compress the stripes around the root and tip.
  v[:,2]+=sf(z,79.,201.)*((a.part.H-org.z)*1000.-z.max())
  arch=sf(u,28.,108.)*sf(y,23.,-36.)*sf(z,-71.,32.)
  under=sf(z,-72.,-241.)
  nose=sf(y,-84.,-202.)
  wave=(-z+.55*u+.16*y+9.71*np.sin((y-u)*.031)+6.*np.sin(z*.028))/82.1
  wave+=.08*np.sin(z*.021+x*.012)+.668+under*sf(z,-554.,-831.)*1.81
  cap=sf(z,22.,139.)
  # Additional raised indigo bars along the front of the horns.
  wave+=arch*cap*.77
  wave+=sf(z,32.,167.)*1.27+sf(z,103.,62.)*sf(z,-331.,41.)*.23
  wave+=.092*np.sin(u*.063+y*.023+z*.042)+.052*np.sin(z*.125+x*.036+y*.013)
  wave+=.26*sf(y,19.,103.)*np.cos(u*.053)
  wave-=.77*sf(y,19.,103.)*sf(z,-316.,-171.)
  opening=sf(u,38.,102.)*sf(y,-9.,-71.)*sf(z,-23.,57.)
  thin=(-z-.894*u+.11*y+2.17*np.sin(.081*y+.5)+1.56*np.sin(.085*z))/49.+.912
  hot=sf(z,-12.,68.)*sf(y,58.,-32.)
  wave=wave*(1.-hot)+thin*hot
  white=sf(u,78.,41.)*sf(y,23.,-54.)*sf(z,-6.,51.)*sf(z,139.,76.)
  white+=sf(u,154.,122.)*sf(z,1.,57.)*sf(y,28.,-62.)*(1.-white)*(.227+.511*sf(z,197.,98.))
  white=np.clip(white,0.,1.)
  tip=sf(z,184.,211.)+sf(z,-783.,-889.)*nose+sf(z,-757.,-941.)*rear
  w=white
  # Redirect the lower rolls above the shoulder before the turn
  # reaches the neck. Keep the tapered tip just touching the train.
  under=-z.copy()
  bend=sf(z,-34.,-166.)
  anchor=bend*.973+.027*sf(z,-168.,-412.)
  side=sf(y,29.,-79.)
  rise=sf(under,67.,184.)*sf(under,359.,207.)
  v[:,1]+=side*(rise*29.9+sf(under,157.,246.)*sf(under,491.,329.)*17.7)
  v[:,2]-=side*sf(under,89.,179.)*sf(under,348.,213.)*12.14
  v[:,1]+=side*sf(under,234.,554.)*sf(under,861.,665.)*24.7
  v[:,0]-=side*np.sign(x)*sf(under,172.,348.)*sf(under,913.,614.)*(25.7 if a.form!='chair' else 68.1)
  v[:,1]-=rear*sf(under,83.,175.)*sf(under,396.,279.)*19.36
  v[:,1]-=rear*sf(under,322.,497.)*sf(under,751.,518.)*28.6
  v[:,1]-=rear*sf(under,698.,861.)*17.
  v[:,1]-=side*sf(under,396.,565.)*sf(under,830.,603.)*11.13
  v[:,1]+=side*sf(under,591.,795.)*29.3
  if 'riverbed' in sc().get('Variant','').split('+'):
   v[:,1]-=side*sf(under,87.,175.)*sf(under,361.,241.)*37.3
   v[:,2]+=side*sf(under,86.,141.)*sf(under,373.,227.)*11.3
   v[:,1]+=rear*sf(under,100.,157.)*sf(under,279.,189.)*17.
   if 'runoff' in sc().get('Variant','').split('+') and a.form=='stand':
    v[:,1]+=rear*sf(under,263.,348.)*sf(under,576.,438.)*19.8
   v[:,1]-=side*sf(under,119.,183.)*sf(under,347.,265.)*25.
   v[:,2]+=side*sf(under,120.,170.)*sf(under,351.,246.)*4.1
  if a.form=='chair':
   # Fold the free ends onto the arch of the lap. The nape rests
   # against the chair cushion rather than hanging through the seat.
   lower=under
   v[:,1]-=nose*sf(lower,533.,723.)*np.maximum(0.,lower-547.)*.776
   v[:,2]+=nose*sf(lower,527.,657.)*np.maximum(0.,lower-569.)*.862
   v[:,0]+=np.sign(x)*sf(lower,511.,711.)*nose*(-28.+sf(lower,679.,916.)*14.)
   v[:,1]-=rear*(sf(lower,385.,714.)*46.3-sf(lower,229.,446.)*25.7)
   v[:,1]-=nose*sf(lower,176.,273.)*sf(lower,476.,377.)*33.
   if 'riverbed' in sc().get('Variant','').split('+'):
    v[:,1]-=nose*sf(lower,246.,303.)*sf(lower,402.,351.)*15.7
   v[:,2]+=rear*sf(lower,293.,653.)*np.maximum(0.,lower-294.)*.597
   if 'sediment' in sc().get('Variant','').split('+'):
    # Arc length is measured down the original lobe. Rotate a full
    # elliptical section with the tangent as it comes to rest on the lap.
    original=np.interp(lower,[372,438,524,622,711,779,856,903,911],[-260,-253,-227,-211,-231,-251,-272,-282,-283])
    offset=origin[:,1]-original
    knots=np.array([[378,-278,-378],[432,-247,-432],[487,-222,-487],[522,-210,-520],[554,-207,-550],[581,-212,-575],[606,-227,-589],[630,-249,-593],[677,-294,-605],[726,-342,-620],[784,-399,-633],[848,-459,-647],[887,-491,-670],[919,-505,-698]],float)
    def line(t,points):
     # Cubic Hermite interpolation, including endpoint slope.
     h=knots[:,0]
     i=np.clip(np.searchsorted(h,t)-1,0,len(h)-2)
     p=np.gradient(points,h)
     d=h[i+1]-h[i]
     s=np.clip((t-h[i])/d,0.,1.)
     q=3*s*s-2*s*s*s
     return (1.-q)*points[i]+q*points[i+1]+s*(1.-s)*d*((1.-s)*p[i]-s*p[i+1])
    Y0=line(lower,knots[:,1])
    Z0=line(lower,knots[:,2])
    dy=line(lower+2.,knots[:,1])-line(lower-2.,knots[:,1])
    dz=line(lower+2.,knots[:,2])-line(lower-2.,knots[:,2])
    phi=np.arctan2(-dy,-dz)
    mix=sf(lower,393.,501.)*sf(origin[:,1],-81.,-164.)
    v[:,1]+=mix*(Y0+offset*np.cos(phi)-v[:,1])
    v[:,2]+=mix*(Z0-offset*np.sin(phi)-v[:,2])
 ruff=not adult and 'ruff' in sc().get('Variant','').split('+')
 wts=[]
 if ruff:
  # The inner rolls clear the standing collar. Keep the outer arc, and
  # share the fork smoothly across both roots as the head turns.
  u=sf(z,-42.,-110.)*sf(z,-224.,-162.)*sf(y,7.,-31.)*sf(np.hypot(x,y+19.),170.,77.)
  lift=sf(z,-55.,-115.)*sf(z,-221.,-154.)*sf(y,21.,-28.)*10.
  billow=sf(y,22.,49.)*(sf(z,-233.,-306.)*14.+sf(z,-34.,-99.)*sf(z,-239.,-158.)*13.)
  if 'fascia' in sc().get('Variant','').split('+'):
   inner=sf(y,14.,-14.)*sf(y,-152.,-73.)*sf(abs(x),112.,60.)*np.where(x<0,1.,.668)
   shift=sf(z,-46.,-131.)*sf(z,-233.,-154.)*inner
   lift=21.75*shift
   u=shift*(18.2/24.3)
   billow+=13.7*u-13.9*shift
   gain=.021
  else:gain=.188
  anchor+=gain*sf(z,-34.,-121.)*sf(z,-190.,-126.)*sf(y,51.,6.)
  for t,c,l in zip(anchor.tolist(),sf(y,42.,-13.).tolist(),sf(x,-16.,16.).tolist()):
   wts.append({b:f for b,f in [('Head',1.-t),('Rill.L',t*c*l),('Rill.R',t*c*(1.-l)),('Rill.back',t*(1.-c))] if f>0.})
  v[:,0]+=np.sign(x)*24.3*u
  v[:,1]+=billow-13.7*u
  v[:,2]+=lift
 else:
  for t,xx,yy in zip(anchor,x,y):
   end='Rill.'+('L' if xx>=0 else 'R') if yy<0 else 'Rill.back'
   wts.append(linear_combo('Head',end,float(t)))
 pos=np.array(org)+v*.001
 m=indigo(a)
 hair=a.mesh('Montrals and lekku',pos,fs.tolist(),m,weights=wts,sm=True,subd=1 if a.lod<2 else 0)
 attr(hair,'shell','FLOAT_VECTOR','POINT',v)
 attr(hair,'mottles','FLOAT_VECTOR','POINT',np.c_[wave,tip,w])
 hair['Design']='Continuous fitted contour · hand-drawn profiles · no planar cards'
 if adult and a.form=='chair' and 'sediment' in sc().get('Variant','').split('+'):
  from atelier.riverbank import support
  support(a,hair,origin)
 if not adult:diadem(a,hair,org)
 elif 'nimbus' in sc().get('Variant','').split('+'):
  from atelier.waters import coronet
  coronet(a,hair,org)
def joints(a,bn):
 j=a.j0('eye.L').z
 for s,S in [(-1,'R'),(1,'L'),(0,'back')]:
  bn('Rill.'+S,V((.076*s,-.046 if s else .069,j-.067)),V((.088*s,-.17 if s else .103,j-.224)),'Head')
def tails(a,D,rot,base):
 for s,S in [(-1,'R'),(1,'L'),(0,'back')]:
  name='Rill.'+S;h=a.bones[name].translation
  old=D['Head']@h
  p=old.lerp(D['Chest']@h,.725)
  if a.edition==9:
   p=old.lerp(D['Chest']@h,.986)
   D[name]=about(h,p,rot.slerp(base,.981))
  elif s and 'ruff' in sc().get('Variant','').split('+'):
   pivot=D['Chest']@h
   delta=base.inverted()@(old-pivot)
   if 'fascia' in sc().get('Variant','').split('+'):
    p=pivot+base@V((delta.x*.231,delta.y*.173,delta.z*.275))
    D[name]=about(h,p,rot.slerp(base,.807))
   else:
    p=pivot+base@V((delta.x*.010,delta.y*.088,delta.z*.275))
    D[name]=about(h,p,rot.slerp(base,.862))
  else:D[name]=about(h,p,rot.slerp(base,.807))


def diadem(a,hair,org):
 from mathutils.bvhtree import BVHTree
 # Lay out the coronet on the actual union of skin and crown, one thin bezel at a time.
 trees=[BVHTree.FromPolygons([q.co for q in o.data.vertices],[list(p.vertices) for p in o.data.polygons]) for o in (hair,a.skin_surface)]
 C=org+V((0,-.035,.0))
 g=a.group('Circlet • hammered points',.000134)
 brass=surface('Circlet • electrum','#ac8753',.369,.738,'grey_plaster_02',.13,.359,.000074)
 gold=surface('Circlet • bevels','#e9c580',.251,.78,repeat=.074,bump=.000071)
 mid=surface('Circlet • oxblood bronze','#584339',.445,.636,repeat=.121,bump=.00013)
 stone=surface('Circlet • moonstone','#acbac0',.26,.642,repeat=.094,bump=.000033)
 def base(t):
  return .702-.105*abs(t)-.532*step(abs(t),.301,1.309)
 def point(t,angle,d):
  r=V((sin(t)*cos(angle),-cos(t)*cos(angle),sin(angle)))
  dist=[T.ray_cast(C+r*.34,-r)[3] for T in trees]
  return C+r*(.34-min(t for t in dist if t is not None)+d)
 for s in (-1,1):
  for j in range(3):
   g.rope([point(s*t,base(t)+(j-1)*.014,.00111) for t in np.linspace(.01,1.421,93)],.00093,mid if j!=1 else brass,8)
  for j in range(6):
   t=.219+j*.203
   g.oval(point(t*s,base(t),.0022),.0023,brass if j%2 else gold,14,7)
  # A fine chain rides over each horn.
  thread=[]
  for j,t in enumerate(np.linspace(.02,1.23,62)):
   h=.819+.374*sin(t*2.1)
   thread.append(point(s*t,h,.00128))
  g.rope(thread,.00108,mid,8)
  for k,p in enumerate(thread[1::3]):
   g.oval(p,.00176,brass if k%2 else stone,10,6)
  foot=point(s*1.41,base(1.41),.0025)
  g.oval(foot,.00469,mid,17,10)
  g.oval(point(s*1.41,base(1.41),.0051),.00276,gold,12,6)
  tassel=[]
  for j in range(14):
   t=1.41+j*.00741
   v=point(s*t,base(1.41)-.03*j,.00178)
   tassel.append(v)
   g.oval(v,.00164 if j<13 else (.0027,.0027,.0051),mid if j%3 else brass,10,6)
  g.rope(tassel,.00101,brass,6)
  lo=thread[-1]
  hi=point(1.253*s,base(1.253),.001)
  g.rope([point(s*(1.23+.023*t),lerp(.819+.374*sin(1.23*2.1),base(1.253),t),.00119) for t in np.linspace(0.,1.,44)],.00104,brass,7)
 for s,j in ((-1,1),(1,1),(-1,2),(1,2),(-1,3),(1,3),(1,0)):
  t0=([0.,.292,.532,.786][j])*s
  centre=base(t0)
  width=[.174,.118,.099,.102][j]
  inc=[.177,.131,.115,.112][j]
  outline=[(-1.,-.02),(-.729,.391),(0.,1.),(.726,.393),(1.,-.02),(.356,-.525),(0.,-.714),(-.371,-.515)]
  if j:outline=[(-1.,-.28),(-.037,1.),(.126,.929),(1.,-.197),(.061,-.774)]
  rings=[]
  for r,d in [(1.,-.00171),(1.,.0015),(.924,.00242),(.799,.00236),(.703,.0032),(.021,.00624)]:
   rings.append([point(t0+x*width*r,centre+y*inc*r,d) for x,y in outline])
  g.rows(rings,[mid,gold,mid,brass,stone if j==0 else brass],cap=True,rev=True)
  if j==0:
   at=point(0.,centre,.00596)
   g.oval(at,(.0034,.0028,.0043),gold,17,11)
   g.oval(point(0.,centre,.00839),.0018,mid,14,8)
   g.rope([point(0.,v,.00154) for v in np.linspace(.819,.711,11)],.00197,brass,7)
 applied(a,g,'Head')
