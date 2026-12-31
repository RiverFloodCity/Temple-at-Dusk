"""Boot straps, hand-polished toggles, field belt and suspension hardware."""
from atelier.cutter import *
def hanger(a,B,n=0,side=1):
 H=a.H
 g=a.group('Suspension • hangers and keeper',.000383)
 nb=a.edition
 t=(.621 if nb in (2,3,7,11,18,19,21) and 'repose' in sc().get('Variant','').split('+') else .772)*side
 if nb in (14,15) and 'gird' in sc().get('Variant','').split('+'):t=(.585 if 'ferrulefit' in sc().get('Variant','').split('+') else .701)*side
 R=.115*B.b;D=.096*B.b
 z=B.mid+.004*sin(t-.3)-.003*cos(t*2)
 base=V((R*sin(t),-.013-D*cos(t),z))*H
 old=surface('Fastening • yellow brass','#bd8b4b',.298,.73,'grey_plaster_02',.367,.16,.000041,variation=.163)
 silver=surface('Fastening • pewter','#999491',.279,.769,'grey_plaster_02',.165,.13,.000067,variation=.171)
 with g.xf(base,t,H):
  g.rounded((0,-.0063,.001),(.026,.009,.035),.00236,a.strap,'XZ')
  g.rounded((0,-.011,.001),(.018,.0043,.03),.0013,a.black,'XZ')
  g.rounded((0,-.015,.001),(.0124,.0073,.022),.0036,silver,'XZ')
  g.rod((0,-.0168,-.002),(0,-.024,-.002),.00411,old,22)
  g.rod((-.008,-.022,-.002),(.008,-.022,-.002),.00141,silver,20)
  for s in (-1,1):
   g.rod((s*.008,-.022,-.002),(s*.008,-.022,-.013),.00138,silver,16)
   g.rod((s*.008,-.022,-.013),(0,-.022,-.0173),.00138,silver,16)
   g.rod((s*.009,-.018,.011),(s*.009,-.009,.011),.0018,old,20)
   g.hoop((s*.009,-.014,.011),.00239,.00051,silver,18,6)
  g.rounded((0,-.022,-.015),(.008,.004,.007),.00223,a.strap,'XZ')
 applied(a,g,'Base')
 p=base+rot(t)@V((0,-.022,-.0173))*H
 slope=-.021 if nb==14 else -.036
 U=qq(Z,11*side)@qq(Y,3.842*side)@qq(X,156.64 if nb==14 else 159.2)
 g=a.group('Weapon • hanging hilt',.000291)
 with g.xf(p,U):
  if nb in (2,14):
   # A narrow copper neck under the guard.
   profile=[(.001,.006),(.007,.008),(.011,.016),(.014,.0185),(.035,.0185),(.04,.016),(.047,.0143),(.105,.0143),(.108,.017),(.141,.017),(.144,.014),(.184,.014),(.19,.013),(.198,.0088),(.212,.0088),(.218,.011),(.224,.011),(.229,.021),(.235,.022),(.249,.022),(.254,.018)]
   steel=[silver,silver,a.black,silver,silver,a.black,a.black,old,silver,silver,a.black,old,old,old,silver,old,silver,old,silver,silver]
   g.lathe((0,0,0),[(r,h) for h,r in profile],steel,36)
   for i in range(10):
    with g.xf(r=tau*i/10):
     g.rounded((0,.018,.024),(.006,.005,.016),.002,silver,'XZ')
   for i in range(7):
    z=.052+i*.008
    g.band((0,0,z),.013,.0163,.0048,silver if not i else a.black,40)
    g.hoop((0,0,z-.002),.0163,.000528,old if not i else silver,35,6)
   for i in range(4):g.band((0,0,.149+i*.009),.013,.0164,.00371,a.black,42)
   g.hoop((0,0,.238),.022,.001,a.black,46,7)
   z=.125
  elif nb in (3,15):
   z=.126
   g.lathe((0,0,0),[(.006,.003),(.009,.008),(.016,.013),(.018,.025),(.018,.094),(.016,.101),(.016,.124),(.021,.127),(.021,.142),(.018,.147),(.017,.219),(.013,.222),(.012,.236)], [silver,a.black,silver,silver,a.black,silver,a.black,silver,silver,silver,a.black,a.black],40)
   for i in range(7):
    with g.xf(r=tau*i/7):
     g.rounded((0,.019,.063),(.008,.0052,.082),.0026,a.black,'XZ')
   for p0 in (.112,.194,.202):g.hoop((0,0,p0),.0169,.00134,a.black,40,8)
   with g.xf((0,0,.213),(0,.217,0)):
    g.band((0,0,.016),.015,.021,.044,a.black,46)
    g.band((0,0,.038),.016,.0218,.00386,silver,48)
   with g.xf((0,0,.186),r=(pi/2,0,1.)):
    g.cyl((0,0,.0189),.008,.009,silver,28)
    g.cyl((0,0,.0236),.006,.001,old,26)
  elif nb in (11,5,24):
   # Fluted gold and silver on the senior speaker. The tutors' field
   # hilts use the same turned core with individual collars and grips.
   precious=nb==11
   crown=old if precious else a.black if nb==24 else silver
   under=silver if precious or nb==24 else a.black
   ls=[(.005,.002),(.009,.007),(.014,.009),(.018,.011),(.018,.015),(.019,.021),(.019,.025),(.016,.032),(.017,.039),(.017,.095),(.016,.102),(.017,.107),(.017,.148),(.018,.156),(.018,.197),(.016,.205),(.014,.211),(.015,.219),(.017,.223),(.021,.232),(.021,.251),(.019,.253),(.014,.254),(.014,.25)]
   g.lathe((0.,0.,0.),ls,[silver,crown,silver,crown,crown,crown,silver,under,a.black,crown,crown,crown,silver,under,crown,crown,silver,a.black,crown,under,crown,crown,a.black],48)
   for k in range(8):
    with g.xf(r=tau*k/8.):
     g.rounded((0.,.0167,.066),(.007,.00269,.052),.0021,crown,'XZ')
     if precious:g.rounded((0.,.01793,.066),(.0037,.0018,.043),.0017,a.black,'XZ')
     g.rounded((0.,.0178,.176),(.005,.00194,.036),.0023,a.black,'XZ')
     if k%2==0:g.rounded((0.,.0208,.241),(.009,.00163,.013),.00319,crown,'XZ')
   for i in range(5):
    g.hoop((0,0,.208+i*.00337),.0166,.00106,crown if i in (0,4) else silver,42,8)
   if nb==24:
    for i in range(7):g.hoop((0,0,.048+i*.00678),.0181,.0011,silver,38,7)
   for at in (.011,.039,.104,.109,.14,.152,.229,.251):g.hoop((0,0,at),.018 if at<.224 else .021,.00103,silver if at in (.152,.109) else crown,40,9)
   z=.126
   with g.xf((0.,0.,z),r=(pi/2,0,.231)):
    g.cyl((0.,0.,.016),.0082,.0073,silver,32)
    g.cyl((0.,0.,.0201),.0058,.0029,a.black,32)
    g.cyl((0.,0.,.0217),.0051,.00187,crown,32)
  else:
   from cast.props import hilt
   hilt(g,a,(0,0,.139),.918)
   z=.168
  if nb in (2,3,14,15):
   g.rounded((0,.019,z),(.021,.013,.039),.003,a.black,'XZ')
   g.rounded((0,.0261,z),(.018,.0023,.036),.0015,silver,'XZ')
   for j in range(8):g.block((0,.0278,z+(j-3.5)*.00364),(.015,.00106,.0018),old)
   with g.xf((0,0,z+.016),r=(-pi/2,0,-1.14)):
    g.cyl((0,0,.019),.00431,.00697,silver,26)
    g.cyl((0,0,.023),.00383,.00107,old,26)
 if nb in (2,3,14,15,5,11,24):
  applied(a,g,'Prop')
  a.patterns.append(Drop(a,p,U,side))
 else:applied(a,g,'Base')
