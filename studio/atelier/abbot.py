"""Cloth for the Kel Dor councillor. Rolled neck of fine linen.
Oxblood over a cinnamon binding, long grain down the front."""
from atelier.cutter import *
from atelier.fittings import boots
from atelier.flow import press
from math import exp
def vest(a):
 dress(a,'sable')
 a.coat=fabric('582c23')
 a.mantle=fabric('48221c')
 if 'leaf' in sc().get('Variant','').split('+'):
  from atelier.voyage import worsted
  a.coat=a.mantle=worsted(3)
 a.linen=fabric('ac8b66')
 a.trim=fabric('713720')
 a.band=fabric('532920')
 a.collar=fabric('b9a484')
 a.shadow=fabric('361a19')
 a.thread=fabric('9f7049')
 a.strap=surface('Kel Dor • oiled boots','492620',.421,.014,'brown_leather',.23,.541,.000411,locked=True)
 a.bodice=B=Shantung(a)
 for s,S in SIDES:
  sleever(a,S,s)
  trousers(a,S,s)
  boots(a,S,s)

 if 'leaf' in sc().get('Variant','').split('+'):
  from atelier.chasuble import leaves
  leaves(a)
class Shantung(Bodice):
 def make(self):
  a=self.a;H=a.H;d=self.d
  self.mid=.594+d*.68
  self.curve=[(z,x*(1.-.094*step(z,.667,.802)),w,cy) for z,x,w,cy in self.curve]
  n=149 if a.lod==0 else 91
  rows=[];W=[]
  # The inner shirt is visible only within the keyhole opening.
  for v in np.linspace(.0,1.,47):
   row=[]
   for t in np.linspace(0.,tau,n,endpoint=False):
    z=lerp(.677+d,self.top+.012,v)
    p=self.point(t,z,-.0059)
    p.x*=1.-.198*step(z,.789,.847)
    neck=step(z,.811+d,.853+d)
    p.y-=H*(.00381*sin(6.74*t+.41*v)*neck+.0087*neck)
    row.append(p);W.append(self.weight(z))
   rows.append(row)
  surfaceloft(a,'Robes • cambric',rows,a.linen,weights=W,wrap=True,thick=.0028)
  rows=[];W=[]
  for v in np.r_[0.,.013,.026,.038,np.linspace(.051,.941,32),.961,.978,.991,1.]:
   row=[]
   for t in np.linspace(0.,tau,n,endpoint=False):
    z=self.top+lerp(-.037,.025,v)+.0041*cos(2.*t+1.74*v)+.0019*sin(5.*t+.777*v)
    fold=.0026*cos(14.461*v+1.941*sin(t)-1.571)+.0011*sin(29.47*v-2.61*cos(t))
    roll=fold+.0052*sin(v*8.47)+.0047*sin(v*4.873)
    R=.041+.0082*v+.71*roll+.0007*sin(11*t+2*v)
    S=.046+.0021*v+.966*roll-.0031*cos(7*t-.71*v)
    row.append(V((R*sin(t),self.cy-.0081-S*cos(t),z))*H)
    W.append(linear_combo('Chest','Head',.029+.386*step(v,.394,1.)))
   rows.append(row)
  surfaceloft(a,'Robes • three turned folds',rows,[a.collar,a.linen],weights=W,wrap=True,thick=.00542,sections=lambda i,j:int(i in (0,1,len(rows)-4,len(rows)-2)))
  if a.form=='stand':self.mantle(0)
  self.mantle(1)
 def mantle(self,outer):
  a=self.a;H=a.H;d=self.d
  from cast.councildress import ease,ramp,bell
  chaired=a.form=='chair'
  # The opening at the breast continues into the centre-front break of the hem.
  n=(242 if a.lod==0 else 160 if a.lod==1 else 100) if outer else 112
  if outer:a.silk_width=n
  drape=np.r_[0.,.003,.0054,.009,.014,np.linspace(.023,.986,81),1.]
  y0=np.r_[np.linspace(self.mid+.003,.746+d,41),np.linspace(.748+d,self.top-.008,41),self.top-.005,self.top-.003]
  if chaired:drape=np.linspace(.922,1.,15)
  if not outer:y0=np.linspace(self.mid+.004,.72+d,16)
  z=np.r_[.059+(self.mid-.059)*drape,y0][:,None]-d
  T=np.linspace(0.,tau,n,endpoint=outer)[None]
  u=np.minimum(T,tau-T)
  if not outer:z+=.017*ramp(z,.244,.047)
  if chaired:z+=.019*ramp(z,.644,.552)
  v=ramp(z,.587,.058)
  fade=ramp(z,.849,.811)
  neck=ramp(z,.765,.857)
  width=ease(z,[(.02,.189),(.199,.176),(.438,.148),(.611,.122),(.707,.128),(.756,.143),(.798,.146),(.813,.138),(.829,.108),(.842,.067),(.851,.046),(.857,.037)])
  depth=ease(z,[(.02,.165),(.273,.136),(.503,.111),(.61,.099),(.689,.1),(.742,.105),(.782,.088),(.82,.077),(.835,.068),(.85,.043),(.857,.034)])
  center=ease(z,[(.022,-.013),(.44,-.01),(.625,-.017),(.718,-.02),(.815,-.011),(.851,self.cy)])
  if chaired:
   width-=(.013*ramp(z,.737,.588)+.004*ramp(z,.795,.702))
   depth-=(.017*ramp(z,.672,.58)+.0115*ramp(z,.750,.588))
   center-=.012*ramp(z,.77,.59)
  else:width-=.0047*ramp(z,.7,.554)
  shoulder=bell((z-.813)/.041)
  # The neckline rakes up to the base of the mask, with a double turned edge.
  openv=.0011+.0241*v+.388*np.maximum(.0,np.minimum(1.,(z-.735)/.102))+.419*ramp(z,.821,.857)
  angle=T+(pi-T)*(openv/pi)*outer
  angle+=.091*np.sin(7.*z+np.cos(T*2.))*ramp(z,.716,.031)*np.sin(T)**2
  S=np.sin(angle);C=np.cos(angle)
  j=angle+.041*np.sin(7.*angle-.933*v)+.071*np.cos(3.*angle+4.14*v)+.031*z
  g=.49*np.sin(11*j-1.28*v)+.371*np.cos(16.*j+2.17*v)
  g+=.397*np.cos(24.*j+1.779*z)+.199*np.cos(34.*j-2.*z)-.236*bell(np.cos(12.*j-.36*v)/.218)
  g+=.226*np.sin(8*j+np.sin(7*z)*2.51)*ramp(z,.766,.433)
  fold=g*(.0117+.0094*v-.008*neck)
  fold+=.00314*bell((u-.016)/.019)+.0021*bell((u-.194)/.041)-.0025*bell((u-.259)/.023)
  fold+=.0012*np.sin(53*angle+6.*v)*(.63+.37*np.sin(23*z+angle))
  fold+=.0035*np.cos(71.*z+4*T+np.sin(6*T))*bell((z-.666)/.074)*np.abs(S)**1.7
  fold+=.00341*np.cos(94*z+5*T+1.65*np.sin(7*T))*shoulder*abs(S)**3
  fold=fold*fade*(1.-.347*ramp(z,.71,.761))*(.686+.314*outer)
  # A lightly padded seam travels above the shoulder. From the profile
  # the seam recesses into a narrow shadow before turning down.
  high=shoulder*abs(S)**5
  p0=bell((u-1.235)/.072)*bell((z-.807)/.056)
  pad=.0041*high+.0031*p0+.0021*bell((z-.812)/.009)*high
  side=abs(S)**2
  inside=1.-outer
  x=S*(width+fold+pad-inside*.0212)
  y=center-C*(depth+fold+.012*shoulder*side-inside*.0194)
  y-=.0091*neck*ramp(z,.859,.834)*ramp(u,.622,.021)
  y+=.006*bell(u/.352)*ramp(z,.726,.799)
  y+=.0027*np.cos(49.*z-.317)*ramp(z,.028,.701)*bell((u-1.591)/.817)
  x+=.0062*np.sin(24*z-2.4)*v
  tip=.0072*np.cos(4*angle+1.76)+.00455*np.sin(7*angle)+.016*bell(u/.46)
  Z=z+d+tip*ramp(z,.181,.082)+.0031*high+.0021*pad*100.*high
  Z+=.0167*ramp(u,.014,.196)*ramp(u,.702,.239)*bell((z-.719)/.041)
  Z+=.0034*np.sin(angle*5.21+3.9*z)*ramp(z,.718,.816)*fade
  # Continuous radial pleats and full width down to a rolling hem.
  out=np.stack((x,y,Z),axis=-1)*H
  for _ in range(4):out[1:-1]+=.246*(out[:-2]+out[2:]-2.*out[1:-1])
  weights=[]
  for h,q in zip((z+d).ravel(),angle):
   if h<self.mid:weights.extend(foldweight(h,self.mid,t) for t in q)
   else:weights.extend([self.weight(h)]*n)
  def sel(i,j):
   if not outer:return 0
   k=min(j,n-2-j)
   u=(k+.5)/(n-1)*tau
   t=(z[i,0]+z[i+1,0])*.5
   if i in (1,3) and not chaired:return 1
   if u<.174 and t>.719:return 2
   return int(u<.034 or .162<u<.195 and t>.719)
  ob=surfaceloft(a,'Robes • draped' if outer else 'Robes • lining',list(out),[a.mantle if outer else a.coat,a.band,a.trim],weights=weights,wrap=not outer,thick=.00534,sections=sel)
  if not chaired:press(a,ob,n,outer+2.21)


