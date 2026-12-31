"""The debrief into the west turn. The three sightlines correspond to world marks.
Goals are floor marks plus the height of the actor's eyes, just above the nose.
Avoid a permanent look-at constraint. The focus shifts before the head does."""
from cast.motion import *
from cast.flex import release

def signal():
 return 'reciprocal' in sc().get('Variant','').split('+')
lead=79.738
stride=1.239
follow=79.998

def glance(a,q,world,factor,carry=.53,bias=(0.,0.)):
 if factor<1.e-6:return
 r=qq(Z,q.get('yaw',a.yaw))
 pos=V(q.get('root',a.p))
 local=r.inverted()@(V(world)-pos)
 eye=(a.j0('eye.L')+a.j0('eye.R'))*.5
 def bearing():
  d=a.solve(**{k:q[k] for k in ('pelvis','hip','chest','head') if k in q})['Head']
  offset=d.to_3x3().inverted()@(local-d@eye)
  return (-math.degrees(math.atan2(offset.z,hypot(offset.x,offset.y))), math.degrees(math.atan2(offset.x,-offset.y)))
 p,h=bearing()
 x,y,z=q['head']
 correction=carry*max(-14.,min(h-np.clip(h,-13.,13.),14.))*factor
 if correction:
  q['head']=(x,y,z+correction)
  p,h=bearing()
 u,w=q['gaze']
 q['gaze']=(lerp(u,max(-12.,min(p+bias[0],12.)),factor),
            lerp(w,max(-21.5,min(h+bias[1],21.5)),factor))

def adjust(a,q,f,ask):
 # Step slightly behind one another. The tall master has to look down
 # to answer the apprentice, and catches her eye as she reaches the junction.
 t=(f-1)/24
 x,r,z=q['head'];u,v,w=q['chest']
 begin=step(f,2,24)*step(f,63,52)
 leave=step(f,67,90)*step(f,127,107)
 jib='jib' in sc().get('Variant','').split('+')
 if ask:
  q['head']=(x-2.3*begin-1.31*leave,r-1.14*begin,z+6.11*begin+4.37*leave)
  q['chest']=(u+.62*begin,v-1.437*begin,w+2.564*begin)
  glance(a,q,(15.828,80.197+t*1.098-(.306 if jib else 0.),1.696 if a.edition==15 else 1.746),step(f,4,18)*step(f,61,48),.617,(-.27,.48))
 else:
  q['head']=(x+.91*begin,r+.681*begin,z-6.87*begin+14.43*leave)
  q['chest']=(u,v+1.42*begin-.842*leave,w-3.436*begin+7.67*leave)
  glance(a,q,(16.819,follow+.078+t*1.118+(.081 if jib else 0.),1.749 if a.edition==14 else 1.688),step(f,8,21)*step(f,63,53),.671,(.21,.64))
  glance(a,q,(14.621,lead+.121+t*stride+(.132 if jib else 0.),1.563),step(f,68,87)*step(f,117,103),.713,(-.28,.73))
 # Shift mass from the left to the right side. Keep both sleeves distinct.
 for s,S in SIDES:
  p=q['arms'][S]
  t=sin(.246*f+(.36 if ask else 1.74))*s
  touch=begin if (S=='R' and not ask) else (leave if not ask else step(f,33,55)*step(f,101,74) if S=='L' else 0.)
  p['curl']=tuple(b+.062*touch if i in (3,4) else b+.022*t for i,b in enumerate(p['curl']))
  p['adduct']=3.363+1.791*max(0,t)
  p['spread']=.848+.962*touch
 if 'farewell' in sc().get('Variant','').split('+'):
  from cast.fork import parting
  parting(a,q,f)
 if 'carried' in sc().get('Variant','').split('+'):carried(a,q,f,ask)
 else:release(a,q,.96,15.)
 
