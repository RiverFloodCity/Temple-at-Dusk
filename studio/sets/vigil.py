"""Practical returns in the antechamber. The last two cameras share one track."""
from lib.masonry import *

def silk(co):
 variant=sc().get('Variant','').split('+')
 for o in co.objects:
  if o.type!='LIGHT':continue
  n=o.name
  if n.startswith('Copper across'):
   o.data.energy*=.723
   o.data.color=hexa('#ffc295')
  if n.startswith('Edge of the highway'):o.data.energy*=.463
  if n.startswith('Pool of apricot'):o.data.energy*=.626
  if n.startswith('Cold feather'):o.data.energy*=.75
  if n.startswith('Sky through'):
   o.data.energy*=.71
   o.data.color=hexa('#8098d5')
  if n.startswith('Shaft of moonlight'):o.data.energy*=.747
  if n.startswith('Stolen dusk'):o.data.energy*=.69
 # Broad daylight from a glazed arch off camera left. The second
 # leaf of the arch is stopped down to keep a little shape on the cheek.
 faces=collection('Skylight • far side',False)
 for o in sc().objects:
  if o.name.startswith('Eran • ') and o.type in ('MESH','CURVES','CURVE') and ('Head' in o.name or 'eyes /' in o.name or 'Hand ' in o.name or 'eyelash' in o.name or 'Brow' in o.name):faces.objects.link(o)
 p=panel(co,'Blue leaves • upper door',(-.375,-1.08,2.222),(.413,-.082,1.671),.938,1.643,6.476,'#c9d6ff',73)
 p.light_linking.receiver_collection=faces
 p=panel(co,'Blue leaves • side return',(1.485,-1.567,1.663),(.382,-.036,1.641),.309,1.372,2.829,'#97bcff',84)
 p.light_linking.receiver_collection=faces
 # A kick from the horizon on the unfurling fingertips and a broad,
 # low-level warm return off the paving.
 p=panel(co,'Burnished rail',(-.784,.663,1.248),(.048,-.242,.962),.343,.686,1.283,'#ffab6f',62)
 p.visible_glossy=False
 p=panel(co,'Under the thumb',(.313,-.751,.361),(.04,-.13,.86),.982,.362,.64,'#ffb796',68)
 p.visible_glossy=False
