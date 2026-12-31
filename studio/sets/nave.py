"""Sightline from the exterior study, through the portico to the copper sun.
The four frusta retain the exact silhouette of the solid podium but leave
a pair of crossing passages at the 102.75 m datum. All units are metres.
"""
from lib.masonry import *
from sets import atrium
from types import SimpleNamespace

def cross(g,z0,z1,d0,d1,material):
 # At the base of the hill, four solid masses support the sloping envelope.
 # The recess between each pair is the width of the crossed galleries.
 a=d0*.5;b=d1*.5
 gap=32.75
 for j in range(4):
  with g.xf(r=j*pi/2):
   g.taper(.5*(a+gap),.5*(a+gap),z0,z1,a-gap,a-gap,b-gap,b-gap,material,(b-a)*.5,(b-a)*.5)
   g.block((0.,282.,(z0+z1)*.5),(66.,306.,z1-z0),material)
 g.block((0,0,(z0+z1)*.5),(260.,260.,z1-z0),material)

def podium(t,g):
 top=99.44
 size=lerp(1131.,1044.,(top-35.)/86.)
 g.taper(0.,0.,35.,top,1131.,1131.,size,size,t.ash)
 cross(g,top-.018,121.,size,1044.,t.ash)
 cross(g,117.,123.,1056.,1056.,t.copper)
 cross(g,122.,130.,1044.,1044.,t.trava)

def slopes(t,g):
 h=134.12
 side=lerp(986.,697.,(h-128.)/276.)
 cross(g,128.,h,986.,side,t.ash)
 g.taper(0.,0.,h-.012,404.,side,side,697.,697.,t.ash)

def shoulders(t,g):
 for s in (-1,1):
  g.block((s*40.61,-541,127),(16.78,34,26),t.ash)
  g.block((s*38.85,-556,115),(13.3,8,42),t.slit)
 g.block((0,-541,137.145),(98,34,5.71),t.ash)
 g.block((0,-556,134.99),(91,8,2.02),t.slit)

def through(t,a):
 court,material=t.sightline
 h=atrium.mats(copy_house(material))
 focus='pilgrimage' in a.variant.split('+')
 dusk='cloister' in a.variant.split('+')
 if dusk:
  # Separate the threshold from the house lamps: the same pale material
  # must keep its exterior reading in sunlight.
  for key,f in [('lamp',.18 if focus else .138),('aub',.084 if focus else .114),('globe',.241),('quartz',.275 if focus else .21),('alabaster',.217),('pane',.254)]:
   m=getattr(h,key).copy();setattr(h,key,m)
   for n in m.node_tree.nodes:
    if n.type=='EMISSION':n.inputs[1].default_value*=f
    if n.type=='BSDF_PRINCIPLED':n.inputs['Emission Strength'].default_value*=f
 co=collection('Behind the bronze doors  /  processional hall',court)
 atrium.pavement(h,co)
 piers=[atrium.great_column(h,i) for i in range(3)]
 for j in range(atrium.N+1):
  for side in (-1,1):
   instance(piers[[1,0,0,2,0,0][j%6]],'Processional drum %d'%j,(side*atrium.PX,atrium.START+j*atrium.SPAN,0.),co)
 atrium.canopy(h,co)
 atrium.axis_end(h,co)
 ledge=atrium.lateral(h)
 clerestory=atrium.glazing(h)
 for s in (-1,1):
  for k in range(atrium.N+2):
   y=atrium.START+(k-.5)*atrium.SPAN
   instance(ledge,'Upper walk',(s*atrium.QX,y,0.),co,r=-s*pi*.5)
   if k!=8:instance(clerestory,'Rose windows',(s*atrium.WX,y,0.),co,r=-s*pi*.5)
   else:
    g=Batch('Entrance to the crossing',co,bv=.014)
    for j in range(4):
     x=s*(27.77+1.24*j)
     for n in (-1,1):
      g.block((x,y+n*3.83,10.92),(.45,.331,21.85),h.wear)
      g.block((x-s*.26,y+n*3.621,6.722),(.112,.11,12.837),h.lamp if j%2==0 else h.quartz)
     g.block((x,y,14.),(.54,8.05,.381),h.gilt)
    g.finish()
 # Close the back of the façade and hide the ends of each side aperture.
 g=Batch('Portal returns • alabaster, reclaimed bronze',co,bv=.063)
 for s in (-1,1):
  g.block((s*19.834,1.806,15.756),(24.971,1.023,33.55),h.cha)
  g.block((s*31.744,61.06,15.304),(.808,125.772,34.4),h.stain)
  for j in range(8):g.block((s*(8.183+2.708*j),2.351,11.254),(.602,.438,22.868),h.acc)
 g.block((0,1.89,25.791),(15.544,1.34,10.32),h.umber)
 g.block((0,61.,31.562),(64.,122.,1.095),h.stain)
 g.finish()
 # Lamps borrow their light from the western clerestory. No new sun or world.
 k=.46 if not t.late else .32
 if dusk:
  k=(.122 if focus else .092) if not t.late else .051
  atrium.dressing(h,a,co)
  for o in co.objects:
   if o.type=='LIGHT':
    o.data.energy*=.256 if o.data.type=='AREA' else .146
  haze(co,(0.,62.,14.),(57.,116.,30.86),.00235 if focus else .00384,.316,'#a6ceff' if focus else '#8dbeff',1)
  for j in (1,4,7):
   y=atrium.START+j*atrium.SPAN
   if focus:
    x,dx,dy,pw=[(-15.3,3.8,-6.2,3042),(-15.8,6.2,-4.5,4682),(-16.4,4.7,-5.7,2508)][j//3]
    o=panel(co,'Clerestory • shaft',(x,y+.63,16.206),(dx,y+dy,1.8),3.8,7.5,pw,'#ffd798',18.)
   else:o=panel(co,'Side light • pale shaft',(-15.2,y+.63,16.206),(1.7,y-1.827,0.),2.43,5.98,2822,'#ffe0b8',34.)
   o.visible_glossy=False
  o=panel(co,'Court • return of the sky',(0.,3.48,18.68),(1.,13.11,.51),9.52,3.68,951,'#799fff',114.)
  o.visible_glossy=False
 for n in [0,2,4,6,8]:
  y=atrium.START+(n+.67)*atrium.SPAN
  for s in (-1,1):
   x=s*15.12
   o=panel(co,'High gallery • reflection',(x,y,16.15),(s*4.12,y+4.31,1.3),7.7,12.19,(3141 if s>0 else 4173)*k,'#97bbec' if s>0 else '#ffc584',122)
   o.visible_glossy=False
  o=panel(co,'Coffered light',(0,y,24.32),(0,y+2,1.),8.2,3.12,1466*k,'#ffdfaf',121)
  o.visible_glossy=False
 for s in (-1,1):
  o=panel(co,'Rear gold • rim',(s*7.46,atrium.END-6.349,12.029),(0,atrium.END+2.72,14.317),3.,13.,3325*k,'#ffbc68',94)
  o.visible_glossy=False
 sc()['Processional route']='North door (0,568,102.75), local to exterior (-x,568-y,102.75+z). Shared architecture out to y=120.196 m. Side exits reduced.'
 return co

def copy_house(material):
 from copy import copy
 return copy(material)

