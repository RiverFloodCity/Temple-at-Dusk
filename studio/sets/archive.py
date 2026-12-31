"""Chamber of the first scholars. Radial reading rooms, school wing facing south."""
from lib.masonry import *
from lib.statuary import plinth
from cast.motion import *
from types import SimpleNamespace
A=12.60
W=5.20
BAY=4.48
NB=6
END=A+NB*BAY
FLOOR=4.645
SPRING=9.64
def bookmat(k,tone,power):
 n='Index crystal %02d'%k
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,tone,.28)
 p=g.node('TexCoord').outputs['Object']
 x,y,z=g.xyz(p)
 read=g.noise(g.vec('MULTIPLY',p,(4.,1.,.38)),19,2,.6)
 # A pale axial filament, glassy fine striation and etched horizontal data stripes.
 slit=g.node('Attribute',attribute_name='slit').outputs['Fac']
 core=g.map(g.val('ABSOLUTE',slit),.052,.85,1.,0.)
 rows=g.noise(g.combine(g.val('FLOOR',g.mul(x,15)),0,g.mul(z,31)),7,2,.54)
 strip=g.map(rows,.528,.594,.666,1.14)
 var=g.node('ObjectInfo').outputs['Random']
 profile=g.madd(core,.86,.23)
 k=g.mul(g.madd(read,1.36,.375),strip,profile,power,g.node('Attribute',attribute_name='iridescence').outputs['Fac'],g.madd(var,.678,.393))
 sh=g.bsdf(g.tint(tone,.31),.29,.121,None,g.mix(tone,'#b1eaff',g.mul(core,.108)),k,Coat_Weight=.358,Coat_Roughness=.16)
 g.result(sh);return m
def cabinet(h,variant):
 n='Records • case %d'%variant
 co=collection(n,False)
 rng=random.Random(3007+variant*153)
 colors=['#164cff','#1884ff','#34c5ff','#163bc5','#236cff','#483ce2','#1181fa','#4bdef7']
 mats=[bookmat(i,c,p) for i,(c,p) in enumerate(zip(colors,[2.5,2.91,2.315,3.15,3.4,1.72,3.2,2.87]))]
 g=Batch('Staves, liners and uprights',co,bv=.0032)
 # cabinet 3.30 wide, 3.66 tall
 g.block((0,.197,1.84),(3.294,.31,3.604),h.ink)
 g.block((0,.052,1.81),(3.274,.055,3.616),h.gap)
 for s in [-1,1]:
  g.block((1.626*s,-.004,1.866),(.092,.267,3.732),h.ebony)
  g.block((1.627*s,-.14,1.86),(.039,.037,3.703),h.bronze)
  g.block((1.578*s,-.109,1.854),(.013,.043,3.706),h.lightgold)
 for x in [-.79,0,.79]:
  g.block((x,-.002,1.86),(.055,.212,3.712),h.ebony)
  g.block((x,-.116,1.86),(.041,.022,3.718),h.trim)
  g.block((x,-.13,1.86),(.008,.013,3.719),h.brass)
 z0=.037;dz=.361
 for i in range(11):
  z=z0+i*dz
  g.block((0,-.012,z),(3.32,.241,.034),h.ebony)
  g.block((0,-.139,z),(3.17,.016,.024),h.trim)
  g.block((0,-.15,z+.008),(3.169,.007,.004),h.brass if i%3==1 else h.bronze)
  if i%2==0:
   for x in (-1.55,-.79,0,.79,1.55):
    g.rounded((x,-.149,z-.011),(.085,.026,.074),.008,h.bronze,'XZ',2)
    g.oval((x,-.163,z-.009),.009,h.brass,8,4)
 g.finish()
 g=Batch('Individual bronze bindings',co)
 j=Batch('Luminescent tablets',co)
 val=[];gains=[]
 for l in range(4):
  x0=(l-2)*.79+.038
  for i in range(10):
   z=z0+i*dz+.017
   count=rng.randint(9,13);k0=rng.choice([0,0,1,3,4,6])
   scalars=[rng.uniform(.612,1.19) for _ in range(count)]
   p=x0
   factor=rng.choice([.427,.644,.884,.991,1.07,1.13,1.25])
   for c in range(count):
    stride=.71*scalars[c]/sum(scalars)
    dx=stride-.0026;x=p+stride*.5;p+=stride
    if rng.random()<.071:continue
    H=rng.uniform(.273,.317);y=-rng.uniform(.084,.129)
    col=mats[k0 if rng.random()<.65 else rng.randrange(len(mats))]
    g.block((x,y+.064,z+H*.5),(dx,.127,H),rng.choice([h.trim,h.ink,h.forge]))
    if rng.random()<.064:continue
    lo=z+.012+rng.uniform(.001,.018);hi=z+H-.014
    rad0=dx*rng.uniform(.32,.405)
    gain=factor*rng.uniform(.714,1.23)
    # concave reference markers inside each volume
    rows=[]
    for h0,r0 in [(lo,.7),(lo+.006,.99),(hi-.004,1),(hi,.76)]:
     rows.append([(x+rad0*r0*t,y-.0017-.0072*(1-abs(t)**1.6),h0) for t in [-1.,-.77,-.24,.0,.24,.77,1.]])
     val.extend([-1.,-.77,-.24,.0,.24,.77,1.]);gains.extend([gain]*7)
    j.rows(rows,col,wrap=False,sm=True)
    for h0 in [lo-.003,hi+.002]:
     g.block((x,y-.003,h0),(dx*.838,.012,.0044),h.bronze)
    if rng.random()<.46:
     for m in range(rng.randint(1,3)):
      g.block((x,y-.0096,lo+.017+.009*m),(rad0*1.6,.0025,.0033),h.trim)
 g.finish();ob=j.finish()
 attr(ob,'slit','FLOAT','POINT',val);attr(ob,'iridescence','FLOAT','POINT',gains)
 return co
def rack(h):
 co=collection('Records • carved bay',False)
 g=Batch('Engineered oak • dado to balcony',co,bv=.008)
 g.block((0,.368,4.583),(BAY,.44,9.18),h.ebony)
 for n in (0,1):
  z=n*FLOOR
  cornice(g,(0,.073,z),4.433,.57,[(0,.088,h.ink),(.078,.08,h.brass),(.104,.034,h.bronze),(.287,.034,h.ebony),(.316,.064,h.walnut),(.34,.088,h.umber),(.39,.091,h.brass),(.407,.102,h.walnut),(.453,.078,h.walnut)],.045)
  for i in (-1,1):
   x=i*1.779
   g.block((x,.069,z+2.298),(.186,.514,3.73),h.walnut)
   for j in range(-1,2):
    g.block((x+j*.047,-.194,z+2.314),(.013,.027,3.489),h.brass if j==0 else h.bronze)
   for dz in (.522,4.048):
    g.block((x,-.193,z+dz),(.19,.049,.135),h.bronze)
    g.oval((x,-.222,z+dz),(.051,.021,.052),h.brass,16,9)
  cornice(g,(0,.107,z+4.11),4.44,.615,[(0,0,h.walnut),(.053,.023,h.trim),(.071,.04,h.brass),(.09,.041,h.ebony),(.14,.081,h.walnut),(.278,.091,h.bronze),(.34,.115,h.umber),(.385,.149,h.lime),(.401,.154,h.bone),(.443,.17,h.umber),(.488,.184,h.lime),(.532,.193,h.lime)],.039)
  # shadows above the top shelf
  for i in range(18):
   g.block(((i-8.5)*.193,-.309,z+4.332),(.092,.117,.17),h.ebony)
 g.finish()
 # gallery and balustrade
 g=Batch('Upper walk • handrail',co,bv=.0042)
 g.block((0,-.415,4.541),(BAY,1.09,.199),h.umber)
 for dz,dx,w,d,m in [(4.501,-.929,.116,.118,h.lime),(4.558,-.986,.052,.017,h.brass),(4.601,-.947,.154,.076,h.bone),(4.646,-.949,.116,.06,h.trim),(4.769,-.939,.072,.057,h.walnut),(5.401,-.939,.046,.037,h.ebony),(5.524,-.939,.104,.064,h.walnut),(5.579,-.939,.127,.053,h.brass)]:
  g.block((0,dx,dz),(BAY,w,d),m)
 for i in range(17):
  x=(i-8)*.232
  g.block((x,-.935,5.094),(.034,.037,.842),h.bronze)
  if i%2==0:
   g.oval((x,-.94,5.071),(.052,.049,.096),h.trim,12,7)
   g.hoop((x,-.939,5.068),.052,.008,h.brass,12,6)
  else:
   for s in (-1,1):
    g.rope([(x,-.934,4.813),(x+s*.083,-.933,5.063),(x,-.935,5.319)],.013,h.bronze,6)
 for x in (-1.994,1.994):
  cornice(g,(x,-.936,4.598),.124,.125,[(0,.026,h.ebony),(.181,.03,h.umber),(.226,.004,h.walnut),(.778,0,h.umber),(.829,.014,h.walnut),(.956,.02,h.brass),(1.019,.019,h.brass)],.019)
 g.finish()
 return co
