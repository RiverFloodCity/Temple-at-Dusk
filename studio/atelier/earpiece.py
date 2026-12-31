"""Deck crew protective equipment in millimetres at eye level."""
from atelier.cutter import *
from atelier.helmet import ceramic
def mount(a,g,role):
 o=applied(a,g,'Head')
 if o:
  o['Detachable']=role
  o['Assembly']='Headset'
 return o
def protect(a):
 eye=a.j0('eye.L');pos=V((0,-.043,eye.z))
 # Clearances sampled with the hair at rest, from ear to ear.
 shell,alloy,gun=[ceramic(i) for i in [0,1,2]]
 lid=surface('Flight • white enamel','#d9dcda',.281,.193,repeat=.22,grain=.276,bump=.000039,locked=True,Coat_Weight=.214)
 rim=surface('Flight • rolled edge','#8399a9',.274,.669,repeat=.089,bump=.000048,locked=True)
 seal=surface('Flight • ear cup foam','#201c1c',.546,.036,'brown_leather',.135,.397,.00032,locked=True)
 trim=surface('Flight • vulcanised liner','#282733',.523,.056,'brown_leather',.149,.397,.00027,locked=True)
 brass=surface('Flight • spring brass','#ab7648',.363,.724,repeat=.039,bump=.000027,locked=True)
 amber=mat('Flight • amber enamel','#dd8237',.257,.36,Coat_Weight=.47)
 edge=a.silver
 def cel(t,q,h=0):
  # A low flared brim; flatter sides than the children's training domes.
  d=max(-.228,q*1.564)
  x,y=sin(t),-cos(t)
  front=max(0.,-y)
  f=cos(d)
  w=113+(.94*step(q,.321,.014))**2*11
  r=136+15.*step(q,.277,.01)+9.3*front**3
  drop=(.41-31*y+4*cos(2*t)+2.*front**3)
  z=drop*f**1.82+(151+h)*sin(d)
  return V(((w+h)*f*x*(1.+.078*y*y),(r+h)*f*y,z))
 g=a.group('Protection • crown')
 with g.xf(pos,0,.001):
  def ring(q,h):
   return [cel(t,q,h) for t in np.linspace(0.,tau,128,endpoint=False)]
  profile=[(1.,-12,seal),(.89,-12,seal),(.74,-12,seal),(.61,-11,seal),(.45,-11,seal),(.34,-11,seal),(.191,-11,seal),(.124,-12,seal),(.09,-12,trim),(.062,-12,trim),(.024,-12,trim),(.008,-11,gun),(.003,-9,gun),(.001,-4,rim),(.0,-1,rim),(.001,1,alloy),(.008,2,rim),(.019,2,rim),(.028,1,rim),(.032,.3,shell),(.035,-.5,gun),(.04,-.5,gun),(.043,.12,lid),(.049,0,lid),(.061,0,lid),(.065,-.47,shell),(.071,-.42,shell),(.079,.31,lid)]
  profile+=[(q,.217,lid) for q in np.linspace(.086,1.,58)]
  g.rows([ring(q,h) for q,h,_ in profile],[m for q,h,m in profile[:-1]],cap=True,sm=True)
  g.rope(ring(.031,1.02),.6,edge,7,loop=True)
  for s in (-1,1):
   for theta in [.827,1.099,1.896,2.182,2.821]:
    t=s*theta
    with g.xf(cel(t,.103),(.21,.0,t)):
     g.oval((0.,0.,0.),(2.11,1.28,2.11),rim,15,8)
     g.block((0.,-1.19,0.),(2.39,.21,.46),gun)
   # Controls and hidden threaded sockets that hold the muff to the liner
   for u in (1.215,1.844):
    p=cel(s*u,.071,-19.)
    g.rod(p,p+V((-s*12,0,-32)),4.86,gun,20)
    g.oval(p,(8.41,9.0,6.78),gun,18,8)
   for block in [1.48,2.278]:
    for i in range(4):
     t=s*(block+.041*i)
     line=[cel(t,q,.327) for q in np.linspace(.118,.202,17)]
     g.rope(line,1.013,alloy,8)
     g.rope([u+X*.463*s for u in line],.522,gun,7)
   line=[cel(s*(2.443+.081*q),q,.17) for q in np.linspace(.04,.72,64)]
   g.rope(line,.682,shell,8)
  # Embossed rear bracket and a coloured centre mark on the leading edge.
  for z,ma in [(.092,alloy),(.133,amber)]:
   g.rope([cel(t,z,.357) for t in np.linspace(-.115,.115,26)],1.42,ma,7)
 mount(a,g,'Dome')
 g=a.group('Communicator • headset',.000371)
 with g.xf(pos,0,.001):
  for s in (-1,1):
   with g.xf((91*s,-1,-9),(0.,s*pi/2,0.)):
    g.oval((0.,0.,-2.),(41,33,19),seal,48,22)
    g.hoop((0.,0.,1.),29.5,5.64,trim,46,12)
    g.lathe((0,0,0),[(31.,4.),(31.,8.),(32.4,9.2),(32.4,10.6),(30.1,11.5),(29.27,17.4),(27.9,19.4),(26.8,20.1),(26.8,21.5),(25,21.7),(23,22.1),(18.,22.3),(16,24.1),(13.6,24.1),(11.7,23.8)], [trim,gun,alloy,gun,shell,shell,alloy,gun,lid,shell,lid,alloy,shell,gun],54)
    g.cyl((0.,0.,23.4),11.,2.15,trim)
    for i in range(-3,4):
     g.block((0.,i*2.54,24.63),(16.71*sqrt(1-(i/4)**2),1.27,1.14),alloy)
    for i in range(6):
     t=tau*i/6.
     g.cyl((cos(t)*20.5,sin(t)*20.5,22.46),1.34,1.42,gun,16)
    if s<0:
     g.cyl((8.,-21.,25.),7.7,11,gun,21)
     g.cyl((8.,-21.,30.3),6.5,1.68,brass,22)
     g.cyl((8.,-21.,31.),5.31,2.1,trim,24)
     g.cyl((8.,-21.,32.),3.73,1.3,edge,24)
  # Folded flexible carbon microphone with an amber gain control
  pts=[(-121,-21,-1),(-121.8,-43,-16),(-116,-66,-42),(-95,-81,-54),(-73,-93,-61),(-42,-114,-69)]
  for _ in range(3):pts=[pts[0]]+[V(p).lerp(V(q),f) for p,q in zip(pts,pts[1:]) for f in (.28,.72)]+[pts[-1]]
  g.rope(pts,2.41,gun,9)
  g.rope(pts[:14],3.611,trim,10)
  with g.xf((-38,-116,-69),(.19,.26,-.298)):
   g.oval((0,0,0),(12.7,6.23,6.43),seal,24,10)
   g.cyl((0,-5.,2.45),1.37,2.7,amber,13)
 mount(a,g,'Radio')


 g=a.group('Straps • chin support',.00031)
 with g.xf(pos,0,.001):
  for s in (-1.,1.):
   path=[(96,-16,-24),(85,-29,-40),(71,-50,-62),(58,-72,-83),(49,-88,-91),(36,-103,-98),(25,-112,-101)]
   for _ in range(3):path=[V(path[0])]+[V(p).lerp(V(q),h) for p,q in zip(path,path[1:]) for h in (.25,.75)]+[V(path[-1])]
   rows=[]
   for i,p in enumerate(path):
    tang=(path[min(len(path)-1,i+1)]-path[max(0,i-1)]).normalized()
    normal=V((.6+.42*step(i,0,40),-.495,-.397))
    across=normal.cross(tang).normalized()
    out=tang.cross(across).normalized()
    row=[]
    for w,h in [(-8,-1.21),(-8.7,0.),(-8,1.23),(-6.64,1.5),(-6.1,2.1),(-5.4,1.72),(-4.8,1.46),(4.8,1.46),(5.4,1.72),(6.1,2.1),(6.64,1.5),(8,1.23),(8.7,0.),(8,-1.21)]:
     pt=p+across*w+out*h
     pt.x*=s;row.append(pt)
    rows.append(row)
   g.rows(rows,trim,sm=True,rev=s>0,cap=True)
   for j in [4,9]:
    g.rope([r[j] for r in rows],.423,alloy,6)
   with g.xf((s*69.77,-50.72,-64.19),(-.746,s*.342,-s*.513)):
    g.rounded((0.,0.,0.),(6.8,18.4,22),2.16,gun,'YZ')
    g.rounded((s*3.39,0.,0.),(2.61,15.61,17.2),2.,alloy,'YZ')
    g.oval((s*4.67,0,0),(1.46,3.7,3.7),gun,21,8)
  rows=[]
  for h in np.linspace(-1.0,1.,22):
   row=[]
   for u in np.linspace(-1.,1.,32):
    x=u*(34-4*h*h)
    y=-111.9-5.32*h+9.24*h*h+9.62*u*u
    z=-99.87+h*(13.87-2.*u*u)+3.92*u*u
    row.append(V((x,y,z)))
   rows.append(row)
  g.rows(rows,seal,sm=True,wrap=False)
  border=rows[0]+[r[-1] for r in rows[1:-1]]+rows[-1][::-1]+[r[0] for r in rows[-2:0:-1]]
  g.rope(border,2.441,trim,8,loop=True)
  for j in [4,17]:g.rope(rows[j],.678,gun,7)
  for s in (-1.,1.):
   g.oval((23.6*s,-107.,-98.),(3.75,2.46,3.75),alloy,17,9)
   g.oval((23.6*s,-109.,-98.),(1.73,1.36,1.73),edge,13,7)
 mount(a,g,'Harness')


