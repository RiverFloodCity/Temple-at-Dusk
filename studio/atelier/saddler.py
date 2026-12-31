"""Upper surface of the walnut rail, embossing and worn saddle leather.
Apply only inside the joinery study, at a working distance under a metre."""
from lib.finish import db,Graph,findmap

def finish(s):
 if s.get('Close work'):return
 s['Close work']=True
 # Walnut veneer. Cut nearly parallel to the grain. Slower, dark bands
 # bow around the changing direction of the grain at the end of the arm.
 m=db.materials['Seat • oiled walnut']
 g=Graph(m.node_tree)
 p=g.node('TexCoord').outputs['Object']
 x,y,z=g.xyz(p)
 streak=g.noise(p,6.,4.,.526,.271)
 base=g.combine(g.add(x,g.mul(streak,.014)),g.mul(y,.134),g.mul(z,.7))
 ribbons=g.noise(base,147.,4,.681,.74)
 w=g.vec('MULTIPLY',base,(2.9,6.,2.4))
 fibres=g.noise(base,531.,3,.647,.23)
 cut=g.noise(p,691.,2,.718,.16)
 oak=g.tex(findmap('mocha_oak_veneer','diff'),w,box=True).outputs[0]
 f=g.wire(g.node('RGBToBW'),oak)
 tone=g.add(g.mul(f,.421),g.mul(ribbons,.54),g.mul(fibres,.28),g.mul(streak,.186),-.056)
 color=g.ramp(tone,[(0,'#220f0b'),(.27,'#3e1c0e'),(.425,'#5a2b12'),(.49,'#764427'),(.613,'#875336'),(.765,'#a66938'),(.931,'#d09563')])
 hollow=g.map(fibres,.24,.48,.83,0)
 color=g.mix(color,'#24140b',g.mul(hollow,.63))
 rough=g.add(g.mul(ribbons,.29),g.mul(cut,.138),.19)
 n=g.bump(cut,.00012,.63)
 n=g.bump(hollow,.000273,.61,n,invert=True)
 n=g.bump(ribbons,.000357,.71,n)
 g.result(g.bsdf(color,rough,.022,n,Coat_Weight=.127,Coat_Roughness=.37,Specular_IOR_Level=.345))
 # The pores on an oiled hide have dark roots and a soft light-facing rim.
 m=db.materials['Seat • worn grip']
 g=Graph(m.node_tree)
 p=g.node('TexCoord').outputs['Object']
 grain=g.vec('MULTIPLY',p,(7.34,7.86,7.17))
 finish=g.tex(findmap('brown_leather','diff'),grain,box=True).outputs[0]
 hide=g.wire(g.node('RGBToBW'),finish)
 coarse=g.noise(p,33.,3.,.641,.284)
 fine=g.noise(p,764.,2.4,.588,.58)
 flake=g.noise(grain,45.,2.3,.572,.477)
 edge=g.node('TexVoronoi',feature='DISTANCE_TO_EDGE',voronoi_dimensions='3D')
 g.set(edge,'Vector',p);g.set(edge,'Scale',289.3)
 pits=g.map(edge.outputs['Distance'],.016,.139,.83,0)
 rim=g.map(flake,.25,.45,.67,.01)
 depth=g.add(g.mul(pits,.263),g.mul(rim,.46),g.mul(fine,.223))
 tone=g.add(g.mul(hide,.572),g.mul(coarse,.373),g.mul(flake,.188),g.mul(depth,-.25),.166)
 col=g.ramp(tone,[(0,'#320e10'),(.29,'#5c1812'),(.42,'#7e211f'),(.55,'#983526'),(.71,'#b65339'),(1,'#d3754a')])
 spec=g.add(.117,g.mul(flake,.28),g.mul(depth,.361),g.mul(coarse,.095))
 n=g.bump(fine,.00016,.61)
 n=g.bump(hide,.00061,.75,n)
 n=g.bump(depth,.000617,.729,n,invert=True)
 g.result(g.bsdf(col,spec,.0,n,Sheen_Weight=.037,Sheen_Tint='#df6646',Coat_Weight=.109,Coat_Roughness=.321,Specular_IOR_Level=.396))
 print('SADDLER',s.name,flush=True)
