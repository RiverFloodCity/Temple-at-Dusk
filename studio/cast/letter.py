"""The archivist takes her hand off the latch, turns, and gives directions.
Soft preference for a straight palm-to-elbow vector. All positions in the actor frame."""
from cast.motion import *

def pupil(a,q,f,v):
 # Begin reading, look at the attendant, then follow the outstretched hand.
 lift=step(f,32,47);look=step(f,51,76);go=step(f,86,99)
 pitch,yaw=q['gaze']
 q['gaze']=(pitch+2.16*lift+3.87*go-3.242*step(f,95,101),yaw+9.1*lift+5.17*look-12.16*go+5.972*pulse(f,98,8))
 q['express']=facecue(f,[32,78],smile=.048+.192*look,brow=.16+.114*look,squint=.06)
 if 'resolve' in v:
  pitch,yaw=q['gaze']
  attentive=step(f,42.,64.);turn=step(f,97.,119.)
  q['gaze']=(pitch-(1.78*lift+1.91*attentive)*(1.-go),
             yaw-5.13*step(f,64.,81.)*(1.-go)+2.8*turn)
  p,r,y=q['chest'];q['chest']=(p,r,y+6.102*turn)
  p,r,y=q['hip'];q['hip']=(p,r,y+5.742*turn)
 # As his shoulders turn, relax the straight arm by a few centimetres.
 q['arms']=rest_arms(a)
 for s,S in SIDES:
  arm=q['arms'][S]
  arm['at']+=V((s*.0017,-.028-.016*lift-.011*s,.044+.012*sin(f*.044+s)))
  arm['pole']=(s*.62,.961,-.471)
  arm['fingers']=(s*.063,-.274-.162*lift,-1.)
  arm['curl']=(.256,.236,.281,.307,.336)
 if 'bookmark' in v:listen(a,q,f)
 if 'followmark' in v:
  # Eye contact near the end of the archivist's instruction. The eyes
  # and the chin turn before the chest, towards the archive's far door.
  p,r,y=q['head']
  swing=step(f,93.2,107.6)
  nod=3.39*pulse(f,91.3,6.8)
  q['head']=(p+nod-1.27*swing,r-.78*step(f,81,91.),y+11.79*swing)
  g,h=q['gaze']
  q['gaze']=(g-2.71*step(f,44.5,64.)-nod,h)
  from cast.exchange import glance
  glance(a,q,(-.45,33.6,3.2),step(f,93.16,97.24),.292)
  q['express']['smile']+=.118*step(f,79,93)*step(f,113,98)
  q['express']['squint']+=.095*pulse(f,91,14)

