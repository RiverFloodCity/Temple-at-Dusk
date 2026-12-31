"""Two Mirialans in the late afternoon. Ceremonial burgundy & ink blue.
Cap, top cloth, collar, sleeves and split overdress are all individual pieces.
Pattern and tattoos designed against 08/02 and 22/02 provided for the production."""
from atelier.cutter import *
from atelier.flow import press
from math import exp
def dye(a,g,p,diff,rough,bump,soft,warm,frac):
 e=a.j0('eye.L');j=a.edition;m=j==8
 x,y,z=g.xyz(g.vec('MULTIPLY',g.vec('SUBTRACT',p,(0.,e.y,e.z)),(1000.,)*3))
 X=g.val('ABSOLUTE',x)
 front=g.mul(g.map(y,34,12,0.,1.),g.map(z,-126,-106,0.,1.))
 # Pigment follows the cheek topology and all of the performance keys.
 shift=g.add(g.madd(soft,1.57,-.785),g.madd(warm,.687,-.3435),g.madd(frac,.48,-.24))
 uv=g.combine(g.madd(g.add(x,shift),.005,.5),g.madd(g.add(z,g.mul(shift,-.81)),.005,.6),0)
 ink=g.tex(AS/('cast/Verses%02d.png'%j),uv,'Non-Color')
 ink.extension='CLIP'
 mark,dark,shade=g.xyz(ink.outputs[0])
 light=g.wire(g.node('RGBToBW'),diff)
 single=g.madd(light,1.245,.147)
 gold=g.tint('#98945f' if m else '#829365',single)
 cool=g.tint(diff,(.504,1.061,.376) if m else (.337,.898,.286))
 base=g.mix(gold,cool,.409)
 base=g.tint(base,g.madd(soft,.517,.721))
 base=g.tint(base,g.mix((1.,1.,1.),(.37,.27,.55),g.mul(shade,front)))
 base=g.mix(base,'#1e1622',g.mul(dark,front,.91))
 # Lip contour. Recover the bow from the skin albedo instead of painting a circle.
 lips=.5e3*(a.j1('oris05').z+a.j1('oris01').z-2*e.z)
 lipz=g.add(z,-lips,g.mul(X,.043))
 W=25.25 if m else 23.5
 d=g.add(g.val('ABSOLUTE',lipz),g.mul(g.val('POWER',g.map(X,0.,W,0.,1.),2.6),7.3))
 r,gg,b=g.xyz(diff)
 color=g.map(g.val('DIVIDE',gg,g.add(.001,r)),.555,.277,.134,1.)
 q=g.mul(front,g.map(d,13.7,5.3,0,1),g.map(X,W+3.71,W-7.38,0.,1.),g.map(y,-9.7,-20.,0.,1.),g.madd(color,.663,.612),cl=True)
 base=g.mix(base,g.tint('#341930' if m else '#382030',g.madd(light,.927,.386)),q)
 stain=g.mul(front,mark,g.map(frac,.193,.762,.807,.964))
 base=g.mix(base,g.tint('#27192a',g.madd(light,1.38,.296)),stain)
 rough=g.add(rough,g.mul(stain,.028),g.mul(q,-.078))
 bump=g.bump(stain,.000089,.111,bump)
 return base,rough,bump

