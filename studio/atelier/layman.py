"""Waistcoat, cap sleeves and split outer habit of the older instructors.
An outward crease over the shoulder, paired darts and a turned-back
right-hand panel. The back is one piece, held down by the obi."""
from atelier.cutter import *
from atelier.voyage import Habit
from atelier.fittings import hanger,boots
from atelier.flow import press
from math import exp
def schoolmaster(a):
 from atelier.voyage import cowl
 dress(a,'rest')
 tutor=a.edition==24
 if tutor:
  shades=('50282a','413033','542626','4a2a23','382026')
  hide='582f1b';edging='3e2022';body='572829';thread='734138'
 else:
  shades=('472923','512d24','321d1e','b48d62','341e1c')
  hide='593221';edging='291917';body='351e1a';thread='503227'
 salver(a,'Office',shades,('linen','linen','linen','linen','linen'))
 a.strap=surface('Hide • backstay / '+hide,hide,.482,.025,'brown_leather',.186,.573,.000581,variation=.18,locked=True)
 a.collar=fabric('2e2120' if tutor else '5b3928')
 a.stitch=a.thread=fabric(thread);a.dark=a.hems=fabric(edging);a.turn=a.stripe=a.dark
 a.faces=fabric(body)
 a.bodice=B=Yoke(a)
 if not tutor:cowl(a,B)
 band(a,B)
 # Ease the end of the collar into the yoke and close the last width inside the sash.
 for ob in a.co.objects:
  if ob.type!='MESH' or not any(x in ob.name for x in ('Crossed silk','Facings • warp','Shirt • grain','Waist leather','Wound sash','College • joined')):continue
  for v in ob.data.vertices:
   p=v.co
   if 'Waist' in ob.name:continue
   if 'Wound' in ob.name:
    k=step(p.z/a.H,B.mid-.011,B.mid-.035)
    p.x*=1.-.19*k
    p.y*=1.-.186*k
    p.z+=k*.0041*a.H
    continue
   h=step(p.z/a.H,.792+B.d,.839+B.d)
   p.z-=a.H*h*step(abs(p.x)/a.H,.021,.045)*step(p.y/a.H,-.024,-.078)*.0121
   p.z=max(p.z,(B.mid-.008)*a.H)
   k=step(p.z/a.H,B.mid+.034,B.mid+.004)
   p.x*=1.-.069*k;p.y*=1.-.059*k
 keep=a.trim
 a.trim=fabric('3e3a32' if tutor else '493634')
 for si,S in SIDES:
  sleever(a,S,si)
  trousers(a,S,si)
  boots(a,S,si)
 a.trim=keep
 if a.form=='stand':
  skirting(a,B)
  hanger(a,B)
class Yoke(Habit):
 def gorge(self):pass
 def facing(self,s):
  a=self.a;H=a.H;d=self.d
  n=39 if a.lod<2 else 25
  rows=[];weights=[]
  for v in np.linspace(0.,1.,63):
   row=[]
   for u in np.linspace(0.,1.,n):
    edge=(.0014*exp(-((u-.069)/.032)**2)+.0016*exp(-((u-.947)/.025)**2))
    folds=(.0031*sin(11.*u+4.*v-.913*s)+.00074*cos(26.7*u-5.6*v+1.73*s)+.00141*sin(19.1*u+4.8*v))
    folds+=.00257*sin(39.5*v+7.51*u+.821*s)*step(v,.369,.092)*step(v,.0,.143)
    height=.0173+.0091*step(u,.832,.148)+edge+folds
    height*=.322+.678*step(v,.0,.173)
    z=lerp(self.mid+.006,.807+d+.0087*u,v)+.0017*cos(11.8*u+3.*v)
    inner=.016+.0223*step(v,.414,.986)
    outer=.0861+.0474*step(v,.188,.975)
    wid=lerp(inner,outer,u)
    r,r2,y=self.section(z)
    t=asin(min(wid/(r+height),.918))
    p=self.point(t*s,z,height)
    nudge=step(u,.493,.923)*step(v,.277,.799)
    p.x=s*H*wid
    p.y-=H*(.0423*nudge+.0046*sin(pi*u)*step(v,.467,.932))
    p.y+=.00217*H*sin(8.31*v+u*17.-s*.77)*step(v,.093,.372)
    p.z-=H*step(v,.737,.959)*(.0091*step(u,.491,.023)+.0091*step(u,.246,.962))
    row.append(p);weights.append(self.weight(z))
   rows.append(row)
  first=rows[-1]
  for v in np.linspace(0.,1.,39)[1:]:
   row=[]
   for j,p in enumerate(first):
    u=j/(n-1)
    k=sin(pi*v)
    crest=.0353+.0036*cos(4.71*u-2.53*v+s)+.00294*sin(14.*u+2.13*v+s)
    ridge=-.0081*step(u,.343,1.)
    q=V(((.046+.0871*u)*s,.0635-.0143*u+.0024*cos(14*u+3*v+s),.799+d-.0093*u))*H
    w=p.lerp(q,step(v,-.091,1.098))
    w.z+=H*(crest+ridge)*k
    w.x+=H*s*(.0031+.0041*u)*k
    w.y+=H*.0024*cos(9.*v+8.*u)*k
    row.append(w);weights.append({'Chest':1})
   rows.append(row)
  back=rows[-1]
  for v in np.linspace(.012,1.,52):
   row=[]
   for j,p in enumerate(back):
    u=j/(n-1)
    z=lerp(.799+d-.0093*u,self.mid+.006,v)
    q=self.point(s*(pi-lerp(.052,1.457,u)),z,.0141+.0033*cos(11.72*u+3.92*v+s))
    q=q.lerp(V((p.x,p.y,z*H)),step(v,.693,.0))
    row.append(q);weights.append(self.weight(z))
   rows.append(row)
  patch=np.array(rows)
  profile=np.arange(len(rows))[:,None,None]
  hard=.61+(.965-.61)*np.exp(-((profile-62)/7.)**2)
  for t in range(13):
   patch[1:-1]+=hard[1:-1]*(patch[:-2]+patch[2:]-2.*patch[1:-1])*.326
  rows=[[V(p) for p in row] for row in patch]
  surfaceloft(a,'College • joined stole '+str(s),rows,[a.faces,a.hems,a.stitch],thick=.00398,weights=weights,rev=s<0,sections=lambda i,j:1 if j in (0,n-2) else 2 if j in (2,n-4) else 0)

