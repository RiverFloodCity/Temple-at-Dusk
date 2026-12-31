"""The listener. The supplied child is static. Skull, ear, eyelid, hand and cloth
surfaces are fitted in rest space. All poses have conventional bone channels
and shape keys. Centimetres matter, especially around the rims of the eyes."""
from atelier.company import *
from atelier.ease import sf
from cast.motion import pulse
from cast.groom import keratin,rooted,unit
from math import exp
HERE=AS/'cast'/'Parts'
def complexion():
 n='Listener • reed and shell pink'
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,'7c8453')
 pic=g.tex(HERE/'Cobnut_texture00.png',inter='Cubic')
 t=g.node('Attribute',attribute_name='cut').outputs['Vector']
 x,y,z=g.xyz(t)
 grain=g.noise(t,1592,2.9,.67)
 soot=g.noise(t,303,3.4,.643,.25)
 smoke=g.noise(t,69.,2.7,.664,.077)
 c=g.tint(pic,(.617,.668,.533))
 c=g.mix(c,g.tint('829060',g.madd(smoke,.371,.878)),.27)
 c=g.tint(c,g.madd(soot,.361,.791))
 c=g.tint(c,g.madd(grain,.197,.897))
 strength=.631
 if 'moat' in sc().get('Variant','').split('+'):
  msk=g.mul(g.map(g.val('ABSOLUTE',x),.0111,.0003,0.,1.),g.map(z,.29,.308,0.,1.))
  strength=g.madd(msk,-.624,.63)
  c=g.mix(c,g.tint('70805b',g.mul(g.madd(smoke,.456,.729),g.madd(soot,.322,.869),g.madd(grain,.191,.887))),msk)
 nm=g.set(g.set(g.node('NormalMap'),'Color',g.tex(HERE/'Cobnut_texture02.png',color='Non-Color')),0,strength)
 b=g.bump(grain,.000131,.418,nm.outputs[0])
 b=g.bump(soot,.00022,.293,b)
 rough=g.madd(grain,.186,.426)
 if 'drift' in sc().get('Variant','').split('+'):
  from atelier.breeze import skin_tone
  c,b=skin_tone(g,t,c,b)
 ears=g.map(g.val('ABSOLUTE',x),.062,.163,.148,.384)
 g.result(g.bsdf(c,rough,0.,b,Specular_IOR_Level=.293,Subsurface_Weight=ears,Subsurface_Radius=(1.,.637,.273),Subsurface_Scale=.0043,Sheen_Weight=.056,Sheen_Tint='b39975'))
 return m
def blacktea():
 n='Listener • star and amber glass'
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,'1e1611')
 uv=g.node('Attribute',attribute_name='ocular').outputs['Vector']
 x,y,z=g.xyz(uv)
 r=g.vec('LENGTH',g.combine(x,z,0.)).node.outputs[1]
 tracking='lookout' in sc().get('Variant','').split('+')
 damp='treacle' in sc().get('Variant','').split('+')
 if tracking:r=g.mul(r,1.056 if damp else 1.128)
 t=g.val('ARCTAN2',z,x)
 spokes=g.combine(g.mul(t,9.),g.mul(r,3.),r)
 fine=g.noise(spokes,1.9,3,.737,.236)
 iris=g.ramp(fine,[(.21,'161111'),(.39,'2f1911'),(.567,'48291c'),(.705,'89512b'),(.868,'ba8747')])
 iris=g.tint(iris,g.ramp(r,[(.23,'0e0b0c'),(.474,'974d2a'),(.56,'ddc992'),(.63,'faf5df'),(.724,'684025'),(.813,'131012')]))
 col=g.mix('08080a',iris,g.map(r,.437,.494,0.,1.))
 if not damp:col=g.mix(col,g.mix('54483d','846653',fine),g.map(r,.846,.914,.0,1.))
 if tracking:
  sclera=g.mix('3a2c27','715044',fine) if damp else g.mix('5f442b','957456',fine)
  col=g.mix(col,sclera,g.map(r,.851,.985,0.,1.))
  col=g.tint(col,g.madd(g.map(r,.429,.739,0.,1.),.69,.946))
  g.result(g.bsdf(col,.151,0.,None,Coat_Weight=.512,Coat_Roughness=.067,Specular_IOR_Level=.392))
 else:g.result(g.bsdf(col,.115,0.,None,Coat_Weight=.615,Coat_Roughness=.049,Specular_IOR_Level=.522))
 return m
def gaze(a,C,S):
 r=float(a.src['r']);n=88 if not a.lod else 47
 vs=[];d=[];fs=[]
 for i,t in enumerate(np.r_[np.linspace(.003,.944,29),np.linspace(.978,pi-.014,28)]):
  for j in range(n):
   u=j*tau/n
   p=V((sin(t)*sin(u),-cos(t),sin(t)*cos(u)))
   d.append(tuple(p))
   p.y-=.074*step(t,1.018,.184)
   vs.append(C+r*p)
   if i:
    k=(i-1)*n
    q=(j+1)%n
    fs.append((k+j,k+q,k+n+q,k+n+j))
 fs.extend([tuple(reversed(range(n))),tuple(range(len(vs)-n,len(vs)))])
 o=a.mesh('Eyes • dark cornea '+S,vs,fs,blacktea(),bone='Gaze.'+S,subd=1 if not a.lod else 0)
 attr(o,'ocular','FLOAT_VECTOR','POINT',d)