def bridge(o,leaving):
 # A continuous upward pan, a move back as they part and a crane through the space
 # left between them. Identical spline across the render boundary, including handles.
 keys=[(1,(-.292,-1.916,1.063),(.003,-.108,1.038),(-.018,-.091,.941),64),
  (28,(-.194,-1.708,1.046),(-.024,-.187,.999),(-.052,-.221,.978),67.32),
  (49,(-.114,-1.666,1.042),(.0,-.237,.996),(.003,-.276,.944),70.37),
  (59,(-.083,-1.728,1.063),(.0,-.216,1.022),(-.013,-.275,.953),69.18),
  (76,(-.284,-1.985,1.284),(-.026,-.158,1.26),(-.163,-.15,1.303),56.83),
  (94,(-.344,-2.424,1.511),(.017,-.113,1.559),(-.207,-.094,1.633),56.63),
  (115,(-.264,-2.521,1.58),(-.003,-.108,1.571),(-.058,-.076,1.631),58.41),
  (139,(.056,-2.641,1.522),(.009,-.08,1.522),(.233,-.075,1.613),54.55),
  (162,(.223,-3.149,1.459),(.027,-.037,1.372),(.336,-.073,1.572),48.66),
  (174,(.245,-3.457,1.437),(.038,-.005,1.326),(.32,-.075,1.461),46.595),
  (188,(.177,-3.243,1.476),(-.01,.17,1.287),(-.23,-.31,1.48),43),
  (199,(.086,-2.28,1.573),(-.059,.767,1.302),3.211,36),
  (214,(-.146,.221,2.317),(-1.021,4.26,.581),6.677,32),
  (231,(-.383,2.648,2.629),(-7.804,20.088,-12.506),197.,45),
  (252,(-.542,3.541,2.772),(-175.48,426.64,-319.7),542.,56),
  (264,(-.61,3.827,2.815),(-178.41,435.32,-326.725),561.,58)]
 if 'lounge' in sc().get('Variant','').split('+'):
  # Let the second vanishing point fall under the hairline. Keep the
  # narrow towers for the last, more distant beat.
  def chair(f,p):
   w=step(f,64,94)*step(f,154,111)
   return p[0]-.041*w,p[1]-.049*w,p[2]-.146*w
  keys=[(f,chair(f,p),*more) for f,p,*more in keys]
 elif 'transit' in sc().get('Variant','').split('+'):
  keys=[(f,(p[0]-.151*step(f,71,92)*step(f,134,110),*p[1:]),*more) for f,p,*more in keys]
 if 'sundial' in sc().get('Variant','').split('+'):
  # Ease below the lane until the two turn. As they return the look,
  # swing to the second side of the tower in the right of the frame.
  faint='reserve' in sc().get('Variant','').split('+')
  def fulcrum(f,p):
   hold=step(f,67,94)*step(f,140,107)
   turn=step(f,114,139)*step(f,177,144)
   alpha=.743 if faint else 1.
   return p[0]+alpha*(-.11*hold+.117*turn),p[1],p[2]+alpha*(-.153*hold+.081*turn)
  keys=[(f,fulcrum(f,p),*more) for f,p,*more in keys]
 if 'cast.Vela.35' in sc().get('Variant','').split('+'):
  # Begin the tilt a breath earlier, before the upward glance.
  # Retain the continuous camera move as we cross the balustrade.
  keys=[(f-3 if 75<=f<=94 else f,p,(x,y,z+(.136 if f==76 else .014 if f in (94,115,139) else 0.)),anchor,lens-(2.16 if f in (76,94,115) else 0.)) for f,p,(x,y,z),anchor,lens in keys]
 shift=168 if leaving else 0
 travel(o,[((f-1-shift)/(sc().frame_end-1),*pos) for f,*pos in keys])
 for f,t in [(1,4.73),(44,4.214),(60,4.214),(91,5.391),(120,4.636),(156,4.536),(195,5.58),(264,5.58)]:
  key(o.data.dof,'aperture_fstop',f-shift,t+(1.632 if 'cast.Vela.35' in sc().get('Variant','').split('+') and 82<f<=156 else .0))
 tags=sc().get('Variant','').split('+')
 if leaving and 'landfall' in tags:landfall(o,'quayglass' in tags)
 return o