def skirting(a,B):
 cin=a.edition==24
 for layer in (0,1):
  n=173 if not a.lod else 94
  rows=[];W=[]
  for v in np.r_[0.,.011,np.linspace(.023,.959,43),.972,.982,.992,1.]:
   row=[]
   opening=(.018+.0371*v if cin else .591+.2141*v)
   for j in range(n):
    t=lerp(opening,tau-opening,j/(n-1)) if layer else tau*j/n
    k=step(v,.012,.447)
    h=(.349 if cin else .339)+.0111*cos(t+.758)+.0042*sin(t*8.21+.177)
    h+=.018*(1-layer)
    if not cin:h-=.0176*step(cos(t),.3,-.871)
    z=lerp(B.mid+.012,h,v)
    adj=t+.047*sin(t*4.+v*.66)+.031*cos(t*6.-1.31*v)
    fl=(.61*cos(12.*adj-1.85*v)+.443*sin(19.*adj+1.38*v)+.266*sin(26.*adj+1.374*v)+.13*sin(41.*adj))
    dr=(.0041+.00481*v)*fl+layer*(.0043+.0081*k)
    dr+=.0031*cos(t*4.81+21.*v)*step(v,.217,.01)
    x=(.1+.024*k+.011*v+dr)*sin(t)
    y=-.011-(.082+.023*k+.009*v+dr)*cos(t)
    row.append(V((x,y,z))*a.H);W.append(foldweight(z,B.mid,t))
   rows.append(row)
  mats=[a.faces if layer else a.band,a.dark if layer else a.band,a.stitch if layer else a.band]
  ob=surfaceloft(a,'Travel • lower widths' if layer else 'Travel • lining',rows,mats,weights=W,rev=True,wrap=not layer,thick=.0031,sections=lambda i,j:1 if j in (0,n-2) or i==len(rows)-2 else 2 if j in (2,n-4) or i==len(rows)-4 else 0)
  press(a,ob,n,layer)

