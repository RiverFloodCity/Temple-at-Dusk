"""Independent responses on the flight line. Eyelines to two different entrances."""
from cast.exchange import *
def sign(a,q,f):
 # The band on the visitor's head shifts first, the near hand follows.
 k=step(f,133.,156.)*step(f,186.,164.)
 u=step(f,147.,166.)*step(f,195.,172.)
 x,y,z=q['chest'];q['chest']=(x+.7,y-.44,z-8.17*k)
 q['head']=(-1.85+5.28*pulse(f,164,9.3),-.22-4.67*k,-33.2*k+18.21*step(f,167.,190.))
 glance(a,q,(3.691,1.71,1.681),step(f,125.,146.)*step(f,170.,156.),.53)
 glance(a,q,(9.827,-14.779,1.836),step(f,165.,179.),.693)
 q['express']=facecue(f,[32,109,162],.10+.376*step(f,131.,153.)*step(f,193.,166.),.127*k,.111+.176*pulse(f,159,12),.015)
 if 'recognition' in sc().get('Variant','').split('+'):
  from cast.watch import recognition
  recognition(a,q,f)
 q['arms']={S:dict(v) for S,v in q['arms'].items()}
 ar=q['arms']['R'];swing=dict(ar)
 ar.update(at=patch(ar['at'],a.H*V((-.165,-.181,.697)),u),
   pole=patch(ar['pole'],(-.681,.471,-.791),u),fingers=patch(ar['fingers'],(-.446,-.41,.737),u),
   thumb=patch(ar['thumb'],(-.17,-.97,-.362),u),fan=(6.93*u,2.17*u,-.77*u,-3.806*u),
   curl=patch(ar['curl'],(.217,.089,.116,.194,.262),u))
 if 'shoulders' in sc().get('Variant','').split('+'):
  # Change the angle of the palm through the gesture. The edge-on profile
  # should not recur at the apex of the wave.
  ar.update(fingers=patch(ar['fingers'],(.316,-.156,.935),u),
        thumb=patch(ar['thumb'],(-.861,-.451,.091),u),
        at=patch(ar['at'],a.H*V((-.144,-.229,.72)),u),
        fan=(7.718*u,2.4*u,-2.108*u,-5.71*u),spread=1.-.142*u)
 if 'window' in sc().get('Variant','').split('+'):
  # Trace an arc outside the shoulder silhouette then turn the palm out.
  m=step(f,151.,165.)*step(f,187.,174.)
  ar.update(at=patch(ar['at'],a.H*V((-.187,-.208,.742)),u),
    thumb=patch(ar['thumb'],(-.961,-.06,.089),m),fingers=patch(ar['fingers'],(.049,-.29,.950),u),
    fan=(9.23*u,2.61*u,-2.47*u,-6.518*u),opposition=(-7.723*m,6.22*m),curl=patch(ar['curl'],(.133,.069,.102,.15,.224),m))
 if 'ferrule' in sc().get('Variant','').split('+'):
  from cast.rig import frame2
  # Spherical interpolation through a leading thumb, never interpolate
  # a pair of opposing directions through zero at the middle of the arc.
  k=step(f,144.4,164.1)*step(f,196.7,171.3)
  first=frame2(swing['thumb'],swing['fingers'])
  middle=frame2((.734,-.049,.781),(-.284,-1.,.045))
  last=frame2((.948,-.482,.11),(.112,-.257,.972))
  M=first.slerp(middle,k).slerp(middle.slerp(last,k),k)
  a0=V(swing['at']);elbow=V((-.227,-.246,.583))*a.H;b0=a.H*V((-.192,-.207,.744))
  ar.update(at=a0.lerp(elbow,k).lerp(elbow.lerp(b0,k),k),
   pole=patch(swing['pole'],(-.536,.314,-.974),k),thumb=M@X,fingers=M@Y,
   fan=(9.114*k,2.72*k,-1.92*k,-7.14*k),opposition=(-4.43*k,7.812*k),
   curl=patch(swing['curl'],(.117,.049,.089,.142,.206),k))
 if 'stride_arc' in ar:ar['acting']=k if 'ferrule' in sc().get('Variant','').split('+') else u
 q['arms']['L']['at']+=a.H*V((.0081,-.011,.002))
