"""The two field uniforms at rest. A folded shirt and obi, two applied
leather or wool facings, and a generously cut travelling coat. Under each
turn of the sleeve is a second lining with a deep partly bound edge.
"""
from atelier.cutter import *
from atelier.flow import press
from atelier.pupils import Student
from atelier.fittings import boots,hanger
from math import exp
def worsted(plain):
 n='Cloak • wool / '+('russet' if plain else 'umber')
 if plain==2:n='Cloak • wool / bark'
 if plain==3:n='Cloak • wool / clay'
 if db.materials.get(n):return db.materials[n]
 lo,hi=('391e13','643421') if plain else ('140e13','2f1d20')
 if plain==3:lo,hi='361b1b','532720'
 if plain==2:lo,hi='281616','553020'
 m,g=startmat(n,lo)
 rest=g.node('Attribute',attribute_name='cut').outputs['Vector']
 uv=g.vec('MULTIPLY',rest,((2.29 if plain==2 else 3.96),)*3)
 line=g.wire(g.node('RGBToBW'),g.tex(findmap('rough_linen','disp'),uv,'Non-Color',box=True))
 fine=g.noise(rest,966,3,.739,.392)
 grit=g.noise(rest,567,3,.713,.621)
 fall=g.noise(g.vec('MULTIPLY',rest,(1.42,1.44,.672)),29,4,.737,.122)
 knots=g.noise(rest,98,4,.721)
 tone=g.mix(lo,hi,g.map(g.add(g.mul(knots,.31),g.mul(fall,.69)),.21,.666,0.,1.))
 tone=g.tint(tone,g.mul(g.madd(grit,.51,.751),g.madd(line,.719,.641)))
 normal=g.bump(line,.00263 if plain==2 else .00144,.79 if plain==2 else .62)
 normal=g.bump(grit,.00062,.642,normal)
 normal=g.bump(fine,.00039,.441,normal)
 g.result(g.bsdf(tone,g.madd(knots,.164,.56),.0,normal,Sheen_Weight=.084 if plain==2 else .162,Sheen_Roughness=.662,Sheen_Tint='90665b' if plain==3 else 'cb9266' if plain else '7b5a56',Specular_IOR_Level=.131))
 return m
def plain_junction(a,ob):return a.edition in (2,7,11) and any(k in ob.name for k in ('Crossed silk','Facings • warp stitches'))
def habit(a):
 H=a.H
 dress(a,'rest')
 plain=a.edition in (2,7,11,18,19,21)
 if plain:
  colors=('c8ac83','4d332a','d2b793','b49773','663722')
  hide='532f21';neck='362020';panel='e4cba0';thread='ddc7a0';turn='57301f'
 else:
  colors=('372227','24191f','38262c','22181c','21181d')
  hide='341f1b';neck='191414';panel='211d21';thread='443238';turn='190f14'
 if a.edition==11:
  colors=('967456','b2946d','a68b68','9a714b','43241b')
  hide='452722';neck='dbc4a1';panel='ab8b68';thread='c3a57a';turn='381d14'
 if a.edition==7:
  colors=('79634f','513d33','34211b','6d523d','532d1f')
  hide='452924';neck='b9a587';panel='7d6756';thread='b89872';turn='371e1c'
 if a.edition==18:
  colors=('e3ceb0','b49e84','755037','947253','592d21')
  hide='572a1d';neck='523023';panel='caae8d';thread='c2a581';turn='4f281d'
 if a.edition==19:
  colors=('8f6040','ac8c5f','433224','98663f','472313')
  hide='4b291e';neck='cba574';panel='2a493e';thread='c5a16a';turn='462721'
 if a.edition==21:
  colors=('bc9571','564537','413132','685344','372728')
  hide='32211e';neck='362c28';panel='53382e';thread='725444';turn='271915'
 salver(a,'Allotment',colors,('linen','linen','linen','linen','linen'))
 a.mantle=worsted(plain) if a.edition!=11 else worsted(2)
 if a.edition==7:a.mantle=worsted(2)
 a.strap=surface('Travelling • sole / '+hide,hide,.396,.017,'brown_leather',.247,.451,.000483,variation=.213,locked=True)
 a.collar=fabric(neck)
 a.dark=fabric('b69d74' if plain else '2e1b23')
 a.stitch=fabric(thread);a.thread=a.stitch
 a.bottom=a.trim
 a.turn=fabric(turn)
 a.faces=(fabric(panel) if plain else surface('Panels • lampblack',panel,.489,.039,'brown_leather',.192,.761,.000646,variation=.227,locked=True))
 a.hems=(fabric('ceaf84') if plain else surface('Panels • pressed seam','2f2426',.513,.048,'brown_leather',.18,.301,.000361,locked=True))
 if a.edition==7:
  a.hems=fabric('947b62')
  a.stitch=fabric('806b52')
 a.stripe=fabric('76432b' if plain else '281b21')
 if a.edition in (18,19,21):
  from atelier.vellum import nap
  a.mantle=nap(a)
  a.hems=fabric({18:'cfb192',19:'907849',21:'3c2d27'}[a.edition])
  a.stripe=fabric({18:'76442c',19:'5e3922',21:'201815'}[a.edition])
  a.dark=fabric({18:'af8969',19:'906741',21:'432c24'}[a.edition])
 a.bodice=B=Habit(a)
 for s,S in SIDES:
  sleever(a,S,s)
  trousers(a,S,s)
  boots(a,S,s)
 if a.form=='stand':
  skirt(a,B)
  if 'disarmed' not in sc().get('Variant','').split('+'):
   hanger(a,B)
 coat(a,B)
 if a.edition==21:
  from atelier.hearth import veil
  coat0=a.coat;a.coat=a.mantle
  a.turning=a.turn;a.border=a.stripe
  veil(a,B)
  a.coat=coat0
 elif a.edition!=7:cowl(a,B)
 collar(a,B)
 if a.edition in (18,19,21):
  from atelier.vellum import fittings
  fittings(a,B)
