"""Standing set links. Shift one shared skyline into the metres of a stage without baking a flat plate."""
from lib.masonry import *
from lib.air import Air
from sets.skyline import city
from sets.transit import towerlanes
from sets.temple import Temple
def district(origin,shot,az=-35.6,hour='gold',lanes=0,spires=False,base=False,quick=False,air=None,orient=0,roof=False,skip=(),approach=False):
 if quick:return
 root=sc().collection
 before=set(root.children)
 if air is None:air=Air(az=az,near=166,density=.000468 if hour=='gold' else .000372,state=hour,amp=.99)
 if base or spires:
  t=Temple(air,True,hour in ('blue','indigo'))
  t.skip=skip
  if spires:t.spires()
  if base:t.foundation();t.mass();t.gate()
  if roof:
   inside='watch' in sc().get('Variant','').split('+')
   if inside:t.watch=True
   t.roof()
   if inside:
    from sets.filigree import watches
    watches(t)
 city(air,full=False,approach=approach)
 if lanes is not None:
  if isinstance(lanes,tuple):yaw,ranges=lanes
  else:yaw,ranges=lanes,None
  towerlanes(air,origin,yaw,shot,ranges)
 # One nested instance keeps foreign keyframes in world space
 world_vault=collection('Offstage • Republic district',False)
 for co in set(root.children)-before:
  world_vault.children.link(co);root.children.unlink(co)
 shift=rot(rad(-orient))@(-V(origin))
 ob=instance(world_vault,'City origin • '+str(tuple(origin)),shift,r=rad(-orient))
 ob['Survey datum']=tuple(origin);ob['Plan angle']=orient
 return ob
def skyday(co,az=-35.6,elev=4.23,lum=4.36,style='saffron',tone='#ffb467',strength=.254,vis=1.,ambient=('#8bade1',.44),soft=1.166,drama=.75):
 world(style,az,elev,strength,vis,ambient=ambient,drama=drama,scale=1.147)
 return light('Last shaft of daylight',sunvec(az,elev)*4871,'SUN',lum,tone,co,(0,0,0),soft)