class Drop:
 """A swinging hilt hangs from a fixed loop. Press out against the outer
 skirt's changing profile, with damping on release and clearance at the tip."""
 def __init__(self,a,p,U,sign,bone='Prop',cloth=None):
  self.bone=bone
  self.p=p
  self.axis=U@Z
  self.s=sign
  self.cloth=cloth or a.patterns[-1]
  self.last=0.;self.vel=0.
 def capture(self,f,D):
  s=self.s
  normal=(qq(Z,s*18.)@(-Y))
  side=normal.cross(Z)
  pts=self.cloth.catch-np.array(self.p)
  u,v,d=pts@np.array(normal),pts@np.array(side),-pts[:,2]
  l=np.hypot(u,d)
  r=.028+.0048*np.exp(-((l-.129)/.024)**2)
  ok=(abs(v)<r)&(l<.262)&(d>.022)&(u>-.073)
  slack=np.sqrt(np.maximum(0,r[ok]**2-v[ok]**2))
  swing=(D['Base'].to_3x3().inverted()@(-Z)).dot(normal)
  need=max(.137+swing,np.max(np.arctan2(u[ok],d[ok])+np.arcsin(np.minimum(1.,slack/l[ok])),initial=-np.inf))
  need=min(.966,need)
  self.vel=self.vel*.634+.273*(need-self.last)
  angle=max(need,self.last+self.vel)
  if self.last==0:self.vel=0
  self.last=angle
  new=normal*sin(angle)-Z*cos(angle)
  D[self.bone]=D['Base']@about(self.p,self.p,self.axis.rotation_difference(new))
 def set(self):pass
