"""Flight line, deck coveralls and officer's olive drab. A closed welted seam
is cut following the bodice. All measures normalized by the height except
where the insignia, helmet or facial hair need real units.
"""
from atelier.cutter import *
from mathutils.bvhtree import BVHTree

def uniform_cut(c):
 from cast.steward import temples,filaments
 temples(c)
 R=c.R;a=c.a
 mesh=a.skin_surface.data
 m=np.array((0.,0.,a.j0('eye.L').z))
 tree=BVHTree.FromPolygons((np.array([v.co[:] for v in mesh.vertices])-m)*1000.,[list(p.vertices) for p in mesh.polygons])
 seeds=[]
 for i in range(3710 if not c.small else 1199):
  side=R.choice([-1,1]);r=.4+R.uniform(0.,23.)+.58*R.normal()
  z=-62.7-.211*r+.36*R.normal()-R.random()*(6.32-.043*r)
  pt,normal,_,d=tree.ray_cast((side*r,-219.,z),Y)
  if pt and pt.y>-167 and normal.y<-.31:seeds.append(pt[:])
 p=np.array(seeds);n=len(p)
 x,y,z=p.T
 t=np.linspace(0,1,13)[None,:]
 def rand():return R.normal(0,1,(n,1))
 x=x[:,None];z=z[:,None]
 wing=np.clip((abs(x)-10.)/15.,0.,1.)
 r=R.random((n,1))
 u=np.clip(abs(x)/24.,0.,1.)
 l=1.152*np.sin(.35*x+.063*z)+.66*rand()
 hold=np.clip(z+75.21+6.83*u**2+l*.714,3.,19.)
 fall=t*hold*(.743+r*.276)
 shift=t*np.sign(x)*np.clip(1.84+12.4*u-4.18*u**2+l,1.8,14.2)
 h=shift*(.229+.409*wing)-.418*fall
 pt=p[:,None,:]+np.zeros((n,t.size,3))
 pt[:,:,0]+=shift+.471*np.sin(6*t+x*.526)*t+.493*rand()*t
 pt[:,:,1]+=.422+h-(2.36+.925*rand())*np.sin(t*2.743)+.413*t*np.cos(x*.721+8.2*t)
 pt[:,:,2]-=fall+.663*t*np.sin(10.18*t+x*.291)+(.545*rand())*t
 pt+=R.normal(0,.558,(n,1,3))*(t**2.31)[:,:,None]
 level=.301+.097*np.cos(.781*x)+.061*np.sin(z*.327)+.221*rand()+.191*wing
 print('Brush',n,pt[:,0,1].min(),flush=True)
 filaments(c,'Lip • swept wings',pt*.001+m,np.digitize(level[:,0],[.413,.685]),.875)

def costume(a):
 deck=a.edition==25
 dress(a,'page' if deck else 'field')
 a.style['tailored_shell']=True
 colors=('cdc2af','e3d9c4','9e937e','d9cbb0','aea697') if deck else ('545744','5c5e4a','343529','767460','4b4d41')
 salver(a,'Line',colors,('linen','linen','linen','silk','linen'))
 a.strap=surface('Service • black hide','#201e21',.437,.031,'brown_leather',.219,.36,.00043,variation=.19)
 if deck and 'grease' in sc().get("Variant","").split("+"):
  from atelier.earpiece import twill
  a.coat=twill()
 a.bodice=B=Tunic(a)
 if deck and "hardhat" in sc().get("Variant","").split("+"):
  from atelier.earpiece import protect
  protect(a)
 for s,S in SIDES:
  sleever(a,S,s)
  trousers(a,S,s)
  from atelier.fittings import boots
  boots(a,S,s)