class Habit(Student):
 def make(self):
  a=self.a;H=self.H;d=self.d
  a.older=True
  self.mid=.583+.595*d
  self.b*=.971
  self.curve=[(z,r*(1.-.041*step(z,.821,.688)),depth,cy) for z,r,depth,cy in self.curve]
  rows=[];W=[]
  N=144 if a.lod==0 else 68
  for v in np.linspace(0.,1.,71):
   row=[]
   for t in np.linspace(-pi,pi,N,endpoint=False):
    z=lerp(self.mid-.021,self.top+.0062,v)
    z-=(.033 if a.edition in (7,11) else .0267)*step(v,.768,.991)*max(0.,cos(t))**7
    if a.edition in (5,7,11,18,19,21,24):z-=.011*step(v,.81,.992)
    p=self.point(t,z)
    row.append(p);W.append(self.weight(z))
   rows.append(row)
  surfaceloft(a,'Shirt • grain',rows,[a.coat,a.linen],weights=W,wrap=True,thick=.0029,
   sections=lambda i,j:1 if i>63 or i>34 and abs((j+.5)/N-.5)*tau<(.211+.65*step(i,34,57)) else 0)
  self.gorge()
  for s in (-1,1):self.wrap(s)
  for ob in a.co.objects:
   if ob.type!='MESH' or not any(n in ob.name for n in ('Shirt • grain','Crossed silk ·','Facings • warp stitches')):continue
   for vert in ob.data.vertices:
    p=vert.co
    # The wool is taken in behind the coat's stitched yoke.
    tuck=step(p.z/H,.787+d,.846+d)*step(abs(p.x)/H,.019,.065)
    tuck*=.673+.327*step(p.y/H,-.084,-.041)
    p.z-=H*tuck*.0288
    p.x*=1.-.061*tuck
    p.y*=1.-.116*tuck
    if a.edition in (5,7,11,18,19,21,24):
     collision=step(p.z/H,.811+d,.845+d)*step(p.y/H,-.048,.009)
     if 'Shirt' in ob.name:
      p.z-=H*.0122*collision*step(abs(p.x)/H,.016,.036)
      if a.edition==11:
       k=step(abs(p.x)/H,.016,.027)*step(p.z/H,.815,.842)*step(p.y/H,-.017,-.034)
       p.z-=H*.0177*k;p.y+=H*.00874*k
     else:
      p.z-=H*.0073*collision
    if a.edition==7:
     u=abs(p.x)/H;h=p.z/H
     if 'Shirt' in ob.name:
      k=step(u,.021,.037)*step(h,.823,.847)
      p.z-=H*.0221*k;p.y+=H*.0093*k
     else:
      k=step(u,.032,.048)*step(h,.748,.794)*step(p.y/H,-.024,-.084)
      p.y+=H*.0098*k
    if a.edition in (18,19,21):
     # Narrow the supporting band where it runs across the shoulder.
     support=step(abs(p.x)/H,.028,.062)*step(p.z/H,.726+d,.797+d)
     p.z-=.0188*H*support
     p.x*=1.-.116*support
     p.y=lerp(p.y,-.012*H,.342*support)
    if plain_junction(a,ob):
     # Fold the last cream seam under the brown stand collar.
     gap=step(p.z/H,.813,.847)*step(abs(p.x)/H,.059,.034)*step(p.y/H,-.008,-.029)
     p.y+=H*.0193*gap
     p.z-=H*.0045*gap
  self.sash()
  for s in (-1,1):self.facing(s)
 def gorge(self):
  # One diagonal meets the inside of the other, with the crossover
  # below the hollow of the neck. A turned edge appears in profile.
  a=self.a;d=self.d;H=self.H
  turned=a.edition==11 and 'gorge' in sc().get('Variant','').split('+')
  for s in [-1,1]:
   rows=[];W=[]
   for u in (np.r_[np.linspace(.0,.674,27),np.linspace(.694,1.0,34)] if turned else np.linspace(.0,1.,37)):
    row=[]
    for f in np.r_[.0,.033,.064,.097,np.linspace(.15,.964,11),1.]:
     v=u
     x=s*(lerp(-.024,.033,u)+.0053*sin(pi*u)+(.5-f)*(.018-.0042*u))
     z=.759+d+.0965*u+.0034*f*step(u,.53,.99)
     offset=lerp(-.0116,.00391+(.0036 if s>0 else 0),step(u,.0,.355))+.00121*sin(f*pi)+.00067*exp(-((f-.091)/.081)**2)
     if a.edition in (5,7,11,18,19,21,24):
      x*=1.116
      z-=.007*step(u,.55,.0)+.0122*step(u,.811,.99)
      offset+=.00083+.00058*sin(u*12.+4.86*f)
     p=self.front(x,z,offset)
     p.y-=H*(.0021*sin(pi*u)+.00131*cos(f*6.+u*13.))
     k=step(u,.766,.999)
     p.y+=H*(.027 if a.edition in (5,7,11,18,19,21,24) else .0384)*k
     if a.edition in (5,7,11,18,19,21,24):
      p.y+=H*(.011*step(u,.482,.118)-.00231*step(u,.397,.634))
      p.y+=H*.019*step(u,.834,1.)
      p.z-=H*.0103*step(u,.871,.998)
      if a.edition==11:
       p.x*=1.-.161*step(u,.216,.058)
       p.y+=H*.0077*step(u,.526,.316)
       p.z-=H*.003*step(u,.372,.211)
       p.y+=H*.0044*step(u,.746,.942)
       p.x*=1.-.044*step(u,.749,.911)
       p.y-=H*.00044*step(u,.631,.842)
       if 'sable' in sc().get('Variant','').split('+'):
        # Follow the shoulders, curling from the clavicle over the sternum.
        turn=step(u,.53,.982)
        p.y+=H*(.0107*turn+.0031*step(u,.21,.583))
        p.x*=1.-.038*turn
        p.z-=H*(.0007+.0037*turn)
      p.z-=H*(.0064*step(u,.767,.994)+.0023*step(u,.48,.22))
     p.z+=H*.00097*k
     if turned:
      h=sat((u-.692)/.308)
      t=lerp(.63-.204*(f-.5),pi+.004,h)
      lift=step(h,-.04,.342)
      R=.0556-.0093*f-.0061*lift-.0047*step(h,.44,.796)
      if 'standfall' in sc().get('Variant','').split('+'):
       R-=.00431*step(h,.037,.26)+.00391*step(h,.157,.35)*(1.-f)
      R+=.00088*cos(f*15.+h*4.55)+.0013*cos(h*14.41)*sin(pi*f)
      depth=R*(1.129-.286*lift)
      q=V((s*R*sin(t),-.0136-depth*cos(t),.8325+.0092*f+.0133*lift+.007*f*lift))
      q.z+=.0018*sin(h*12.6+.141*s)*sin(pi*h)
      if 'standfall' in sc().get('Variant','').split('+'):
       q.z-=.00483*step(h,.046,.193)
       q.y+=.0023*step(h,.0,.167)
       q.x*=1.-.047*step(h,.07,.196)
      p=p.lerp(H*q,step(u,.61,.773))
     row.append(p);W.append(self.weight(z))
    rows.append(row)
   surfaceloft(a,'Travelling • doubled collar',rows,[a.collar,a.linen] if a.edition in (7,11) else [a.linen,a.collar],weights=W,thick=.00264,rev=s>0,sections=lambda i,j:1 if j in (0,2,14) else 0)
 def facing(self,s):
  a=self.a;H=self.H;d=self.d
  N=41 if a.lod<2 else 23
  rows=[];W=[]
  for v in np.linspace(0.,1.,71):
   row=[]
   for j in range(N):
    h=j/(N-1);u=h*2.-1.
    # The two seams diverge towards the shoulder, leaving the inner fold
    # visible below the collar. Keep a straight outer line at the belt.
    z=lerp(self.mid+.009,.835+d-.014*h,v)
    z+=.003*sin(h*3.+3.21*v+s)*step(v,.47,.99)
    xc=.053+.031*step(v,.223,1.)
    w=.032+.0074*step(v,.37,.969)
    x=xc+u*w
    rx,ry,cy=self.section(z)
    seam=.00131*exp(-((h-.058)/.021)**2)+.00102*exp(-((h-.93)/.031)**2)
    fold=(.00121*cos(8.87*u+3.27*v+s*.61)+.00036*sin(14.72*u+1.72*s*v)+.00219*cos(4.64*u-2.84*v+.677))
    fold+=.00271*cos(27.*v+2.87*u+.84*s)*step(v,.321,.061)
    offset=.0144+.0087*step(h,.81,.166)+fold+seam
    offset*=.437+.563*step(v,.029,.126)
    r=rx+offset
    th=asin(min(x/r,.896))
    p=self.point(s*th,z,offset)
    if x>r*.896:
     p.x=s*x*H;p.y+=H*(x-r*.896)*.428
    p.y-=.0162*H*step(v,.347,.826)*step(h,.622,.928)
    p.z-=H*(.012+.0137*step(h,.234,.01))*step(v,.771,.985)
    if a.edition in (18,19,21):
     wrapped=step(v,.689,.947)
     dart=step(h,.061,.754)
     p.x*=1.-.184*dart*wrapped
     p.y=lerp(p.y,-.011*H,.42*wrapped*dart)
     p.z-=H*.016*dart*wrapped
    row.append(p);W.append(self.weight(z))
   rows.append(row)
  head=rows[-1]
  for u in np.linspace(.01,1.,24):
   row=[]
   for j,p in enumerate(head):
    h=j/(N-1)
    q=V((p.x,(.047+.011*(1.-h))*H,(.802+d-.019*h-.0084*step(h,.327,.054))*H))
    t=p.lerp(q,step(u,-.088,1.077))
    t.z+=H*(.0134-.0065*h+.001*cos(8*h))*sin(u*pi)
    if a.edition in (18,19,21):
     dart=step(h,.061,.754)*step(u,.027,.171)
     t.z-=.017*H*dart
     t.y-=.014*H*step(u,.739,.984)
     t.x*=1.-.0471*dart
    row.append(t);W.append({'Chest':1})
   rows.append(row)
  surfaceloft(a,'Travel • turned panel '+str(s),rows,[a.faces,a.hems],weights=W,thick=.00426,rev=s<0,
   sections=lambda i,j:1 if j in (0,2,N-2,N-4) else 0)
