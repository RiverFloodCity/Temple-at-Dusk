"""Let the top band of the tunic sit closer to the neck. The pin stays rigid."""
import numpy as np
def ease(p,fasten=False):
 x,y,z=p.T
 q=np.clip((-211.-z)/(-211.+159.),0.,1.)
 v=q*q*(3.-2.*q)
 extra=np.c_[-.198*x,-.139*(y-93.)-2.126,np.full(len(p),-4.12)]
 if fasten:extra[:]=[0.,7.01,-4.12]
 return extra*v[:,None]
def line(s,actor):
 from .hinge import key,xyz
 ref=actor.data.bones['Gaze.L'].head_local.copy();ref.x=0
 for bit in ('tunic','flat felled seams','pintuck','neck pin'):
  o=s.objects.get('Issa • Reed • '+bit)
  if not o:continue
  p=(xyz(o.data.vertices)-np.array(ref))*1.e3
  assert p[:,2].max()<-118 and p[:,2].max()>-205.
  assert np.max(np.abs(np.asarray(o.matrix_basis)-np.eye(4)))<.00001
  key(o,'Neckline   /   ease',ease(p,bit=='neck pin'))