class Tunic(Bodice):
 def make(self):
  a=self.a
  self.deck=deck=a.edition==25
  t=self.top;m=self.mid
  self.curve=[(z,w*(.98 if deck else 1.),d,y) for z,w,d,y in self.curve if z>=.562][1:]
  self.curve=[(z,w*(1.+.028*step(z,.75,.59)),d*(.966 if not deck else 1.035),y) for z,w,d,y in self.curve]
  self.curve=[(m-.044,.101,.071,-.013) if deck else (m-.033,.091,.064,-.009),(m-.021,.095,.069,-.012),(m-.003,.088,.064,-.015),(m+.006,.088,.064,-.015),(m+.018,.092,.067,-.015)]+[v for v in self.curve if v[0]>m+.022 and v[0]<t]
  self.curve+=[(t-.003,.044,.041,self.cy),(t+.003,.043,.04,self.cy),(t+.004,.042,.04,self.cy)]
  # Fair the measured stations before subdividing the cut.
  zs=np.array([q[0] for q in self.curve])
  assert np.all(zs[1:]>zs[:-1]),self.curve
  steps=np.linspace(zs[0],zs[-1],113)
  ys=np.array([[np.interp(h,zs,row) for h in steps] for row in list(zip(*self.curve))[1:]])
  for _ in range(5):ys[:,1:-1]=.5*ys[:,1:-1]+.25*(ys[:,2:]+ys[:,:-2])
  self.curve=list(zip(steps,*ys))
  self.zs=list(steps);N=96
  zs=self.zs[::2]
  rows=[[self.point(u,z) for u in np.linspace(0.,tau,N,endpoint=False)] for z in zs]
  weights=[self.weight(z) for z in zs for i in range(N)]
  surfaceloft(a,'Jacket • waist seam',rows,a.coat,weights=weights,wrap=True,thick=.0026)
  self.band()
  boards(self)
  tailoring(self)
  waist(self)

 def ripple(self,u,z):
  t=z-self.mid
  relief=.00148*sin(143*t+2.4*cos(3*u)+sin(7.311*u))*(1.-step(t,.006,.091))
  stretch=-.00231*math.exp(-((abs(sin(u))-.486-.32*t)/.056)**2)*step(t,.07,.149)
  return (super().ripple(u,z)*(.878 if self.deck else .397)+relief+stretch)*(.16+.84*step(t,.011,.047))
 def band(self):
  a=self.a;t=self.top
  rows=[]
  for dz,r in [(-.021,.051),(-.014,.049),(-.011,.047),(-.009,.047),(-.004,.045),(.002,.044),(.011,.042),(.012,.042),(.013,.042),(.0136,.042)]:
   row=[]
   for u in np.linspace(.044,tau-.044,97):
    y=self.cy-.0031*cos(u)-step(dz,-.003,.021)*.0055
    row.append(V((r*sin(u),y-r*cos(u),t+dz-(.0061 if self.deck else .0123)*cos(u)-(.0023 if self.deck else .0061)))*self.H)
   rows.append(row)
  surfaceloft(a,'Collar • Mandarin',rows,[a.coat,a.linen],bone='Chest',thick=.00386,sections=lambda i,j:int(i==7))
  g=a.group('Welt • upper collar')
  for j in [2,7]:
   g.rope([p+V((sin(u),-cos(u),0))*.0011 for p,u in zip(rows[j],np.linspace(.044,tau-.044,97))],.00094,a.trim if j==2 else a.linen,7)
  applied(a,g,'Chest')

def sleeve(a,S,si,one):
 ts=np.linspace(-.195,1.813,59)
 xs=[-.195,-.156,-.084,.13,.38,.721,.828,.96,1.08,1.217,1.364,1.541,1.65,1.771,1.813]
 rs=[.002,.027,.041,.045,.042,.038,.037,.037,.036,.036,.036,.034,.032,.034,.026]
 deck=a.edition==25
 o=one('Blouse',ts,np.interp(ts,xs,rs),a.coat,{},scale=1.028 if deck else .977,fold=.00361 if deck else .00239)
 if deck:patch(a,S,si,o,ts)
 one('Buttoned cuff',[1.777,1.79,1.806,1.844,1.95,1.97,1.978],[.033,.034,.034,.032,.031,.031,.031],[a.coat,a.trim],{1:1,4:1},fold=.00063)
 one('Inside facing',[1.814,1.822,1.92,1.946],[.026,.025,.021,.0195],[a.linen,a.trim],{2:1},fold=.00058)


def fuse(b,g):
 if not g.v:return
 return applied(b.a,g,w=[b.weight(p[2]/b.H) for p in g.v])
