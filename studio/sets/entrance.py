"""Arrival from the north, and the change of watch."""
from sets.north import *
from cast.props import *
def shoot(a,co):
 cam('Gate • frontal',(0,-43.522,.364),(0,-3,10.26),24,co)
 cam('Gate • inner return',(-3.26,10.344,2.348),(-2.154,-8.435,4.36),25,co)
 cam('Gate • pedestal',(-10.033,-10.449,1.47),(-11.613,-8.248,1.463),58,co)
 cam('Gate • locks',(-5.316,-1.584,1.652),(-6.412,.33,1.345),61,co)
 cam('Gate • Founder portrait',(-10.141,-17.236,9.713),(-13.22,-5.69,14.102),41,co)
 cam('Steps • close',(1.88,-21.69,-2.624),(.517,-19.776,-2.39),48,co)
 if a.shot=='S03':
  o=cam('III   /   Last landing',(-5,-31,-3.36),(0,0,6.344),23,co,5.57,24.,sy=.061)
  if 'rise' in a.variant:
   o.data.shift_y=.058
   travel(o,[(0,(3.336,-30.748,-3.387),(-1.61,-5.57,2.09),15.,26.5),(.367,(2.281,-29.064,-3.035),(-.921,-4.03,4.172),17.,23.66),(.836,(.315,-26.371,-1.957),(-.087,-3.61,6.36),21.,19.32),(1,(-.082,-25.617,-1.663),(-.062,-3.647,6.713),22.,18.725)])
  elif 'grand' in a.variant:
   travel(o,[(0,(7.913,-33.946,-3.594),(-3.73,-4.47,4.61),17,23),(.391,(6.416,-31.12,-3.394),(-2.354,-4.56,7.104),23,21.),(1,(4.739,-27.373,-1.776),(-1.447,-3.955,11.44),29,19.)])
  else:
   travel(o,[(0,(-4.88,-27.477,-3.819),(-.391,-5.21,2.481),11,27.),(.457,(-3.947,-24.875,-2.866),(.224,-4.967,5.06),15.,22.5),(1,(-2.731,-21.291,-1.344),(.766,-4.221,8.75),22.,17.52)])
  if 'opticrail' in a.variant.split('+'):
   from lib.optics import swing
   swing(o,.38,sc().frame_end)
 else:
  o=cam('IV   /   Go well',(4.878,-6.544,1.396),(.34,-2.411,1.62),53,co,3.261,6.01)
  if 'accord' in a.variant:
   o.data.dof.aperture_fstop=4.78
   travel(o,[(0,(4.422,-7.312,1.245),(.701,-2.485,1.322),(2.143,-2.615,1.616),48.4),
   (.274,(4.882,-6.456,1.346),(.783,-2.277,1.335),(2.261,-2.497,1.574),50.6),
   (.48,(5.192,-6.043,1.51),(.94,-2.292,1.444),(1.946,-2.613,1.584),56.37),
   (.641,(5.385,-5.508,1.494),(.774,-2.214,1.437),(.762,-2.014,1.539),54.53),
   (.861,(5.647,-4.675,1.413),(.081,-1.834,1.394),(-.268,-1.685,1.522),50.39),
   (1.,(5.683,-4.416,1.387),(-.271,-1.149,1.416),(-.42,-1.214,1.567),50.58)])
  elif 'service' in a.variant:
   travel(o,[(0,(4.667,-6.969,1.333),(1.23,-2.373,1.477),(2.17,-2.588,1.541),53),(.347,(4.985,-6.316,1.411),(.98,-2.182,1.365),(2.26,-2.414,1.535),57),(.612,(5.342,-5.72,1.37),(.337,-2.183,1.486),(1.731,-2.658,1.537),55),(.898,(5.532,-4.421,1.46),(-.451,-1.738,1.338),(-2.783,-1.67,1.548),47),(1,(5.49,-4.265,1.502),(-.518,-1.256,1.385),(-2.286,-1.24,1.431),47)])
  else:travel(o,[(0,(5.77,-6.383,1.388),(2.19,-2.593,1.493),(2.27,-2.614,1.546),58),(.328,(5.717,-5.837,1.422),(1.161,-2.421,1.417),(1.47,-2.553,1.434),56),(.781,(5.338,-4.534,1.538),(-.321,-1.58,1.449),(-1.976,-1.883,1.479),55),(1,(5.127,-4.186,1.553),(-.338,-.985,1.495),(-2.14,-1.731,1.59),56)])
 return o

def lighting(a,h,co):
 alt=4.119
 skyday(co,AZ,alt,3.977,'copper','#ffcd93',strength=.193,vis=1.,ambient=('#81adf5',.442),soft=.816)
 for x in (-36.,-13.19,13.19,36.):
  panel(co,'Sodium • from below',(x,-8.848,2.94),(x,-6.373,11.196),3.2,.86,462,'#ffcc84',54)
  panel(co,'Cloud return',(x,-6.434,21.581),(x,-6.499,12.12),3.826,1.6,1261,'#ffe7c1',73)
  for s in (-1,1):
   panel(co,'Sloped daylight',(x+s*4.738,-4.632,13.112),(x+s*9.82,-6.11,4.268),.271,14.,316,'#ffda88',138)
 for s in [-1,1]:
  panel(co,'Afternoon return',(5.44*s,.773,7.37),(2.349*s,-5.414,1.337),2.311,10.981,1823,'#8fcaff',109)
  panel(co,'Warm doorframe',(6.167*s,-2.823,3.112),(2.351*s,-1.729,1.626),1.381,3.294,199,'#ffe7bf',142)
 panel(co,'Bounce from the landing',(-1.85,-8.77,4.81),(-.52,-1.36,1.29),6.01,3.01,269,'#ffd8ae',134)
 if a.shot=='S03' and 'still' not in a.variant:
  # A real vessel in the sun line draws its penumbra from left to right across the stone.
  p=sunvec(AZ,alt)*131.4+V((0,-3.,2.314));o=V((cos(rad(35.6)),sin(rad(35.6)),.047))
  if 'wingbeat' in a.variant:
   from sets.fleet import pilot
   flight(co,pilot(None),'Approach corridor',p-o*24.6,p+o*168.,1.,-24.)
  else:
   fleet=ships(None,True);flight(co,fleet[-1],'Approach corridor',p-o*21.6,p+o*156.,1.372,-9)
 if 'clear' not in a.variant:
  haze(co,(0,5.,12.),(75,90,52),.00156,.41,'#d8dff7',0)
 for o in co.objects:
  if o.type=='LIGHT' and o.data.type=='AREA':o.visible_glossy=False
def build(a):
 h=equip_gate(House())
 co=collection('15   /   Four arts • north')
 gate(a,h,co)
 if 'block' in a.variant:
  block('Floor',(0,50,-.109),(91,100,.218),h.tile,co)
  block('Wall',(0,79,17),(91,5,35),h.blueshale,co)
  block('Ceiling',(0,42,27),(91,80,3),h.grey,co)
  for i in (-1,1):
   for j in range(6):
    block('Beam',(9.669*i,8+j*11.881,12.911),(3.,3.,26.57),h.grey,co)
  if 'cast' in a.variant:
   from cast.arrival import returnees
   returnees(a,h)
 else:
  from sets.atrium import hall
  hall(a,h,True)
  from cast.arrival import returnees
  returnees(a,h)
 lighting(a,h,collection('17   /   First evening'))
 if 'test' not in a.variant:
  district(ORIGIN,int(a.shot[1:]),hour='gold',lanes=None,orient=NORTH,approach=True)
 shoot(a,collection('00   /   Arrivals'))

