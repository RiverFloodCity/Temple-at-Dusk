"""Padawan field dress. Double-faced wine wool over the russet travel sleeves,
indigo leggings, a double belt, woven breech panel and two inactive sabres."""
from atelier.cutter import *
from atelier.flow import press
from atelier.fittings import boots
class Plum(Bodice):
 def ripple(self,t,z):return super().ripple(t,z)*(.39+.41*step(z,.693,.42))
 def make(self):
  a,H=self.a,self.H
  d=self.d;top=self.top
  self.mid=.562+d*.41
  self.curve=[(.374,.139,.116,-.004),(.426,.132,.104,-.004),(.462,.123,.097,-.004),(.509,.113,.084,-.006),
              (.537,.104,.078,-.008),(self.mid,.096,.071,-.011),(.582,.091,.068,-.012),(.614,.084,.062,-.013),
              (.642+d,.08,.061,-.015),(.674+d,.086,.064,-.019),(.711+d,.098,.077,-.021),(.733+d,.099,.079,-.02),
              (.762+d,.104,.072,-.016),(.785+d,.116,.063,-.01),(.8+d,.108,.058,-.008),
              (.816+d,.089,.052,-.01),(.825+d,.068,.049,-.01),(.836+d,.047,.043,-.012),
              (top-.016,.042,.039,-.012),(top+.007,.041,.038,-.013),(top+.008,.042,.039,-.013),
              (top+.013,.042,.04,-.013),(top+.0135,.041,.039,-.013)]
  def sample(name,low,high,nrow,skirt=False):
   n=112;rows=[];wts=[]
   lo=np.linspace(low,high,nrow)
   if skirt:lo[:4]=[low,low+.0021,low+.0042,low+.0092]
   else:lo[-5:]=[top-.009,top+.004,top+.007,top+.011,high]
   for zz in lo:
    row=[]
    for j in range(n):
     ang=tau*j/n;front=cos(ang)
     z=zz
     drop=step(z,.52,.412)
     z+=drop*(.012*front-.004+.0027*sin(5*ang+.27)+.00151*cos(12*ang+1.3))
     ease=drop*(.0024*cos(11*ang+.43)+.002*sin(21*ang+17*z))
     seam=abs(sin(5*ang+z*.95-.55))
     bodice=.0028*math.exp(-((z-self.mid-.027)/.051)**2)*cos(94*z+3.11*sin(3*ang+z*21))
     bodice-=.000794*math.exp(-seam**2/.003)
     p=self.point(ang,z,offset=port(ease+bodice+.00166 if skirt else bodice,-.004,.007))
     row.append(p)
     wts.append(foldweight(z,self.mid,ang) if skirt else self.weight(z))
    rows.append(row)
   if skirt:sel=lambda i,j:1 if i in (0,2) else 2 if i==1 else 0
   else:sel=lambda i,j:1 if i in (nrow-2,nrow-4) else 2 if i in (nrow-3,nrow-5) else 0
   ob=surfaceloft(a,name,rows,[a.coat,a.russet,a.band],weights=wts,wrap=True,thick=.0027,sections=sel)
   if skirt:press(a,ob,n,1)
   if not skirt and a.lod<2:
    seams(a,self,rows,wts,ob)
  sample('Reed • tunic',self.mid-.012,top+.0134,62)
  sample('Reed • riding skirt',.409,self.mid+.005,31,True)
  # High neckline, small pendant and piped inset echoing the central pattern.
  rows=[]
  for j in range(25):
   u=j/24.
   z=lerp(.746+d,top+.003,u)
   e=.0136*sin(pi*u)**.78
   row=[]
   for k in range(13):
    w=k/6.-1
    row.append(self.front(w*(e+.0021),z,.0032+.00058*(1.-w*w)))
   rows.append(row)
  surfaceloft(a,'Reed • pintuck',rows,[a.plum,a.russet],bone='Chest',thick=.0017,sections=lambda i,j:int(j in (0,11)))
  g=a.group('Reed • neck pin',.000331)
  with g.xf(self.front(0.,top-.005,.00496),s=H):
   g.extrude([(-.0146,.004),(.0146,.004),(.004,-.0043),(0,-.013),(-.004,-.0043)],-.0012,.00261,a.brass,'XZ')
   g.rod((0.,0.,0.),(0.,-.00247,0),.0031,a.silver,19)
  applied(a,g,'Chest')
def port(v,u,w):return max(u,min(w,v))

