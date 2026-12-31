"""Strand grooms. Sample the performer's skull first. Every point is in rest metres."""
from cast.rig import *
from lib.finish import *
from mathutils.bvhtree import BVHTree

def rooted(a,name,pts,radii,m,bone='Head'):
 c=db.hair_curves.new(name+' · '+a.name)
 n,k=pts.shape[:2]
 c.add_curves([k]*n)
 c.attributes['position'].data.foreach_set('vector',np.ascontiguousarray(pts,dtype='f').ravel())
 r=c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT')
 r.data.foreach_set('value',np.ascontiguousarray(np.broadcast_to(radii,(n,k)),dtype='f').ravel())
 c.materials.append(m)
 o=obj(c.name,c,a.co,a.armature)
 o.parent_type='BONE';o.parent_bone=bone
 o.matrix_parent_inverse=(a.bones[bone] @ M.Translation((0,a.armature.data.bones[bone].length,0))).inverted()
 return o
def keratin(a,grey=.0):
 dye='#723124' if a.name=='Suvi' and a.style.get('ceremonial') else a.part.dye
 n='Keratin • '+dye+' · '+str(grey)
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,dye,.46)
 f=g.node('HairInfo').outputs
 tone=g.tint(dye,g.mul(g.madd(f['Random'],1.27,.47),g.madd(f['Intercept'],.46,.723)))
 if grey>0:tone=g.mix(tone,'#a79e93',g.map(f['Random'],1-grey,1-grey*.81,0,1))
 sh=g.node('BsdfHairPrincipled',parametrization='COLOR')
 for k,v in [('Color',tone),('Roughness',.362),('Radial Roughness',.395),('Coat',.039),('Random Roughness',.18),('IOR',1.49)]:g.set(sh,k,v)
 g.result(sh);return m
