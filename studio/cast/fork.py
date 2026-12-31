"""S06. The student exchanges a nod, then catches the other master's eye.
Angles relative to the ordinary walking cycle, in degrees. Positions and
accents are authored for the brief encounter at the west fork, at 24 fps.
"""
from cast.motion import cue,pulse,patch,step

def parting(a,q,f):
 def pose(p,y,z=0.):
  x,r,w=q['head']
  q['head']=x+p,r+z,w+y
 def hold(start,end,knots):
  weight=step(f,*start)*step(f,*end)
  q['gaze']=patch(q['gaze'],cue(f,knots),weight)
 exp=q['express']
 if a.edition==15:
  # Lean in to the first point; open the angle to make way for the
  # student crossing behind. Keep the eyes off the travel direction
  # until she has gone. The blink occurs on the break, not at contact.
  at=step(f,4,20)*step(f,43,27)
  bye=step(f,79,96)*step(f,131,108)
  yaw=cue(f,[(1,0.),(20,11.58),(28,10.86),(39,1.93),(44,0.),(54,4.8),(69,0.),
             (77,0.),(88,11.84),(96,18.43),(101,18.02),(112,20.88),(130,.0)])
  pose(4.11*bye-.81*pulse(f,110,6.5),yaw,-.651*at+.533*bye)
  hold((84,93),(118,110),[(87,(1.44,19.2)),(94,(1.8,21.5)),(98,(2.07,18.4)),
                           (103,(2.53,19.7)),(107,(1.14,19.6)),(112,(-2.28,20.5))])
  exp['brow']+=.167*pulse(f,97,14.)
  exp['lip']+=.15*step(f,85,99)*step(f,122,109)
  exp['smile']+=.233*step(f,95,108)*step(f,136,111)
 elif a.edition==4:
  # The student's first answer is to the ivory sleeve. Change gaze
  # under the nod and recover on her own teacher, just for a few frames.
  # Stop following before the path turns away around the base.
  nod=pulse(f,94.,10.)
  pan=cue(f,[(1,0.),(63,0.),(79,-11.69),(84,-11.72),(90,-14.74),
             (95,-12.93),(99,-11.84),(105,-13.52),(118,-5.22),(132,0.)])
  pose(-1.42*nod,pan,-.61*step(f,69,83)*step(f,110,99))
  hold((72,80),(107,102),[(75,(-3.1,-21.4)),(82,(-3.18,-18.4)),
   (86,(-3.44,-19.02)),(90,(-11.21,-19.71)),(92,(-12.6,-17.16)),
   (95,(-12.64,2.08)),(98,(-12.16,.93)),(100,(-9.7,-3.64)),(102,(-6.32,-14.3))])
  # A quiet smile starts in the eyes, the nearer cheek follows.
  believe=step(f,70,86)*step(f,122,105)
  smile=step(f,89,100)*step(f,124,107)
  exp['smile']+=.213*smile
  exp['squint']+=.093*believe
  exp['brow']+=.176*pulse(f,73,14.)+.068*pulse(f,99,10.)
  exp['part']+=.144*pulse(f,70,7.)-.096*believe
  exp['lip']+=.338*step(f,74,86)*step(f,117,104)
  exp['answer']=.76*believe+.15*smile


def clasp(q,f):
 # The forearm is on its way back toward the sternum before the palm
 # comes up. Ease the thumb onto an arc clear of the white face marking.
 from cast.rig import V
 g=q['arms']['R']
 near=step(f,72,89)*step(f,113,100)
 upper=step(f,74,85)*step(f,111,98)
 t=step(f,83,100)
 g['at']=V(g['at'])+V((-.054,.063,.006))*near
 g['pole']=V(g['pole'])+V((-.035,.09,.073))*upper
 g['fingers']=V(g['fingers']).normalized().slerp(V((.846,.371,.379)).normalized(),.448*upper)
 g['fan']=patch([1.48,.21,-1.64,-5.46],(10.94,-3.61,-12.5,-24.35),upper)
 g['opposition']=(7.34*upper,15.3*upper)
 g['curl']=patch(g['curl'],(.078,.132-.02*t,.159,.22,.272+.025*t),upper)
 # Give the student a small leading glance, enough to keep the near eye
 # clear of the bridge of her nose at the end of the nod.
 show=step(f,90,97)*step(f,109,101)
 x,r,z=q['head'];p,h=q['gaze']
 q['head']=x,r,z+6.084*show
 q['gaze']=p-.143*show,h-6.31*show