def veil(a):
 H=a.H;J=a.edition
 c=a.j0('head')
 e=a.j0('eye.L')
 lips=.5e3*(a.j1('oris05').z+a.j1('oris01').z-2*e.z)
 print('MIRIAL fitting',J,'eye',np.round((e-c)*1000,1),'lip',round(lips,1),'crown',round((H-c.z)*1e3),flush=True)
 a.mocha=fabric('3e2027' if J==8 else '252438','silk')
 a.under=fabric('21181f' if J==8 else '191621')
 a.electrum=surface('Mirial • burnished relief','#b68543',.424,.712,repeat=.081,grain=.233,bump=.000068,locked=True)
 a.gilt=surface('Mirial • old gilding','#d6ad71',.333,.773,repeat=.129,grain=.168,bump=.000046,locked=True)
 a.fleck=fabric('956443' if J==8 else '514065','braid')
 w=H/1.76
 # A bias-cut wimple, cut around the brow. Use the present rest skull as the block.
 W=[];rows=[]
 x0,y0,z0=c
 scalp=(a.v[:,2]>=e.z+.018)&(abs(a.v[:,0])<.091*w)
 mass=a.v[scalp]
 lo=np.min(mass,axis=0);hi=np.max(mass,axis=0)
 mid=(lo[1]+hi[1])*.5
 top=hi[2]+.012*w
 print('MIRIAL skull',np.round(lo,4),np.round(hi,4),flush=True)
 for j in range(28):
  s=j/27.
  row=[]
  for i in range(88):
   t=i*tau/88.;f=cos(t)
   drop=step(f,.93,-.32)
   ang=(1.114+1.254*drop+.077*cos(t*3.))*(.008+(.866 if J==8 else .989)*s)
   p=sin(ang)
   ridge=w*(.00086*sin(17*t+8.3*s)+.00057*sin(35*t+17*s))
   x=(.5*(hi[0]-lo[0])+.009*w+ridge)*p*sin(t)
   y=mid-(.5*(hi[1]-lo[1])+.0091*w+ridge)*p*f
   z=top+.128*w*(cos(ang)-1.)+.0061*p*cos(t*2.)-.0093*step(f,.36,.9)+(-.0111*step(f,.38,.81) if J==8 else 0.)
   row.append((x,y,z))
  rows.append(row)
 surfaceloft(a,'Veil  ·  undercap',rows,[a.under,a.mocha,a.fleck],bone='Head',wrap=True,subd=1,thick=.0027,rev=True,sections=lambda j,i:1 if j in (22,23,24) else 2 if j==25 else 0)
 if J==8:tower(a,c,top,w)
 else:ink(a,c,top,w)