def pier(h):
 co=collection('Colonnade • archive pier',False)
 g=Batch('Pier • socket, face and impost',co,bv=.0078)
 # centreline y=0, aisle is negative Y
 cornice(g,(0,.012,0),.641,.78,[(0,.21,h.ink),(.11,.21,h.brass),(.135,.191,h.lime),(.211,.197,h.lime),(.266,.163,h.umber),(.286,.163,h.bone),(1.26,.162,h.bone),(1.327,.215,h.lime),(1.434,.215,h.umber),(1.451,.192,h.brass),(1.482,.183,h.bone),(1.583,.116,h.walnut),(1.654,.078,h.ebony),(4.014,.046,h.bronze),(4.091,.111,h.umber),(4.193,.167,h.bone),(4.321,.203,h.umber),(4.343,.223,h.lime),(4.474,.247,h.bone),(4.626,.252,h.brass),(4.65,.244,h.bone),(4.78,.145,h.umber),(5.187,.138,h.lime),(5.249,.081,h.umber),(5.281,.062,h.walnut),(8.56,.009,h.bronze),(8.66,.04,h.umber),(8.751,.102,h.lime),(8.789,.117,h.walnut),(8.987,.173,h.brass),(9.014,.191,h.umber),(9.134,.251,h.bone),(9.288,.296,h.lime),(9.396,.336,h.umber),(9.428,.349,h.walnut),(9.644,.387,h.ebony)],.063,4)
 for z,d in ((1.578,2.451),(5.253,3.404)):
  for i in [-1,1]:
   x=.227*i
   with g.xf((x,-.439,z)):
    g.lathe((0,0,0),[(.147,0),(.149,.052),(.126,.107),(.117,.152),(.117,.197),(.099,.21),(.084,d-.278),(.096,d-.251),(.104,d-.189),(.132,d-.109),(.145,d-.065),(.146,d)], [h.trim,h.ebony,h.bronze,h.umber,h.brass,h.walnut,h.brass,h.bronze,h.walnut,h.brass,h.bronze],28)
    for t in np.linspace(0.,pi,9):
     g.rod((.098*cos(t),-.098*sin(t),.214),(.084*cos(t),-.084*sin(t),d-.286),.006,h.ebony,6)
  g.rounded((0,-.467,z+d*.487),(.163,.047,d-.56),.056,h.ebony,'XZ')
  for i in [-1,1]:g.block((i*.064,-.493,z+d*.486),(.008,.013,d-.607),h.bronze)
  for j in [0,1]:
   x,zp=0,z+(.476 if j==0 else d-.499)
   with g.xf((x,-.49,zp),(pi/2,0,0)):
    g.oval((0,0,.001),(.046,.102,.023),h.brass,15,8)
 nested(g,0,-.546,.78,.731,.835,[(0,0,h.lime),(.026,.027,h.lime),(.052,.025,h.bronze),(.062,.012,h.bone),(.082,.0,h.bone)])
 g.finish()
 return co

def pavement(h,co):
 g=Batch('School wing • water-cut floor inlays',co,bv=.0023,seg=2)
 g.block((0,(A+END)/2,-.173),(W*2+.6,END-A+.01,.14),h.ink)
 for i in range(NB):
  y=A+BAY*i
  for x0,w,ma in [(0,2.35,h.ochre),(1.26,.157,h.slate),(1.366,.048,h.brass),(1.474,.157,h.slate),(2.355,1.596,h.tile),(3.18,.047,h.brass),(3.307,.194,h.slate),(4.097,1.379,h.ochre),(4.816,.052,h.brass),(5.063,.435,h.slate)]:
   for sign in ([1] if x0==0 else [-1,1]):
    x=x0*sign
    floortile(g,x,y+BAY*.5,0,w,BAY,ma,gap=.0036)
  if i>0:
   for sign in (-1,1):
    g.block((sign*3.33,y,.0003),(3.56,.135,.0027),h.slate)
    g.block((sign*3.33,y-.105,.0003),(3.56,.034,.0027),h.brass)
    g.block((sign*3.33,y+.105,.0003),(3.56,.034,.0027),h.brass)
    with g.xf((sign*1.361,y,.001)):
     g.block((0,0,0),(.438,.438,.004),h.slate,pi/4)
     g.block((0,0,.0012),(.309,.309,.003),h.brass,pi/4)
     g.block((0,0,.0021),(.276,.276,.002),h.umber,pi/4)
     g.band((0,0,.0037),.08,.095,.0017,h.lightgold,20)
     g.cyl((0,0,.00399),.052,.0017,h.lightgold,20)
   for m in range(-2,3):
    g.block((m*.221,y,.0003),(.129,.129,.003),h.brass,pi/4)
 g.finish()
def ceiling(h):
 co=collection('Crossvault / one span',False)
 g=Batch('Springers and bows',co,bv=.007)
 # y=0 transverse rib. Recessed coffers recede to the next rib.
 archribs(g,(0,0,SPRING),4.68,5.429,.76,h.ebony)
 for d in [-1,1]:
  archribs(g,(0,d*.321,SPRING),4.624,4.975,.164,h.walnut)
  archribs(g,(0,d*.339,SPRING),4.604,4.706,.204,h.bronze)
  archribs(g,(0,d*.433,SPRING),4.65,4.691,.054,h.brass)
  archribs(g,(0,d*.362,SPRING),5.054,5.194,.14,h.umber)
  archribs(g,(0,d*.401,SPRING),5.216,5.274,.077,h.brass)
 for k in range(35):
  t=(k+.5)*pi/35
  with g.xf((4.665*cos(t),0,SPRING+4.665*sin(t)),(0,-t,0)):
   g.block((0,0,0),(.036,.428,.329),h.trim)
   g.block((-.021,0,0),(.021,.323,.231),h.walnut)
   g.oval((-.038,0,0),(.028,.057,.057),h.brass,10,6)
 g.finish()
 g=Batch('Paneled barrel • coffers and vents',co,bv=.0037)
 archribs(g,(0,BAY/2,SPRING),5.301,5.491,BAY,h.umber,88)
 for j in range(2):
  for i in range(23):
   t=(i+.5)*pi/23
   y=1.31+j*1.857
   with g.xf((5.268*cos(t),y,SPRING+5.268*sin(t)),(0,-t,0)):
    g.block((0,0,0),(.12,1.79,.678),h.ebony)
    g.block((-.068,0,0),(.043,1.654,.558),h.walnut if i%4!=3 else h.trim)
    for s in (-1,1):
     g.block((-.098,.818*s,0),(.064,.051,.594),h.bronze)
     g.block((-.098,0,.266*s),(.064,1.571,.045),h.brass if i in (2,5,11,17,20) else h.trim)
    if i in (2,5,11,17,20):
     g.block((-.093,0,0),(.026,1.349,.239),h.globe if i in (2,20) else h.white)
     for f in range(-3,4):
      g.block((-.151,f*.187,0),(.131,.029,.392),h.ebony)
    elif i in (8,14):
     g.block((-.093,0,0),(.025,.289,.289),h.bronze,(pi/4,0,0))
 g.finish()
 g=Batch('Gallery • arched tracery',co,bv=.005)
 for si in (-1,1):
  with g.xf((si*W,BAY/2,0),-si*pi/2):
   flatarch(g,0,-.461,7.46,4.087,1.707,.191,.318,h.ebony)
   for r,d,m in [(1.562,-.638,h.brass),(1.701,-.624,h.umber),(1.856,-.526,h.bronze)]:
    flatarch(g,0,d,7.46,4.074+2*(r-1.707),r,.043,.082,m)
   for s in (-1,1):
    with g.xf((1.817*s,-.369,8.839),(pi/2,0,0)):
     g.cyl((0,0,0),.276,.162,h.umber,32)
     g.cyl((0,0,.092),.236,.045,h.bronze,32)
     wheel(g,(0,0,.119),.212,.017,h.brass,h.ebony,8,False)
   g.block((0,.142,9.468),(BAY,.93,.412),h.walnut)
   for z,w,m in [(9.31,.174,h.bronze),(9.395,.036,h.brass),(9.481,.021,h.brass),(9.616,.086,h.ebony)]:
    g.block((0,-.337,z),(BAY,.122,w),m)
 g.finish()
 return co
