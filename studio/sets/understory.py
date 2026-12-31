"""A late leaf • one continuous beat, from the last student's glance to stillness.
The small unfolding movement of the hand interrupts a much faster falling leaf.
Units are metres. The close camera shares the well, slabs, sundirection and
light rigs of the wide. There are no flats in the close view."""
from sets.garden import *
from atelier.cobnut import Listener
from types import SimpleNamespace
from math import exp
def interpolate(f,keys):
 # Avoid the stops produced by a separate ease-in/out on each flight segment.
 # Time-weighted, piecewise cubic Hermite with non-uniform key spacing.
 K=np.asarray(keys,dtype=float)
 u=K[:,0];p=K[:,1:]
 m=np.zeros_like(p);m[1:-1]=(p[2:]-p[:-2])/(u[2:]-u[:-2])[:,None]
 m[0]=(p[1]-p[0])/(u[1]-u[0]);m[-1]=(p[-1]-p[-2])/(u[-1]-u[-2])
 i=np.clip(np.searchsorted(u,f)-1,0,len(u)-2)
 T=u[i+1]-u[i];t=sat((f-u[i])/T)
 return p[i]*(2*t**3-3*t*t+1)+p[i+1]*(3*t*t-2*t**3)+T*(m[i]*t*(1-t)**2-m[i+1]*t*t*(1-t))
def gilding():
 n='Leaf • last honey'
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,'d38723')
 uv=g.node('TexCoord').outputs['UV'];x,y,z=g.xyz(uv)
 # The pointed, pleated blade of the old tree. Offset the ribs on
 # either side. A little insect damage along the last serrations.
 grain=g.noise(uv,133.,2,.65,.159)
 fleck=g.noise(uv,41.,3,.69,.289)
 seed=g.noise(uv,7.,3,.68,.27)
 edge=g.val('ABSOLUTE',g.add(x,-.5))
 fold=g.add(y,g.mul(edge,-.393),g.madd(seed,.062,-.033),g.mul(x,.081))
 side=g.map(edge,.323,.49,0.,1.)
 u=g.val('FRACT',g.mul(fold,8.33));v=g.val('MINIMUM',u,g.add(1.,g.mul(-1.,u)))
 branch=g.val('FRACT',g.add(g.mul(x,35.17),g.mul(v,2.),g.madd(grain,.38,-.154)))
 vein=g.add(g.map(edge,.0,.024,1.,0.),g.mul(g.map(v,.016,.086,.91,.0),g.map(edge,.51,.133,0.,1.)),g.mul(g.map(branch,.033,.15,.274,0.),g.map(v,.23,.421,1.,0.)))
 tint=g.add(g.madd(seed,.424,.026),g.mul(y,.52),g.madd(fleck,.131,-.031),g.mul(side,-.16))
 c=g.ramp(tint,[(0.,'75290c'),(.198,'994009'),(.316,'d5670c'),(.501,'efa022'),(.657,'efc432'),(.826,'ffdd59'),(1.,'f1d57a')])
 mark=g.mul(g.map(fleck,.613,.847,0.,1.),g.madd(side,1.42,.527))
 c=g.mix(c,'733a13',mark)
 c=g.mix(c,'f7d572',g.mul(vein,.773))
 c=g.tint(c,g.madd(grain,.337,.79))
 norm=g.bump(vein,.000307,.662)
 norm=g.bump(grain,.000087,.343,norm)
 sh=g.bsdf(c,g.madd(grain,.214,.358),.0,norm,Sheen_Weight=.134,Sheen_Tint='ffde7e',Specular_IOR_Level=.321)
 sh2=g.node('BsdfTranslucent')
 g.set(sh2,'Color',g.tint(c,(1.96,1.604,.72)))
 if 'copperleaf' in sc().get('Variant','').split('+'):
  # Drop a little saturation in the translucent transmission. Old copper
  # at the edge becomes a dark line on the face that turns to the sun.
  c1=g.tint(c,(.88,.743,.491))
  c1=g.mix(c1,'542408',g.map(edge,.378,.489,.0,.69))
  g.set(sh,'Base Color',c1)
  g.set(sh2,'Color',g.tint(c1,(1.43,1.241,.72)))
  g.result(g.blend(.247,sh,sh2))
 else:g.result(g.blend(.41,sh,sh2))
 return m
