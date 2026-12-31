"""From the last yellow light in the cell to first violet in the tower.
The panoramic cameras are possible paths, never cards or animated stills."""
from lib.finish import *
from sets.skyline import *
from sets.temple import Temple
from sets.transit import *
from sets.exterior import mark
from sets.council import ORIGIN
SCOUTS=[
 # azimuth of camera from window, radial distance, camera elevation, height and lateral aim
 ('Interstice',43, [(-104,97,623,639,7),(-89,84,644,643,9),(-71,70,655.42,644,7)]),
 ('Traverse',48, [(123,191,593,621,-17),(131,140,625,632,-15),(151,91,647,640,-8)]),
 ('Mirror',70, [(78,234,699,650,19),(92,204,684,648,19),(110,181,663,645,23)]),
 ('Lanterns',81, [(179,333,662,643,42),(185,270,671,639,27),(201,198,674,638,17)]),
 ('The waiting room',38, [(78,65,632,642,-5),(64,49,639,644,-4),(48,38,648,646,-3.7)]),
 ('Indigo',32, [(-31,54,664,648,-7),(-12,45,655,645,-6.),(8,39,649,645,-4)]),
 ('Hearth',58, [(110,131,632,640,-18),(116,107,639,641,-12),(125,83,649,644,-6.45)]),
 ('Upward',31, [(146,55,596,606,-2),(135,44,624,632,-6),(128,37,648,646,-5)]),
 ('Distance',44, [(193,320,666,626,32),(204,270,672,634,37),(206,227,672,636,31)]),
 ('Tilt',48, [(79,107,724,651,-17),(75,85,693,645,-11),(68,73,671,646,-11)]),
 ('Vespers',54, [(152,109,637,635,-5),(166,86,646,640,-7),(184,73,652,643,-9)]),
 ('Cardinal',46, [(29,123,638,640,15),(41,92,650,641,13),(71,61,655,644,9)])]
