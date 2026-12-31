
def outwork(t,h,room):
 g=Batch('Western precinct • apron and southern vestibule',room)
 # The threshold of this second door is opposite the equipment wall in S10.
 g.block((0,0,-.304),(24.011,21.73,.573),h.umber)
 g.block((0,0,-.121),(24.362,22.15,.183),h.brass)
 for i in range(17):
  for j in range(13):
   x=-32.33+i*2.512;y=(j-6)*2.029
   if abs(x)<11.9 and abs(y)<10.796:continue
   g.block((x,y,-.156),(2.492,2.016,.214),h.lime if (i*3+j)%13 not in (2,5) else h.sand)
 for i in range(13):
  for s in (-1,1):
   g.block((-32.46+i*3.293,11.421*s,-.024),(3.272,.145,.059),h.brass)
   g.block((-32.46+i*3.293,11.711*s,-.024),(3.272,.27,.059),h.umber)
 g.block((-11.976,0,-.013),(.425,22.85,.092),h.umber)
 for s in (-1,1):
  for j in (range(-2,3) if s>0 else ()):
   g.block((-11.873,4.18*j,.371),(.67,1.123,.855),h.lime)
   g.block((-11.939,4.18*j,.824),(.72,1.22,.113),h.brass)
   g.block((-11.955,4.18*j,.901),(.542,.966,.091),h.umber)
  # The stair lifts from the circulation level far below the parapet.
  for i in range(3):
   g.block((s*(3.801+i*.267),-14.563,2.91),(.441,10.19-i*.94,6.0-i*.36),h.sand if i==0 else h.umber if i==1 else h.lime)
  for k in range(4):
   g.block((s*4.717,-18.25+k*2.421,2.727),(.33,1.423,3.17),h.red)
   g.block((s*4.934,-18.25+k*2.421,2.71),(.125,.78,2.811),h.globe if k%2 else h.trim)
 g.block((0,-14.86,5.9),(9.57,11.772,.61),h.bronze)
 g.block((0,-14.86,6.35),(9.08,11.466,.343),h.sand)
 g.block((0,-14.76,6.61),(8.12,10.867,.208),h.umber)
 g.block((0,-19.473,2.848),(7.513,.513,6.02),h.umber)
 for q in range(13):
  g.block(((q-6)*.544,-15.348,6.843),(.407,7.811,.302),h.brass)
  g.block(((q-6)*.544,-19.812,3.538),(.291,.083,3.617),h.copper)
 for z,r,d,m in [(-.019,8.49,.096,h.umber),(.062,8.066,.109,h.lime),(.134,7.696,.08,h.copper),(.199,7.616,.08,h.brass),(.273,7.498,.09,h.sand)]:
  g.cyl((-22.611,0,z),r,d,m,72,False)
 for j in range(32):
  with g.xf((-22.611,0,0),tau*j/32):
   g.block((0,-5.48,.339),(.131,2.991,.036),h.brass)
   if j%8==4:
    g.cyl((0,-6.611,.912),.397,1.2,h.umber,16,False,.257)
    g.cyl((0,-6.611,1.561),.393,.224,h.globe,16,False)
    g.cyl((0,-6.611,1.797),.419,.26,h.brass,16,False,.141)
   elif j%2==0:g.block((0,-4.77,.361),(.233,1.151,.031),h.umber)
 g.band((-22.611,0,.35),6.53,6.772,.08,h.umber,64,False)
 g.cyl((-22.611,0,.35),3.747,.133,h.umber,56,False)
 g.cyl((-22.611,0,.48),3.16,.144,h.brass,48,False)
 g.cyl((-22.611,0,.607),2.98,.127,h.sand,48,False)
 g.finish()


from lib.masonry import *
from sets import north,practice,garden
from types import SimpleNamespace