def tailoring(b):
 a=b.a;H=b.H;t=b.top;m=b.mid;deck=b.deck
 # Horizontal yoke, overlaid centre seam with a small open zip at the top.
 if deck:
  g=a.group('Coveralls • cut yoke')
  for psi in (0.,pi):
   for d in (0.,.003):
    line=[]
    for u in np.linspace(-1.61,1.61,109):
     h=t-.106+.017*sin(u)**2+.0031*cos(4*u)+d+.027*psi/pi
     line.append(b.point(u+psi,h,.00078))
    g.rope(line,.000849,a.trim if not d else a.linen,6)
  for s in (-1,1):
   line=[b.point(s*(.612+.082*sin((z-m)*28)),z,.00063) for z in np.linspace(m-.016,t-.101,92)]
   g.rope(line,.000773,a.trim,6)
  fuse(b,g)
  xs=[-.0101,-.0095,-.008,-.007,-.0038,-.0025,.0026,.003,.0073,.0083,.0092]
  rows=[];wts=[]
  for h in np.linspace(m-.01,t-.017,61):
   rows.append([b.front(x,h,.00283+.00054*cos(514*x)) for x in xs])
   wts.extend([b.weight(h)]*len(xs))
  surfaceloft(a,'Storm fly',rows,[a.coat,a.linen,a.trim],thick=.00193,weights=wts,sections=lambda i,j:2 if j==5 else int(j in (2,8)))
  g=a.group('Fastener • flat zipper',.000314)
  for i,h in enumerate(np.linspace(t-.0201,t-.047,29)):
   with g.xf(b.front(0,h,.00379)):
    g.rounded(((-1)**i*.000464,0,0),(.00462,.00144,.00134),.00041,a.black,'XZ',3)
  with g.xf(b.front(0,t-.031,.00414),(.12,0,.032)):
   g.rounded((0,-.0014,0),(.012,.0047,.013),.004,a.black,'XZ')
   g.border(rounded(.0078,.022,.0036,6),-.006,.002,.00152,a.silver,'XZ')
   g.block((0.,-.00441,.006),(.003,.0066,.003),a.black)
  fuse(b,g)
 else:
  g=a.group('Tunic • side fastening')
  path=[(-.887,t-.019),(-.801,t-.028),(-.761,t-.043),(-.663,t-.113),(-.588,t-.127),(-.49,t-.132),(.351,t-.132),(.481,t-.139),(.61,m+.027),(.648,m-.018)]
  # round each corner with Chaikin's method before projecting
  for _ in range(4):
   path=[path[0]]+[(lerp(x,u,k),lerp(y,v,k)) for (x,y),(u,v) in zip(path,path[1:]) for k in (.25,.75)]+[path[-1]]
  def edge(du,dz,d):return [b.point(u+du,z+dz,d) for u,z in path]
  for du,dz,d,r,ma in [(.0,.0,.00076,.00333,a.trim),(.004,.0012,.00162,.00287,a.coat),(.037,.005,.0008,.00081,a.linen)]:
   g.rope(edge(du,dz,d),r,ma,7)
  for side in (-1.,1.):
   g.rope([b.point(pi+side*(.642+.079*sin(z*31.7)),z,.00067) for z in np.linspace(m-.016,t-.031,100)],.00109,a.trim,7)
  fuse(b,g)
  flightbar(b)
def flightbar(b):
 a=b.a
 # Insignia sits at the local tangent on the left breast.
 alloy=surface('Service • gunmetal plate','#9b968d',.341,.78,repeat=.099,bump=.000032,variation=.097)
 colors=['15549d','b1552e','73251c','d08a38']
 badge=[mat('Service • enamel '+x,x,.287,.35,Coat_Weight=.461,Coat_Roughness=.144) for x in colors]
 g=a.group('Insignia • fleet tilework',.000683)
 z=b.top-.094;t=.359
 p=b.point(t,z,.0067)
 x=(b.point(t+.14,z)-b.point(t-.14,z));x.normalize()
 up=(b.point(t,z+.016)-b.point(t,z-.016));up.normalize()
 y=up.cross(x).normalized();up=x.cross(y)
 with g.xf(p,M((x,y,up)).transposed().to_quaternion()):
  g.rounded((0.,.001,-.0),(.0946,.0096,.0354),.0022,alloy,'XZ')
  for i in range(6):
   for j in range(2):
    with g.xf(((i-2.5)*.01493,-.00461,(j-.5)*.01576)):
     g.rounded((0,0,0),(.01427,.00264,.01446),.0012,a.black,'XZ')
     g.rounded((0,-.00171,0),(.01292,.00313,.01289),.00112,badge[0 if j else 2 if i<4 else 1],'XZ')
 applied(a,g,'Chest')