def twill():
 name='Coveralls • unbleached cotton drill'
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,'cec3b1',.573)
 c=g.node('Attribute',attribute_name='cut').outputs['Vector']
 x,y,z=g.xyz(c)
 weave=g.tex(findmap('rough_linen','disp'),g.vec('MULTIPLY',c,(2.16,2.16,2.16)),'Non-Color',box=True)
 grain=g.noise(c,982.,2.1,.59,.11)
 rough=g.noise(c,293.,4.,.663)
 field=g.noise(c,13.,5.,.67,.346)
 # Accumulate a low-opacity grey rub around working areas. Cut coordinates
 # are rest positions, so the wear is consistent under a bent knee or elbow.
 def gate(q,u,v,w):return g.mul(g.map(q,u-w,u,.0,1.),g.map(q,v+w,v,.0,1.))
 arm=g.map(g.val('ABSOLUTE',x),.27,.372,.0,1.)
 knee=g.mul(gate(z,.42,.54,.114),g.map(y,.049,-.121,0.,1.))
 crease=g.mul(g.map(g.node('NewGeometry').outputs['Pointiness'],.507,.462,0.,1.),.319)
 stains=g.map(g.add(g.mul(.614,field),g.mul(.298,rough),g.mul(.183,grain)),.566,.79,0.,.615)
 hit=g.add(g.mul(arm,.762),g.mul(knee,.97),crease,.133)
 base=g.mix('cec2ad','59483b',g.mul(hit,stains))
 cotton=g.tint(base,g.mul(g.madd(grain,.253,.84),g.madd(weave,.87,.594),g.madd(field,.175,.921)))
 legs=g.madd(rough,.206,.441)
 n=g.bump(weave,.000544,.613)
 n=g.bump(grain,.00022,.432,n)
 g.result(g.bsdf(cotton,legs,.013,n,Sheen_Weight=.23,Sheen_Tint='dfd7c7',Sheen_Roughness=.71,Specular_IOR_Level=.21))
 return m