def tower(a,c,top,w):
 deep=a.lod<2
 g=a.group('Sable  ·  damascened circlet')
 # structured diadem. Latitudes start at head clearance. The outer edge runs off to both sides.
 rbase=(top-c.z)/w-.086
 with g.xf(c,s=w):
  for z,r,h,m in [(0.,.108,.008,a.under),(.003,.106,.002,a.electrum),(.009,.107,.011,a.mocha),(.015,.108,.0017,a.gilt)]:
   # The hammered band ends behind the veil instead of piercing the falls.
   arc=[]
   for edge,v in ((-.5,.011),(.5,.011),(.5,-.009),(-.5,-.009)):
    arc.append([((r+v)*.945*sin(t),-.0085-(r+v)*cos(t),rbase+z+h*edge-.0052*sin(t)**2) for t in np.linspace(-1.145,1.145,67)])
   g.rows(arc,m,wrap=False,sm=False,loop=True)
  for t in np.linspace(-.991,.991,19):
   with g.xf((.1112*sin(t),-.0085-.1183*cos(t),rbase+.0086-.0052*sin(t)**2),t):
    if abs(t)<.078:
     g.oval((0.,-.001,0.),(.009,.0023,.0083),a.gilt,22,10)
     g.oval((0.,-.00284,0.),(.005,.0021,.005),a.under,21,10)
    else:g.oval((0.,-.001,0.),.00171 if deep else .0024,a.gilt,10,6)
 applied(a,g,'Head')
 crown=a.group('Sable  ·  three-peaked cap')
 with crown.xf(c,s=w):
  rows=[]
  for q,x,y,h in [(0,.094,.108,.009),(.09,.095,.109,.013),(.16,.098,.111,.019),(.27,.102,.112,.026),(.46,.123,.119,.048),(.49,.128,.12,.052),(.54,.129,.121,.054),(.69,.105,.11,.078),(.79,.074,.088,.091),(.94,.037,.052,.098),(1.,.001,.002,.101)]:
   row=[]
   for t in np.linspace(-pi,pi,86,endpoint=False):
    fold=.0016*sin(21.*t+q*2.2)+.0025*sin(11.*t+.4)
    width=x+fold*sin(pi*q)
    height=rbase+h+.0123*sin(t)**2*sin(pi*q)-.0141*cos(t)**4*sin(pi*q)
    row.append((width*sin(t),.008-(y-.0147*sin(t)**2+fold*sin(pi*q))*cos(t),height))
   rows.append(row)
  crown.rows(rows,[a.under,a.fleck,a.under,a.mocha,a.under,a.fleck,a.mocha,a.mocha,a.mocha,a.mocha],cap=True,sm=True)
  for r in rows[5:7]:crown.rope(r,.00123,a.under,7,loop=True)
  for side in [-1,1]:
   for k in [19,25,30]:
    first=43+side*k//2
    crown.rope([r[first] for r in rows[3:10]],.00161,a.under,7)
 applied(a,crown,'Head')
 # Two layers of falls. The outer fold opens past the ears, twists, and pools
 # on the collar. Only their very ends follow the shoulders.
 for back in [1,0]:
  rows=[];wts=[]
  n=109 if deep else 61
  for j in range(34):
   t=j/33.
   row=[]
   for phi in np.linspace(-1.,1.,n):
    u=phi*(2.261+(.18 if back else -.027)*t-.136*sin(t*3.)+.072*back)
    crease=(.0116*cos(9*u-.86+2.6*t)-.0058*cos(16*u+t)+.00241*cos(26*u+2.7*t))*(.47+.53*t)
    x=(.122+.011*t-.012*(1.-step(t,.021,.256))+.013*t*t-.022*back+crease)*sin(u)
    y=.007+(.105+.014*t-.017*back+crease*.721)*cos(u)
    z=rbase+.052-.299*t+.0124*t*sin(5.2*u+.344)+.0268*step(abs(u),1.34,2.416)*t-.009*back
    z+=.0071*sin(t*5+u*2.)
    z+=.0142*t*(sin(u)**2)
    row.append(c+V((x,y,z))*w)
    wts.append(linear_combo('Head','Chest',.673*step(t,.328,.944)))
   rows.append(row)
  surfaceloft(a,'Sable  ·  falls '+str(back),rows,[a.under if back else a.mocha,a.fleck,a.under],weights=wts,thick=.003,subd=1,sections=lambda j,i:2 if i in (0,n-2) or j==32 else 1 if j==31 else 0)
def ink(a,c,top,w):
 from atelier.shadow import wimple
 wimple(a,c,top,w)

