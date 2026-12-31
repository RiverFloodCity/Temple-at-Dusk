"""Ballistic follow through for empty hands.
Applied after the elbow solution, before the final wrist and finger keys."""
from cast.rig import *

def release(a,q,scale=.67,stop=21.,sides=('L','R'),envelope=1.):
 a.solve(**{k:q[k] for k in ('arms','pelvis','chest','hip') if k in q})
 for S in sides:
  spec=q['arms'][S]
  if spec.get('grip') or 'fingers' not in spec:continue
  line=(a.anchors[S]-a.anchors['Elbow.'+S]).normalized()
  prefer=V(spec['fingers']).normalized()
  # Let the wrist break, then ease the angular speed of the palm.
  amount=math.degrees(line.angle(prefer))
  if amount>stop:
   excursion=amount-stop
   swing=excursion-9.6*(1.-math.exp(-excursion/9.6))
   influence=scale*envelope*swing/amount
   spec['fingers']=prefer.slerp(line,influence)
 return q
