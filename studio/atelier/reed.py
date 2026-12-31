"""Elder. Undeformed head, fingers and feet from TheWorm, CC BY-NC 4.0.
Tailored and animated at 66 cm. Rebuilt cornea and iris, eyelid controls,
soft cartilaginous ear tips and two banks of long silver hair.
"""
from atelier.company import *
from atelier.ease import sf
from atelier.cutter import *
from cast.groom import rooted,keratin,unit
from math import exp
PARTS=AS/'cast'/'Parts'
def skin(face=True):
 name='Cypress • '+('temple' if face else 'extremities')
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,'807c42')
 pic=g.tex(PARTS/('Reed_texture%02d.png'%(0 if face else 1)),inter='Cubic')
 cut=g.node('Attribute',attribute_name='cut').outputs['Vector']
 lumen=g.wire(g.node('RGBToBW'),pic)
 fine=g.noise(cut,1381.,2,.714,.127)
 scales=g.noise(cut,467.,4,.643,.337)
 stain=g.noise(cut,137.,2,.684,.288)
 dirt=g.map(stain,.224,.817,1.13,.832)
 blood=g.mix('c5aa72','93915e',g.map(scales,.283,.687,.998,.063))
 base=g.tint(pic,(.941,1.126,.827))
 color=g.mix(base,blood,.138 if face else .096)
 tone=g.tint(color,g.mul(dirt,g.madd(fine,.432,.769)))
 soft=g.madd(scales,.27,.387)
 norm=g.bump(lumen,.00267,.711)
 norm=g.bump(scales,.000538,.54,norm)
 norm=g.bump(fine,.000312,.366,norm)
 g.result(g.bsdf(tone,soft,0.,norm,Specular_IOR_Level=.234,Subsurface_Weight=.136,Subsurface_Scale=.0037,Subsurface_Radius=(1.,.811,.346)))
 return m
def optic():
 n='Cypress • amber & musk'
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,'46321f')
 loc=g.node('Attribute',attribute_name='ocular').outputs['Vector']
 x,y,z=g.xyz(loc)
 # Mottle the iris in its tangent plane. The raised centre has its own
 # glint which swims with the light rather than with the texture.
 p=g.combine(x,z,0.)
 r=g.vec('LENGTH',p).node.outputs[1]
 t=g.val('ARCTAN2',z,x)
 spokes=g.combine(g.mul(t,13.),g.mul(r,4.),0.)
 fine=g.noise(spokes,2.22,3,.628)
 iris=g.ramp(g.madd(fine,.912,.046),[(.12,'160f0a'),(.33,'402611'),(.52,'786134'),(.61,'91875a'),(.87,'978a49')])
 iris=g.tint(iris,g.ramp(r,[(0.,'5c4731'),(.328,'d6a65c'),(.397,'ffffff'),(.526,'ece8dd'),(.571,'2e241d'),(.66,'151317')]))
 v=g.noise(p,7.53,4,.69,.516)
 sclera=g.mix('cfb292','ac8272',g.mul(g.map(r,.727,1.,0.,1.),v))
 pupil=g.mix('0c0909',iris,g.map(r,.266,.301,.0,1.))
 col=g.mix(pupil,sclera,g.map(r,.632,.665,0.,1.))
 g.result(g.bsdf(col,.187,0.,None,Coat_Weight=.447,Coat_Roughness=.081,Specular_IOR_Level=.355))
 return m
def gaze(a,C,S):
 radius=float(a.src['r'])
 N=74 if not a.lod else 43
 r=np.r_[np.linspace(.001,.478,15),np.linspace(.511,.75,9),np.linspace(.788,pi-.024,28)]
 v=[];f=[];coords=[]
 for i,t in enumerate(r):
  for j in range(N):
   h=tau*j/N
   d=V((sin(t)*sin(h),-cos(t),sin(t)*cos(h)))
   coords.append(tuple(d))
   d.y-=.088*step(t,.851,.127)
   v.append(C+d*radius)
   if not i:continue
   l=(i-1)*N;u=(j+1)%N
   f.append((l+j,l+u,l+N+u,l+N+j))
 f.extend([tuple(reversed(range(N))),tuple(range(len(v)-N,len(v)))])
 ob=a.mesh('Eye • cornea '+S,v,f,optic(),bone='Gaze.'+S,subd=1 if not a.lod else 0)
 attr(ob,'ocular','FLOAT_VECTOR','POINT',coords)
