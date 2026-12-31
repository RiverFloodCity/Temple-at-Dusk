"""A pair of private performances between crossings, 120 + 168 + 96 frames."""
from cast.motion import *
from cast.costume import fabric
from lib.ornament import *
NAMES=('Vela','Eran')
def duet(co,lod=0):
 a=Actor('Vela',co,(-.453,0.,0.),17.6,suit='envoy',lod=lod)
 b=Actor('Eran',co,(.463,.039,0.),-14.8,suit='rest',lod=lod)
 from cast.attire import stole,neck
 if a.edition!=35:neck(a)
 if b.edition!=3:stole(b)
 return [a,b]
def palm(a,s,f,alt=0):
 si=1 if s=='L' else -1
 release=step(f,23,59) if si==1 else step(f,14,47)
 r=step(f,45,69)*step(f,143,105)
 # Leading knuckles meet without gripping the other hand.
 if s=='L':
  wrist=(-.097,-.208+.006*r,1.039+.013*r)
  fingers=(.597+.072*r,-.171,-.815)
  thumb=(.568,-.877,.412)
  curls=(.411,.022,.113+.028*r,.155+.02*r,.183+.029*r)
  pole=(.331,.849,-.34)
 else:
  wrist=(.106,-.199-.008*r,1.073-.009*r)
  fingers=(-.546-.086*r,-.161,-.811)
  thumb=(-.641,-.862,.372)
  curls=(.376,.035,.108+.038*r,.166+.023*r,.193+.033*r)
  pole=(-.41,.952,-.327)
 # Relaxed curve measured against the opposing, subdivided hand. Units m.
 pad=.02784-.01769*r-.00098*sin(pi*r)
 if 'linework' in sc().get('Variant','').split('+'):
  # A common breath at the point of contact, but independent reactions
  # in the thumb and outer fingers. Keep the index chain unbroken.
  w=step(f,26,43)*step(f,131,122)
  inhale=step(f,43,68)*step(f,109,79)
  alert=pulse(f,113,12.)
  off=(.00278*sin((f-32)*.093),-.00235*inhale+.0016*cos((f-33)*.074),.00372*inhale+.00159*sin((f-37)*.116)-.0021*alert)
  wrist=V(wrist)+w*V(off)
  x=f-(0. if si==1 else 4.373)
  release=pulse(x,60.,14.)
  k=step(x,49,71)*step(x,125,113)
  t0=pulse(x,114.,8.)
  add=(.047*release-.039*k+.083*t0,0.,.031*k-.022*release+.032*t0,.073*k-.026*pulse(x,65.,11.)+.041*t0,.093*k+.057*pulse(x,54.,14.)+.06*t0)
  curls=tuple(v+q*w for v,q in zip(curls,add))
 p=a.local(V(wrist)+X*(si*pad*(.587 if si==1 else .413)))
 rq=qq(Z,-a.yaw)
 return dict(at=p,pole=pole,fingers=rq@V(fingers),thumb=rq@V(thumb),curl=curls,spread=1.46,adduct=16.3+2.4*r)
def outside_hand(a,q,weight,b=0,warning=0):
 # Thumb on the lower sash for the visitor and a hand half curled under the free sleeve of the knight
 if a.name=='Vela':
  S='R';goal=dict(at=(-.182+.011*warning,-.254-.009*b-.019*warning,1.023+.003*b+.018*warning),pole=(-.58,.852,-.78),fingers=(.871,-.108,.029-.29*warning),thumb=(.116,.332,.927),curl=(.33,.141,.28,.31,.378),spread=1.)
 else:
  S='L';goal=dict(at=(.3687+.007*b,-.118+.039*warning,.982+.013*b+.009*warning),pole=(.558,.849,-.11),fingers=(.181,-.561,-.891),thumb=(.187,-.946,.164),curl=(.36,.244,.294,.413,.46),spread=1.06)
 q[S]=patch(q[S],goal,weight)

def eye_contact(a,q,si,f):
 # Resolve optical axis to the other actor, then offset for two short saccades at the footstep.
 r=qq(Z,a.yaw)@euler(q['hip'])@euler(q['chest'])@euler(q['head'])
 t=V((si*.822,.061*si,.121*si)) if f>66 else V((si*.412,-.119,-.671))
 u=r.inverted()@t
 pitch=-math.degrees(atan2(u.z,hypot(u.x,u.y)))
 yaw=math.degrees(atan2(u.x,-u.y))
 pitch=min(14.,max(-14.,pitch));yaw=min(16.4,max(-16.4,yaw*.872))
 if f<=66:w=step(f,13,23)*step(f,65,54)
 elif si>0:w=step(f,76,94)*step(f,126,118)+step(f,132,137)*step(f,147,142)
 else:w=step(f,67,78)*step(f,116,111)+step(f,131,139)*step(f,151,144)
 q['gaze']=patch(q['gaze'],(pitch+.26*sin(.41*f),yaw+.35*cos(.232*f)),w)