def braces(a,S,s):
 H=a.H;q=a.j0('upperarm01.'+S);e=a.j0('lowerarm01.'+S);w=a.j0('wrist.'+S)
 Z0=(w-e).normalized();u=Z0.cross(-Y).normalized();out=u.cross(Z0).normalized()
 T=M((out,u,Z0)).transposed().to_quaternion()
 span=(w-e).length
 profile=[(.103,.0341),(.121,.0348),(.143,.0346),(.171,.0341),(.252,.0348),(.314,.0349),(.38,.034),(.552,.032),(.737,.028),(.751,.028),(.784,.027),(.896,.024),(.931,.024),(.95,.023),(.97,.021)]
 n=52;rows=[]
 for z,r in profile:
  row=[]
  for k in range(n):
   t=tau*k/n
   rim=r*(1.+.05*cos(2.*t))+.00038*cos(6*t+z)
   h=z+.092*step(z,.373,.119)*(1-cos(t*.999))-.035*step(z,.81,.94)*sin(t)*s
   row.append(e+T@V((H*rim*cos(t),H*rim*sin(t),span*h)))
  rows.append(row)
 surfaceloft(a,'Vambrace • cuff '+S,rows,[a.strap,a.russet,a.inset],bone='Sleeve.'+S,wrap=True,thick=.003,sections=lambda i,j:1 if i in (0,2,11,13) else 2 if j in (11,12,13) else 0)
 g=a.group('Vambrace • lattice '+S,.00032)
 g.rope(rows[0],.00117,a.inset,7,loop=True)
 g.rope(rows[-1],.00117,a.inset,7,loop=True)
 for i,t in enumerate((.348,.548,.8)):
  y=(.0355,.033,.0287)[i]
  with g.xf(e,T,H):
   with g.xf((0.,s*y,t*span/H),r=(-s*pi/2,0,0)):
    g.rounded((0.,0,0.),(.016,.026,.0031),.006,a.inset,'XY')
    g.cyl((0.,0.,.002),.0052,.0033,a.brass,21)
    g.cyl((0.,0.,.0041),.0038,.0016,a.silver if i==0 else a.black,21)
  g.rope([rows[j][(11 if s>0 else 39)+i] for j in range(1,len(rows))],.000835,a.inset,6)
 applied(a,g,'Sleeve.'+S)
def arm(a,S,s,one):
 # Warm clay-dyed cloth under the spiral bindings is fully opaque.
 p=[(-.243,.008),(-.194,.021),(-.148,.031),(-.058,.034),(.051,.0356),(.129,.034),(.215,.032)]
 for t in (.243,.39,.537,.684):
  r=.031-.007*(t-.2)
  p.extend([(t,r),(t+.002,r+.0016),(t+.011,r+.0023),(t+.069,r+.0021),(t+.081,r+.0016),(t+.084,r-.0003)])
 p.extend([(.846,.026),(.932,.025),(.976,.024),(1.,.024),(1.07,.026),(1.14,.027),(1.26,.028),(1.41,.025),(1.72,.022),(1.94,.019),(2.,.019)])
 mats=[a.clay,a.coat,a.plum,a.russet]
 sel={i:1 for i in range(5)}
 for k in range(7,31,6):
  for j,m in enumerate([3,1,2,1,3]):sel[k+j]=m
 one('Bound sleeve',*[list(u) for u in zip(*p)],mats,sel,fold=.00141)
 braces(a,S,s)

def vest(a):
 dress(a,'page')
 a.coat=wine()
 a.trim=fabric('#292531')
 a.linen=fabric('603239')
 a.mantle=surface('Mulberry • satin','#943853',.476,.064,'rough_linen',.22,.372,.000399,Sheen_Weight=.24,locked=True)
 a.band=fabric('492636')
 a.plum=surface('Plum • bindings','#46232f',.553,.081,'brown_leather',.146,.291,.000491,variation=.27,locked=True)
 a.strap=surface('Oxide • boot tops','#5e2624',.461,.119,'brown_leather',.26,.548,.000492,variation=.324,locked=True)
 a.clay=fabric('b45232')
 a.brass=surface('Oxide • brass','#cfab76',.317,.776,repeat=.093,bump=.00005,locked=True)
 a.russet=surface('Oxide • rust','#994635',.463,.071,'brown_leather',.148,.42,.00041,variation=.316,locked=True)
 a.inset=surface('Oxide • braid','#371f23',.496,.111,'brown_leather',.24,.568,.00043,locked=True)
 a.bodice=B=Plum(a)
 for s,S in SIDES:
  sleever(a,S,s)
  trousers(a,S,s)
  boots(a,S,s)
  button(a,S,s)
 knots(a,B)


