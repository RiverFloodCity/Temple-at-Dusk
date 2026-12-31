"""Porcelain mask, gold cloisonné and a closed linen cowl.
A new double-walled surface, patterned from 16/04 & 05.
Dimensions checked against the silhouette of Greggory_Fisher's mask (048)."""
from cast.regalia import *
from cast.features import hands
from math import exp
def vest(a):
 H=a.H;S=H/1830.
 hands(a,a.strap)
 from atelier.fittings import boots
 for s,side in SIDES:boots(a,side,s)
 c=a.j0('head');eye=(a.j0('eye.L')-c)/S
 print('MASK • eye mm relative to cap',a.name,list(eye),list(c),flush=True)
 shell=surface('Sentinel • bone china','#e2d8bd',.355,.155,'white_plaster_02',.235,.162,.00017,variation=.128,locked=True,Coat_Weight=.213,Coat_Roughness=.311)
 warm=surface('Sentinel • ochre glaze','#c9b488',.394,.222,'white_plaster_02',.18,.165,.000174,locked=True,Coat_Weight=.23)
 gold=surface('Sentinel • inlaid gold','#c89441',.342,.758,repeat=.197,grain=.21,bump=.000054,variation=.156,locked=True)
 edge=surface('Sentinel • burnished line','#eacd86',.254,.784,repeat=.061,grain=.107,bump=.000041,variation=.14,locked=True)
 shadow=surface('Sentinel • bronze oxides','#66432a',.422,.577,repeat=.121,grain=.211,bump=.000085,locked=True)
 lens=mat('Sentinel • dark filter','#100d11',.317,.326,Specular_IOR_Level=.119)
 felt=fabric('28201b')
 g=a.group('Hush  ·  belted coif')
 with g.xf(c,s=S):
  g.oval((0,-8,14),(82,90,110),felt,38,22)
  g.oval((0,7,-63),(70,78,107),felt,34,20)
  rows=[]
  for k in range(19):
   row=[]
   t=k/18.
   for l in range(48):
    u=tau*l/48.
    r=66+3.5*sin(4*u)+5.*sin(5.2*pi*t+1.25*cos(3*u))+9.*step(t,.49,1.)
    row.append((r*sin(u),11-(r+5.)*cos(u),-134.+t*85.+8.*sin(2*u+.37)))
   rows.append(row)
  g.rows(rows,felt,sm=True)
  # Bias cut collar under the mantle
  g.rows([[((82-8.*t)*sin(u),7.-(87.-9.*t)*cos(u),-157.+58.*t+8.*sin(u*2.)) for u in np.arange(52)*tau/52.] for t in np.linspace(0.,1.,8)],felt,sm=True)
 applied(a,g,'Head')
 mask(a,c+Z*.0037,S,shell,warm,gold,edge,shadow,lens,eye.z-3.7)
 cowl(a,c,S)

