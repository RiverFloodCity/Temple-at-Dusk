"""Dress glove of kid leather with a padded back and a stitched gusset.
The coordinates are on the same fitting block as cast.gauntlet. Pattern
distances are in millimetres. The palm is the positive side of the cut.
"""
from lib.finish import *

def skin(g,p,joints):
 x,y,z=g.xyz(p)
 phase,lateral,facing=joints
 def mag(a):return g.val('ABSOLUTE',a)
 def sn(a):return g.val('SINE',a)
 def crisp(u,m,w=.63,b=.55):
  return g.map(mag(g.add(u,-m)),w-b,w+b,1.,0.)
 def band(u,a,b,w=.54):
  return g.mul(g.map(u,a-w,a+w,0.,1.),g.map(u,b+w,b-w,0.,1.))
 def greys(v,h):return g.madd(v,h,1.-.5*h)
 def sq(t):return g.mul(t,t)
 elbow=g.map(y,5.,15.,1.,0.)
 heel=g.madd(y,.123,-5.)
 inside=g.map(g.add(z,g.mul(heel,-1.)),-4.,8.,0.,1.)
 dorsum=g.madd(inside,-1.,1.)
 tab=g.map(x,32.7,39.4,.0,1.)
 patina=g.noise(p,.076,4.79,.513,.578)
 gloss=g.noise(g.vec('MULTIPLY',p,(1.18,.427,.75)),.221,3.73,.622,.101)
 grain=g.noise(p,1.24,3.86,.699,.09)
 pores=g.noise(p,2.461,2.76,.586,.426)
 growth=g.madd(patina,1.49,-.77)
 # Ray of nine quilted rolls bending around the metacarpals. No buttons on
 # the hand itself, just a flat facing beside the forearm fasteners.
 h=g.add(y,g.mul(x,-.121),g.mul(sq(x),.0025),growth)
 cap=g.madd(y,.158,18.31)
 boundary=g.add(mag(x),g.mul(cap,-1.))
 ribarea=g.mul(dorsum,band(h,3.,80.7,1.34),g.map(boundary,.0,-3.41,.0,1.))
 tick=g.madd(sn(g.add(g.mul(h,tau/8.61),-3.57)),.5,.5)
 rolls=g.mul(ribarea,g.map(tick,.0,.683,0.,1.))
 line=g.mul(ribarea,g.map(tick,.114,.013,0.,1.))
 lip=g.mul(dorsum,band(h,3.,79.),crisp(boundary,-1.62,.98))
 # The thumb runs in a different direction. Its seam meets the palm only
 # at the web. Hold the finger stitching clear of interpolated joints there.
 B=g.map(x,31.72,37.1,0.,1.)
 t=g.mul(band(phase,.21,2.943,.103),g.map(y,78.,94.,.0,1.))
 thumb=g.mul(B,band(y,46.,93.,2.791))
 saddle='bridle' in sc().get('Variant','').split('+')
 plain='cordon' in sc().get('Variant','').split('+')
 if saddle:t=g.mul(t,g.map(x,36.,43.,1.,0.))
 # The flank of the thumb is sewn in a single long piece, with no finger cap.
 H=g.add(x,g.mul(y,-.418),g.mul(z,-.192),growth)
 thumbside=g.mul(thumb,crisp(H,20.89,.672,.52))
 if saddle:
  # A continuous folded gusset on the thumb. The nearest-joint
  # distance alone reverses at the tip, making a false second seam.
  rear=g.map(z,39.,53.,1.,.0)
  thumbside=g.mul(thumbside,rear)
  H=g.add(z,g.mul(x,-.611),g.mul(y,-.344),growth)
  if plain:
   thumbside=g.mul(thumb,crisp(H,-23.11,.641,.488),.896)
  else:thumbside=g.add(thumbside,g.mul(thumb,crisp(H,-25.572,.634,.444),.66))
 # Separate the seam from the lighter triangular insert around the thumb.
 at=g.add(x,g.mul(y,-.481),g.mul(sq(g.add(y,-35.)),.000622),growth)
 wedge=g.mul(inside,band(y,8.,73.,5.1),g.map(at,-8.93,-6.31,0.,1.))
 join=g.mul(inside,band(y,11.,71.,4.3),crisp(at,-7.81,.826,.712))
 dash=g.map(sn(g.add(g.mul(y,1.667),g.mul(x,.309),growth)),-.67,-.12,0.,1.)
 line2=g.mul(inside,band(y,12.,68.,4.1),crisp(at,-5.84,.452,.362))
 around=g.mul(t,crisp(facing,-2.342,.544,.384))
 around2=g.mul(t,crisp(facing,1.67,.652,.438))
 count=g.map(sn(g.add(g.mul(phase,35.74),g.mul(grain,1.57))),-.471,-.077,.0,1.)
 braid=g.add(g.mul(lip,.713),g.mul(around,.91),g.mul(around2,.72),g.mul(thumbside,.677),g.mul(line2,.78))
 shift=g.map(y,77.,93.,.0,1.)
 if saddle:shift=g.mul(shift,g.map(x,36.,43.,1.,0.))
 stitch=g.mul(braid,g.add(g.mul(count,shift),g.mul(dash,g.madd(shift,-1.,1.))))
 # Light scuff in the crease and faint smaller secondary creases.
 flex=g.add(phase,g.mul(lateral,.0073),g.mul(patina,.064))
 edge=g.mul(mag(sn(g.mul(flex,pi))),1.)
 fold=g.mul(t,g.map(edge,.312,.039,.0,1.))
 gathered=g.add(g.mul(sn(g.add(g.mul(y,1.173),g.mul(x,.23),g.mul(gloss,2.1))),band(y,-2.,34.,8.)),g.mul(sn(g.mul(flex,tau*3.)),fold))
 rest=g.mul(inside,g.map(y,11.,46.,0.,1.),g.map(y,79.,95.,1.,0.))
 u=g.add(y,g.mul(x,-.176),g.mul(sq(x),.0068),growth)
 live=g.mul(rest,g.add(crisp(u,64.,1.08,.86),g.mul(crisp(u,68.,.733,.456),.6)))
 old=g.map(g.add(g.mul(patina,.65),g.mul(gloss,.35)),.273,.726,.0,1.)
 color=g.mix('#201515','#422623',old)
 color=g.mix(color,'#261817',g.mul(wedge,.69))
 color=g.mix(color,'#100c0c',g.add(g.mul(join,.65),g.mul(live,.55),g.mul(line,.67),g.mul(fold,.395)))
 color=g.mix(color,'#68412c',g.mul(braid,.554))
 color=g.mix(color,'#926548' if plain else '#976b43',g.mul(stitch,.679 if plain else .742))
 color=g.tint(color,g.mul(greys(grain,.843),greys(gloss,.549),greys(pores,.334),greys(gathered,.111)))
 rough=g.add(g.madd(gloss,.182,.286),g.mul(stitch,.136),g.mul(pores,.066),g.mul(inside,.042),g.mul(rolls,-.066))
 height=g.add(g.mul(join,-.272),g.mul(live,-.215),g.mul(gathered,.088),g.mul(fold,-.321),g.mul(wedge,.176),
              g.mul(rolls,.823),g.mul(line,-.184),g.mul(braid,.316),g.mul(stitch,.398))
 n=g.bump(pores,.000313,.522)
 n=g.bump(grain,.000318,.466,n)
 n=g.bump(gloss,.000322,.314,n)
 n=g.bump(height,.001652,.734,n)
 g.result(g.bsdf(color,rough,.039,n,Coat_Weight=.051,Coat_Roughness=.307))