def waist(b):
 a=b.a;m=b.mid;deck=b.deck
 w=.0174 if deck else .0215
 u=np.linspace(0,tau,104,endpoint=False)
 def point(t,h,d=0):
  y=-.0124
  w=(.0986-.00254*h/.017) if deck else .09937;r=.0725 if deck else .07362
  return V(((w+d)*sin(t),y-(r+d)*cos(t),m+h-.00236*cos(t+.613)+.0014*sin(t-.52)))*a.H
 rows=[[point(t,h*w,d) for t in u] for h,d in [(-1,0),(-.97,.0015),(-.923,.002),(-.86,.002),(-.818,.0017),(-.48,.00151),(.38,.00161),(.86,.00175),(.89,.0023),(.966,.0021),(1.,0.)]]
 surfaceloft(a,'Service belt',rows,[a.strap,a.black],bone='Base',thick=.0051,wrap=True,sections=lambda i,j:int(i in (2,8)))
 alloy=surface('Service • brushed dural','#b7b2ac',.324,.719,repeat=.079,bump=.000045,variation=.091,locked=True)
 g=a.group('Service belt • furniture',.000741)
 with g.xf(point(0,0,.0036),(-.05,-.022,0),.88 if deck else 1.047):
  g.rounded((0.,-.0055,.0),(.098,.016,.079),.009,alloy,'XZ')
  g.rounded((0.,-.014,.0),(.093,.003,.0743),.007,a.silver,'XZ')
  if not deck:
   for i in (-1.,1.):
    for j in (-1.,1.):g.oval((i*.0406,-.015,j*.0316),(.00191,.00131,.00191),alloy,12,5)
   with g.xf((0,-.016,0),(pi/2,0,0)):
    g.lathe((0,0,0),[(.026,0),(.025,.00361),(.022,.00371),(.021,.0025),(.016,.00244),(.0152,.00541),(.014,.00629)],[alloy,alloy,a.black,alloy,alloy,a.silver],42)
 for t in [-2.37,-1.183,-.438,.452,1.186,2.37]:
  with g.xf(point(t,0,.00221),t):
   g.rounded((0.,0.,0.),(.026,.009,(w*2+.004)*a.H),.003,a.strap,'XZ')
   g.oval((0,-.00451,.021),.00263,alloy,14,7)
 applied(a,g,'Base')
 if deck and "kit" in sc().get("Variant","").split("+"):
  from atelier.earpiece import toolbelt
  toolbelt(a,point)
 if not deck:
  rows=[];wts=[]
  for d in np.linspace(0.,1.,32):
   row=[]
   for t in np.linspace(.684,.684+tau+.066,146):
    z=m-.0125-.152*d
    k=(.00179*sin(7.94*t+d)+.00147*cos(19*t-1.86*d))*(1.-d*.55)
    dr=.0041*(1.-step(t,.684,.7))-.0041*step(t,6.951,7.008)
    x=.0904+.0428*d**.906+k+dr;y=.0637+.0357*d**.916+k+dr
    row.append(V((sin(t)*x,-.0124*(1.-d*.71)-y*cos(t),z-.0019*sin(3*t)))*a.H)
    wts.append(foldweight(z,m,t))
   rows.append(row)
  surfaceloft(a,'Officers tunic • skirt',rows,[a.coat,a.trim],thick=.00322,weights=wts,rev=True,sections=lambda i,j:int(j==1 or i==29))
