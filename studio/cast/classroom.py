"""The end of the drill. The instructor leaves her signalling hand free,
then loosely rests her fingers against the opposite wrist as she waits.
The young pupil commits their eyes first, through a blink.
"""
from cast.exchange import glance, wings
from cast.flex import release
from cast.motion import *

def clasp(a,q,f,passing=False,edge=None,probe=None):
 strength=.64 if passing else 1.
 drift=sin(f/24*1.44)*.0015*strength
 L=V((.042,-.197+drift,.618))
 pad=edge if edge is not None else ((.15594 if 'sheathe' in sc().get('Variant','').split('+') else .15832) if not passing else .15893)
 R=V((-.041,-pad+drift,.587 if not passing else .58386))
 # Staggered knuckles over the belt tab. Both palms address the body.
 arms={}
 v=V(q.get('pelvis',(0,0,0))) if passing else V((0.,0.,0.))
 for s,S in SIDES:
  left=(S=='L')
  arms[S]=dict(at=(L if left else R)*a.H+v,
   pole=(s*.942,.206,-.531),
   fingers=(-s*.975,-.303 if not left else .147,-.233 if left else -.237),
   thumb=(-s*.144,-.268 if left else -.439,.924),adduct=4.1,spread=1.163,
   curl=(.299,.195,.226,.264,.32) if left else (.473,.262,.313,.353,.419))
 if not passing and 'sheathe' in sc().get('Variant','').split('+'):
  # The outer hand rests across the knuckles. Let the inside fingers tuck
  # round the top of the sash instead of splaying over the clasp.
  arms['R'].update(curl=(.487,.393,.429,.489,.536),spread=.621,adduct=1.117,
                   fingers=(.961,-.171,-.169),thumb=(.127,-.55,.913))
  arms['L'].update(curl=(.361,.238,.27,.308,.394),spread=.78,adduct=2.15)
 if not passing and 'together' in sc().get('Variant','').split('+'):
  # Lateral deviation of each proximal phalanx. The resting hand scan
  # has the third through fifth phalanges fanned apart.
  l,r,rz,fw=probe or (.057,.044,.595,-.13)
  if not probe:pad=.16016
  arms['L'].update(fan=(14.,-6.25,-22.,-34.),curl=(.353,.235,.253,.287,.334),
    fingers=(-.951,.161,-.444),at=V((l,-.197+drift,.618))*a.H)
  arms['R'].update(fan=(15.,-6.8,-22.,-33.),curl=(.413,.319,.352,.391,.431),
    fingers=(.999,-.137,fw),thumb=(.17,-.431,.888),at=V((-r,-pad+drift,rz))*a.H)
 # Relax into the clasp only once. Pelvis sway drives the coupled pair.
 for S in ('R','L'):arms[S]['at']-=v+Y*drift*a.H
 if passing and a.edition==22:
  for S in arms:
   arms[S]['at']+=V((0.,-.021,.009))
 release(a,dict(arms=arms,pelvis=V((0,0,0. if passing else .01))*a.H),.93,19.)
 for S in ('R','L'):arms[S]['at']+=v+Y*drift*a.H
 q['arms']=arms
def approve(a,q,f):
 q['head']=tuple(v+d for v,d in zip(q['head'],(.0,0.,1.88)))
 # Avoid a mechanical target lock. At the nod she glances towards the hilt.
 dip=step(f,68,88)*step(f,108,96)
 glance(a,q,(.043,-1.444,1.202-dip*.083),step(f,48,78),.64,bias=(-.56,.5))
 clasp(a,q,f)
def catch(a,q,f):
 t=step(f,81,106)
 x,y,z=q['head']
 yaw=q['hip'][2]+q['chest'][2]
 q['head']=(lerp(x,-21.55,t),y-.78*t,lerp(z,99.-yaw,t))
 turn=step(f,79,85)
 glance(a,q,(.946,-1.074,1.634),turn,.0)
def teach(a,q,f):
 if 'baton' in sc().get('Variant','').split('+'):
  # Only the raised palm is addressing the class. The other arm
  # already takes up the first step while this one is still aloft.
  g=q['arms']['R']
  lift=step(f,6.,26.)*step(f,63.,40.)
  if 'stride_arc' in g:
   g['acting']=lift
   g['fan']=(11.1,-3.,-14.8,-20.3)
   g['adduct']=3.71
   g['spread']=1.076
   if 'lesson' in sc().get('Variant','').split('+'):
    # The dark velvet gauntlet stops just short of a straight elbow.
    # This prevents the pole from changing sides at full reach.
    g['reserve_bend']=.75
    g['fan']=(10.6,-3.5,-12.5,-19.)
    t0=step(f,5,20)*step(f,53,24)
    counter=step(f,32,46)*step(f,62,48)
    p,r,h=q['chest']
    q['chest']=(p+.83*t0-.56*counter,r-.416*t0,h+2.78*t0-1.22*counter)
    for si,side in SIDES:
     q['arms'][side]['attention']=(-1.87*si+2.24*si*t0+1.744*counter-
       .74*sin(.087*f+.7*si))*(1.-step(f,40,64))
   # Carry the open hand initially a little ahead of the elbow.
   # Turn inwards as the instructor finishes calling the second rank.
   g['at']=V(g['at'])+V((.0111*lift,-.027*lift*step(f,42.,58.),0))
  release(a,q,.933,20.,('R',),lift)
  return
 wings(a,q,f)
 release(a,q,.933,20.)
