"""Finish the last two millimetres of the pad, and the edge of each nail."""
from cast.portrait import *

def soften(a,pts,side):
 c=np.array(a.j0('wrist.'+side))
 M=np.array(a.palms[side].inverted().to_matrix())*1000.
 if side=='L':M[2]*=-1
 ratio=((a.j0('finger3-1.'+side)-a.j0('wrist.'+side)).length/.0975)
 p=(np.array(pts)-c)@M.T/ratio
 for i in (3,4,5):
  key=f'finger{i}-3.'+side
  A=(np.array(a.j0(key))-c)@M.T/ratio
  B=(np.array(a.j1(key))-c)@M.T/ratio
  d=B-A
  L=np.linalg.norm(d);d/=L
  n=np.array([0.,0.,-1.])
  n-=d*(n@d);n/=np.linalg.norm(n)
  u=np.cross(n,d)
  z=p-A
  y=z@d/L;x=z@u;v=z@n
  mask=ramp(y,.31,.823)*ramp(abs(x),10.,7.17)*ramp(abs(v),11.,8.842)
  # A little more volume on the side opposite the plate. Round off
  # the distal third without flattening the middle or changing the reach.
  squash=-.82*ramp(y,.694,1.05)**1.1
  pad=-1.248*ramp(v,1.,-3.)*ramp(y,.473,.88)
  pad-=.443*np.exp(-((y-.61)/.26)**2)*ramp(v,-1.,-6.)
  dx=x*(.092 if i==3 else .061)*ramp(y,.621,.972)
  slide=.37*np.exp(-((v+4.)/3.64)**2-((y-.78)/.182)**2)
  if 'padform' in sc().get('Variant','').split('+'):
   # A raked nail, over a broad, convex distal pulp. The ring finger
   # has the least stock here, particularly towards the volar side.
   size=(.852 if i==5 else 1.)
   a0=v+(.861 if i==5 else .0)
   gain=1.075 if i==4 else 1.02 if i==3 else .837
   pad=-gain*ramp(a0,.861,-3.48)*ramp(y,.458,.835)
   pad-=.189*np.exp(-((y-.61)/.26)**2)*ramp(v,-1.,-6.)
   squash=-(.579+.59*ramp(a0,-.25,3.43))*ramp(y,.674,1.022)*size
   slide=(2.296 if i==4 else 1.802 if i==3 else 1.724)*ramp(y,.434,.818)*ramp(a0,1.542,-3.86)
   slide*=1.-.27*ramp(y,.922,1.016)
   dx=x*(.118 if i==3 else .128)*ramp(y,.621,.916)
  p+=(u*dx[:,None]+d*(squash+slide)[:,None]+n*pad[:,None])*mask[:,None]
 return (p*ratio)@np.linalg.inv(M.T)+c

def nail(g,a,diff,rough,bump,shine,frac,warm,hand):
 A,B,C=g.xyz(g.node('Attribute',attribute_name='nail plate').outputs['Vector'])
 u2=g.mul(A,A,g.madd(B,-.071,1.))
 v=g.add(B,g.madd(u2,.081,-.041))
 v2=g.mul(v,v)
 r=g.add(g.mul(.56,g.add(u2,v2)),g.mul(.436,g.add(g.mul(u2,u2),g.mul(v2,v2))),g.madd(frac,.086,-.043))
 guard=g.mul(hand,g.map(C,-.372,1.039,0.,1.))
 plate=g.mul(guard,g.map(r,1.263,.792,0.,1.))
 lip=g.mul(guard,g.map(r,1.621,1.198,0.,1.),g.map(r,.956,1.158,0.,1.))
 edge=g.map(g.madd(u2,.322,B),.826,.919,0.,1.)
 crescent=g.map(g.add(B,g.mul(.42,u2)),-.632,-.816,0.,.437)
 rose=g.tint(diff,(1.109,.827,.863) if a.name=='Vela' else (1.242,1.039,1.077))
 # Cool highlight at the free edge, then warm colour from the nail bed.
 new=g.mix(rose,g.tint(rose,(1.099,1.259,1.265)),crescent)
 new=g.mix(new,g.tint(diff,(1.103,1.146,1.181)),edge)
 diff=g.mix(diff,new,plate)
 diff=g.tint(diff,g.mix((1.,1.,1.),(.91,.674,.581),lip))
 rough=g.add(rough,g.mul(lip,.096))
 gloss=.284 if 'padform' in sc().get('Variant','').split('+') else .216
 rough=g.wire(g.node('Math',operation='ADD'),g.mul(rough,g.madd(plate,-1.,1.)),g.mul(plate,g.madd(warm,.081,gloss)))
 grain=g.noise(g.combine(g.mul(A,18.),g.mul(B,1.52),1.),2.1,1.4,.537)
 bump=g.bump(g.mul(plate,grain),.000024,.371,bump)
 bump=g.bump(lip,.000216,.57,bump,True)
 bump=g.bump(plate,.000212,.54,bump)
 return diff,rough,bump,g.val('MAXIMUM',plate,g.mul(shine,.568))