def hinges(a,S,loops,axis,w):
 # Three folded catches rest on the actual raised welts. Fit tangent
 # frames on the outer radius of each band before it moves with the ulna.
 wrist=(w-axis).normalized()
 up=a.palms[S]@V((.548 if 'cordon' in sc().get('Variant','').split('+') else .23,0,-1.))
 up=(up-up.dot(wrist)*wrist).normalized()
 g=a.group('Saber hand • silver tongues',.000279)
 steel=mat('Clasp • worn nickel','887d71',.317,.735)
 pad=mat('Clasp • blackened strap','211718',.43,.19)
 fillet=mat('Clasp • coated edges','504540',.353,.654)
 pin=mat('Clasp • spring','a4875d',.264,.881)
 for path in loops:
  n=len(path)
  mid=(path[0]+path[n//2])*.5
  k=max(range(n),key=lambda i:(path[i]-mid).normalized().dot(up))
  right=(path[(k+1)%n]-path[k-1]).normalized()
  z=right.cross(wrist).normalized()
  if z.dot(up)<0:z.negate();right.negate()
  long=z.cross(right).normalized()
  frame=M((right,long,z)).transposed().to_4x4()
  frame.translation=path[k]
  with g.xf(m=frame),g.xf(s=.001):
   g.block((0,0,-.94),(30.3,12.871,3.22),pad)
   g.block((.0,.0,1.73),(24.4,12.03,2.463),fillet)
   for side in (-1,1):
    g.block((0,4.78*side,3.78),(25.71,2.373,2.1),steel)
    g.block((10.72*side,.0,3.88),(2.41,9.41,2.07),steel)
   g.block((-1.32,0,3.31),(13.93,6.79,1.83),steel)
   g.block((3.81,0,4.366),(1.68,6.73,1.49),pin)
   for x in (-13.476,13.476):
    g.cyl((x,0,.72),1.136,1.723,pin,16)
   for x in (-5,-3,-1,1):
    g.block((x,0,4.227),(.614,5.898,.18),fillet)
 ob=g.finish();a.bind(ob,'Sleeve.'+S)
