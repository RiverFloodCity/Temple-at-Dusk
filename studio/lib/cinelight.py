"""A portable narrow bounce above lens, with a soft return on the eye surfaces only."""
from lib.craft import *
def glint(a):
 c=sc().camera
 targets=collection('Reflectors • eye surfaces',False)
 for o in sc().objects:
  if ' • eyes / high-poly' in o.name:targets.objects.link(o)
  if 'pewter' in a.variant and 'Nautolan • eye ' in o.name:targets.objects.link(o)
 co=collection('97    /   Eye light')
 # Keep light off the lens axis. A small glint, rather than a ring around the pupil.
 distance={'S04':4.2,'S06':5.1,'S08':2.1,'S11':2.44,'S15':4.3,
           'S17':4.35,'S18':2.1,'S19':7.,'S20':2.6,'S21':4.2}.get(a.shot,3.)
 continuing=a.shot=='S21' and 'sundial' in a.variant
 if continuing:distance=2.6
 side=1 if continuing or a.shot in ('S06','S18','S20') else -1
 pieces=[(-.211,.152,-.13,.116,.069,.813),(-.289,.124,-.143,.024,.031,.066)]
 if continuing or a.shot in ('S06','S20','S17'):
  pieces=[(-.442,.126,-.674,.123,.069,1.12),(.49,.162,-.619,.116,.069,.995),(.21,.126,-.25,.086,.036,.331)]
 if a.shot=='S11':
  pieces=[(-.216,.157,-.134,.122,.052,.472)]
 mini='iris' in a.variant
 if mini and a.shot=='S08':
  pieces=[(-.211,.172,-.139,.061,.044,.931),(.418,.172,-.426,.046,.039,.77)]
 elif mini and a.shot=="S11":
  pieces=[(-.216,.157,-.134,.055,.042,.514)]
 elif mini:pieces=[(x,y,z,.58*w,.586*h,.837*p) for x,y,z,w,h,p in pieces]
 if 'pewter' in a.variant and a.shot=='S18':
  pieces=[(.173,.129,-.239,.167,.053,1.212),(.261,.132,-.234,.012,.041,.123),(-.344,.081,-.313,.025,.168,.663)]
 for i,(x,y,z,w,h,p) in enumerate(pieces):
  loc=(side*x*distance,y*distance,z*distance)
  o=light('Silk edge '+str(i+1),loc,'AREA',p*(distance**2),'#ffe1b9' if i else '#deeaff',co,to=(0,0,-distance),size=w*distance,h=h*distance,parent=c)
  o.light_linking.receiver_collection=targets
  o.data.diffuse_factor=0.;o.data.volume_factor=0.
  o.visible_diffuse=False;o.visible_volume_scatter=False
  if 'strong' in a.variant:o.data.energy*=3.2
  if 'candle' in a.variant:o.data.energy*=(4.11 if a.shot=='S11' else 3.86)
 if 'candle' in a.variant and a.shot=='S08':
  # A small warm return aligned with the reading desk across the aisle.
  o=light('Reflection of the desk lamp',(-.65,-23.828,2.6),'AREA',32.56,'#ffe4ba',co,to=(2.16,-22.921,1.507),size=.238,h=.181)
  o.light_linking.receiver_collection=targets
  o.data.diffuse_factor=0.;o.data.volume_factor=0.
  o.visible_diffuse=False;o.visible_volume_scatter=False
 for k in targets.objects:
  if mini:continue
  for n in k.active_material.node_tree.nodes:
   if n.bl_idname=='ShaderNodeBsdfPrincipled' and n.inputs['Metallic'].default_value<.5:
    n.inputs['Roughness'].default_value=.135
    n.inputs['Specular IOR Level'].default_value=.367
 if a.shot=='S15' and 'foyer' in a.variant:
  # The tall lights either side of the door reflected in the wet cap.
  for side in (-1,1):
   o=light('Porcelain side of the car',(side*1.048,-7.663,1.903),'AREA',4.913 if side==1 else 3.576,'#ffe2c9',co,to=(.044,-8.41,1.689),size=.149,h=.545)
   o.light_linking.receiver_collection=targets
   o.visible_volume_scatter=False
   if 'egress' in a.variant:
    value=o.data.energy
    for f,u in [(1,1.),(32,1.),(44,.57),(56,.011),(64,0.)]:key(o.data,'energy',f,value*u)
  o=light('Ivory bounce • open door',(-.077,-5.819,1.989),'AREA',42.56,'#cde0ff',co,to=(-.077,-8.329,1.736),size=1.353,h=.708)
  o.light_linking.receiver_collection=targets
  o.visible_volume_scatter=False
  if 'egress' in a.variant:
   for f,u in [(1,1.),(32,.995),(43,.62),(55,.184),(63,.031),(69,0.)]:key(o.data,'energy',f,42.56*u)
 if 'silklight' in a.variant.split('+'):
  assert len(targets.objects)>0
  local_window(a)
 print('EYE LIGHT',len(targets.objects),flush=True)

def local_window(a):
 # Return from the facing aisle. The chroma of the two boards differs
 # slightly to keep an edge on the cornea even when the face turns.
 targets=next(x for x in db.collections if x.name.startswith('Reflectors • eye surfaces'))
 co=next(x for x in db.collections if 'Eye light' in x.name)
 h=a.shot=='S06';d=4.7 if h else 2.9
 final='silklight' in a.variant.split('+')
 split='split' in a.variant.split('+') and not final
 power=(2.11 if h else 1.54)*(3.8 if split else 1.)
 lights=[]
 for side in [-1,1]:
  o=light('Eye • clerestory return',(d*.22*side,-.034*d,-.256*d),'AREA',
          power*d*d,'#ffd7b4' if side==1 else '#ecf4ff',co,
          to=(.0,0.,-d),size=.31*d,h=.173*d,parent=sc().camera)
  o.light_linking.receiver_collection=targets
  o.visible_volume_scatter=False;o.data.volume_factor=0.
  if final or 'linen' in a.variant:
   o.visible_glossy=False
   o.data.energy*=.836 if h else .6
   if final and h:
    initial=o.data.energy
    for f,u in ((1,1.),(58,1.),(119,1.16),(144,1.159)):
     key(o.data,'energy',f,u*initial)
  if 'return' in a.variant and not final:
   o.visible_glossy=False
   o.data.energy*=1.193 if h else 1.306
  lights.append(o)
 if final or 'linen' in a.variant or 'return' in a.variant:
  o=light('Eye • north rose',(d*.118,d*.112,-.154*d),'AREA',
          (.412 if h else .221)*d*d,'#d8e5ff',co,
          to=(.0,0.,-d),size=.133*d,h=.095*d,parent=sc().camera)
  o.light_linking.receiver_collection=targets
  o.visible_volume_scatter=False;o.visible_diffuse=False
  o.data.diffuse_factor=o.data.volume_factor=0.
  lights.append(o)
 return lights
