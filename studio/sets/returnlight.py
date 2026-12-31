"""Light on the last day. Face light, floor compass, darkened vestibule."""
from lib.masonry import *
from cast.bench import point,where,alpha

def prepare(a,h,co):
 # Light the high lantern from the broken clouds at west, and the cool dome to the east.
 blue='pall' in a.variant
 heavy='eclipse' in a.variant
 for o in co.objects:
  if o.type!='LIGHT':continue
  n=o.name
  if n=='Dying coda':
   o.data.energy=1.326 if blue else 3.86 if heavy else 2.41
   o.data.color=hexa('#ff9664' if not blue else '#ffb580')
   o.data.angle=rad(1.312 if heavy else 2.64)
   p=sunvec(-32.13,6.297)*4800
   o.location=p
   o.rotation_euler=look(p,(0.,0.,0.)).to_euler()
  elif n.startswith('Oculus'):
   o.data.energy*=.296 if not blue else .54
   o.data.color=hexa('#a8b4df' if blue else '#ffe6bf')
  elif n=='Cloud bank':o.data.energy*=.331 if heavy else .661
  elif n=='Cool horizon':o.data.energy*=1.423 if blue else .813
  elif n.startswith('Ivory return'):
   i=int(n.split()[-1])
   fac=.49 if i in (0,1) else .766 if i in (9,10) else 1.0
   o.data.energy*=fac
  elif n.startswith('Linear return'):o.data.energy*=.205
  elif n.startswith('Lantern return'):o.data.energy*=1.37 if blue else .912
  elif n.startswith('Downlight'):
   seat=int(n.split()[-1])
   o.data.energy*=.27 if seat in (4,5,6,7) else .439 if seat in (9,10) else .68
  elif n=='Cool side spill':o.data.energy*=1.214 if not heavy else .719
 # Tangential grazing bounce across the floor and silhouette on the chair backs.
 panel(co,'Last blue panel',(-.704,7.466,2.869),(.316,-4.33,.438),2.91,2.23,108 if heavy else 204,'#88b4ff',79)
 panel(co,'Quiet horizon',(7.168,-.314,2.763),(3.779,-2.2,.339),1.47,2.63,91 if blue else 61,'#92baff',88)
 panel(co,'Western long strip',(-7.122,2.953,1.797),(.123,-2.781,.533),1.492,.33,111 if not blue else 68,'#ffb888',54)
 pool(co,'Oculus • centrepiece',(.229,.617,5.473),(0,.0,.001),49 if heavy else 89,'#ecddbb' if not blue else '#bad6ff',44,.92,.586)
 if heavy:
  # Afternoon haze, with the contrast allowed to fall off in depth.
  haze(co,(0,0,2.796),(17.96,18.53,5.622),.00318,.451,'#fbddc0')
def invitation(o):
 travel(o,[(0,(-.923,-8.474,2.711),(-.912,0,1.616),9.632,24.32),
  (.28,(-.538,-8.129,2.614),(-.411,.055,1.362),8.492,21.416),
  (.619,(-.108,-7.811,2.339),(.083,.01,1.137),7.99,19.331),
  (1,(.114,-7.279,1.923),(.016,.0,1.027),7.84,17.27)])


def veil_sources(a,h,co):
 # Keep the apertures bright in shot. The two facade keys carry most of the foreground.
 dusk='penumbra' in a.variant
 for light in sc().objects:
  if light.type!='LIGHT':continue
  n=light.name
  if n.startswith('Gate bounce'):light.data.energy*=.067 if dusk else .161
  if n.startswith('Lift '):light.data.energy*=.211
  if n.startswith('Western long'):light.data.energy*=.647
  if n.startswith('Cool horizon'):light.data.energy*=1.41
  if n.startswith(('Ivory return','Lantern return')):light.data.energy*=1.19
  if n.startswith('Dying coda'):
   light.data.energy=3.273 if dusk else 2.627
  if n.startswith('Oculus • centrepiece'):
   light.data.energy=66. if dusk else 77.
   light.data.spot_size=rad(38.62)
 # Independent dimming curves for the lift and the overhead crown.
 for m,strength in [(h.globe,.368 if dusk else .503),(h.wick,.434 if dusk else .58),(h.soft,.746 if dusk else .902)]:
  e=next(k for k in m.node_tree.nodes if k.type=='EMISSION')
  e.inputs['Strength'].default_value*=strength
 if 'eclipse' not in a.variant:
  haze(co,(0,0,2.796),(17.96,18.53,5.622),.00194,.462,'#ffe5cc')