def expression(a):
 h=a.src
 p=h['p'];f=h['f']
 W=[]
 for k,(x,y,z) in enumerate(p):
  t=step(abs(x),.056,.123)*step(y,-.001,.061)
  W.append({'Chest':h['nape'][k],'Head':1.-t-h['nape'][k],('Pinna.L' if x>0 else 'Pinna.R'):t})
 offsets=np.array(a.eye)
 ob=a.surface('Head / '+a.name,p+offsets,f,skin(),uvs=h['u'],weights=W,subd=2 if a.lod==0 else 1)
 a.formkey(ob,'Lids',h['shut']+offsets)
 for k,desc in [('brow','Brow'),('alert','Look up'),('speak','Breath'),('smile','Smile')]:
  a.formkey(ob,desc,p+offsets+h[k])
 for s,S in SIDES:
  gaze(a,a.j0('Gaze.'+S),S)
 groom(a)
def groom(a):
 if a.lod>1:return
 h=a.src
 m=keratin(a,.515)
 R=np.random.default_rng(2039)
 v=h['p'];f=h['f']
 cut=v[f]
 u0,u1,u2=cut.transpose((1,0,2))
 cross=np.cross(u1-u0,u2-u0)
 normal=unit(cross)
 # Worn thin over the crown, denser behind the temples.
 x,y,z=cut.mean(1).T
 T=np.abs(x)
 line=sf(y,.031,.099)*sf(T,.076,.054)*sf(z,-.03,.024)
 back=sf(y,.086,.118)*sf(z,-.082,.012)
 density=np.maximum(back,line)
 density*=sf(normal[:,2],-.714,-.119)
 density+=.179*sf(z,.061,.077)*sf(y,.023,.061)
 area=np.linalg.norm(cross,axis=-1)*density
 def group(n,k,tag,long=True):
  if a.lod:n=int(.324*n);k=max(k-7,9)
  i=R.choice(len(cut),n,p=area/area.sum())
  b=R.dirichlet([1.,1.,1.],n)
  r=(cut[i]*b[:,:,None]).sum(1)
  q=r-np.array((0.,.076,.009))
  q=unit(q*np.array((1.114,1.,.893)))
  l=np.abs(q[:,0:1])
  def rd():return R.random((n,1))
  def rn():return R.normal(0.,1.,(n,1))
  t=np.linspace(0.,1.,k)[None,:]
  band=(28.*q[:,0:1]+7.*q[:,2:])*.751
  swirl=np.sin(band)
  q0=np.clip(q[:,2:3],-.953,.976)
  theta=np.arctan2(q[:,0:1],q[:,1:2])
  angle=np.arcsin(q0)
  walk=.815+.376*rd()+.194*rn()+.121*swirl
  if not long:walk*=.526
  w=walk*(.453+.431*sf(angle,-1.11,1.194))*(.873+.24*swirl+.167*rd())
  theta1=theta*(1.-(.156+.168*rd())*t)+(.119*swirl+.236*rn())*t
  arc=angle-t*w
  aim=np.stack([np.sin(theta1)*np.cos(arc),np.cos(theta1)*np.cos(arc),np.sin(arc)],-1)
  arc0=q[:,None,:]
  delta=(aim-arc0)*np.array([.060,.067,.082])
  r1=.0026+.0117*rd()+.00513*swirl+.0048*rn()
  h0=-.0015+t*.00134+.0011*t*t
  if long:h0=h0+t**1.7*(.004-.001*rn())
  a0=np.sin(.892*pi*t)**.78
  wave=.0026*np.sin(8.13*t+band)+.00131*np.sin(15.6*t+rn()*5.16)+rn()*.0022
  h0=h0+a0*(r1+wave)+.0081*t**1.3*rd()**8
  delta+=aim*h0[...,None]
  delta[:,:,2]-=(.004+.024*rd()+.013*swirl)*t**2.56
  delta[:,:,1]+=(.006+.0083*rd()+.0081*swirl)*t**1.59
  pts=delta+r[:,None,:]+np.array(a.eye)
  radius=(.000065 if not a.lod else .000117)*(.69+.54*rd())*(1.-.876*t**1.934)
  rooted(a,tag,pts,radius,m)
 group(3217,21,'Silver hair • nape and temple')
 group(1823,17,'Silver hair • new growth',False)


