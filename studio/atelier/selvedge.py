"""Shaak Ti • the long court dress. Layers are separate pieces, cut for
the head tails at the standing neckline. The train has a heavy centre field
of laid thread and two lighter, woven facings. The seated copy uses a
separate panel worked to the length of the lap, with the same goldwork."""
from atelier.cutter import *
from atelier.flow import press
from atelier.fittings import boots
from math import exp

def goldwork():
 name='Court • laid gilt on rough crimson'
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,'9e6043')
 c=g.node('Attribute',attribute_name='cut').outputs['Vector']
 loom=g.node('Attribute',attribute_name='loom').outputs['Vector']
 ground=g.tex(findmap('rough_linen','disp'),g.vec('MULTIPLY',c,(3.197,)*3),'Non-Color',box=True)
 linen=g.wire(g.node('RGBToBW'),ground)
 grain=g.noise(c,1451,2.1,.61,.146)
 mottled=g.noise(c,47,3.1,.651)
 high,wire,twill=g.xyz(g.tex(AS/'cast/Compasses.png',loom,'Non-Color').outputs[0])
 dye=g.tint('924429',g.add(g.mul(linen,.844),g.mul(mottled,.441),.305))
 sun=g.mix('ab6633','efc778',g.mul(g.madd(twill,.537,.67),g.map(wire,.24,.819,.12,.986)))
 col=g.mix(dye,sun,g.map(wire,.074,.689,0.,1.))
 col=g.tint(col,g.mul(g.madd(grain,.441,.779),g.madd(high,.364,.735)))
 metal=g.map(wire,.0,.842,.059,.764)
 rough=g.add(g.madd(wire,-.224,.495),g.mul(grain,.073),g.madd(twill,.082,-.041))
 norm=g.bump(grain,.000139,.291)
 norm=g.bump(linen,.000484,.473,norm)
 norm=g.bump(high,.00119,.913,norm)
 g.result(g.bsdf(col,rough,metal,norm,Sheen_Weight=.121,Sheen_Tint='f2d8b6',Sheen_Roughness=.632,Specular_IOR_Level=.271,Anisotropic=.466,Anisotropic_Rotation=g.mul(.209,twill)))
 return m