SCOUTS+=[
 ('Lightwell',50, [(154.5,144,634,640,-13.6),(158.,119,644,642,-13.2),(161.5,96,650,644,-10.6)]),
 ('Overnight',46, [(114.,123,619,628,8.5),(109.,92,636,638,8.1),(104.,67,650,644,5.1)]),
 ('Twin',51, [(71.,137,663,641,-14.),(66.5,113,655,643,-14.),(62.,88,647,644,-10.2)]),
 ('Mirror lake',48, [(64.5,88,640,641,-12.),(58.,68,647,643,-8.),(49.,51,651,645,-5.)]),
 ('Navigators',45, [(110.,136,651,642,-15.),(115.,102,653,642,-8.),(120.,72,651,645,-3.)]),
 ('Triptych',42, [(154.5,99,628,632,-1.),(154.5,74,640,641,.3),(154.5,54,647,646,1.2)]),
 ('City of glass',52, [(202.,136,691,646,19.),(209.,107,669,645,13.),(215.,82,653.,644.,8.)]),
 ('Fathoms',53, [(25.,109.,705.,645.,3.),(36.,84.,675.,646.,4.),(47.,67.,653.,646.,5.)]),
]
SCOUTS+=[
 ('Quiet arrival',51, [(24.,108.,681.,645.,-10.),(14.,75.,662.,645.,-5.),(3.,46.,651.7,647.2,-1.5)]),
 ('Ascent',44, [(-32.,84.,628.,633.,-8.),(-16.,61.,643.,642.,-5.),(1.,41.,650.,647.1,-1.)]),
 ('Twelve',52, [(48.,117.,691.,643.,-14.),(40.,83.,668.,645.,-8.),(31.,53.,651.,646.,-3.)]),
 ('Blue sash',53, [(202.,118.,678.,645.,13.5),(206.,93.,660.,645.,11.),(210.,64.,650.5,645.5,6.)]),
 ('By the light',51, [(-3.5,96.,654.,641.,11.),(-16.5,70.,652.,644.,6.),(-29.5,49.,651.,646.,3.)]),
 ('Waiting',51, [(157.,107.,661.,646.,-7.4),(157.,87.,655.,646.,-6.5),(152.,64.,650.,646.,-4.9)]),
 ('Reveal',37, [(34.,90.,668.,641.,-15.),(21.,58.,657.,644.,-7.),(5.,31.,648.7,647.6,-.61)]),
]
SCOUTS+=[
 ('Tolling hour',51, [(31.,116.,685.,644.,-13.),(15.,74.,660.,645.,-4.43),(1.,39.,650.55,647.47,.014)]),
 ('Wing to window',46, [(39.,102.,678.,643.,-13.),(21.,60.,658.,645.,-4.9),(2.,30.,649.8,647.678,-.216)]),
 ('Wayfarers',40, [(55.,111.,669.,644.,-15.),(29.,67.,656.,645.,-6.),(6.4,32.,649.7,647.76,-.832)]),
 ('Quiet blue',47, [(30.,86.,671.,644.,-11.),(13.,57.,657.,646.,-3.),(-.3,32.,649.3,647.72,.04)]),
 ('Porch',58, [(-26.,108.,677.,645.,11.),(-12.,77.,660.,645.,4.),(.6,43.,649.,647.618,-.028)]),
 ('Arch',42, [(25.,87.,670.,643.,-11.),(10.,49.,655.,645.,-3.765),(-1.,24.,648.62,647.711,.117)]),
]
SCOUTS+=[
 ('Echo of a candle',42, [(58.6,113.,665.,646.,-24.6),(27.,66.1,655.,645.4,-9.51),(.0,26.,648.67,647.94,-.138)]),
 ('Stillness',51, [(52.7,124.,664.,645.,-21.6),(20.26,74.,656.6,645.4,-8.31),(.0,33.,648.945,647.941,-.158)]),
 ('Evensong',55, [(33.6,116.,680.,646.,-16.7),(16.23,68.,657.8,645.7,-5.8),(0.,32.,648.818,647.928,-.168)]),
 ('Beyond the arc',47, [(51.,108.4,664.,645.,-19.3),(23.,62.,655.,645.6,-6.22),(0.,26.8,648.711,647.952,-.139)]),
 ('Lights on the water',50, [(26.,114.,670.,646.,-21.),(8.31,63.,655.7,645.9,-7.),(.0,25.29,648.723,647.965,-.131)]),
]
SCOUTS+=[
 # Measured swing with the optical centre settling on the bronze seal.
 ('Returning',42,[(58.6,113.,665.,646.,-24.6),(20.128,65.6,655.25,645.99,-8.349),(.06,25.72,648.74,648.697,-.186)]),
 ('Windward',44,[(19.7,98.,662.,644.,-19.9),(8.5,59.6,653.7,645.6,-6.432),(.08,26.11,648.913,648.694,-.172)]),
 ('Leeward',43,[(-24.8,108.,665.3,645.,-21.6),(-9.029,62.88,655.7,645.9,-6.64),(-.19,24.1,648.687,648.664,-.151)]),
 ('Across the window',46,[(35.462,121.,668.77,646.,-26.5),(14.822,73.24,657.69,646.8,-9.36),(.04,29.3,649.052,648.741,-.185)]),
 ('From a height',42,[(7.5,105.,689.,648.,-25.7),(5.63,62.38,661.6,647.7,-8.9),(.05,25.87,648.913,648.781,-.162)]),
]
SCOUTS+=[
 ('Over the lee',42,[(14.7,109.,688.,648.,-30.9),(6.34,63.3,661.,647.72,-9.13),(.03,25.1,648.92,648.762,-.174)]),
 ('Chime',46,[(-14.57,112.,685.,648.,-26.86),(-6.98,68.16,659.7,647.76,-10.62),(-.1,27.9,648.9,648.704,-.142)]),
 ('A window at dusk',43,[(-6.325,107.5,692.,649.6,-26.84),(-3.862,63.9,660.6,647.89,-8.921),(-.028,25.82,648.853,648.738,-.169)])]