def knots(a,B):
 H=a.H;g=a.group('Double belt • lozenge',.000491)
 silver=surface('Purse • chalk nickel','#c4b3a0',.323,.691,repeat=.082,bump=.000035,locked=True)
 edge=a.inset;line=a.russet
 def band(t,n=1,h=0.,e=0.):
  center=B.mid-.007
  wave=abs(sin(t))**1.46
  z=center+.003+.025*wave+.004*sin(t-.9) if n>0 else center-.009-.049*wave+.0037*sin(t*2-.6)
  return B.point(t,z+h,.011+e+(n>0)*.0035-(.00482 if n>0 else .00281)*wave)
 for n in [-1,1]:
  rows=[];wts=[]
  for j,z in enumerate((-.0113,-.0107,-.0083,-.0076,.0076,.0083,.0106,.0113)):
   row=[]
   for i in range(128):
    t=tau*i/128
    p=band(t,n,z,.00071*cos(j*1.77))
    row.append(p);wts.append(B.weight(p.z/H))
   rows.append(row)
  surfaceloft(a,'Cross belt • %d'%n,rows,[a.russet,a.inset],weights=wts,thick=.0041,sections=lambda i,j:int(i in (0,6)),wrap=True)
  for sign in (-1.,1.):
   for j in range(118):
    pts=[band((j+u)*tau/118,n,.0088*sign,.00117) for u in (0.,.39,.63)]
    g.rope(pts,.00036,edge,5)
 def hexagon(p,r,width=1):
  with g.xf(p,r,H*width):
   outline=[(.024*cos(t),.0182*sin(t)) for t in np.arange(6)*tau/6]
   for scale0,y,h,m in [(1.09,-.004,.009,edge),(1.,-.007,.006,a.brass),(.937,-.008,.0021,silver),(.812,-.00836,.002,line),(.781,-.0091,.001,silver)]:
    g.extrude([(x*scale0,z*scale0) for x,z in outline],y,h,m,'XZ')
   for sign in [-1,1]:
    g.rod((.0227*sign,-.004,0),(.0227*sign,-.0091,0),.00132,a.brass,16)
 hexagon(band(0.,1,-.005,.001),0)
 for s,S in SIDES:
  t=s*.434
  with g.xf(band(t,1,0,.002),(0,-s*.27,t),H):
   g.rounded((0,0,0),(.006,.009,.028),.002,silver,'XZ')
   g.rod((0.,0.,0.),(0.,-.0056,0),.00183,a.brass,16)
  t=s*(1.109 if 'gird' in sc().get('Variant','').split('+') else 1.222)
  with g.xf(band(t,-1,0,.002),t,H):
   g.rounded((0,0,0),(.024,.005,.018),.0024,edge,'XZ')
   for sg in [-1,1]:
    g.rod((sg*.007,0,0),(sg*.007,-.0035,0),.00236,a.brass,15)
  t=s*(2.414 if 'gird' in sc().get('Variant','').split('+') else 1.965)
  with g.xf(band(t,1,-.009,.0047),t,H):
   g.rounded((0.,0.,-.002),(.058,.022,.038),.008,a.strap,'XZ')
   g.rounded((0.,-.012,.004),(.054,.008,.019),.006,line,'XZ')
   g.rod((0,-.014,-.002),(0,-.018,-.002),.00241,a.brass,24)
  t=s*(.645 if 'gird' in sc().get('Variant','').split('+') else .898)
  tail=band(t,1,0.,.005)
  with g.xf(tail,t,H):
   g.rounded((0.,0.,0.),(.016,.012,.024),.005,a.strap,'XZ')
   g.rod((0.,0.,.001),(0.,-.023,.001),.0061,edge,27)
   g.rod((0.,-.022,.001),(0.,-.026,.001),.0048,silver,24)
  hilt(a,S,s,tail+rot(t)@V((0,-.025,.001))*H)
 applied(a,g,'Base')
 # Rounded lozenge at the hip, dropping to a point over the legs. Bias cut
 # to sit clear of the flared hem as either thigh comes forward.
 m=decorated('Brocade • paired petals','#92354d','#51202f','Blossom.png',.163)
 n=34;rows=[];wt=[]
 for j in range(49):
  q=j/48
  z0=B.mid-.011-q*.206
  row=[]
  for i in range(n):
   f=i/(n-1);x=2.*f-1.
   z=z0+.004*x*sin(q*3.8)
   dx=.0194+.0232*step(q,.03,.656)-.04*step(q,.713,1.)
   theta=(dx*x+.0089*sin(q*2.61))/(.132+.024*q)
   edge=.0119+.011*step(q,.034,.709)+.0021*sin(4*pi*f+q*3.)
   p=B.point(theta,z,edge)
   row.append(p);wt.append(foldweight(z,B.mid,theta))
  rows.append(row)
 ob=lay(a,'Brocade • reed blossom',rows,[m,a.plum],wt,period=.357,rev=True,sections=lambda i,j:int(j in [0,n-2]))
 # Refer the full height of the flower to the cut edges of this single panel.
 uv=ob.data.attributes['loom']
 uv.data.foreach_set('vector',np.array([(j/(n-1),1-i/48.,0.) for i in range(49) for j in range(n)],'f').ravel())
 press(a,ob,n,3.06)