class Bodice9(Bodice):
 def ripple(self,t,z):
  d=z-self.mid
  gather=.00168*sin(132*d+1.11*sin(t*3.17+9*d)+5*t+.533*sin(t*9.+3.3*d))
  bias=.00072*sin(232*d+.627*sin(6*t-4.1*d)+8*t)
  return .424*super().ripple(t,z)+step(d,.019,.071)*step(d,.247,.178)*(gather+bias)
 def make(self):
  a=self.a;H=self.H;d=self.d
  self.mid=.5947+.64*d
  top=self.top;dt=self.mid
  self.curve=[(dt-.043,.089,.068,-.012),(dt,.083,.063,-.015),(.645+d,.08,.062,-.018),(.668+d,.083,.065,-.019),(.696+d,.094,.07,-.021),(.717+d,.098,.076,-.022),(.735+d,.102,.079,-.021),(.75+d,.106,.075,-.017),(.775+d,.109,.069,-.015),(.798+d,.117,.064,-.009),(.82+d,.107,.06,-.009),(.833+d,.074,.049,self.cy),(.844+d,.046,.042,self.cy),(top,.037,.036,self.cy),(top+.006,.037,.036,self.cy),(top+.01,.038,.037,self.cy),(top+.012,.037,.036,self.cy)]
  # Silken underbodice and inset yoke, joined just below the collarbones.
  N=140 if a.lod<2 else 64
  rows=[];wt=[]
  for z in np.r_[np.linspace(dt-.022,top-.018,63),np.array([-.017,-.012,-.006,-.004,.0,.003,.006,.008,.009,.011,.012])+top]:
   row=[]
   for t in np.linspace(-pi,pi,N,endpoint=False):
    zz=z+(.011*cos(2*t-.21)+.0021*sin(t*3.)) *exp(-((z-d-.791)/.031)**2)
    row.append(self.point(t,zz));wt.append(self.weight(zz))
   rows.append(row)
  surfaceloft(a,'Robes • russet empire dress',rows,[a.coat,a.under,a.linen,a.trim],weights=wt,wrap=True,thick=.0031,sections=lambda i,j:3 if i in (50,52,68,70,72) else 1 if i>51 else 2 if i==51 else 0)
  # Seven broad gathers. An off-axis fold, swallowed by the left side seam.
  for j in range(7):
   rows=[];wt=[]
   for r in (0.,.09,.22,.351,.726,.918,1.):
    row=[]
    for t in np.linspace(-pi,pi,N,endpoint=False):
     drop=.0027*cos(4*t-.35*j)+.008*sin(t*1.72+.27*j)+.0036*sin(.13*j+t)
     z=dt+.033+.02134*j+.0106*r+drop
     p=self.point(t,z,.00037+.00176*sin(r*2.87))
     row.append(p);wt.append(self.weight(z))
    rows.append(row)
   surfaceloft(a,'Robes • eased tucks',rows,a.coat,weights=wt,wrap=True,thick=.00131)
  self.obi()
  for s in (-1,1):self.jabot(s)
 def obi(self):
  a=self.a;n=129
  rows=[];wt=[]
  for r in np.r_[0.,.019,.034,.062,.081,np.linspace(.127,.857,16),.912,.935,.961,.978,1.]:
   row=[]
   for t in np.linspace(-pi,pi,n,endpoint=False):
    z=self.mid-.027+.064*r-.00777*cos(t+.23)+.00217*sin(3*t+1.1)
    rx=.0983+.00211*sin(r*18+.52*sin(t*2.33))+.0041*cos(r*tau)
    ry=.0903+.0013*cos(r*29.+sin(t))+.0023*cos(r*tau)
    row.append(V((rx*sin(t),-.014-ry*cos(t),z))*self.H)
    wt.append(self.weight(z))
   rows.append(row)
  lay(a,'Sash • hand burnished edges',rows,[a.obi,a.trim,a.band,a.stripe],weights=wt,wrap=True,gauge=.0048,sideways=True,period=.514,
   sections=lambda i,k:2 if i in (1,23) else 1 if i in (0,2,22,24) else 3 if i in (4,5,19,20) else 0)
 def jabot(self,s):
  a=self.a;rows=[];wt=[];n=53
  for j,f in enumerate(np.linspace(0.,1.,64)):
   row=[]
   for k,u in enumerate(np.linspace(-1.,1.,n)):
    z=self.mid-.028+f*(.225+.014*u)
    ang=s*(.756+.248*f+.111*sin(4.*f)+u*(.213+.082*f))
    offset=.0078+.019*step(f,.612,.165)+.00135*sin(u*7.-4.*f)+.00167*sin(u*12.+f)
    p=self.point(ang,z,offset)
    row.append(p);wt.append(self.weight(z))
   rows.append(row)
  lay(a,'Robes • rolled facing',rows,[a.lapel,a.edge,a.linen,a.trim],weights=wt,rev=s<0,
      sections=lambda i,j:3 if j in (1,n-3) else 1 if j in (0,2,4,6,n-5,n-2) else 2 if j in (8,9) else 0)
def habit(a):
 dress(a,'ochre')
 a.formal=True
 salver(a,'Court',('522d24','955f3f','875033','b37941','482820'),('silk','linen','silk','braid','linen'))
 a.under=fabric('542b25','silk')
 a.obi=fabric('704029','jacquard')
 a.stripe=fabric('925831','braid')
 a.lapel=fabric('976344','jacquard');a.edge=fabric('593223')
 a.stole=goldwork()
 a.cord=fabric('c18247','silk')
 a.hem=fabric('774437','silk')
 a.bodice=B=Bodice9(a)
 for s,S in SIDES:
  sleever(a,S,s)
  trousers(a,S,s);boots(a,S,s)
 if a.form=='stand':train(a,B)
 capelet(a,B)
 if a.form=='stand' and 'runoff' in sc().get('Variant','').split('+'):
  from atelier.riverbank import carry
  carry(a)