class Elder(Player):
 def __init__(self,*args,form='stand',lod=0,**kw):
  super().__init__(1,'Ruen',*args,suit='sage',form=form,lod=lod,**kw)
  self.part.dye='827867'
  self.seated=form!='stand'
  self.armbasis={};self.land={}
  self.src=dict(np.load(PARTS/'Reed.npz'))
  annotated(self,self.src['credits'])
  self.eye=V((0.,-.0974,.576))
  self.define('Base',(0,.011,.278),(0.,.01,.347))
  self.define('Chest',(0,.01,.348),(0.,-.006,.478),'Base')
  self.define('Head',(0.,-.027,.499),(0.,-.036,.627),'Chest')
  self.define('Hem',(0,.083,.281),(0,.104,.034),'Base')
  self.define('Staff',(-.158,-.176,.006),(-.155,-.167,.342))
  for si,S in SIDES:
   eye=self.eye+V((self.src['centre'][0]*si,0,0))
   self.j['eye.'+S+'____head']=eye
   self.define('Gaze.'+S,eye,eye-Y*.016,'Head')
   self.define('Pinna.'+S,self.eye+V((si*.052,.047,-.005)),self.eye+V((si*.148,.043,.037)),'Head')
   u=V((si*.084,-.003,.445))
   m=V((si*.142,.001,.346))
   w=V((si*.199,-.095,.257))
   d=V((si*.274,-.851,-.419)).normalized()
   thumb=V((-.414,-.538,.76))
   if si<0:
    m=V((-.164,-.018,.357))
    w=V((-.19,-.147,.361))
    d=V((-.037,-.966,-.19)).normalized()
    thumb=V((.967,.016,-.129))
   if self.seated:
    from atelier.reedseat import arrange
    arrange(self,si,S,u)
    continue
   self.limb(si,S,u,m,w,d,thumb)
   self.define('Thigh.'+S,(si*.057,.01,.318),(si*.067,-.018,.177),'Base')
   self.define('Shin.'+S,(si*.067,-.018,.177),(si*.079,.004,.046),'Thigh.'+S)
   self.define('Boot.'+S,(si*.079,.004,.046),(si*.077,-.074,.015),'Shin.'+S)
  self.assemble()
  expression(self)
  if 'prism' not in sc().get('Variant','').split('+'):
   self.extremities()
   from atelier.reedrobe import vest
   vest(self)
 def limb(self,si,S,u,m,w,d,thumb):
  self.define('Arm.'+S,u,m,'Chest');self.define('Sleeve.'+S,m,w,'Arm.'+S)
  self.define('Palm.'+S,w,w+d*.037,'Sleeve.'+S)
  v=(thumb-d*d.dot(thumb)).normalized()
  axis=d.cross(v)*si
  self.armbasis[S]=np.stack((d,-v,-axis))
  marks=self.src['digits']@self.armbasis[S]+np.array(w)
  for j,tag in enumerate(('thumb','index','outer')):
   for k in range(3):
    head=marks[j,k];tip=marks[j,k+1] if k<2 else head+.977*(head-marks[j,1])
    self.define('%s%d.%s'%(tag,k+1,S),head,tip,'Palm.'+S if k==0 else '%s%d.%s'%(tag,k,S))
 def extremities(self):
  h=self.src
  for si,S in SIDES:
   palm=h['hp']@self.armbasis[S]+np.array(self.j0('Palm.'+S))
   if self.seated:
    # Ease the back two rings into the line of the forearm before
    # tailoring. Otherwise a supinated wrist breaks through the facing.
    ax=np.array((self.j0('Palm.'+S)-self.j0('Sleeve.'+S)).normalized())
    w=np.array(self.j0('Palm.'+S))
    d,v,n=self.armbasis[S]
    y=np.cross(n,ax);y/=np.linalg.norm(y)
    z=np.cross(ax,y)
    if y@v<0:y=-y;z=-z
    if z@n<0:z=-z
    base=np.stack((ax,y,z))
    # Keep radius at the carpus and pull the transition under the cuff.
    p=h['hp'].copy()
    p[:,2]-=.0054*sf(p[:,0],.006,-.021)
    p[:,1:]*=(1.-.135*sf(p[:,0],.018,-.012))[:,None]
    he=sf(p[:,0],.006,-.024)
    palm=p@self.armbasis[S]+w+((p@base)-(p@self.armbasis[S]))*he[:,None]
   slots=['Sleeve.'+S,'Palm.'+S]+['%s%d.%s'%(tag,k+1,S) for tag in ('thumb','index','outer') for k in range(3)]
   W=[{n:w for n,w in zip(slots,q) if w>.0001} for q in h['hw']]
   self.surface('Hand  /  '+S,palm,h['hf'][:,::si],skin(False),uvs=h['hu'][:,::si],weights=W,subd=2 if not self.lod else 1)
   fp=h['fp'].copy();fp[:,0]*=si
   fp[:,:2]*=(1.-.616*sf(fp[:,2],.062,.123))[:,None]
   fp[:,2]-=.046*sf(fp[:,2],.067,.194)
   foot=fp@np.asarray(rot(.258*si).to_3x3()).T+np.array((si*.094,-.002-.013*si,-.000035))
   if self.seated:
    from atelier.reedseat import footform
    foot=footform(self,fp,si,S)
   self.surface('Foot  /  '+S,foot,h['ff'][:,::si],skin(False),uvs=h['fu'][:,::si],
    weights=[linear_combo('Boot.'+S,'Shin.'+S,step(z,.056,.138)) for x,y,z in fp],subd=2 if not self.lod else 1)
 def fitting(self):
  for f in list(range(1,97,3))+[96]:
   t=f/96.
   r=step(f,3.,72.);w=sin(pi*r)
   ang={'Head':(4.71+4.8*r,1.17-7.*r,-2.-12.3*r),'Chest':(.36+1.24*w,.0,-1.94*r)}
   for si,S in SIDES:
    ang['Pinna.'+S]=(1.47*w,1.82*w*si,.58*sin(t*6.7+si))
    ang['Gaze.'+S]=(-1.59-2.*r,0.,-si*.76-2.9*r)
   expr={'Lids':step(f,31,40)*step(f,52,44),'Smile':.08+.232*r,'Brow':.21*r,'Look up':.18*w+.27*r}
   if 'summon' in sc().get('Variant','').split('+'):
    lift=step(f,14.,72.)
    raisehand=step(f,19.,71.)-.146*step(f,79.,98.)
    ang['Arm.L']=(-45.6*lift,2.2*lift,1.44*lift)
    ang['Sleeve.L']=(-18.13*raisehand,-1.7*raisehand,1.1*raisehand)
    ang['Palm.L']=(10.31*raisehand,-6.*raisehand,-11.6*raisehand)
    ang['Gaze.L']=(-.7-8.9*r,.0,-.57+2.21*r)
    ang['Gaze.R']=(-.7-8.9*r,.0,.57+2.21*r)
    ang['Head']=(3.75+5.29*lift,1.77-9.74*lift,12.6*lift)
    ang['Chest']=(2.1*lift,.75*lift,1.44*lift)
    ang['Hem']=(.74*lift,.76*w,.52*w)
    ang['Pinna.L']=(1.3*w,6.3*lift-.27*sin(f*.34)*w,-.45)
    ang['Pinna.R']=(1.3*w,-2.2*lift+.31*sin(f*.34)*w,.8)
    for z,k in enumerate(['thumb','index','outer']):
     up=[8.,-13.,-19.][z]
     ang[k+'1.L']=qq(V(self.armbasis['L'][2]),(z-1)*7.46*lift)@qq(V(self.armbasis['L'][1]),up*raisehand)
     ang[k+'2.L']=qq(V(self.armbasis['L'][1]),up*raisehand*.619)
    expr['Lids']=step(f,29,33)*step(f,40,33)
    expr['Look up']=.712*r
    expr['Smile']=.262*r
   for k,g in enumerate([-7.3,-19.7,-18.6]):
    for j in ['outer','index','thumb']:
     y=self.armbasis['R'][1]
     twist=qq(V(y),g*(1. if j!='thumb' else .213))
     if j=='thumb':twist=qq(V(self.armbasis['R'][0]),-1.47)@twist
     ang[j+str(k+1)+'.R']=twist
   self.cue(f,ang,expr=expr,world={n:M.Identity(4) for n in ['Arm.R','Sleeve.R','Palm.R']})
def figure(lod=0):
 a=Elder(lod=lod)
 a.fitting()
 return a

