"""The writing gallery between arrival and study. Inherited stone and bronze from S05/S07."""
from lib.masonry import *
def vestibule(co):
 def retrieve(s,backup):
  m=db.materials.get(s)
  return m if m else mat('Threshold • '+s,backup,.36,.36)
 bronze=retrieve('Metalwork • worked bronze','#8e5c37')
 gold=retrieve('Metalwork • temple gilt','#ac7446')
 clay=retrieve('Masonry • Umber porphyry','#794d31')
 shell=retrieve('Masonry • High polish • shell','#b19a77')
 night=retrieve('Masonry • Carbonite','#2e2b2d')
 chestnut=retrieve('Timber • ebonised','#532816')
 hammered=retrieve('Metalwork • blued iron','#3c3f43')
 oil=mat('Writing gallery • deep blue','#173245',.419,.43)
 well=mat('Writing gallery • aperture','#120e0f',.47,.25)
 glow=emit('Writing gallery • milk glass','#90d1ff',2.836)
 amber=emit('Writing gallery • amber','#ffc278',3.141)
 frost=emit('Writing gallery • quartz','#e7ebff',1.383)
 beam=Batch('Link • ribbed bays',co,bv=.0063,seg=2)
 door=Batch('Link • lamps and grilles',co,bv=.0018)
 trim=Batch('Link • inscriptions',co)
 # A dark screed below both sides of the centre seam and the transverse
 # joints. Without this, a ray along the centre passes between the slabs.
 trim.block((39.131,88.325,-.161),(23.839,7.786,.303),well)
 trim.block((39.131,88.325,-.031),(23.812,.043,.047),bronze)
 with beam.xf((27.716,88.325,0.),-pi/2),door.xf((27.716,88.325,0.),-pi/2),trim.xf((27.716,88.325,0.),-pi/2):
  for j in range(5):
   y=2.301+j*4.28
   for s in [-1.,1.]:
    with beam.xf((s*3.451,y,0),-s*pi*.5),door.xf((s*3.451,y,0),-s*pi*.5),trim.xf((s*3.451,y,0),-s*pi*.5):
     for z0,z1,w,d,m in [(0,.287,1.756,.416,night),(.287,.327,1.712,.391,gold),(.327,.569,1.646,.355,clay),(.569,.638,1.587,.28,bronze),(.638,1.282,1.482,.207,chestnut),(1.282,1.357,1.421,.184,gold),(1.357,1.427,1.535,.219,bronze),(1.427,6.468,1.317,.161,night),(6.468,6.593,1.481,.178,bronze),(6.593,6.646,1.58,.283,gold),(6.646,7.103,1.742,.319,clay),(7.103,7.621,1.77,.509,night)]:
      beam.block((0,(.326-d)*.5,(z0+z1)*.5),(w,d+.326,z1-z0),m)
     for side in (-1.,1.):
      x=side*.463
      beam.block((x,-.167,3.959),(.237,.076,5.081),bronze)
      door.block((x,-.211,3.959),(.161,.025,5.019),well)
      door.rounded((x,-.226,3.953),(.097,.016,4.634),.047,glow,'XZ')
      for z in [1.789,1.83,3.75,3.773,5.947,6.024]:
       door.block((x,-.247,z),(.244,.081,.025),gold)
      for q in range(6):
       z=1.014+.721*q
       door.block((.751*side,-.068,z),(.341,.193,.132),hammered)
     beam.rounded((0,-.187,3.916),(.558,.132,4.637),.14,chestnut,'XZ')
     nested(trim,0,-.254,3.916,.554,4.627,[(0,0,bronze),(.039,.017,gold),(.056,.017,oil),(.064,.004,oil)],radius=.132)
     for g in range(3):
      z=2.466+g*1.455
      trim.block((0,-.262,z),(.266,.021,1.016),oil)
      with trim.xf((.002,-.281,z),(0,pi/2,0)):inscription(trim,(0.,0.,0.),.762,.116,.008,gold,721+j*3+g,5)
     with trim.xf((0,-.26,.953),(pi*.5,0,0)):wheel(trim,(0,0,0),.209,.016,gold,night,10)
     door.block((0.,-.352,6.837),(.923,.114,.087),gold)
     door.block((0.,-.413,6.837),(.753,.013,.042),amber)
    if j==4:continue
    # Vaulted blind arch on each side, warm register against the cool seam lights.
    with beam.xf((s*3.798,y+2.14,0),-s*pi*.5),door.xf((s*3.798,y+2.14,0),-s*pi*.5),trim.xf((s*3.798,y+2.14,0),-s*pi*.5):
     beam.block((0,0,.664),(2.915,.312,1.328),night)
     for z,t,w,m in [(.133,.241,.473,night),(.383,.118,.376,bronze),(1.284,.048,.391,gold),(1.357,.067,.413,clay),(1.397,.023,.477,gold)]:
      beam.block((0,-.093,z),(2.981,w,t),m)
     beam.rounded((0,-.056,3.772),(2.665,.183,4.634),.678,chestnut,'XZ')
     nested(trim,0,-.15,3.772,2.638,4.624,[(.0,.0,clay),(.06,.046,bronze),(.092,.062,gold),(.126,.062,night),(.189,.006,night)],radius=.672)
     for x in (-.967,.967):
      door.rounded((x,-.173,3.229),(.064,.072,2.684),.028,bronze,'XZ')
     with trim.xf((0,-.186,4.493),(pi*.5,0,0)):
      trim.cyl((0,0,0),.784,.072,oil,68)
      for r,m in [(.785,gold),(.741,clay),(.684,bronze),(.649,gold)]:trim.band((0,0,.04),r-.021,r,.035,m,64)
      if j in (1,2):wing(trim,(0,0,.043),.562,.046,gold,hammered)
      else:wheel(trim,(0,0,.043),.574,.038,gold,night,9+3*j)
     for a in range(3):
      trim.block((0.,-.161,2.37+a*.233),(1.452,.059,.194),oil)
      inscription(trim,(0.,-.204,2.37+a*.233),1.267,.12,.021,bronze if a==1 else gold,172+j+a*54,13)
     door.block((0.,-.282,5.824),(.941,.389,.092),night)
     door.block((0.,-.334,5.767),(.799,.202,.046),amber)
     lightpos=(27.716+y+2.14,88.325-3.358*s,5.698)
     pool(co,'Link • archive medallion',lightpos,(lightpos[0],88.325-3.641*s,4.565),29,'#ffd18c',81,.885,.086)
   # A rib masks the glare of the old full-width roof tubes.
   beam.block((0,y,7.659),(6.855,.717,.148),night)
   for v in [-.176,.176]:
    beam.block((0,y+v,7.555),(6.417,.198,.082),bronze)
    door.block((0,y+v,7.508),(5.58,.08,.027),frost)
   for v in (-.376,.376):
    flatarch(beam,0,y+v,6.421,6.789,1.098,.16,.185,night,44)
    flatarch(door,0,y+v,6.405,6.782,1.06,.027,.212,gold,44)
   if j<4:
    # A change of grain in the marble floor, common to both halves.
    for x in (-3.012,3.012):
     for k,w,m in [(0,.123,night),(-.105,.045,gold),(.108,.037,bronze)]:
      trim.block((x+k,y+2.14,.00068),(w,4.279,.002),m)
    for x in (-2.53,2.53):
     z=.002
     trim.band((x,y+2.14,z),.217,.231,.0018,gold,48)
     for k in range(4):
      with trim.xf((x,y+2.14,z),k*pi*.5):
       trim.extrude([(-.083,0),(0,.192),(.083,0)],0,.0014,night,'XY')
  # The three end windows have sliding bronze louvres. The closer the
  # strip is to the jamb, the taller the section of exposed opal.
  for s in (-1.,1.):
   with beam.xf(s=(s,1.,1.)),door.xf(s=(s,1.,1.)),trim.xf(s=(s,1.,1.)):
    for z,d,w in [(.15,.3,.221),(.334,.069,.244),(6.143,.144,.213),(6.273,.041,.324)]:
     beam.block((2.171,20.226,z),(2.092,w,d),bronze if d<.15 else night)
    beam.block((1.157,20.246,3.22),(.109,.317,6.44),bronze)
    door.block((1.161,20.077,3.318),(.051,.039,5.87),gold)
    for a in range(3):
     x=1.437+.708*a
     bottom=.66+a*.41;top=5.989-.244*a
     for sign in (-1.,1.):
      door.block((x+sign*.103,20.201,3.133),(.132,.176,5.987),bronze)
      door.block((x+sign*.062,20.098,3.313),(.027,.063,5.44),gold)
     for z0,z1 in [(.357,bottom),(top,6.109)]:
      beam.rounded((x,20.112,(z0+z1)*.5),(.389,.303,z1-z0),.057,night,'XZ')
      trim.block((x,19.953,(z0+z1)*.5),(.236,.047,.711*(z1-z0)),oil)
     for z in (bottom+.087,bottom+.122,3.533-.184*a,top-.104,top-.163):
      door.block((x,20.056,z),(.343,.253,.031),gold)
     for k in range(4):
      z=top+(k+1)*(6.125-top)*.196
      door.block((x,19.917,z),(.318,.051,.019),bronze)
  beam.block((0,20.166,7.213),(6.727,.374,1.764),night)
  for z,t,d,m in [(6.298,.117,.394,gold),(6.404,.066,.442,bronze),(6.483,.091,.414,clay),(7.516,.333,.386,chestnut),(7.713,.051,.521,gold)]:
   beam.block((0,20.041,z),(6.647,d,t),m)
  with trim.xf((0,19.884,6.934),(pi*.5,0,0)):
   trim.cyl((0,0,0),.446,.089,oil,48)
   trim.band((0,0,.037),.414,.446,.062,gold,48)
   wing(trim,(0,0,.057),.382,.044,gold,night)
  for s in [-1.,1.]:
   inscription(trim,(s*1.571,19.945,6.886),1.926,.26,.04,gold,93,15)
   door.block((s*1.563,19.817,6.612),(1.911,.352,.066),bronze)
   door.block((s*1.563,19.753,6.643),(1.827,.096,.031),amber)
   pool(co,'Return • writing',(47.129,88.325+1.189*s,5.837),(48.036,88.325+1.672*s,6.763),36,'#ffd59e',97,.79,.129)
 beam.finish();door.finish();trim.finish()
