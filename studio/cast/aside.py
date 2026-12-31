"""A stop between opposing pedestrian flows. Clock 1–168, then continuous to 264."""
from cast.motion import *

def outside(a,q,f):
 # Her right hand drifts down a row of braid. He curls the fingers of
 # his left as the pressure of the other hand changes. Keep wrists unbroken.
 V0=a.name=='Vela';s='R' if V0 else 'L'
 close=step(f,37,81)*step(f,157,116)
 warning=pulse(f,131 if V0 else 121,17)
 turn=step(f,141 if V0 else 148,173 if V0 else 185)
 release=step(f,169 if V0 else 177,191 if V0 else 198)
 b=sin(.071*f+(1 if V0 else -1))
 if V0:
  at=(-.205+.018*close-.025*turn,-.239-.008*b-.032*turn-.006*warning,1.043-.019*close+.021*warning+.011*turn)
  pose=dict(at=at,pole=(-.851,.541,-.46),fingers=(.564-.078*turn,-.261-.092*turn,-.741-.057*warning),thumb=(.88,.119,.692),
            curl=(.241,.096+.078*warning,.191+.119*warning,.261+.148*warning,.317+.173*warning),spread=1.16)
 else:
  at=(.332+.016*b+.028*close-.031*turn,-.192+.013*close+.013*warning-.046*turn,1.012-.017*close+.02*warning+.083*turn)
  pose=dict(at=at,pole=(.736,.63,-.312),fingers=(.095-.365*turn,-.567-.251*turn,-.872+.231*turn),thumb=(.185-.51*turn,-.932+.519*turn,.253+.529*turn),
            curl=(.414,.266+.136*close,.412+.128*warning,.457+.128*warning,.483+.163*warning),spread=.81)
 if 'lastlook' in sc().get('Variant','').split('+'):
  if V0:
   pose['fingers']=V(pose['fingers'])+V((.108,-.051,.11))
   pose['curl']=(.277,.179+.057*warning,.284+.116*warning,.352+.101*warning,.436+.096*warning)
   pose['at']=V(at)+V((.006,-.006,.004))
  else:
   # One forearm falls to his side as the other curls back inside the stole.
   pose['at']=V(at)+V((-.006,.024,-.016))*step(f,138,172)
   pose['fingers']=V(pose['fingers'])+V((.092,.152,-.119))*turn
 enter=step(f,-43 if V0 else -31,-11 if V0 else -4)
 q[s]=patch(q[s],pose,enter*(1.-release))