def skin(a):
 d=a.src
 v,f=d['v'],d['f']
 if 'drift' in sc().get('Variant','').split('+'):
  from atelier.breeze import shape
  v=shape(v)
  if 'moat' in sc().get('Variant','').split('+'):
   from atelier.breeze import eyelids
   v=eyelids(v,d)
 x,y,z=v.T
 p=abs(x);s=np.where(x<0,'R','L')
 fn=sf(p,.051,.097)*sf(z,.231,.264)
 base=sf(z,.249,.224)*.868
 wt=[{'Pinna.'+sg:t,'Chest':(1-t)*k,'Head':(1-t)*(1-k)} for sg,t,k in zip(s,fn,base)]
 o=a.surface('Face • aperture and pinnae',v,f,complexion(),weights=wt,uvs=d['u'],subd=2 if a.lod==0 else 1)
 for m in o.modifiers:
  if m.type=='SUBSURF':m.use_limit_surface=False;m.quality=1
 for shape in ('blink','wrap','brow','smile','breath','wake'):
  a.formkey(o,shape,v+d[shape])
 for si,S in SIDES:gaze(a,a.j0('eye.'+S),S)
 a.face=o
class Listener(Player):
 def __init__(self,*args,lod=0,**kw):
  super().__init__(23,'Seed',*args,suit='nest',lod=lod,**kw)
  self.src=d=dict(np.load(HERE/'Cobnut.npz'))
  annotated(self,d['credits'])
  self.part.dye='b8b9aa'
  self.define('Base',(0,0,.116),(0,0,.161))
  self.define('Chest',(0,0,.147),(0,-.004,.224),'Base')
  self.define('Head',(0,-.007,.248),(0,-.019,.321),'Chest')
  self.define('Hem',(0,.008,.131),(0,.008,.027),'Base')
  if 'velum' in sc().get('Variant','').split('+'):self.hands=dict(np.load(HERE/f'Listener{min(lod,1)}.npz'))
  for si,S in SIDES:
   eye=V(d['centre']);eye.x*=si
   self.j['eye.'+S+'____head']=eye
   self.define('Gaze.'+S,eye,eye-Y*.027,'Head')
   self.define('Pinna.'+S,(si*.067,-.014,.285),(si*.151,-.012,.309),'Head')
   self.define('Arm.'+S,(si*.061,.002,.198),(si*.091,-.006,.158),'Chest')
   self.define('Sleeve.'+S,(si*.091,-.006,.158),(si*.119,-.041,.137),'Arm.'+S)
   self.define('Palm.'+S,(si*.119,-.041,.137),(si*.126,-.052,.112),'Sleeve.'+S)
   self.define('Foot.'+S,(si*.033,0.,.041),(si*.037,-.036,.016),'Base')
   if hasattr(self,'hands'):
    for digit,row in enumerate(self.hands['b']):
     par='Palm.'+S
     for k in range(3):
      name=f'Digit {digit}.{k}.'+S
      self.define(name,row[k]*[si,1,1],row[k+1]*[si,1,1],par);par=name
  self.assemble()
  skin(self)
  flags=sc().get('Variant','').split('+')
  if 'velum' in flags:
   from atelier.felt import jacket
   jacket(self)
  if 'drift' in flags:
   from atelier.breeze import breeze
   breeze(self)
 def posechild(self,f,lids=0.,curious=0.,smile=0.,breath=0.,wake=0.,angles=None,travels=None):
  return self.cue(f,angles or {},travels,dict(blink=lids,wrap=4.*lids*(1.-lids),brow=curious,smile=smile,breath=breath,wake=wake))
def figure(lod=0):
 a=Listener(lod=lod)
 for f in range(1,97):
  turn=step(f,16,57);n=sin(.12*(f-5.))
  blink=step(f,40.,43.)*step(f,48.,44.)
  keys={'Head':(-3.7*turn,6.34*turn,-18.1*turn),'Chest':(-.66*turn,.338*n,-2.9*turn)}
  for si,S in SIDES:
   keys['Gaze.'+S]=(-.531-4.1*turn,0.,4.8*turn-si*1.6)
   keys['Pinna.'+S]=(0.,si*(n*1.19-5.94*step(f,39+si*3,73+si)-.631),si*3.127*turn)
   lift=turn*(1.-si)*.5
   keys['Arm.'+S]=(-3.3*turn-19.*lift,si*.16,si*(-.92-5.3*lift))
   keys['Sleeve.'+S]=(-22.8*lift,-si*7.3*lift,-si*13.28*lift)
   keys['Palm.'+S]=(-14.*lift,si*13.3*lift,si*7.3*lift)
   if hasattr(a,'hands'):
    for d in range(3):
     for j in range(3):
      keys[f'Digit {d}.{j}.'+S]=((-1.27-3.3*d)*lift*(1.-.38*j),si*(4.8-6.*lift)*(1. if d else -.71),si*(3.-2.*d)*lift)
  a.posechild(f,blink,.451*turn,.218+.324*turn,.33+.33*n,.16*turn*(1.-blink),keys,{'Chest':(0.,0.,n*.0014)})
 return a