def under(a,S,s,one):
 H=a.H
 cin=a.edition==24
 chart=[(-.233,.0042),(-.195,.018),(-.157,.028),(-.092,.039),(-.014,.044),(.037,.046),(.133,.047),(.26,.046),(.365,.045),(.442,.048),(.571,.047),(.639,.046),(.763,.044),(.819,.045),(.907,.043),(.939,.042),(.977,.043),(1.045,.043),(1.114,.042),(1.176,.043),(1.244,.046),(1.269,.045),(1.307,.039),(1.344,.032),(1.406,.03)]
 if cin:
  chart=[(t,r*.953) for t,r in chart[:13]]+[(.791,.042),(.817,.043),(.834,.043),(.841,.043),(.862,.043),(.871,.043),(.875,.043)]
  one('Shirt • flexible bend',(.57,.74,.9,1.,1.08,1.211,1.304,1.388),(.028,.031,.03,.032,.032,.031,.029,.029),[a.collar],{},fold=.0023)
 x,r=zip(*chart)
 ob=one('College • blouse',x,r,[a.coat if cin else a.band,a.dark,a.stitch],{len(x)-2:1,len(x)-4:2} if cin else {},fold=.00377)
 n=len(ob.data.vertices)//len(chart)
 for j,v in enumerate(ob.data.vertices):
  t=x[j//n];h=step(t,.491,-.136)
  p=v.co
  p.x+=s*H*.0083*h
  p.z-=H*(.0133 if cin else .0191)*h
  p.x-=s*H*.0041*h
  p.y+=H*.0062*h
  p.y+=H*(.00432*cos(7.82*t+.831*j/n)+.0023*cos(4.7*t+tau*j/n))*step(t,.136,.726)
 if not cin:
  from atelier.command import brace
  brace(a,S,s)
  if a.form=='chair':
   o=next(ob for ob in a.co.objects if ('Right • ridged' if s<0 else 'Left • stitched') in ob.name)
   e=a.j0('lowerarm01.'+S);w=a.j0('wrist.'+S);d=(w-e).normalized()
   for v in o.data.vertices:
    p=v.co;f=(p-e).dot(d)/(w-e).length;v.co=e.lerp(w,f).lerp(p,.878)
 else:stays(a,S,s)
def stays(a,S,s):
 from atelier.command import patina
 H=a.H;e=a.j0('lowerarm01.'+S);w=a.j0('wrist.'+S)
 axis=(w-e).normalized();L=(w-e).length/H
 y=axis.cross(V((0.,-1.,0.))).normalized();x=y.cross(axis).normalized()
 u=M((x,y,axis)).transposed().to_quaternion()
 g=a.group('Temple • watch bracer',.00063)
 ivory=patina(True,1)
 oxide=surface('Red ochre • watch','862727',.4,.16,repeat=.216,bump=.00051)
 with g.xf(e,u,H):
  def radius(t):return .025+.0117*step(t,.994,.388)+.0021*cos(t*4.-3.)
  sect=[(.167,.0001),(.186,.0013),(.214,.0017),(.237,.0038),(.266,.0027),(.301,.0011),(.362,.001),(.483,.001),(.52,.0007),(.869,.00041),(.931,.0017),(.949,.0028),(.966,.0012),(.994,-.0011),(1.016,-.0012)]
  g.lathe((0.,0.,0.),[(radius(t)+r,t*L) for t,r in sect],[a.collar,ivory,ivory,ivory,ivory,ivory,ivory,ivory,ivory,ivory,ivory,a.hems,a.collar,a.collar],52)
  for t in (.226,.885,.914):g.hoop((0,0,L*t),radius(t)+.00147,.00138,ivory if t==.226 else a.hems,48,7)
  # Regiment seal set into the bracer; the centre is a black enamel pupil.
  with g.xf((.0396,0,L*.414),r=(0,pi/2+.106,0)):
   g.cyl((0,0,0),.015,.0024,ivory,40);g.hoop((0,0,.0013),.013,.00099,oxide,42,7)
   g.cyl((0,0,.00134),.005,.00088,oxide,28)
   g.cyl((0,0,.00177),.0026,.00089,a.black,22)
   for i in range(6):
    with g.xf(r=tau*i/6):g.block((0,.009,.00139),(.003,.006,.00097),oxide)
  with g.xf((.0348,0,L*.694),r=(0,-.144,0)):
   g.rounded((0,0,0),(.0061,.019,.037),.002,ivory,'YZ')
   for i in range(4):g.rounded((.00291,0,(i-1.5)*.0071),(.0013,.012,.00361),.00093,a.black,'YZ')
 applied(a,g,'Sleeve.'+S)

def band(a,B):
 # Low shaped stand following the neck, front ends turned beneath the wrap.
 rows=[];h=B.top;H=a.H
 n=99 if not a.lod else 61
 for f in [0.,.014,.031,.061,.101,.131,.213,.311,.52,.721,.791,.836,.87,.899,.936,.968,.989,1.]:
  row=[]
  for t in np.linspace(.0,tau,n):
   u=cos(t)
   m=step(u,.282,1.)
   x=sin(t)*lerp(.057,.043,f)
   y=B.cy-.003-u*lerp(.057,.046,f)
   y-=.0203*m*(1.-f)+.00171*sin(11*t+.922*f)
   z=h+lerp(-.037,.006,f)-.041*m+.0021*cos(6*t+1.11*f)
   v=B.point(t,z,.00251+.00077*sin(11.*f))
   p=v.lerp(V((x,y,z))*H,.86*step(f,.01,.826))
   row.append(p)
  rows.append(row)
 surfaceloft(a,'Collar • bound',rows,[a.linen,a.hems,a.stitch],thick=.0042,bone='Chest',sections=lambda i,j:1 if i in (0,12,15,16) else 2 if i==13 else 0)