def answer(a,q,f):
 t=(f-1)/24
 answer=step(f,60,83)*step(f,111,97)
 x,r,z=q['head'];u,v,w=q['chest']
 q['head']=(x-3.616*answer,r+.951*answer,z-4.72*answer)
 q['chest']=(u,v-2.484*answer,w-4.322*answer)
 glance(a,q,(15.597,80.264+1.098*t-(.306 if 'jib' in sc().get('Variant','').split('+') else 0.),1.692 if a.edition==4 else 1.742),step(f,62,79)*step(f,104,95),.764,(1.031,-.762))
 hand=q['arms']['R']
 if 'stride_arc' in hand:hand['acting']=step(f,61,83)*step(f,125,103)
 hand['adduct']=3.771+1.016*answer
 hand['spread']=1.292-.615*answer
 if a.edition==4:
  f1=step(f,60,84)*step(f,128,102)
  hand['at']=V(hand['at'])+V((-.014,-.068,-.085))*f1
  hand['pole']=V(hand['pole'])+V((-.016,-.257,-.033))*f1
  hand['thumb']=blend3(hand['thumb'],(.096,-.419,.885),.821*f1)
  hand['fingers']=blend3(hand['fingers'],(.88,.217,.381),.642*f1)
  hand['curl']=tuple(lerp(i,j,.827*f1) for i,j in zip(hand['curl'],(.212,.103,.114,.154,.225)))
  q['arms']['L']['at']=V(q['arms']['L']['at'])+V((.045,-.013,0.))*f1+V((.014,0.,0.))
 if 'farewell' in sc().get('Variant','').split('+'):
  from cast.fork import parting
  parting(a,q,f)
  if 'heartward' in sc().get('Variant','').split('+'):
   from cast.fork import clasp
   clasp(q,f)
 release(a,q,.936,14.21)

def wait(a,q,t,f):
 if not signal() and 'school' not in sc().get('Variant','').split('+'):return
 for s,S in SIDES:
  p=q['arms'][S]
  p['at']=V(p['at'])+V((.008*s,-.069,-.008*s))
 release(a,q,.71,19.)

def teacher(a,q,i):
 if 'school' in sc().get('Variant','').split('+'):
  wings(a,q,0)
  release(a,q,.861 if i in (0,3) else .67,15.)


