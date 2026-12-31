"""Permanent features are defined in the rest pose. Each follows skin and expressions."""
from lib.finish import *
def etched(a,g,p,diff,rough,bump,soft,warm,frac):
 eye=a.j0('eye.R')
 x,y,z=g.xyz(g.vec('MULTIPLY',g.vec('SUBTRACT',p,(0.,eye.y,eye.z)),(1000.,)*3))
 # A pale healed line over the right brow. Taper after the orbit, spare the cornea.
 abs0=lambda v:g.val('ABSOLUTE',v)
 on=g.map(y,7.,-6.4,0.,1.)
 center=g.add(x,36.3,g.mul(z,-.191),g.madd(warm,1.186,-.593),
              g.madd(soft,2.4,-1.2),g.mul(.44,g.val('SINE',g.mul(z,.259))))
 w=g.mul(on,g.map(z,-33.,-22.,0.,1.),g.map(z,45.,36.,0.,1.),g.map(abs0(z),4.1,8.1,0.,1.))
 d=abs0(center)
 ink=g.mul(w,g.map(d,2.67,.44,0.,1.),g.map(frac,.277,.721,.642,.995))
 edge=g.mul(w,g.map(abs0(g.add(d,-.863)),.583,.162,0.,1.))
 thread=g.mul(w,g.map(abs0(g.add(center,-.366)),.926,.131,0.,1.))
 diff=g.tint(diff,g.mix((1.,1.,1.),(.692,.333,.264),ink))
 diff=g.tint(diff,g.mix((1.,1.,1.),(1.181,1.428,1.39),thread))
 bump=g.bump(g.add(g.mul(ink,-.456),g.mul(edge,.31)),.000741,.66,bump)
 rough=g.add(rough,g.mul(ink,-.123))
 # Darker angular temples and jaw. Preserve the colour in the lips.
 square=g.mul(g.map(z,-46.,-97.,0.,1.),on,g.map(abs0(x),90.,40.,0.,1.),g.map(abs0(g.add(z,72.)),8.,16.,0.,1.))
 shadow=g.mul(square,g.map(frac,.416,.737,.181,.453))
 diff=g.tint(diff,g.mix((1.,1.,1.),(.315,.424,.511),shadow))
 diff=g.tint(diff,g.mix((1.,1.,1.),(.616,.824,.889),g.mul(on,g.map(abs0(g.add(z,72.)),16.,5.,0.,1.),g.map(abs0(x),28.,9.,0.,.627))))
 return diff,rough,bump