def sleeve(a,S,s,one):
 # Under-sleeve finishes with two stripes of copper pickwork.
 chart=[(-.184,.016),(-.122,.022),(-.055,.03),(.072,.036),(.189,.036),(.337,.034),(.48,.035),(.67,.031),(.809,.03),(.887,.03),(.92,.029),(.974,.027),(1.,.027),(1.055,.028),(1.12,.029),(1.25,.028),(1.56,.024),(1.687,.022),(1.817,.021),(1.873,.02),(1.921,.021),(1.944,.021),(1.978,.021),(1.995,.021),(2.,.021)]
 one('Robes • narrow',*[list(v) for v in zip(*chart)],[a.under,a.band,a.obi],{18:2,19:1,21:2,23:1},fold=.00194)
 # Gather above the elbow and a long bias cut at the outer cuff.
 tvals=np.r_[np.linspace(-.212,.736,26),np.linspace(.758,1.294,26),np.linspace(1.32,1.718,18),[1.741,1.758,1.767,1.792,1.806,1.842,1.883,1.897,1.907,1.913,1.922]]
 r=np.interp(tvals,[-.212,-.169,-.127,-.034,.097,.32,.64,.89,1.,1.141,1.378,1.481,1.745,1.922],[.014,.026,.038,.044,.045,.048,.047,.041,.039,.044,.05,.054,.061,.069])
 if a.form=='chair':r*=.878-.106*step(.513,0.,1.)
 elif 'riverbed' in sc().get('Variant','').split('+'):
  # Leave an inset at the inner end of the sleeve. The seam nests
  # below the inner fold of the cape even when the wrist comes forward.
  r*=.837+.163*np.clip((tvals+.031)*3.41,0,1)
 splits={71:2,73:1,74:3,75:1,76:2,78:1,79:3}
 ob=one('Robes • bishop sleeve',tvals,r,[a.mantle,a.edge,a.obi,a.trim],splits,fold=.0032)
 n=len(ob.data.vertices)//len(tvals);M=ob.data
 co=np.array([v.co for v in M.vertices]).reshape(-1,n,3)
 mid=co.mean(1,keepdims=True)
 v=co-mid;phi=np.linspace(0,tau,n,endpoint=False)[None,:]
 t=tvals[:,None]
 factor=(1.+np.exp(-((t-.512)/.206)**2)*(.092*np.sin(45*t+1.12*np.cos(phi*3.17))+.066*np.sin(61*t+4*phi)))
 co=mid+factor[:,:,None]*v
 # A narrow gusset over the thumb. Drop the outer edge farther than the inner one.
 free=np.clip(.5-.51*np.cos(phi*1.-.296),0.,1.)*np.clip((t-1.082)/.843,0,1)**1.77
 arm=a.j0('wrist.'+S)-a.j0('lowerarm01.'+S)
 arm.normalize()
 co+=free[:,:,None]*np.array(arm)*(.016 if a.form=='chair' else .071)
 co[:,:,2]-=free*(.018 if a.form=='chair' else .043)
 co[:,:,1]+=free*(.013 if a.form=='chair' else .037)
 M.vertices.foreach_set('co',co.astype('f').ravel());M.update()
 M.attributes['cut'].data.foreach_set('vector',co.astype('f').ravel())