def carried(a,q,f,ask):
 # A tired arm can come in close to the coat without losing its pendular swing.
 # The opposite wrist has to pass in front of the fastenings before rising.
 for s,S in SIDES:
  hand=q['arms'][S]
  t=pi*(f-(10.512 if ask else 4.65))/(13.323 if ask else 13.81)
  ph=s*cos(t-.651)
  lag=s*cos(t-1.192)
  tofront=step(ph,-.04,-.811)
  carrier=(S=='R' if ask else S=='L')
  target=V((s*(.336+.0155*ph+.012*carrier-.041*tofront),-.143+.143*ph-(.066 if carrier and ask else .029)*tofront,
            a.H*(.512 if ask else .501)+.029*tofront+.016*s*sin(t+.68)))
  if 'yield' in sc().get('Variant','').split('+'):
   inc=.0433 if not ask else .0341
   target.x+=s*(inc+.0123*step(ph,-.68,.73))
   target.y-=.0224+.0167*(1.-carrier)
   target.z+=.0247+.011*carrier
  signal='signal' in sc().get('Variant','').split('+')
  if signal:
   # Sleeves hang from the shoulder. A side step bends one elbow sooner.
   dwell=(step(f,9,34)*step(f,66,40) if not ask else step(f,25,52)*step(f,86,64))
   near=step(-target.y,.15,.32)
   if not carrier:
    target.x-=s*(.024*near+.012*step(target.y,-.113,.06))
    target.y-=.04*near
   else:
    target.x-=s*(.034*near+.023*step(target.y,-.092,.036))
    target.y-=.037*near
    target.z+=.023*near
   if ask and S=='R':
    target.z+=.034*dwell
    target.y-=.076*dwell
  intent=0.
  hand['at']=V(hand['at']).lerp(target,.973 if not carrier else .759)
  hand['pole']=(s*.366,.781,-.561)
  hand['thumb']=(s*(.079+.341*tofront),-1.,.153+.04*lag)
  hand['fingers']=(s*(.113*lag-.051),-.273+.291*lag,-1.)
  hand['curl']=tuple(c+.023*lag+.027*carrier for c in (.218,.173,.23,.296,.351))
  hand['adduct']=5.31+1.84*lag
  hand['spread']=.63
  # Three different ways of indicating a direction. One emphatic, one reserved, one grateful.
  if not ask and S=='R':
   intent=step(f,9,30)*step(f,71,41)
   p=cue(f,[(9,(-.367,-.315,1.047)),(23,(-.396,-.357,1.237)),(32,(-.458,-.372,1.292)),
            (44,(-.429,-.393,1.227)),(53,(-.366,-.383,1.192)),(66,(-.31,-.354,1.063))])
   v=(-.567,-.739,.491-.332*step(f,31,52))
   thumb=(.318,-.433,.917)
   curl=(.198,.086,.14,.3,.359)
   pole=(-.473,.363,-.876)
   if signal:
    openhand=step(f,15,32)*step(f,57,39)
    p=cue(f,[(9,(-.333,-.303,1.035)),(21,(-.361,-.341,1.201)),(32,(-.532,-.297,1.292)),(37,(-.508,-.305,1.28)),
             (48,(-.384,-.335,1.231)),(53,(-.343,-.363,1.166)),(66,(-.306,-.349,1.047))])
    v=(-.951,-.261,.244-.246*step(f,29,53)+.203*pulse(f,34,5))
    thumb=(.269,.073+.417*openhand,.894)
    curl=(.218,.072,.107,.189,.24)
    pole=(.223,.351,-.932)
  if not ask and S=='L':
   intent=step(f,73,94)*step(f,132,109)
   p=cue(f,[(73,(.306,-.38,1.039)),(84,(.263,-.406,1.189)),(95,(.152,-.326,1.297)),(104,(.149,-.339,1.287)),(117,(.214,-.406,1.134)),(132,(.291,-.343,1.023))])
   v=(-.727,-.374,.634)
   thumb=(.014,-.452,1.)
   curl=(.328,.182,.209,.261,.349)
   pole=(.59,.18,-.863)
  if ask and S=='L':
   intent=step(f,32,58)*step(f,102,73)
   p=cue(f,[(32,(.28,-.355,1.01)),(44,(.285,-.391,1.109)),(59,(.226,-.361,1.197)),
           (68,(.196,-.389,1.237)),(80,(.224,-.386,1.18)),(83,(.238,-.37,1.116)),(102,(.272,-.346,1.005))])
   v=(-.671,-.582,.156+.114*pulse(f,67,11))
   thumb=(.192,.027,.94)
   curl=(.309,.16,.203,.242,.289)
   pole=(.64,.38,-.9)
  if 'stride_arc' in hand:
   hand['acting']=intent
   if ask and S=='L':hand['acting']=max(intent,step(f,33.,11.))
  if intent:
   transition=4.*intent*(1.-intent)
   hand['at']=hand['at'].lerp(V(p),intent)+V((s*.017,-.162,.011))*transition
   hand['pole']=blend3(hand['pole'],pole,intent)
   hand['fingers']=blend3(hand['fingers'],v,intent)
   turn=step(f,11,29)*step(f,61,47) if not ask and S=='R' else intent
   # Side of the hand is more legible than the flat palm.
   hand['thumb']=blend3(hand['thumb'],thumb,turn)
   hand['curl']=tuple(lerp(i,j,intent) for i,j in zip(hand['curl'],curl))
   hand['adduct']=lerp(hand['adduct'],5.481,intent)
   hand['spread']=lerp(hand['spread'],1.193,intent)
   hand['lift']=V(hand.get('lift',(0,0,0)))+V((0,-.011,.006))*intent
  if 'clasping' in sc().get('Variant','').split('+'):
   if (not ask and S=='L') or (ask and S=='R'):
    # One hand stays close to the baldric. The other keeps time with the feet.
    inward=(.042*step(-hand['at'].y,.193,.32)-.004 if not ask else .032*step(-hand['at'].y,.045,.25)+.012)
    hand['at'].x-=s*inward*(1.-intent)
    hand['at'].y-=.021*step(hand['at'].y,-.33,-.101)*(1.-intent)
    hand['pole']=blend3(hand['pole'],(s*.174,.93,-.411),.85*(1.-intent))
 if a.edition==14:
  g=q['arms']['L'];enter=step(f,72,91)*step(f,134,120)
  g['lift']=V(g.get('lift',(0,0,0)))+V((.043,-.012,.005))*enter
  g['at'].x+=.059*enter
 if a.edition==15:
  g=q['arms']['L']
  g['at'].x+=.043*step(f,72,95)
 if 'jib' in sc().get('Variant','').split('+'):
  for si,S in SIDES:
   g=q['arms'][S]
   f0=step(g['at'].z,1.208,1.041)
   g['at'].x-=si*.023*f0
   g['curl']=tuple(e+f0*h for e,h in zip(g['curl'],(.094,.069,.062,.081,.109)))
   g['fingers']=blend3(g['fingers'],(.096*si,-.053,-1.),.638*f0)
 if 'cuff' in sc().get('Variant','').split('+') and a.edition==15:
  for si,S in SIDES:
   t=pulse(f,35.6 if si>0 else 90.21,11.833)
   if si<0:t+=step(f,134,141.7)+.617*pulse(f,116.96,8.2)
   g=q['arms'][S]
   g['at']+=V((si*.055,-.037,.002))*t
 if 'cuff' in sc().get('Variant','').split('+') and a.edition==14:
  q['arms']['L']['at']+=V((.048,-.029,.006))*(pulse(f,44.,7.18)+.657*pulse(f,15.7,8.03))
 release(a,q,.93,18.)
 if ask and 'clasping' in sc().get('Variant','').split('+') and f<34:
  fasten(a,q,f)
