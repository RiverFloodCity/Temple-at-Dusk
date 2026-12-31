"""Countershading, small reflective cells and the distal nail bed.
Dorsal coordinates in millimetres. The palette follows the crown on each head.
"""
from lib.finish import *

def stipple(g,a,diff,rough,bump,shine,hot,sheen,cool,warm,soft,frac):
 blue=a.name=='Ilu'
 sable='anemone' in sc().get('Variant','').split('+')
 hand=g.node('Attribute',attribute_name='palm').outputs['Fac']
 x,y,z=g.xyz(g.node('Attribute',attribute_name='rill').outputs['Vector'])
 # A thin violet half-shadow separating the temples from the bright malar surface.
 patch=g.mul(g.map(warm,.387,.782,.251,1.),hot)
 diff=g.tint(diff,g.mix((1.,1.,1.),(.689,.76,.897) if blue else (.917,.651,.514),patch))
 diff=g.tint(diff,g.mix((1.,1.,1.),(.52,.773,.813) if blue else (.553,.544,.496),cool))
 face=g.map(hand,.39,.65,1.,0.)
 dark=(.691,.769,.856) if blue else (.799,.684,.622)
 diff=g.tint(diff,g.mix((1,1,1),dark,face))
 # The dorsal pigment transitions continuously into the fingers. Muted on the palms.
 t=g.map(y,-14.,125.,.441,1.)
 palette=g.mix('#448a86' if blue else '#ac6145','#246377' if blue else '#7b4335',t)
 palette=g.tint(palette,g.madd(soft,.961,.527))
 base=g.mul(hand,g.map(z,-9.,27.,.42,.166))
 diff=g.mix(diff,palette,base)
 diff=g.tint(diff,g.add(.772,g.mul(warm,.383),g.mul(frac,.097)))
 # Pairs of lines break into islands as the tendons diverge.
 width=g.madd(y,.00641,.552)
 gill=g.val('DIVIDE',g.add(x,g.mul(3.197,soft),g.madd(warm,1.44,-2.16)),g.val('MAXIMUM',width,.453))
 wave=g.add(g.mul(.307,gill),g.mul(.841,g.val('SINE',g.madd(y,.072,g.mul(gill,.026)))))
 fringe=g.val('ABSOLUTE',g.val('SINE',g.mul(.5,wave)))
 back=g.mul(hand,g.map(y,-8.,28.,0.,1.),g.map(y,108.,58.,0.,1.),g.map(z,-1.,10.,1.,0.))
 broken=g.map(soft,.284,.713,.13,1.)
 furrow=g.mul(back,g.map(fringe,.86,.41,0.,1.),broken)
 diff=g.tint(diff,g.mix((1.,1.,1.),(.116,.477,.571) if blue else (.517,.286,.233),furrow))
 # Pale cells either side of each track. Distances are calculated in the bind pose.
 v=g.combine(g.add(x,g.mul(1.79,soft)),g.mul(y,.883),g.mul(z,.619))
 cell=g.node('TexVoronoi',feature='F1')
 g.set(cell,'Vector',v);g.set(cell,'Scale',.153);g.set(cell,'Randomness',.854)
 d=cell.outputs['Distance']
 spangle=g.mul(g.map(d,.227,.123,0.,1.),g.map(fringe,.23,.84,.197,1.),back,g.map(warm,.286,.653,.335,1.))
 mottling=g.mul(g.map(d,.332,.236,0.,1.),back)
 diff=g.tint(diff,g.madd(mottling,-.239,1.))
 diff=g.mix(diff,'#bbd3a1' if blue else '#edb46a',g.mul(spangle,.566))
 bump=g.bump(g.add(spangle,g.mul(.464,furrow)),.000134,.59,bump)
 # Keratin sits flush with the nail bed, with taper, cuticle and a thin free edge.
 A,B,C=g.xyz(g.node('Attribute',attribute_name='cuticle').outputs['Vector'])
 a2=g.mul(A,A,g.madd(B,-.099,1.))
 v2=g.add(B,g.madd(a2,.031,-.024))
 sq=g.mul(v2,v2)
 r=g.add(g.mul(a2,a2),g.mul(sq,sq),g.madd(frac,.104,-.052))
 if 'cascade' in sc().get('Variant','').split('+'):
  r=g.add(g.mul(.314,r),g.mul(a2,.738),g.mul(sq,.645))
 active=g.mul(hand,g.map(C,-.672,1.032,0.,1.))
 plate=g.mul(active,g.map(r,1.186,.722,0.,1.))
 edge=g.mul(active,g.map(r,1.845,1.189,0.,1.))
 free=g.map(g.add(B,g.mul(a2,.127)),.703,.836,0.,1.)
 moon=g.map(g.add(B,g.mul(a2,.43)),-.481,-.729,0.,.67)
 keratin=g.mix('#658d92' if blue else '#a7745f','#bad6bc' if blue else '#e4b48c',g.add(free,moon))
 keratin=g.tint(keratin,g.madd(frac,.413,.756))
 if sable:
  # Keep the white of the nail below the luminous trim on the cuff.
  keratin=g.tint(keratin,(.472,.506,.433))
  diff=g.tint(diff,g.mix((1,1,1),(1.26,1.18,1.058) if not blue else (.852,.91,.963),hand))
  diff=g.tint(diff,g.mix((1,1,1),(.47,.78,.886) if blue else (.617,.509,.43),g.mul(hot,.738,hand)))
  # Transverse folds and pores on the middle and proximal phalanges.
  line,power,total=g.xyz(g.node('Attribute',attribute_name='fold').outputs['Vector'])
  phase=g.add(line,g.madd(frac,.048,-.024),g.madd(warm,.126,-.063))
  bend=g.val('ABSOLUTE',g.val('SINE',g.mul(phase,pi)))
  softline=g.mul(power,g.map(bend,.61,.066,0.,1.),hand)
  crease=g.mul(g.map(bend,.213,.064,0.,1.),softline)
  diff=g.tint(diff,g.madd(softline,-.342,1.))
  bump=g.bump(crease,.000311,.685,bump,True)
  bump=g.bump(g.mul(sheen,hand),.000841,.713,bump)
 diff=g.tint(diff,g.madd(edge,-.39,1.))
 diff=g.mix(diff,keratin,g.mul(plate,.84))
 rough=g.add(rough,g.mul(shine,.161),g.mul(plate,-.175),g.mul(spangle,-.22),g.mul(hand,-.053))
 bump=g.bump(edge,.000171,.81,bump,True)
 bump=g.bump(plate,.000371,.756,bump)
 return diff,rough,bump,g.add(plate,spangle)

