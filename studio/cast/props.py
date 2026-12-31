"""Physical prop coordinates. The Prop bone is at the centre of the first hand grip."""
from cast.rig import *
from lib.finish import *
from lib.ornament import *
def attach(a,obj,bone='Prop'):
 obj.parent=a.armature
 obj.parent_type='BONE';obj.parent_bone=bone
 obj.matrix_parent_inverse=(a.bones[bone] @ M.Translation((0,a.armature.data.bones[bone].length,0))).inverted()
 return obj
def grip(a,S,contact,axis,forward=(0,-1,0),pole=None,turn=0,**args):
 si=1 if S=='L' else -1
 z=V(axis).normalized();w=V(forward)
 r=(w-w.dot(z)*z).normalized()
 theta=.096
 thumb=z*cos(theta)-r*sin(theta)
 palm=r*cos(theta)+z*sin(theta)
 R=frame2(thumb,palm)
 n=R@Z
 l=(a.j0('finger3-1.'+S)-a.j0('wrist.'+S)).length
 goal=V(contact)-palm*l*.788+si*n*l*.179
 if a.style.get('grasp'):
  goal=V(contact)-palm*l*.752+si*n*l*.287
  args['wrap']=M((si*n,-r,z)).transposed()
 return dict(at=goal,thumb=thumb,fingers=palm,grip=True,curl=(.74,.891,.909,.875,.842),spread=-1.3,pole=pole or (.52*si,.18,-1),turn=turn,**args)
def hold(a,contact,axis,forward=(0,-1,0),s='R',other=0,pole=None,forward2=None,pole2=None,roll=0,**args):
 z=V(axis).normalized();pos=V(contact)
 ar={s:grip(a,s,pos,z,forward,pole,**args)}
 if other:
  ax=z if other<0 else -z
  S='L' if s=='R' else 'R'
  ar[S]=grip(a,S,pos+z*other,ax,forward2 or forward,pole2)
 r=z.to_track_quat('Z','Y')@qq(Z,roll)
 return dict(arms=ar,prop=basis(pos,r))
def hilt(g,a,p,sz,guard=False):
 rubber=surface('Banded grip','#282326',.52,0,'brown_leather',.12,.2,.00035)
 alloy=surface('Pommel • worked bronze','#a98a59',.323,.75,repeat=.058,bump=.000032,grain=.11)
 steel=surface('Nickel guard','#aaa7a1',.29,.86,repeat=.081,bump=.000031,grain=.1)
 black=a.black
 dot=emit('Readiness indicator','#95dbee' if not guard else '#e8ae47',1.7)
 # Coordinates in mm
 with g.xf(p,s=.001*sz):
  ext=50 if a.style.get('grasp') and (not guard or 'oiled' not in sc().get('Variant','').split('+')) else 0
  g.lathe((0,0,0),[(13,-136-ext),(17.5,-134-ext),(20,-130-ext),(20,-113-ext),(16,-107-ext),(16,59),(21,66),(21,74),(17,78),(17,94),(22,102),(22,110)], [steel,alloy,black,steel,rubber,steel,alloy,black,steel,steel,alloy],40)
  for i in range(-ext//10,16):
   z=i*10-102
   g.hoop((0,0,z),16.25,.81,rubber if i not in [0,1,14,15] else alloy,36,7)
  g.band((0,0,50),15.7,18.1,9,steel,44)
  for i in range(4):g.band((0,0,78+i*5.2),16.5,19.6,2.7,black,40)
  for i in range(9):
   with g.xf(r=tau*i/9):
    g.rounded((0,19,-120-ext),(4.8,3.9,15),2.28,alloy if guard else steel,'XZ',3)
    g.block((0,20.8,70),(3.8,1.1,7.8),black)
  with g.xf((0,-17,68),(pi/2,0,0)):
   g.cyl((0,0,3.5),7,5,black,24)
   g.cyl((0,0,6.5),5.6,3,alloy,24)
   g.cyl((0,0,8.5),3.5,1,dot,24)
  g.band((0,0,112),13,22,4,steel,44)
  g.cyl((0,0,110),13,1,black,44)
  g.hoop((0,0,111),11.3,1.2,alloy,44,8)
  if not guard:
   g.cyl((0,0,-136.4-ext),10,2.8,steel,24)
   with g.xf((0,0,-141-ext),(pi/2,0,0)):g.hoop((0,0,0),7,1.4,steel,24,8)
def equip(a):
 if a.prop=='pike' and a.edition==16:
  from atelier.vigil import double
  return double(a)
 if a.prop=='pike':
  g=a.group('Vigil • paired emitters',.00037)
  r=.0092*a.H
  g.cyl((0,0,-.12),r,1.09,a.black,28)
  for s in [-1,1]:
   with g.xf((0,0,-.12),(pi*(s<0),0,0)):
    hilt(g,a,(0,0,.536),1.08,True)
    for h in [.232,.252,.31,.322,.365,.382,.4]:
     g.band((0,0,h),r-.002,r+.0018,.008,a.gold if h not in (.31,.4) else a.silver,32)
    g.band((0,0,.352),r-.002,r+.001,.048,a.strap,30)
  for h in np.arange(-.314,.082,.011):g.hoop((0,0,h),r,.00076,a.strap,20,5)
  attach(a,g.finish())
 elif a.prop in ('blue','teal','jade','brass','idle'):
  sz=.74*a.H/1.32 if a.child else 1.01
  g=a.group('Training hilt • machined',.00036)
  hilt(g,a,(0,0,0),sz)
  attach(a,g.finish())
  if a.prop!='idle':
   shade={'blue':'#0e49ff','jade':'#4aff9a','teal':'#34e3ff','brass':'#ffab26'}[a.prop]
   nm='Practice emitter • '+a.prop
   if not db.materials.get(nm):
    m,gr=startmat(nm,shade,.26,0,True)
    theta=gr.node('LayerWeight').outputs['Facing']
    core=gr.map(theta,.028,.24,1.,0.)
    c=gr.mix(shade,'#dceeff',core)
    intensity=gr.madd(core,22,5.66)
    # Use visible high output for lens and mirrors and a smaller fraction for diffuse transport.
    ray=gr.node('LightPath').outputs
    flux=gr.mix(.16,1.,gr.add(ray['Is Camera Ray'],ray['Is Glossy Ray']))
    gr.result(gr.em(c,gr.mul(intensity,flux)))
   m=db.materials[nm]
   tip=.495*a.H;rad0=.0144*sz
   g=a.group('Teaching blade • luminous plasma')
   g.lathe((0,0,0),[(rad0,.0),(rad0,tip-.008),(rad0*.91,tip-.003),(rad0*.69,tip),(rad0*.045,tip+.003)],m,32)
   a.emitter=attach(a,g.finish((0,0,.109*sz)))
   a.glint=[]
   for j in range(4):
    h=.109*sz+tip*(j+.52)/4
    l=light('Spill • '+a.name,(0,0,h),'POINT',2.32,shade,a.co,size=.063,spec=.34)
    attach(a,l);a.glint.append((l,h))
   a.sabrelen=tip
 else:raise ValueError(a.prop)
def power(a,f,r):
 r=sat(r)
 key(a.emitter,'scale',f,(max(.0001,sat(r*9)),)*2+(max(.0001,r),))
 for j,(o,h) in enumerate(a.glint):
  key(o.data,'energy',f,2.68*r)
  key(o,'location',f,(0,0,h-(1-r)*a.sabrelen*(j+.52)/4))

