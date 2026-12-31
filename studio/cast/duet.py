"""Paired-grip motion. Each precomputed sample is in actor metres, in this order
centre, blade axis, two radial directions and two elbow planes. A single roll
throughout the hold preserves the angle between both palms. The archive also
includes the editable baked controls in the two principal .blend files.
"""
from pathlib import Path
from functools import lru_cache
from cast.props import *

@lru_cache(None)
def charts(who,take):
 path=Path(__file__).parent/'rehearsal'/(take+'_'+who+'.npy')
 data=np.load(path,allow_pickle=False)
 if data.shape!=(120 if who.endswith('close') else 144,6,3):raise ValueError(str(path))
 return data

def contact(a,close,f,take='balance'):
 who='close' if close else a.name
 if a.edition in (13,20) and 'cradle' in sc().get('Variant','').split('+'):
  take='peach';who='apricot'+who
 # Paired controls for the wider contact volume of a turned-back
 # sleeve. Both elbow planes and the two grips travel with the same
 # centre and axis. No independent wrist offsets after the catch.
 if 'redoubt' in sc().get('Variant','').split('+'):take='redoubt'
 score=charts(who,take)
 p,z,r,l,e,bend=map(V,score[max(0,min(int(f)-1,len(score)-1))])
 q=hold(a,p,z,r,other=-.0561*a.H,forward2=l,pole=e,pole2=bend)
 # Transport the little switch and the grip ribs round the axis with the right hand.
 right=z.cross(r).normalized()
 q['prop']=basis(p,M((right,-r,z)).transposed().to_quaternion())
 return q,z
