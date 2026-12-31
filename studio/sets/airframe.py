"""The Courier. Removable fairings and a pressure seal in an elliptical tail.
Coordinates are local to the ship. X forward, Z up."""
from lib.finish import *
BODY=[(-18,.22,3.3,1.5),(-15,.4,5.5,3.31),(-10,.17,6.3,3.67),(-1,.1,5.36,3.08),(8,.3,4.21,2.63),(14,.66,2.85,1.89),(18,1.,1.57,1.4),(20,1.1,.55,.69)]
CANOPY=[(-9,2,3.3,.56),(-3,2.91,3.84,1.81),(5,2.97,3.1,1.62),(8,2.43,1.63,.73)]
def skin(col,rough,metal,tag,air):
 name='Airmail • '+tag
 if name in db.materials:return db.materials[name]
 m,g=startmat(name,col,rough,metal)
 p=g.node('TexCoord').outputs['Object']
 bright=g.noise(p,1.41,4,.667,.315)
 pits=g.noise(p,7.83,2,.66)
 wave=g.noise(g.vec('MULTIPLY',p,(.47,1.4,1.386)),1.124,3,.554)
 gloss=g.add(g.madd(pits,.138,-.066),g.madd(wave,.254,rough-.124))
 diff=g.tint(col,g.add(g.madd(bright,.481,.323),g.mul(.781,pits)))
 n=g.bump(pits,.0068,.463)
 n=g.bump(wave,.064,.748,n)
 g.result(g.bsdf(diff,gloss,metal,n,Coat_Weight=.231,Coat_Roughness=gloss,Anisotropic=.19))
 if air:air.apply(m)
 return m

