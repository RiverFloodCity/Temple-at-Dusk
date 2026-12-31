"""Velvet at the rim light. Pattern distances are measured on the unposed hood.
The facing uses an old stamp from the skirt at the width of a braid. For the
field, set the shadows of the pile in a second violet dye.
"""
from atelier.cutpile import *

def measure(rows):
 # No projected border. Every vertex in the rolled facing knows its distance
 # to the edge. Across the crown average the ease between successive gores.
 X=np.asarray(rows,dtype=float)
 a=np.linalg.norm(np.diff(X,axis=0),axis=-1)
 b=np.linalg.norm(np.diff(X,axis=1),axis=-1)
 p=np.pad(np.cumsum(a,axis=0),((1,0),(0,0)))
 q=np.pad(np.cumsum(b,axis=1),((0,0),(1,0)))
 q-=q[:,q.shape[1]//2,None]
 u=.85*q[1,:][None,:]+.15*q
 v=.78*p+.22*np.median(p,axis=1,keepdims=True)
 return np.stack([u,v],axis=-1)

def damson(a):
 m,g=startmat('The Senator • velvet underlight','433218',.549)
 uv=g.node('Attribute',attribute_name='damask').outputs['Vector']
 x,y,_=g.xyz(uv)
 fine='patience' in sc().get('Variant','').split('+')
 moss='verdigris' in sc().get('Variant','').split('+')
 c=g.node('Attribute',attribute_name='cut').outputs['Vector']
 nap=g.vec('MULTIPLY',uv,(1.,.78,1.))
 fluff=g.noise(nap,832,2,.669,.08)
 twist=g.noise(g.vec('MULTIPLY',uv,(.27,1.36,.56)),280,2,.51,.09)
 veins=g.noise(g.vec('MULTIPLY',uv,(.5,1.17,.69)),48.,4,.763,.14)
 run=g.noise(g.vec('MULTIPLY',c,(1.22,1.15,.516)),10.5,3,.63,.031)
 drag=g.add(g.mul(veins,.47),g.mul(run,.42),g.mul(twist,.11))
 blend=g.map(drag,.284,.683,.0,1.)
 # A second direction for the crushed nap. Avoid inverse scales that are
 # sharper than the camera even here, just over half a millimetre per pixel.
 offset=g.add(g.mul(veins,5.13),g.mul(twist,1.19))
 thread=g.madd(g.val('COSINE',g.add(g.mul(x,3260.),g.mul(y,818.),offset)),.5,.5)
 if moss:
  pile=g.noise(g.vec('MULTIPLY',c,(.81,1.,1.16)),227.,3,.682,.46)
  if fine:
   pile=g.noise(g.vec('MULTIPLY',uv,(1.32,.64,.73)),307.,3,.613,.18)
   pile=g.madd(pile,.441,.2795)
  thread=g.mix(thread,pile,.51 if fine else .73)
  blend=g.map(g.add(g.mul(pile,.23),g.mul(drag,.77)),.263,.708,0.,1.)
 damask=AS/'cast'/'Damask35.png'
 def weave(pos):
  return g.wire(g.node('RGBToBW'),g.tex(damask,pos,'Non-Color',inter='Cubic'))
 center=g.add(y,-.0147)
 woven=weave(g.combine(g.madd(x,29.75,.5),g.madd(center,35.4,.5),.5))
 mask=g.map(g.val('ABSOLUTE',center),.00431,.00718,1.,.0)
 # One course of very small running stitches on either side.
 def welt(v,sg):
  t=g.val('SINE',g.add(g.mul(x,1848.),g.mul(veins,2.01),g.mul(y,sg*2540.)))
  stripe=g.map(g.val('ABSOLUTE',g.add(y,-v)),.000127,.000713,1.,.0)
  return g.mul(stripe,g.map(t,-.849,.44,.31,1.))
 edge=g.add(g.mul(woven,mask,1.21),g.mul(welt(.00801,-1),.582),g.mul(welt(.02105,1),.714))
 ground=weave(g.vec('MULTIPLY',uv,(7.44,8.1,1.)))
 aged=g.madd(veins,.694,.579)
 ornaments=g.mul(g.add(g.mul(ground,.078),g.mul(edge,.702 if moss else .653)),aged,cl=True)
 base=g.mix('211314','51451e',blend) if moss else g.mix('221412','4e3d1c',blend)
 silk=g.mix(base,'946036',ornaments)
 speckle=g.add(g.mul(fluff,.737),g.mul(thread,.167),g.mul(twist,.549),.28)
 if moss:speckle=g.mul(speckle,g.map(pile,.249,.738,.622,1.393))
 color=g.tint(silk,speckle)
 sheen=g.mix('684449','e6a347',g.map(drag,.236,.695,0.,1.))
 if fine:sheen=g.mix('75454c','edb652',g.map(g.add(g.mul(drag,.78),g.mul(pile,.22)),.303,.675,0.,1.))
 elif moss:sheen=g.mix('634455','e9b64a',g.map(g.add(g.mul(drag,.8),g.mul(pile,.2)),.30,.658,0.,1.))
 sh_weight=g.mul(g.madd(drag,.978,.166),g.madd(speckle,.266,.745))
 n=g.bump(fluff,.000397,.505)
 n=g.bump(twist,.000568,.477 if fine else .283 if moss else .584,n)
 if moss:n=g.bump(pile,.000663,.691,n)
 n=g.bump(thread,.000164,.319,n)
 n=g.bump(veins,.000686,.61,n)
 n=g.bump(ground,.000304,.44,n)
 n=g.bump(edge,.000697,.879,n)
 rough=g.add(g.madd(drag,-.15,.537),g.mul(ornaments,-.182))
 g.result(g.bsdf(color,rough,g.madd(ornaments,.632,.023),n,Sheen_Weight=sh_weight,Sheen_Tint=sheen,Sheen_Roughness=.317 if moss else .345,Anisotropic=.463,Specular_IOR_Level=.181))
 return m

def facing(rows,a,W):
 return mount(a,'Cloth of state • lined hood',rows,[damson(a),a.turning,a.border],measure(rows),
  weights=W,thick=.004648,sections=lambda i,j:2 if i==1 else 1 if i in (0,2) else 0)