def waited(a,alt=0):
 si=1 if a.name=='Vela' else -1;S='L' if si>0 else 'R'
 q0=Steps(a,start=990,speed=1.,phase=0)(1)
 def pose(f):
  t=(f-1)/167
  flowing='lastlook' in sc().get('Variant','').split('+')
  base=Route(a,True)(f-168) if flowing and f>131 else Route(a,False)(120+f) if flowing and f<25 else q0
  q={k:v for k,v in base.items()};arms={k:dict(v) for k,v in base['arms'].items()}
  en=step(f,9 if si==-1 else 16,45 if si==-1 else 42)
  out=step(f,122 if si==-1 else 127,156 if si==-1 else 164)
  bes=en*(1.-out)
  press=step(f,43,74)*step(f,141,101)
  breathing=sin(.071*f+si)
  q['pelvis']=base['pelvis']+V((si*(.0068*press+.00054*breathing),-.005*press,.0022*breathing))*(step(f,0,11)*step(f,168,149) if flowing else 1.)
  q['chest']=(3.04*press+.32*breathing,si*(2.28*en-2.28*out),si*(4.68*bes+6.7*step(f,73,104)*step(f,158,131)))
  # A brief check over the shoulder. Each eye moves ahead of its head.
  if si==1:
   ang=cue(f,[(1,5.7),(18,8.86),(39,9.),(75,16.),(102,42.6),(116,45.),(131,48.),(143,46.),(168,-7.)])
   pitch=cue(f,[(1,8.),(23,13.),(47,19.),(68,11.),(93,-2.),(107,-7.),(139,-5.4),(166,1.)])
   look=cue(f,[(1,2.),(58,6.),(78,11.),(100,6.),(116,7.),(126,-17.),(132,-11.),(137,5.),(141,8.),(147,-14.),(167,-7.)])
   brow=.04+.166*pulse(f,93,26)+.164*pulse(f,128,9)
   smile=.031+.529*step(f,54,98)*step(f,155,115)
   blink=[15,77] if 'parting' in sc().get('Variant','').split('+') else [15,77,141]
  else:
   ang=cue(f,[(1,-3.),(25,-14.),(58,-17.),(80,-35.),(93,-39.),(112,-43.),(125,-17.),(141,-38.),(151,-32.),(168,12.)])
   pitch=cue(f,[(1,7.),(27,10.),(49,12.),(79,5.2),(102,3.69),(121,5.9),(132,2.331),(144,7.),(168,2.35)])
   look=cue(f,[(1,-1.),(54,-6.),(69,-11.),(94,-6.),(111,-5.),(115,13.),(122,11.),(129,-14.),(135,-8.),(145,-6.),(152,13.),(165,6.)])
   brow=.03+.203*pulse(f,87,14)+.21*pulse(f,121,14)
   smile=.026+.478*step(f,48,88)*step(f,144,104)
   blink=[42,110,152]
  intimacy=step(f,73,100)*step(f,141,119) if si==1 else step(f,68,91)*step(f,123,110)+.63*step(f,131,140)*step(f,154,145)
  ang+=si*(.82 if si==1 else 6.31)*intimacy;pitch-=si*(3.41 if si==1 else 1.59)*intimacy
  q['head']=(pitch+.485*breathing,si*(-2.84*press+1.21*breathing),ang+.334*breathing)
  q['gaze']=(.65*breathing,look)
  q['express']=facecue(f,blink,smile,brow,.069+smile*.18,.028+.131*pulse(f,120,8)+.089*pulse(f,76,16),.064*press)
  p0=arms[S];p0['curl']=tuple(p0['curl']);p0['spread']=2.;p0['adduct']=0.
  p1=palm(a,S,f,alt)
  arms[S]=patch(p0,p1,bes)
  p=V(arms[S]['at'])
  p+=qq(Z,-a.yaw)@V((0,-.024*sin(pi*bes),.011*sin(pi*bes)))
  arms[S]['at']=p
  eye_contact(a,q,si,f)
  q['arms']=arms
  if 'aside' in sc().get('Variant','').split('+'):
   from cast.aside import outside,exit_pose
   outside(a,arms,f)
   exit_pose(a,q,f)
  else:outside_hand(a,arms,1,breathing,step(f,119,133)*step(f,161,141))
  if 'relax' in sc().get('Variant','').split('+'):
   from cast.weightshift import divide
   divide(a,q,f)
  return q
 return pose