def fairings(co,parts,air):
 cream0,steel0,rust0,black,gold0,gun,blue,light,red,amber=parts
 trim=skin('#d8ad77',.254,.813,'Streak',air)
 pearl=skin('#d7c49e',.326,.404,'Buttercream',air)
 aluminium=skin('#afadb3',.269,.873,'Hammer tone',air)
 pewter=skin('#696773',.33,.748,'Trim',air)
 russet=skin('#b24a2b',.35,.308,'Cinnabar lacquer',air)
 coral=skin('#be6341',.36,.251,'Refit',air)
 zinc=skin('#696c74',.218,.834,'Hinge',air)
 blackish=skin('#292932',.37,.713,'Circuit breaker',air)
 oxide=skin('#934624',.437,.193,'Oxide',air)
 variant=sc().get('Variant','').split('+')
 g=Batch('Parcel service  /  Removable panels',co)
 h=Batch('Parcel service  /  Aft gallery',co,bv=.021,seg=2)
 j=Batch('Parcel service  /  Fluted monocoque',co)
 u=random.Random(9602)
 def surface(x,a,d=0.,rings=BODY):
  for r,R in zip(rings,rings[1:]):
   if R[0]>=x or R==rings[-1]:break
  t=(x-r[0])/(R[0]-r[0])
  z,w,b=[low*(1-t)+hi*t for low,hi in zip(r[1:],R[1:])]
  return (x,(w+d)*cos(a),z+(b+d)*sin(a))
 def overlay(x1,x2,a,b,d,m,n=6,rings=BODY):
  # A skin which follows the curvature of the sub-frame, with a folded return below it.
  pts=[x1]+[x for x,z,w,r in rings if x1+.0001<x<x2-.0001]+[x2]
  angles=np.linspace(a,b,n+1)
  rows=[[surface(x,t,off,rings) for t in angles] for x,off in [(x1,-.047),(x1,d-.012)]+[(x,d) for x in pts]+[(x2,d-.012),(x2,-.047)]]
  g.rows(rows,[blackish,m,m,m,m,m,m,m],wrap=False,sm=True)
  for angle,sign in [(a,True),(b,False)]:
   g.rows([[surface(x,angle,-.047,rings),surface(x,angle,d,rings)] for x in pts],m,wrap=False,rev=sign)
 def strip(x1,x2,angle,width,depth,m,rings=BODY):
  overlay(x1,x2,angle-width,angle+width,depth,m,3,rings)
 # Fuselage. Each row changes roughness, curvature and paint independently.
 stations=[-17.94,-16.477,-15.042,-13.211,-9.947,-7.564,-3.011,-1.15,3.8,6.788,9.4,13.317,14.114,16.821,18.542,19.39]
 for k,(x1,x2) in enumerate(zip(stations,stations[1:])):
  n=14 if k in (0,1,2,3) else 10 if k<12 else 8
  for slot in range(n):
   a=(slot+.032)*tau/n;b=(slot+.968)*tau/n
   t=(a+b)*.5
   if k==0:m=pewter if slot%4 else zinc
   elif k==1:m=[aluminium,zinc,trim,aluminium][slot%4]
   elif k in (4,5,6):m=u.choice([rust0,russet,russet,coral,oxide])
   elif k in (12,13):m=[pewter,blackish,gun][slot%3]
   elif k==14:m=trim
   else:m=u.choice([pearl,pearl,cream0,pearl,cream0,pearl])
   overlay(x1+.023,x2-.023,a,b,u.uniform(.037,.121),m,7)
   if k in (2,3,4,9) and slot%4!=0:
    overlay(x1+.23,x1+.351,t-.108,t+.108,.131,pewter,4)
    if slot%3:overlay(x1+.274,x1+.351,t-.086,t+.004,.162,trim,3)
 for a in (.47,pi-.47):
  for dt,w,col in ((-.086,.016,trim),(0.,.034,pewter),(.089,.021,trim)):
   strip(-14.963,16.423,a+dt,w,.139,col)
 for x in (-17.96,-16.436,-15.163,-14.805,-9.81,6.812,13.145):
  overlay(x-.072,x+.06,.047,pi-.047,.144,aluminium if x>0 or x<-15 else trim,36)
 # Glass and the narrow top rail. Preserve a long dark line through the middle.
 for x1,x2 in zip([-7.21,-4.97,-3.951,-.92,3.22,5.126],[-5.019,-4.083,-1.091,2.921,4.792,6.438]):
  for a,b in [(.531,1.439),(1.71,2.611)]:
   overlay(x1,x2,a,b,.083,black if x1<3 else gun,12,CANOPY)
  for h0,c in [(.883,zinc),(1.57,trim),(2.26,zinc)]:
   strip(x1,x2,h0,.028,.123,c,CANOPY)
 for x,w in [(-7.,.127),(-5,.186),(-3.92,.234),(-.94,.191),(3.1,.207),(5.01,.16)]:
  overlay(x-w*.5,x+w*.5,.137,pi-.137,.167,pewter,34,CANOPY)
 # Tail casting, seen directly at the cut. Folded access doors, datum light, coupler.
 with h.xf((-17.912,0,.226),(0,-pi/2,0)),j.xf((-17.912,0,.226),(0,-pi/2,0)):
  for rx,ry,z,d,m in [(1.471,3.19,.143,.374,aluminium),(1.372,3.023,.358,.134,black),(1.203,2.911,.43,.12,trim),(1.129,2.731,.542,.142,pewter),(.971,2.561,.627,.149,blackish)]:
   j.lathe((0,0,z),[(rx,-d*.5,ry),(rx,d*.5,ry),(rx-.079,d*.5+.01,ry-.074)],m,48,False)
  for s in (-1,1):
   h.block((0,s*1.32,.723),(1.426,1.49,.204),zinc)
   for n in range(7):h.block((.189*(n-3),s*1.395,.833),(.078,1.15,.127),black)
   h.block((.87,s*.887,.688),(.183,1.183,.247),rust0)
   h.block((.884,s*.919,.832),(.09,.787,.072),amber)
   h.block((-.772,s*1.418,.653),(.159,1.06,.263),aluminium)
   for v in (-1,1):
    h.block((v*.338,s*2.213,.698),(.402,.307,.43),pearl)
    h.block((v*.345,s*2.21,.924),(.137,.113,.113),rust0)
  for z,r,d,m in [(.738,.77,.283,aluminium),(.916,.59,.105,blackish),(.988,.437,.112,zinc),(1.117,.326,.174,black)]:
   j.cyl((0,0,z),r,d,m,12,False)
  j.band((0,0,1.177),.202,.24,.109,trim,14,False)
 g.finish()
 h.finish()
 j.finish()


