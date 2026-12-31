"""Sunset clasp. The teacher's two long stoles fasten across the shoulders."""
from cast.rig import *
from lib.ornament import wheel
from cast.regalia import applied
def fasten(a,bod,rows,weights,s):
 H=a.H
 def anchor(u,z=.785):
  # Back of tunic, adjusted outwards where the stoles cross the braid.
  R=bod.section(z+bod.d)[0]
  inner=.004+.012*step(abs(u),.027,.058)
  if 'together' in sc().get('Variant','').split('+'):
   inner-=.0051*step(abs(u),.024,.068)
  return bod.point(pi-asin(u/R),z+bod.d,inner)
 # A pair of lozenge-shaped catches. Each retains two looped cords.
 g=a.group('Braid • diamond catches',.00038)
 with g.xf(anchor(.068*s),r=(-pi*.49,0,-s*.447),s=H):
  g.extrude([(.009,0),(0,.0121),(-.009,0),(0,-.0121)],-.0054,.0011,a.strap)
  g.extrude([(.0071,0),(0,.0094),(-.0071,0),(0,-.0094)],.001,.0024,a.gold)
  g.oval((0,0,.0028),(.003,.0049,.0014),a.black,16,8)
 applied(a,g,'Chest')
 if s==1:return
 g=a.group('Braid • parted rays')
 for k0,amt in enumerate((.0111,.0202)):
  def at(u):
   s=u/.07
   z=.785-amt*(1.-s*s)-.004*k0
   return anchor(u,z)+Y*.0016
  us=np.linspace(-.0695,.0695,60)
  g.rope([at(u) for u in us],.00176 if k0 else .00212,a.strap,10)
  g.rope([at(u)+Y*.00165 for u in us],.00082,a.band if k0 else a.gold,7)
  if k0:
   for u in np.linspace(-.054,.054,13):
    g.oval(at(u)+Y*.0016,.00153,a.gold,12,6)
 with g.xf(anchor(0,.7668)+Y*.0037,r=(-pi*.5,0,0),s=H):
  g.cyl((0,0,.001),.0124,.0059,a.strap,35)
  g.band((0,0,.0037),.0104,.0128,.0018,a.gold,42)
  wheel(g,(0,0,.0043),.0114,.00124,a.gold,a.silver,9,False)
  g.oval((0,0,.0061),(.0031,.0031,.00196),a.gem,16,9)
 applied(a,g,'Chest')