def longroom(h,cases,oak,pil,portraits,roof):
 co=collection('Long room / geometrical module',False)
 pavement(h,co)
 for i in range(NB):
  y=A+i*BAY
  instance(roof,'Truss %02d'%i,(0,y,0),co)
  for s in (-1,1):
   # -Y of the cabinet points into the wing
   a=-s*pi/2
   instance(oak,'Cabinet frame',(s*W,y+BAY*.5,0),co,r=a)
   for l in range(2):
    k=(i*3+s+2*l)%len(cases)
    instance(cases[k],'Volumes · L%02d'%(l+1),(s*W,y+BAY*.5,l*FLOOR+.433),co,r=a)
 for i in range(NB+1):
  for s in [-1,1]:
   instance(pil,'Division • %d'%i,(s*W,A+i*BAY,0),co,r=-s*pi/2)
   if i not in (NB,0):
    instance(portraits[(2*i+s//2)%len(portraits)],'Scholars · %d'%i,(s*(W-1.136),A+i*BAY,0),co,r=-s*pi/2)
 # header arch above exit
 g=Batch('Transept end wall',co,bv=.013)
 for s in (-1,1):
  g.block((s*4.013,END+.317,SPRING/2),(2.781,1.055,SPRING),h.lime)
  g.block((s*2.722,END-.113,3.456),(.43,.63,6.912),h.walnut)
  for dx,z0,z1,m,depth in [(2.517,0,6.513,h.trim,.152),(2.487,.5,6.43,h.brass,.08),(2.965,1.1,7.203,h.bronze,.141),(3.116,1,6.439,h.umber,.128)]:
   g.block((s*dx,END-.408,(z0+z1)/2),(depth,.21,z1-z0),m)
  with g.xf((s*3.936,END-.24,3.47)):
   plate(g,0,0,0,1.145,5.182,h.umber,h.brass,h.bronze,.127,.342)
   cove(g,(0,-.084,0),.382,3.852,h.white,h.trim,h.brass)
 g.block((0,END+.348,8.123),(6.27,1.06,3.032),h.lime)
 g.block((0,END+.397,12.15),(10.5,.956,5.21),h.umber)
 g.block((0,END-.162,6.727),(6.182,.728,.555),h.ebony)
 for z,w,d,m in [(6.421,5.27,.062,h.brass),(6.49,5.863,.091,h.bronze),(6.882,5.991,.095,h.brass),(7.139,6.402,.182,h.walnut),(7.281,6.705,.098,h.brass)]:
  g.block((0,END-.542,z),(w,.31,d),m)
 g.block((0,END-.3,7.827),(5.94,.41,.973),h.ebony)
 inscription(g,(0,END-.528,7.83),4.88,.361,.056,h.brass,27,15)
 for z in (7.44,8.21):g.block((0,END-.56,z),(5.674,.053,.034),h.brass)
 # Half wheel above the lintel
 with g.xf((0,END-.304,9.511),(pi/2,0,0)):
  g.band((0,0,0),.767,4.62,.231,mat('Veined fan glass','#615641',.63,.11,glow='#ffc780',power=.161),88,False,0,pi)
  for r0 in (.776,1.08,2.68,3.945,4.076,4.381):g.band((0,0,.172),r0,r0+.082,.156,h.bronze,72,False,0,pi)
  for i in range(21):
   with g.xf(r=i*pi/20):
    g.block((2.476,0,.159),(4.226,.098,.163),h.ebony)
    g.block((2.472,0,.261),(4.201,.025,.05),h.brass)
 g.finish()
 return co
def tower(h,co):
 # Octagon between four full wings, four narrower study alcoves
 g=Batch('Crossing • stone drum',co,bv=.014)
 g.cyl((0,0,-.14),13.665,.271,h.slate,8,False,angle=pi/8)
 ringfloor(g,(0,0,.0),[(.003,h.umber),(2.19,h.brass),(2.29,h.slate),(3.44,h.ochre),(3.74,h.trim),(3.786,h.brass),(3.84,h.ochre),(4.393,h.tile),(8.145,h.slate),(8.333,h.brass),(8.4,h.slate),(8.581,h.tile),(11.92,h.slate),(12.43,None)])
 fantrim(g,(0,0,0),4.44,8.077,-.021,36,[h.tile,h.ochre,h.tile],gap=.024)
 for i in range(8):
  with g.xf(r=i*pi/4):
   if i%2:
    g.block((0,A+.442,7.63),(10.67,.68,15.29),h.lime)
    for side in (-1,1):
     x=side*3.85
     plate(g,x,A,.499+4.271,1.722,8.414,h.umber,h.brass,h.bronze,.346,.54)
     cove(g,(x,A-.233,4.73),.366,6.62,h.white,h.bronze,h.trim)
    g.block((0,A-.047,4.14),(5.61,.453,8.28),h.ink)
    g.block((0,A-.4,3.948),(4.934,.41,7.896),h.trim)
    for s in (-1,1):
     g.block((s*1.17,A-.67,3.68),(2.255,.22,7.36),h.walnut)
     nested(g,s*1.17,A-.786,3.755,2.074,6.86,[(0.,0,h.trim),(.064,.042,h.brass),(.104,.042,h.ebony),(.177,0,h.ebony)],radius=.341)
    flatarch(g,0,A-.381,7.8,5.57,2.784,.206,.744,h.umber)
    with g.xf((0,A-.48,9.148),(pi/2,0,0)):wing(g,(0,0,0),.919,.174,h.bronze,h.brass)
   for s in (-1,1):
    with g.xf((s*5.14,A-.12,0)):
     g.lathe((0,0,0),[(.988,0),(.99,.28),(.86,.65),(.86,1.6),(.74,1.82),(.591,1.992),(.52,8.536),(.681,8.78),(.87,8.918),(.888,9.42),(.78,9.632),(.68,13.64)],[h.umber,h.bone,h.lime,h.bronze,h.brass,h.walnut,h.brass,h.bronze,h.umber,h.bone,h.bone],36)
   if i%2==0:archribs(g,(0,A,SPRING),5.23,8.61,.53,h.lime,56)
   g.block((0,A+.133,15.753),(10.75,.608,2.197),h.lime)
   for k in range(12):
    x=(k-5.5)*.807
    if i%2 or abs(x)>3.31:
     z=13.621 if i%2 else 14.259
     g.rounded((x,A-.09,z),(.721,.481,3.343 if i%2 else 2.04),.285,h.walnut,'XZ')
     g.rounded((x,A-.365,z),(.444,.091,2.725 if i%2 else 1.52),.211,h.umber,'XZ')
     g.block((x,A-.432,z),(.042,.06,1.178 if i%2 else .958),h.brass)
   g.block((0,A-.16,15.528),(10.57,1.167,.325),h.bronze)
   for k in range(18):
    g.block(((k-8.5)*.562,A-.578,15.91),(.286,.419,.467),h.walnut)
 g.finish()
 g=Batch('Rotunda • segmented shell',co)
 for i in range(3):
  g.band((0,0,16.344+i*.172),12.12+i*.122,13.667,.148,h.brass if i==1 else h.bronze,8,False,pi/8)
 for i in range(48):
  t=i*tau/48
  with g.xf(r=t):
   g.rod((0,12.661,16.496),(0,4.358,21.65),.147 if i%3==0 else .057,h.walnut,12)
   g.rod((0,12.514,16.578),(0,4.328,21.523),.053,h.brass,10)
 g.lathe((0,0,0),[(13.739,16.34),(4.49,22.22),(4.49,22.71),(14.,16.81)],h.lime,96,True,False,True)
 g.band((0,0,21.88),4.15,4.71,.614,h.bronze,80)
 g.cyl((0,0,22.65),4.562,.22,h.wick,64)
 g.finish()

def lightroom(h,co,v):
 world_fill('#b7d3e9',.277)
 for s in [-1,1]:
  for i in range(NB):
   y=-(A+BAY*(i+.5))
   for z in (2.362,7.18):
    panel(co,'Scatter from volume',(s*4.866,y,z),(s*2.62,y,z-.63),3.21,3.6,46 if z<4 else 42,'#2794ff',154,.48)
   if i>0:
    y=-(A+BAY*i)
    pool(co,'Portrait / iris',(s*3.64,y-1.399,4.36),(s*4.074,y,1.577),63,'#ffce91',31,.65,.181)
   panel(co,'Stacks / grazing light',(s*3.87,y-.0,10.806),(s*4.79,y,5.35),1.31,3.9,47,'#ffc381',121,.77)
 for i in range(NB):
  y=-(A+BAY*(i+.5))
  panel(co,'High window / frost',(-2.94,y,12.91),(2.7,y+1.8,1.462),2.41,3.94,291 if i in (2,5) else 41,'#ffe6bc',107)
 for i in (0,pi*.5,-pi*.5):
  p=rot(i)@V((0,END-1.89,9.064))
  panel(co,'Far screen',p,(0,0,1),7.2,6.381,238,'#ffd095')
  for j in range(3):
   p=rot(i)@V((0,A+3.66+8.5*j,10.06))
   panel(co,'Side wing / dome',p,(p.x,p.y,.6),7.2,7.5,141,'#ffc67e')
 light('Crown aperture',(0,0,20.38),'AREA',2147,'#ffddac',co,(0,0,0),8.363)
 pool(co,'Crown mirror',(-5.637,.1,15.27),(1.931,-9.,0),7150,'#ffdcc1',34,.43,.572)
 if not 'dry' in v:
  haze(co,(0,-.6,10.95),(84.,84.,22.22),.0042,.478,'#c9d3db',0)
 if not 'flat' in v:
  pool(co,'North lantern / cold',(.663,END-5.179,7.982),(0,END-.93,3.291),381,'#9dcfff',67,.48,.514)
  pool(co,'North lantern / warm',(-3.615,END-2.592,6.13),(-.912,END-.442,2.111),317,'#ffb462',53,.54,.21)
  for s0 in (-1,1):
   for n in [1,2,3,4,5]:
    y=A+n*BAY
    pool(co,'Heritage • north wing',(s0*3.531,y+1.161,4.499),(s0*4.063,y,1.526),53,'#ffcc92',33,.53,.163)
    y=y-BAY/2
    panel(co,'North stacks • cool',(s0*4.86,y,2.453),(s0*1.261,y,1.531),3.184,3.491,51,'#2e99ff')
  pool(co,'Landing • amber shaft',(-3.776,-15.87,12.019),(2.7,-19.84,.0),3716,'#ffbc74',23,.29,.361)
  pool(co,'Silhouette • slatted shaft',(-3.91,-27.64,11.91),(2.3,-31.74,.0),4786,'#ffca8d',18,.24,.326)
  pool(co,'Terminal • amber',(-3.163,-21.503,11.412),(1.75,-23.74,.0),2135,'#ffc38a',24,.46,.328)
def camera(a,h):
 co=collection('00   /   lens')
 cam('Archivum • reverse',(-.8,-15.17,4.33),(.44,-37.1,3.618),25,co)
 cam('Archivum • catwalk',(3.824,-23.721,5.937),(-2.694,-30.146,3.419),26,co)
 cam('Archivum • rack',(-3.665,-23.051,1.584),(-5.17,-23.689,1.458),54,co)
 cam('Archivum • bronze',(2.944,-24.01,1.75),(4.047,-26.04,1.755),74,co)
 if 'foundry' in a.variant:
  # The heritage alcoves are at the successive divisions of each wing.
  for side in (-1,1):
   for k in (4,3,2):
    pos=V((side*(W-1.136),-(A+k*BAY),1.798))
    cam('Record • %s %s'%('west' if side<0 else 'east',k),pos+V((-side*1.345,-.926,.061)),pos,35,co,12.)
 cam('Archivum • nexus',(1.65,6.4,1.36),(-.59,-7.56,7.44),21,co)
 o=cam('VII   /   via sapientiae',(0,-33,3),(0,0,5),26,co,4.5,17.)
 if 'east' in a.variant:travel(o,[(0,(-2.164,-40.65,1.576),(.185,-14.15,3.638),6.6,27),(.384,(-1.092,-37.29,1.92),(.234,-11.53,4.801),10.68,26),(.805,(-.121,-34.274,2.836),(.059,-8.56,5.962),15.47,24.7),(1,(.135,-33.328,3.102),(-.051,-7.67,6.112),15.94,24.5)])
 else:
  travel(o,[(0,(-2.221,-40.74,1.432),(.136,-14.945,4.613),7.581,28.4),(.384,(-1.313,-37.821,1.722),(.219,-11.21,5.033),11.7,25.3),(.805,(-.285,-35.645,1.994),(.038,-8.174,5.719),15.83,23.1),(1,(-.047,-35.17,2.183),(-.023,-7.867,5.973),15.86,22.7)])
def build(a):
 h=House()
 # Resolve the lighting preset independently of any appended animation options.
 presets={'S07':'dusk+blue','S08':'pair+dusk+blue','S09':'dusk'}
 a.variant='+'.join(presets[a.shot] if k=='main' else k for k in a.variant.split('+'))
 v=a.variant.split('+')
 co=collection('01   /   Hall of Records')
 cases=[cabinet(h,i) for i in range(4 if 'test' not in v else 2)]
 oak=rack(h);pil=pier(h)
 portraits=[plinth(h,i) for i in range(7 if 'test' not in v else 3)]
 roof=ceiling(h)
 lib=longroom(h,cases,oak,pil,portraits,roof)
 for i in range(4):instance(lib,'Wing • '+str(i),(0,0,0),co,r=i*pi/2)
 tower(h,co)
 vault(h,co)
 if 'bare' not in v:tellurium(h,co)
 register(h,co);study(h,co)
 lightroom(h,collection('05   /   practical lights'),v)
 camera(a,h)
 acting(a,h,collection('06   /   a line of inquiry'),v)
 closecamera(a)
 if 'dusk' in v:dusk(h,collection('Last light'),a.shot)
 if 'blue' in v:bluehour(h,collection('Late shafts'),a.shot)

def vault(h,co):
 g=Batch('North stacks • restricted collection',co,bv=.0064)
 y=END-.193
 with g.xf((0,y,0)):
  g.block((0,.73,3.171),(5.615,1.,6.548),h.ink)
  for s in [-1,1]:
   with g.xf((1.19*s,0.,0)):
    g.rounded((0,-.093,3.096),(2.349,.461,6.389),.126,h.forge,'XZ')
    nested(g,0,-.325,3.262,2.132,5.891,[(0,0,h.bronze),(.056,.037,h.trim),(.122,.047,h.brass),(.145,.045,h.gap),(.221,.005,h.trim)],radius=.429)
    g.rounded((0,-.344,3.192),(1.701,.083,5.232),.36,h.trim,'XZ')
    for j in range(11):
     w=.092 if j not in (0,10) else .124
     x=(j-5)*.145
     g.rounded((x,-.413,3.146),(w,.071,4.722+.42*cos((j-5)*.41)),w*.471,h.ebony,'XZ')
     g.block((x,-.453,3.144),(.012,.025,3.831),h.bronze)
    g.block((-1.08*s,-.385,3.18),(.075,.164,6.32),h.brass)
    g.block((-1.015*s,-.396,3.268),(.051,.134,5.263),h.bronze)
   # Massive four-part facing on tapered support posts
   for i,x in enumerate([2.697,3.131]):
    with g.xf((s*x,-.446,0)):
     cornice(g,(0,0,0),.348,.753,[(0,.142,h.ink),(.321,.144,h.bronze),(.516,.079,h.umber),(2.453,.038,h.trim),(2.872,.021,h.bronze),(5.981,0,h.brass),(6.123,.076,h.umber),(6.386,.122,h.umber)],.065)
     cove(g,(0,-.408,4.45),.167,2.181,h.blue if i==0 else h.globe,h.forge,h.brass)
  for r,z,ma in [(1.35,-.445,h.gap),(1.322,-.506,h.bronze),(1.24,-.535,h.brass),(1.205,-.562,h.forge),(1.129,-.597,h.trim),(1.071,-.617,h.bronze),(.971,-.638,h.ink)]:
   with g.xf((0,z,3.163),(pi/2,0,0)):
    g.cyl((0,0,0),r,.088,ma,96)
  with g.xf((0,-.686,3.163),(pi/2,0,0)):
   for k in range(32):
    with g.xf(r=tau*k/32):
     g.block((0,1.182,-.047),(.062,.119,.106),h.brass if k%4==0 else h.umber)
     g.oval((0,1.187,.012),.017,h.steel,8,5)
   g.band((0,0,.018),.204,.294,.067,h.blue,64)
   g.band((0,0,.032),.308,.353,.087,h.brass,64)
   g.cyl((0,0,.017),.146,.023,h.copper,36)
   for k in range(5):
    with g.xf(r=tau*k/5+pi):
     g.extrude([(-.071,.301),(-.027,.907),(0,.933),(.027,.908),(.071,.301)],.008,.032,h.blue,'XY')
     g.block((0,.885,.025),(.168,.054,.123),h.bronze)
     for s in [-1,1]:g.beam((.094*s,.383,.029),(.078*s,.82,.026),.025,.065,h.brass)
  for s in [-1,1]:
   for k in range(4):
    x=(.372+k*.536)*s
    g.rounded((x,-.48,1.092),(.351,.047,.734),.152,h.trim,'XZ')
    with g.xf((x,-.522,1.097),(pi/2,0,0)):
     g.band((0,0,0),.129,.163,.042,h.brass,24)
     g.cyl((0,0,.016),.126,.056,h.forge,24)
     g.cyl((0,0,.053),.078,.047,h.bronze,8)
    g.block((x,-.514,5.308),(.161,.135,.773),h.bronze)
   for k in range(5):
    g.block((s*2.326,-.637,1.347+.831*k),(.321,.241,.341),h.bronze)
    g.block((s*2.326,-.781,1.347+.831*k),(.162,.076,.255),h.trim)
  for j in range(2):
   for s in (-1,1):
    g.block((1.196*s,-.5,.529+.107*j),(1.963,.133,.059),h.bronze)
  # Two-stage access console mounted on the reception side
  with g.xf((2.088,-1.177,.02)):
   g.rounded((0,0,.673),(.589,.568,1.357),.079,h.forge)
   g.rounded((0,0,1.346),(.651,.681,.128),.058,h.brass)
   with g.xf((0,-.177,1.487),(rad(61),0,0)):
    g.rounded((0,0,0),(.613,.745,.133),.061,h.trim)
    g.rounded((0,0,.073),(.534,.667,.031),.056,h.screen)
    for i in range(4):
     g.block((-.041,.229-.067*i,.094),(.307-.027*i,.033,.008),h.blue if i<3 else h.jade)
    for i in range(3):
     for j in range(2):
      g.rounded((-.158+.155*i,-.098-.116*j,.103),(.112,.071,.019),.014,h.warning if i==1 and j==0 else h.steel)
   g.rod((0,.078,1.28),(0,.112,2.071),.143,h.bronze,18)
   g.oval((0,-.036,2.046),(.168,.122,.173),h.ink,22,13)
   g.oval((0,-.154,2.046),(.053,.023,.053),h.warning,22,11)
 g.finish()
 panel(co,'Vault • access spill',(2.186,y-2.03,1.77),(2.093,y-.199,1.432),.419,.17,3.455,'#68cfff',156)
 # Close side rooms and give the southern entrance a practical return
 g=Batch('Boundary • public way',co,bv=.013)
 for d in [-1,1]:
  with g.xf((d*END,0,0),-d*pi/2):
   for s in (-1,1):
    g.block((s*1.27,.04,3.41),(2.496,.368,6.953),h.walnut)
    plate(g,1.19*s,-.153,3.37,1.942,5.915,h.umber,h.brass,h.trim,.17,.271)
  g.block((d*3.707,-END-3.68,3.842),(2.223,7.873,7.866),h.umber)
  g.block((d*3.07,-END-1.2,3.46),(1.04,1.764,7.05),h.walnut)
  g.block((d*2.568,-END-.773,3.123),(.137,.058,6.381),h.brass)
 g.block((0,-END-3.62,7.342),(6.538,8.786,.756),h.umber)
 g.block((0,-END-4.426,-.127),(7.237,9.174,.253),h.slate)
 g.block((0,-END-8.5,3.924),(7.263,.54,8.266),h.sand)
 g.finish()
 panel(co,'Reader entrance • borrowed sky',(0,-END-4.11,4.605),(0,-END,1.442),3.254,3.14,89,'#ffb065')
def tellurium(h,co):
 g=Batch('Astrolabe • base',co,bv=.007)
 g.lathe((0,0,0),[(2.47,.0),(2.47,.068),(2.36,.13),(2.281,.183),(2.158,.184),(2.142,.223),(1.926,.274),(1.851,.353),(1.851,.432),(1.729,.48),(1.729,.828),(1.774,.867),(1.735,.91),(1.651,.952),(1.376,.978),(1.314,1.096),(.822,1.103),(.617,1.89),(.518,2.12),(.456,2.521),(.454,2.869),(.552,2.928)], [h.slate,h.brass,h.ochre,h.brass,h.trim,h.bone,h.lime,h.brass,h.bronze,h.ebony,h.blue,h.brass,h.walnut,h.brass,h.lime,h.brass,h.lime,h.umber,h.bronze,h.trim,h.brass],72)
 for i in range(16):
  with g.xf(r=i*tau/16):
   g.taper(0,-1.021,1.147,2.32,.16,.54,.088,.21,h.bronze,0,.452)
   g.block((0,-1.732,.682),(.171,.046,.308),h.brass)
 g.finish()
 g=Batch('Astrolabe • orbital scales',co)
 p=(0,0,5.112)
 with g.xf(p):
  for i,(x,y,z,r) in enumerate([(0.,.214,0,2.358),(pi/2,0,0,2.256),(1.29,.68,.04,2.144),(.514,-.7,1.606,2.028)]):
   with g.xf(r=(x,y,z)):
    g.band((0,0,0),r-.085,r,.133,h.brass,156)
    g.band((0,0,0),r,r+.011,.04,h.umber,156)
    for j in range(60):
     with g.xf(r=j*tau/60):
      g.block((0,r+.009,.0),(.018 if j%5 else .036,.033,.069 if j%5 else .136),h.lightgold if j%5 else h.trim)
    if i==1:
     for j in range(6):
      with g.xf(r=j*tau/6):
       g.rod((0,2.13,0),(0,1.139,0),.041,h.bronze,10,.013)
       g.oval((0,r,0),.144,h.bronze,18,13)
  for j in (1.,-.88):
   with g.xf(r=(j*.23,j*1.8,.54)):
    g.hoop((0,0,0),1.016,.031,h.lightgold,84,8)
    g.oval((1.019,0,0),.237,h.copper,22,14)
  g.oval((0,0,0),.599,h.wick,44,28)
  for z in np.linspace(-.49,.49,6):g.hoop((0,0,z),sqrt(.617**2-z**2),.029,h.bronze,68,8)
  g.rod((0,0,-2.185),(0,0,2.18),.038,h.brass,14)
 o=g.finish()
 key(o,'rotation_euler',1,(0,0,.34));key(o,'rotation_euler',sc().frame_end,(0,0,.50));linear_keys(o)
 light('Astrolabe • centre',(.1,-.51,5.087),'POINT',243,'#ffcc83',co,size=.721)

INFO=(1.612,-23.729,0.)
SURF=(.353,.223,1.088)
ANGLE=rad(-23)
def point_on_pad(x,y,lift=.0):
 return V(INFO)+V(SURF)+M.Rotation(ANGLE,3,'X')@V((x,y,lift))
def register(h,co):
 if 'inlay' in sc().get('Variant','').split('+'):
  # Project the blue return normal to the glass and just in front of it.
  # This keeps all ten fingers on one side of the lamp at contact.
  for x,y,w,d,wt,colour in [(-.162,0,.362,.302,.512,'#57b2e7'),(.177,0,.28,.283,.803,'#6acce9')]:
   o=panel(co,'Cold return • leaflet',point_on_pad(x,y,.00029),point_on_pad(x,y,.45),w,d,wt,colour,163)
   o.visible_glossy=False
 else:panel(co,'Cold return • leaflet',(INFO[0]+.25,INFO[1]+.207,1.131),(INFO[0]+.3,INFO[1]+.7,1.585),.571,.253,2.16,'#5ad5ff',142)
 warm=emit('Archive • phosphor ochre','#ffac39',3.1)
 blue=emit('Archive • actinic','#3bbdff',2.35)
 fade=emit('Archive • idle','#2463a6',.673)
 g=Batch('Register • archivist’s station',co,bv=.0045)
 with g.xf(INFO):
  cornice(g,(0,0,0),1.745,.584,[(0,.125,h.ink),(.071,.125,h.brass),(.102,.104,h.bronze),(.23,.073,h.lime),(.668,.011,h.lime),(.746,.029,h.umber),(.781,.072,h.brass),(.797,.091,h.ebony)],.067)
  for s in (-1,1):
   for j in range(9):
    x=(.312+j*.067)*s
    g.block((x,-.381,.451),(.037,.056,.473),h.umber)
   with g.xf((0,0,0),s*pi/2):
    cove(g,(0,-.961,.45),.447,.212,blue,h.trim,h.brass)
  with g.xf((0,-.38,.44),(pi/2,0,0)):wheel(g,(0,0,0),.207,.049,h.brass,h.bronze,8,False)
  cornice(g,(0,0,.782),2.41,.898,[(0,-.11,h.ink),(.039,.005,h.bronze),(.061,.064,h.brass),(.075,.068,h.ebony),(.157,.081,h.trim),(.189,.064,h.brass),(.203,.054,h.walnut)],.163,5)
  g.rounded((0,0,.993),(2.416,.912,.039),.127,h.ebony)
  for s in [-1,1]:
   g.rounded((0,.493*s,.912),(2.245,.094,.088),.022,h.gap,'XZ')
   for i in range(9):
    g.block(((i-4)*.234,.545*s,.912),(.218,.009,.032),blue if i%4!=1 else fade)
  # Slanted working area. Top boundary equals point_on_pad(x,y).
  with g.xf(SURF,(ANGLE,0,0)):
   for d,w,l,z,m in [(.088,.907,.483,-.089,h.trim),(.032,.872,.438,-.028,h.brass),(.016,.846,.414,-.011,h.forge),(.009,.729,.357,-.0046,h.screen)]:
    g.rounded((0,0,z),(w,l,d),.041,m)
   for s in [-1,1]:
    for j in range(5):
     if s==1 and j==1 and 'retainer' in sc().get('Variant','').split('+'):
      from sets.codex import retainer
      retainer(h,co,point_on_pad,ANGLE)
      continue
     g.rounded((s*.398,-.141+j*.067,.002),(.036,.052,.008),.008,blue if j==1 and s==-1 else h.steel if j!=3 else warm)
  g.rounded((-.654,.08,1.018),(.926,.612,.019),.065,h.padding)
  for k in range(4):
   with g.xf((-.8,.064,1.041+.038*k),.069*k):
    g.rounded((0,0,0),(.281,.366,.033),.018,h.forge)
    g.rounded((0,0,.014),(.23,.302,.012),.014,h.screen)
    g.block((-.114,.0,.017),(.006,.202,.006),h.blue)
    for u in range(3):g.oval((-.087+.026*u,.126,.022),(.006,.004,.0021),warm if u==k else h.steel,8,4)
  for j in [-1,1]:
   for k in range(3):
    x=1.03*j;y=-.231+k*.065
    g.rounded((x,y,1.033),(.129,.041,.037),.011,h.trim)
    g.rounded((x,y,1.054),(.068,.018,.009),.006,h.jade if k==0 else h.bronze)
 g.finish()
 g=Batch('Data / letterpress in sapphire',co)
 rng=random.Random(923)
 with g.xf(V(INFO)+V(SURF),(ANGLE,0,0)):
  indexed='indexing' in sc().get('Variant','').split('+')
  for i in range(3):
   g.band((-.146,-.004,.00069 if indexed else .0014),.057+i*.039,.0588+i*.039,.00061,[fade,blue,fade][i],48)
  for i in range(54 if 'indexing' in sc().get('Variant','').split('+') else 84):
   t=rng.random()*tau;r=rng.random()**.45*.151
   x=-.146+r*cos(t);y=-.004+r*sin(t)
   size=rng.uniform(.0009,.0029)
   g.oval((x,y,.00059 if indexed else .0021),(size,size,.000421) if indexed else size,rng.choice([blue,fade,h.white,warm]),8 if indexed else 6,3)
  for i in range(0 if indexed else 18):
   y=-.145+.017*i
   g.block((.174,y,.0011),(.272,.0081,.0008),h.forge)
   g.block((.037,y,.0022),(.012,.0068,.001),warm if i%4==2 else blue)
   for j in range(8):
    w=rng.uniform(.004,.021)
    g.block((.069+j*.031,y,.002),(w,.0028,.0008),blue if j<2 or i%6==2 else fade)
  for k in (-1,1):
   g.block((0.,k*.165,.001),(.671,.003,.001),fade)
   for j in range(6):g.block((-.328,k*.017+j*.013,.002),(.007,.006,.001),blue)
 g.finish()
 # locator cursor on the same plane
 if 'indexing' in sc().get('Variant','').split('+'):
  from sets.codex import select_record
  select_record(h,co,point_on_pad,ANGLE,warm,blue,fade)
  return
 # Original moving reticle, keyframed to the distal fingertip
 g=Batch('Search • selection',co)
 g.band((0,0,0),.027,.03,.001,warm,36)
 g.block((0,0,0),(.084,.002,.0006),h.white)
 g.block((0,0,0),(.002,.084,.0006),h.white)
 q=g.finish((0,0,0),(ANGLE,0,0))
 for f,x,y in [(1,-.222,-.052),(23,-.222,-.052),(41,-.104,.019),(55,.079,.052),(68,.114,.041),(120,.114,.041)]:key(q,'location',f,point_on_pad(x,y,.004))
def study(h,co):
 n=collection('Reading desk • return',False)
 g=Batch('Reading desk • return',n,bv=.003)
 for si in (-1,1):
  cornice(g,(.753*si,0,0),.29,.537,[(0.,.054,h.slate),(.063,.041,h.brass),(.089,.026,h.umber),(.188,-.041,h.bronze),(.267,-.042,h.lime),(.609,-.018,h.umber),(.763,.07,h.walnut)],.052)
 g.rounded((0,0,.775),(2.266,.838,.144),.082,h.ebony)
 g.rounded((0,0,.853),(2.248,.828,.036),.081,h.brass)
 g.rounded((0,0,.877),(2.236,.815,.044),.078,h.walnut)
 for y in [-.43,.43]:
  g.block((0,y,.773),(2.08,.012,.025),h.blue)
 for x in [-.67,.12]:
  g.rounded((x,0,.923),(.555,.392,.061),.036,h.trim)
  g.rounded((x,0,.955),(.51,.351,.012),.03,h.screen)
  for j in range(12):
   g.block((x-.113+.03*sin(j),-.131+j*.023,.964),(.169+.04*cos(j),.009,.002),h.blue)
 # lantern and two free stools
 with g.xf((.844,0,.891)):
  g.lathe((0,0,0),[(.116,0),(.14,.036),(.082,.093),(.052,.109),(.041,.27),(.127,.378),(.141,.426),(.126,.46),(.081,.72),(.045,.749)],[h.umber,h.brass,h.trim,h.umber,h.brass,h.trim,h.bronze,h.globe,h.brass],24)
  for j in range(7):
   with g.xf(r=tau*j/7):g.rod((0,-.132,.408),(0,-.087,.728),.008,h.bronze,7)
 for s in [-1,1]:
  with g.xf((s*.44,s*.837,0),s*.478):
   g.lathe((0,0,0),[(.289,0),(.283,.044),(.187,.076),(.113,.11),(.072,.219),(.102,.317),(.241,.392),(.265,.416),(.249,.433),(.235,.497),(.206,.513),(.136,.521),(.055,.511)],[h.trim,h.bronze,h.walnut,h.bronze,h.bronze,h.walnut,h.brass,h.trim,h.padding,h.padding,h.padding,h.padding],34)
   g.hoop((0,0,.417),.262,.007,h.bronze,34,6)
 g.finish()
 for i,(x,y,t) in enumerate([(-1.484,-18.726,.12),(-1.372,-29.471,-.13),(1.384,18.31,pi),(-1.438,24.731,pi),(2.07,30.311,pi+.04)]):
  if 'scholar' in sc().get('Variant','').split('+'):
   from lib.reliquary import desk
   if i==0:desks=[desk(h,idx) for idx in range(3)]
   n=desks[[0,1,0,2,1][i]]
   if 'peruse' in sc().get('Variant','').split('+') and i==0:t+=pi
  instance(n,'Readers • '+str(i),(x,y,0),co,r=t)
  light('Desk pool',(x+.815*cos(t),y+.815*sin(t)-.161,1.58),'POINT',4.831,'#ffbf60',co,size=.154)

def patron(a,co,v):
 A=Actor('Nalo',co,(.05,-33.225,0),176.75,lod=1,suit='page')
 def stroll(q,t,f):
  glance=step(f,18,39)*step(f,76,58)
  turn=step(f,83,126)
  q['head']=(-2.-12.4*glance+1.5*turn,-1.5*glance,q['head'][2]+19*glance-9*turn)
  q['express']=facecue(f,[43,116])
 walk(A,speed=1.255,stepframes=13,phase=4,acting=stroll)
 if 'leaf' in v:
  M0=Actor('Maela',co,(2.038,-22.95,0),-11,lod=1)
  def prepare(t,f):
   up=step(f,47,88);back=step(f,92,129)
   ask=up-back
   right=V((-.228,-.375,1.207))+V((-.079,-.06,.036))*step(f,69,123)
   left=V((.336,-.279,1.232))+V((.046,-.116,.0))*step(f,103,140)
   arms={'R':dict(at=right,pole=(-.74,.366,-.82),fingers=(.224,-1,-.272),thumb=(.91,-.073,-.627),curl=(.117,.153,.186,.195,.237)),
         'L':dict(at=left,pole=(1,.56,-.64),fingers=(.553,-1,-.215),thumb=(-1,0,-.17),curl=(.132,.099,.123,.168,.233))}
   q=dict(arms=arms,head=(22.-18.661*ask,1.7-2.36*up,-5.-18.15*ask),
               chest=(4.19-1.12*ask+.39*sin(t*5),-.661,-1.14-2.86*ask),
               gaze=(3.-5.344*step(f,44,56)+5.12*step(f,91,108),-9.1*pulse(f,51,17)),
               pelvis=(-.01,-.014,.014),express=facecue(f,[43,97],smile=.067+.112*ask))
   if M0.edition==10 and 'receive' in v:
    from atelier.nu import receive
    receive(M0,q,f,ANGLE,point_on_pad(-.222,-.052,.005))
   return q
  M0.plan(prepare,2 if M0.edition==10 else 3,[43,97]+blinkkeys([43,97]))
 else:quiet(Actor('Maela',co,(2.16,-22.921,0),-14,lod=1),pitch=17,look=-1,across=True,blinks=[])
 lite=2
 B=Actor('Tisse',co,(-4.424,-19.17,0),-89,lod=lite)
 quiet(B,pitch=-13,look=1,blinks=[])
 C=Actor('Ilu',co,(4.539 if 'leaf' in v else 4.578,-28.388,0),85,lod=1)
 def shelving(q,t,f):
  w=step(f,32,97)
  q['head']=(-3+14*w,2.,-15*w)
  q['arms']['R']=dict(at=(.015,-.35,1.28-.237*w),pole=(-1,.26,-.78),fingers=(.68,-.99,.31),thumb=(.76,.19,1),curl=.185)
  q['express']=facecue(f,[51],.05)
 quiet(C,acting=shelving)
 if 'recess' in v:
  D=Actor('Dari',co,(1.036,-15.113,0),-84,lod=lite)
  def greet(q,t,f):
   hi=step(f,44,81);bow=step(f,82,89)*step(f,106,91)
   p,r,y=q['chest'];q['chest']=(p+2.36*bow,r,y-12.51*hi)
   q['head']=(-2.+6.07*bow,1.2,-2.-15.2*hi)
   q['gaze']=(1.,-3.-4.97*step(f,40,51)+5.22*step(f,63,81))
  walk(D,speed=.984,phase=3,look=-8,across=True,stop=72,ease=18,acting=greet,blinks=[])
  E=Actor('Una',co,(-2.49,-14.973,0),64,lod=lite)
  def welcome(q,t,f):
   hi=step(f,41,63)
   bow=step(f,97,109)*step(f,130,111)
   q['head']=(5.-1.74*hi+6.81*bow,.826,11.*(1.-hi)+2.*hi)
   p,r,y=q['chest'];q['chest']=(p+2.14*bow,r,y)
  quiet(E,across=True,acting=welcome,blinks=[])
  outer_readers(co,lite)
  return
 D=Actor('Dari',co,(.6,-14.963,0),84,lod=lite)
 if 'peruse' in v:
  def read(q,t,f):
   # Carry the glance ahead of the turn. Settle by the catalogue drawer.
   pause=step(f,83.,108.);up=step(f,97.,120.)
   q['head']=blend3(q['head'],(3.816-18.57*up,-1.38,6.1+2.21*up),pause)
   q['gaze']=(-4.83*step(f,89.,99.)*step(f,122.,101.),3.87*step(f,72.,85.)*step(f,105.,88.))
  walk(D,speed=.994,phase=3,look=-8,across=True,stop=82 if 'stacks' in v else 103,ease=18,acting=read,blinks=[])
 else:walk(D,speed=.994,phase=3,look=-8,across=True,blinks=[])
 E=Actor('Una',co,(3.278,-14.526,0),-102,lod=lite)
 quiet(E,across=True,look=-11,pitch=4,blinks=[])
 outer_readers(co,lite)

def outer_readers(co,lite):
 F=Actor('Suvi',co,(-4.9,3.18,0),90,lod=lite)
 walk(F,speed=.883,stepframes=15,phase=3)
 G=Actor('Pell',co,(-5.914,3.45,0),84,lod=lite)
 walk(G,speed=.928,phase=8)
def search_scene(a,co,v):
 A=Actor('Maela',co,(2.038,-22.95,0),-11,lod=0)
 if 'alcove' in v:
  B=Actor('Nalo',co,(.871,-22.685,0),41.87,lod=0,suit='page')
 else:B=Actor('Nalo',co,(.933,-23.074,0) if 'pair' in v else (2.017,-24.496,0),61 if 'pair' in v else 176,lod=0,suit='page')
 def action(t,f):
  glance=step(f,56,77);far=step(f,79,99)
  up=step(f,59,84);down=step(f,107,124)
  x,y=cue(f,[(1,(-.222,-.052)),(23,(-.222,-.052)),(41,(-.104,.019)),(55,(.079,.052)),(68,(.114,.041)),(120,(.114,.041))])
  pad=point_on_pad(x,y,.005)
  tip=V(pad)+V((-.663*up+.125*down,.533*up-.153*down,.065*(1-step(f,6,23))+.433*up-.187*down))
  ar=rest_arms(A)
  ar['R']=fingertip(A,'R',A.local(tip),fingers=(.164+.234*step(f,24,58)-1.31*up,-1.+1.677*up-.71*down,-.432+.815*up-.643*down),thumb=(.96-.82*up,-.04-.939*up,-.651+1.175*up),pad=-.0028,curl=(.21,.025,.191-.111*up,.241-.057*up,.308-.039*up),pole=(-.68,.36,-.72-.69*up))
  if 'gesture' in v and f<60:
   reach=step(f,24,58)
   make=step(f,1,22)
   recover=step(f,43,59)
   fingers=blend3((-.052+.298*reach,-1.,-.486+.019*reach),ar['R']['fingers'],recover)
   thumb=blend3((.96,-.053,-.697+.064*reach),ar['R']['thumb'],recover)
   curl=tuple(lerp(a,b,recover) for a,b in zip((-.171+.056*reach,.053+.067*make,-.076-.039*(1-make),.041+.038*(1-make),.147+.068*(1-make)),ar['R']['curl']))
   ar['R']=fingertip(A,'R',A.local(tip),fingers=fingers,thumb=thumb,pad=-.0028,curl=curl,pole=(-.68,.36,-.72))
  if 'glide' in v and f<60:
   reach=step(f,24,58)
   make=step(f,1,22)
   recover=step(f,40,59)
   fingers=blend3((-.043+.321*reach,-1.,-.489+.071*reach),ar['R']['fingers'],recover)
   thumb=blend3((.96,-.067,-.956+.157*reach),ar['R']['thumb'],recover)
   curl=tuple(lerp(a,b,recover) for a,b in zip((-.21+.038*reach,.048+.077*make,-.034+.103*(1-make),.093+.052*(1-make),.232+.083*(1-make)),ar['R']['curl']))
   ar['R']=fingertip(A,'R',A.local(tip),fingers=fingers,thumb=thumb,pad=-.0025,curl=curl,pole=(-.68,.36,-.72),adduct=1.335*(1.-recover))
  if 'quartz' in v and f<60:
   reach=step(f,24,58)
   make=step(f,1,24)
   recover=step(f,42,59)
   fingers=blend3((-.036+.315*reach,-1.,-.479+.07*reach),ar['R']['fingers'],recover)
   thumb=blend3((.96,-.032,-.812+.104*reach),ar['R']['thumb'],recover)
   curl=tuple(lerp(a,b,recover) for a,b in zip((-.163-.04*make,.045+.062*make,.201+.111*make,.287+.084*make,.346+.069*make),ar['R']['curl']))
   ar['R']=fingertip(A,'R',A.local(tip),fingers=fingers,thumb=thumb,pad=-.00241,curl=curl,pole=(-.68,.36,-.72),adduct=4.251*(1.-recover),shelter=lerp(5.45,.92,recover))
  if 'recall' in v and f<60:
   # Follow the distal index. The remaining fingers close in a shallow arc
   # during the drag and settle from outside in on the release.
   reach=step(f,24,58)
   make=step(f,1,24)
   recover=step(f,42,59)
   fingers=blend3((-.062+.318*reach,-1.,-.473+.051*reach),ar['R']['fingers'],recover)
   thumb=blend3((.96,-.032,-.792+.106*reach),ar['R']['thumb'],recover)
   closed=(-.207+.032*reach,.045+.062*make,.141+.079*make-.033*reach,.213+.048*make,.233+.067*step(f,2,32))
   curl=tuple(lerp(a,b,recover) for a,b in zip(closed,ar['R']['curl']))
   ar['R']=fingertip(A,'R',A.local(tip),fingers=fingers,thumb=thumb,pad=-.00241,curl=curl,pole=(-.68,.36,-.72),adduct=10.47*(1.-recover),shelter=lerp(2.774,.92,recover))
  ar['L']=dict(at=(.382,-.41,1.2012),pole=(1,.56,-.64),fingers=(.585,-1,-.25),thumb=(-1,0,-.11),curl=(.13,.046,.065,.12,.2))
  if 'retainer' in v:
   from sets.codex import force
   hold=force(f);grace=step(f,54,73)
   ar['L']['at']=V(ar['L']['at'])+(qq(Z,11)@(M.Rotation(ANGLE,3,'X')@V((-.003714*(1-hold),.002*(1-hold),.01071-.01351*hold))))*(1.-grace)
   ar['L']['curl']=(.08+.047*hold,.046,.026+.018*hold,.115+.046*hold,.153+.042*hold)
  lift=step(f,57,88)
  ar['L']['at']=V(ar['L']['at'])+V((-.117,.276,-.243))*lift+Z*.128*sin(lift*pi)
  ar['L']['pole']=(1.-.53*lift,.56-.28*lift,-.64-.61*lift)
  if 'tuck' in v:
   # Retreat from the rim before lowering. The padded thumb rides the key.
   clear=step(f,55,77)
   ar['L']['at']+=V((.052,.185,.037))*clear+Z*.041*sin(pi*clear)
   ar['L']['curl']=tuple(lerp(k,z,clear) for k,z in zip(ar['L']['curl'],(.237,.189,.24,.266,.294)))
  ar['L']['fingers']=(.585-1.128*lift,-1.+.663*lift,-.25-.636*lift)
  q=dict(arms=ar,head=(24.6-24.8*glance-5*far,1.31-3.118*far,5.+7.3*step(f,36,57)-12.26*glance-24*far),chest=(6.1-4.3*glance+.42*sin(t*6),-.75,-1.16-6.*far),gaze=(5.-10*pulse(f,56,11),2.-8*pulse(f,68,11)-10.1*far),pelvis=(-.01,-.014,.013),express=facecue(f,[55,106],smile=.044+.198*glance,brow=.092+.146*far,part=.138*pulse(f,71,14)))
  if 'pair' in v:
   q['head']=(22.8-26.9*glance-2.24*far,1.31-1.118*far,5.+7.3*step(f,36,57)-44.3*glance-3.9*far)
   q['chest']=(6.1-4.3*glance+.42*sin(t*6),-.75,-1.16-12.8*glance-6.*far)
  if f>59:
   # Release the wrist from the pointing target. Elbow leads and the hand follows.
   phase=step(f,59,77)
   cfg=ar['R']
   wrist=A.local((1.587+.154*down,-23.189-.045*down,1.341-.176*down))
   cfg['at']=V(cfg['at']).lerp(wrist,phase)
   cfg['pole']=blend3((-.68,.36,-.72),(.38,-.81,-.692),phase)
   cfg['curl']=tuple(lerp(k,j,phase) for k,j in zip(cfg['curl'],(.238,.019,.277,.377,.458)))
   A.solve(**{k:q[k] for k in ('pelvis','chest','arms')})
   fore=(A.anchors['R']-A.anchors['Elbow.R']).normalized()
   target=V((-.901,.273-.61*down,.235-.473*down)).normalized()
   cfg['fingers']=V(cfg['fingers']).normalized().lerp(fore.lerp(target,.579).normalized(),phase)
   cfg['thumb']=V((.96,-.04,-.651)).lerp(V((-.042,-.493,.981)),phase)
   if f>=78:
    arm=ar['L']
    arm['fingers']=blend3(arm['fingers'],(A.anchors['L']-A.anchors['Elbow.L']).normalized(),.71*step(f,78,90))
  if 'attend' in v:
   from cast.letter import guide
   guide(A,q,f,v)
  if A.edition==10:
   from atelier.nu import index_action
   index_action(A,q,f,ANGLE,hold if 'retainer' in v else 0.)
  if f in (23,41,55,65,83,119):reach_error(A,q,f,spot=pad if f<60 else None)
  return q
 A.plan(action,1 if 'gesture' in v or A.edition==10 else 3,[23,41,55,65,83,119]+blinkkeys([55,106]))
 def ask(q,t,f):
  gaze=step(f,29,51);glance=step(f,83,99);turn=step(f,97,119)
  q.update(head=(17-15.45*gaze-8.1*glance+2.2*pulse(f,94,6),1.6-2*turn,4.-14.8*gaze+19.3*glance+18.7*turn),gaze=(5.-7.6*gaze-4*pulse(f,69,6),2.-7*pulse(f,30,6)+7.74*pulse(f,83,11)+2.85*turn),chest=(3.28-2*glance,0,.72+7.09*turn),express=facecue(f,[32,78],smile=.08+.15*glance,brow=.12+.24*glance,squint=.095-.06*turn))
  if 'pair' in v:
   q['head']=(21.3-10.4*gaze-5.4*glance-8*turn+2.31*pulse(f,94,6),1.27-3*turn,4.+11.8*gaze+8.3*glance+29.4*turn)
   q['chest']=(2.96-1.64*glance,-.51,2+24.3*turn)
   q['hip']=(.32,0,14.64*turn)
   q['gaze']=(4.-6.8*gaze-5*pulse(f,69,6),.4+4*pulse(f,30,6)+6.74*pulse(f,83,11)+3.48*turn)
   if 'attend' in v:
    from cast.letter import pupil
    pupil(B,q,f,v)
 quiet(B,across=False,acting=ask,blinks=[32,78],every=1 if 'attend' in v else 3)
 panel(co,'Warm gap / librarian',(3.101,-24.319,2.291),(2.061,-22.979,1.446),1.32,1.67,11.2,'#ffc283',121)
 panel(co,'Cut light / reading room',(2.578,-21.753,2.33),(2.068,-22.9,1.557),.433,1.27,35,'#ffd491',106)
 panel(co,'Blue edge',(.281,-25.62,2.65),(1.67,-23.34,1.413),1.654,1.08,17,'#609bff',125)
def departure(a,co,v):
 A=Actor('Nalo',co,(-.448,32.18,0),175,lod=1,suit='page')
 def turn(q,t,f):
  swing=step(f,57,90)
  q['head']=(-6.32-3.11*step(f,12,42)+8.17*swing,-.7,-5.-39.1*step(f,48,76)+11*step(f,73,94))
  q['gaze']=(-1.6,-8.1*step(f,43,64))
  q['chest']=(1.5,0,q['chest'][2]-27.3*swing)
  q['hip']=(0.,0.,-10.6*swing)
  q['express']=facecue(f,[49],smile=.016)
 walk(A,speed=1.192,stepframes=13.52,stop=74,phase=.3,acting=turn,blinks=[49])
 panel(co,'Vault • rim',(3.198,35.17,3.781),(-.24,34.89,1.553),1.72,2.7,87,'#ffbe79',122)
def acting(a,h,co,v):
 if 'blank' in v:return
 if a.shot=='S07':patron(a,co,v)
 elif a.shot=='S08':search_scene(a,co,v)
 elif a.shot=='S09':departure(a,co,v)
def closecamera(a):
 co=collection('00B   /   close work')
 if a.shot=='S08':
  cam('Index • detail',(1.245,-24.122,1.676),point_on_pad(0,0),63,co)
  cam('Index • reverse',(3.614,-23.411,1.482),(1.774,-23.646,1.414),42,co)
  o=cam('VIII   /   a thread of light',(-.481,-24.041,1.577),(2.011,-23.123,1.418),57,co,3.8,2.462)
  if 'pair' in a.variant:
   o.data.dof.aperture_fstop=2.26
   travel(o,[(0,(1.119,-24.199,2.301),(1.913,-23.478,1.146),(1.9,-23.5,1.108),72),(.301,(.987,-24.656,2.197),(1.911,-23.417,1.234),(1.974,-23.462,1.115),68),(.506,(.752,-25.113,1.828),(1.794,-23.267,1.374),(2.037,-23.076,1.504),62),(.734,(.742,-25.872,1.55),(1.507,-23.151,1.498),(2.035,-23.07,1.496),58),(1,(.724,-26.083,1.47),(1.445,-23.12,1.523),(.914,-23.148,1.68),57)])
   if 'inlay' in a.variant:
    # Measure in camera space. First follow the index, then the eyes at the far side.
    for f,d in [(1,1.454),(6,1.452),(13,1.485),(19,1.541),(23,1.581),(28,1.646),(31,1.700),(34,1.759),(36.819,1.813),(41,1.872),(44,1.922),(48,2.018),(52,2.089),(56,2.164),(61.214,2.271),(69,2.46),(76,2.644),(88.346,2.957),(97,3.041),(108,2.979),(120,3.018)]:
     key(o.data.dof,'focus_distance',f,d)
    for f,k in [(1,5.71),(23,6.28),(37,5.95),(59,3.216),(87,2.72),(120,2.91)]:
     key(o.data.dof,'aperture_fstop',f,k)
   if 'parallax' in a.variant:
    travel(o,[(0,(1.947,-24.622,2.261),(1.878,-23.496,1.174),1.544,72),(.301,(1.579,-24.983,2.162),(1.942,-23.487,1.199),1.704,70),(.506,(1.032,-25.211,1.851),(1.883,-23.283,1.371),2.275,63)])
    for f,d in [(1,1.535),(6,1.538),(13,1.589),(19,1.647),(23,1.680),(28,1.731),(31,1.772),(34,1.809),(36.819,1.842),(41,1.875),(44,1.905),(48,1.968),(52,2.039),(56,2.105),(61.214,2.217),(69,2.454)]:
     key(o.data.dof,'focus_distance',f,d)
   if 'threequarter' in a.variant:
    travel(o,[(0,(1.639,-24.337,2.364),(1.86,-23.501,1.145),1.551,71),(.301,(1.302,-24.861,2.206),(1.937,-23.471,1.218),1.872,69),(.506,(.931,-25.145,1.826),(1.842,-23.271,1.363),2.233,61)])
    for f,d in [(1,1.431),(6,1.436),(13,1.496),(19,1.576),(23,1.621),(28,1.69),(31,1.742),(34,1.793),(36.819,1.834),(41,1.873),(44,1.905),(48,1.962),(52,2.031),(56,2.088),(61.214,2.21),(69,2.416)]:
     key(o.data.dof,'focus_distance',f,d)
   if 'attend' in a.variant:
    for f,d in [(48,1.967),(52,2.077),(56,2.158),(61.214,2.229),(69,2.462),(76,2.705),(88.346,3.007),(97,3.152),(108,3.171),(120,3.081)]:
     key(o.data.dof,'focus_distance',f,d)
   if 'resolve' in a.variant:
    for f,d in [(76,2.737),(88.346,3.042),(97,3.176),(108,3.278),(120,3.336)]:
     key(o.data.dof,'focus_distance',f,d)
  elif 'orbit' in a.variant:
   o.data.dof.aperture_fstop=2.28
   travel(o,[(0,(.781,-24.046,1.802),(1.875,-23.461,1.177),(1.805,-23.49,1.114),67),(.381,(.221,-24.156,1.721),(1.884,-23.385,1.313),(1.969,-23.423,1.158),64),(.624,(-.566,-24.093,1.546),(1.916,-23.532,1.39),(2.031,-23.089,1.491),59),(1,(-1.349,-23.99,1.447),(1.944,-23.697,1.452),(2.028,-24.396,1.658),54)])
  elif 'east' in a.variant:travel(o,[(0,(-.106,-23.564,1.554),(1.951,-23.489,1.264),(1.9,-23.54,1.117),56),(.431,(-.296,-23.609,1.492),(1.91,-23.528,1.304),(2.03,-23.014,1.494),56),(.721,(-.528,-23.704,1.454),(1.817,-23.613,1.444),(2.013,-23.02,1.483),53),(1,(-.695,-23.796,1.469),(1.773,-23.65,1.522),(1.55,-24.46,1.683),51)])
  else:
   o.data.dof.aperture_fstop=2.71
   travel(o,[(0,(.37,-23.975,1.766),(1.941,-23.37,1.226),(1.91,-23.473,1.109),56),(.341,(-.136,-23.834,1.647),(1.961,-23.415,1.297),(2.018,-23.14,1.454),52),(.676,(-.809,-23.641,1.483),(1.819,-23.688,1.392),(1.976,-23.074,1.498),46.5),(.884,(-1.011,-23.527,1.457),(1.67,-23.737,1.447),(1.49,-24.367,1.714),44),(1,(-1.065,-23.481,1.446),(1.637,-23.773,1.453),(1.493,-24.382,1.71),44)])
 if a.shot=='S09':
  o=cam('IX   /   still locked',(-4.307,27.87,1.837),(0,END,3),60,co,3.4)
  travel(o,[(0,(-4.441,27.76,1.685),(-1.086,END-.926,2.848),(-4.073,30.52,1.854),55),(.216,(-4.199,27.97,1.731),(-.941,END-.958,2.622),(-4.047,30.52,1.866),54),(.434,(-3.741,28.356,1.78),(-.516,END-.915,2.368),(-.16,35.02,1.665),49.4),(.697,(-2.976,28.03,1.693),(-.362,END-.903,2.091),(.04,END-.9,2.731),43.8),(1,(-2.35,27.921,1.533),(-.331,END-.86,1.896),(-.193,35.346,1.631),39.4)])

def dusk(h,co,shot):
 # Shape the late light into separate pools; let the surroundings fall away.
 for o in tuple(db.objects):
  if o.type!='LIGHT':continue
  p=o.data
  def matches(*terms):return any(o.name.startswith(t) for t in terms)
  if matches('High window','Stacks / grazing'):p.energy*=.26
  if matches('Far screen','Side wing'):p.energy*=.552
  if matches('Scatter from volume'):
   p.energy*=1.12;p.color=hexa('#4985fb')
  if matches('Landing','Silhouette','Terminal •'):p.energy*=.61
  if matches('Crown aperture'):p.energy*=.449
  if matches('Crown mirror'):p.energy*=1.31;p.color=hexa('#ffbe82')
  if matches('Portrait /'):p.energy*=2.15
  if matches('Astrolabe'):p.energy*=.81
  if matches('Cut light /'):p.energy*=1.316
 if shot in ('S07','S08'):
  panel(co,'Nave • copper from clerestory',(-3.149,-27.851,8.95),(.789,-26.339,.91),1.61,1.841,578,'#ffbe79',99,.46)
  # A narrow fan of light from the right hand bank. No screen-space god rays.
  for i,y in enumerate((-32.49,-23.805,-19.376)):
   if shot=='S08' and i==1:continue
   side=-1 if i==1 else 1
   for j in [-1,0,1]:
    p=(side*4.269,y+.471*j,9.095)
    pool(co,'Specular shaft',p,(-side*.86+.04*j,y+.48*j+1.19,0),[1718,1628,2153][i],'#ffd19a',8.3,.264,.195)
  motes(co,(-3.31,-34.151,.2),(3.662,-17.913,5.0),460,67,1.4)
  if shot=='S08':
   panel(co,'Librarian • side bounce',(-.711,-22.86,2.183),(1.975,-23.36,1.616),.28,1.014,9.312,'#ffcf92',119)
   panel(co,'Librarian • ink',(2.852,-23.797,1.034),(1.19,-23.048,1.476),.662,.552,2.146,'#85bce5',122)
 if shot=='S09':
  panel(co,'Threshold • edge',(-2.705,37.49,3.781),(.116,34.166,1.334),.62,1.775,111,'#ffba73',111)

def bluehour(h,co,shot):
 for o in tuple(db.objects):
  if o.type!='LIGHT':continue
  p=o.data
  if o.name.startswith('Scatter from volume'):
   p.energy*=2.53;p.color=hexa('#2488ff')
  if o.name.startswith('Specular shaft'):
   p.energy*=.565
  if o.name.startswith('Nave •'):p.energy*=.47
  if o.name.startswith('High window'):p.energy*=.73
  if o.name.startswith('Crown mirror'):p.energy*=.76
 if shot=='S07':
  flood=panel(co,'Occident • reflected band',(-4.349,-29.467,8.395),(3.16,-24.267,.2),.725,1.583,456,'#ffce86',20,.381)
  for j in range(3):pool(co,'Sunset / refraction',(3.8,-19.36+j*.828,8.36),(-3.9,-16.35+j*.824,.45),10616,'#fff0cf',6.6,.28,.089)