def passed(a,q,f,j):
 rex=j==27
 pose=q['arms']
 # Chest absorbs the turn. Avoid the identical shift of both hips.
 route=([(1,-9.4),(36,-22.),(63,-32.67),(92,-55.3),(109,-56.2),(137,27.86),(146,32.79),(171,25.9),(191,-11.8)] if rex else
        [(1,28.),(39,17.82),(79,-22.34),(111,-25.91),(124,-27.84),(149,32.14),(161,58.69),(184,39.52),(192,35.29)])
 greeting=not rex and 'recognition' in sc().get('Variant','').split('+')
 if greeting:
  route=[(1,2.),(39,-8.3),(79,-48.1),(105,-52.4),(112,-49.7),(122,-31.1),
         (131,3.6),(140,48.61),(146,69.6),(149,75.28),(152,74.04),(158,63.17),
         (166,48.73),(178,35.75),(192,26.44)]
 z=cue(f,route,not greeting)
 if greeting:
  # Keep angular velocity continuous as the helmet picks up the walker.
  z=sum(cue(f+k,route,False)*w for k,w in zip((-4,-2,0,2,4),(.067,.246,.374,.246,.067)))
 down=pulse(f,89.4 if rex else 79.21,31.3)
 carry=step(f,97 if rex else 111,141 if rex else 156)
 lean=step(f,74,96)*step(f,144,107) if rex else step(f,122,156)*step(f,193,171)
 nod=pulse(f,149 if rex else 172,9.76 if rex else 13.11)
 if greeting:
  nod=pulse(f,161.2,9.69)
  carry=step(f,116,144)
 q['head']=(1.19+14.44*down+9.249*nod-2.15*carry,(-2.13 if rex else 2.376)*carry,z*.718)
 q['chest']=(1.4+2.098*nod,-1.36 if rex else 1.01,z*.282)
 if greeting:
  x,y,r=q['head']
  q['head']=(x+3.37*carry,y,r)
 q['pelvis']=V((-.009+.028*lean if rex else .012-.029*lean,-.004,.02131-.00152*lean))
 q['hip']=(.361,-1.246+1.321*lean if rex else -.08-.64*lean,z*.112)
 # Indicate the threshold, with two fingers open; Cody sees her pass.
 for s,k in SIDES:
  a0=dict(at=V((s*(.337+(.018 if rex else -.021)*s),-.118+.051*s*(1. if rex else -.68),.967+.061*lean-.012*s)),
    pole=(s*.51,.61,-1.),thumb=(-s*.17,-1.,.271),fingers=(-s*.151,-.213,-1.),curl=(.245,.257,.314,.382,.413))
  if rex and s<0:
   w=step(f,103.,134.)*step(f,167.,142.)
   a0.update(at=patch(a0['at'],V((-.444,-.391,1.158)),w),pole=patch(a0['pole'],(-.73,.617,-.863),w),
    fingers=patch(a0['fingers'],(-.313,-.919,.231),w),thumb=patch(a0['thumb'],(.61,.034,.571),w),
    curl=patch(a0['curl'],(.312,.111,.197,.383,.412),w),fan=(5.11*w,.691*w,-1.27*w,-1.62*w))
  if not rex and s>0:
   w=step(f,81.,128.)*step(f,173.,148.)
   a0.update(at=patch(a0['at'],V((.264,-.239,1.116)),w),pole=patch(a0['pole'],(.76,.644,-.813),w),
    fingers=patch(a0['fingers'],(-.717,-.441,-.6),w),thumb=patch(a0['thumb'],(-.719,-.021,.719),w),
    curl=patch(a0['curl'],(.315,.251,.269,.408,.456),w))
  if 'shoulders' in sc().get('Variant','').split('+'):
   # Feet and helmet keep their marks. Lead the elbow and follow with a
   # little drag at the wrist as the thorax turns under the pauldron.
   R=qq(Z,z*.394)
   for field,t in [('at',.87),('pole',1.),('fingers',.91),('thumb',.91)]:
    a0[field]=qq(Z,z*.394*t)@V(a0[field])
   ext=0.
   if s<0 and 'stride' in sc().get('Variant','').split('+'):
    ext=.0132*step(f,145.,157.)*step(f,192.,173.) if not rex else .0038*step(f,107.,125.)*step(f,159.,141.)
   a0['lift']=R@V((s*(.005+.004*lean+ext),.17*ext,-.00172))
  if 'purl' in sc().get('Variant','').split('+'):
   # Preserve the two-finger indication and the glance down at the belt.
   # Off duty the armoured palms are half open with separate drags.
   g=w if (rex and s<0 or not rex and s>0) else 0.
   breath=.016*lean-.012*s*down+.017*(not rex)
   delta=(.024,.064,.119,.176,.21)
   a0['curl']=tuple(lerp(x+breath,y,g) for x,y in zip(delta,a0['curl']))
   a0['opposition']=(8.15*(1-g),21.19*(1-g))
   b0=(11.95,-4.61,-16.91,-26.74)
   b1=a0.get('fan',(1.22,.29,-.66,-1.73))
   a0['fan']=tuple(lerp(x,y,g) for x,y in zip(b0,b1))
   a0['fingers']=V(a0['fingers']).lerp(qq(Z,z*.324)@V((s*.012,-.176-.129*s*lean,-1.)),1.-g)
   if 'watch' in sc().get('Variant','').split('+'):
    from cast.watch import settle
    settle(a,a0,s,f,z,down,lean,g)
  pose[k]=a0
 if 'shoulders' in sc().get('Variant','').split('+'):
  x,y,z=q['head']
  q['head']=(x-(9.5 if rex else 5.93)*down-2.9*nod,y,z)