def hilt(a,S,s,p):
 from atelier.fittings import Drop
 U=qq(Z,14.*s)@qq(X,161.)
 g=a.group('Short hilt' if s<0 else 'Long hilt',.000267)
 m=surface('Page • nickel','#c0b5a8',.291,.743,repeat=.094,bump=.000064,locked=True)
 b=a.black;k=a.brass;v=a.inset
 with g.xf(p,U,.887 if s<0 else 1.):
  g.lathe((0.,0.,0.),[(.004,-.032),(.018,-.029),(.018,-.022),(.02,-.018),(.02,-.012),(.015,-.005),(.015,.009),(.017,.021),(.018,.024),(.018,.035),(.015,.039),(.015,.126),(.0157,.129),(.015,.149),(.018,.151),(.018,.158),(.013,.166),(.013,.172),(.022,.175),(.022,.194),(.018,.195),(.012,.195),(.011,.181)],[b,m,b,m,m,v,b,m,m,m,m,k,m,b,m,m,b,m,m,k,b,b],52,cap=True)
  g.cyl((0.,0.,.181),.01,.004,b,32)
  for i in range(7):
   with g.xf(r=i*tau/7):
    g.rounded((0.,.01452,.087),(.0062,.0015,.082),.00143,b,'XZ')
    if i in (1,4):g.rounded((0.,.01572,.084),(.0039,.0012,.071),.00125,m,'XZ')
  for z in (-.024,.029,.041,.14,.146,.183):
   r=.018 if z<.036 or z>.18 else .015
   g.hoop((0,0,z),r,.00089,b,38,6)
  for side in (-1,1):
   g.rod((0.,0.,.056),(side*.019,0.,.056),.009,m,24)
   g.rod((side*.019,0.,.056),(side*.021,0.,.056),.0066,k if s>0 else b,24)
   with g.xf((side*.021,0.,.18)):
    g.rounded((0.,0.,.006),(.0026,.021,.047),.004,m,'YZ')
    g.rod((0.,0.,0.),(side*.0028,0.,0.),.0048,b,21)
  with g.xf((0,.0145,.105)):
   g.rounded((0,.0006,0),(.017,.013,.035),.0036,m,'XZ')
   for j in range(5):g.rounded((0,.0077,j*.0053-.011),(.011,.0014,.0027),.00063,k,'XZ')
 bone='Suspender.'+S
 applied(a,g,bone)
 a.patterns.append(Drop(a,p,U,s,bone,a.patterns[0]))


def wine():
 n='Wine • raised nap'
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,'#5c1924')
 p=g.node('Attribute',attribute_name='cut').outputs['Vector']
 uv=g.vec('MULTIPLY',p,(3.47,3.47,3.47))
 weft=g.wire(g.node('RGBToBW'),g.tex(findmap('rough_linen','disp'),uv,'Non-Color',box=True))
 thick=g.noise(p,191,4.42,.651,.112)
 patina=g.noise(p,26,3.28,.538,.264)
 variation=g.noise(p,5.34,2.1,.568)
 fleck=g.noise(p,843,3.71,.663)
 mar=g.mix('#491520','#772935',g.map(patina,.031,.972,0.,1.))
 richness=g.mul(g.madd(weft,1.108,.561),g.madd(variation,.621,.65),g.madd(thick,.624,.662),g.madd(fleck,.475,.761))
 n=g.bump(fleck,.000364,.381)
 n=g.bump(weft,.00077,.482,n)
 n=g.bump(thick,.000211,.307,n)
 g.result(g.bsdf(g.tint(mar,richness),g.madd(thick,.262,.463),.03,n,Sheen_Weight=.226,Sheen_Tint='#a54f51',Sheen_Roughness=.553,Specular_IOR_Level=.217))
 return m