def turn(a,S,s,one):
 H=a.H
 # open arm, a generous return under the weight of the cuff
 chart=[(-.248,.001),(-.203,.018),(-.173,.028),(-.137,.037),(-.081,.043),(-.022,.046),
 (.017,.046),(.076,.048),(.135,.05),(.232,.051),(.361,.053),(.472,.053),(.57,.054),
 (.68,.055),(.713,.055),(.764,.051),(.823,.052),(.869,.052),(.917,.055),(.951,.054),
 (.987,.054),(1.037,.056),(1.069,.053),(1.116,.054),(1.143,.056),(1.183,.057),(1.227,.056),
 (1.281,.057),(1.369,.057),(1.48,.058),(1.581,.06),(1.672,.062),(1.734,.062),(1.829,.064),
 (1.873,.067),(1.889,.067),(1.906,.066),(1.922,.066),(1.929,.066),(1.934,.066),(1.939,.066)]
 if a.form=='chair':chart=[(t,r*(1.-.161*step(t,.865,1.681))) for t,r in chart]
 x,r=zip(*[(t,r*(1.+.217*step(t,.89,1.864))) for t,r in chart])
 o=one('Robes • bishop sleeve',x,r,[a.coat,a.band,a.mantle],{35:1,38:2,39:1},fold=.00441)
 n=len(o.data.vertices)//len(x)
 a.bishop_width=n
 for j,v in enumerate(o.data.vertices):
  t=x[j//n];a0=(j%n)*tau/n
  k=step(t,.541,-.11)
  l=step(t,.933,1.873)
  p=v.co
  p.x+=s*H*(.00291*k+.00214*sin(3.17*t+3.*a0))
  p.z-=H*(.0141*k+.0138*l+.0028*l*cos(a0))
  p.y+=H*(.0061*k+.0053*sin(7.1*t+2.1*a0+s*.43)+l*(.0181 if a.form=='stand' else .0041))
   # A slightly heavier edge catches a line of sky light when the speaker lifts his hand.
 for m in o.modifiers:
  if m.type=='SOLIDIFY':m.thickness=.00443
 one('Robes • narrow under sleeve',(1.47,1.58,1.733,1.844,1.902,1.947,1.961,1.971,1.978,1.987),(.026,.027,.026,.025,.024,.024,.024,.024,.024,.024),[a.shadow,a.band],{6:1,8:1},fold=.00131)
