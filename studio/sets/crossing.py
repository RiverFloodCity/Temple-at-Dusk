"""A pair opens out into three, with a glance and a turn into the cross-aisle."""
from lib.masonry import *
def arc(o,a):
 # Eye focus pools on the centre of the triangle with a subtle drift back
 # to the speaker after the apprentice's nod.
 fill="fig" in sc().get("Variant","").split("+")
 if 'jib' in sc().get('Variant','').split('+'):
  travel(o,[
  (0.,(14.461,84.366,1.409),(16.271,80.041,1.578),4.54,60.8),
  (.228,(14.352,85.862,1.286),(16.298,81.714,1.511),4.652,61.15),
  (.384,(14.949,87.172,1.137),(15.942,82.782,1.429),4.543,55.21),
  (.502,(15.908,88.052,1.063),(15.778,83.605,1.397),4.517,45.28),
  (.638,(17.011,89.217,1.182),(15.721,84.863,1.382),4.821,44.12),
  (.765,(17.498,90.149,1.317),(15.663,85.308,1.366),5.086,45.681),
  (.863,(17.684,90.86,1.37),(15.794,85.862,1.38),5.158,50.82),
  (1.,(17.525,91.268,1.415),(16.31,86.535,1.438),4.826,57.83)])
  o.data.dof.aperture_fstop=4.37
  return
 travel(o,[
 (0.,(14.438,84.51,1.513),(16.219,80.117,1.502),4.499,63.6),
 (.226,(14.366,86.054,1.421),(16.236,81.822,1.462),4.537,62.4),
 (.392,(14.986,87.321,1.417),(15.948,82.856,1.489),4.41,52.16),
 (.504,(15.821,88.242,1.544),(15.72 if fill else 15.597,83.643,1.433 if fill else 1.391),4.582,43.07 if fill else 46.28),
 (.652,(16.654,89.281,1.671),(15.758 if fill else 15.178,84.981,1.44 if fill else 1.425),4.483,40.68 if fill else 46.89),
 (.76,(17.061,90.141,1.603),(15.758 if fill else 15.131,85.395,1.409 if fill else 1.373),4.724,42.18 if fill else 50.71),
 (.871,(17.231,90.857,1.509),(15.789 if fill else 15.682,85.872,1.415),5.06,46.73 if fill else 52.57),
 (1.,(17.202,91.336,1.379),(16.402,86.666,1.404),4.775,54.6)])
 o.data.dof.aperture_fstop=3.68
def narrow(a):
 s=sc()
 for o in s.objects:
  if o.type!='LIGHT':continue
  if any(c.name.startswith('21b') for c in o.users_collection):
   o.data.energy*=.311 if not o.name.startswith(('Rim','Long edge')) else .867
  elif o.name.startswith('Gallery lamps'):o.data.energy*=.687
 co=collection('21c  /  Cross light')
 for n,at,to,w,d,e,t,spread in [
 ('A gap in the upper west screen',(12.38,76.86,3.231),(16.3,81.741,1.42),.71,3.32,398,'#ffbd87',76),
 ('The open archive grille',(13.42,84.956,2.674),(16.47,81.673,1.668),1.23,2.81,96,'#93bdee',83),
 ('Door on the right',(19.27,83.199,2.629),(15.142,85.439,1.64),1.111,3.091,213.3,'#9ebfff',94),
 ('Return along the sill',(11.862,83.566,2.758),(15.941,85.946,1.417),.844,2.372,154.9,'#ffb476',75),
 ('Porch facing south',(18.915,89.821,3.26),(14.262,85.54,1.652),1.742,2.151,111.41,'#ffdab2',93)
 ]:
  if "fig" in s.get("Variant","").split("+"):e*=.441 if t in ("#9ebfff","#93bdee") else .65
  o=panel(co,n,at,to,w,d,e,t,spread,.881)
  o.visible_volume_scatter=False
  o.visible_glossy=True