def arcades(co):
 # The adjacent pair of uprights can read on the metalwork and the eye.
 # Shape the reflections only, without bleaching the visitor's cheek.
 cast=[o for o in sc().objects if o.name.startswith(('Vela • ','Eran • ')) or o.name.endswith((' · Vela',' · Eran'))]
 def link(n,predicate):
  receivers=collection(n,False)
  for o in cast:
   if predicate(o):receivers.objects.link(o)
  print('RETURN',n,len(receivers.objects),flush=True)
  return receivers
 finer='silversmith' in sc().get('Variant','').split('+')
 gems=link('Reflections • metalwork',lambda o:any(v in o.name for v in (['Pendant ','Stud '] if finer else ['Pendant ','Stud ','Spiral pin'])))
 brow=link('Reflections • brow',lambda o:'Head /' in o.name or ' • Hand ' in o.name)
 eyes=link('Reflections • between the arches',lambda o:' • eyes /' in o.name)
 hair=link('Reflections • auburn',lambda o:o.type=='CURVES' and o.name.endswith(' · Vela'))
 def bounce(collection,name,p,target,w,h,power,tint,only=True):
  if finer and collection==gems:power*=.178
  o=panel(co,name,p,target,w,h,power,tint,102)
  o.light_linking.receiver_collection=collection
  if only:
   o.data.diffuse_factor=0.;o.data.volume_factor=0.
   o.visible_diffuse=False;o.visible_volume_scatter=False
  return o
 if 'cast.Eran.3' in sc().get('Variant','').split('+'):
  # The blade of setting sun reflected by the copper rim of the
  # parapet, behind the hand where its outline starts to get lost.
  right_hand=link('Reflections • glove',lambda o:o.name.startswith(('Eran • Hand  /  R','Eran • Saber hand')))
  amber=link('Reflections • seven wells',lambda o:o.name.startswith('Vela • Necklace'))
  window=link('Reflections • lining',lambda o:'lined hood' in o.name or o.name.startswith('Vela • Head') or 'Saber hand' in o.name)
  bounce(right_hand,'Rim • last gleam',(.682,.082,1.164),(.114,-.256,.977),.183,.862,2.17,'#ffba77',False)
  bounce(right_hand,'Rim • long room',(-.693,-.841,1.223),(.114,-.251,.977),.193,.661,3.17,'#cbe2ff',False)
  bounce(amber,'Last glint',(-.028,-1.095,1.348),(-.386,-.145,1.252),.093,.446,2.929,'#ffda9b')
  bounce(window,'Reflected gauze',(.151,-.877,1.773),(-.412,-.154,1.456),.599,.786,2.343,'#e1d8ff',False)
 soft=(-.427,-.021,1.546)
 bounce(gems,'Light in the filigree',(-1.16,-.792,1.617),soft,.095,1.197,9.78,'#ffda99')
 bounce(gems,'Cold arc',(.148,-1.038,1.909),soft,.582,.146,10.37,'#bbdeff')
 bounce(hair,'Violet ribbon',(-.936,-1.263,2.319),soft,.689,1.576,4.873,'#dcbdde',False)
 bounce(brow,'Soft fill • reflected marble',(-1.337,-1.685,2.113),(.116,-.054,1.631),.862,1.862,12.07,'#ffd7ac')
 bounce(brow,'Pale sliver of blue',(1.261,-.817,2.328),(-.392,.082,1.574),.398,1.294,6.46,'#bbc7ed')
 crystal='crystal' in sc().get('Variant','').split('+')
 if not crystal:bounce(eyes,'Catch • west',(.627,-.264,1.859),(-.48,-.048,1.587),.097,.191,5.671,'#d3e2ff')
 bounce(eyes,'Catch • north',(-.397,-.648,1.871),(.471,-.082,1.637),.074,.136,1.247,'#ffe9cc')
 if finer:
  finial=link('Reflections • hairpin',lambda o:'Spiral pin' in o.name)
  bounce(finial,'Glance in the hairpin',(-1.318,-.819,1.748),soft,.214,1.063,.689,'#ffbd78')
  # Light from a long room opposite the entry, low in the cornea.
  left=link('Reflections • Vela',lambda o:o.name.startswith('Vela • eyes /'))
  if 'lampwick' in sc().get('Variant','').split('+'):
   # The upper rim catches a small reflection across the colonnade. It
   # falls naturally into shadow when his gaze leaves the far cheek.
   right=link('Reflections • Eran',lambda o:o.name.startswith('Eran • eyes /'))
   bounce(right,'Trace over the rail',(-.075,-.087,1.721),(.314,-.078,1.709),.046,.039,.068,'#e3ecff')
   stones=link('Reflections • jasper',lambda o: 'plain clasp' in o.name or 'Orders • enamel' in o.name)
   bounce(stones,'Pier • gold lip',(-.693,-1.183,2.117),(.283,-.081,1.41),.207,1.042,4.124,'#ffe3b9')
   bounce(stones,'Pier • room beyond',(1.553,-1.152,1.71),(-.077,-.121,1.416),.849,.311,4.972,'#acd2ff')
  if 'transit' in sc().get('Variant','').split('+'):
   glow='lounge' in sc().get('Variant','').split('+')
   if 'catchlight' in sc().get('Variant','').split('+'):
    # Sample a high point on the wet surface, reflecting the lintel to the right
    # of the knight, in the narrow arc between the upper lid and the iris.
    if crystal:bounce(left,'Opening under the lintel',(.092,.091,1.724),(-.327,-.115,1.609),.073,.061,.132,'#ffefda')
    else:bounce(left,'Opening under the lintel',(.113,.023,1.713),(-.326,-.118,1.607),.124,.073,.523,'#ffefda')
    bounce(left,'Lower marble',(.184,-.977,1.631),(-.411,-.053,1.591),.364,.287,.021,'#b1d2ff',False)
   else:
    bounce(left,'Upper window',(.366,-.283,1.631),(-.413,-.058,1.594),.08,.087,.52 if glow else 6.83,'#ffdab4')
    bounce(left,'West window',(.293,-.653,1.752),(-.413,-.061,1.606),.415,.113,.29 if glow else 1.093,'#d1e5ff')
    bounce(left,'Light from the arcade',(.147,-.886,1.624),(-.413,-.064,1.606),.331,.281,.071 if glow else .374,'#becfff',False)
  else:bounce(left,'West gallery',(.293,-.653,1.652),(-.413,-.061,1.606),.286,.148,12.084,'#ffdbae',False)
  for o in co.objects:
   if o.name.startswith('Edge of the highway'):o.data.energy*=.524
   if o.name.startswith('Sky through the arch') and abs(o.location.x)<.25:o.data.energy*=.681


