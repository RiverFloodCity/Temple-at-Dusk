"""Longitudinal keratin and uneven growth lines. Coordinates travel with each ray."""
from lib.finish import *

def horn(name,col,gilt=False):
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,col,.374)
 xyz=g.node('Attribute',attribute_name='grain_axis').outputs['Vector']
 x,y,t=g.xyz(xyz)
 # Horizontal sections are cyclic. Use the circle embedded in the first two
 # dimensions so there is no wrapped texture seam down the back of the fan.
 seed=g.node('Attribute',attribute_name='lamella').outputs['Fac']
 h=g.add(t,seed)
 v=g.combine(x,y,g.mul(3.72,h))
 clay=g.noise(v,1.263,3.94,.62,.342)
 p=g.combine(g.add(x,g.madd(clay,.091,-.043)),y,g.mul(.89,h))
 lines=g.noise(p,18.67,3.318,.683,.068)
 fibre=g.noise(p,49.1,2.72,.612)
 nip=g.map(lines,.601,.761,0.,1.)
 mature='agebands' in sc().get('Variant','').split('+')
 f=g.add(g.mul(64.39,t),g.madd(clay,.843,-.442),g.mul(.196,y),g.mul(.227,lines),g.mul(.003,seed))
 if mature:
  # Unequal growth seasons. Each lamella carries its own phase.
  seasons=g.noise(g.combine(g.mul(.237,x),g.mul(.289,y),g.mul(7.834,h)),1.,2.11,.526,.211)
  tide=g.val('SINE',g.add(g.mul(32.97,t),g.mul(2.69,seed)))
  f=g.add(f,g.mul(1.163,tide),g.mul(1.451,seasons),g.mul(.336,clay),g.mul(3.94,seed))
 ridge=g.val('ABSOLUTE',g.val('SINE',g.mul(f,pi)))
 cut=g.map(ridge,.288,.039,0.,1.)
 band=g.map(ridge,.77,.206,0.,1.)
 edge=g.mul(g.map(t,.45,.71,1.,.31),cut,g.map(clay,.233,.56,.31,1.))
 base=g.mix('#472229' if not gilt else '#98695a',col,g.map(clay,.245,.553,.134,1.))
 base=g.tint(base,g.add(g.mul(.98,clay),g.mul(.596,lines),g.mul(.163,fibre),.112))
 bloom=g.mul(nip,g.map(clay,.31,.73,.12,.82))
 base=g.mix(base,'#bb7d59' if not gilt else '#ffe1aa',g.mul(bloom,.447))
 if mature:
  edge=g.mul(edge,g.map(seasons,.182,.756,.109,1.),g.map(lines,.239,.813,.232,1.))
  band=g.mul(band,g.map(seasons,.227,.642,.116,1.))
  seam=g.mul(g.map(lines,.539,.715,0.,1.),g.map(clay,.118,.682,.849,.138))
  base=g.mix(base,'#eaa772' if not gilt else '#ffcd8b',g.mul(seam,.396))
  base=g.tint(base,g.mix((.711,.739,.778),(1.103,1.043,1.041),g.map(t,.117,.424,0.,1.)))
 base=g.tint(base,g.add(1.038,g.mul(edge,-.214),g.mul(band,-.173)))
 sheen=g.add(.537,g.mul(-.226,clay),g.mul(-.174,nip),g.mul(-.096,fibre),g.mul(.113,band))
 norm=g.bump(lines,.000426,.723)
 norm=g.bump(fibre,.000134,.584,norm)
 norm=g.bump(g.add(g.mul(.317,band),edge),.000378,.683,norm,True)
 g.result(g.bsdf(base,sheen,.076,norm,Subsurface_Weight=.127,Subsurface_Scale=.0028,Subsurface_Radius=(1.,.524,.24),
                  Coat_Weight=.156,Coat_Roughness=.311,Specular_IOR_Level=.457))
 return m

