"""Night reception. A velvet robe cut as one field from the sternum
to the hem; bias-cut satin between two copper cords. The fall of the two
bell sleeves and the close nap of the lining are separate from the hood.
The hand jewellery at the throat is made in millimetres.
"""
from atelier.cutpile import *
from atelier.flow import press
from math import exp
class Court(Bodice):
 def make(self):
  a=self.a;H=self.H
  self.mid=.644
  # Neckline and shoulder dimensions taken from the sculpt, in fractions
  # of standing height, with room for the lining at the side of the neck.
  self.curve=[(.593,.087,.066,-.011),(.613,.083,.063,-.016),(.646,.084,.067,-.016),
   (.671,.089,.069,-.017),(.686,.093,.073,-.018),(.714,.102,.083,-.018),
   (.729,.106,.084,-.018),(.748,.108,.081,-.017),(.758,.109,.076,-.016),
   (.768,.111,.073,-.014),(.779,.115,.067,-.012),(.794,.119,.061,-.011),
   (.805,.116,.055,-.009),(.815,.109,.053,-.006),(.824,.097,.049,-.003),
   (.83,.087,.044,-.002),(.835,.072,.041,-.003),(.84,.051,.037,-.005),
   (.845,.041,.035,-.007),(.849,.037,.034,-.008)]
  self.front_dart()
  self.kernel()
  self.gather()
  throat(self)
 def ripple(self,t,z):
  h=z-self.mid
  pin=.0032*exp(-((h-.049)/.041)**2)*sin(23*t+71*z+.417*cos(36*t))
  wave=.00081*sin(34*t+14*z)+.0009*cos(18*t-z*5)
  return (pin+wave+.0031*exp(-((abs(t)-1.1)/.21)**2)*cos(121*h+3*t))*step(z,.849,.737)
 def point(self,t,z,offset=0):
  p=super().point(t,z,offset)
  mound=exp(-((z-.736)/.041)**2)
  p.y+=.0051*self.H*exp(-(t/.284)**2)*mound
  p.y-=.0041*self.H*exp(-((abs(t)-.557)/.331)**2)*mound
  p.y-=.0015*self.H*max(0.,cos(t))**4*step(z,.728,.798)
  return p
 def weight(self,z):
  return linear_combo('Base','Chest',step(z,.58,.747))
 def front_dart(self):
  a=self.a;H=self.H
  n=182 if a.lod==0 else 103
  rows=[];W=[];uv=[];borders=[[],[]]
  alpha=np.r_[np.linspace(.603,.754,48),np.linspace(.757,.8461,39)]
  for i,z in enumerate(alpha):
   row=[];cloth=[]
   x=max(0.,z-.758)*.613+.00283*step(z,.766,.838)
   radius,depth,c=self.section(z)
   gap=min(1.,x/radius)
   angle=asin(gap)
   if z>.832:angle=lerp(asin(.0476/.081),2.173,step(z,.832,.849))
   for j,t in enumerate(np.linspace(angle,tau-angle,n)):
    k=t if t<pi else t-tau
    arc=tau*j/(n-1)
    edge=min(j,n-1-j)
    welt=.00162*exp(-((edge-1.71)/.92)**2)*step(z,.746,.77)
    p=self.point(k,z,welt)
    # A diagonal eased into the V. Carry the nap across both sides.
    p.y+=H*(.0045*step(z,.762,.819)*step(edge,13.,1.3)*step(z,.847,.824))
    row.append(p);W.append(self.weight(z))
    cloth.append((.5+arc*3/tau,1./2+(z-.738)*9.12))
   rows.append(row);uv.append(cloth)
   if z>.755:
    borders[0].append(row[0]);borders[1].append(row[-1])
  mount(a,'Cloth of state • V front',rows,[a.coat,a.turning,a.border],uv,weights=W,thick=.00391,
    sections=lambda i,j:1 if i>=48 and j in (0,n-2) else 2 if i>=49 and j in (1,n-3) else 0)
  g=a.group('Cloth of state • cord at the edge')
  for line in borders:
   g.rope(line,.00183,a.border,10)
   for i,p in enumerate(line[:-1]):
    g.rope([p,p.lerp(line[i+1],.683)],.000765,a.gold,6)
  applied(a,g,'Chest')
 def kernel(self):
  a=self.a;H=self.H
  n=207 if a.lod<2 else 96
  vlist=[0.,.007,.014]+list(np.linspace(.024,.965,48))+[.979,.987,.994,.997,1.]
  rows=[];W=[];UV=[]
  for i,u in enumerate(vlist):
   row=[];cloth=[]
   for j,t in enumerate(np.linspace(-pi,pi,n+1)):
    q=t+.057*sin(4.*t+u*2.2)+.032*sin(11.38*t-.27+u)
    z=lerp(.663,.0145+.0025*sin(8*t)+.00116*sin(21*t-1.24)+.00347*sin(5*t+.62)+.0074*max(0.,cos(t))**3,u)
    R=.084+.028*step(u,.036,.238)+.137*(.448*u+.552*u**1.81)
    D=.068+.024*step(u,.031,.277)+.124*(.612*u+.388*u**2.2)
    # Extra length at the back. Wide, gentle valleys at the side seams,
    # finer pleats where the satin first releases the velvet.
    f=step(cos(t),-.262,-.91)
    cy=-.016+.036*step(u,.137,1.)+f*u*u*.038
    p=q*.72+.28*t
    crest=.481*sin(14*p+.77*u)+.167*sin(35*p+2.61*u)+.392*cos(9*p+1.12*u)+.137*cos(27*p-.5)
    crease=-.421*max(0.,cos(13*p+1.07*u))**6
    pleat=(.0054+.0141*step(u,.051,.213)+.0228*u**1.5)*(crease+crest)
    pleat+=.00344*exp(-((u-.109)/.192)**2)*cos(33*t-4.6*u+2.14*sin(t*5))
    pleat+=.00216*sin(57*u+t*6.17)*step(u,.19,.037)
    pleat*=.469+.531*step(u,.046,.147)
    # An underpressed straight front seam.
    pout=pleat-.00099*exp(-(t/.026)**2)+.00087*exp(-((t-.038)/.021)**2)
    x=(R+pout)*sin(t)
    y=cy-(D+pout)*cos(t)
    cloth.append((.5+6.*t/tau,.301+z*4.493))
    if j==n:continue
    row.append(V((x,y,z))*H);W.append(foldweight(z,.628,t))
   rows.append(row);UV.append(cloth)
  ob=mount(a,'Cloth of state • flowing train',rows,[a.coat,a.turning,a.border],UV,weights=W,rev=True,wrap=True,thick=.00513,
   sections=lambda i,j:2 if i==len(vlist)-3 else 1 if i==len(vlist)-2 else 0)
  press(a,ob,n,1.327)
 def gather(self):
  a=self.a;H=self.H
  rows=[];W=[]
  for u in np.r_[.0,.005,.011,np.linspace(.022,.977,84),.988,.995,1.]:
   row=[]
   for t in np.linspace(-pi,pi,171,endpoint=False):
    x=sin(t);front=cos(t)
    z=.655+.076*(u-.5)+.0057*sin(t-.27)+.0022*sin(2*t+.36)+.0014*cos(t*5+u*3.46)
    z+=.0071*sin(2*t+u*4.13)*sin(pi*u)
    # A series of unequal, narrow folded edges with a broader, taut face.
    fold=0.
    for j,(k,m,h) in enumerate([(.054,-.064,.0035),(.218,.092,.0056),(.364,-.161,.0068),(.558,-.122,.0043),(.727,.123,.0061),(.961,.121,.0037)]):
     v=k+m*sin(t-1.072*j)+.026*sin(4.9*t+j*4.24)
     fold+=h*(exp(-((u-v)/.056)**2)-.333*exp(-((u-v+.054)/.062)**2))
    fold+=.00112*sin(37.7*u+3.8*sin(t*2+u*2.13)+t*6.)+.00086*cos(86*u-2.04*cos(7*t)+3*t)
    fold*=.518+.482*sin(pi*u)**.68
    a0,b,cy=self.section(z)
    R=a0+.01321+.00361*cos(u*tau)+.0043*(1-u)+fold
    D=b+.01198+.0028*cos(tau*u)+.004*(1-u)+fold
    row.append(V((x*R,cy-D*front,z))*H)
    W.append(self.weight(z))
   rows.append(row)
  surfaceloft(a,'Cloth of state • gathered purple sash',rows,[a.ribbon,a.wine],weights=W,wrap=True,thick=.00441,
    sections=lambda i,j:1 if i in (1,len(rows)-3) else 0)