def dryleaf(co,root):
 # A central spine, curled edges and a dry, tapering petiole. The airfoil
 # spans about 6 cm. Both its edge profile and underside come into view.
 rt=obj('Passing leaf • pivot',None,co,root)
 L=.067
 def blade(t,u):
  sine=max(.00011,sin(pi*t))
  h=.291*(sine**.694)*(.908+.287*t)
  # actual serrations, not alpha
  a=t*21.83+.81*u
  tear=.083*max(0.,1.-abs(1.-2.*(a%1.)))**2
  h*=1.-tear*abs(u)**4-.208*exp(-((t-.639)/.022)**2)*step(u,.62,.991)
  y=u*h*(1.+.068*sin(23.*t+.831)+.03*u)
  z=.069*sine-.183*t*t+.087*sine*abs(u)**1.39+.047*sin(11.*t-.314)*u-.042*t*u+.0089*cos(t*56.+3.31*u)*u*u*sine
  return V((t-.49,y-.036*t**3,z+.016))*L
 def body(t,u):
  if t>=0:return blade(t,u)
  return L*V((t-.49,.36*t*t,.016+.249*t+.926*t*t))
 n=131;N=22
 pts=[];f=[];uv=[]
 for j,t in enumerate(np.linspace(.001,.999,n)):
  for i,u in enumerate(np.linspace(-1.,1.,N+1)):
   k=j*(N+1)+i
   pts.append(body(t,u));uv.append((u*.5+.5,t))
   if i*j:f.append((k-N-2,k-1,k,k-N-1))
 ob=mesh('Passing leaf • blade',pts,f,gilding(),co,rt,sm=True,uvs=[[uv[k] for k in t] for t in f])
 thicken(ob,.000108)
 v=[];faces=[]
 for j,t in enumerate(np.linspace(-.216,.922,79)):
  r=L*(.00127+.0087*(1.-step(t,-.21,.922))+.00281*step(t,-.174,-.213))
  for i in range(9):
   u=tau*i/9.
   v.append(body(t,0)+V((0.,r*cos(u),.734*r*sin(u))))
   if j:
    q=j*9
    i1=(i+1)%9
    faces.append((q+i-9,q+i1-9,q+i1,q+i))
 faces.extend([tuple(reversed(range(9))),tuple(range(len(v)-9,len(v)))])
 rib=mat('Leaf • cut stem','b47023',.493,.01,Sheen_Weight=.195)
 mesh('Passing leaf • midrib',v,faces,rib,co,rt,sm=True,subd=1)
 return rt
FLIGHT=[
 # frame, three coordinates (mm), feathering, roll about the short axis and pitch
 (0,-364,-238,682,137,-14,-73),
 (10,-263,-203,586,68,-31,-43),
 (17,-146,-187,489,38,24,-19),
 (22,-142,-191,435,-11,36,13),
 (27,-216,-189,376,-68,-9,43),
 (32,-253,-207,349,-114,-33,64),
 (38,-184,-197,286,-138,-7,103),
 (43,-145,-162,241,-185,27,123),
 (48,-158,-161,219,-233,12,153),
 (56,-177,-159,239,-221,-11,171),
 (64,-168,-159,234,-200,-1,177),
 (72,-167,-166,246,-216,6,199),
 (82,-153,-172,284,-238,-3,233),
 (91,-164,-166,302,-223,-17,267),
 (100,-168,-152,304,-216,-11,290),
 (111,-163,-156,311,-223,5,314),
 (123,-159,-159,319,-229,11,333)]