def toolbelt(a,point):
 g=a.group('Diagnostics • belt holster',.00052)
 steel=surface('Flight • steel tool','#858996',.269,.771,repeat=.144,bump=.000046,locked=True)
 old=surface('Flight • grease','#392f2b',.471,.074,'brown_leather',.126,.31,.00036,locked=True)
 rubber=surface('Flight • grey rubber','#323840',.467,.057,repeat=.113,bump=.000071,locked=True)
 brass=surface('Flight • spring brass','#ab7648',.363,.724,repeat=.039,bump=.000027,locked=True)
 yellow=mat('Flight • caution yellow','#c38b3e',.353,.233)
 light=mat('Flight • equipment','#5dcbd7',.183,.21,Coat_Weight=.451)
 # Tool holster, drive, adjustable locking collar and ceramic test stub
 with g.xf(point(-.884,-.005,.00233),-.897):
  g.rounded((0.,-.004,-.018),(.096,.011,.079),.01,rubber,'XZ')
  g.rounded((0.,-.018,-.027),(.084,.032,.111),.012,old,'XZ')
  g.rounded((0.,-.035,-.045),(.088,.016,.076),.008,old,'XZ')
  arc=rounded(.078,.067,.006,7)
  for i,(p,q) in enumerate(zip(arc,arc[1:]+[arc[0]])):
   d=V(q)-V(p)
   N=max(1,round(d.length/.004))
   for j in range(N):
    if N==1 and i%2:continue
    a0=V(p)+d*(j/N)
    b0=V(p)+d*((j+.63)/N)
    g.rod((a0[0],-.0433,a0[1]-.045),(b0[0],-.0433,b0[1]-.045),.000433,brass,5)
  for s in (-1,1):
   with g.xf((s*.021,-.036,-.003),(.0,s*.061,0.)):
    g.lathe((0,0,0),[(.013,-.029),(.014,-.008),(.014,.014),(.015,.015),(.015,.018),(.012,.019),(.012,.024),(.013,.025),(.013,.036),(.01,.038),(.009,.054),(.008,.056)],[steel,rubber,rubber,brass,steel,steel,rubber,rubber,steel,steel,brass],24)
    for i in range(4):g.hoop((0.,0.,.0264+i*.00241),.01296,.000771,steel,27,6)
    g.cyl((0.,0.,.056),.00547,.00174,light if s==1 else rubber,16)
   g.oval((s*.031,-.0437,-.071),.00312,steel,21,11)
  g.rounded((0.,-.048,-.016),(.091,.01,.023),.0041,a.strap,'XZ')
  for s in (-1.,1.):
   g.oval((s*.026,-.053,-.016),.00338,brass,18,7)
 with g.xf(point(.908,-.003,.00216),.84):
  g.rounded((0.,-.009,-.004),(.112,.02,.076),.007,old,'XZ')
  g.rounded((0.,-.021,-.011),(.101,.031,.082),.007,rubber,'XZ')
  g.rounded((0.,-.0374,-.011),(.09,.009,.071),.006,a.strap,'XZ')
  g.rounded((.0,-.0435,-.021),(.073,.007,.031),.005,steel,'XZ')
  g.rounded((.0,-.047,-.021),(.065,.004,.026),.003,rubber,'XZ')
  for i in range(4):
   g.rounded((-.023+i*.015,-.049,-.019),(.012,.002,.016),.0018,[old,steel,light,brass][i],'XZ')
  for i in range(12):
   g.rod((-.032+i*.006,-.042,.0),(-.031+i*.006,-.042,.0136),.00172,steel,7)
  for i in [-1,1]:
   g.cyl((i*.033,-.016,.035),.01,.015,rubber,19)
   g.cyl((i*.033,-.016,.041),.008,.005,yellow if i==1 else a.strap,19)
 applied(a,g,'Base')


def signal(a,q,k):
 # The right hand gives one small slow-down sign to the receiving bay.
 from cast.motion import patch,cue
 R=q['arms']['R']
 w=cue(k,[(0.,R),(.38,dict(at=a.H*V((-.198,-.197,.627)),fingers=(-.09,-.953,-.147),thumb=(.62,-.27,.711),pole=(-.749,.729,-.795),curl=(.113,.109,.116,.145,.22))),(.79,dict(at=a.H*V((-.218,-.215,.766)),fingers=(-.116,-.234,.97),thumb=(.762,-.293,-.006),pole=(-.346,.196,-1.226),curl=(.148,.072,.107,.123,.185))), (1.,dict(at=a.H*V((-.204,-.221,.759)),fingers=(.041,-.252,.936),thumb=(.792,-.206,.08),pole=(-.29,.113,-1.3),curl=(.126,.073,.08,.114,.163)))])
 w.update(fan=(9.1,1.81,-2.31,-8.315))
 q['arms']={**q['arms'],'R':w}
 q['head']=(-1.-4.16*k,1.24*k,-16.21*k)
 q['chest']=(-.9*k,.61*k,7.74*k)
 q['gaze']=(-2.*k,-4.86*k)