def throat(B):
 a=B.a;H=B.H
 g=a.group('Necklace • seven wells',.000131)
 enamel=mat('Enamel • garnet','381c27',.213,.392,Coat_Weight=.43)
 moon=mat('Jewel • black pearl','474346',.219,.63,Coat_Weight=.62)
 sun=mat('Jewel • yellow garnet','eb9767',.198,.625,Coat_Weight=.45)
 lapis=mat('Jewel • ocean stone','234443',.289,.27,Coat_Weight=.445)
 pearl=mat('Seed pearl','e3c9a5',.331,.2)
 centre=B.point(0.,.756,.00691)
 # Local +Z looks away from the cloth and slightly up.
 with g.xf(centre,qq(X,61.),.000928):
  g.lathe((0,0,0),[(24,-5.1),(26,-3.8),(27,-2.8),(27,.3),(26.4,1.5),(25,1.9),(24,1.5),(22,1.2),(20,2.31),(19.6,2.27),(18.7,1.26),(8.2,1.3),(8.2,2.34),(7.48,2.39),(7.2,2.926),(5,4.312)],[a.black,a.old,a.old,a.gold,a.old,a.black,a.old,a.gold,a.old,a.black,enamel,a.gold,a.old,a.gold,moon],82)
  g.oval((0.,0.,3.48),(5.9,5.9,4.1),lapis,36,11)
  for j in range(12):
   with g.xf(r=j*tau/12.):
    g.oval((13.48,0,1.182),(4.21,2.74,2.05),a.gold,18,7)
    g.oval((14.1,0,2.782),(2.173,1.56,1.76),sun if j%3==1 else moon,18,7)
    g.oval((22.67,0,1.525),1.26,a.old if j%2 else pearl,16,6)
    g.oval((19.27,4.23,1.114),.91,moon,10,5)
  for j in range(78):
   v=j*tau/78.
   g.oval((25.1*sin(v),25.1*cos(v),1.862),.771,a.gold,9,5)
 # Fine hanging chains with individual cuffs and drop beads.
 for j in range(-2,3):
  z0=.7463+.0038*(j/2.)**2
  coords=[]
  for i in range(68):
   t=i/67
   z=z0-t*(.046-.0064*abs(j))
   x=.0048*j+.00111*sin(2.38*t+j*.56)*sin(t*pi)
   p=B.front(x,z,.00474+.00081*sin(pi*t))
   p.y-=.007*step(t,.317,.0)
   coords.append(p)
   if i%6==1:g.oval(p,.001108,a.old,12,6)
   if i in (19,32,54):g.oval(p,(.00173,.00168,.0026),moon if j%2 else pearl,17,6)
  g.rope(coords,.00052,a.gold,7)
  g.oval(coords[-1],(.00253,.0024,.00401),lapis if j%2 else enamel,16,7)
 applied(a,g,'Chest')