class Basque(Bodice):
 def ripple(self,t,z):
  d=z-self.mid
  c=self.a.edition==8
  w=step(d,.0,.061)*step(d,.267,.197)
  # Bias-cut folds under the ribs turn into the underarm seams.
  ang=(16.*d+.228*sin(3*t+d*2.13)+.078*sin(5*t-d*23.34))*tau
  lines=.00146*sin(ang*1.25)+.00082*sin(ang*2.5+.662)+.00047*cos(13*t+62.*d)
  k=.241*super().ripple(t,z)
  return k+w*lines*(1 if c else .61)
 def make(self):
  a,H=self.a,self.H
  d=self.d;top=self.top
  high=a.edition==8
  self.mid=.594+d*.59+(.013 if not high else -.011)
  print('BASQUE',a.edition,self.mid,top,self.cy,self.shoulder,flush=True)
  dt=self.mid
  self.curve=[(dt-.037,.089,.068,-.011),(dt-.001,.086,.064,-.012),(.642+d,.081,.063,-.014),(.669+d,.086,.063,-.017),(.704+d,.095,.071,-.021),(.727+d,.098,.078,-.023),(.744+d,.102,.077,-.021),(.76+d,.102,.071,-.018),(.787+d,.112,.064,-.012),(.805+d,.114,.059,-.009),(.818+d,.094,.053,-.009),(.83+d,.063,.048,self.cy),(.839+d,.044,.04,self.cy),(.847+d,.039,.037,self.cy),(top,.038,.036,self.cy),(top+.011,.037,.036,self.cy),(top+.019,.038,.037,self.cy)]
  def upper(ang,z):
   v=z-self.mid
   seam=abs(sin(3.*ang+1.313+.043*sin(32*v)))
   return self.point(ang,z,.0011*exp(-(seam/.091)**2)*step(z,top,top-.034))
  rows=[];weights=[];n=144 if a.lod<2 else 64
  for z in np.r_[np.linspace(self.mid-.021,top-.012,78),np.array([-.011,-.008,-.007,.006,.009,.011,.014,.015,.016,.018,.0188])+top]:
   rows.append([upper(t,z) for t in np.linspace(0.,tau,n,endpoint=False)])
   weights.extend([self.weight(z)]*n)
  surfaceloft(a,'Basque • fitted velvet',rows,[a.coat,a.under,a.trim],weights=weights,wrap=True,thick=.0032,
    sections=lambda i,j:2 if i in (79,82,85,87) else 1 if i>=78 else 0)
  # Corsage folds, joined at the spine. Finish the high neck with piped binding.
  n=135 if a.lod<2 else 65
  for j in range(9 if high else 5):
   rows=[];weights=[]
   for s in [0,.091,.271,.844,.92,1.]:
    row=[]
    for ang in np.linspace(-pi,pi,n,endpoint=False):
     dz=.0184*j if high else .0192*j
     z=self.mid+.026+dz+.0124*step(dz,.081,.148)*sin(ang-.11)**2+.00467*cos(ang*2.-.28*j)
     z+=.0064*sin(ang*2.+.819*j)*step(dz,.033,.096)+.0025*cos(ang*3.-.667)+.0191*s
     off=.0019+.0012*cos(s*pi/2.)+.00051*sin(9*ang+4.2*j)
     row.append(self.point(ang,z,off));weights.append(self.weight(z))
    rows.append(row)
   surfaceloft(a,'Basque • gathered rib %02d'%(1+j),rows,[a.linen if high else a.coat,a.trim if high else a.linen],weights=weights,wrap=True,thick=.00142,sections=lambda k,i:int(k==0))
  if high:
   g=a.group('Basque • three amber buttons')
   for z,s in ((top+.002,.0043),(top-.008,.0061),(top-.022,.0053)):
    with g.xf(self.point(0,z,.0021),s=H):
     g.oval((0,0,0),(s,.0037,s),a.electrum,28,11)
     g.oval((0,-.002,0),(s*.544,.0033,s*.544),a.under,19,9)
   applied(a,g,'Chest')