def boots(a,S,si,shell=None):
 pale=shell is not None
 H=a.H
 w=a.j0('foot.'+S);k=a.j0('lowerleg01.'+S)
 g=a.group('Boot • instep edging '+S,.000653)
 hide=surface('Campaign • boot edging','#372218',.468,.021,'brown_leather',.225,.32,.00061)
 steel=surface('Campaign • steel edging','#918476',.377,.61,repeat=.129,bump=.000059)
 with g.xf(w-Z*(w.z+.015*H),0,H):
  # Cut seam where the upper turns down to the welt.
  for base,width,col in [(.012,.00151,hide if not pale else a.black),(.016,.00079,shell if pale else a.strap)]:
   pts=[]
   for t in np.linspace(0.,tau,62,endpoint=False):
    def cs(u):return math.copysign(abs(u)**.75,u)
    pts.append((.0332*cs(sin(t))*(1+.117*cos(t)),-.0765*cs(cos(t))-.0451,base))
   g.rope(pts,width,col,7,loop=True)
  # Armoured toe, flexible bridge above the joint.
  rows=[]
  for z,x,y,d in [(.014,.034,-.047,.076),(.018,.034,-.047,.076),(.026,.033,-.047,.075),(.032,.032,-.039,.073),(.034,.031,-.034,.067),(.038,.03,-.028,.058),(.043,.029,-.017,.049),(.049,.027,-.013,.043)]:
   row=[]
   for phi in np.linspace(-1.711,1.711,52):
    t=phi*(1.-.167*step(z,.033,.048))
    row.append((x*cs(sin(t))*(1+.121*cos(t)),y-d*cs(cos(t)),z-.0037*sin(t)**2))
   rows.append(row)
  g.rows(rows,[shell if pale else a.strap]*7,wrap=False,sm=True)
  g.rope(rows[-1],.00117,steel if pale else hide,8)
  g.rope(rows[3],.000671,steel if pale else hide,7)
  if pale:
   for j in range(3):
    w0=1.-j*.043
    r=.0343*w0
    row=[(r*sin(t),-.0026+(.0441-.0037*j)*-cos(t),.048+.008*j-.008*sin(t)**2) for t in np.linspace(-1.799,1.799,41)]
    g.rope(row,.00361,shell,12)
   with g.xf((.0271*si,-.009,.044),r=(0,si*pi/2,0)):
    g.cyl((0,0,.002),.013,.009,a.black,30)
    g.cyl((0,0,.007),.009,.003,shell,30)
    g.cyl((0,0,.0086),.002,.0009,steel,22)
 applied(a,g,'Boot.'+S)
 g=a.group('Gaiter • closed fastening '+S,.00038)
 if a.edition in (25,26):hide=surface('Field • charred edges','#201c1d',.337,.09,'brown_leather',.17,.27,.00042)
 if not pale:
  for frac,width,r,h in [(.718,.069,.052,.012),(.654,.012,.0507,.009),(.239,.054,.0383,.01),(.154,.051,.0363,.008)]:
   p=w.lerp(k,frac)
   with g.xf(p,(.032,-.04*si,0),H):
    rows=[]
    for j in range(4):
     z=(j/3-.5)*h
     row=[]
     for t in np.linspace(0.,tau,48,endpoint=False):
      d=r*(.836 if a.edition in (4,12) else (.883+.099*step(frac,.44,.146)) if a.edition in (25,26) else 1.)+.16*z+.0006*sin(6*t)
      row.append((.928*d*sin(t),-1.048*d*cos(t),z))
     rows.append(row)
    g.rows(rows,[a.strap,hide,a.strap],sm=True)
    g.rope(rows[0],.000923,hide,6,loop=True);g.rope(rows[-1],.000813,hide,6,loop=True)
    r*=.836 if a.edition in (4,12) else (.883+.099*step(frac,.44,.146)) if a.edition in (25,26) else 1.
    with g.xf((si*r*.842,-r*.462,0),si*.927):
     g.rounded((0,-.0012,.0),(.016,.004,h*.9),.002,steel,'XZ')
     g.rounded((0,-.0034,.0),(.009,.001,h*.69),.0012,hide,'XZ')
  applied(a,g,'Shin.'+S)


