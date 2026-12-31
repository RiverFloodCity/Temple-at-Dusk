"""Arm carriage for the last walk of the day. Work from the evaluated
shoulder socket, in the walking frame, not the spread of the rest mesh.
Units are metres. The forearm changes direction a little after the elbow.
Transition each arm separately into a contact or an authored gesture.
"""
from cast.rig import *
def enabled(a):
 v=sc().get('Variant','').split('+')
 return 'lilt' in v and ('led' not in v or a.edition in (14,15))

def contribution(a,hand,side,phase,amplitude,sway,f):
 hand['stride_arc']=(phase,amplitude,sway,f)
 hand['acting']=0.

def finish(a,d,side,hand,start,elbow,wrist,la,lb):
 theta,amp,sway,f=hand['stride_arc']
 weight=sat(hand.get('acting',0.))
 if weight>=.999999 and not ('capture_arc' in hand or 'cushion' in hand):return start,elbow,wrist,hand
 H=a.H
 k=a.edition
 s=1 if side=='L' else -1
 c=d['Chest'];b=d['Base'];ax=c.to_3x3()@X*s
 # Phase zero is same-side foot contact. Weight transfer lags heel strike.
 # Swing is measured from the vertical, in the sagittal plane.
 outfit=a.suit
 child=a.child or k==13 or (k==17 and 'company' in sc().get('Variant','').split('+'))
 large=k in (14,15)
 military=k in (27,28,29,30)
 cloak=k in (2,3,8,9,22,35) or outfit in ('vigil','elder','archive')
 slip=1. if k==14 and s>0 or k==15 and s<0 else 0.
 strength=.788 if cloak else .925 if large or military else 1.16 if child else 1.
 strength*=sway*(1.-.094*slip)*(1.+.061*s*sin(.713*sum(map(ord,a.name))))
 if k==15:strength*=1.-.224*step(f,22.,49.)*step(f,97.,72.)
 if hand.get('grip'):strength*=.635
 mark=amp*strength
 apex=theta-.236+.035*s
 u=s*mark*cos(apex)
 v=s*mark*cos(apex-.31)
 w=s*mark*sin(apex-.17)
 # Scapular glide, followed by a small drop as the arm unloads.
 start=start-V(hand.get('lift',(0,0,0)))
 calm=start+H*V((s*(.0007+.00127*w),.00347*u,-.0048-.00165*w))
 rear=(5.45 if not child else 3.61)+13.86*u+1.03*mark*sin(2*theta-.37)
 bend=(18.2 if large else 16.66)+(4.1 if child or hand.get('grip') else 0.)-4.76*v+2.12*w
 if k==15:rear+=1.8*s
 if k==14:rear-=.93
 if 'attention' in hand:
  # Light countermotion while the feet are stationary. The moving
  # hand leads the small rotation of the ribcage by two frames.
  rear+=hand['attention']
  bend+=1.44*s*(1.-step(f,33,63))+.486*sin(f*.162+s)
 # The student at the restricted door brakes, recognises the lamp
 # and lets the near arm follow the eyes. Do this before solving the
 # cuff against the belt. The off arm is still on its final stride.
 angles=sc().get('Variant','').split('+')
 glance=a.name=='Nalo' and 'afterlook' in angles
 rest=0.
 if glance:
  along=step(f,57.,74.)
  settle=step(f,68.,93.)
  rest=step(f,61.,79.) if s<0 else step(f,69.,87.)
  pulse=step(f,66.,80.)*(1.-step(f,80.,97.))
  consider=(1. if 'halfway' in angles else 0.)*pulse
  if s<0:
   rear+=.83*along-2.28*pulse-1.06*settle-5.4*consider
   bend+=.76*along+4.27*pulse-1.57*settle+7.95*consider
   calm.z-=.0114*settle
   if 'defer' in angles:
    # The right hand stops short of the red indicator. The elbow
    # travels first, the wrist rises a few frames later.
    check=step(f,70.,88.)
    withdraw=step(f,87.,103.)
    rear-=12.47*step(f,67.,85.)-8.1*withdraw
    bend+=19.7*check-13.3*withdraw
    calm.z+=.0087*check-.004*withdraw
  else:
   rear+=1.13*along-.81*settle+.95*pulse
   bend-=1.47*settle+.99*pulse
   calm.z-=.0087*rest
 phi=rad(rear)
 psi=rad(rear-bend+8.66*(v-u))
 # The blade hanger and the flared cuff only constrain the close pass.
 # Express the lateral distance in pelvis space, compensating torso turns.
 sweep=la*sin(phi)+lb*sin(psi)
 sample=b.inverted()@(calm+V((0.,sweep,-la-lb)))
 close=step(sample.y/H,-.152,-.041)
 behind=step(sample.y/H,.014,.11)
 dist=.139 if not child else .141
 if cloak:dist=.159 if k in (8,22) else .151
 if k==4:dist=.142
 if military:dist=.174
 if large:dist=.161 if k==14 else .159
 tuck=large and 'tuck' in sc().get('Variant','').split('+')
 if tuck:dist=(.1844 if k==14 else .1935) if s<0 else .1766
 if hand.get('grip'):dist+=.011
 # Ease in front of the waist. The forward reach is not a straight
 # vertical line from the shoulder, and the hand never locks to the thigh.
 bound=H*(dist-.019*(1.-close)-.011*behind+.0025*w)
 if k==15 and s>0:bound+=.028*close
 if k==14 and s>0:bound+=.032*close
 if k in (8,22) and s>0:bound+=.024*close
 if k==4 and s>0:bound+=.012*close
 if tuck:
  # Peak clearance just as the cuff passes the belt, then skim
  # in front of the hanger. Preserve the pendulum in side view.
  front=step(sample.y/H,-.129,-.062)
  bound+=.013-.009*behind-.012*(1-front)
  if s>0:bound+=.014*(1.-front)
 gird='gird' in sc().get('Variant','').split('+')
 if gird:
  # Allow the elbow to project slightly at the far end of the arcing
  # swing, without pushing the wrist out with it.
  if large:
   bound=H*((.175 if k==15 else .17)+.0021*w+.0052*close-.012*behind)
   if s>0:bound+=.005*close
  if k==4:bound=H*(.179+.003*w+.009*close-.007*behind)
  if k in (8,22):bound=H*(.171+.0035*w+.005*close)
  if child:bound=H*((.173 if hand.get('grip') else .168)+.005*w+.006*close)
 gap=bound-s*sample.x
 shift=max(-.056,min(.199,gap))
 ab=5.37 if large else 5.1 if child else 4.91
 if military:ab=7.81
 if tuck:ab=(8.86 if k==15 else 8.31)-2.3*step(sample.y/H,-.041,-.169)
 if cloak:ab=6.34
 centre=la*sin(rad(ab+1.4*u-1.22*w))
 dx=centre+.245*(shift-.057)
 if tuck:dx=centre+.152*(shift-.081)
 if gird:
  if large:
   cap=H*((.1452 if k==15 else .1425)+.002*u-.003*w)
   dx=lerp(dx,cap-s*(b.inverted()@calm).x,.751)
  if k==4:
   dx=lerp(dx,H*(.15-.002*w)-s*(b.inverted()@calm).x,.937)
  if k in (8,22):dx=lerp(dx,H*(.141+.002*w)-s*(b.inverted()@calm).x,.768)
  if child:dx+=.008
 teacher=k==8 and 'baton' in sc().get('Variant','').split('+')
 tender='roundel' in sc().get('Variant','').split('+') or teacher
 if tender:
  if large:
   # Hinge further in towards the seam when swinging outside the
   # belt's depth. A vambrace has a flared lip just below the elbow.
   over=step(sample.y/H,-.058,-.144)
   back=step(sample.y/H,.016,.109)
   shift-=.043*over+.021*back
   if k==14:shift-=.002
   if k==15:shift+=.006
   dx-=(.026*over+.011*back)
   dx+=.0048 if k==15 else .0023
  if k==4:
   shift-=.019+.011*step(sample.y/H,-.032,-.135)
   dx-=.028
  if k in (8,22):
   # The belt is deepest at the side-back. The wrist eases round
   # this point on the backstroke, the elbow hangs off the shoulder.
   dx-=.025 if k==8 else .021
   shift-=(.012 if k==8 else -.002)
   shift+=.008*behind
  if child:
   dx-=.014
   shift+=.003*close-.014*(1.-close)
 if 'ferrulefit' in sc().get('Variant','').split('+'):
  if k==15:
   dx-=.0049+.004*behind
   shift-=.0075
  if k==14:
   shift+=.008-.009*behind
   if s>0:shift+=.015*step(sample.y/H,-.018,-.11)
   dx-=.001
  if k==4:dx-=.011;shift-=.007
 page=(k==18 and 'page' in sc().get('Variant','').split('+'))
 if teacher or page or 'phrase' in sc().get('Variant','').split('+'):
  if k==22:shift+=.009;dx+=.002
  if 'samite' in sc().get('Variant','').split('+') and k==13 and s>0:shift+=.0098;dx+=.002
  if k==8:dx-=.003;shift-=.004
  if child:
   # Keep the palm free to turn round a training hilt. The softer
   # sleeve permits more radius at the wrist than the adult guards.
   dx-=.007
   if s>0 and k in (20,0,None):shift+=.006
  if k in (3,2,7,11,18,19,21,35,9):
   wx=(.178 if k in (18,19,21,35) else .186)
   if k==35:wx=.169
   shift+=H*(wx-dist)-.009*behind
   dx+=.013
  if military:
   shift+=H*((.017 if k==27 else .012)+.006*w)
   dx+=.014
  if k==12:shift+=.026;dx+=.009
 if 'samite' in sc().get('Variant','').split('+') and k==22:
  x0=s*(b.inverted()@calm).x
  pinch=sat((x0+dx-.196)/.054)*.024+.015*behind+.0021
  dx-=pinch
  shift-=pinch+.0036
 if page or 'balance' in sc().get('Variant','').split('+'):
  if not k and not child:
   shift+=H*((.186 if a.name=='Nalo' else .181)-dist)
   dx+=.019
  if k==18:
   shift+=.015;dx+=.0044
  if k==20:
   shift+=.007
  if k==13 and s>0 and 'samite' not in sc().get('Variant','').split('+'):shift+=.0098;dx+=.002
 if 'gore' in sc().get('Variant','').split('+'):
  if k==35:shift+=.0127;dx+=.003
  elif k==9:shift+=.008
  elif k==4 and s>0:shift+=.0065
  elif k==13 and s<0:shift+=.009
  elif k==3:shift+=.006
 if k==17 and 'company' in sc().get('Variant','').split('+'):
  # Older pupils wear a full belt above a shorter waist.
  dx+=.0158*H
  shift+=H*(.016+.0032*step(sample.y/H,-.011,-.098))
 clearance=hand.get('thumb_clearance',0.)
 shift+=.0146*clearance
 if 'breakaway' in sc().get('Variant','').split('+'):
  if military and s<0:shift+=.0047
  if k==15 and s<0:shift+=.005
  if k==13:shift+=.0039;dx+=.0017
 sling=k==12 and 'sling' in sc().get('Variant','').split('+')
 if sling:
  # The scout's saber is canted across the leading edge of the left hip.
  # Ease around the mount and release the wrist beyond either end of the belt.
  cross=step(sample.y/H,-.156,-.079)*step(sample.y/H,.085,.009)
  shift+=(.011+.0166*cross if s>0 else .007+.0078*cross)
  dx+=.0026+.0047*cross if s>0 else .0027
  if s>0:
   # The flared cuff travels behind the hand, highest over the emitter.
   above=step(sample.y/H,-.146,-.099)*step(sample.y/H,-.046,-.097)
   shift+=.007*above
   dx+=.0023*above
 # Ease the trailing glove toward the thigh. The bracer lip, not the
 # fingers, is the limiting contact. Each interval is a continuous pass
 # at the belt, measured on the animated mesh in the high hall.
 skim=large and 'pockets' in sc().get('Variant','').split('+')
 if skim:
  if k==15 and s<0:
   q=.25+.74*(step(f,2,12)*step(f,26,18)+step(f,31,41)*step(f,52,44)+
      step(f,57,65)*step(f,82,72)+step(f,87,97)*step(f,109,98)+step(f,111,121)*step(f,138,129))
   q*=step(f,146,137)
  elif k==15:
   q=.23+.77*(step(f,18,29)*step(f,48,39)+step(f,79,90)*step(f,104,95)+
      step(f,105,112)*step(f,121,115)+step(f,131,140))
  elif s<0:
   q=.31+.69*(step(f,3,12)*step(f,79,73)+step(f,84,94)*step(f,107,96)+step(f,111,122)*step(f,136,130))
  else:
   q=.38+.62*(step(f,13,22)*step(f,33,26)+step(f,41,48)*step(f,61,52)+step(f,72,80))
  if 'keel' in sc().get('Variant','').split('+'):
   # At the front of the hip there is no belt in the path of the hand.
   # Keep the wrist on the near sagittal arc, not hooked over the pouch.
   if s<0:
    t=step(sample.y/H,-.046,-.132)
    q*=1.-.74*t
    shift+=.0048*t
   else:
    t=step(sample.y/H,-.069,-.149)
    q*=1.-.43*t
  shift-=.003+.019*q
  dx-=.0033*q
  allowance=q
 if k in (29,30) and 'fulcrum' in sc().get('Variant','').split('+'):
  # The ordinary field harness has no hip holster or pauldron tab.
  # Unload the deltoid and let the knuckles fall back in front of the
  # pouch. On the stairs, a raised knee still needs the old wrist arc.
  if a.name=='Kite':
   dx-=.0059+.00065*w
  else:
   dx-=.0148+.0026*w-.0015*u
   at=sample.y/H
   near=step(at,-.082,-.046)*step(at,.062,.027)
   shift-=.0207-.0109*near-.0027*u
 if glance:
  # The small case catches the inside of the left wrist first.
  dx-=(.0197 if s<0 else .0141)*rest
  shift-=(.0235 if s<0 else .0082)*rest
  if 'defer' in angles:
   if s<0:
    shift+=.05*check-.016*withdraw
    dx+=.009*check
   else:
    shift-=.0104*rest
    dx-=.0042*rest
   if 'sidefold' in angles:
    if s>0:
     # As the pelvis finishes the turn the left elbow rounds the
     # binding. Keep the wrist down, beside the pleat.
     draw=step(f,74.,93.)
     dx+=.0156*draw
     shift+=.0047*draw
     if 'slack' in angles:
      dx+=.0032*draw
      shift+=.0018*draw
    else:
     dx-=.0108*check
     shift-=.0162*check
 dx=max(-.013,min(la*.34,dx))
 dy=shift-dx
 limit=.418 if ('phrase' in sc().get('Variant','').split('+') and child) else .36
 if dy>lb*limit:dx+=dy-lb*limit;dy=shift-dx
 # Small keep-out at the mouth of the training belt. Once the
 # knuckles have passed the buckle the forearm falls back toward the
 # hip. Do not redirect the upper arm or disturb the pendulum timing.
 pocket=a.child and k in (0,13,20) and 'pocket' in sc().get('Variant','').split('+')
 if pocket:
  at=sample.y/H
  crook=step(at,-.162,-.068)*step(at,.059,-.028)
  reachin=(.0126-.0117*crook) if hand.get('grip') else (.0192-.0095*crook)
  if 'reed' in sc().get('Variant','').split('+'):
   # The short hilt leads by a few degrees. In the free hand the
   # little finger trails behind the body and returns more softly.
   reachin+=(.0093-.0019*behind if hand.get('grip') else .0111+.0013*u)
   if 'tang' in sc().get('Variant','').split('+') and hand.get('grip') and not k:
    # The short round pommel swings past a split skirt instead of the
    # flat school tabard. Let it pass just outside that softer layer.
    reachin-=.00895
    if 'scallop' in sc().get('Variant','').split('+'):
     # A second bulge left by the forward knee. At the apex the
     # radially turned grip travels 8 mm outside the wrap.
     reachin-=.00685*(.64+.36*crook)
  dy-=H*reachin
 wu=sqrt(max(.0001,la*la-dx*dx))
 wl=sqrt(max(.0001,lb*lb-dy*dy))
 U=V((s*dx,wu*sin(phi),-wu*cos(phi)))
 L=V((s*dy,wl*sin(psi),-wl*cos(psi)))
 lead=V(hand.get('lift',(0.,0.,0.)))
 goal=start+lead
 if weight:
  # Blend directions on the sphere. Blending wrist positions alone
  # would add a spurious bend whenever the endpoints are far apart.
  U=U.normalized().slerp((elbow-goal).normalized(),weight)*la
  L=L.normalized().slerp((wrist-elbow).normalized(),weight)*lb
  calm=calm.lerp(goal,weight)
 upper=calm+U
 tip=upper+L
 if hand.get('grip'):return calm,upper,tip,hand
 if 'cushion' in hand:
  p,q,t=hand['cushion'];upper=calm+p*la;tip=upper+q*lb;hand['rotation']=t
 elif 'capture_arc' in hand:
  hand['capture_arc'].extend([(upper-calm).normalized(),(tip-upper).normalized()])
 g=dict(hand)
 def blend(attr,p):
  p=V(p).normalized()
  if weight:p=p.slerp(V(g.get(attr,p)).normalized(),weight)
  g[attr]=p
 lag=s*mark*cos(apex-.651)
 sweepin=(-.081 if tender else -.062) if gird and large else .035
 if 'ferrulefit' in sc().get('Variant','').split('+') and k==14:sweepin=-.029
 if 'gore' in sc().get('Variant','').split('+') and k==35:sweepin=.094
 if 'balance' in sc().get('Variant','').split('+') and not k and not child:sweepin=.101
 closehand=(large or military or k in (12,18)) and 'purl' in sc().get('Variant','').split('+')
 if closehand:
  sweepin=.047 if k==15 else .038 if k==14 else .096 if k==18 else .052
 if pocket:
  sweepin=.095-.017*lag
  if 'reed' in sc().get('Variant','').split('+'):sweepin=.033-.043*lag
 if skim:sweepin-=(.092-.042*allowance)
 if sling:sweepin+=.052+.027*cross
 blend('fingers',(s*(sweepin+.115*clearance+.056*lag),.52*sin(psi)+.157*lag-.037,-1.))
 blend('thumb',(s*((-.196+.082*w) if closehand else (-.113+.111*w)),-1.,.099-.072*lag))
 closed=(.269 if large else .202)+.037*v+.018*slip
 relax=(closed,closed-.046,closed+.027,closed+.092,closed+.136)
 if closehand:
  # Relax the glove from its neutral sculpt. The underlying metacarpals
  # have a spread of their own; the little finger rests by its neighbour.
  grip=.014*v+.011*slip+.014*s*w+.015*(k==14)+.011*military-.012*(k==12)
  relax=tuple(q+grip for q in (.019,.052,.112,.165,.2))
  default=[(3.33-i)*.823-3.22*(0,0,0,.044,.278,1.)[i] for i in (2,3,4,5)]
  g['fan']=tuple(lerp(q,y,weight) for q,y in zip((14.3,-4.83,-17.1,-27.9),g.get('fan',default)))
  g['opposition']=tuple(lerp(q,y,weight) for q,y in zip((8.41,22.2-12.*grip),g.get('opposition',(0.,0.))))
  if large and 'resting' in sc().get('Variant','').split('+'):
   # The glove on the heavier forearm recovers later. Carry the extra
   # pressure in the last joints, easing it out before an authored cue.
   load=step(f,27.,54.)*step(f,114.,84.) if k==15 else step(f,73.,100.)*step(f,139.,116.)
   rigid=1. if k==15 and s<0 else 0.
   push=.047*rigid+.014*(k==14 and s>0)+.027*load+.016*lag
   relax=tuple(b+grip+push*q for b,q in zip((.012,.076,.137,.161,.218),(.13,1.,.87,.69,.52)))
   g['palmar_arc']=(1.-weight)*(5.97+.17*rigid-.81*lag)
   g['thumb_flex']=tuple(lerp(q,y,weight) for q,y in zip((.041+.007*rigid,.131+.118*rigid),g.get('thumb_flex',(0.,0.))))
   if 'carpus' in sc().get('Variant','').split('+'):
    # Roll the thumb slightly towards the body on the plated side,
    # leading with the little finger as the elbow swings forwards.
    yaw=-.406+.069*lag+.064*v if rigid else -.092+.073*lag if k==15 else -.088+.027*w
    thumb=g['thumb']
    g['thumb']=(thumb+V((s*yaw*(1.-weight),0.,0.))).normalized()
    relax=tuple(z+y*(.69+.31*rigid) for z,y in zip(relax,(0.,.009,.028,.065,.052)))
   if 'counterturn' in sc().get('Variant','').split('+'):
    # On the plated side the back of the hand still faces the key as
    # the arm recedes. Keep the two silhouettes apart at passing.
    yaw=(.23+.089*lag+.027*load) if rigid else .029-.014*lag
    thumb=g['thumb']
    g['thumb']=(thumb+V((s*yaw*(1.-weight),0.,0.))).normalized()
 if pocket:
  # Let the interphalangeal joints unroll from the broad holding
  # pose. The thumb adducts at passing. No change to grip fingers.
  bend=.025*v+.012*w
  relax=tuple(x+bend for x in (.123,.109,.166,.216,.254))
  opp=(5.7,13.+2.1*crook)
  if 'reed' in sc().get('Variant','').split('+'):
   relax=tuple(x+bend for x in (.108,.082,.135,.184,.226))
   opp=(9.4,21.-1.79*w)
  g['opposition']=tuple(lerp(x,y,weight) for x,y in zip(opp,g.get('opposition',(0.,0.))))
  default=[(3.33-i)*1.158-3.22*(0,0,0,.044,.278,1.)[i] for i in (2,3,4,5)]
  g['fan']=tuple(lerp(x,y,weight) for x,y in zip((10.8,-3.63,-14.7,-23.1),g.get('fan',default)))
 if glance and rest:
  collect=step(f,69.,84.)*(1.-step(f,84.,98.))
  if s>0:collect*=.21
  relax=tuple(x*(1.-rest)+rest*(z+y*collect) for x,z,y in zip(relax,
    (.088,.13,.181,.236,.287),(-.02,-.041,-.022,.014,.034)))
  g['thumb']=(g['thumb']+V((-s*.132*rest,0.,-.067*rest))).normalized()
  g['palmar_arc']=4.74*rest
  if 'sidefold' in angles:
   g['opposition']=(6.71*rest,15.1*rest)
   g['thumb_flex']=(.066*rest,.17*rest)
   g['fan']=tuple(lerp(m,n,rest) for m,n in zip((1.546,.23,-1.668,-5.133),(4.82,-2.74,-8.97,-15.06)))
  if s<0 and 'defer' in angles:
   g['fingers']=g['fingers'].lerp(V((-.081,-.651,-.754)),.71*check-.377*withdraw).normalized()
 old=g.get('curl',relax)
 if isinstance(old,(float,int)):old=[old]*5
 g['curl']=tuple(lerp(x,y,weight) for x,y in zip(relax,old))
 g['spread']=lerp(.823 if large else 1.158,g.get('spread',1.),weight)
 g['adduct']=lerp(3.22,g.get('adduct',2.62),weight)
 return calm,upper,tip,g

