"""Rest-space optical paint for the two-layer CC0 ocular mesh.
The pupil and limbus do not inherit any glint from the pigment.
The shallow cap has a single, angle-dependent highlight.
"""
from lib.finish import *

def optics(actor,texture):
 p=actor.part
 candle='candle' in sc().get('Variant','').split('+')
 m,g=startmat(p.name+' • sclera and iris',p.iris)
 atlas=g.tex(texture)
 uv=g.node('TexCoord').outputs['UV']
 # In the atlas each cup is separate. The shared transparent circle
 # at (.938, .069) is the outer physical cornea.
 a=g.vec('SUBTRACT',uv,(.292,.291,0))
 b=g.vec('SUBTRACT',uv,(.708,.703,0))
 da=g.dot(a,a);db=g.dot(b,b)
 xy=g.vec('NORMALIZE',g.mix(a,b,g.val('LESS_THAN',db,da)))
 r=g.val('SQRT',g.val('MINIMUM',da,db))
 study='studious' in sc().get('Variant','').split('+') and p.name in ('Oren','Suvi')
 amber=p.name=='Thenn' and 'ambergris' in sc().get('Variant','').split('+')
 if actor.edition in (4,9):r=g.mul(r,.907 if actor.edition==4 else .977)
 if study:r=g.mul(r,1.083 if actor.edition!=9 else .772)
 if amber:r=g.mul(r,1.048)
 greet=actor.edition==12 and 'recognition' in sc().get('Variant','').split('+')
 if greet:r=g.mul(r,1.049)
 illum=g.wire(g.node('RGBToBW'),atlas.outputs[0])
 # Fibres radiating from the dark rim of the pupil, ending in a soft
 # border. Colour is multiplied into the existing asset detail.
 ray=g.noise(g.vec('ADD',xy,g.combine(0.,0.,g.mul(r,3.07))),17.,3.82,.57,.12)
 stria=g.map(illum,.0034,.039,.528,1.52)
 shade=g.madd(ray,.96,.548)
 inner=g.map(r,.0455,.0516,0.,1.) if amber else g.map(r,.0365,.0436,0.,1.)
 edge=g.map(r,.099,.111,1.,.201)
 gold=g.map(r,.041,.077,.31,0.)
 pigment=g.tint(g.mix(p.iris,'#925327',gold),g.mul(stria,shade,edge,1.624 if candle else 1.29))
 if amber:
  # The iris stays recognisably honey coloured in shade. Increase the
  # ratio of the dark, wet pupil to the fibres in this late western light.
  grain=g.map(ray,.287,.699,.751,1.21)
  pigment=g.tint(pigment,g.mul(grain,g.map(r,.074,.101,.664,.293)))
 if greet:
  inner=g.map(r,.0463,.0532,0.,1.)
  pigment=g.tint(pigment,g.mul(g.map(r,.066,.105,.781,.271),g.map(ray,.26,.75,.642,1.108)))
 pigment=g.mix((.0018,.0019,.0029),pigment,inner)
 sclera=g.tint(atlas.outputs[0],(.842,.817,.774) if actor.suit!='rest' and p.name!='Vela' else (.777,.716,.669))
 if 'umber' in sc().get('Variant','').split('+'):
  # The narrow side window is much brighter than the skin beneath the brow.
  # Darken the limbus and retain the reflection on the outer cap.
  bias=.618 if p.name in ('Eran','Issa') else .815
  sclera=g.tint(sclera,(bias*1.011,bias*.963,bias*.929))
  pigment=g.tint(pigment,.518 if p.name in ('Eran','Issa') else .77)
 if p.name=='Sora' and 'tutor' in sc().get('Variant','').split('+'):
  pigment=g.tint(pigment,(.581,.61,.723))
  sclera=g.tint(sclera,(.892,.93,1.))
 mix=g.map(r,.1121,.1228,1.,0.)
 if study:pigment=g.tint(pigment,(1.814,1.592,1.271) if actor.edition!=9 else (.566,.416,.527))
 hue=g.mix(sclera,pigment,mix)
 # Two neighbouring highlights once made a bright bar across the iris.
 # Keep the pigment diffuse. The curved wet exterior catches the practical.
 dye=g.bsdf(hue,g.madd(mix,.243,.291),IOR=1.369,
           Specular_IOR_Level=g.madd(mix,-.204,.269) if candle else g.madd(mix,-.132,.151),Subsurface_Weight=g.madd(mix,-.119,.119),
           Subsurface_Scale=.00084,Subsurface_Radius=(1.,.558,.311))
 fresnel=g.wire(g.node('Fresnel'),1.357)
 wet=g.bsdf((.93,.973,1.),.078 if candle else .114,1.)
 cap=g.blend(g.mul(fresnel,1.061 if candle else .871),g.node('BsdfTransparent'),wet)
 g.result(g.blend(atlas.outputs['Alpha'],cap,dye))
 return m

