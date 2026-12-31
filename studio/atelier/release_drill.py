"""Leave one blue practice blade up at the cut. Blade geometry and four
linked emitters retract together along the local axis of each hilt.
The other five contactors have different timings, just as at the start.
"""
from lib.craft import key
from cast.props import power
from types import SimpleNamespace

# The more distant remotes peel off on one side first. Let the near pair
# linger, clearing the pupil's activity before they drift up to the valance.
# Frames extend beyond the edit. This keeps the last ascent moving under
# the shutter instead of stopping on the frame boundary.
ASCENT=[(109,163,-.32,-.02,6.19),(103,160,.29,.19,5.57),
 (91,141,-.41,-.09,6.10),(90,136,.308,.21,6.16),
 (93,142,.074,-.04,6.15),(104,151,.42,.30,5.84)]

# First row make their last turn earlier than the back row. Let the green
# blade settle before the pupil at the window, then the teal one in back.
TIMES={'Milo':(103,115),'Rani':(109,120),'Pell':(120,131),'Nima':(125,135),'Tero':(128,139)}
def ease(t):
 u=max(0.,min(1.,t))
 return u*u*u*(10.+u*(-15.+6.*u))
def dismiss(s,recover=False):
 first=s.frame_current
 assert s.frame_end==144
 s.frame_set(144)
 lamps=[o for o in s.objects if o.type=='LIGHT' and o.name.startswith('Spill • ')]
 for name,(f0,f1) in TIMES.items():
  emitter=s.objects[name+' • Teaching blade • luminous plasma']
  lights=sorted([o for o in lamps if o.name.split('.')[0]=='Spill • '+name],key=lambda o:o.location.z)
  assert len(lights)==4 and all(abs(o.data.energy-2.68)<.0001 for o in lights)
  assert abs(emitter.scale.z-1.)<.0001
  length=max(v.co.z for v in emitter.data.vertices)-.003
  fan=[(l,l.location.z) for l in lights]
  assert all(abs(z-emitter.location.z-length*(j+.52)/4.)<1e-5 for j,(_,z) in enumerate(fan))
  a=SimpleNamespace(emitter=emitter,glint=fan,sabrelen=length)
  for f in range(f0,f1+1):
   t=(f-f0)/(f1-f0)
   level=(1.-t)**2*(1.+2.*t)
   power(a,f,level)
  power(a,144,0.)
 if recover:
  floats=sorted([o for o in s.objects if o.name.startswith('Practice float • aperture and gimbals')],key=lambda x:x.name)
  assert len(floats)==6
  for j,o in enumerate(floats):
   assert not o.parent and not o.delta_location.length
   a,b,drift,arc,ht=ASCENT[j]
   for f in range(a,b+1):
    e=ease((f-a)/(b-a))
    key(o,'delta_location',f,(drift*e,arc*e,ht*e))
 s.frame_set(first)