def sleeve(a,S,s,one):
 m=a.edition==8
 # On the master's gown the sawn-off bell falls towards the elbow.
 p=[(-.236,.012),(-.171,.023),(-.128,.031),(-.079,.034),(.002,.037),(.119,.038),(.204,.037),(.307,.036),(.451,.035),(.591,.033),(.67,.033),(.728,.033),(.81,.033),(.88,.032),(.93,.031),(.97,.029),(.991,.028),(1.,.029),(1.031,.029),(1.083,.03),(1.114,.031),(1.141,.03),(1.195,.029),(1.47,.026),(1.68,.023),(1.79,.022),(1.93,.019),(1.986,.018),(2.,.018)]
 ob=one('Gossamer • bell sleeve',*[list(t) for t in zip(*p)],[a.mantle if m else a.coat,a.linen,a.trim],{18:1,19:2,21:2,25:1,26:1,27:2},fold=.00212 if m else .00229)
 if m:
  n=len(ob.data.vertices)//len(p)
  # The lower gather is pulled asymmetrically, towards the floor in rest pose.
  for k,v in enumerate(ob.data.vertices):
   j,i=divmod(k,n)
   t,r=p[j]
   u=tau*i/n
   w=step(t,.224,.924)*step(t,1.144,.921)
   if w<.002:continue
   row=np.array([x.co for x in ob.data.vertices[j*n:(j+1)*n]])
   centre=V(row.mean(0))
   p0=v.co-centre
   v.co+=w*((.431+.233*max(0.,-s*p0.x/(r*a.H))+.152*sin(6*u+2.*t))*p0+V((.006*s,.004,-.011))*a.H)
  ob.data.attributes['cut'].data.foreach_set('vector',np.float32([v.co for v in ob.data.vertices]).ravel())
 gaunt=[(1.096,.03),(1.103,.033),(1.119,.034),(1.13,.034),(1.138,.034),(1.152,.033),(1.19,.033),(1.218,.032),(1.268,.032),(1.324,.0317),(1.343,.031),(1.368,.031),(1.424,.03),(1.512,.0286),(1.623,.0261),(1.681,.0251),(1.734,.0247),(1.794,.024),(1.847,.0229),(1.862,.023),(1.873,.0232),(1.882,.0235),(1.897,.0234),(1.908,.023)]
 m0=a.velvet if m else a.strap
 splits={1:1,2:2,4:2,19:2,21:1,22:2}
 if not m:
  splits.update({6:1,7:1,8:2,10:2,11:1,13:1,14:1,16:2,17:1})
 br=one('Wrist • arm guard',*[list(t) for t in zip(*gaunt)],[m0,a.trim,a.electrum if m else a.under],splits,fold=.000594)
 if m:
  n=len(br.data.vertices)//len(gaunt)
  uv=np.float32([((i%n)/n*2.,t*.997,.0) for t,r in gaunt for i in range(n)])
  cuts=np.int32([pol.vertices[:] for pol in br.data.polygons])
  uv=uv[cuts]
  seam=uv[n-1::n]
  seam[...,0][seam[...,0]<1.]+=2.
  attr(br,'loom','FLOAT_VECTOR','CORNER',uv)
  # Piping and tiny punched dots bind the two return edges together.
  g=a.group('Wrist • repoussé')
  for t in (2,10,21):
   r=[v.co.copy() for v in br.data.vertices[t*n:(t+1)*n]]
   g.rope(r,.00158 if t!=10 else .00086,a.electrum,7,loop=True)
   if t==2:
    for v in r[::3]:g.oval(v,.001874,a.gilt,10,6)
  applied(a,g,'Sleeve.'+S)