def bell(a,S,s,make):
 # The beautifully heavy bias hem is backed in mulberry silk.
 pairs=[(-.286,.011),(-.25,.024),(-.192,.033),(-.122,.039),(-.023,.046),(.082,.048),(.196,.048),(.34,.044),(.531,.041),(.631,.042),(.774,.044),(.919,.045),(1.,.0475),(1.093,.051),(1.183,.052),(1.257,.052),(1.324,.052),(1.412,.055),(1.487,.057),(1.524,.058),(1.549,.0578),(1.563,.058),(1.57,.058),(1.584,.058),(1.594,.058)]
 ob=make('Dalmatic • sleeve',*[list(x) for x in zip(*pairs)],[a.turned,a.turning,a.border],{21:1,22:2,23:1},fold=.00377)
 for m in ob.modifiers:
  if m.type=='SOLIDIFY':m.thickness=.0043
 # Lift the upper edge at the forearm so the dorsal surface of the wrist is bare.
 # The lower angle supports the hanging velvet.
 n=len(ob.data.vertices)//len(pairs)
 for i,vert in enumerate(ob.data.vertices):
  t,r=pairs[i//n]
  p=vert.co
  if t<.51:
   delta=1-step(t,-.091,.477)
   p.x-=s*.0033*a.H*delta
   p.z-=.0066*a.H*delta
  if t<1.12:continue
  b=step(t,1.12,1.57)
  k=(i%n)/n*tau
  q,el=a.j0('lowerarm01.'+S),a.j0('wrist.'+S)
  axis=(el-q).normalized()
  rest=q.lerp(el,t-1.)
  p-=axis*(.057*a.H*b*max(0.,cos(k))**2)
  p+=axis*(.013*a.H*b*max(0.,-cos(k))**3)
  p+=V((0.,.0281*b*max(0.,-cos(k))**2,-.0102*b))*a.H

def court(a):
 dress(a,'envoy')
 a.coat=velvet(a)
 a.border=mat('The Senator • gimp','97794a',.463,.367,Anisotropic=.324)
 a.turning=fabric('544023','silk')
 a.old=mat('The Senator • undergold','906549',.343,.754)
 a.ribbon=satin(a)
 a.wine=fabric('36152a','silk')
 a.turned=a.coat
 a.strap=surface('Court • kid','3c2924',.442,.028,'brown_leather',.31,.377,.000281,locked=True)
 a.bodice=B=Court(a)
 for s,S in SIDES:
  sleever(a,S,s)
  trousers(a,S,s)
 options=sc().get('Variant','').split('+')
 if 'ballast' in options:
  from atelier.hearth import cope,veil
  cope(a,B)
  if 'barehead' not in options:veil(a,B)

