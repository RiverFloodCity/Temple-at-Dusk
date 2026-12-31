"""The close side of the north berth. Same width of the circular bay as
the overview. Wear from ground trolleys, the ring of the old mooring, marks
from the refuelling lines and painted stencils. Kept flush with the tread."""
from lib.masonry import *
from lib.ornament import inscription
def padmat(name,tint,shiny=.36,metal=.368):
 name='Hardstanding • '+name
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,tint,shiny,metal)
 p=g.node('TexCoord').outputs['Object']
 x,y,z=g.xyz(p)
 # Centre of near berth and distance to the approach lane
 def plus(a,b):return g.add(a,b)
 def times(a,k):return g.mul(a,k)
 def neg(x):return times(x,-1.)
 def box(x,a,b,s=.002):
  return times(g.map(x,a-s,a+s,0.,1.),g.map(x,b+s,b-s,0.,1.))
 if 'dockmaster' in sc().get('Variant','').split('+'):
  from sets.fleet import ANCHOR
  x=g.add(x,-5.24-ANCHOR[0]);y=g.add(y,7.6-ANCHOR[1])
 radial=g.val('SQRT',plus(times(plus(x,5.24),plus(x,5.24)),times(plus(y,-7.6),plus(y,-7.6))))
 angle=g.val('ARCTAN2',plus(x,5.24),plus(7.6,neg(y)))
 # Sweep of the tyres around the hatch. The worn areas are shinier
 # than the adhesion coat. Paint and metal share a common roughness field.
 if 'dockmaster' in sc().get('Variant','').split('+'):
  radial=g.mul(radial,.703)
  x,y,z=g.xyz(p)
 u=g.vec('MULTIPLY',p,(.168,.168,.168))
 cloud=g.noise(p,.68,5,.617,.164)
 trail=g.noise(g.vec('MULTIPLY',p,(2.473,11.765,1.)),3.6,2,.516,.238)
 grain=g.tex(findmap('concrete_floor_worn_001','rough'),u,'Non-Color',True).outputs[0]
 lum=g.wire(g.node('RGBToBW'),g.tex(findmap('concrete_floor_worn_001','diff'),u,box=True).outputs[0])
 freckles=g.noise(p,55.,3,.66,.12)
 pattern=g.noise(p,3.14,4,.71,.418)
 lint=g.noise(p,452.,2,.711)
 noise=g.add(g.mul(.268,cloud),g.mul(.356,pattern),g.mul(.311,freckles),g.mul(.158,lint))
 cracks=g.map(noise,.494,.546,.031,.971)
 halo=g.map(noise,.431,.638,.131,.581)
 dust=g.add(.312,g.mul(lum,1.197),g.mul(trail,.318),g.mul(pattern,.334),g.mul(.118,lint))
 # Inlaid perimeter guide, interrupted warning quadrants and an old stop bar
 sweep=g.val('FRACT',g.mul(angle,17.507))
 rings=g.add(box(radial,8.719,8.767),box(radial,8.827,8.849),box(radial,8.851,9.057))
 white=g.add(g.mul(box(radial,9.169,9.394),box(sweep,.122,.256)),box(radial,9.214,9.239),box(radial,5.441,5.576))
 rings=plus(rings,times(box(radial,5.319,5.412),box(sweep,.061,.853)))
 # Buffed, overlapping roll paths cut the ring.
 track=g.add(times(.78,box(y,-1.346,-.841,.098)),times(.936,box(y,-.191,.141,.062)),times(.686,box(y,.33,.974,.085)))
 smooth=g.mul(track,g.map(trail,.317,.714,.171,.936))
 main=g.add(times(.819,rings),times(.739,white))
 chips=g.mul(cracks,g.add(1.,times(-.781,smooth)))
 base=g.tint(tint,g.add(dust,times(-.167,smooth)))
 base=g.mix(base,'cc842c',g.mul(rings,chips))
 base=g.mix(base,'d4c6ad',g.mul(white,chips))
 # Dragged rubber where the transport settles.
 skew=g.add(radial,times(.081,pattern))
 hot=g.noise(g.combine(times(skew,24.),times(angle,18.),z),1.,3,.681)
 rubber=g.mul(g.add(box(skew,6.114,6.482,.053),box(skew,7.837,8.178,.041)),g.map(hot,.22,.64,.007,.604))
 base=g.mix(base,'24242a',rubber)
 rough=g.add(shiny,g.madd(grain,.354,-.193),g.madd(cloud,.177,-.081),times(-.178,smooth),times(.087,rubber),times(.09,main))
 normal=g.bump(lint,.000142,.348)
 normal=g.bump(lum,.0028,.611,normal)
 normal=g.bump(g.mul(chips,main),.000513,.717,normal)
 g.result(g.bsdf(base,rough,g.mul(metal,g.add(1.,times(-.743,g.mul(main,chips)))),normal,Coat_Weight=.075,Coat_Roughness=.38))
 return m