def guide(a,q,f,v):
 ar=q['arms']
 # A silent confirmation. The eye follows the line just before the chin turns.
 up=step(f,53,77)
 glance=step(f,53,71)
 reach=step(f,26,57)
 turn=step(f,76,97)
 return0=step(f,101,119)
 from sets.codex import latch_time
 L=latch_time(f)
 early='cadence' in v
 tuck=step(L,55,84)
 pitch,tilt,yaw=q['head']
 q['head']=(pitch+2.33-6.617*up+2.141*turn,tilt+.629*up-1.13*return0,
            yaw+(-9.672+9.541*reach)*(1.-up)-10.49*up+8.98*turn-3.76*return0)
 q['gaze']=(7.08-11.417*glance+1.748*pulse(f,81,6)+1.203*turn-.68*return0,
            -9.517+15.781*reach-25.231*glance+5.49*turn-3.1*return0)
 q['express']=facecue(f,[55,106],smile=.036+.239*up-.061*return0,brow=.082+.187*up,squint=.091+.074*turn,part=.068*pulse(f,73,13))
 if 'alcove' in v:
  # Visitor stands behind the north-west corner of the desk.
  turn0=step(f,53.,76.)
  p,r,y=q['chest'];q['chest']=(p,r,y-6.2*turn0)
  p,r,y=q['head'];q['head']=(p,r,y-9.7*turn0)
  p,y=q['gaze'];q['gaze']=(p,y-4.53*turn0)
 if 'resolve' in v:
  p,y=q['gaze'];q['gaze']=(p+1.43*step(f,56,74),y+.761*pulse(f,76,8))
 if L<=55:return
 # Move the left forearm back along the side of the desk before it drops.
 arm=ar['L']
 z=step(L,68,91)
 path=V((.38-(.142 if early else .117)*tuck+.052*step(L,55,69),-.407+.351*step(L,55,80),
          1.2115+.044*sin(pi*step(L,55,76))-.281*z))
 arm['at']=V(arm['at']).lerp(path,step(L,55,60))
 arm['pole']=blend3((1.,.56,-.64),(.528,1.,-.911),step(L,55,80))
 if early:arm['curl']=tuple(lerp(i,j,step(L,58,82)) for i,j in zip(arm['curl'],(.241,.215,.261,.302,.354)))
 tip=ar['R']
 A=step(f,56,77)
 late=step(f,104,124)
 tip['pole']=blend3(tip['pole'],(-.187,-.271,-.828),A)
 if A>0.:
  # Drop the elbow under the line of sight and gesture past the visitor.
  dest=a.local((1.552+.174*late,-23.063-.173*late,1.322-.194*late))
  if early:
   # A gentle open invitation, allowing a look past the fingers.
   n=step(f,63,85)
   dest+=V((.01,-.022,.026))*n
  tip['at']=V(tip['at']).lerp(dest,A)
  tip['curl']=tuple(lerp(i,j,A) for i,j in zip(tip['curl'],(.223,.025,.211,.281,.326)))
 a.solve(**{k:q[k] for k in ('pelvis','chest','arms')})
 def bend(S):
  return (a.anchors[S]-a.anchors['Elbow.'+S]).normalized()
 shift=step(L,54,69)
 arm['fingers']=V((.585,-1.,-.25)).normalized().lerp((bend('L')+V((-.013,-.099,-.126))).normalized(),shift)
 arm['thumb']=blend3((-1.,0,-.11),(-.284,-.961,.082),tuck)
 if f>56:
  main=bend('R')
  indicate=V((-.848,.503-.397*late,.163-.577*late)).normalized()
  pref=main.lerp(indicate,.364*step(f,63,78))
  tip['fingers']=V(tip['fingers']).normalized().lerp(pref,step(f,55,68))
  tip['thumb']=blend3((.96,-.04,-.651),(-.026,-.608,.771),step(f,57,77))
  if early:
   suggest=step(f,63,83)*(1.-.61*late)
   tip['thumb']=blend3(tip['thumb'],(.054,-.358,.969),suggest)
   tip['curl']=tuple(lerp(i,j,suggest) for i,j in zip(tip['curl'],(.279,.042,.086,.164,.191)))
   tip['adduct']=4.31*suggest
   if 'beckon' in v:
    # A quiet direction, not a stop signal. The outer two fingers gather
    # toward the palm with a small overlap in timing as the hand drops.
    hint=step(f,59.,82.)*(1.-.783*late)
    tip['curl']=tuple(lerp(i,j,hint) for i,j in zip(tip['curl'],(.383,.021,.131,.326,.391)))
    tip['thumb']=blend3(tip['thumb'],(.018,-.516,.614),hint)
    tip['adduct']=6.138*hint
    tip['shelter']=1.085
    tip['spread']=1.604
    if 'tend' in v:
     soft=(.319,.061,.106,.205,.241)
     q0=step(f,61,82)*(1.-.43*late)
     tip['curl']=tuple(lerp(i,j,q0) for i,j in zip(tip['curl'],soft))
     tip['adduct']=4.541*hint
     tip['shelter']=.394
     tip['spread']=3.147