def breeches(a,S,s,q,k,w):
 deck=a.edition==25
 N=80 if not a.lod else 48
 rows=[];wts=[];H=a.H
 def cut(t,u,off=0.):
  xs=[-.284,-.15,-.08,.035,.17,.32,.513,.677,.761,.861,.963,1.056,1.103,1.147,1.203,1.267,1.342,1.5]
  rs=[.045,.051,.054,.055,.055,.053,.052,.051,.049,.047,.044,.041,.042,.045,.038,.035,.034,.029] if deck else [.044,.05,.054,.053,.053,.055,.057,.053,.048,.045,.041,.039,.039,.039,.036,.034,.034,.03]
  r=np.interp(t,xs,rs)
  y=q.lerp(k,t) if t<=1 else k.lerp(w,t-1)
  y.x=lerp(s*.0374*H,y.x,step(t,-.136,.533))
  y.y=lerp(-.015*H,y.y,step(t,-.036,.381))
  if deck:
   r*=.791+.209*step(t,-.171,.15)
  else:
   # Taper the leg under the coat, retaining the drape below the hem.
   r*=.719+.367*step(t,.41,.764)-.087*step(t,.74,.92)
   y.y+=.0081*H*(1-step(t,.29,.732))
   y.x*=.902+.098*step(t,.369,.692)
  T=u+.171*t+.02*sin(t*14.)
  wrinkle=(.00239*sin(7*T+2.*t)+.00121*cos(14*T-5.71*t))
  pull=.0025*math.exp(-((t-.184)/.109)**2)*sin(44*t+7*sin(u))
  fold=math.exp(-((t-.983)/.249)**2)*(.00304*sin(43.*t+4.34*sin(u*2.11+t*5.37)+.63*s)+.00223*sin(64*t+cos(4*u+3.1*t)*1.56))
  fold+=.00278*math.exp(-((t-.782)/.247)**2)*sin(29*t+6.*cos(2*u)-.23*s)
  press=.00245*math.exp(-((sin(u)-.031)/.093)**2)*step(t,1.,.491)
  r+=off+(1. if deck else .583)*(wrinkle+pull+fold)+press*(.13 if deck else 1.11)
  return y+H*V((r*sin(u)*.904,-r*cos(u)*1.092,.0021*sin(3*u+t*5.)))
 def wt(t):
  if t<.37:return linear_combo('Base','Thigh.'+S,step(t,-.092,.368))
  return linear_combo('Thigh.'+S,'Shin.'+S,step(t,.779,1.217))
 for t in np.linspace(-.29,1.453,82):
  rows.append([cut(t,u) for u in np.linspace(0.,tau,N,endpoint=False)])
  wts.extend([wt(t)]*N)
 surfaceloft(a,'Coverall leg '+S,rows,a.coat if deck else a.mantle,weights=wts,wrap=True,rev=True,thick=.0022)


 # Single needle inset seam round the outside of the thigh.
 g=a.group('Inseam '+S)
 for u in [-.031,.031]:
  g.rope([cut(t,s*(1.547+u),.00066) for t in np.linspace(.013,1.23,137)],.00111,a.linen if deck else a.trim,6)
 ww=[]
 for p in g.v:
  t=(q.z-p[2])/(q.z-k.z)
  if t>1:t=1.+(k.z-p[2])/(k.z-w.z)
  ww.append(wt(t))
 applied(a,g,w=ww)
 if deck:
  # A deep bellows pocket assembled on the bias. Two shaped sections
  # turned into a facing flap, with a fine thread on either side.
  g=a.group('Tool pocket '+S)
  path=np.linspace(-.767,.767,32)
  for xa,xb,relief in [(.244,.635,.0031),(.208,.322,.0052)]:
   rows=[];wts=[]
   for h in [0.,.017,.09,.14,.24,.41,.66,.834,.911,.97,1.]:
    row=[]
    for u in path:
     t=lerp(xa,xb,h)+.015*h*(1.-(u/.767)**2)-.006*s*u
     d=relief+(.0054 if xa>.22 else .0049)*step(abs(u),.767,.592)*step(h,.99,.816)
     row.append(cut(t,u+1.276*s,d))
     wts.append(wt(t))
    rows.append(row)
   surfaceloft(a,'Pocket gusset '+S,rows,[a.coat,a.linen],weights=wts,rev=True,thick=.0028,sections=lambda i,j:int(i==8 or j in (1,29)))
   g.rope(rows[-1],.00123,a.trim,6)
   for j in [1,-2]:
    g.rope([row[j] for row in rows],.00118,a.linen,6)
  applied(a,g,w=[wt((q.z-p[2])/(q.z-k.z)) for p in g.v])
