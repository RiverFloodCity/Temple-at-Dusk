"""Pale bronze and red jasper. Fit individual leaves over the actual forehead
and the root of each horn. A separate chase carries weight down to the nose.
Following the supplied 09/03 art, with the contour of 09/01."""
from atelier.cutter import *
from mathutils.bvhtree import BVHTree
def coronet(a,hair,org):
 trees=[BVHTree.FromPolygons([v.co for v in o.data.vertices],[list(f.vertices) for f in o.data.polygons]) for o in (hair,a.skin_surface)]
 g=a.group('Crown • twin combs',.000104)
 gold=surface('Court • chasing','bf8145',.301,.768,'grey_plaster_02',.089,.383,.00005)
 pale=surface('Court • polished borders','edc378',.234,.846,repeat=.076,bump=.000038)
 oxide=surface('Court • smoked bronze','69311a',.436,.557,repeat=.131,bump=.000073)
 scarlet=mat('Court • jasper','8c3020',.189,.361,Coat_Weight=.751,Coat_Roughness=.089)
 bead=mat('Court • honey','fcc468',.206,.458,Coat_Weight=.69,Coat_Roughness=.074)
 def loc(x,z,h=0.):
  base=org+V((x,-273.,z))*.001
  hits=[T.ray_cast(base,Y,.466)[3] for T in trees]
  h0=min(j for j in hits if j is not None)
  return base+Y*(h0-h*.001)
 def bend(t,side,h=0.):
  return loc(side*(73.7*sin(t)-1.62*sin(t*4)),117.*cos(t)-11.66-4.3*cos(t*4.81),h)
 for side in [-1,1]:
  # Two chains sit in a channel pressed into a single red-bronze strip.
  for k in (-1,0,1):
   arc=[]
   for t in np.linspace(.0,1.286,117):
    p=bend(t,side,1.97 if k else .69);arc.append(p+V((side*sin(t)*k,0,k*cos(t)))*.00248)
   g.rope(arc,.00103 if k else .00254,pale if k else oxide,8)
  for j,t in enumerate(np.linspace(.22,1.218,7)):
   axis=V((side*sin(t),-.369,cos(t))).normalized()
   x=V((cos(t),0,-side*sin(t)))
   offset=bend(t,side,1.91)
   sca=1.-j/19.
   with g.xf(offset,M((x,axis.cross(x),axis)).transposed().to_quaternion()):
    g.lathe((0,0,0),[(r*.001*sca,h*.001*sca,q*.001*sca) for h,r,q in [(-3,1.8,1.),(0.,6.,3.),(1.38,6.41,3.31),(5.6,4.16,2.04),(13.7,1.51,.86),(16.,.21,.23)]],[oxide,gold,pale,gold,gold],8,False)
    g.oval((0,-.00233,.0036),(.00311,.001561,.00377),scarlet if j%2==0 else oxide,14,9)
    g.oval((0,-.003811,.0036),(.00147,.00073,.00209),bead,14,9)
   if j<6:
    p=bend(t+.084,side,3.1)
    g.oval(p,.002517,gold,13,7);g.oval(p-Y*.001941,.001177,pale,11,7)
  p=bend(.136,side,4.392)
  g.oval(p,(.00418,.00396,.00497),pale,14,7)
  g.oval(p-Y*.00338,(.00208,.00178,.00269),oxide,12,6)
 # Fine articulated chain between the brows, the upper roundel and hinged ruby.
 for s in (-1,1):
  g.rope([loc(s*(1.1+1.48*step(t,52,93)),t,1.76) for t in np.linspace(14,101,59)],.00083,gold,7)
 for z,r in [(102.,10.47),(87.,4.47),(77.,2.72),(69.,4.39),(60.,2.31),(52.,3.17),(44.,2.29),(37.,2.46),(30.,2.31),(24.,1.56),(18.,2.16),(12.,1.24)]:
  p=loc(0,z,3.)
  with g.xf(p,Euler((rad(85.-max(0.,(z-30.)*.49)),.0,.0),'XYZ')):
   g.lathe((0.,0.,0.),[(u*r*.001,h*r*.001) for u,h in [(.44,-.731),(.93,-.16),(1.,0.),(1.,.19),(.815,.261),(.618,.296)]],[oxide,gold,oxide,gold,pale],26)
   g.hoop((0,0,r*.000241),.000867*r,.000113*r,pale,29,7)
   g.oval((0,0,r*.000213),(.000641*r,.000649*r,.000382*r),scarlet if z>41. and z!=77. else bead,20,10)
   if z==102:
    for i in range(16):
     t=tau*i/16;g.oval((.0107*sin(t),.0107*cos(t),.0005),.0013,gold,11,6)
 applied(a,g,'Head')