def sleeve(a,S,s,one):
 H=a.H
 # The second curve of this sleeve drops away from the forearm. Two
 # deliberate bends, diagonal from the elbow, continue into the broad cuff.
 chart=[(-.296,.012),(-.221,.033),(-.173,.042),(-.112,.051),(-.043,.057),(.017,.059),
  (.124,.063),(.273,.064),(.377,.062),(.446,.065),(.53,.065),(.642,.059),(.721,.061),(.784,.063),
  (.845,.063),(.902,.057),(.937,.06),(.973,.061),(1.,.059),(1.064,.058),(1.117,.065),
  (1.152,.066),(1.221,.063),(1.289,.064),(1.412,.064),(1.472,.064),(1.541,.063),
  (1.6,.064),(1.68,.068),(1.731,.067),(1.764,.067),(1.776,.067),(1.798,.068),
  (1.843,.068),(1.864,.069),(1.875,.069),(1.888,.068),(1.895,.068),(1.906,.068)]
 if a.edition in (18,19,21):
  # Long enough to fall over the wrist with a smaller opening. Pull
  # fullness towards the point of the elbow instead of a circular cuff.
  chart=[(t+.074*step(t,.54,1.811),r*(.831+.039*step(t,.44,.98))+.009*step(t,.982,1.851)) for t,r in chart]
 if a.edition in (7,11):
  chart=[(t,r+.0232*step(t,.668,1.852)+.00235*step(t,.179,.81)) for t,r in chart]
 if a.form=='chair':chart=[(t,r*(.834-.092*step(t,1.01,1.664))) for t,r in chart]
 x,r=zip(*chart)
 o=one('Cloak • sleeve',x,r,[a.mantle,a.turn,a.stripe],{31:2,36:2,37:1},fold=.00473)
 for mod in o.modifiers:
  if mod.type=='SOLIDIFY':mod.thickness=.00522
 N=len(o.data.vertices)//len(x)
 for j,v in enumerate(o.data.vertices):
  t=x[j//N];theta=(j%N)*tau/N
  h=step(t,1.059,1.819)
  lock=step(t,.474,-.13)
  p=v.co
  p.x+=s*H*.0095*lock
  p.z-=.0138*lock*H
  if a.edition in (18,19,21):
   p.x-=s*H*.011*step(t,.54,-.09)
   p.z-=.009*H*step(t,.48,-.16)+.0121*H*step(t,.792,1.72)*max(.0,sin(theta+.33*s))**2
   p.y+=H*(.00451*sin(2*theta-5*t)+.0137*step(t,.49,1.919))
  k=step(t,.613,1.772)*step(t,1.912,1.86)
  p.y+=H*(.0118*k+.0112*h*max(0.,-cos(theta))**3)
  p.z-=H*(.0089*h+.00831*k)*(.762+.238*cos(theta))
  if a.form=='chair':
   p.y-=H*(.0078*k+.0084*h*max(0.,-cos(theta))**3)
   p.z+=H*(.0061*h+.0069*k)*(.762+.238*cos(theta))
  p.y+=H*(.0069*sin(6.72*t+theta+.81*s)+.0034*cos(4.1*theta-2.86*t))*step(t,.212,.779)
  if a.edition in (7,11) and a.form=='stand':
   h=step(t,.717,1.841)
   p.y+=H*h*(.0101+.0091*max(0.,-cos(theta))**2+.0037*sin(5.*theta+t))
   p.z-=H*h*(.0073+.0074*cos(theta)+.00382*cos(3*theta+t))
   p.x+=s*H*h*(.0031+.00423*sin(7.97*t+theta*4.2))
 if s<0 and a.edition==3:
  bridle(a,S,s,one)
  return
 chart=[(1.35,.033),(1.47,.034),(1.63,.031),(1.73,.027),(1.785,.027),(1.838,.026),(1.878,.025),(1.89,.025),(1.96,.024),(1.967,.024),(1.978,.024),(1.983,.024)]
 if a.edition in (7,11):
  chart=[(t,r*(1.015+.271*step(t,1.718,1.97))) for t,r in chart]
 if a.form=='chair':
  chart=[(t,max(.018,r*(.703+.297*step(t,1.703,1.968)))) for t,r in chart if t>1.538]
 x,r=zip(*chart)
 one('Cloak • inner cuff',x,r,[a.coat,a.stitch],{6:1,9:1},fold=.00188)
def skirt(a,B):
 H=a.H
 n=171 if a.lod==0 else 93
 for layer in (0,1):
  rows=[];W=[]
  vlist=np.r_[.0,np.linspace(.012,.957,43),.964,.973,.981,.994,1.]
  for v in vlist:
   row=[]
   for j in range(n):
    h=j/(n-1)
    if layer:
     angle=.054+.076*step(v,.0,.673)
     t=lerp(angle,tau-angle,h)
    else:t=j/n*tau
    k=step(v,.026,.446)
    z=lerp(B.mid+.011,(.318 if layer else .343)+.0147*cos(t-.617)+.0031*sin(6.*t-.67),v)
    if layer:
     z+=.0311*step(cos(t),.773,.988)*v**1.346*step(sin(t),.046,.329)
    adj=t+.0184*cos(5*t+v*.64)+.032*sin(7*t+v*1.28)
    fold=(.302*cos(9.8*adj-1.8*v)+.427*sin(17.*adj+1.34*v)+.219*sin(27*adj-1.41*v)+.113*cos(31.*adj))
    r=(.006+.0047*v)*fold+.00272*sin(17.83*v+4.68*t)*step(v,.26,.08)
    r+=layer*(.0051+.0042*k)
    x=(.101+.016*step(v,.021,.851)+.009*v+r)*sin(t)
    y=-.014-(.079+.032*step(v,.044,.871)+.011*v+r)*cos(t)
    row.append(V((x,y,z))*H);W.append(foldweight(z,B.mid,t))
   rows.append(row)
  ob=surfaceloft(a,'Travel • lower panels' if layer else 'Travel • lining',rows,[a.coat,a.faces,a.hems],weights=W,thick=.0038,wrap=not layer,rev=True,
   sections=lambda i,j:0 if not layer or min(j,n-2-j)>26 else 2 if i in (len(vlist)-3,len(vlist)-2) or j in (0,25,n-2,n-27) else 1)
  press(a,ob,n,layer)


def coat(a,B):
 """Two joined widths belled to the ground. A pair of off-grain
 pleats in the centre back and a high binding at the neck."""
 H=a.H
 rows=[];W=[]
 n=189 if a.lod<2 else 108
 vals=np.r_[0.,.002,.006,.009,.012,.016,np.linspace(.023,.744,47),np.linspace(.751,.982,39),.989,.994,1.]
 for v in vals:
  row=[]
  for f in np.linspace(-1.,1.,n):
   h=abs(f)
   edge=step(h,.852,.991)
   # Draw the facing over the top of the shoulder in one long dart.
   high=step(v,.921,.998)
   sport=step(v,.59,.867)
   low=step(v,.734,.031)
   lap=step(v,.625,.314)
   fall=step(v,.615,.976)
   t=f*(pi-(1.037-.132*low+.0313*lap-.239*fall-.313*high))
   theta=pi-t
   u=t+.0418*sin(3*t-1.44*v)+.022*cos(7*t+.54*v)+.044*sin(4.14*v+f)
   q=u+.0185*sin(7*u-.637)
   crest=sin(12.486*q-.84*v)+.386*sin(19.63*q+.63*v)+.276*cos(32*q-.672*v)
   pressback=max(0.,sin(21.*q+.713*v))**4
   fold=(.0074+.0118*low+.00532*lap)*(.726*crest-.317*pressback)
   fold+=.0071*sin(9.41*t+f+v*1.42)*step(v,.57,.913)*step(v,1.,.933)
   fold+=.0041*cos(39*v+3.*q+2.72*sin(2.01*t+v))*fall
   fold*=1.-.613*high
   fold+=.00216*exp(-((h-.969)/.015)**2)-.00127*exp(-((h-.928)/.016)**2)
   rx=.147+.0611*low+.0263*(1.-v)**2-.017*sport-.0351*high
   ry=.125+.084*low-.022*sport-.052*high
   x=(rx+fold)*sin(t)
   # Open the front of the coat at the hip. Keep the rear folded at
   # the collar instead of cutting a curve round the back of the head.
   y=-.009+(ry+fold)*cos(t)
   y+=.025*low*step(h,.858,.377)
   y-=.035*step(h,.512,.857)*step(v,.977,.926)-.008*high
   # Ease over the two keeper straps and the gathering under the arm.
   y-=step(h,.612,.915)*(.009+(.017 if f>0. else .011)*exp(-((v-.673)/.143)**2))
   x*=1.+.04*step(v,.779,.457)*step(v,.193,.326)*step(h,.038,.522)
   x*=1.-.049*step(h,.337,.813)*step(v,.343,.511)*step(v,.743,.67)
   z=lerp(.017+.015*h**1.526+.0042*sin(q*7.+1.45)+.0031*sin(17.71*t),B.top-.022,v)
   z+=.0031*sin(t*12.-4.*v)*high
   z+=.006*step(h,.637,.939)*high+.0024*sin(t+2.37)*low
   z-=.0124*exp(-((h-.574)/.192)**2)*high
   if v>.741:
    # Over the shoulder. Contract both diameters at the high neckline.
    a0=step(v,.759,.929);a1=step(v,.935,1.)
    b=step(v,.783,.952);c=step(v,.748,.937)
    angle=f*(pi-(.937-.359*a0+.063*a1))
    shoulder=cos(angle)**2
    ar=.138+.0179*a0-.096*a1+fold*.671
    br=.108+.017*b-.058*a1+fold*.863
    R=.012*abs(sin(angle))**8*step(v,.943,1.)
    tx=(ar-R)*sin(angle)
    ty=-.007+(br-R)*cos(angle)
    ty-=.0267*step(h,.586,.931)*step(v,.998,.953)
    y=lerp(y,ty,c);x=lerp(x,tx,c)
    z+=.0156*b+.0137*a1+.0096*step(h,.53,.14)*a0-.0071*step(h,.763,.533)*b+.0024*sin(7.*q+1.32)*a0
    z-=.0061*step(h,.412,.852)*step(v,.919,.985)+.0084*exp(-((h-.584)/.14)**2)*step(v,.83,.926)*step(v,.998,.94)
    ease=step(v,.89,.984)*step(h,.56,.289)
    z-=.00761*ease
    y-=.019*ease
    z-=.0061*step(h,.807,.993)*a1
    ease=step(v,.952,.995)
    # Draw the last row into the neckline.
    x*=1.-.212*ease
    y=lerp(y,-.008+(y+.008)*.714,ease)
    z+=ease*.007*step(h,.797,.487)
    lapel=step(h,.859,1.)*step(v,.958,1.)
    z-=.0234*lapel
    x+=.0079*lapel*(1 if f>0 else -1)
    y+=.0049*lapel
    z+=.0033*step(h,.537,.736)*step(h,.88,.736)*step(v,.911,.975)
   if a.edition in (18,19,21):
    # Fold the upper fronts over the clavicle, off the hanging knee pleat.
    eps=step(v,.671,.813)*step(v,.998,.909)
    facing=step(h,.581,.906)
    z-=eps*(.0067+.0096*step(h,.397,.73)*step(h,.95,.871))
    x*=1.-eps*(.069+.144*facing)
    y+=eps*(.0077*facing+.00331*cos(29*t+6.71*v))
    edge=step(v,.509,.717)*step(v,.864,.791)
    x*=1.-.13*edge*step(h,.747,.976)
    y-=.0044*edge*step(h,.913,1.)
    flare=step(v,.728,.0)
    phase=.837*a.edition
    x+=flare*(.0031*cos(24.87*f+phase-v*2.35)+.00816*sin(v*2.18+phase+f*11.))
    y+=flare*.0162*cos(14.09*f-v*6.141+phase)
    z+=flare*({18:.0,19:.027,21:-.014}[a.edition]+.0043*sin(14.*f+phase))
   if a.form=='chair':
    z=.573+(z-.573)*step(v,.642,.757)
    shape=step(v,.912,.718)
    x*=1.-.234*shape
    y*=1.-.218*shape*step(y,-.028,.092)
    if a.edition==7:y-=.0326*step(y,.026,.084)*step(v,.973,.832)
    if v<.651:continue
   row.append(V((x,y,z))*H)
   W.append(B.weight(z) if z>B.mid else foldweight(z,B.mid,theta))
  if row:rows.append(row)
 ob=surfaceloft(a,'Cloak • back and turned front',rows,[a.mantle,a.turn,a.stripe],weights=W,thick=.00692,rev=True,
  sections=lambda i,j:2 if i==2 or j in (1,n-3) else 1 if i in (0,1) or j in (0,n-2) else 0)
 if a.form=='stand':press(a,ob,n,3.17)
 B.neck=rows[-10:]
def cowl(a,B):
 """A folded-back hood. Its edge forms one shallow catenary between
 the shoulder crests. Two crushed folds spill down behind it."""
 H=a.H
 n=111 if a.lod<2 else 66
 rows=[];W=[]
 for v in np.r_[0.,.008,.016,.027,.036,.051,.067,np.linspace(.078,.982,59),.991,1.]:
  row=[]
  for q in np.linspace(-1.,1.,n):
   h=abs(q)
   free=step(v,.15,.622)
   w=.108+.009*free-.061*step(v,.463,.977)
   crease=sin(q*7.1+1.3*v)+.485*sin(14.2*q-v*1.12)
   # Wider, less compressed hood for the older knight.
   fall=(.176 if a.edition==2 else .151)*(1.-h**1.68)
   k=.00374*sin(v*23.1+q*4.03)+.00244*cos(46.67*v+4.38*q)+.00238*cos(58.74*v+3.41*q)
   k+=.0081*sin(17*v+3.*q+1.84*crease)*step(v,.338,.004)
   k+=.012*exp(-((v-.082)/.091)**2)+.0042*exp(-((v-.163)/.051)**2)
   r=pi*(.233+.686*v)
   x=(w+.007*cos(q*7.719+v*3.71)+k*.414)*sin(q*(1.293+.433*step(v,.677,1.)))
   y=.0297+.082*cos(q*1.361)+.0262*sin(pi*v)
   y+=.0085*crease+k
   y-=.05*step(h,.618,.986)+.077*step(v,.637,1.)
   z=B.top-.0151-.0188*h-.0191*v
   z-=fall*(.541*sin(pi*(v*1.03+.139))+.513*step(v,.912,.237))
   z+=.0072*sin(pi*v)*h**1.36+.0063*crease+.0061*cos(q*3.27+2.11)*v
   z+=k*step(h,.271,.934)
   z-=.0221*step(h,.761,1.)+.0211*step(h,.179,.0)*step(v,.338,.012)
   y+=.0189*step(h,.642,.957)
   x*=1.-.131*step(h,.634,1.)
   y+=.0054*step(v,.374,.766)*step(v,.982,.854)
   z-=.0064*step(v,.63,.977)
   if a.edition==11:
    h0=step(v,.32,.014)
    z+=.0358*step(h,.172,.716)*h0+.0181*step(h,.392,.746)*step(v,.727,.914)
    y-=.0363*step(h,.64,.924)*h0
    x*=1.037+.014*h0
   if a.edition==2 and 'nodding' in sc().get('Variant','').split('+'):
    tuck=step(h,.738,.966)
    z-=.0318*tuck
    x*=1.-.139*tuck
    y+=.007*tuck
   if a.edition in (5,7,11,18,19,21,24):
    h0=step(h,.699,.952)
    z-=.043*h0
    x*=1.-.286*h0
    y-=.0114*h0
   if a.form=='chair':
    x*=1.-.066*step(y,.037,.138)
    y*=1.-.305*step(y,.013,.109)
   row.append(V((x,y,z))*H);W.append({'Chest':1})
  rows.append(row)
 surfaceloft(a,'Cloak • returned hood',rows,[a.mantle,a.turn,a.stripe],weights=W,thick=.00573,rev=True,
  sections=lambda i,j:2 if i in (1,4) else 1 if i in (0,2,3) else 0)


def bridle(a,S,s,one):
 """Glove of soft hide. Shape the forearm into an ovoid then
 roll the edge back over a tighter layer. No planar cap on the wrist."""
 H=a.H
 dark=surface('Cuff • horse chestnut','2a1917',.461,.023,'brown_leather',.218,.53,.000447,locked=True)
 flax=surface('Cuff • seam','563326',.398,.029,'brown_leather',.139,.541,.000227,locked=True)
 chart=[(1.218,.033),(1.24,.0335),(1.326,.036),(1.366,.0355),(1.46,.035),(1.59,.031),(1.627,.031),(1.655,.032),(1.713,.03),(1.744,.031),(1.773,.03),(1.812,.027),(1.856,.026),(1.876,.025),(1.902,.025),(1.913,.026),(1.929,.026),(1.951,.024),(1.973,.022),(1.996,.022),(2.008,.022),(2.014,.0218),(2.018,.021)]
 x,r=zip(*chart)
 per=one('Saber hand • tapered glove',x,r,[dark,a.strap,flax],{18:2,19:1,21:2},fold=.00176)
 n=len(per.data.vertices)//len(x)
 w=a.j0('wrist.'+S);e=a.j0('lowerarm01.'+S)
 mats=[a.strap,dark,flax,a.black]
 for j,v in enumerate(per.data.vertices):
  t=x[j//n]-1
  angle=tau*(j%n)/n
  wt=step(t,.551,.841)
  axis=e.lerp(w,t)
  v.co-=(v.co-axis)*(.166*step(t,.65,.239))
  v.co+=wt*(v.co-axis)*(-.131+.069*cos(2*angle+.14)+.037*sin(3.*angle-1.47))
  v.co+=V((0.,0.,-.00123*sin(angle+1.94)*wt))
 # Raised inlay around the overlapping bands of the gauntlet.
 loops=[]
 catches='bridle' in sc().get('Variant','').split('+')
 knots=(4,8,16) if catches else (8,13,16)
 if 'strapline' in sc().get('Variant','').split('+'):knots=(5,10,16)
 for k in knots:
  rows=[]
  for h0,b0 in [(-.021,.00041),(-.018,.00183),(-.015,.00231),(-.009,.0023),(.009,.00214),(.015,.00238),(.018,.00221),(.022,.00039)]:
   row=[]
   for i in range(n):
    t=k+h0/(x[k+1]-x[k-1])*2.+.181*cos(tau*i/n)
    p=int(t)
    v=per.data.vertices[n*p+i].co.lerp(per.data.vertices[n*(p+1)+i].co,t-p)
    axis=e.lerp(w,lerp(x[p],x[p+1],t-p)-1)
    row.append(v+(v-axis).normalized()*(.0019+b0))
   rows.append(row)
  loops.append(rows[4])
  surfaceloft(a,'Saber hand • wrapped cuff',rows,mats,bone='Sleeve.'+S,wrap=True,thick=.0021,sections=lambda i,j:2 if i in (1,5) else 3 if i in (0,6) else 0)


 if catches:
  from cast.valet import hinges
  hinges(a,S,loops,e,w)
def collar(a,B):
 """Roll the top line of the coat all the way over the hood seam."""
 H=a.H;rows=[]
 n=len(B.neck[0])
 for u in [0.,.036,.099,.136,.204,.241,.277,.327,.393,.464,.524,.608,.677,.739,.803,.87,.929,.949,.976,.993,1.]:
  row=[]
  for j in range(n):
   t=(2.*j/(n-1)-1.)
   h=abs(t)
   q=B.neck[-1][j]
   a0=step(u,.212,1.)
   arc=step(h,.987,.683)
   # A slight curl tapers to a point on the inside of each lapel.
   stop=step(h,.998,.911)
   out=V((q.x,q.y+.008*H,0.)).normalized()
   k=6.7*a0*(.21+.54*arc+.25*stop)
   ix=min(int(k),8)
   g=B.neck[-1-ix][j].lerp(B.neck[-2-ix][j],k-ix)
   w=sin(pi*step(u,.006,.927))
   bend=step(u,.172,.727)
   t0=.0121*w+.00312*step(u,.2,.45)+.0012*sin(t*21.1+u*1.73)*bend
   shift=H*(t0*(.464+.536*stop)-.0023*step(u,.223,.0))
   p=g+out*shift
   p.z+=H*((.0097*sin(pi*step(u,0.,.826))+.00311*bend)*(.42+.58*stop)+.0016*cos(t*19.+u)*bend)
   p.y+=H*.0048*arc*bend
   if a.edition==11:
    p.z+=H*(.0211*w+.0034*sin(t*21+u*2.71))*step(h,.987,.66)*(.944+.134*t)
    p.x*=1.+.147*stop*bend*step(h,.941,.768)
   row.append(p)
  rows.append(row)
 surfaceloft(a,'Cloak • neck binding',rows,[a.mantle,a.turn,a.stripe],bone='Chest',thick=.0054,
  sections=lambda i,j:1 if i in (1,len(rows)-3) else 2 if i==len(rows)-2 else 0)