def visit(a,q,f):
 clasp(a,q,f,True)

def walking(a,q,f,kid):
 if a.edition==22 and 'clearpath' in sc().get('Variant','').split('+'):
  # Swing parallel with the long skirt and outboard of the sloping emitter.
  # The left hand has to travel the longer arc when the hip advances.
  for sign,side in SIDES:
   hand=q['arms'][side]
   w=step(hand['at'].y/a.H,-.164,.01)
   hand['at'].x+=a.H*sign*(.0185+.021*w*(sign>0))
   hand['pole']=(.521*sign,.816,-.654)
   hand['fingers']=blend3(hand['fingers'],(sign*.179,-.254,-1.),.69)
   hand['adduct']=2.97
   hand['spread']=1.12
  release(a,q,.926,18.)
  return
 if not kid and a.name!='Sora':return
 if kid:
  hand=q['arms']['L'];y=hand['at'].y
  hand['at']=V(hand['at'])
  hand['at'].x+=a.H*(.034+.014*step(y,-.191,-.014))
  hand['fingers']=blend3(hand['fingers'],(.132,-.293,-1.),.491)
  hand['adduct']=3.84;hand['spread']=1.41
  release(a,q,.916,19.,('L',))
 elif a.edition==8 and 'threshold' in sc().get('Variant','').split('+'):
  # An invitation to go out into the court. The wrist leads the opening
  # motion of the leaves. As the group passes, it settles into a quieter step.
  for sign,S in SIDES:
   hand=q['arms'][S];sw=step(hand['at'].y/a.H,-.174,.016)
   hand['at'].x+=a.H*sign*(.014+.033*sw*(sign>0))
   hand['adduct']=3.7;hand['spread']=1.21
   hand['fingers']=blend3(hand['fingers'],(.11*sign,-.191,-1.),.631)
  isdoor='sweep' not in sc().get('Variant','').split('+')
  hold=(.848+.152*step(f,1,11))*step(f,54,27) if isdoor else 0.
  sweep=step(f,6,32)
  dip=step(f,29,45)
  q['arms']['R']=patch(q['arms']['R'],dict(at=(-.363-.126*sweep,-.426+.096*sweep,1.225+.101*step(f,1,17)-.294*dip),pole=(-.747,.326,-1.),fingers=(-.118-.636*sweep,-.755,.594-.229*sweep-.707*dip),thumb=(.872,-.289,.271),curl=(.159,.068,.101,.132,.228),spread=2.73),hold)
  if 'stride_arc' in q['arms']['R']:q['arms']['R']['acting']=hold
  if 'beckon' in sc().get('Variant','').split('+') and isdoor:
   # Trail the wrist at the start, roll the thumb to open the palm. The
   # elbow has already begun its descent when the finger tips follow.
   rise=step(f,2,15)
   ease=step(f,23,41)
   arm=q['arms']['R']
   reach=step(f,53,32)
   arm['fingers']=blend3(arm['fingers'],(-.07-.417*sweep,-.472-.231*ease,.731+.12*rise-.983*ease),reach)
   arm['thumb']=blend3(arm['thumb'],(.852,-.511,.113+.157*ease),reach)
   arm['spread']=lerp(arm['spread'],5.34,reach)
   arm['curl']=tuple(lerp(e,k,reach) for e,k in zip(arm['curl'],(.266,.012,.036,.059,.106)))
  release(a,q,.867,21.,('L',))
  release(a,q,.837,27.,('R',),1.-(.914 if 'beckon' in sc().get('Variant','').split('+') else .72)*hold)
 else:
  teach(a,q,f)


def observe(a,q,wink,f):
 # Follow the little training float beyond the left edge. The lids tighten
 # a beat before the guard, then soften as the emitter cuts out.
 ring=cue(f,[(1,(-.204,-3.034,1.118)),(17,(-.331,-2.935,1.16)),
             (26,(-.563,-2.818,1.199)),(34,(-.432,-2.798,1.22)),
             (42,(-.397,-2.677,1.353)),(47,(-.355,-2.621,1.342)),
             (58,(-.296,-2.814,1.294)),(68,(-.232,-2.921,1.218)),
             (75,(-.148,-2.977,1.149))])
 glance(a,q,ring,step(f,81,76),.07)
 tense=step(f,32,43)*step(f,59,47)
 breathe=step(f,53,70)*step(f,89,71)
 answer=step(f,91,116)
 wink['part']=.007+.129*tense+.027*step(f,75,85)-.012*answer
 wink['lip']=.147*step(f,4,22)*step(f,36,26)+.085*breathe
 wink['brow']=.041*step(f,13,27)-.094*tense+.091*breathe+.166*answer
 wink['smile']=.014+.26*answer
 wink['squint']+=.118*tense+.057*pulse(f,46,5)-.117*breathe