def wings(a,q,f):
 for s,S in SIDES:
  g=q['arms'][S]
  g['at']=V(g['at']);y=g['at'].y
  delta=.0332+.0187*step(y,-.214,-.043)+.018*(a.name=='Voll')+.016*(a.name=='Sora')
  q0=step(g['at'].z/a.H,.639,.557)
  g['at'].x+=s*a.H*delta*q0
  g['adduct']=3.65
  g['spread']=1.07
  g['fingers']=blend3(g['fingers'],(.147*s,-.263,-1.),.54*q0)


def fasten(a,q,f):
 # The forefinger catches the upper ridge of the breast clasp.
 # Work in the chest frame first, then swing the elbow free and fall into step.
 C=a.solve(**{k:q[k] for k in ('pelvis','hip','chest')})['Chest']
 H=a.H;B=a.bodice
 E=euler((math.degrees(.138),math.degrees(.019),math.degrees(-.439)))
 T=C@M.Translation(B.point(-.582,B.top-.113,.019))@E.to_matrix().to_4x4()
 if a.edition==15:
  T=C@M.Translation(a.H*V((-.0298,-.13996,B.top-.0864)))@euler((18,0,-4)).to_matrix().to_4x4()
 R=T.to_3x3()
 u=step(f,3,11);drop=step(f,11,33)
 pos=T@V((-.0094+.007*u,-.01706-.00103,.0051+.0011*u))
 finger=R@V((-.954,-.341,.257))
 thumb=R@V((.218,-.114,.956))
 if a.edition==15:
  pos+=C.to_3x3()@V((.037,-.01763,.0335))
  finger=R@V((-.952,.009,.196))
  thumb=R@V((.198,-.226,.953))
 r=dict(at=pos-.163*finger.normalized(),fingers=finger,thumb=thumb,
        pole=(.877,-.796,-.907),curl=(.189,.193,.269,.325,.386),adduct=4.751,spread=1.429,
        lift=(-.001,-.026,.012))
 if a.edition==15:
  r['pole']=(.891,-1.459,-.761)
  r['lift']=(.002,-.033,.01)
 D=a.solve(pelvis=q['pelvis'],hip=q['hip'],chest=q['chest'],arms={'L':r})
 tip=D['finger2-3.L']@a.j1('finger2-3.L')
 r['at']+=pos-tip
 g=q['arms']['L']
 for name in r:
  value=r[name]
  if name not in g:g[name]=value;continue
  g[name]=patch(value,g[name],drop)
 arc=4*drop*(1-drop)
 g['at']=V(g['at'])+V((.103*arc,-.167*arc-.012*step(f,9,16)*(1-drop),.019*arc))
 g['fingers']=V(g['fingers'])+V((.133*arc,-.784*arc,.036*arc))
 g['thumb']=V(g['thumb'])+V((.203*arc,-.054*arc,.267*arc))
 release(a,q,.87,20.,('L',),step(f,12,23))