def listen(a,q,f):
 # The indexer's visitor is at rest when he decides to leave.
 # The turn starts behind the eyes. Keep the loose hand over the
 # moving hip instead of leaving it planted beside a fixed counter.
 turn=step(f,97.,119.)
 lean=step(f,61.,84.)
 move=step(f,102.,122.)
 heave=sin(f*.043+1.562)
 for s,S in SIDES:
  arm=q['arms'][S]
  follow=step(f,99.3 if s>0 else 100.9,120.1)
  z=32.74*follow+2.41
  x=(.242 if s>0 else .252)+.004*heave+.019*turn
  y=(-.126 if s>0 else -.092)+.014*lean+.053*s*move
  z0=(.884 if s>0 else .879)+.007*sin(f*.07+s)+.011*turn
  if 'slipcase' in sc().get('Variant','').split('+'):
   z=45.916*follow+2.219
   x=(.297 if s>0 else .299)+.004*heave+.013*turn+.009*move
   y=(-.173 if s>0 else -.159)+.008*lean+.034*s*move
   z0=(.918 if s>0 else .907)+.007*sin(f*.07+s)+.013*turn
  r=qq(Z,z)
  arm.update(at=r@V((s*x,y,z0)),pole=qq(Z,3.1+44.*turn)@V((s*.041,.747,-.911)),
   lift=qq(Z,3.+44.*turn)@V((s*.0017,.0031,-.0077-.00335*lean)),
   fingers=r@V((s*.016,-.158-.068*lean+.142*s*move,-1.)),
   thumb=r@V((-.263*s,-.959,.127)),curl=(.163,.151,.187,.211,.262),
   fan=(6.34,-1.61,-6.74,-11.62),opposition=(3.1,13.2),
   around=.697,stillness=.016)

def return_sleeve(a,arm,f):
 # Allow the second hand to leave the lit key fully before rotating
 # it toward the covered hip. Set the low point after the right hand
 # has risen to the axis of the bookshelves.
 t=step(f,60.3,89.6)
 u=step(f,74.6,101.5)
 elbow=step(f,53.6,79.1)
 arm['at']+=V((-.083*t-.024*u,-.088*t+.031*u,-.038*t-.042*u))
 arm['pole']=V(arm['pole']).lerp(V((.187,.726,-.917)),elbow)
 arm['lift']=V((-.002*t,.00231*t,-.0054*t))
 if 'selvedge' in sc().get('Variant','').split('+'):
  # Carry the cuff back and past the bezel before it falls to the belt.
  clear=step(f,61.2,80.4)
  arm['at']+=V((.009*t,.069*t+.015*clear+.018*sin(clear*pi),.012*t))
 arm['around']=.551*elbow
 arm['stillness']=1.31
 if 'satchel' in sc().get('Variant','').split('+'):
  # The bundled keys are sewn on the visitor-facing hip. Pass on their
  # outside after release, then ease back in front of the belt.
  arm['around']=.313*elbow
  arm['at']+=V((.071*t+.009*sin(t*pi),-.011*t+.021*sin(pi*t),.021*t))
  arm['pole']=V(arm['pole']).lerp(V((.42,.849,-.806)),elbow*.78)
  if 'silkreturn' in sc().get('Variant','').split('+'):
   cross=step(f,72.8,96.)
   arm['around']+=.292*step(f,62.,87.)+.119*pulse(f,84.2,9.4)
   arm['at']+=V((-.032*cross,.006*t,-.0184*cross))
   arm['pole']+=V((-.083,-.113,-.243))*cross
   if 'knotted' in sc().get('Variant','').split('+'):
    # The book keys hang in front of the outer seam. Swing the palm
    # just behind them, then let the turned-back edge take the weight.
    arm['at']+=V((.026*cross,.021*cross,-.001*cross))
    if 'edging' in sc().get('Variant','').split('+'):
     # The book keys swing back at the end of the lift. Leave the edge
     # of the little finger outside their last arc, including frame 99.
     arm['at'].x+=.0048*step(f,81.,96.)
    arm['around']+=.124*step(f,76.,92.)