def kirtle(a,B):
 H=a.H;ma=a.edition==8
 z0=B.mid+.009
 def place(t,z,layer):
  dz=z0-z
  h=step(dz,.004,.138)
  u=sat(dz/.559)
  flare=(.49*u+.51*u**3) if ma else u*(1.42-.42*u)
  r=.084+.027*h+.106*flare
  d=.066+.025*h+.099*flare
  p=t+.067*u*sin(2*t-2.12)+.052*cos(5*t+u*1.94)+.0114*sin(9*t+3.5*u)
  fade=.003+.0063*h+.0127*u
  crease=.513*sin(15*p-1.62*u)+.36*sin(21*p+.92)+.16*cos(32*p-5*u)+.12*sin(44*p-3.*u)+.114*sin(57*t+2.3*u)
  crease-=.446*max(0.,cos(18.*p+.98))**8
  tuck=exp(-((dz-.052)/.066)**2)*.00186*sin(52*dz+4.2*sin(4*t)+2*t)
  fold=fade*crease+tuck
  k=.00636*layer+fold
  if layer==2:
   k+=.0068*step(dz,.011,.166)+.0038*u
   k+=.00198*sin(5*p+45*u)
  xyz=V(((r+k)*sin(t),-.0121+.006*u-(d+k)*cos(t),z))*H
  return xyz,foldweight(z,z0,t)
 def hem(t):return .0032*sin(7.*t+.63)+.0024*cos(4.*t+1.96)+.00123*cos(19*t-2.)
 n=152 if a.lod<2 else 76
 # Facing extends independently just past the lining at the bottom.
 for layer,name,m in [(0,'Skirt • ink lining',a.under),(1,'Skirt • seven gores',a.mantle)]:
  slit=.282 if layer and ma else 0
  rows=[];w=[]
  for f in np.r_[np.linspace(0.,.944,49),.978,.986,.99,.994,.998,1.]:
   row=[]
   end=.019 if layer else .028
   edge=slit*(.39+.61*step(f,.018,.34)+.18*step(f,.689,1.))
   for t in np.linspace(edge,tau-edge,n,endpoint=slit>0):
    z=lerp(z0-(.0167*step(cos(t),.25,.969) if ma else 0.),end+hem(t)+.0085*max(0.,cos(t))**3,f)
    p,c=place(t,z,layer)
    row.append(p);w.append(c)
   rows.append(row)
  obs=surfaceloft(a,name,rows,[m,a.trim,a.coat],weights=w,rev=True,wrap=not slit,thick=.00261,sections=lambda i,j:2 if i in (51,53) or (slit and j in (0,n-2)) else 1 if slit and j in (1,n-3) else 0)
  press(a,obs,n,layer)
 if not ma:return
 rows=[];w=[];n=42
 for f in np.r_[np.linspace(0.,.947,61),.981,.99,.994,.998,1.]:
  row=[]
  for q in np.linspace(-1.,1.,n):
   x=(.044+.024*f+.0034*sin(5*f))*q
   z=lerp(z0-.0215,.096+.008*q*q+.005*sin(1.313*q),f)
   dz=z0-z
   u=sat(dz/.559)
   radius=.099+.027*step(dz,.004,.138)+.106*(.49*u+.51*u**3)
   t=asin(x/radius)
   p,c=place(t,z,2)
   # Backing is canvas. It bridges over the softer ridges.
   cy=H*(-.0121+.006*u-(.066+.025*step(dz,.004,.138)+.099*(.49*u+.51*u**3)+.024+.023*u+.00246*sin(3.*q+9*f))*cos(t))
   p.y=lerp(p.y,cy,.923*step(f,.081,.206))+.0106*H*step(f,.136,.037)
   p.x=lerp(p.x,H*x,.752)
   row.append(p);w.append(c)
  rows.append(row)
 ob=lay(a,'Skirt • starflower stole',rows,[a.tab,a.trim,a.fleck],weights=w,rev=True,period=.481,delta=.153,gauge=.00382,sections=lambda i,j:1 if j in (0,n-2) else 2 if i==63 else 0)
 press(a,ob,n,2)