def disclosure(o):
 # The camera draws clear of a bronze stile, ascending just enough to see the paving.
 travel(o,[(0,(-.819,-8.397,2.472),(-.313,0.,1.339),8.044,23.612),
  (.267,(-.401,-8.238,2.516),(-.041,0,1.21),8.076,20.925),
  (.686,(.087,-7.994,2.582),(.022,.036,.989),7.836,18.264),
  (1,(.226,-7.787,2.627),(-.005,.052,.958),7.541,17.568)])


def last_row(o):
 # A lower position for the end of the shot keeps all twelve feet of the
 # chairs in frame, without having to pull the two forward seats in.
 travel(o,[(0,(-.831,-8.49,2.465),(-.445,.0,1.268),8.978,24.04),
  (.271,(-.438,-8.033,2.353),(-.081,0.,1.166),8.069,21.433),
  (.599,(-.026,-7.768,2.181),(.003,.0,.873),7.895,17.943),
  (.854,(.048,-7.644,2.032),(.015,.0,.88),7.777,17.4),
  (1,(.067,-7.585,1.966),(.012,.0,.884),7.632,17.176)])
def hush(a):
 # The later hour needs a little less light from the reflected sunset. Keep
 # the window edge on the back of the speaker's head, allow the strip to fall away.
 for o in sc().objects:
  if o.type!='LIGHT':continue
  if o.name.startswith('Lantern return 0'):o.data.energy*=.546
  if o.name.startswith('Last blue panel'):o.data.energy*=.76
  if o.name.startswith('Dying coda'):
   o.data.angle=rad(3.191)
   o.data.energy*=.806
  elif o.name.startswith('Brush gold'):o.data.energy*=.896
  elif o.name.startswith('Cool side'):o.data.energy*=1.39


def cabin(a,h):
 # Reduce the glare against the sleeve. The cabin remains working warm,
 # the open air on the other side of the actors cooler by comparison.
 for o in sc().objects:
  if o.type!='LIGHT':continue
  if o.name.startswith('Gate bounce'):o.data.energy*=.478
  if o.name.startswith('Lift side'):o.data.energy*=.59
  if o.name.startswith('Lift ceiling'):o.data.energy*=.84
  if o.name.startswith('Cool return'):o.data.energy*=1.093
 for m,strength in [(h.globe,.705),(h.wick,.457),(h.soft,.833)]:
  e=next(k for k in m.node_tree.nodes if k.type=='EMISSION')
  e.inputs['Strength'].default_value*=strength


def louvre(co):
 # The western pane grazes the arms, a grazing-angle glint that can
 # outshine the speaker. Flag these twelve surfaces for the hard sun alone.
 source=db.objects.get('Dying coda')
 if not source:return
 stop=collection('Direct sun • flag',False)
 dim=collection('Direct sun • through gauze',False)
 for o in sc().objects:
  if o.type=='MESH' and o.name.startswith('Seat ') and 'scrolls' in o.name:
   stop.objects.link(o);dim.objects.link(o)
 for entry in stop.collection_objects:entry.light_linking.link_state='EXCLUDE'
 b=source.copy()
 b.name='Dying coda • through gauze'
 b.data=source.data.copy()
 b.data.energy*=.064
 b.light_linking.receiver_collection=dim
 co.objects.link(b)
 source.light_linking.receiver_collection=stop