def gates(t,h):
 court=collection('Threshold / temple circulation court',False)
 h.site=getattr(t,"watch",False)
 north.gate(None,h,court,detail=True)
 if t.through:t.sightline=(court,h)
 else:
  g=Batch('Lobby • recessed inner vestibule',court)
  for s in (-1,1):
   g.block((s*6.072,4.211,10.34),(.73,8,20.8),t.ash)
   g.block((s*5.66,5.01,11.08),(.212,.47,16.11),t.inter)
  g.block((0,6,-.13),(13,13,.26),t.copper)
  g.block((0,7.82,10.381),(17,1.24,21.),t.slit)
  for q in range(3):
   g.block((0,7.173,18.26-.83*q),(10.-q*1.13,.18,.166),t.inter)
  g.finish()
 for j,side in enumerate(['South','East','North','West']):
  a=j*pi/2
  instance(court,'Threshold • '+side,(568*sin(a),-568*cos(a),102.75),t.core,r=a)

def seams(t,h,co):
 g=Batch('Standing seams • western light well',co)
 for z,x,y,hz,m in [(10.24,22.74,20.92,.671,h.umber),(10.708,23.744,21.65,.644,h.lime),(11.038,23.999,21.868,.162,h.brass),(11.213,23.143,21.337,.251,h.copper),(11.306,22.762,20.957,.141,t.ash)]:
  g.block((0,0,z),(x,y,hz),m)
 for i in range(-18,19):
  x=i*.603
  half=10.316
  y0=sqrt(max(0,5.781**2-x*x))
  for s in (-1,1):
   g.block((x,s*(half+y0)*.5,11.411),(.055,half-y0,.086),h.brass)
 for s in (-1,1):
  g.block((0,10.289*s,11.481),(22.369,.232,.176),h.umber)
  g.block((11.089*s,0,11.481),(.235,20.46,.176),h.umber)
  g.block((0,10.273*s,11.575),(22.321,.121,.067),t.bronze)
  g.block((11.089*s,0,11.575),(.153,20.44,.063),t.bronze)
  for q in range(-3,4):g.block((q*2.68,s*10.271,11.566),(.449,.439,.236),t.lime)
 for z,r,d,r0,m in [(11.48,6.021,.214,6.081,h.umber),(11.71,5.916,.276,5.827,t.bronze),(11.93,5.763,.213,5.644,t.copper),(12.152,5.41,.221,5.343,t.rail),(12.728,5.314,.986,3.356,t.glass),(13.252,3.383,.119,3.233,t.bronze),(13.388,3.154,.151,2.949,t.ash),(13.513,2.89,.104,2.753,t.copper),(13.712,1.62,.177,1.25,t.lime)]:
  g.cyl((0,0,z),r,d,m,56,False,r0)
 for j in range(28):
  with g.xf(r=tau*j/28):
   g.beam((0,5.57,12.206),(0,3.202,13.342),.093 if j%7 else .185,.101,t.bronze)
   g.block((0,5.781,11.849),(.389,.529,.353),t.lime if j%7==0 else t.copper)
   if j%7==0:g.block((0,5.968,12.014),(.371,.408,.268),t.bronze)
 g.finish()

def extensions(t,a):
 h=north.equip_gate(House())
 gates(t,h)
 pack=collection('Set extension • western school and tree cloister',False)
 room=collection('Porch / west training salle',pack)
 v=('tiles','raised','still','noaug','dry')
 practice.dojo_floor(h,room)
 practice.walls(h,room,'S13')
 practice.dojo_roof(h,room)
 ceiling=db.objects['Hall • lotus ceiling']
 if ceiling.name in sc().collection.objects:
  room.objects.link(ceiling);sc().collection.objects.unlink(ceiling)
 practice.podium(h,room,v,7.46)
 seams(t,h,room)
 outwork(t,h,room)
 garden.courtyard(h,SimpleNamespace(shot='S13'),v)
 co=db.collections['12    /    The old court']
 sc().collection.children.unlink(co);pack.children.link(co)
 for o in pack.all_objects:
  if o.type=='LIGHT':o.hide_render=True
 instance(pack,'Court in the shadow of the central tower',(-97.,0.,449.66),t.terraces)