def continuity(a,takes):
 """Filter the direction of the humerus, forearm and hand separately.
 No lag in cue timing. Reconstruct with the measured length of each bone.
 The proposed trajectory is sampled before cloth fitting or key insertion."""
 motion={}
 for f,q in takes:
  candidates=[]
  for side,g in (q.get('arms') or {}).items():
   if 'stride_arc' in g and not g.get('grip'):
    candidates.append((side,g));g['capture_arc']=[]
  if not candidates:continue
  D=a.solve(**{k:v for k,v in q.items() if k not in ('root','yaw','express')})
  for side,g in candidates:
   direct=g.pop('capture_arc')
   if not direct:continue
   mat=D['Palm.'+side].to_quaternion()@a.palms[side]
   motion[f,side]=(*direct,mat.normalized(),g)
 for (f,side),(u,v,r,g) in motion.items():
  if a.edition==15 and side=='L' and f<11:continue
  power=step(f,10.,18.) if a.edition==15 and side=='L' else 1.
  amount=g.get('acting',0.)
  width=lerp(.841,1.658 if a.edition!=4 else 1.401,step(amount,0.,.162))
  total=0.
  for j in (0,-1,1,-2,2,-3,3,-4,4):
   pair=motion.get((f+j,side))
   if not pair:continue
   weight=math.exp(-.5*(j/width)**2)*(power if j else 1.)
   total+=weight;t=weight/total;d,e,h,_=pair
   u=u.slerp(d,t);v=v.slerp(e,t);r=r.slerp(h,t)
  g['cushion']=(u.normalized(),v.normalized(),r.normalized()@a.palms[side].inverted())