def propulsion(co,parts,air):
 cream,steel,rust,black,gold,gun,blue,light,red,amber=parts
 V0=sc().get('Variant','').split('+')
 quiet='whitelight' in V0
 blue2=emit('Courier • inner wash','#5cc9ff',2.4 if not quiet else 1.52)
 blue3=emit('Courier • iris','#99ecff',7.259 if not quiet else 4.31)
 blue4=emit('Courier • needle','#d6edff',15.26 if not quiet else 11.44)
 for m in (blue2,blue3,blue4):
  if air:air.apply(m)
 read=lambda n:db.materials['Airmail • '+n]
 silver=read('Hammer tone');pewter=read('Trim');char=read('Circuit breaker')
 brass=read('Streak');dove=read('Buttercream');lacquer=read('Cinnabar lacquer')
 h=Batch('Parcel service  /  Induction drum',co)
 g=Batch('Parcel service  /  Folding vanes and ladder',co,bv=.019)
 p=Batch('Parcel service  /  Tails',co)
 for s in (-1,1):
  with h.xf((-13,8.4*s,.82),(0,pi/2,0)),g.xf((-13,8.4*s,.82),(0,pi/2,0)):
   for r,R,z,w,m in [(1.041,1.4,-9.057,.469,pewter),(1.338,1.487,-8.901,.347,brass),(1.386,1.537,-8.622,.28,pewter),(1.564,1.698,-8.314,.342,silver),(1.121,1.36,-9.281,.171,silver),(.944,1.292,-9.43,.193,char),(1.611,1.827,-6.828,.22,silver),(2.101,2.231,-5.711,.186,brass),(2.064,2.267,-4.363,.347,char),(1.996,2.114,.771,.217,silver),(1.916,2.118,1.026,.14,lacquer),(1.77,2.015,2.197,.186,silver),(1.24,1.421,6.337,.161,char)]:
    h.band((0,0,z),r,R,w,m,32,False)
   # Back plate intercepts the three old recess cylinders.
   h.cyl((0,0,-9.354),1.144,.221,char,40,False)
   h.cyl((0,0,-9.478),.886,.117,blue4,40,False)
   h.band((0,0,-9.571),.628,.745,.228,blue3,40,False)
   h.band((0,0,-9.655),.757,.827,.317,char if quiet else blue2,40,False)
   h.band((0,0,-9.653),.836,1.103,.432,blue2,40,False)
   h.band((0,0,-9.734),1.067,1.248,.463,pewter,40,False)
   h.hoop((0,0,-10.012),1.179,.086,brass,40,6)
   for q in range(18):
    a=q*tau/18.
    with g.xf(r=a):
     g.beam((0,1.141,-10.043),(0,1.431,-8.748),.168,.19,silver if q%3 else gun)
     if q%2==0:g.block((0,1.061,-9.901),(.081,.334,.271),char)
    h.lathe((0,0,0),[(1.417,-8.18),(1.581,-8.073),(1.69,-7.211),(2.123,-6.376),(2.263,-5.982)],[char,pewter if q%4 else gun,brass,pewter],4,True,False,False,a+.009,.33)
   for q in range(12):
    a=q*tau/12.
    h.lathe((0,0,0),[(2.051,-4.099),(2.238,-3.667),(2.257,-2.379),(2.244,-1.707),(2.187,-.561),(2.122,.599),(2.051,.781)],[char,dove if q%2 else cream,brass,pewter,pewter if q%3 else lacquer,char],5,True,False,False,a+.023,.466)
    with g.xf(r=a):
     g.beam((0.,2.046,-4.052),(0.,2.106,.726),.187,.228,silver)
     for u in (-3.85,-1.956,.543):g.block((0.,2.251,u),(.258,.313,.142),gun)
    h.lathe((0,0,0),[(1.998,1.323),(1.923,2.547),(1.899,3.363),(1.666,4.773),(1.458,6.117)],[dove if q%3 else cream,lacquer,pewter if q%4==0 else lacquer,dove],6,True,False,False,a+.012,.507)
  # Ceramic protection along the swept strut. One narrow red band marks
  # the service line, the second can be unfastened without removing it.
  y=7*s+.245
  for side in (-1,1):
   def layer(points,depth,th,m):g.extrude(points,y+side*depth,side*th,m,'XZ')
   layer([(-20.312,.894),(-23.796,6.281),(-21.727,6.281),(-12.674,1.831)],.237,.092,dove)
   layer([(-22.846,5.034),(-23.284,5.797),(-20.276,5.797),(-18.939,5.041)],.322,.077,lacquer)
   layer([(-23.17,5.81),(-23.751,6.291),(-21.745,6.291),(-20.62,5.81)],.393,.083,silver)
   layer([(-19.633,2.993),(-20.779,4.728),(-20.441,4.74),(-18.87,2.916)],.329,.075,pewter)
   for k in range(5):
    qx=-19.3+k*.33
    layer([(qx,2.2),(qx+.23,2.7),(qx+.439,2.7),(qx+.21,2.2)],.335,.061,char)
  g.beam((-12.111,4.64*s,1.274),(-16.13,8.346*s,2.582),.692,.332,pewter)
  g.beam((-11.93,4.37*s,1.344),(-15.844,8.226*s,2.854),.223,.197,brass)
  p.rod((-19.522,8.473*s,1.837),(-15.63,5.302*s,1.979),.212,gun,10)
  # Recessed nacelle running light and shaped end plate.
  g.extrude([(-20.934,s*11.022),(-17.028,s*11.893),(-14.049,s*10.707),(-15.112,s*10.126),(-19.441,s*10.291)],.298,.44,pewter,'XY')
  g.beam((-20.831,s*11.123,.653),(-17.067,s*11.924,.644),.324,.25,lacquer)
  g.beam((-17.067,s*11.904,.673),(-15.194,s*11.154,.693),.311,.199,dove)
 h.finish();g.finish();p.finish()