def trajectory(f):
 v=interpolate(f,FLIGHT)
 if 'caught' in sc().get('Variant','').split('+'):
  g=step(f,32.,47.)
  v[:3]+=g*np.array([8.1+4.3*step(f,54.,84.),22.-3.63*step(f,67.,96.),11.-5.1*step(f,48.,81.)])
  v[3]-=g*(4.19+13.14*step(f,51.,90.))
  if 'arrest' in sc().get('Variant','').split('+'):
   # A slow bank, then the yellow lamina catches more wind.
   v[0]-=g*(.0162*1000+.007*1000*step(f,49.,77.))
   v[0]+=23.1*pulse(f,32.,9.)
   v[1]+=3.8*step(f,36.,48.)-7.53*step(f,71.,95.)
   v[3]+=35.6*step(f,76.,99.)-10.34*step(f,97.,116.)
   v[4]+=17.4*step(f,74.,95.)-12.11*step(f,96.,115.)
   v[5]-=33.7*step(f,75.,95.)-21.*step(f,97.,116.)
 if 'skiff' in sc().get('Variant','').split('+'):
  # First pivot about the tip. A stall over the palm arrests that turn,
  # but the blade rocks twice about the vein before it comes to rest.
  r=interpolate(f,[(22,-11,36,13),(27,-68,-9,43),(32,-114,-33,64),
   (38,-162,-42,82),(43,-218,8,114),(48,-247,17,155),(56,-228,-11,171),
   (64,-211,-1,177),(72,-236,6,199),(82,-267,-6,216),
   (93,-244,-20,194),(102,-231,-9,175),(113,-251,10,159),(127,-261,17,165)])
  v[3:] = v[3:] + (r-v[3:])*step(f,22.,28.)
 return V(v[:3])*.001,Euler(tuple(map(rad,v[3:])),'XYZ')