def path(row,soft=False):
 name,focal,samples=row
 keys=[]
 if soft:
  grid=np.linspace(0.,1.,max(31,sc().frame_end))
  u=.53*grid+.47*grid**2*(3.-2.*grid)+.296*grid*(1.-grid)
  u=u[:,None]
  a,b,c=np.array(samples)
  samples=a*(2*u-1)*(u-1)+b*4*u*(1-u)+c*u*(2*u-1)
 for i,(az,d,z,zc,u) in enumerate(samples):
  s,c=sin(rad(az)),cos(rad(az))
  x,y,_=ORIGIN
  p=(x+d*s,y+d*c,z)
  to=(x+u*c,y-u*s,zc)
  keys.append((i/(len(samples)-1),p,to,(x,y,648.)))
 return keys
def build(a):
 # The window faces the far side of the room. Eight members are seated
 # before the lift arrives, as observed from the north.
 s=sc()
 if 'streak' in a.variant.split('+'):s.render.motion_blur_shutter=.547
 co=collection("00   /   The middle bell")
 cams=[]
 for i,row in enumerate(SCOUTS):
  style=a.variant.split('+')
  keys=path(row,'glide' in style)
  o=cam('Toll %02d'%(i+1),*keys[0][1:3],row[1],co,ap=3.46 if 'iris3' in style else 0.,clip=(.1,66000))
  travel(o,keys,linear=True);cams.append(o)
 camid=next((k for k in a.variant.split('+') if k.startswith('track')),'track2')
 s.camera=cams[int(camid[5:])-1]
 s.cycles.max_bounces=5;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=3;s.cycles.sample_clamp_indirect=5.
 # Keep the veil behind the near masonry but in front of city lights.
 v=a.variant.split('+')
 style='violet' if 'amethyst' in v else 'rose' if 'balm' in v else 'blue'
 world(style,-35.6,5.786,.119,.462 if style!='rose' else .489,ambient=('#7395d6',.334),drama=.734,scale=1.78)
 light('Rim / Upper cloud',sunvec(-34,4.7)*5000,'SUN',.834,'#ffa381',co,(0,0,0),3.34)
 air=Air(az=-35,near=112,density=.00036,state='indigo',amp=1.03)
 air.rim=True
 if 'gleam' in v:
  air.meridian=False;air.dapple=.83
  light('Rim / city return',sunvec(164,32.6)*5000,'SUN',.324,'#758fdd',co,(0,0,0),28.)
 t=Temple(air,True,True)
 t.integrated=True;t.watch=True;t.vents=True
 t.foundation();t.mass();t.gate();t.spires();t.roof();t.moorings()
 from sets.filigree import watches,council
 from sets.precinct import extensions
 extensions(t,a)
 watches(t);council(t,a)
 from sets.coping import make,waterspouts
 make(t,a);waterspouts(t)
 city(air,full=False)
 if 'gleam' in v:
  from sets.embankment import low_flight,reflections
  low_flight(air,co)
  if 'tender' in v:
   from sets.embankment import customs
   customs(air,co)
  reflections(t,co,ORIGIN)
 clock=23 if 'glide' in v else 15
 towerlanes(air,ORIGIN,-19,clock,[(488,-19,76,55,.027),(1020,-78,121,-101,.043),(1540,5,103,89,-.019),(2260,124,116,-96,.037),(3120,47,123,111,-.03)])
 towerlanes(air,ORIGIN,83,clock,[(248,13,57,-36,-.023),(528,32,103,54,.043),(776,63,133,-71,.086),(1039,-15,62,93,-.011)])
 s.camera=cams[int(camid[5:])-1]