def sash(a,B):
 H=a.H;ma=a.edition==8
 d=B.mid
 def point(t,y,h=0):
  z=y-.019*step(cos(t),.196,1.)*ma+.0015*sin(2*t+.632)+.0046*step(cos(t),.18,.96)*ma
  sweep=step(z,.024,-.052)
  r=.0915+.017*sweep+h
  deep=.074+.012*sweep+.0133*step(cos(t),.321,.992)*ma+h
  return V((r*sin(t),-.012-deep*cos(t),d+z))*H
 for off in ([0,-.039] if ma else [0]):
  rows=[]
  for u in [-.022,-.021,-.019,-.017,-.014,-.011,0.,.01,.014,.017,.019,.021,.022]:
   row=[]
   for t in np.linspace(0.,tau,128,endpoint=False):
    z=u*(.833 if ma else 1.172)+off
    z+=(.018*sin(t)*step(cos(t),-.748,1.13)+.014) if off else 0.
    row.append(point(t,z,.0026*cos(74*u)+.00381*int(not off)))
   rows.append(row)
  surfaceloft(a,'Belt • raised welt',rows,[a.strap,a.coat,a.electrum],bone='Base',wrap=True,thick=.005,sections=lambda i,j:1 if i in (1,10) else 2 if i in (2,9) else 0)
 g=a.group('Belt • repoussé',.000613)
 if ma:
  for t,dy,size in [(0.,0.,.0331),(-.519,-.038,.0241)]:
   with g.xf(point(t,dy,.0098),t,H):
    with g.xf((0.,0.,0.),qq(X,90.)):
     g.lathe((0.,0.,0.),[(size*.94,-.008),(size,-.0068),(size,-.003),(size*.937,0.),(size*.861,.001),(size*.78,.00132),(size*.72,.0004),(size*.417,.001),(size*.33,.0033),(size*.11,.0042)],[a.strap,a.electrum,a.electrum,a.strap,a.gilt,a.electrum,a.strap,a.electrum,a.fleck],62)
     for i in range(15):
      theta=i*tau/15
      with g.xf((0.,0.,.0014),theta):
       g.oval((size*.564,0.,.0),(size*.174,size*.067,size*.045),a.electrum,12,6)
       g.oval((size*.898,0.,0.),.00074,a.gilt,8,5)
 else:
  with g.xf(point(0,0,.009),s=H):
   g.rounded((0.,0.,0.),(.108,.014,.067),.008,a.strap,'XZ')
   g.rounded((0.,-.0074,0.),(.097,.002,.057),.005,a.electrum,'XZ')
   g.rounded((0.,-.008,0.),(.095,.003,.055),.005,a.strap,'XZ')
   for z,h,m in [(-.011,.023,a.under),(-.012,.021,a.electrum),(-.014,.016,a.strap)]:
    g.extrude([(0,h),(h*1.412,0),(0,-h),(-h*1.412,0)],z,.0031,m,'XZ')
   for x in (-.042,.042):
    for z in (-.021,.021):g.oval((x,-.009,z),.00224,a.electrum,14,8)
 walking='gird' in sc().get('Variant','').split('+')
 bags=(-.952,.939,-2.294,2.956) if walking else (-1.441,1.477,2.363,2.861)
 if a.edition==22 and 'samite' in sc().get('Variant','').split('+'):bags=(-.719,.723,-2.294,2.956)
 for t in bags:
  with g.xf(point(t,-.005,.009),t,H):
   g.rounded((.0,.0,.0),(.0331,.021,.052),.004,a.strap,'XZ')
   g.rounded((.0,-.01,.012),(.034,.004,.024),.003,a.coat,'XZ')
   g.oval((0,-.012,.004),(.0031,.0021,.0031),a.electrum,20,9)
 applied(a,g,'Base')
 # Keep the prop behind the near elbow, turned away from the skirt on the downstroke.
 theta=2.444 if walking else 1.924
 p=point(theta,-.018,.019 if ma else .026)
 with0=a.group('Belt • suspended clip',.000571)
 with with0.xf(p,theta,H):
  with0.rounded((0,.009,.011),(.019,.018,.036),.0021,a.strap,'XZ')
  with0.rod((.0,.0,.0),(0,-.009,.0),.0038,a.gilt,23)
  for s in [-1.,1.]:
   with0.rod((.003*s,-.0081,.0),(.003*s,-.0081,-.017),.0013,a.electrum,11)
  with0.rod((-.004,-.008,-.017),(.004,-.008,-.017),.0011,a.gilt,13)
 applied(a,with0,'Base')
 from cast.props import hilt
 Q0=qq(Z,math.degrees(theta))@qq(X,156.66 if ma else 151.29)
 p+=rot(theta)@V((0,-.008,-.017))*H
 p+=Q0@V((0.,0.,.132))
 g=a.group('Weapon • clipped emitter')
 with g.xf(p,Q0):
  hilt(g,a,(0.,0.,0.),.941)
 applied(a,g,'Base')
def habit(a):
 ma=a.edition==8
 dress(a,'chair')
 a.coat=fabric('211822' if ma else '4b2d31','silk')
 a.linen=fabric('271c28' if ma else '413030','linen')
 a.trim=fabric('4a2c30' if ma else '684237','braid')
 a.mantle=fabric('351c2a' if ma else '41282d','silk')
 a.strap=surface('Girdle • red hide'+str(int(ma)),'#4e2a2b' if ma else '#4d302e',.469,.084,'brown_leather',.259,.551,.00043,variation=.264,locked=True)
 if ma:
  a.velvet=decorated('Mirial • copper forearms','683831','afa077','Gyre.png',.526)
  a.tab=decorated('Mirial • starflower','291d24','aa7553','Vespers.png',.279)
 a.bodice=B=Basque(a)
 for s,S in SIDES:
  sleever(a,S,s)
  trousers(a,S,s)
 kirtle(a,B)
 sash(a,B)
 if not ma:
  from atelier.shadow import cloak
  cloak(a,B)