def attention(a,f):
 blink=step(f,4.5,7)*step(f,11.1,8.)+step(f,62.,65.)*step(f,69.,66.)+step(f,100.,108.)
 raisehand,unroll,palm,lift=interpolate(f,[(0,.01,.084,.01,.0),(22,.038,.048,.024,.0),(32,.238,.36,.28,.0),(40,.783,.881,.93,.0),(47,1.,1.,1.,.01),(54,.92,.883,.861,-.07),(65,.94,.85,.872,.08),(76,.995,.974,.921,.83),(87,.973,.967,.939,1.),(111,.946,.89,.857,1.03),(125,.923,.85,.856,1.04)])
 d=sin((f-6)*.089)
 # gaze lands before the head. The leading pinna reacts before the other.
 pitch,roll,turn=interpolate(f,[(0,2.,-3.,7.),(8,2.6,-2.,5.),(19,-13.,3.1,-13.),(26,-19.5,6.1,-25.),(34,-14.3,3.8,-31.2),(41,-2.,.66,-28.7),(50,7.3,-1.2,-28.3),(57,7.1,-1.3,-30.6),(67,4.5,-1.3,-30.),(85,-3.4,2.1,-27.6),(97,-5.6,2.24,-28.8),(111,1.81,2.4,-27.41),(124,1.91,2.,-27.)])
 key0={'Head':(pitch,roll,turn),'Chest':(-.62+.94*d-1.83*lift,2.71*raisehand,-4.81*raisehand)}
 travel={'Chest':(.0011*d-.0021*raisehand,-.0038*raisehand,d*.00143+.0022*lift)}
 for si,S in SIDES:
  ear=interpolate(f-si*2.,[(0,3.1),(12,0.),(22,-11.4),(34,-4.03),(44,1.),(54,7.84),(66,5.1),(84,-6.6),(108,-3.7),(128,-4.2)])[0]
  key0['Pinna.'+S]=(1.06*d,si*(ear+sin(f*.19+si)*.91),si*(-.31*ear+.81*d))
  if si>0:
   key0['Arm.'+S]=(1.2+2.8*raisehand+.63*d,-2.1*raisehand,3.71*raisehand)
   key0['Sleeve.'+S]=(-3.8*raisehand,.44*lift,2.73*raisehand)
   key0['Palm.'+S]=(2.81*raisehand,-.98*d,1.73*unroll)
  else:
   key0['Arm.'+S]=(-1.3-28.32*raisehand-9.83*lift,-2.13*raisehand,7.93*raisehand-2.18*lift)
   key0['Sleeve.'+S]=(-33.41*raisehand-8.81*lift,4.31*raisehand,7.87*raisehand)
   key0['Palm.'+S]=(-28.71*palm-6.33*lift,-19.4*palm,2.36*palm)
   for j in range(3):
    for k in range(3):
     u=unroll-.12*k*pulse(f,45.+k*2.11,7.)
     key0[f'Digit {j}.{k}.'+S]=((-9.68*(j-1)+3.14*k)*u,(2.22-4.21*j-5.72*k)*u,(5.41*j-7.1)*u)
 variant=sc().get('Variant','').split('+')
 if 'caught' in variant:
  # Turn the inside of the wrist up. The index and outside finger open
  # a fraction after the thumb. Allow the gap to breathe at the turn.
  a0=raisehand
  key0['Arm.R']=(-1.3-25.4*a0-9.13*lift,1.87*a0,3.81*a0-2.61*lift)
  key0['Sleeve.R']=(-31.41*a0-7.17*lift,-1.37*a0,1.82*a0)
  key0['Palm.R']=(-26.93*palm-3.33*lift,-38.1*palm,-4.36*palm)
  for j in range(3):
   for k in range(3):
    w=step(f,26.+j*1.85+k*.9,45.+j*1.81+k*.918)
    m=(16.39 if j==0 else -5.171 if j==1 else -13.31)*w
    key0[f'Digit {j}.{k}.R']=(m*(1.0 if k==0 else .217),(-5.+1.57*j)*palm+(3.-4.*k)*w+lift*1.7,(j-1)*4.27*palm)
 if 'lookout' in variant:
  intent=step(f,21.,43.)*step(f,117.,99.)
  key0['Head']=(pitch+4.564*pulse(f,52.,29.),roll,turn-4.47*intent)
  # Leave room around the middle digit so the hand reads in profile.
  key0['Palm.R']=(-32.117*palm-4.58*lift,-53.74*palm,-2.14*palm)
  key0['Digit 0.0.R']=(6.67*palm,13.97*palm,-5.31*palm)
  key0['Digit 1.0.R']=(-3.61*palm,-10.61*palm,.0)
  key0['Digit 2.0.R']=(-16.5*palm,-3.114*palm,6.11*palm)
 if 'reach' in variant:
  # The forearm runs forward inside the shearling as he opens the hand.
  pushed=step(f,27.,42.)*(.874+.28*pulse(f,45.,13.))
  travel['Palm.R']=V((-.00366,-.00508,-.00323))*pushed
 if 'mitten' in variant and f<39.:
  # In the first moment the coat holds the arms at slightly different
  # heights. The far elbow opens in counterweight as the other hand rises.
  for k,r in [('Arm.L',(1.86,12.8,-6.28)),('Sleeve.L',(-7.55,-.41,-5.68)),('Palm.L',(5.11,-7.13,-10.61)),
              ('Arm.R',(-7.84,-11.29,12.76)),('Sleeve.R',(-17.73,3.15,15.26)),('Palm.R',(5.88,19.61,12.97))]:
   u=step(f,38. if k.endswith('.L') else 34.,17. if k.endswith('.L') else 15.)
   weight=u*(.951+.049*cos(f*.171+(.09 if k.endswith('.L') else 2.381)))
   key0[k]=tuple(V(key0[k])+V(r)*weight)
 if 'rustle' in variant and f<39.:
  # His far arm holds the lining in close, and drifts back for balance
  # as his near hand follows the leaf. The muzzle turns a beat later.
  intent=step(f,38.,19.)
  curl=step(f,29.,7.)
  align=step(f,37.,13.)
  w=step(f,6.,28.)*step(f,39.,28.)
  keels={'Chest':(-1.75*align,1.619*intent,4.21*align),'Head':(1.42*align,1.248*curl,-3.151*align),
      'Arm.L':(-.135*intent,14.132*intent,-4.326*intent),
      'Sleeve.L':(-5.61*intent+.91*w,.45*intent,-4.07*align),
      'Palm.L':(4.31*intent,-12.67*intent,-16.52*align),
      'Arm.R':(-3.962*align-.991*w,-12.847*align-1.181*w,11.39*align),
      'Sleeve.R':(-13.43*align-4.72*w,1.452*align,15.98*align),
      'Palm.R':(4.19*curl-1.95*w,9.662*curl,16.48*align)}
  for i in range(3):
   keels['Digit '+str(i)+'.0.L']=(-2.611*align,(6.14-6.33*i)*align,(i-1)*1.5*intent)
   keels['Digit '+str(i)+'.0.R']=(1.523*align,(7.288-5.34*i)*align,(i-1)*3.2*curl)
  for k,r in keels.items():key0[k]=tuple(V(key0.get(k,(0.,0.,0.)))+V(r))
 F=a.solve(key0,travel)
 p=trajectory(f+.9)[0]
 for si,S in SIDES:
  gaze=F['Head'].inverted()@p-a.j0('eye.'+S)
  tx=math.degrees(atan2(gaze.x,-gaze.y))
  el=-math.degrees(atan2(gaze.z,hypot(gaze.x,gaze.y)))
  def bend(x,m):return m*math.tanh(x/m)
  if 'caught' in variant:
   # The reflected light on the wet cornea sits higher than the pupil.
   el+=3.43*step(f,28.,42.)*step(f,91.,70.)
   tx-=3.71*step(f,27.,36.)*step(f,106.,98.)
  lock=step(f,4.,11.)*(step(f,112.,106.) if 'patient' in variant else step(f,108.,98.))
  if 'lookout' in variant:
   # Project the target in the moving eye space. Allow a single saccade on
   # the fastest pass, then converge to within a few degrees of the midrib.
   key0['Gaze.'+S]=(lerp(.78,max(-18.3,min(21.1,el*1.016-.531)),lock),0.,lerp(-1.67*si,max(-23.7,min(23.7,tx+1.936)),lock))
  else:key0['Gaze.'+S]=(lerp(.78,bend(el,21.),lock),0.,lerp(-1.21*si,bend(tx,24.31),lock))
 brow=.134+.596*step(f,8.,17.)*step(f,54.,32.)+.28*step(f,48.,62.)-.116*step(f,91.,110.)
 smile=.092+.143*raisehand+.52*step(f,71.,109.)
 F=a.posechild(f,blink,brow,smile,.34+.32*d,.46*brow*(1.-blink),key0,travel)
 return F
