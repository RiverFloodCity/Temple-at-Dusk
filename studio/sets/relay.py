"""Camera across three seats in the Council.
Angles come from speaker positions in metres and negative space on screen.
"""
import math
import numpy as np
from math import atan2,pi,hypot,sin

def through(f,a,b,edge):
 # Normalized integral of a coasting pan with raised cosine ends.
 def tip(u):return .5*(u-edge/pi*sin(pi*u/edge))
 d=b-a
 x=max(0.,min(f-a,d))
 return (tip(x) if x<edge else d-edge-tip(d-x) if x>d-edge else x-.5*edge)/(d-edge)

def move(f,gently=False):
 def drift(a,b):return through(f,a,b,(b-a)*.385)
 # One continuous diagonal dolly, with less cross motion as we settle
 # on the last speaker. Decouple the press of the track from both pans.
 t=through(f,-6.,66.,22.)
 end=drift(51.,179.)
 eye=np.array([-2.158+1.375*t+.265*end,-.741+.15*t+.215*end,
               1.223+.016*t-.032*drift(64.,123.)+.043*drift(128.,174.)])
 # The listener starts towards the left of frame so we can look over
 # his right shoulder. Let the gaze cross before the second move.
 a=through(f,17.,54.,8.4)
 b=through(f,75.,112.,9.7)
 lens=93.5 if not gently else 89.3+4.1*drift(8.,66.)-6.2*drift(75.,113.)+5.8*end
 def mark(point,u,v):
  x,y,z=np.array(point)-eye
  pan=atan2(-x,y)+math.atan((u-.5)*36/lens)
  pitch=pi*.5+atan2(z,hypot(x,y))+math.atan((v-.5)*20.25/lens)
  return np.array([pitch,pan,hypot(x,y,z)])
 speaker=mark((1.093,4.386,1.347),.633+.029*drift(0,28),.33)
 listener=mark((-1.196,4.39,1.135),.432+.105*drift(49.,82.),.394)
 reply=mark((-3.147,3.215,1.339),.37+.046*drift(100.,172.),.34)
 pitch,pan,focus=speaker*(1-a)+listener*(a-b)+reply*b
 return (*eye,pitch,0.,pan,lens,focus)

def rail(o,light=False):
 def channels(ob):
  ref=ob.animation_data
  bag=ref.action.layers[0].strips[0].channelbag(ref.action_slot)
  return {(fc.data_path,fc.array_index):fc for fc in bag.fcurves}
 dims=[('location',i) for i in range(3)]+[('rotation_euler',i) for i in range(3)]
 keys={**channels(o),**channels(o.data)}
 start=np.arange(.0,169.01,.5)
 values=np.array([move(f,light) for f in start])
 for i,k in enumerate(dims+[('lens',0),('dof.focus_distance',0)]):
  fc=keys[k]
  fc.keyframe_points.clear()
  fc.keyframe_points.add(len(start))
  fc.keyframe_points.foreach_set('co',np.c_[start,values[:,i]].astype('f').ravel())
  for pt in fc.keyframe_points:pt.interpolation='LINEAR'
  fc.update()


def mirrors(co,soft=False):
 """A cool return through the high window and the reflection of a pair
 of bright ribs in the dark oculars. Fixed in the architecture; the
 reflection moves freely as the speaker turns."""
 from cast.bench import point
 from lib.masonry import panel,sc
 for o in co.objects:
  if o.type!='LIGHT':continue
  if o.name.startswith('Lantern return 11'):o.data.energy*=.478
  if o.name.startswith('Ivory return 11'):o.data.energy*=.775
  if o.name.startswith('Western bounce 11'):o.data.energy*=.861
 seat=point(11,.036,-.17,1.27)
 d=.754 if soft else 1.
 panel(co,'High window • north',point(11,.971,.731,1.99),seat,.438,1.391,14.1*d,'#99caff',51)
 # Leave some blue light at the falloff of the tungsten return.
 panel(co,'Satin strip • northwest',point(11,.913,-1.004,1.523),seat,.141,.714,1.97*d,'#adceff',57)
 for i,(x,y,z,w,h,p,c) in enumerate([
  (.34,-1.39,1.86,.22,.611,1.59,'#dabe94'),
  (.549,-1.34,1.919,.039,.493,.397,'#e2c9ab'),
  (1.34,-.29,1.7,.213,.523,1.17,'#9cc1ff'),
  (1.32,-.058,1.72,.036,.517,.218,'#b4d6ff'),
 ]):
  hit=point(1,.059,-.233,1.294)
  o=panel(co,'Ocular • mullion %d'%i,point(1,x,y,z),hit,w,h,p*d,c,40.)
  o.visible_diffuse=False
  if 'biconvex' in sc().get('Variant','').split('+'):
   o.data.energy*=2.38
   o.data.size*=1.28
 if 'biconvex' in sc().get('Variant','').split('+'):
  edge=point(1,-.093,-.102,1.332)
  panel(co,'Oculus edge • copper',point(1,-.81,.473,1.927),edge,.342,.62,2.17 if 'flagged' in sc().get('Variant','').split('+') else 6.9,'#ffd29b',46.)
  panel(co,'Writing slot • kel',point(1,-.768,-1.336,1.75),edge,.11,.948,1.33 if 'flagged' in sc().get('Variant','').split('+') else 1.6,'#a3cbf1',51.)

 if 'clerestory' in sc().get('Variant','').split('+'):
  # The two outer lights of the high arcade cross the upper third of
  # the convex shields. The grille remains visible through its foot.
  for i,(x,y,z,w,h,p,c) in enumerate([
   (-.196,-1.154,2.354,.212,.468,5.41,'#ffe3bc'),
   (.029,-1.172,2.391,.056,.468,1.306,'#f3e4ce'),
   (1.079,-.576,2.213,.24,.584,5.32,'#a9cfff'),
   (1.108,-.342,2.215,.062,.584,1.414,'#caeaff')]):
   o=panel(co,'Clerestory • %02d'%i,point(1,x,y,z),point(1,.061,-.248,1.29),w,h,p,c,39.)
   o.visible_diffuse=False
   o.visible_volume_scatter=False

def restrict_to_mask(photo,co):
 from lib.craft import collection,sc
 target=collection('Reflections • optical filters',False)
 for o in sc().objects:
  if o.name.startswith('Thenn • Mask • pierced oculars') and o.type=='MESH':
   target.objects.link(o)
 if not target.objects:raise RuntimeError('Missing shield')
 total=0
 for o in list(photo.objects)+list(co.objects):
  if o.type=='LIGHT' and o.name.startswith(('Clerestory •','Ocular •')):
   o.light_linking.receiver_collection=target
   o.visible_diffuse=False
   o.visible_glossy=True
   o.data.specular_factor=1.
   o.visible_volume_scatter=False
   high=o.name.startswith('Clerestory')
   o.data.energy*=.114 if high else .031
   if 'amberglass' in sc().get('Variant','').split('+'):
    # Keep the larger window near the brow, with a dimmer lower bar.
    index=int(o.name[-1])
    if high:
     o.data.size*=.77 if index%2==0 else 1.
     o.data.energy*=(.208,.116,.267,.204)[index]
    else:o.data.energy*=(.281,.304,.173,.124)[index]
   total+=1
 if total!=8:raise RuntimeError('Unexpected number of optical panels: %d'%total)
