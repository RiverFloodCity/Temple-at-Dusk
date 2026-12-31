"""Small sizes of the temple habit. A split-lined training coat with an
applied wool neck binding for the younglings and a sleeveless outer stole
for the elder pupil. The coat geometry follows the actual rig of the child."""
from atelier.cutter import *
from atelier.flow import press
from atelier.fittings import boots
from math import exp
class Student(Bodice):
 def make(self):
  a=self.a;d=self.d;H=self.H
  a.older=big=a.edition in (13,17)
  self.mid=waist=.586+d*.647
  top=self.top
  # Additional fullness is gathered between the belt and underarm. There is
  # no high collar on the under layer. Provide a deep twin lapel in one turn.
  print('TUNIC •',a.name,self.shoulder,self.top,self.mid,self.cy,flush=True)
  self.curve=[(waist-.035,.096,.073,-.012),(waist-.005,.091,.066,-.013),(waist+.025,.093,.069,-.014),
   (.653+.73*d,.102,.073,-.017),(.691+.8*d,.101,.076,-.016),(.742+d,.103,.078,-.013),
   (.771+d,.104,.074,-.012),(.792+d,.107,.068,-.01),(.804+d,.114,.062,-.01),(.813+d,.109,.06,-.009),(.821+d,.092,.053,-.009),
   (.832+d,.072,.046,self.cy),(.84+d,.057,.041,self.cy),(.851+d,.04,.036,self.cy),(top+.001,.037,.034,self.cy),(top+.008,.039,.035,self.cy)]
  if big:
   self.curve=[(z,x*.949,y*.952,v) for z,x,y,v in self.curve]
  rows=[];weights=[]
  N=133 if a.lod<2 else 71
  heights=np.r_[np.linspace(waist-.018,top-.028,58),np.linspace(top-.025,top+(-.005 if big else .003),14)]
  for v,z0 in enumerate(heights):
   row=[]
   for t in np.linspace(-pi,pi,N,endpoint=False):
    z=z0-.009*max(0.,cos(t))**5*step(z0,top-.064,top)
    eta=cos(t)
    ripple=.0012*exp(-((abs(t)-1.902)/.152)**2)*exp(-((z-.678)/.163)**2)
    row.append(self.point(t,z,ripple))
    weights.append(self.weight(z))
   rows.append(row)
  surfaceloft(a,'Undertunic',rows,[a.coat,a.linen],weights=weights,wrap=True,thick=.0023,sections=lambda i,j:int(i>61 or i>37 and abs((j+.5)/N-.5)*tau<min(.69,max(0.,(heights[i]-self.mid-.092)*5.731))))
  self.closure()
  for si in [-1,1]:self.wrap(si)
  self.sash()
  if big:
   for ob in a.co.objects:
    if ob.name.startswith(a.name+' • Wound sash'):
     for vert in ob.data.vertices:
      vert.co.x*=.989
      vert.co.y=H*(-.013+(vert.co.y/H+.013)*.977)
 def ripple(self,t,z):
  v=z-self.mid
  gather=.00276*(.47*sin(17*t-12*v)+.38*sin(21*t+5*v)+.14*cos(36*t+4*v))
  gather+=.0036*cos(65.*v+3.6*sin(t*2.+v*9)+t*5.15+.6)
  gather-=.0012*sin(122.*v+7.1*t+.2)
  w=.557*(1.-step(z,.782+self.d,.832+self.d))
  return .41*super().ripple(t,z)+w*gather
 def closure(self):
  a=self.a;H=self.H
  # Fold from the breastbone to the side of the neck, then the nape.
  for i,s in enumerate([-1,1]):
   rows=[];weights=[]
   for u in np.linspace(.0,1.,51):
    row=[]
    for f in [-1.,-.94,-.81,-.76,-.58,-.31,.0,.424,.676,.79,.87,.948,1.]:
     w=.0106+.0018*step(u,.032,.63)
     ht=.00227+.0017*i+.00052*sin(f*3.+4.2*u)+.0011*exp(-((f+.83)/.119)**2)
     if u<.591:
      k=u/.591
      x=s*(lerp(-.016,.034,k)+.005*sin(k*pi*.999)+f*w*(1.-.81*k))
      z=.755+self.d+.087*k+.0138*f*step(k,.08,.693)
      p=self.front(x,z,ht)
     else:
      k=(u-.591)/.409
      z=.8421+self.d+.0142*f+.00771*sin(k*pi*.811)
      p=self.point(s*(.642+2.517*k),z,ht)
     p.y+=H*(.00049*sin(8*u+1.61*f)+.0123*step(u,.213,.001))
     if a.edition in (13,17,20):
      dart=step(abs(p.x)/H,.034,.057)
      p.x-=s*.00581*H*dart
      p.z-=H*.00553*dart
      p.y=lerp(p.y,self.cy*H,.171*dart)
      if a.edition==17:
       p.y+=H*.00671*step(u,.45,.093)*(1. if s>0 else .51)
       p.z+=.00274*H*step(u,.287,.0)
     row.append(p);weights.append(self.weight(z))
    rows.append(row)
   surfaceloft(a,'Shirt • inner V',rows,[a.linen,a.collar],weights=weights,thick=.0023,rev=s<0,sections=lambda j,k:1 if k in (1,11) else 0)
 def wrap(self,s):
  a=self.a
  big=a.older
  H=a.H;d=self.d
  width=1.411 if big else 1.064
  M=29 if a.lod<2 else 13
  rows=[];weights=[]
  def outside(z,h,u):
   k=step(h,-.842,-.091)
   q=exp(-((h+.861)/.122)**2)*.00064
   q+=.00129*cos(h*pi)+.0009*cos(11*u+3*h)+.000477*sin(14*h-19*u)
   q+=.0023*sin(u*4.7*pi+1.649*h)*step(z,self.mid+.065,self.mid+.021)
   return (.0138 if s==1 else .0082)+q+.00214*step(z,.792+d,.847+d)
  fwd=[(self.mid-.017,-.036,.025),(self.mid+.007,-.035,.0245),(self.mid+.046,-.022,.024),(.695+.81*d,.004,.024),(.73+d,.023,.022),(.761+d,.037,.021),(.786+d,.048,.021),(.806+d,.052,.021),(.826+d,.057,.0205),(.836+d,.056,.0161)]
  if big:
   fwd=[(z,c+.0115*step(z,.705+d,.576+d),w) for z,c,w in fwd]
  for i,(z,c,w) in enumerate(spline(fwd,6)):
   row=[]
   for j in range(M):
    u=j/(M-1)
    h=u*2.-1.
    x=s*(c+w*width*h)
    offset=outside(z,h,i/54.)
    if z>self.top-.047 and abs(x)>self.section(z)[0]*.896:
     k=self.section(z)[0]
     p=self.front(s*(k*.896),z,offset)
     p.x+=s*(abs(x)-k*.896)*H
     p.y+=.72*(abs(x)-k*.896)*H
    else:p=self.front(x,z,offset)
    p.z-=H*.0089*step(abs(x),.044,.079)*step(z,.797+d,.836+d)
    row.append(p);weights.append(self.weight(p.z/H))
   rows.append(row)
  # The back carries its own ease at the underarm. Continue the two stitched
  # lines over the shoulder by following the outside of the rolled shoulder.
  def back(z,h):
   x=s*(.050-.018*step(z,.799,self.mid)+h*.0216*width)
   rx,ry,cy=self.section(z)
   theta=pi-asin(x/rx)
   return self.point(theta,z,.00553+.0017*step(z,self.mid+.018,self.mid-.01)+(.0047 if s==1 else .0)*step(z,.722,self.mid-.01)+.00094*cos(3*h))
  over=rows[-1]
  for u in np.linspace(.0,1.,34)[1:]:
   row=[]
   for j,start in enumerate(over):
    h=j/(M-1.)*2.-1.
    z1=.814+d
    target=back(z1,h)
    t=step(u,-.098,1.037)
    p=start.lerp(target,t)
    up=sin(u*pi)
    p.z=H*(.836+d+(.0183-.0111*h)*sin(u*pi*.997)-.022*step(u,.52,1.))
    p.z-=.0089*H*step(abs(p.x/H),.044,.079)*step(u,.889,.411)
    p.y+=.0061*up*H
    if a.edition in (13,17,20):
     p.z-=H*.0066*step(h,.193,.928)*(sin(u*pi)**.853)
     p.x+=s*H*.00231*step(h,.377,.933)*sin(pi*u)
    # Project the falling portion onto the rear tangent of the bodice. A
    # narrow wedge at either armhole is turned under the bound edge.
    z=p.z/H
    rx,ry,cy=self.section(z)
    r=rx+.00629
    x=p.x/H
    if u>.43 and abs(x)<r:
     theta=pi-asin(x/r)
     bound=H*(cy-(ry+.0056+self.ripple(theta,z))*cos(theta))
     pull=step(u,.471,.647)*step(abs(x),r,r-.007)
     p.y+=max(0.,bound-p.y)*pull
    row.append(p);weights.append(self.weight(p.z/H))
   rows.append(row)
  for z in np.linspace(.811+d,self.mid-.016,52):
   row=[]
   for j,h in enumerate(np.linspace(-1.,1.,M)):
    row.append(back(z,h));weights.append(self.weight(z))
   rows.append(row)
  if a.edition==17:
   # Sink the ends inside the linen sash before stitching. The stitch
   # line then shares the folds and terminates behind the leather.
   for row in rows:
    for p in row:
     x=p.x/H;z=p.z/H
     lock=step(z,self.mid+.087,self.mid+.029)
     back=p.y/H>-.011
     # Trace the actual underlying surface using a pair of normal
     # offsets. The two layers are staggered from one another until
     # they both disappear into the gathered part of the sash.
     w=step(z,self.mid-.004,self.mid+.052)
     rx,ry,cy=self.section(z)
     t=asin(min(.997,max(-.997,x/rx)))
     if back:t=pi-t
     delta=.0031+(.0039 if s==1 else .0)*step(z,self.mid+.093,self.mid+.041)
     if back:
      delta+=.0041*step(abs(x),.049,.013)*step(z,self.mid+.108,self.mid+.041)
     pt=self.point(t,z,delta)
     p.y=lerp(p.y,pt.y,.988*lock)
     p.x=lerp(p.x,pt.x,.841*lock)
     p.y=lerp(p.y,-.013*H,.031*(1.-w))
  if a.edition==17:
   for row in rows:
    for p in row:
     k=step(p.z/H,.77+self.d,.829+self.d)*step(abs(p.x/H),.05,.069)
     p.z+=H*.00334*k
     p.y-=H*.0029*k*step(p.y/H,-.017,-.064)
  ma=[a.trim,a.collar if not big else a.dark,a.stitch]
  surfaceloft(a,'Crossed silk · '+str(s),rows,ma,weights=weights,thick=.0037,rev=s<0,
  sections=lambda i,j:1 if j in (0,1,M-2) else 2 if j==2 or j==M-4 else 0)
  # Short running stitches are modelled on both visible facings.
  if a.lod==0:
   g=a.group('Facings • warp stitches')
   for idx in (3,M-3):
    v=[p[idx] for p in rows]
    r=np.asarray(v);shift=np.gradient(r,axis=0)
    path=np.concatenate(([0.],np.linalg.norm(np.diff(r,axis=0),axis=1).cumsum()))
    def get(z):
     p=V([np.interp(z,path,c) for c in r.T])
     return p+V((.0001*s,.00041*(-1 if z<path[60] else 1),.0))
    for z in np.arange(.008,path[-1]-.0053,.00691):
     g.rope([get(z),get(z+.00236),get(z+.0041)],.000492,a.thread,4)
   applied(a,g,w=[self.weight(pt[2]/H) for pt in g.v])