def train(a,B):
 H=a.H;dt=B.mid
 def place(t,z,l):
  u=sat((dt-z)/.574);y=step(u,-.008,.213)
  bell=(.391*u+.296*u*u+.313*u**6)
  r=.086+.025*y+.127*bell
  d=.071+.019*y+.119*bell
  phi=t+.066*cos(3*t+.497)+.011*sin(13.*t+3.3*u)+.021*u*sin(t*6.-1.3*u)
  f=1.1*sin(phi*13.-2.*u)+.518*sin(phi*27.+1.4*u)+.268*cos(42*phi+3*u)+.224*sin(4*t+27*u)
  f-=.76*max(0.,cos(21*phi+.89*u))**5
  fold=f*(.0029+.0031*u+.0081*u*u)+.0012*sin(t*43-1.7)*(.5+.5*u)
  # A lower flounce of closely set inverted box pleats.
  tuck=.0076*(1.17*cos(t*47+u*1.33)-.371*cos(t*94.+u*2.66))*step(u,.471,.984)
  if not l:fold+=tuck
  w=fold+(.0129+.0153*u+.0034*y)*l
  w-=.0081*l*step(u,.136,.029)
  # The silk lining settles first, the outside pivots further back.
  x=(r+w)*sin(t)
  y=-.012+.004*u-(d+w)*cos(t)+.093*step(cos(t),-.119,-.879)*u**2.8
  return V((x,y,z))*H,foldweight(z,dt,t)
 def hem(t):return .0021*cos(5*t+.447)+.0019*sin(t*12+.949)+.0011*sin(34*t-2.31)
 for l,n,ma,name in [(0,235 if not a.lod else 151,a.hem,'forty-seven box pleats'),(1,177 if not a.lod else 115,a.mantle,'open train')]:
  rows=[];w=[]
  for f in np.r_[np.linspace(0.,.919,62),.949,.966,.972,.978,.988,.992,.995,1.]:
   slit=.512+.175*f+.117*sin(pi*f*1.17)+.08*step(f,.81,1.)
   row=[]
   for t in np.linspace(slit*l,tau-l*slit,n,endpoint=bool(l)):
    end=.0203+hem(t)-.0047*step(cos(t),-.2,-1.)
    if l:end+=.0257+.043*step(cos(t),-.84,.731)+.029*step(cos(t),.68,.92)
    z=lerp(dt+.01,end,f)
    p,k=place(t,z,l);row.append(p);w.append(k)
   rows.append(row)
  def section(i,j):
   if i in (64,68):return 2
   if l:
    a0=min(j,n-2-j)
    if a0 in (0,1,7):return 1
    if a0==2:return 3
    if a0 in (3,4,5,6):return 2
   return 0
  ob=surfaceloft(a,'Skirt • '+name,rows,[ma,a.edge,a.lapel,a.cord],weights=w,wrap=not l,rev=True,thick=.00326,sections=section)
  press(a,ob,n,l)
 # The panel opens towards the hem. Centre the large motif at knee height.
 rows=[];wt=[];n=45
 for f in np.r_[np.linspace(0.,.965,87),.982,.99,.994,.997,1.]:
  row=[]
  for col in np.linspace(-1.,1.,n):
   t=(.545-.127*f)*col
   z=lerp(dt-.006,.095+.0113*col**2+.0091*abs(col)**8,f)
   p,k=place(t,z,.53)
   p.y-=H*(.007*step(f,.051,.226)+.0011*sin(1.63*f+col*8.3))
   p.y+=H*.0004*step(f,.092,.021)
   p.y-=H*.0031*step(f,.007,.051)
   row.append(p);wt.append(k)
  rows.append(row)
 ob=lay(a,'Skirt • doubled escutcheon',rows,[a.stole,a.trim,a.cord],weights=wt,period=.431,delta=.169,gauge=.00372,rev=True,sections=lambda i,j:2 if i in (88,90) else 1 if j in (0,n-2) or i==89 else 0)
 press(a,ob,n,2)
def lap(a,pat):
 from cast.seated import pressed
 U=np.linspace(-1.,1.,53)[None,:];T=np.linspace(0.,.889,95)[:,None]
 cloth=pat.point(.336*U*(1+.136*T),T,2.197)
 o=pressed(a,'Fall • court panel',cloth,[a.stole,a.edge,a.cord],lambda i,j:1 if j in (0,51) else 2 if i in (88,91) else 0,False,thick=.00241)
 arc=np.linalg.norm(cloth[1:]-cloth[:-1],axis=-1).mean(axis=1)
 uv=np.stack((*np.meshgrid(np.linspace(0.,1.,53),np.r_[0.,arc.cumsum()]/.431+.169),np.zeros(cloth.shape[:2])),2)
 attr(o,'loom','FLOAT_VECTOR','POINT',uv)