def unit(w):return w/np.maximum(np.linalg.norm(w,axis=-1,keepdims=True),1e-9)
def polar(t,q):return np.stack((np.sin(q)*np.sin(t),-np.sin(q)*np.cos(t),np.cos(q)+0*t),axis=-1)
def mixn(a,b,t):return a+(b-a)*t
class Scalp:
 def __init__(self,a):
  H=a.H;self.a=a
  self.H=H;self.p=a.part;self.R=np.random.default_rng(a.rng.randint(1,987655))
  self.small=a.lod>0
  self.g=keratin(a,.011 if a.edition in (2,14) else {'Oren':.066,'Salme':.18,'Ruen':.387,'Ysol':.047,'Maela':.11}.get(a.name,0))
  self.child=a.child
  self.curl=a.edition not in (3,15) and a.name in ('Eran','Ysol','Tero','Rani','Issa')
  self.fine_nape=(a.name=='Nalo' and 'fade' in sc().get('Variant','').split('+')) or ('nape' in sc().get('Variant','').split('+') and a.name in ('Oren','Nalo','Eran','Salme'))
  self.steward=a.name=='Ruen' and 'steward' in sc().get('Variant','').split('+')
  if self.steward:self.fine_nape=True
  self.crop=a.name in ('Eran','Oren','Ruen','Nalo','Salme','Tero','Milo','Una')
  self.young=a.name in ('Kei','Nima','Milo')
  self.bun=a.name in ('Maela','Vela','Suvi','Tisse','Sora','Ysol','Issa','Kei','Nima')
  self.cm=np.array((0.,a.j0('head').y+.006*H,a.j0('eye.L').z+.002*H))
  self.cm[1]=self.cm[1]*.48+a.v[:13380][np.argmax(a.v[:13380,2])][1]*.52
  self.beard=a.name in ('Oren','Ruen','Salme')
  self.twilight=a.edition not in (3,15,35) and a.name in ('Vela','Eran') and 'serein' in sc().get('Variant','').split('+')
  if a.edition==24:self.g=keratin(a,.13)
  if a.edition in (25,26):
   self.crop=True;self.bun=False;self.fine_nape=True;self.curl=a.edition==25
   self.g=keratin(a,.0441 if a.edition==26 else .006)
  if a.edition in (17,19):
   self.crop=False;self.young=False;self.curl=a.edition==17;self.bun=True
  if a.edition==21:
   self.bun=False;self.crop=True;self.young=False;self.fine_nape=True
  if a.style.get('cut'):
   cut=a.style['cut']
   self.crop=cut in ('clip','curls','wave','grizzled')
   self.bun=cut in ('crown','knot','loose')
   self.young=cut=='clip'
   self.curl=cut in ('curls','crown','grizzled')
   self.fine_nape=self.crop
   self.steward=False
   self.g=keratin(a,a.style.get('salt',.0))
  self.tabulate()
  self.cap()
  self.comb()
  self.hairline()
  if a.edition==35:
   from atelier.locket import ringlets
   ringlets(self)
   return
  if self.fine_nape:self.neatline()
  if self.bun:self.knot()
  if a.edition==21 and a.style.get('stubble',True):
   from atelier.vellum import stubble
   stubble(self)
  if a.edition==19 and self.bun:
   from atelier.vellum import bun
   bun(self)
  if a.edition==17 and self.bun:
   from atelier.tamarind import braid
   braid(self)
  if self.twilight:
   from cast.twists import plaits,kinks
   if self.bun:plaits(self)
   else:kinks(self)
  if self.young:self.fringe()
  if a.edition==13:
   from atelier.pupils import ginger
   ginger(self)
  if a.name=='Nalo' and 'folio' in sc().get('Variant','').split('+'):
   from atelier.combing import sweep
   sweep(self)
  if (a.name=='Maela' and 'cashmere' in sc().get('Variant','').split('+')) or (a.name=='Sora' and 'tutor' in sc().get('Variant','').split('+')):self.undercoat()
  if a.edition in (2,3,14,15):
   from atelier.brush import brush
   brush(self)
   return
  if a.edition==26:
   from atelier.sortie import uniform_cut
   uniform_cut(self)
   return
  if a.style.get('cut')=='wave':
   from atelier.combing import sweep
   sweep(self,.739)
  if self.steward or a.style.get('cut')=='grizzled':
   from cast.steward import whiskers,temples
   temples(self);whiskers(self)
  elif self.a.name=='Oren':self.beard_trim()
  elif self.beard:self.whiskers()
 def tabulate(self):
  a=self.a;H=self.H
  f=data.base()[1];v=a.v
  tree=BVHTree.FromPolygons(v.tolist(),[p for p in f if v[p[0],2]>a.neck.z-.04*H])
  self.tree=tree
  n=120;k=59;self.n=n;self.k=k
  dirs=polar(np.arange(n)*tau/n,np.arange(k)[:,None]*2.61/(k-1))
  r=[]
  for d in dirs.reshape(-1,3):
   _,_,_,dist=tree.ray_cast(self.cm,d,.13*H)
   r.append(dist or .052*H)
  r=np.array(r).reshape(k,n)
  for _ in range(3):
   r=(r*3+np.roll(r,1,1)+np.roll(r,-1,1)+np.r_[r[0:1],r[:-1]]+np.r_[r[1:],r[-1:]])/7
  # smooth out the auricle so the sideburn can be tucked behind it
  cap=np.sqrt((dirs[:,:,0]/(.047 if not a.child else .053))**2+(dirs[:,:,1]/(.063 if not a.child else .072))**2+(dirs[:,:,2]/.078)**2)
  self.r=np.minimum(r,H/cap)
  self.r[0]=np.mean(self.r[0])
 def boundary(self,t):
  v=np.arccos(np.clip(np.cos(t),-1.,1.))
  h=np.interp(v,[0.,.27,.55,.82,1.,1.14,1.21,1.31,1.49,1.67,1.96,2.27,2.78,pi],[1.071,1.065,1.10,1.18,1.295,1.55,1.742,1.58,1.50,1.66,1.985,2.18,2.28,2.324])
  h+=.021*np.sin(9*t)+.013*np.cos(19*t)+.014*np.sin(7*t+.1)
  if self.a.name in ('Ruen','Oren','Salme'):h-=.21*np.clip(1.25-v,0,1)*(.46+.61*np.sin(2.5*t)**2)
  if self.a.name=='Ruen':h-=.179*np.clip(1.31-v,0,1)+.043*np.cos(4*t)
  if self.a.edition in (2,14):h+=.149*np.clip(1.24-v,0.,1.)-.074*np.exp(-((t-.377)/.093)**2)
  if self.a.edition in (3,15):h-=.091*np.exp(-((t+.44)/.121)**2)
  if self.a.edition==26:
   h+=.027*np.exp(-(v/.176)**2)-.241*np.exp(-((v-.663)/.317)**2)-.048*np.exp(-(v/.664)**2)
  if self.a.edition==24:
   h-=.189*np.exp(-(v/.841)**4)+.123*np.exp(-((v-.717)/.181)**2)
  if self.a.edition==10:
   h+=.143*np.exp(-(v/.132)**2)-.168*np.exp(-((v-.47)/.303)**2)-.042*np.sin(v*7.9)*np.exp(-(v/.93)**2)
  if self.a.name=='Vela':h+=.026*np.exp(-((t+.18)/.16)**2)
  if self.fine_nape:
   w=np.clip((v-1.831)*1.45,0,1)
   h=h*(1.-w)+(2.055+.293*np.clip((v-2.013)/.792,0,1)+.018*np.cos(6*t+.4)+.01*np.sin(13*t))*w
  if self.young:h+=.07*np.clip(1.4-v,0,1)
  return h
 def place(self,d,h):
  t=np.arctan2(d[...,0],-d[...,1])
  q=np.arccos(np.clip(d[...,2],-1,1))
  x=t*(self.n/tau);y=np.minimum(q*((self.k-1)/2.61),self.k-1.001)
  i=np.floor(x).astype(int);j=np.floor(y).astype(int);dx=x-i;dy=y-j
  r=self.r;n=self.n
  rs=mixn(mixn(r[j,i%n],r[j,(i+1)%n],dx),mixn(r[j+1,i%n],r[j+1,(i+1)%n],dx),dy)
  return self.cm+d*(rs+h)[...,None]
 def cap(self):
  a=self.a
  if 'root' in sc().get('Variant','').split('+') and self.fine_nape:
   # A graded shadow embedded in the head mesh itself. This follows the
   # jaw and neck, and a head turn cannot expose edges of a second shell.
   ob=a.skin_surface
   xyz=np.empty((len(ob.data.vertices),3),'f')
   ob.data.vertices.foreach_get('co',xyz.ravel())
   directions=unit(xyz-self.cm)
   t=np.arctan2(directions[:,0],-directions[:,1])
   gap=self.boundary(t)-np.arccos(np.clip(directions[:,2],-1,1))
   ramp=np.clip((gap-.054)/.29,0.,1.)
   ramp*=(1.-np.clip((abs(xyz[:,0])/self.H-.04)*171,0.,1.)*np.clip((1.34-directions[:,2]*3),0.,1.))
   attr(ob,'roots','FLOAT','POINT',ramp*ramp*(3.-2.*ramp))
   return
  col=times(self.p.dye,.53)
  m=mat('Scalp shade / '+self.p.dye,col,.69,Specular_IOR_Level=.186)
  K,N=23,110
  t=np.arange(N)*tau/N-pi
  q=np.linspace(.002,1,K)[:,None]*(self.boundary(t)-.114)
  d=polar(t,q)
  v=self.place(d,self.H*(.0002+.00027*np.sin(19*t)*np.sin(q)-.0029*(np.arange(K)[:,None]/(K-1))**16)).reshape(-1,3)
  f=[(j*N+i,(j+1)*N+i,(j+1)*N+(i+1)%N,j*N+(i+1)%N) for j in range(K-1) for i in range(N)]
  f.append(tuple(range(N)))
  a.mesh('Hairline / root shadows',v.tolist(),f,m,bone='Head',subd=1)
 def filaments(self,tag,pts,weight=1,fade=.77):
  n,k=pts.shape[:2];R=self.R
  width=(.000081 if not self.small else .000127)*weight
  r=width*R.uniform(.68,1.37,(n,1))*(1-fade*np.linspace(0,1,k)**2.7)
  if self.twilight and self.bun and 'silversmith' in sc().get('Variant','').split('+'):
   if tag not in ('Tendrils • ear and nape','Twisted knot'):
    # Draw the sheet up behind the helix, not through its outside edge.
    x,y,z=pts.transpose((2,0,1))
    def ease(q):
     v=np.clip(q,0.,1.)
     return v*v*(3.-2.*v)
    if 'transit' in sc().get('Variant','').split('+'):
     d=np.sqrt(((y+.0493)/.024)**2+((z-1.5784)/.0261)**2)
     w=ease((1.173-d)/.482)
    else:w=ease((.0263-np.abs(y+.0501))/.0114)*ease((1.6123-z)/.0148)
    w*=ease((np.abs(x)-.066)/.01)
    pts[:,:,0]=x-np.sign(x)*w*np.maximum(0.,np.abs(x)-.0687)
   if tag in ('Temple • short strokes','Baby hair • the temples'):r*=.713
  rooted(self.a,tag,pts,r,self.g)
 def comb(self):
  R=self.R;H=self.H;a=self.a
  n=22500 if not self.small else 5700
  if self.curl:n=int(n*1.26)
  k=17 if not self.small else 12
  s=np.linspace(0.,1.,k)[None,:]
  def rr():return R.random((n,1))
  t=(rr()-.5)*tau
  q=self.boundary(t)*np.sqrt(rr())+.013*R.standard_normal((n,1))
  if self.twilight and self.bun:q-=.034-.016*np.sin(t*22.66)-.024*np.cos(t*7.3+.14)
  d=polar(t,q)
  # each stroke may lift into an individual flyaway
  gust=rr()**39
  phase=rr()*tau
  twist=np.sin(q*13+t*5)*.32+np.sin(9*t+6*q)*.48
  tot=rr()
  if self.crop:
   fwd=np.clip(.31+.69*d[:,:,2],.05,1.)
   if self.curl:
    # A short coil pressed at the temple, loose on the crown
    u=unit(np.cross(d,np.where(np.abs(d[:,:,:1])>.89,[0.,1.,0.],[1.,0.,0.])))
    v=np.cross(d,u)
    angle=s*tau*(rr()*1.25+1.44)+phase
    off=H*(.00078+.00172*fwd)*np.sin(s*2.3)
    h=H*(-.00096+(.0045+.012*fwd)*(.58+.43*tot+.23*twist)*np.sin(s*2.16)+s*.0055*gust)
    if self.twilight:h*=.823
    pts=self.place(d,h[:,0:1])+d*(h-h[:,0:1])[...,None]
    pts+=u*(np.cos(angle)*off)[...,None]+v*(np.sin(angle)*off)[...,None]
   else:
    aim=unit(np.array([.31,.77,.45] if a.name!='Ruen' else [.11,.96,.09])+R.normal(0,.049,(n,1,3)))
    ang=.65+.25*tot
    length=np.clip(fwd*ang,.18,.92)
    side=unit(np.cross(d,aim))
    b=unit(mixn(d,aim,(s*length)[...,None])+side*(s*(.12*twist+.066*np.sin(s*6+t*4)))[...,None])
    h=H*(-.00066+(.005+.01*fwd)*(.48+.56*tot+.22*twist)*np.sin(s*2.45)+gust*.008*s)
    if a.edition in (2,14,3,15):h*=.74 if a.edition in (3,15) else .777
    if a.edition==13:
     h*=.706
     h+=H*s*(.00128*np.sin(s*12+phase)+.00083*np.cos(t*34+q*4+s*9))*(.73+.42*gust)
    if a.name=='Ruen':
     h*=.754
     h+=H*s*(.00146*np.sin(s*12+phase)+.0012*np.cos(t*24+q*3+s*12))*(.441+.7*gust)
    pts=self.place(b,h)
  else:
   aim=np.array([0.,.84,.57])
   if a.name=='Vela':aim=np.array([0.,.97,.037]) if self.twilight else np.array([0.,.95,.38])
   if a.name in ('Kei','Issa','Nima','Neris'):aim=np.array([0.,.57,.89])
   if a.name=='Maela':aim=np.array([0.,.68,.81]) if a.edition==10 else np.array([0.,.85,.32])
   if a.edition==24:aim=np.array([0.,.968,-.383])
   aim=unit(aim)
   d0=unit(d)
   angle=np.arccos(np.clip(np.sum(d0*aim,axis=2),-.995,1))
   axis=unit(aim-d0*np.cos(angle)[...,None])
   wave=unit(np.cross(d0,axis))
   t0=s*np.clip(.47+rr()*.79,.25,1.)*angle
   top=np.clip(1.4-np.abs(t),0,1)
   bend=(.04+.075*top)*np.sin(s*pi)*(twist+.54)+.015*s*np.sin(s*6+phase)
   if a.name in ('Sora','Vela','Tisse'):bend+=.295*np.sin(s*pi)*top
   b=unit(d0*np.cos(t0)[...,None]+axis*np.sin(t0)[...,None]+wave*bend[...,None])
   h=H*(-.00064+(.0049+.0057*top)*(.59+.54*tot+.22*twist)*np.sin(s*2.77)+gust*.009*s)
   h+=H*(.00045+.00092*gust)*np.sin(11*s+phase)*s
   if self.curl:h+=H*.0011*np.sin(s*28+phase)*np.sin(s*2.7)
   if self.twilight:
    # Curved ranks behind the part, with eased volume above the ear.
    h+=H*.00181*np.sin(52.*t-10.*q+.41)*np.sin(s*2.71)
   pts=self.place(b,h)
  self.filaments('Combed fibre',pts,1)
 def hairline(self):
  R=self.R;H=self.H
  if self.twilight and self.bun:
   self.undercoat()
   return
  n=6700 if not self.small else 2050
  k=10;s=np.linspace(0.,1.,k)[None,:]
  t=R.uniform(-2.35,2.35,(n,1))
  phase=R.uniform(-pi,pi,t.shape);clump=np.sin(t*43)*.014+np.cos(t*19)*.018
  q=self.boundary(t)-.064+R.normal(0,.062,t.shape)+clump
  wispy=R.random(t.shape)**8
  if self.curl:
   Q=q-s*.123+.033*np.cos(phase+s*11)
   T=t+.027*np.sin(phase+s*11)+.068*np.sin(t)*s
   h=H*(-.0004+.004*np.sin(s*2.4))
  else:
   T=t+.18*np.sin(t)*s+.043*np.cos(phase+s*3.4)*s
   Q=q-s*(.36-.14*wispy)*np.cos(t*.68)
   h=H*(-.00032+(.0034+.0034*wispy)*np.sin(s*2.2)+s*.0009*np.sin(phase+s*3))
  pts=self.place(polar(T,Q),h)
  self.filaments('Hairline • wisps',pts,.8)
 def undercoat(self):
  R=self.R;H=self.H
  n=1642 if not self.small else 568
  t=R.uniform(-1.38,1.38,(n,1))
  line=self.boundary(t)
  c=R.uniform(-1,1,(n,1))
  length=R.uniform(.093,.324,(n,1))
  q=line-.021+R.normal(0,.073,t.shape)+.026*np.cos(t*12.4+.3)
  u=np.linspace(0,1.,10)[None,:]
  T=t+u*(.066*c-.051*np.cos(2*t))+.009*np.sin(u*6+7*c)
  Q=q-u*length+.022*np.sin(u*3.2-4*c)
  v=self.place(polar(T,Q),H*(-.00057+.00164*np.sin(u*2.2)+u*.00108*(1+c)))
  self.filaments('Baby hair • the temples',v,.607,.948)
 def neatline(self):
  # A taper over the occiput. Short roots turn with the cranium, the
  # overlapping tips feather the neckline without a solid lower edge.
  R=self.R;H=self.H
  n=10200 if not self.small else 3370
  t=R.uniform(1.746,4.536,(n,1));s=np.linspace(0,1.,9)[None,:]
  c=R.uniform(-1.,1.,(n,1))
  q=self.boundary(t)-.187+R.normal(0,.075,t.shape)+np.sin(t*8)*.024
  sd=R.uniform(.82,1.49,(n,1))
  d=polar(t+s*(.037*c-.039*np.sin(t*3)),q+s*.136*sd)
  v=self.place(d,H*(-.00061+.00187*np.sin(s*2)+.00129*s*(1.+c)))
  self.filaments('Nape • drawn ends',v,.693,.93)
 def knot(self):
  R=self.R;H=self.H;a=self.a
  n=5060 if not self.small else 1450;k=21 if not self.small else 14
  high=a.name in ('Kei','Issa','Nima','Neris') or a.style.get('cut')=='crown'
  formal=a.name=='Suvi' and a.style.get('ceremonial')
  low=a.name=='Vela'
  z=unit(np.array([0.,.57,.83]) if high else np.array([0.,.99,-.12]) if low else np.array([0.,.86,.44]))
  if formal:z=unit(np.array([0.,.47,.902]))
  if a.edition==10:z=unit(np.array([0.,.63,.78]))
  p=self.place(z,0)
  x=np.array([1.,0.,0.]);y=np.cross(z,x)
  m=.018 if self.child else .031 if a.name in ('Ysol','Maela') else .027
  if a.name=='Vela':m=.029
  if formal:m=.033
  if a.edition==10:m=.0266
  t=(R.random((n,1))-.5)*tau
  s=np.linspace(0.,1.,k)[None,:]
  u=1.43*tau*s*.73-.64+R.uniform(-.21,.21,(n,1))
  v=t+s*3.1+.13*np.sin(6*t+2*u)
  rough=.863+.145*R.random((n,1))+.05*np.cos(t*23)+.071*R.random((n,1))**22
  r=m*(.54+.46*np.cos(u))*rough
  pts=p+H*((r*np.cos(v))[...,None]*x+(r*np.sin(v))[...,None]*y+((np.sin(u)*.62*rough+.56)*m)[...,None]*z)
  self.filaments('Twisted knot',pts,1.12,.52)
  band=mat('Hair pin • oxidised bronze','#d4a85c',.255,.76)
  g=a.group('Hair pin')
  with g.xf(p,z_to(z),H):
   for f in [0.,.0021]:g.hoop((0,0,.004+f),m*.755,.00113,band,44,7)
   if formal:
    for k0 in range(3):
     g.hoop((0,0,.0062+.0031*k0),.0301+.00042*k0,.0014,band,45,9)
    for i in range(9):
     with g.xf(r=tau*i/9):
      g.oval((0,.03,.0117),(.0027,.00193,.0061),band,12,6)
   if a.edition==10:
    from atelier.nu import pins
    pins(a,g)
   elif a.name in ('Maela','Ysol','Vela') or formal:
    g.rod((-.042,0,.017),(.04,0,.017),.00106,band,12)
    for w in [0,.004]:g.oval((.039+w,0,.017),(.003,.0037,.0037),band,13,8)
  a.bind(g.finish(),'Head')
 def fringe(self):
  if 'feather' in sc().get('Variant','').split('+'):
   return self.temples()
  R=self.R;H=self.H;a=self.a
  n=4140 if not self.small else 970
  k=13;s=np.linspace(0.,1.,k)[None,:]
  t=(R.random((n,1))-.5)*2.65
  q=R.uniform(.59,.9,(n,1))
  T=t+.31*s+.058*np.sin(11*t+2*s)*s
  target=1.267+.082*np.sin(t*9)+.022*np.sin(t*21)+R.normal(0,.032,t.shape)+.215*np.abs(t)**1.7
  if a.name=='Milo':target-=.084
  Q=mixn(q,target,s)
  h=H*(.0025+.0089*np.sin(2.73*s))*(.61+.58*R.random((n,1))+.107*np.sin(t*12))
  pts=self.place(polar(T,Q),h)
  self.filaments('Fringe',pts,1.08)
 def temples(self):
  # A soft off-centre part and a few narrower, fraying tips.
  # Roots have independent directions, mid-lengths gather into groups,
  # then a fraction of the ends are allowed to escape the comb.
  H=self.H;R=self.R
  n,k=(7500,18) if not self.small else (1844,12)
  s=np.linspace(0.,1.,k)[None,:]
  def noise():return R.normal(0.,1.,(n,1))
  def rand():return R.uniform(0.,1.,(n,1))
  t=rand()*2.69-1.39
  q=.492+rand()*.51
  t0=np.linspace(-1.5,1.5,26)+R.normal(0.,.027,26)
  idx=np.argmin(abs(t-t0),axis=1)
  centres=t0[idx,None]
  sub=centres+np.round((t-centres)/.026)*.023
  p=np.clip((centres+.53)*3.331,-1.,1.)
  sweep=p*(.164+.089*np.sin(2.82*centres+.41)+.035*np.sin(13*centres))
  aim=centres+sweep*.993
  draw=.592+.344*rand()
  t1=mixn(t,centres,draw*.74*s**1.347)
  t1+=(sub-centres)*s*.36
  t1+=sweep*(s+.288*np.sin(s*pi))
  t1+=.028*np.sin(s*5.+t*11.)*np.sin(pi*s)+.013*noise()*s
  # Irregular length of each lock. A scattered veil of baby hairs is
  # interleaved between longer, bolder feathers.
  arch=1.299-.043*np.sin(aim*4.4+.372)+.058*np.cos(aim*8.4-1.13)
  arch+=.043*np.sin(centres*17.9)+.027*np.cos(31.8*centres)
  arch+=.191*np.abs(aim)**1.94
  arch-=.45*np.abs(centres-t)+.031*(rand()**3)
  arch+=.028*noise()-.042*np.sin(169*sub)*rand()
  arch+=.119*rand()**25*(.33+.67*np.cos(centres*4.8))
  arch=np.minimum(arch,1.422+.189*abs(aim)**2.41+.018*noise())
  if self.a.name=='Milo':arch-=.093
  qp=mixn(q,arch,s)
  q3=rand()**29
  h=(-.00042+(.0109+.00136*np.sin(9*t)+.0018*np.sin(31*sub)+.0011*noise())*np.sin(s*2.689))
  h+=.00212*s+(.00655*q3)*np.sin(2.348*s)
  h+=s*(.00069+.00114*q3)*np.sin((7.+rand()*5)*s+rand()*tau)
  t1+=.041*q3*s*np.sin(9*s+rand()*tau)
  if 'sidepart' in sc().get('Variant','').split('+'):
   part=np.tanh((t+.82)*3.681)
   influence=np.exp(-((t+.14)/1.03)**4)
   soft='downy' in sc().get('Variant','').split('+')
   adjust=.489 if soft else 1.
   t1+=adjust*part*(.186*s*influence+.098*np.sin(3.183*s)*influence)
   qp+=adjust*(s**1.5*(.051*np.sin(7.81*t+.391)-.052*np.cos(3.184*t+.314))-.013*s)
   if soft:
    qp-=.081*np.exp(-((t1+.968)/.274)**2)*s
    h-=.0016*np.exp(-((t1+.938)/.255)**2)*s
   qp=np.minimum(qp,1.431+.144*abs(t1)**1.78+.011*noise())
   h+=H*.001367*np.sin(3.36*s)*influence
  if self.a.edition==13:
   # trim the crown, pinch handfuls into rough mouse-ear clumps and turn the tips
   # in toward the brow. Finer variations need to remain visible in profile.
   t1 += s*(.057*np.sin(sub*12-.43+s*3.71)+.18*np.sin(2.04*s)*np.cos(2*t+.6))
   qp += s*(.042*np.cos(centres*19.3-.23)-.031*np.sin(t1*7)+.026*np.cos(34*sub+2.8))
   qp += (.04-.106*np.clip((np.abs(t1)-.594)/1.176,0.,1.))*s
   h = .84*h+s*(.0012*np.cos(31*t+9*s)+.00094*np.cos(17*centres+3*s+1.7))
  pt=self.place(polar(t1,qp),H*h)
  self.filaments('Fringe • combed tips',pt,.824,.864)
 def beard_trim(self):
  # A soft, irregular edge is sampled by area on cheeks and under the jaw.
  # Projecting follicles from in front omits exactly the surface seen in profile.
  a=self.a;H=a.H;R=self.R
  skin=next(o for o in a.co.objects if ' • Head / ' in o.name)
  m=skin.data;m.calc_loop_triangles()
  v=np.array([tuple(t.co) for t in m.vertices])
  faces=np.array([tuple(t.vertices) for t in m.loop_triangles])
  p=v[faces]
  c=p.mean(axis=1);eye=a.j0('eye.L').z
  p=p[(c[:,2]>eye-.079*H)&(c[:,2]<eye+.003*H)&(c[:,1]<-.024*H)]
  norms=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0])
  d=np.linalg.norm(norms,axis=1)
  tri=R.choice(len(p),size=67000 if not self.small else 21900,p=d/d.sum())
  normals=unit(norms[tri])
  xy=R.random((len(tri),2));xy=np.where((xy.sum(axis=1)>1)[:,None],1-xy,xy)
  weights=np.c_[xy,1-xy.sum(axis=1)]
  roots=np.einsum('nki,nk->ni',p[tri],weights)
  x,y,z=((roots-[0.,0.,eye])/H).T
  u=np.arctan2(abs(x),np.maximum(-y-.029,.001))
  def fade(r,a0,b0):
   r=np.clip((r-a0)/(b0-a0),0,1)
   return r*r*(3-2*r)
  jitter=R.normal(0,.0014,u.shape)+.00081*np.sin(x*485+1.7)
  limit=-.0505+.0195*fade(u,.134,.67)+.012*fade(u,.574,1.237)+.019*fade(u,1.056,1.187)
  line=-.0717+.026*fade(y,-.072,-.031)+.003*fade(abs(x),.023,.037)
  beard=(z<limit+jitter)&(z>line+.45*jitter)&(u<1.281+jitter*13)&(y<-.038+jitter)&(normals[:,2]<.57)
  moustache=(z<-.0315-.006*fade(abs(x),.004,.017)+.55*jitter)&(z>-.0384-.006*fade(abs(x),.006,.019)+.47*jitter)&(abs(x)<.0178+jitter*.72)&(y<-.073)
  # leave vermilion and nose clean
  ok=(beard|moustache)&(z>-.071)&(y>-.095)&(z<-.001)
  r=roots[ok,None,:];n=normals[ok,None,:]
  t=moustache[ok,None,None]
  u=u[ok,None,None];z=z[ok,None,None];y=y[ok,None,None]
  wave=R.normal(0,.143,(len(r),1,3))
  s=np.linspace(0.,1.,9)[None,:,None]
  length=H*R.uniform(.61,1.36,(len(r),1,1))*np.where(t,.0058,.0041+.0042*fade(z,-.046,-.067)+.0014*np.cos(u*4))
  direction=unit(wave+np.where(t,np.array([.716,0.,0.])*np.sign(r[:,:,:1])+np.array([0.,-.183,-.614]),np.array([0.,.275,-1.])+.133*n))
  height=np.where(t,.0022,.00255+.00124*fade(z,-.032,-.061))
  pts=r+H*n*(-.00038+height*np.sin(s*2.15))+s*direction*length
  pts+=s*.00069*np.sin(s*9.31+R.uniform(0,tau,(len(r),1,3)))
  self.filaments('Beard • brushed stubble',pts,.93)

 def whiskers(self):
  R=self.R;H=self.H;a=self.a
  n=17380 if not self.small else 3100
  v=a.v
  # Cast from in front. Follow chin and cheek positions, leaving lips clear.
  eye=a.j0('eye.L').z
  nose=eye-.032*H
  lip=eye-.042*H
  z=R.uniform(eye-.078*H,eye-.013*H,n)
  x=R.uniform(-.044,.044,n)*H
  roots=[];normals=[];kind=[]
  for u,h in zip(x,z):
   r=abs(u/H);level=(h-lip)/H
   moustache=.002<level<.009 and r<.016 and level<.012-r*.24
   beard=level<-.008+.019*step(r,.011,.028)+.017*step(r,.024,.042)
   if not (beard or moustache):continue
   p,normal,_,L=self.tree.ray_cast((u,-.17*H,h),(0.,1.,0.),.14*H)
   if p is None or p.y>self.cm[1]-.005*H:continue
   roots.append(tuple(p));normals.append(tuple(normal));kind.append(moustache)
  if not roots:return
  r=np.array(roots)[:,None,:];normal=np.array(normals)[:,None,:]
  t=np.array(kind)[:,None,None]
  n=len(r);s=np.linspace(0,1,9)[None,:,None]
  shape=.064 if a.name=='Ruen' else .0085 if a.name=='Oren' else .004
  fall=unit(np.where(t,[.79,0.,-.59],[.14,.262,-1.])*np.sign(r[:,:,:1])*np.array((1,0.,0.))+np.where(t,[0.,.05,-.59],[0.,.264,-1.])+R.normal(0,.116,(n,1,3)))
  L=np.where(t,.0062,shape*(1.31-np.abs(r[:,:,:1]/H)*22))*H*R.uniform(.57,1.23,(n,1,1))
  pts=r+normal*H*(-.0003+.0042*np.sin(s*1.93)) +s*fall*L
  pts+=s*np.sin(8*s+R.uniform(0,tau,(n,1,3)))*.00072
  if a.name=='Ruen':
   phase=R.uniform(0,tau,(n,1,3))
   u=r[:,:,:1]/H;v=r[:,:,2:3]/H
   L=np.where(t,.0091,shape*(1.414-np.abs(u)*23-np.clip(.908-v,0,.07)*4.71))*H*R.uniform(.713,1.198,(n,1,1))
   fall=unit(np.where(t,np.sign(u)*np.array((.623,0.,0.))+np.array((0.,-.18,-.73)), np.array((0.,-.218,-1.))+u*np.array((-8.776,2.,0.)))+R.normal(0,.081,(n,1,3)))
   pts=r+normal*H*(-.00022+.0045*np.sin(s*2.01))+s*fall*L
   pts+=s*np.sin(s*13+phase)*np.where(t,.00087,.00188)+s*np.sin(12*s+u*302)*np.where(t,.00079,.00251)
   pts+=np.where(t,0,u*s**2)*np.array((-.177,.114,.0))
  self.filaments('Beard',pts,.985 if a.name!='Ruen' else .892)
def z_to(d):return Z.rotation_difference(V(d))
def groom(a):Scalp(a)