def half(a,S,s,one):
 # A narrow wrapped sleeve under the short linen coat.
 pairs=[(-.21,.012),(-.16,.023),(-.081,.03),(0,.034),(.2,.035),(.48,.0315),(.61,.031),(.731,.03),(.819,.03),(.89,.029),(.94,.027),(.98,.026),(1.014,.026),(1.067,.027),(1.104,.027),(1.177,.028)]
 splits={}
 for t in np.linspace(1.188,1.893,7):
  r=.028-.0067*(t-1.18)
  splits[len(pairs)]=1
  pairs+=[(t,r-.0002),(t+.007,r+.0013),(t+.011,r+.0016),(t+.071,r+.001),(t+.088,r)]
 pairs.extend([(1.989,.021),(2.,.019)])
 quarter=a.edition==13 and {'quarte','piping'}.intersection(sc().get('Variant','').split('+'))
 if quarter:
  pairs=[(u,r*(1.-.244*step(u,1.244,.767))) for u,r in pairs]
 start=5 if quarter and 'guardfold' in sc().get('Variant','').split('+') else 6
 one('Under sleeve',*[list(k)[start:] for k in zip(*pairs)],[a.linen,a.collar],{k-start:t for k,t in splits.items()},fold=.0024)
 pairs=[(-.254,.0014),(-.233,.012),(-.178,.024),(-.117,.036),(-.055,.041),(.012,.044),(.075,.044),(.194,.044),(.302,.043),(.431,.042),(.544,.044),(.592,.046),(.633,.045),(.712,.047),(.766,.051),(.823,.052),(.857,.052),(.869,.052),(.876,.052),(.891,.052),(.898,.052),(.901,.052)]
 if a.edition==17:
  pairs=[(t,r*(.825+.081*step(t,.591,.852))) for t,r in pairs]
 if quarter:
  # Carry the sleeve binding above the fold, leaving enough length in
  # the wrapped sleeve to cover the elbow when the guard is high.
  offset=.213 if 'guardfold' in sc().get('Variant','').split('+') else .159
  pairs=[(u-offset*step(u,.22,.893),r*(1.-.122*step(u,.354,.831))) for u,r in pairs]
 ob=one('Outer • cropped sleeve',*[list(k) for k in zip(*pairs)],[a.coat,a.stitch,a.collar],{16:2,18:1,20:1},fold=.0036)
 N=len(ob.data.vertices)//len(pairs)
 for v in ob.data.vertices:
  t=pairs[v.index//N][0];p=v.co
  b=step(t,.551,.012)*step(abs(p.x)/a.H,.112,.078)
  p.x+=a.H*s*.0104*b
  p.y=lerp(p.y,a.j0('upperarm01.'+S).y,.314*b)
  p.z+=a.H*(.0017 if a.edition==17 else .0097)*step(t,.178,-.155)
  if a.edition==17:
   p.z-=a.H*.0119*step(t,.675,-.126)*step(abs(p.x)/a.H,.087,.127)
   p.x-=a.H*.0071*s*step(t,.267,-.078)
   p.z-=a.H*(.0134+.0135*(.5+.5*sin(tau*(v.index%N)/N+.72)))*step(t,.63,.899)
  # Open the underarm but lay the roll on the shoulder rather than
  # leaving a puckered pinched end under the crossing bands.
  if t<-.094:
   target=a.j0('upperarm01.'+S)
   weight=.912*step(t,-.101,-.249)
   p.x=lerp(p.x,target.x-s*a.H*.017,weight)
   p.y=lerp(p.y,target.y,weight*.477)
   p.z=lerp(p.z,target.z+a.H*.0299,weight)
  if a.edition==17:
   # Ease the seam below the shoulder. The outer tabard covers the cap.
   r=step(t,.372,-.014)*step(abs(p.x)/a.H,.111,.058)
   p.z-=a.H*.0171*r
   p.x+=s*a.H*.00661*r
   p.y=lerp(p.y,a.j0('upperarm01.'+S).y,.3*r)
 cloth=np.array([list(v.co) for v in ob.data.vertices]).reshape(len(pairs),N,3)
 for _ in range(5):
  u=cloth[1:5]
  cloth[1:5]=.44*u+.067*(cloth[:4]+cloth[2:6])+.213*(np.roll(u,-1,1)+np.roll(u,1,1))
 ob.data.vertices.foreach_set('co',cloth.astype('f').ravel())
def panels(a,B):
 H=a.H
 big=a.older
 top=B.mid+.017
 rows=[];w=[]
 def hem(t,z,layer,across=1.):
  d=top-z
  u=sat(d/.223)
  h=step(d,.003,.084)
  rx=(.096+.023*h+.025*u)*B.b
  ry=.074+.019*h+.0198*u
  turn=t+.052*sin(4*t+2.6*u)+.023*sin(11*t+.766)+.084*sin(3*t+.331)*u
  p=(.514*sin(12*turn+u)+.321*cos(19*turn+1.434*u)+.243*cos(24*turn-.03)+.129*sin(33*turn+1.72*u))
  pleat=.004*p+.008*(p-.31*cos(13*turn)**6)*h
  k=.0067*layer+pleat*across+.0019*exp(-((u-.203)/.24)**2)*sin(23*u+8*t+.7)
  k+=.00184*sin(63*z+7*t+.15)
  if big and layer>1:k+=.0078*h
  if a.edition==17:
   k-=.0081*step(d,.063,.019)+.0013*layer*step(d,.052,.027)
   k+=.0026*cos(57.*d+4.*sin(3*t)+1.077*t)*step(d,.015,.041)*step(d,.188,.099)
  bound=step(d,.067,.022)
  k-=bound*(.0031*layer+.0046)
  return V(((rx+k)*sin(t),-.011-(ry+k)*cos(t),z))*H,foldweight(z,B.mid,t)
 for layer in [0,1]:
  n=134 if a.lod<2 else 72
  rows=[];weights=[]
  for u in np.r_[np.linspace(0.,.903,28),.949,.961,.976,.982,.996,1.]:
   row=[]
   gap=.101+.126*u if not big else .024
   for t in np.linspace(gap if layer else 0.,tau-gap if layer else tau,n,endpoint=bool(layer)):
    basez=(.39 if big else .359)+(.022 if layer==0 else 0.)
    basez+=.0037*cos(7*t-.61)+.0016*sin(16*t)+.0054*cos(3*t-1.59)+.0089*cos(t)
    z=lerp(top-.0185,basez,u)
    p,w0=hem(t,z,layer)
    row.append(p);weights.append(w0)
   rows.append(row)
  ob=surfaceloft(a,'Skirt • coat' if layer else 'Skirt • lining',rows,[a.coat if layer else a.linen,a.stitch,a.collar],
   weights=weights,wrap=not layer,thick=.0028,rev=True,
   sections=lambda i,j:1 if i in (31,32) or (layer and j in (0,n-2)) else 2 if layer and (i==29 or j in (1,n-3)) else 0)
  press(a,ob,n,layer+1)
 if big:
  # The two tips cross at the belt. The outer one runs lower.
  for si in (-1,1):
   rows=[];weights=[];n=25
   for u in np.r_[np.linspace(0.,.947,38),.977,.984,.997,1.]:
    row=[]
    for j,h in enumerate(np.linspace(-1.,1.,n)):
     x=(.014+.031*u+.0051*sin(u*4))*si+h*(.039+.003*cos(2.58*u))
     z=lerp(top-.017,.337+.0099*h*si+.014*si+.00213*sin(h*3),u)
     t=asin(x/(.11+.027*step(u,.021,.331)+.045*u))
     p,w0=hem(t,z,2.16 if si<0 else 3.47,.711)
     p.y+=H*(.0087*step(u,.171,.064)-.0014*sin(3*h+u*7.294)-.0017*step(u,.088,.173)+.0107*step(u,.41,.99))
     row.append(p);weights.append(w0)
    rows.append(row)
   ob=surfaceloft(a,'Skirt • split wool tabard',rows,[a.trim,a.dark,a.stitch],weights=weights,thick=.0041,rev=True,sections=lambda i,j:1 if j in (0,n-2) or i==40 else 2 if j in (1,n-3) else 0)
   press(a,ob,n,3.21 if si<0 else 4.74)

def belt(a,B):
 H=a.H
 # Keeper, contrasting edge and a quiet pair of stitching lines
 R=.115*B.b;D=.096*B.b
 g=a.group('Belt • whipstitch')
 for s in (-1.,1.):
  def pt(t):
   return V(((R+.00086)*sin(t),-.013-(D+.00081)*cos(t),B.mid+.004*sin(t-.3)-.003*cos(2*t)+.0118*s-.0014))*H
  v=[pt(t) for t in np.linspace(.208,tau-.208,192)]
  for i,p in enumerate(v[:-1]):
   if i%55!=2:g.rope((p,p.lerp(v[i+1],.673)),.000623,a.thread,5)
  if a.older:
   t=s*(.752 if a.edition==13 and 'waistband' in sc().get('Variant','').split('+') else .974)
   with g.xf(pt(t),t,H):
    g.rounded((.0,-.007,-s*.012),(.044,.019,.043),.004,a.strap,'XZ')
    g.rounded((.0,-.017,-s*.012+.008),(.041,.004,.023),.005,a.dark,'XZ')
    g.oval((0,-.0194,-s*.012-.003),.00341,a.silver,21,8)
 applied(a,g,'Base')
def train(a):
 big=a.edition in (13,17)
 dress(a,'pupil2' if big else 'pupil')
 if big:
  a.coat=fabric('b1977c')
  a.linen=fabric('dfd4be')
  a.trim=fabric('584030')
  a.thread=fabric('a78964')
  a.collar=fabric('cbba9c')
  a.stitch=fabric('6b513f')
  a.dark=fabric('422e28')
  a.strap=surface('Trainee • boot black','#3c2e2b',.412,.106,'brown_leather',.186,.331,.00041,locked=True)
 else:
  a.coat=fabric('d9c09a')
  a.linen=fabric('e0d2b9')
  a.trim=fabric('b99973')
  a.collar=fabric('c6ac89')
  a.stitch=fabric('d9bb94')
  a.thread=fabric('efdbbb')
  a.dark=fabric('583b2a')
  a.strap=surface('Trainee • calf hide','#57392a',.492,.081,'brown_leather',.268,.452,.000362,locked=True)
 if a.edition==17:
  a.coat=fabric('ceae86')
  a.linen=fabric('c0ae90')
  a.trim=fabric('8a6549')
  a.collar=fabric('efe5d1')
  a.thread=fabric('bda07b')
  a.stitch=fabric('825337')
  a.dark=fabric('432823')
  a.strap=surface('Trainee • cinnamon boot','#693523',.451,.05,'brown_leather',.211,.54,.000411,locked=True)
 a.bodice=B=Student(a)
 if a.edition==17:
  for o in a.co.objects:
   if 'Wound sash' in o.name:
    for v in o.data.vertices:
     v.co.x*=.976
     v.co.y=-.013*a.H+(v.co.y+.013*a.H)*(.949 if v.co.y>0. else .983)
   if 'Undertunic' in o.name:
    for v in o.data.vertices:
     k=step(v.co.z/a.H,B.mid+.081,B.mid+.028)*step(v.co.y/a.H,.011,.042)
     v.co.y-=a.H*.0075*k
 for s,S in SIDES:
  sleever(a,S,s)
  trim=a.trim
  a.trim=fabric('9b8466') if a.edition==17 else a.linen if big else fabric('876344')
  trousers(a,S,s)
  a.trim=trim
  boots(a,S,s)
 panels(a,B)
 belt(a,B)
 if a.edition==17:
  from atelier.tamarind import clasp
  clasp(a,B)
 if big:cord(a)


def ginger(c):
 from cast.groom import polar
 a=c.a;R=c.R
 # Divert the main forelock across the fringe. Broken ends settle under the parting.
 n,k=(9714,22) if not c.small else (3486,14)
 phase=R.uniform(0.,tau,(n,1))
 t=R.uniform(-1.336,1.35,(n,1))
 wave=np.round((t+.034*np.sin(7*t))/.143)*.143
 cluster=t*.257+wave*.743
 s=np.linspace(0.,1.,k)[None,:]
 start=R.uniform(.414,.898,(n,1))
 rough=R.normal(0,.017,(n,1))
 q=start*(1.-s)+(1.241+.137*t*t+.014*np.cos(12.86*cluster)+.045*np.sin(7.5*t+.1)+rough)*s
 az=t+.153*np.sin(2.81*s)+.418*s**1.318-.127*s*t*t+.044*np.cos(18.5*t)*s
 az+=.116*(cluster-t)*s+.024*np.sin(9*s+phase)
 h=(.0056+.0051*np.sin(2.61*s)+.00233*np.sin(4.74*s+12.25*t)+.0012*np.sin(13*t-2.81*s))
 h+=.00087*np.cos(24*t+phase+6.31*s)
 h=h*s**.38*.923-.00087+s*R.normal(.0,.00115,(n,1))
 q+=s*(.083*np.sin(13*cluster+1.38)+.056*np.sin(5.5*t-2.31))
 az+=s*(.151*np.sin(12*cluster+3.91*s)+.042*np.cos(17*t-4*s))
 c.filaments('Padawan • auburn fringe',c.place(polar(az,q),h),.914,.728)
 # The undercut is clipped across the nape, then brushed diagonally beneath the crown.
 n,k=(9687,16) if not c.small else (3246,13)
 t=R.uniform(1.723,4.661,(n,1));r=R.random((n,1))
 s=np.linspace(0.,1.,k)[None,:];q=(c.boundary(t)-.036)*(1-.242*r)
 T=t+(.079+.031*np.sin(7*t))*s+.015*np.sin(45*t+7*s)
 Q=q+s*(c.boundary(T)+.132*r-.026+.031*np.sin(19*t)+R.normal(0.,.039,t.shape)-q)
 h=.0065*np.sin(s*2.488)+s*(.00116*np.cos(9*s+12*t)+.0012*R.normal(0.,1.,t.shape))-.00092
 c.filaments('Padawan • nape',c.place(polar(T,Q),h),.842,.841)
def cord(a):
 # Three-lock braid on the right. Across the shoulder the binding shifts from head
 # to chest; the lower clasp keeps its radius when the head turns.
 H=a.H;eye=a.j0('eye.L');p=a.j0('head')
 start=V((-.0453*H,p.y+.022*H,eye.z+.005))
 pts=spline([start,start+V((-.004,.004,-.027)),V((-.051,p.y/H+.016,eye.z/H-.041))*H,
 V((-.053,-.025,a.bodice.top+.013))*H,V((-.0482,-.066,a.bodice.top-.013))*H,
 V((-.046,-.0948,a.bodice.top-.056))*H,V((-.042,-.103,a.bodice.top-.093))*H],22)
 g=a.group('Padawan • copper beads and plait')
 matt=[mat('Plait • '+n,n,.468,.086,Sheen_Weight=.162) for n in ['4d2419','643123','883b1d']]
 gold=mat('Plait • gilded links','b58b52',.316,.698)
 red=mat('Plait • lacquered thread','582725',.418,.083)
 if a.edition==17:
  # Closer to the neckline. The end of the braid is supported by
  # the folded strip whereas the top remains anchored behind the ear.
  start.x=-.0437*H
  pts=spline([start,start+V((-.003,.001,-.025)),V((-.046,p.y/H+.011,eye.z/H-.039))*H,
   V((-.044,-.026,a.bodice.top+.012))*H,V((-.0431,-.054,a.bodice.top-.011))*H,
   V((-.0427,-.0832,a.bodice.top-.058))*H,V((-.0381,-.1017,a.bodice.top-.102))*H],22)
 legs=[[],[],[]]
 if a.edition==17:
  matt=[mat('Plait • '+n,n,.537,.044,Sheen_Weight=.237) for n in ['251715','331817','442518']]
 for i,pt in enumerate(pts):
  t=i/(len(pts)-1)
  U=(pts[min(i+1,len(pts)-1)]-pts[max(0,i-1)]).normalized()
  D=U.cross(X)
  for j in range(3):
   theta=t*51.41+tau*j/3
   q=pt+D*sin(theta)*.00234+X*cos(2*theta)*.00149
   legs[j].append(q)
  if i in (23,28,61,113,116,123):
   with g.xf(pt,U.to_track_quat('Z','Y')):
    g.lathe((0.,0.,0.),[(.0041,-.0038),(.0048,-.0033),(.0049,.001),(.0051,.0029),(.0046,.0031)],[gold,red if i in (23,113,123) else gold,gold,red],24)
 for j,spine in enumerate(legs):
  g.rope(spine,.00196,matt[j],8)
  for s in (-1.,1.):g.rope([p+V((s*.0018,.00077*sin(.1*k+j),.00026)) for k,p in enumerate(spine)],.00033,matt[(j+1)%3],5)
 ob=applied(a,g,w=[linear_combo('Chest','Head',step(pt[2],a.bodice.top*H-.056,eye.z-.053)) for pt in g.v])
 if a.lod<2:
  from atelier.ease import ease,skinning,sf
  class Lift(ease):
   def capture(self,f,D):
    chest=D['Chest'].inverted()
    def drape(o):return skinning(o.n,o.weights,{k:chest@D[k] for k in o.n},o.v)
    F,r=drape(self)
    E,_=drape(self.aux)
    # The student's raised forearm sweeps the braid inwards at the block.
    # Measure the convex support on the outside of the cloth, then turn the end
    # across the tabard. The small rings retain their circular cross-section.
    v=np.array((-.042,-.103,a.bodice.top-.093))*a.H
    yz=np.linalg.norm(E[:,1:]-v[1:],axis=1)
    near=E[:,0]+.0134-1.263*np.maximum(0.,yz-.0088)
    shift=np.clip(np.max(near)-v[0],0.,.057)
    level=sf(F[:,2]-v[2],.094,.012)
    d=np.zeros_like(F);d[:,0]=shift*level;d[:,1]=-.112*shift*level
    d[:,2]=.5*shift**2/.094*level
    self.frames[f]=(r.transpose((0,2,1))@d[...,None])[:,:,0]
  cloth=next(o for o in a.co.objects if 'Outer • cropped sleeve R' in o.name)
  a.patterns.append(Lift(a,ob,1,ease(a,cloth,0,None,None),None))