def seams(a,B,rows,wts,ob):
 # Princess seams at front and back and a graduated, inset yoke.
 H=a.H
 g=a.group('Reed • flat felled seams')
 line=fabric('813739','silk')
 welt=fabric('41181c')
 for s,S in SIDES:
  for angle in (.776,1.595,2.578):
   path=[]
   path2=[]
   for j in range(54):
    f=j/53
    col=(angle+.061*sin(pi*f)-.108*cos(tau*f+.6)*step(f,.21,.913))*s*112/tau
    p=rows[j][floor(col)].lerp(rows[j][floor(col)+1],col-floor(col))
    n=V((sin(s*angle)*.72,-cos(angle),.315*step(f,.528,.924))).normalized()
    p+=n*.00107
    path.append(p)
    path2.append(p+V((cos(angle),s*sin(angle),0))*.00362)
   g.rope(path,.00107,welt,6)
   g.rope(path2,.00072,line,6)
   for j in range(5,52):
    for u in (0.,.534):
     g.rod(path2[j].lerp(path2[j+1],u)+V((0.,-.00039,.0002)),path2[j].lerp(path2[j+1],u+.27)+V((0.,-.00039,.0002)),.000312,line,5)
  # A twin line runs down the bib and underneath the armhole.
  for off in (.0,.0033):
   path=[]
   for j in range(63):
    t=j/62
    ang=(.119+.972*t)*s
    z=B.top-.0638-.029*cos(1.23*pi*t)+off-.008*sin(2.72*pi*t)
    path.append(B.point(ang,z,.00197))
   g.rope(path,.00117 if not off else .00055,welt if not off else line,7)
 o=g.finish()
 attr(o,'cut','FLOAT_VECTOR','POINT',g.v)
 bind(o,a.armature,weights=[B.weight(p[2]/H) for p in g.v])
def button(a,S,s):
 A=a.j0;H=a.H
 q=A('upperleg01.'+S);k=A('lowerleg01.'+S);w=A('foot.'+S)
 g=a.group('Reed • boot tabs '+S,.00027)
 # Bent brass tongues over a leather fly at each calf.
 for i in range(5):
  v=.22+.096*i
  d=.028+.012*step(v,.21,.648)
  point=w.lerp(k,v)
  with g.xf(point,r=s*1.504,s=H):
   g.rounded((0,-d*.91,0.),(.023,.0051,.0103),.0024,a.inset,'XZ')
   g.rounded((0,-d*.91-.0026,0.),(.013,.0032,.0112),.0023,a.brass,'XZ')
   g.rounded((0,-d*.91-.0042,0.),(.009,.0015,.0076),.0023,a.strap,'XZ')
   g.rod((0.,-d*.91-.0044,0.),(.006,-d*.91-.0052,0.),.000749,a.brass,9)
 applied(a,g,'Shin.'+S)
 # Russet inset worked into the outer leg, solid cloth with a contrast border.
 rows=[];weights=[]
 leg=next(o for o in a.co.objects if ' • Trouser leg '+S in o.name)
 vs=list(leg.data.vertices);n=44 if a.lod<2 else 24
 if a.lod>=2:return
 for count in range(6):
  t=4.016+1.176*count
  band=[]
  for i in range(17):
   f=i/16
   u=t+.89*f
   row=[]
   for j in range(15):
    h=(j/7.-1)*(3.07*(1.-abs(2.*f-1.))+.115)
    p=s*(10.23+h)
    def ring(ix):
     return vs[n*ix+floor(p)%n].co.lerp(vs[n*ix+(floor(p)+1)%n].co,p-floor(p))
    loc=ring(int(u)).lerp(ring(int(u)+1),u-int(u))
    loc+=V((s*.0035,-.0013,.0))
    row.append(loc);weights.append(linear_combo('Thigh.'+S,'Shin.'+S,step(np.interp(u,[4,5,6,7,8,9,10,11,12],[.34,.52,.64,.72,.86,.94,.98,1.04,1.09]),.79,1.25)))
   band.append(row)
  surfaceloft(a,'Reed • copper gussets '+S,band,[a.russet,a.inset],weights=weights,thick=.0012,rev=s>0,sections=lambda i,j:int(j in (0,13)))
  weights=[]