def build(a):
 v=a.variant.split('+')
 h=House()
 if 'alone' not in v:
  practice.box(h,SimpleNamespace(shot='S13',variant=a.variant),v)
  camera(SimpleNamespace(shot='S13'),v)
 else:
  practice.light_dojo(collection('01 / Rim'), 'S13',v)
  g=Batch('Stand in',collection('11 / Light study'))
  g.block((24.,6.,-.101),(8.,8.,.2),h.lime);g.finish()
 co=collection('25   /   Off the path')
 p=V((25.28,5.846,-.00078))
 yaw=46.
 if 'sundial' in v:p.x=23.433;p.y=5.761;yaw=29.5
 if 'sunward' in v:p.x=26.331;p.y=5.712;yaw=67.5
 if 'leaflight' in v:p.x=25.44;p.y=5.729;yaw=18.65
 if 'goldstep' in v:p.x=25.28;p.y=5.72;yaw=53.3
 if 'inflight' in v:p.x=23.5;p.y=5.67;yaw=39.1
 if 'suncoat' in v:p.x=24.451;p.y=5.731;yaw=22.77
 if 'applied' in v:p.x=21.466;p.y=9.204;yaw=42.34
 if 'between' in v:p.x=24.495;p.y=7.328;yaw=21.973
 if 'overwall' in v:p.x=24.525;p.y=8.72;yaw=30.3
 if 'bed' in v:fallen(co,p)
 j=Listener(co=co,p=p,yaw=yaw,lod=0)
 leaf=dryleaf(co,j.root)
 def shift(q):return p+qq(Z,yaw)@V(q)
 target=shift((-.026,-.049,.276))
 if 'letter' in v:
  panel(co,'Light of the arch • white',(26.047,5.128,.948),target,.832,.496,.831,'#ffebce',124,.405)
  panel(co,'Ribbon • sky',(25.013,5.144,.721),target,.19,.327,.472,'#d2e5ff',136,.634)
  panel(co,'Stone gold',(25.537,6.264,.519),target,.42,.359,1.19,'#ffb05e',81,.41)
 if 'opal' in v:
  panel(co,'Half arch • white return',shift((-.527,-.677,.693)),target,.384,.481,1.229,'#ffebc6',96,.666)
  panel(co,'North light • pearl',shift((.526,-.421,.571)),target,.413,.643,1.256,'#aacfff',97,.511)
  panel(co,'Clerestory • white line',shift((-.186,-.578,.561)),target,.164,.071,.241,'#e4f3ff',87,.973)
  panel(co,'Well • copper',shift((.25,.276,.387)),target,.452,.117,.871,'#ffa554',75,.57)
 if 'lace' in v:
  panel(co,'Walnut • bouncing sunlight',shift((-.571,-.505,.641)),target,.41,.493,.759,'#ffdb99',125,.636)
  panel(co,'North building • sky',shift((.546,-.47,.472)),target,.346,.447,.431,'#8bcaff',124,.436)
  panel(co,'Pinlight • window',shift((-.113,-.497,.507)),target,.123,.098,.241,'#fff1dc',77,.693)
  panel(co,'Copper • reflected edge',shift((.39,.35,.491)),target,.312,.617,1.197,'#f6a462',131,.416)
 # Move a little way around the hand, keeping the eyes over the fingers.
 cams=[]
 tracks=[
  (62,8,18,1.172,.829,.252,.259,-.078),
  (58,-14,-4,1.211,.843,.183,.226,-.071),
  (65,22,31,1.27,.994,.123,.199,-.078),
  (52,-28,-12,1.042,.764,.31,.24,-.084),
  (64,-3.,13.,1.117,.854,.161,.216,-.089),
  (72,27.,5.,1.286,.887,.124,.199,-.094),
  (67,14.,-2.,1.271,.937,.235,.221,-.081),
  (62,-6.,16.,1.137,.843,.119,.181,-.083),
  (72,4.35,6.86,1.303,.907,.192,.188,-.094),
  (58,3.19,8.57,1.162,.724,.151,.187,-.088),
  (66,6.4,3.71,1.284,.851,.193,.142,-.103),
  (76,2.,7.84,1.342,.94,.231,.189,-.105),
  (73,6.,3.,1.33,.913,.139,.135,-.091),
  (78,3.13,5.32,1.421,.989,.101,.117,-.102),
  (86,6.51,2.46,1.51,1.064,.094,.113,-.092),
  (68.,6.6,6.4,1.339,.899,.135,.181,-.092),
  (64.,6.,7.8,1.18,.804,.132,.152,-.092),
  (75.,6.1,6.6,1.376,.945,.117,.187,-.096),
  (66.,6.51,4.77,1.246,.872,.126,.153,-.083),
  (68.,6.71,4.33,1.277,.881,.103,.164,-.088),
  (74.,6.8,5.18,1.343,.954,.114,.133,-.089),
  (68.,6.59,6.26,1.278,.911,.112,.156,-.083),
  (65.,6.55,6.46,1.224,.864,.132,.162,-.082)]
 for i,(lens,az0,az1,dis,near,z0,z1,side) in enumerate(tracks):
  o=cam('Gold %02d'%(i+1),p+X,p,lens,co,9.7 if i<4 else [8.31,8.6,7.7,10.66,11.,10.04,8.63,13.42,9.13,9.23,10.37,10.31,11.13,12.36,11.62,11.6,12.01,12.,11.48][i-4],1.09,clip=(.014,22400))
  cams.append(o)
 for f in range(1,sc().frame_end+1):
  u=(f-1)/(sc().frame_end-1)
  w=u*(.452+.548*u*(3.-2.*u))+.12*u*(1.-u)
  pt,R=trajectory(f)
  key(leaf,'location',f,pt);key(leaf,'rotation_euler',f,R)
  F=attention(j,f)
  eye=shift(F['Head']@(j.j0('eye.R')*.67+j.j0('eye.L')*.33))
  fingertip=F['Digit 1.2.R']@j.j1('Digit 1.2.R')
  if f%8==0:print('REACH',f,'finger',tuple(round(1000*x,1) for x in fingertip),'gap',round(1000*(fingertip-pt).length,2),flush=True)
  for i,cam0 in enumerate(cams):
   lens,az0,az1,dis,near,z0,z1,side=tracks[i]
   ang=lerp(az0,az1,w);d=lerp(dis,near,w)
   aim=V((side*(.76+.24*step(f,4.,36.)),-.065,lerp(.218,.261,w)+.021*pulse(f,23,19)))
   C=shift((aim.x+d*sin(rad(ang)),aim.y-d*cos(rad(ang)),lerp(z0,z1,w)))
   T=shift(aim)
   key(cam0,'location',f,C);key(cam0,'rotation_euler',f,look(C,T).to_euler())
   k=.073+.489*step(f,29.,47.)*step(f,85.,50.)+.182*step(f,92.,121.)
   if i>3:k=.066+.274*step(f,27.,48.)*step(f,99.,52.)
   D=(eye.lerp(shift(pt),k)-C).dot((T-C).normalized())
   key(cam0.data.dof,'focus_distance',f,D)
 cut=[k for k in v if k.startswith('leafcam.')]
 sc().camera=cams[int(cut[0].split('.')[1])-1 if cut else 0]
 for o in cams:linear_keys(o);linear_keys(o.data)
 if cut:
  # Keep the tested alternatives, in their own outliner branch.
  studies=collection('25c   /   Alternative cameras',co)
  for o in cams:
   if o==sc().camera:continue
   studies.objects.link(o);co.objects.unlink(o)
  studies.hide_viewport=True
  sc().camera['Take']='Lift • 68 mm  /  f 12'
  for i,t in [(7,'Blink'),(23,'Fall'),(46,'Catch'),(66,'Breath'),(81,'Rise'),(108,'Still')]:
   sc().timeline_markers.new(t,frame=i)
 linear_keys(leaf)
 if 'windrows' in v:
  from atelier.leafcurl import windrows
  windrows(sc(),'S25')