def lantern(co,panel):
 for n,p,q,w,h,v,col,d in [
 ('Sun leaf',(6.284,6.38,2.344),(1.704,1.124,1.624),1.881,2.772,518.,'#ffca87',108),
 ('Sun on the wing',(-1.783,3.026,2.991),(-1.317,-.774,.8),1.263,.688,151.,'#ffb968',83),
 ('Return from waterworks',(-2.721,-3.664,3.19),(2.766,1.722,1.776),3.51,1.994,168.,'#a4c7ff',121),
 ('Access hatch',(-2.444,-1.382,1.919),(-.738,2.112,1.511),1.34,.838,43.,'#ffd699',72),
 ('Gilt spar',(6.854,-2.641,2.446),(4.389,1.123,1.367),1.863,1.741,101.,'#ffcc98',93),
 ('Under the cabin',(1.623,-2.073,2.109),(4.381,-.116,1.563),1.221,.943,58.,'#98c2f7',76),
 ('A cool edge',(4.144,4.327,2.262),(3.047,1.114,1.51),1.426,.823,113.,'#b2c9ff',112)]:
  if 'window' in sc().get('Variant','').split('+'):
   if n=='Under the cabin':v*=.317;col='#c1d6ec';p=(1.033,-1.688,2.48);w*=1.41
   if n=='Gilt spar':v*=1.21;col='#ffb869';p=(6.883,-1.63,2.619);w*=.821
   if n=='A cool edge':v*=.71;col='#f5caa4'
   if n=='Sun leaf':v*=.819
  if 'gloria' in sc().get('Variant','').split('+'):
   if n=='A cool edge':v*=.8
   if n=='Gilt spar':v*=.705
   if n=='Under the cabin':v*=.715
  panel(co,n,p,q,w,h,v,col,d,.821)
 if 'gloria' in sc().get('Variant','').split('+'):
  # Reflected light at eye level, as the visitor catches the open door
  # and crosses back into the shadow of the maintenance equipment.
  half='sickle' in sc().get('Variant','').split('+')
  panel(co,'Threshold • white return',(5.94,-2.371,1.938),(4.63,.16,1.654),1.021,.47,9.41 if half else 46.1,'#ffcda4',52.,1.197)
  panel(co,'Threshold • narrow skylight',(3.101,2.855,3.527),(4.65,.082,1.48),1.625,.47,59.4 if half else 248.8,'#ffb469',29. if half else 49.,.947)
  panel(co,'Threshold • beacon reflected',(4.285,-3.154,1.959),(4.66,-.219,1.618),.24,.123,1.23 if half else 4.79,'#ffead3',49.,1.14)
  panel(co,'Ramp • daylight from above',(4.14,3.438,4.536),(5.026,.938,1.966),1.906,1.68,27.4 if half else 202.82,'#ffe2a8',40. if half else 54.,.94)

