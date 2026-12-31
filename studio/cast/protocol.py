"""Council manners. Briefly take the gaze off the speaker when the floor changes."""
from cast.exchange import glance
from cast.motion import *

def accents(a,q,F):
 n=a.name
 host=(1.096,4.424,1.278)
 guest=(-3.159,3.26,1.341)
 off=(.239*sin(.114*F)+.419*pulse(F,179,18),-.58*cos(.085*F-.8))
 x,y,z=q['head']
 if n=='Ysol':
  glance(a,q,guest,step(F,46,86),.712,off)
 elif n=='Thenn':
  listen=step(F,47,82)*step(F,287,263)
  glance(a,q,host,listen,.91,off)
  # A glance towards the member at the south end of the bench as he lifts his hand.
  glance(a,q,(4.408,1.136,1.256),step(F,274,289)*step(F,346,322),.903,(-.49,.317))
 elif n=='Ruen':
  # The eyes lead. The chin dips and the shoulders follow through.
  q['head']=(x-.47*pulse(F,203,16),y,z+8.74*(1-step(F,191,207))-8.56*step(F,208,225))
  glance(a,q,host,step(F,196,192),.956,(.21,off[1]))
  glance(a,q,guest,step(F,213,222),.963,(-.119,.46))
 elif n=='Tisse':
  for si,S in SIDES:
   q['arms'][S]['at']+=V((.00030,-.00059,-.00005))*(.5*si)


def release_ilu(a,q,F):
 # The chair receives the weight of the wrist. The central knuckles travel
 # first. The ring finger and pinkie respond a few frames later.
 away=step(F,345,379)
 glance(a,q,(-3.147,3.251,1.34),step(F,333,327)*step(F,237,252),.663,(.28,.421))
 if 'sighting' in sc().get('Variant','').split('+'):
  # The sky train crossing the southeastern buttresses. Its actual scene keys
  # are 54 m/s in a lane at azimuth 83 degrees, sloping 43 mm per metre.
  dt=(F-373)/24.
  mark=V((633.149,-905.103,74.097))+V((cos(rad(83.)),-sin(rad(83.)),.043))*dt*54.
  x,y,z=q['head']
  q['head']=(x-.983*away,y,z+(10.69-1.16*dt)*step(F,347,373))
  glance(a,q,mark,step(F,342,373),.91,(-.229,.097))
 else:glance(a,q,(122.3,-226.8,15.977),away,.856,(.317,-.492))
 d=q['arms']['R']
 relax=step(F,387,422)
 d['curl']=(
  lerp(.284,.041,step(F,385,413)),
  lerp(.287,.0164,step(F,389,412)),
  lerp(.378,.071,step(F,394,417)),
  lerp(.429,.148,step(F,397,422)),
  lerp(.46,.121,step(F,396,425)))
 d['fan']=tuple(lerp(i,j,relax) for i,j in ((1.37,-.84),(.80,1.813),(.356,2.31),(-2.027,1.789)))
 d['at']=V(d['at'])-Z*(.000361+.000724*relax)
 if 'sighting' in sc().get('Variant','').split('+'):
  d['curl']=(lerp(.242,-.149,step(F,393,421)),)+d['curl'][1:]


 if 'cascade' in sc().get('Variant','').split('+'):
  # Oppose the fingers, letting the base of the thumb open as the tension leaves.
  op=step(F,388,424)
  d['opposition']=(lerp(7.1,15.82,op),lerp(-1.4,-4.84,op))