def fallen(co,p):
 """Fine curled leaves near the lens. Transfer position, blade axis, colour,
 and side turned to the light from the wide shot. Retain the swept beds."""
 import bmesh
 S=[];fs=[];uv=[];tone=[]
 for o in list(sc().objects):
  if not o.name.startswith(('Autumn • lee','Swept gold • on')):continue
  m=o.data
  raw=np.empty((len(m.vertices),3),'f');m.vertices.foreach_get('co',raw.ravel())
  colors=np.empty(len(m.vertices),'f');m.attributes['Season'].data.foreach_get('value',colors)
  x=raw.reshape(-1,11,3)
  near=np.where(np.linalg.norm(x.mean(axis=1)[:,:2]-np.array(p)[:2],axis=1)<1.562)[0]
  if not len(near):continue
  for i in near:
   q=x[i];c=colors[i*11]
   mid=q[5];L=np.linalg.norm(q[-1]-q[0])
   a=q[-1]-q[0];a[2]*=.327;a=unit(a);b=np.array([-a[1],a[0],0.])
   r=3.17+.71*i
   t=np.linspace(.00032,.99978,37)[:,None]
   w=np.linspace(-1.,1.,9)[None,:]
   u=t*15.54+.51*w
   f=np.sin(pi*t)
   y=w*.29*f**.699*(.938+.183*t)*(1.-.067*np.abs(w)**3*(.5+.5*np.sin(tau*u)))
   y-=(.018+.021*sin(r))*t*t
   z=(.021+.022*cos(r))*f+.053*f*np.abs(w)**1.584+.021*np.sin(8.21*t+r)*w+.077*(t-.51)**2+.028*t*w*sin(r)
   g=mid+L*((t-.531)[...,None]*a+y[...,None]*b+z[...,None]*np.cross(a,b))
   g[...,2]+=max(-.00064,q[:,2].min()-.0014)-g[...,2].min()
   start=len(S)
   S.extend(g.reshape(-1,3).tolist())
   tone.extend([.063+.77*c]*(9*37))
   for j in range(36):
    for k in range(8):
     a1=start+j*9+k
     fs.append((a1,a1+9,a1+10,a1+1))
     uv.extend([(k/8.,j/36.),(k/8.,(j+1)/36.),((k+1)/8.,(j+1)/36.),((k+1)/8.,j/36.)])
  bm=bmesh.new();bm.from_mesh(m);bm.verts.ensure_lookup_table()
  bmesh.ops.delete(bm,geom=[bm.verts[int(j)*11+k] for j in near for k in range(11)],context='VERTS')
  bm.to_mesh(m);bm.free();m.update()
 if fs:
  o=mesh('Gold dust • over the stones',S,fs,leafmat(),co,sm=True,uvs=uv)
  attr(o,'Season','FLOAT','POINT',tone)
  thicken(o,.00013)
  print('Cupped leaves',len(S)//333,flush=True)