def pouch(a,g):
 m=surface('Seams • veg tan','#55332b' if a.edition!=15 else '#392424',.478,.033,'brown_leather',.145,.577,.00049,variation=.28)
 seam=surface('Seams • flax thread','#9b7056',.51,.097,repeat=.106,bump=.00032)
 g.rounded((0,-.026,.001),(.038,.0045,.021),.0042,m,'XZ')
 g.extrude([(-.018,-.006),(-.004,-.014),(.004,-.014),(.018,-.006),(.018,.002),(-.018,.002)],-.0284,.0042,m)
 g.rounded((0,-.029,-.003),(.010,.002,.022),.00281,a.strap,'XZ')
 for s in (-1,1):
  g.rope([(.0176*s,-.0241,-.033),(.0176*s,-.0241,-.016),(.0176*s,-.0241,.003)],.00061,m,5)
  for i in range(14):
   z=-.034+i*.002
   g.rod((.0151*s,-.02414,z),(.0151*s,-.02414,z+.00116),.000201,seam,4)
  for i in range(7):
   p=[(s*(.005+.00169*(i+t)),-.02859,-.0114+.001*(i+t)) for t in [0,.66]]
   g.rod(*p,.000254,seam,4)
 g.rod((0,-.0271,-.0068),(0,-.0304,-.0068),.0035,a.black,21)
 g.rod((0,-.0303,-.0068),(0,-.0314,-.0068),.00269,a.silver,21)
 g.oval((0,-.0314,-.0068),(.0016,.0006,.0016),a.gold,16,6)

