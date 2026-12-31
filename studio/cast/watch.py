"""A pause on the flight line. The two officers are standing, while
their escorts walk past. Rejoin a settled arm independently of a signal.
Each side carries different, rigid equipment.
"""
from cast.exchange import *

def settle(a,hand,s,f,yaw,down,lean,mark):
 captain=a.edition==27
 # Rest in a body frame that follows the belt part of the way through
 # the turn. Don't raise the near hand simply because the head dips.
 q=qq(Z,yaw*(.201 if captain else .229))
 side=1 if s>0 else -1
 if captain:
  # The pouch on his left is behind the natural line of the wrist.
  x=.273 if side>0 else .286
  y=(-.093 if side>0 else -.133)-.013*down
  z=.941+.0041*side+.012*lean
  # The inner edges of the twin holsters constrain this small return.
  bow=(.0147 if side>0 else .0069)*step(f,93.,134.)
  x+=bow
  y-=.033*step(f,97.,137.)*step(f,189.,157.)
 else:
  # A high receiver on the right, segmented belt on the left.
  x=.288 if side>0 else .312
  y=(-.112 if side>0 else -.087)-.029*lean
  z=(.953 if side>0 else .949)+.013*lean
 if 'orderly' in sc().get('Variant','').split('+'):
  if captain:
   x+=.0093+.0028*down
   y-=.0069
  elif side<0:
   x+=.031+.029*lean
   y+=.025+.035*lean
   z+=.014-.008*lean
  else:
   x+=.026-.009*lean
   y-=.0098
 # A small independent settling arc at the elbow. Keep the signal
 # and the rotation of the thumb. Only free fingers follow the bracer.
 rest=1.-mark
 hand['at']=V(hand['at']).lerp(q@V((x*s,y,z)),rest)
 hand['lift']=V(hand.get('lift',(0,0,0))).lerp(q@V((s*.001,.0037,-.0078-.0024*down)),rest)
 hand['pole']=V(hand['pole']).lerp(q@V((.06*s,.617,-.71)),rest)
 hand['around']=.71*rest+.426*mark
 if 'latch' in sc().get('Variant','').split('+') and not captain and s<0:
  # The receiver block projects under the right bracer as the chest
  # turns. Let the elbow breathe over it, without lifting the wrist.
  hand['around']-=.138+.067*lean
  hand['at']+=q@V((-.00296,-.0015,-.0024))
  if 'receiver' in sc().get('Variant','').split('+'):
   # A small detour around the rigid dispatch case at the crest
   # of the responding turn, before his wrist begins to untwist.
   arc=step(yaw,45.7,76.)
   hand['at']+=q@V((-.0117*arc,-.00382*arc,.00231*arc))
 if 'feldspar' in sc().get('Variant','').split('+'):
  # The shell rotates with the humerus. The two ends of a hand-tuned
  # arc leave room for the forward rim of the chest plate at adduction.
  bias=(.0112+.00491*down if captain else .0081+.0042*down) if s>0 else (.0046 if not captain else .0053)
  hand['lift']+=qq(Z,yaw*.394)@V((s*bias*rest,.0,-.0014))
  hand['around']-=rest*(.057 if s>0 else .019)
 hand['stillness']=.19 if captain else .073
 hand['blade_relax']=rest
 hand['fingers']=V(hand['fingers']).lerp(q@V((.026*s,-.154-.058*side,-1.)),rest)
 hand['thumb']=V(hand['thumb']).lerp(q@V((-.266*s,-.967,.16)),rest)
 hand['curl']=tuple(lerp(v,w+.017*lean,rest*.48) for v,w in zip(hand['curl'],(.126,.166,.218,.291,.323)))
 hand['fan']=tuple(lerp(v,w,rest*.718) for v,w in zip(hand['fan'],(7.04,-.57,-6.63,-12.72)))

def recognition(a,q,f):
 # A short glance out of the corner of the eye, a held look and a blink
 # toward the foot of the bridge. The mouth is late to rise and to settle.
 hold=step(f,120.,140.)*step(f,180.8,159.4)
 face=step(f,130.,147.)*step(f,171.9,158.8)
 x,y,z=q['chest']
 q['head']=(-1.746+6.71*pulse(f,164.7,8.44),.73-5.16*hold,
       -36.7*hold-25.1*step(f,134,158.8)*step(f,178.,159.4)+18.21*step(f,166.,187.8))
 q['gaze']=(.39,.13)
 # A gaze first, followed by a progressively larger turn. Avoid the two
 # targets pulling simultaneously against one another as she walks past.
 tip='parallax' in sc().get('Variant','').split('+')
 if tip:
  ph=step(f,132.,146.)*step(f,163.,151.)
  mark=(3.729+.053*ph,1.564+.059*ph,1.728-.014*step(f,153.,162.))
  if 'highseal' in sc().get('Variant','').split('+'):
   mark=(mark[0],mark[1],mark[2]+.01563)
  # During the last three steps the distance to the visor drops below
  # 1.4 m. Keep a small turn in reserve, then let the eyes break away.
  h,r,pan=q['head']
  q['head']=(h-2.903*hold,r,pan-7.94*step(f,149.1,159.)*step(f,169.,159.))
 else:mark=(3.73,1.611,1.656)
 glance(a,q,mark,step(f,124.1,128.6)*step(f,167.2,159.7),.57)
 glance(a,q,(9.827,-14.779,1.836),step(f,163.4,168.7),.664)
 reply=step(f,138,156.8)*step(f,203.,175.6)
 q['express']=facecue(f,[32,109,164],.11+.621*reply,.039+.283*pulse(f,144.,14),
       .104+.165*face+.058*reply,.019+.062*pulse(f,148,9.4),.066*step(f,165,181.))
 q['express']['answer']=step(f,134.,149.)*step(f,199.,166.)


def answer(a,head,verts):
 from cast.consonants import shape
 e=a.j0('eye.L')
 x,y,z=((verts-np.asarray((0.,e.y,e.z)))*1.e3).T
 mouth=500*(a.j1('oris05').z+a.j1('oris01').z-2*e.z)
 # Fractional shift toward the listening side. Carry the cheek up and
 # back rather than sliding just the corner over the underlying teeth.
 side=np.tanh(.121*x)
 pad=.87+.26*side
 high=np.exp(-((abs(x)-34.)/16.)**2-((z+24.)/14.)**2-((y+6.)/17.)**2)
 edge=np.exp(-((abs(x)-19.)/11.)**2-((z-mouth-1.1)/8.)**2-((y+21.)/19.)**2)
 delta=np.column_stack((side*(.32*high+1.24*edge),-.84*high+.67*edge,1.61*high+1.57*edge))
 shape(a,head,'answer',verts+delta*pad[:,None]*.001)