def mask(a,c,S,shell,warm,gold,edge,shadow,lens,eye):
 # Formed in one piece to close against the soft coif. Parameter u crosses
 # the temples. v runs chin to crown, with v=0 at the lower lid of the lens.
 deep=a.lod<2
 def lensline(u):
  return eye-8.4+22.7*abs(u)-6.*abs(u)**2
 def rise(u):
  t=(abs(u)-.18)/.48
  return 5.71+5.3*max(0,sin(pi*sat(t)))**.621+2.82*sat(5*t)*sat(9.-t*8.)
 def shape(u,v,d=0):
  x0=abs(u);z=lensline(u)
  if v<0:z=lerp(z,-95.+x0**1.89*49.+1.41*x0,-v)
  elif v<=.10:z+=v*10.*rise(u)
  else:z=lerp(z+rise(u),139.-61.*x0**1.914,(v-.10)/.90)
  w=93.-19.*step(z,44,143)**2-14.*step(z,-2,-93)
  x=w*u*(1.-.278*step(v,-.26,-1.))
  # run one diamond facet into the cheek and one into the long beak
  y=-143.+14.*step(z,46,126)+19.*step(z,-34,-107)
  y+=(89.-12.*step(v,.441,1.))*(.231*x0+.521*x0**1.823+.248*x0**6.5)
  y+=7.98*step(v,-.22,-1.)*x0
  y+=5.17*step(x0,.12,.442)*step(x0,.86,.416)*step(v,-.87,-.59)*step(v,.21,-.32)
  y-=7.28*step(x0,.15,.0)*step(v,.923,.162)*step(v,-1.,-.71)
  y+=2.72*step(v,.362,.06)*step(v,-.17,.026)*step(x0,.09,.39)
  return V((x,y-d,z))
 nu=50 if deep else 25
 lu=np.arange(-nu,nu+1)/nu
 lv=np.r_[np.linspace(-1.,0.,37 if deep else 15),.1,np.linspace(.137,1.,27 if deep else 13)]
 N=len(lu);M0=len(lv)
 near=[];back=[]
 for v in lv:
  for u in lu:
   q=shape(u,v)
   near.append(q);back.append(q+V((0.,4.26,0.)))
 g=a.group('Orison  ·  pierced porcelain',.000525)
 with g.xf(c,s=S):
  i=g.vid(near+back);h=len(near);rim={}
  for j in range(M0-1):
   for k in range(N-1):
    p=i+j*N+k
    u=abs(lu[k]+.5/nu)
    if lv[j]==0. and .182<u<.656:continue
    poly=(p,p+1,p+N+1,p+N)
    g.face(poly,shell,True)
    g.face(tuple(n+h for n in reversed(poly)),warm,True)
    for x,y in zip(poly,poly[1:]+poly[:1]):
     if (y,x) in rim:del rim[y,x]
     else:rim[x,y]=j
  for l,r in rim:g.face((r,l,l+h,r+h),gold,False)
 applied(a,g,'Head')
 g=a.group('Orison  ·  shutter')
 with g.xf(c,s=S):
  for s in [-1,1]:
   g.rows([[shape(s*t,v,-10) for t in np.linspace(.112,.735,27)] for v in (-.078,0.,.1,.165)],lens,wrap=False,sm=True,rev=s<0)
   if deep:
    for t in np.linspace(.176,.661,63):
     g.rope([shape(s*t,v,-9.4) for v in (-.036,.0,.1,.125)],.132,shadow,4)
 applied(a,g,'Head')
 # Raised inlay. Separate dark seats, chamfer and gold face at the crease.
 g=a.group('Orison  ·  cloisonné')
 with g.xf(c,s=S):
  def strand(path,r,m,d=.954,loop=False):
   g.rope([shape(x,y,d) for x,y in path],r,m,7 if deep else 5,loop=loop)
  def foil(s,pairs,m,d=1.36,fade=True):
   lines=[[(s*x,v) for x,v in r] for r in zip(*pairs)]
   L,R=[spline(line,7 if deep else 4) for line in lines]
   ribbon=[]
   for i,(l,r) in enumerate(zip(L,R)):
    line=[]
    for u in np.linspace(0,1,8 if deep else 4):
     x,v=l.lerp(r,u)
     e=sin(pi*u)*(.71 if not fade else 1.115*sin(pi*i/(len(L)-1)))
     line.append(shape(x,v,d+e))
    ribbon.append(line)
   g.rows(ribbon,m,wrap=False,sm=True,rev=s<0)
   for line in (L,R):
    strand(line,1.13,shadow,.594)
    if deep:strand(line,.464,edge,d+.008)
   return L,R
  strand([(u,-1.) for u in lu],1.55,gold,1.067)
  strand([(u,1.) for u in lu],1.46,shadow,.89)
  for s in [-1,1]:
   # edge of eye recess follows the actual polygon boundary
   span=[u for u in lu if .175<u<.667]
   eyelid=[(s*t,0.) for t in span]+[(s*t,.1) for t in span[::-1]]
   strand(eyelid,1.264,shadow,.53,True)
   if deep:strand(eyelid,.568,edge,1.55,True)
   strand([(s,v) for v in lv],1.12,gold,.55)
   # temple flange and chased feather
   foil(s,[((.252,-.913),(.263,-.888)),((.328,-.616),(.443,-.531)),((.433,-.305),(.578,-.352)),((.574,-.212),(.664,-.221)),((.968,.123),(.965,.083))],gold)
   if deep:
    strand(spline([(s*u,v) for u,v in [(.31,-.545),(.408,-.237),(.541,-.146),(.742,-.029),(.959,.105)]],9),.866,shadow,.62)
    for k in range(6):
     v=.029*k
     strand([(s*(.576+.022*k+u*.048),-.453+v+.173*u) for u in [0.,.32,.65,1.]],1.135,shadow,.694)
     strand([(s*(.592+.022*k+u*.048),-.449+v+.163*u) for u in [0.,.32,.65,1.]],.524,edge,.43)
   foil(s,[((.054,.153),(.079,.154)),((.134,.264),(.203,.278)),((.206,.451),(.278,.402)),((.318,.556),(.33,.569))],gold)
   strand(spline([(s*u,v) for u,v in [(.091,.483),(.239,.663),(.312,.733),(.433,.77),(.672,.87),(.791,.969)]],7),1.359,shadow,.685)
   if deep:
    strand(spline([(s*u,v) for u,v in [(.119,.524),(.237,.689),(.318,.758),(.429,.79),(.667,.902),(.776,.982)]],6),.738,edge,.68)
    strand(spline([(s*u,v) for u,v in [(.002,-.899),(.143,-.943),(.231,-.818),(.246,-.635),(.322,-.513)]],9),.869,shadow,.465)
   with g.xf((s*91.,-36.,15.),(0,s*pi*.5,0)):
    g.cyl((0.,0.,0.),37.,23.5,shadow,34)
    g.lathe((0.,0.,0.),[(32.,7.),(38.,10.),(38.,16.),(34.,18.),(28.,19.),(27.,20.)],[gold,warm,gold,edge,gold],48)
    g.cyl((0.,0.,18.9),25.,2.6,warm,42)
    g.cyl((0.,0.,20.),14.,2.4,gold,32)
    if deep:
     for k in range(9):g.cyl(polar(k*tau/9.,21.,20.5),2.13,1.,shadow,8)
  foil(1,[((-.009,-.933),(.009,-.933)),((-.027,-.628),(.027,-.628)),((-.031,-.063),(.031,-.063)),((-.047,.131),(.047,.131)),((-.112,.378),(.112,.378)),((-.067,.718),(.067,.718)),((-.196,.974),(.196,.974))],gold,1.98)
  strand([(0,v) for v in lv],.775,edge,2.74)
 applied(a,g,'Head')