def landfall(o,wide=False):
 # The distance and pull-back are continuous across the cut. Start turning
 # as they take a last step out of the aperture. Keep the tip of the rail
 # until the repeated outline of the landing ring takes its place.
 def curves(ob):
  ad=ob.animation_data
  return ad.action.layers[0].strips[0].channelbag(ad.action_slot).fcurves
 def ramp(t,a,b,edge):
  # Unit-integral trapezoid with raised cosine ends, zero acceleration
  # at the hold. This keeps both snap and smear out of the middle.
  d=b-a
  def low(t):return (t-edge/pi*sin(pi*t/edge))*.5
  u=min(max(t-a,0.),d)
  return (low(u) if u<edge else (d-edge-low(d-u) if u>d-edge else u-.5*edge))/(d-edge)
 def ease(f,a,b):
  t=min(max((f-a)/(b-a),0.),1.)
  return t*t*t*(10.+t*(-15.+t*6.))
 base=np.linspace(0,97,195)
 def replace(fc,fn):
  raw=[fn(f,fc.evaluate(f)) for f in base]
  fc.keyframe_points.clear();fc.keyframe_points.add(len(base))
  fc.keyframe_points.foreach_set('co',np.column_stack([base,raw]).astype('f').ravel())
  for pt in fc.keyframe_points:pt.interpolation='LINEAR'
  fc.update()
 late='crosslight' in sc().get('Variant','').split('+')
 def swing(f,origin):
  # The horizon and arcs of light must meet their old marks near the tail.
  v=rad((90.-3.19)-32.94*(ramp(f,21.5,69.25,10.9) if late else ramp(f,19.,70.,10.62)))
  return lerp(origin,v,ease(f,14.,21.)*(1.-ease(f,67.,84.)))
 def pan(f,origin):
  # In the later move, hold on the axis of their silhouettes a little longer.
  v=rad(3.143+19.49*(ramp(f,23.,66.,11.93) if late else ramp(f,16.,65.,12.4)))
  return lerp(origin,v,ease(f,12.,20.)*(1.-ease(f,61.,83.)))
 for fc in list(curves(o)):
  if fc.data_path!='rotation_euler':continue
  if fc.array_index==0:replace(fc,swing)
  if fc.array_index==2:replace(fc,pan)
 for fc in list(curves(o.data)):
  if fc.data_path=='lens':
   replace(fc,lambda f,v:v-(1.02 if late else 4.8 if wide else 2.58)*ease(f,20.,41.)*(1-ease(f,50.,75.)))