def boards(b):
 a=b.a;H=a.H;deck=b.deck
 # Set the upper epaulette against the shoulder slope by solving the
 # bodice section for height. The board stretches past the sleeve seam.
 for s,S in SIDES:
  t=b.top
  qs=np.linspace(-1,1,13)
  def upper(x,y):
   def ex(z):
    w,d,m=b.section(z)
    return (x/w)**2+((y-m)/d)**2
   lo=t-.058;hi=t+.003
   for i in range(9):
    z=(lo+hi)*.5
    if ex(z)<1:lo=z
    else:hi=z
   cap=a.j0('upperarm01.L').z/H
   return max(lo,cap+.0312-.271*(abs(x)-.087)-.0053*((y+.01)/.024)**2)
  rows=[]
  for i,u in enumerate([0.,.016,.031,.083,.179,.281,.37,.488,.571,.648,.777,.893,.955,.987,1.]):
   row=[]
   for v in qs:
    x=lerp(.045+v*v*.0047,b.shoulder+.027-.0048*v*v,u)
    y=-.011+.0015*cos(3.*x)+(.019 if deck else .021)*v
    z=upper(x,y)+(.00154 if deck else .0048)-.00177*v*v+.00177*step(u,.67,.98)
    row.append(V((s*x,y,z))*H)
   rows.append(row)
  surfaceloft(a,'Epaulette '+S,rows,[a.coat if deck else a.mantle,a.linen],bone='Chest',thick=.00641 if deck else .00731,rev=s>0,sections=lambda i,j:int(i in (1,11) or j in (1,10)))
  g=a.group('Shoulder braid '+S)
  for j in (1,11):
   line=[r[j]+Z*.00167 for r in rows]
   g.rope(line,.00113,a.linen if deck else a.trim,6)
  if not deck:
   with g.xf(rows[4][6],(0.,s*.38,0.)):
    g.cyl((0,0,.0013),.0074,.004,a.strap,22)
    g.cyl((0,0,.0035),.0058,.0016,a.black,24)
    g.oval((0,0,.00435),(.00361,.00361,.00077),a.silver,16,6)
  applied(a,g,'Chest')
def patch(a,S,s,o,ts):
 # Follow the sleeve head, including the change of bone across the shoulder
 # seam, so that the same pocket works with the forearm folded or lowered.
 cols=len(o.data.vertices)//len(ts)
 def local(i,j,relief):
  J=i*cols
  v=o.data.vertices[J+(j%cols)]
  center=V(np.mean([o.data.vertices[J+k].co[:] for k in range(0,cols,3)],axis=0))
  return v.co+(v.co-center).normalized()*relief,{o.vertex_groups[q.group].name:q.weight for q in v.groups}
 ang=int(-s*cols*.225)
 for start,end,lift in [(14,28,.0046),(13,18,.0092)]:
  rows=[];wts=[]
  for i in range(start,end+1):
   row=[]
   for r in range(-7,8):
    v,wt=local(i,ang+r,lift+.003*cos(r*pi/14))
    row.append(v)
    wts.append(wt)
   rows.append(row)
  surfaceloft(a,'Sleeve pocket '+S,rows,[a.coat,a.trim,a.linen],weights=wts,rev=False,thick=.0023,sections=lambda i,j:int(i==len(rows)-2 or j in (0,13))+int(i==1 and j not in (0,13)))


def ready(H,s):
 return dict(at=H*V((s*.064,.124+.0194*s,.593-.004*s)),fingers=(-s,.026-.058*s,-.406+.163*s),thumb=(-.042*s,-.378,.89),curl=(.224,.156,.188,.229,.243) if s==1 else (.246,.138,.168,.197,.229),pole=(s*.31,.42 if s>0 else .301,-1.),spread=-1.64,adduct=3.83,fan=(10.19,2.17,-4.96,-11.13))