def capelet(a,B):
 # Shoulder cloth folded diagonally back over a plain raised collar.
 H=a.H;N=178 if a.lod<2 else 78;top=B.top
 rows=[];wt=[]
 coords=np.r_[0.,.005,.014,.026,.044,np.linspace(.069,.907,69),.92,.937,.944,.96,.967,.972,.986,.992,.999,1.]
 for q in coords:
  row=[]
  for t in np.linspace(-pi,pi,N,endpoint=False):
   sn,cs=sin(t),cos(t);front=step(cs,.0,.969);back=step(cs,.0,-.966)
   # Warp gathered towards two hidden buckles. The apex of each
   # shoulder remains free of the horizontal ridge near the neckline.
   n=q**.76
   phi=5.2*q+.844*(abs(sn)-.5)+.32*sin(t*2.+q*.972)+.213*cos(t*7.)+.086*sin(13*t+q*7.2)
   w=step(q,.012,.224)*step(q,1.019,.92)
   fold=(.0043*sin(phi*tau)+.0018*cos(phi*tau*2+.528)-.0014*cos(phi*tau*3.1))*(.6+abs(sn))*.669*w
   notch=.024*sin(3*t+.46)+.017*cos(6*t+1.34)+.008*sin(4*t+.51*q)
   shoulder=sin(q*pi*.639)
   x=(.039+(.132-.041*abs(cs)**2)*shoulder+.923*fold)*sn
   d=.039+(.045+.019*front)*n+.019*shoulder+.94*fold
   y=lerp(B.cy,-.012-.011*front,q)-d*cs
   z=top+.019-q**1.267*(.139+.022*back-.037*front+.77*notch)
   z+=.449*fold+.0031*sin(t*11+.213*q)*w
   # Cut away a shallow crescent under the jaw and around the full
   # width of the nape. Leave the under-robe visible through this cut.
   z-=(.031-.011*back)*step(q,.884,.0)+.033*front**1.4*step(q,.946,.25)
   cap=exp(-((abs(sn)-.53)/.28)**2)
   y+=.014*cap*step(q,.0,.248)*cs
   y-=.004*back*cs
   # Fit the lining to the rounded shoulder and the reinforcement over the nape.
   rx,dr,cy=B.section(z)
   nx=x/rx;ny=(y-cy)/dr
   radius=sqrt(nx*nx+ny*ny)
   amount=max(0.,1.108-radius)+.017*exp(-((radius-1.108)/.047)**2)
   x+=amount*rx*nx/max(.06,radius)
   y+=amount*dr*ny/max(.06,radius)
   z-=.022*cap*w
   z-=.009*back*n
   y+=cap*max(0.,cs)*.012*step(q,.04,.438)
   z+=.0083*sin(4*t+2.*q)*w
   z-=.0046*w*abs(sn)*sin(t*6.-1.33)*q
   p=V((x,y,z))*H
   row.append(p)
   side='L' if sn>0 else 'R'
   wt.append(linear_combo('Chest','Arm.'+side,step(q,.231,1.)*.289*step(abs(sn),.69,1.)))
  rows.append(row)
 def section(i,j):
  if i in (1,75,81):return 2
  if i in (0,3,76,77,79,82):return 1
  if i in (78,80):return 3
  return 0
 ob=lay(a,'Robes • pleated shoulder cape',rows,[a.mantle,a.edge,a.lapel,a.obi],weights=wt,wrap=True,rev=True,gauge=.00311,sections=section)
 if 'riverbed' in sc().get('Variant','').split('+'):
  from atelier.shoulder import stretch
  stretch(a,ob,N)
