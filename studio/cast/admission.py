"""Exchange a look before acknowledging the chamber. 
An invitation on the open palm, then a nod and release."""
from cast.exchange import glance
from cast.flex import release
from cast.motion import *

def ceremony(a,q,f,fit=(.127,.274,1.074)):
 grace='nodding' in sc().get('Variant','').split('+')
 oren=a.name=='Oren'
 sign=-1 if oren else 1
 # The pair first comes into view already mid-conversation. One person
 # breaks eye contact a few beats earlier to check the clear path.
 keep=step(f,46 if oren else 59,25 if oren else 36)
 eye=step(f,35 if oren else 45,28 if oren else 39)
 torso=step(f,56 if oren else 62,24 if oren else 35)
 x,y,z=q['chest']
 q['chest']=x,y,lerp(z,sign*((24.31 if oren else 22.01) if grace else (21.21 if oren else 18.47))+.86*cos(.314*f),torso)
 x,y,z=q['head']
 pitch=8.06 if oren else -5.88
 q['head']=(lerp(x,pitch+1.44*pulse(f,25,8),keep),
     lerp(y,sign*1.61,keep),
     lerp(z,sign*((46.58 if oren else 46.04) if grace else (52.16 if oren else 51.82))+.41*sin(.177*f),keep))
 if oren:
  target=(.338,-8.358,1.646)
 else:
  target=(-.324,-8.357+.293*step(f,28,42),1.763-.039*pulse(f,40,7))
 glance(a,q,target,eye,.52 if grace else .45)
 if oren:
  # Give the other person the space to cross. Hold a very slight curve
  # from the middle phalanx through the heel of the hand.
  phi=step(f,16,29)*step(f,66,41)
  for s,S in SIDES:
   hand=q['arms'][S]
   hand['fan']=(9.,-3.11,-14.,-21.)
   hand['at']=V(hand['at'])
   if s<0:
    hand['at'].x-=.031*phi
    hand['at'].y-=.024*phi
   else:
    hand['at'].y-=.043*torso
  release(a,q,.951,17.316)
 else:
  # A pair of loosely cupped hands move together with the sash,
  # rotating less than the shoulders, on the inside of the sleeves.
  relax=step(f,67,116)
  alpha=6.06*torso+2.87*sin(.158*f)*step(f,42,81)
  body=qq(Z,alpha)
  for sj,S in SIDES:
   left=S=='L'
   hand=q['arms'][S]
   r=V((.105,-.322,1.073)) if left else V((-fit[0],-fit[1],fit[2]))
   hand.update(at=r,
    pole=(sj*.839,.391,-.625),
    thumb=V((-.244,-.346,.937) if left else (.104,-.424,.916)),
    fingers=V((-.855,.118,-.471) if left else (.967,-.068,-.274)),
    curl=(.335,.222,.261,.296,.319) if left else (.374,.253,.278,.321,.374),
    fan=(11.5,-5.31,-19.573,-29.8))
  release(a,dict(arms=q['arms'],pelvis=V((0,0,0))),.95,19.)
  for hand in q['arms'].values():
   hand['at']=q['pelvis']+body@hand['at']+Z*(.007*sin(.121*f)-.043*relax)
   for k in ('thumb','fingers'):hand[k]=body@V(hand[k])
 q['express']['part']+=.061*pulse(f,18,7)+.033*pulse(f,24,5) if oren else .047*pulse(f,60,21)
 q['express']['smile']+=.133*pulse(f,31 if oren else 41,17)