def support(co):
 dark=mat('Landing plate • carbon joint','231f21',.561,.461)
 ox=surface('Landing plate • etching','625449',.487,.618,repeat=.191,grain=.53)
 stripe=surface('Landing plate • glints','a59177',.322,.713,repeat=.317,grain=.33)
 c=[padmat('A','736555',.425),padmat('B','786959',.427),padmat('C','6e6157',.476)]
 d=Batch('Case • drains and hatches',co)
 paint=Batch('Case • paint slots',co)
 g=Batch('Case • inlaid paving',co,bv=.003)
 g.block((0.,5.,-.191),(32.,23.81,.332),dark)
 R=random.Random(1177)
 # Vary the widths of the plate bands with the weight carried. Close structure
 # is at human scale and recessed below the datum of the deck.
 for j,(a0,a1) in enumerate(zip([-6.68,-4.17,-2.116,-1.727,-.738,.806,2.171,4.944,8.371,11.157,13.419],[-4.17,-2.116,-1.727,-.738,.806,2.171,4.944,8.371,11.157,13.419,16.381])):
  y=(a0+a1)*.5
  lo=-15.84
  for k in range(24):
   w=1.345 if j==2 else R.choice((1.84,2.427,2.749,3.182,3.64,4.179))
   x=lo+w*.5;lo+=w
   g.rounded((x,y,-.036),(w-.014,a1-a0-.013,.072),min(w*.032,.048),R.choice(c),n=4)
   for i in [-1,1]:
    for t in [-1,1]:
     u=x+i*(w*.5-.091);v=y+t*((a1-a0)*.5-.081)
     d.cyl((u,v,-.0037),.029,.0081,dark,19)
     d.cyl((u,v,-.0023),.022,.0059,ox,17)
     d.cyl((u,v,-.0012),.01,.004,dark,6,False)
     if j!=2 and R.uniform(0,1)>.87:
      d.block((u-.166*i,v,.00029),(.186,.031,.00031),ox)
      d.block((u-.155*i,v,.00072),(.108,.014,.00018),dark)
   if j==2:
    paint.rounded((x,y,0.),(1.174,.233,.00105),.058,ox)
    for r in range(25):paint.rounded((x-.519+r*.043,y,.00054),(.021,.195,.00041),.008,dark,'XY',4)
   elif j in [3,4,5] and R.uniform(0,1)>.526:
    u=x+w*.5-.254
    v=y-.21
    d.cyl((u,v,-.009),.124,.0184,dark,68)
    d.band((u,v,.00045),.106,.117,.00044,ox,63)
    d.cyl((u,v,.000064),.081,.000747,ox,35)
    d.block((u,v,.000579),(.126,.027,.00051),dark,.192)
    d.block((u,v,.000917),(.097,.014,.00037),stripe,.192)
   if lo>=15.21:break
 for i in (-1,1):
  for k in range(9):
   u=3.726*k-14.793
   v=-1.917+i*.156
   d.block((u,v,0.),(3.684,.047,.00133),stripe)
 # Remnants of a thinner service route and a few indices aligned to the stern.
 for x in [-10.71,-4.563,1.875,7.973,13.571]:
  paint.block((x-.413,-1.489,.00051),(.048,.267,.00113),stripe)
  inscription(paint,(x,-1.503,.00011),.586,.221,.00123,ox,113,6,'XY')
 if 'dockmaster' in sc().get('Variant','').split('+'):
  g.block((-5.64,4.84,-.33),(48.,44.,.516),dark)
  for lo,hi,y0,y1 in [(-27.266,-15.84,-6.68,16.381),(-27.266,16.,16.381,26.627),(-16.496,3.015,-15.435,-6.68)]:
   nx=round((hi-lo)/2.986);ny=round((y1-y0)/2.744)
   step0=(hi-lo)/nx;step1=(y1-y0)/ny
   for i in range(nx):
    for j in range(ny):
     xy=(lo+(i+.5)*step0,y0+(j+.5)*step1,-.047)
     g.rounded(xy,(step0-.016,step1-.016,.094),.044,R.choice(c),n=3)
     for s in (-1,1):
      for t in (-1,1):
       e=xy[0]+s*(step0*.5-.093);f=xy[1]+t*(step1*.5-.093)
       d.cyl((e,f,-.0032),.029,.0069,dark,13)
       d.cyl((e,f,-.0022),.017,.0058,ox,12)
 for h in [d,g,paint]:h.finish()