def cowl(a,c,S):
 # Continuous arch from the front turnback to a closed fall behind the head.
 hood=fabric('d4c7ac');facing=fabric('978468','jacquard')
 n=98 if a.lod<2 else 52
 vlist=[0,.003,.008,.019,.026,.029,.034,.043,.058]+list(np.linspace(.08,1,47 if a.lod<2 else 23))
 rows=[];wts=[]
 for v in vlist:
  r=[]
  for t in np.linspace(-1.,1.,n+1):
   h=abs(t);side=step(h,.34,.81)
   j=2.184*t
   angle=max(.0,(v-.497)/.503)*1.74
   w=(121.+17.*v+37.*side*h**2)
   fold=(3.1*sin(j*7.+v*2.2)+2.37*cos(j*13.-v*5.2)+1.7*cos(j*23.+v*1.2))*(.51+side*.77+.461*v)
   w+=fold+(8*sin(17*h+2.*v)+14*cos(4.*v+7.*t))*side
   # Raise the central arch. A few clustered compression folds near the shoulders.
   x=sin(j)*w+step(h,.81,1.)*36.*t+step(v,.63,.932)*step(h,.62,1.)*24.*t
   z=21.+(144.+fold)*cos(j)-132.*step(h,.49,1.)-10.*v
   z-=15.*exp(-((h-.536)/.163)**2)*sin(v*9.+t*6.)*side
   if v<=.497:
    y=lerp(-166.+47.*sin(j)**2-18.*side,0.,v/.497)
    z+=9.*sin(v*6.)
   else:
    y=(154.+fold-9.*side)*sin(angle)+13.*sin(angle*1.79)
    z-=step(v,.516,1.)*(334.-184.*step(h,.0,.848))
    y-=step(h,.49,1.)*35.*v
    z+=10.*cos(3.1*j+v*21.)*step(v,.625,.961)
   y+=step(v,.06,.0)*5.*cos(5*j-1.2)+h*step(v,.48,.904)*4.*sin(8*j+2.*v)
   r.append(c+V((x,y,z))*S)
   p=.26*step(v,.27,.92)+.563*step(h,.641,.974)+.34*step(v,.82,1.)
   wts.append(linear_combo('Head','Chest',min(.884,p)))
  rows.append(r)
 def choose(i,j):
  if i in (1,5,7):return 1
  if 2<=i<=4:return 2
  if i==6:return 3
  return 0
 surfaceloft(a,'Veil  ·  hood and turnback',rows,[hood,a.band,facing,a.trim],weights=wts,subd=1,thick=.0052,sections=choose)