def exit_pose(a,q,f):
 # The sentry first sounds off to camera right at 108. Eyes move before
 # the turn and one goodbye glance crosses the other.
 visitor=a.name=='Vela'
 si=1. if visitor else -1.
 X,Y,Z=q['head'];n,r,p=q['chest']
 if visitor:
  depart=step(f,141,176)
  lead=step(f,119,125)*step(f,137,130)
  # She looks past his shoulder, finds him again, then she leaves first.
  eyeline=cue(f,[(111,11.),(117,12.),(125,19.),(132,17.),(137,10.),(140,8.),(146,-15.),(158,-11.),(183,-8.)])
  y=cue(f,[(115,45.),(132,50.616),(140,46.),(147,37.),(158,-14.),(170,-45.1),(179,-38.),(188,-26.)])
  pitch=cue(f,[(116,-8.1),(130,-2.14),(140,-6.),(153,8.13),(166,3.7),(181,2.61)])
  wait=step(f,115,123)
  roll=-1.154-1.3*lead+2.361*depart
  z=cue(f,[(116,10.),(139,7.71),(156,-4.26),(170,-16.37),(187,-10.)])
  sm=.162*pulse(f,139,10)
  surprise=.113*pulse(f,126,9)
 else:
  depart=step(f,149,185)
  lead=pulse(f,126,14)
  eyeline=cue(f,[(109,-13.),(113,16.7),(124,19.),(129,11.),(133,-18.6),(143,-14.),(149,15.),(161,18.),(179,13.),(190,6.)])
  y=cue(f,[(112,-49.),(117,-40.248),(128,12.36),(132,6.2),(143,-44.98),(148,-39.76),(157,-8.44),(174,47.3),(184,43.),(196,28.)])
  pitch=cue(f,[(110,6.),(126,1.3),(131,3.3),(143,8.163),(152,4.4),(176,1.22),(188,2.)])
  wait=step(f,108,113)
  roll=1.316+1.61*lead-3.61*depart
  z=cue(f,[(111,-11.),(131,-2.),(145,-7.1),(158,4.12),(177,17.1),(195,8.33)])
  sm=.183*pulse(f,144,12)
  surprise=.211*pulse(f,118,9)
 amendment='lastlook' in sc().get('Variant','').split('+')
 if amendment:
  if visitor:
   y=cue(f,[(115,45.),(128,53.2),(140,47.6),(147,43.96),(154,12.),(164,-36.),(173,-45.1),(182,-34.),(190,-23.)])
   eyeline=cue(f,[(111,12.),(117,13.),(125,17.),(134,12.),(144,12.),(148,-15.),(158,-11.),(183,-8.)])
   pitch=cue(f,[(116,-8.1),(130,-2.14),(140,-6.4),(146,-4.5),(156,7.73),(166,3.2),(181,2.61)])
   z=cue(f,[(116,10.),(142,9.2),(157,-4.26),(172,-16.37),(187,-10.)])
  else:
   eyeline=cue(f,[(109,-13.),(113,15.7),(124,17.),(129,-16.),(139,-14.),(146,-14.),(150,14.),(161,17.),(179,13.),(190,6.)])
   y=cue(f,[(112,-49.),(116,-34.),(124,19.3),(127,17.7),(136,-40.),(139,-49.),(145,-47.36),(149,-39.76),(161,-12.44),(176,42.3),(184,43.),(196,28.)])
   pitch=cue(f,[(110,6.),(124,.75),(131,3.3),(141,6.83),(152,4.4),(176,1.22),(188,2.)])
   z=cue(f,[(111,-11.),(125,.981),(139,-10.379),(146,-9.1),(162,3.12),(177,17.1),(195,8.33)])
 if not visitor and 'silversmith' in sc().get('Variant','').split('+'):
  # A warning to camera right. Hold off-axis before the return saccade.
  pause=step(f,118,123)*step(f,136,129)
  eyeline=cue(f,[(109,-13.),(114,18.),(124,16.4),(127,15.3),(130,-16.),(139,-14.),(146,-14.),(150,14.),(161,17.),(179,13.),(190,6.)])
  y+=6.48*pause
  pitch-=2.86*pause
 end=step(f,176 if visitor else 184,199 if visitor else 205)
 # Bring the released hand along with the rotation of the torso.
 w=(1.-end)
 q['head']=patch(q['head'],(pitch+.39*sin(.086*f),roll,y),w*wait)
 q['gaze']=patch(q['gaze'],(-.47+.24*sin(.28*f),eyeline),w*wait)
 q['chest']=patch(q['chest'],(2.1+.68*depart-.71*lead,-1.58*si*depart,z),w*step(f,114,132))
 q['express']['smile']+=sm*w
 q['express']['brow']+=surprise*w
 if visitor:q['express']['blink']=max(q['express']['blink'],pulse(f,148,2.716))
 if f>=136:
  s='L' if visitor else 'R'
  arm=q['arms'][s]
  avoid=step(f,136 if visitor else 139,162 if visitor else 174)*w
  # Her empty palm turns inwards. His hand lingers slightly longer in the air.
  if visitor:
   half=dict(at=(.311,-.238,.957),pole=(.529,.38,-.61),fingers=(-.025,-.6,-.783),thumb=(.011,-.88,.56),curl=(.329,.22,.315,.366,.397),spread=.966,adduct=1.24)
  else:
   half=dict(at=(-.264,-.303,1.071),pole=(-.767,.682,-.199),fingers=(.34,-.651,-.692),thumb=(.591,-.539,.564),curl=(.399,.239,.331,.399,.416),spread=.918,adduct=1.61)
  q['arms'][s]=patch(arm,half,avoid)
 if amendment:
  from cast.exchange import glance
  # Window contact, the warning and the return around frame 138.
  target=(.397,-.117,1.701) if visitor else (-.398,-.119,1.588)
  engage=step(f,84,97)*step(f,123,116) if visitor else step(f,74,85)*step(f,112,108)
  again=step(f,130 if visitor else 134,137 if visitor else 139)*step(f,148 if visitor else 149,144 if visitor else 145)
  glance(a,q,target,engage+again,.744,(.3*sin(f*.17),.283*sin(f*.29)))
  if not visitor and f>=138:
   # His empty right sleeve falls back before his hand on the far side.
   v=step(f,138,166)*step(f,196,181)
   arm=q['arms']['R']
   arm['at']=V(arm['at'])+V((-.044,.064,-.078))*v
   arm['fingers']=V(arm['fingers'])+V((-.173,.28,-.307))*v
  if visitor and f>=138:
   arm=q['arms']['L']
   arm['at']=V(arm['at'])+V((-.026,-.068,.046))*step(f,138,165)*step(f,192,176)
  w=step(f,157,168)*step(f,182,172)
  ex=dict(smile=.055,brow=.067,squint=.076,part=.038,lip=.014,blink=.0)
  q['express']=patch(q['express'],ex,w)
  if 'parting' in sc().get('Variant','').split('+'):
   # A smaller reply than their first smile. She keeps her eyes open
   # through the look. A single blink carries her into the turn.
   ex=q['express']
   answer=pulse(f,144 if visitor else 141,9.7)
   ex['smile']+=answer*(.111 if visitor else .075)
   ex['part']+=.0176*pulse(f,124 if visitor else 117,11)
   ex['lip']+=.186*pulse(f,142 if visitor else 139,8)
   ex['brow']+=.112*pulse(f,137 if visitor else 134,9.1)
   if visitor:ex['blink']=max(ex['blink'],pulse(f,148,2.67))
   else:ex['squint']+=.055*pulse(f,140,15)
 return q