def touching(party,alt=0):
 for a in party:
  fun=waited(a,alt)
  a.plan(lambda t,f:fun(f),every=2,extra=blinkkeys([15,42,77,110,141,152]))


class Route(Steps):
 def __init__(self,a,leave=False):
  self.si=1 if a.name=='Vela' else -1
  self.leave=leave
  self.run=(1.52 if not leave else 1.563)+.089*self.si
  self.sign=1 if leave else -1
  start=3 if self.si>0 else 7
  stop=109 if self.si>0 else 115
  speed=(1.193 if self.si==1 else 1.113) if not leave else (1.16 if self.si>0 else 1.298)
  super().__init__(a,speed,13.176 if self.si>0 else 13.93,11+self.si*2.9,start if leave else None,None if leave else stop,16,0,.776)
  self.full=0 if leave else eased_distance(164,(None,stop),speed,self.ease)
 def path(self,f):
  d=eased_distance(f,(self.start,self.stop),self.v,self.ease)-self.full
  target=self.si*(90 if not self.leave else -90)-self.a.yaw
  turn=rad(target)/self.run*self.sign
  r=1./turn
  arc=min(self.run,abs(d))*self.sign
  p=V((r*(1-cos(arc/r)),-r*sin(arc/r),0.))
  p+=V((sin(arc/r),-cos(arc/r),0.))*(d-arc)
  return p,math.degrees(arc/r)
def crossing(party,leave=False):
 for a in party:
  path=Route(a,leave)
  si=path.si;blinks=([13,85] if si==1 else [32,79]) if leave else ([33,94] if si==1 else [46,107])
  def performance(t,f):
   q=path(f)
   rx,ry,rz=q['head']
   if leave:
    turn=cue(f,[(1,-7 if si==1 else 12),(19,-18*si),(37,-25*si),(49,-9.*si),(63,-2.6*si),(96,.321*si)])
    pitch=cue(f,[(0,1.4),(27,4.13),(46,5.67),(81,2.11)])
    sm=.036+.138*pulse(f,27+si*4,17)
   else:
    turn=cue(f,[(1,si*4.8),(19,-si*11.44),(36,si*1.54),(69,si*1.49),(88,si*11.89),(100,si*13.23),(120,5.7 if si>0 else -3.)])
    pitch=cue(f,[(1,3.7),(39,1.781),(67,-3.76 if si>0 else 6.716),(98,1.811 if si>0 else 7.03),(120,8. if si>0 else 7.)])
    sm=.033+.171*pulse(f,79-si*4,32)
   if 'aside' in sc().get('Variant','').split('+'):
    from cast.aside import outside
    outside(a,q['arms'],f+168 if leave else f-120)
   else:outside_hand(a,q['arms'],step(f,22,1) if leave else step(f,69 if si>0 else 88,106 if si>0 else 116),sin(.071*f+si))
   if not leave and si>0 and f<30:
    turn-=39.7*step(f,28,4)
    pitch+=7.*step(f,29,5)
   q['head']=(rx+pitch-1.1,ry-.47*si,rz+turn)
   q['gaze']=(-.08+1.711*sin(3.8*t),.34*turn)
   q['express']=facecue(f,blinks,sm,.035+.163*pulse(f,67,21),.058+.173*sm,.044)
   if leave and 'aside' in sc().get('Variant','').split('+'):
    from cast.aside import exit_pose
    exit_pose(a,q,f+168)
   if 'relax' in sc().get('Variant','').split('+'):
    from cast.weightshift import divide
    divide(a,q,f+168 if leave else f-120)
   # Keep the paired hand-over on its original solver at the cut.
   # The outside hand and inside hand break away on different steps.
   for side,g in q['arms'].items():
    lead=(side==('L' if si==1 else 'R'))
    if 'stride_arc' in g:
     handover=step(f,38. if lead else 31.,14. if lead else 10.) if leave else step(f,69. if lead else 73.,99. if lead else 104.)
     g['acting']=max(g['acting'],handover)
     if leave and a.edition==3 and side=='L' and 'breakaway' in sc().get('Variant','').split('+'):
      # After releasing the hand, turn the fingers over the forward thigh.
      g['thumb_clearance']=pulse(f,29.,8.7)
   return q
  a.plan(performance,every=2,extra=blinkkeys(blinks))
  print('PROMENADE',a.name,[(f,tuple(round(w,3) for w in path(f)['root']),round(path(f)['yaw'],1)) for f in range(1,sc().frame_end+1,24)],flush=True)