def double(a):
 """Spined guard hilt, with separate dark channels and twin machined shrouds.
 Emitter and knurl meshes by CaseStudyno8 (CC-BY-NC-4.0), aligned in prep/emitters.py."""
 from cast.props import attach
 g=a.group('Vigil • paired emitters',.00027)
 rr=a.H*9.2
 grip=surface('Sentinel • buffalo hide','#3b2c25',.423,.059,'brown_leather',.1,.49,.00031)
 black=surface('Sentinel • magnetite','#34323a',.332,.664,repeat=.108,grain=.184,bump=.000053)
 gold=surface('Sentinel • waxed bronze','#bb904a',.327,.761,repeat=.038,grain=.197,bump=.000032)
 pale=surface('Sentinel • key','#c3bba4',.376,.559,repeat=.032,grain=.143,bump=.000037)
 lamp=emit('Sentinel • ready','#ffcf78',1.87)
 def shroud(j,mm,col):
  name='Pike   /   '+str(j)
  data=db.meshes.get(name)
  if data is None:
   src=np.load(AS/('cast/Emitters/%03d.npz'%j))
   v=(src['v']*.001).tolist()
   o=mesh(name,v,src['f'].tolist(),col,co=a.co,sm=True,idx=src['m'].tolist())
   data=o.data
   data.set_sharp_from_angle(angle=rad(34.))
   data['Credit']='Brad Harris • CaseStudyno8 • thing:1757286 • CC-BY-NC-4.0'
   data['Adaptation']='Centred and aligned, sharp edges, channels, new PBR finishes'
  else:o=obj(name,data,a.co)
  attach(a,o)
  o.matrix_basis=mm
  o.name=a.name+' • '+name
 with g.xf((0.,0.,-.066),s=.001):
  g.cyl((0,0,0),rr,446,grip,56)
  for z in np.arange(-206.,202.,9.6):
   g.hoop((0,0,z),rr+.037,.686,black if abs(z)>126. else grip,32,6)
  for s in [-1,1]:
   with g.xf(r=(pi*(s<0),0.,.323*s)):
    for z,w,r,d in [(166,3.1,1.3,black),(171,2.,1.6,gold),(175,3.1,1.3,black),(191,24,1.32,pale),(204,2.1,1.94,gold),(209,5.4,1.4,black),(218,9.6,3.,gold),(223,2.,3.3,pale),(224,1.7,2.,black)]:
     g.band((0,0,z),rr-1.1,rr+r,w,d,38)
    for k in range(12):
     with g.xf(r=k*tau/12):
      g.rounded((0.,rr+1.413,191.),(3.14,1.6,18.32),1.51,black,'XZ',4)
    g.band((0.,0.,380.),9.1,13.6,2.1,black,36)
    g.hoop((0.,0.,381.),10.32,.67,gold,40,6)
    g.cyl((0.,0.,378.),9.18,1.,black,42)
   # float in actor space, sharing the meshes between the two guards
   base=M.Translation((0.,0.,-.066))@basis((0,0,0),(pi*(s<0),0.,.323*s))
   shroud(54 if s<0 else 57,base@M.Translation((0.,0.,.224)),[pale,gold,black])
   shroud(53 if s<0 else 56,base@M.Translation((0.,0.,.223 if s<0 else .225)),[black])
   shroud(55,base@basis((0.,-.0171,.262),(pi*.5,0.,0.)),[gold])
   with g.xf(r=(pi*(s<0),0.,.323*s)):
    with g.xf((0,-23.5,262.),(pi/2,0.,0.)):
     g.cyl((0.,0.,.58),4.313,2.,black,26)
     g.cyl((0.,0.,1.706),2.6,.53,lamp,26)
    for j in [303,308]:
     g.hoop((0,0,j),18.37,.76,gold,54,7)
 attach(a,g.finish())
