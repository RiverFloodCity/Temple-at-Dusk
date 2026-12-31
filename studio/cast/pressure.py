"""Two-hand training hold. Editable local correction for compression against the leather grip."""
from cast.rig import *

def fitwrap(a,f=58,sides=SIDES):
 # The fingers were keyed in palm space. Transfer the pressure imprint back through
 # the skinning rotations at a calibration pose, once, before mesh subdivision.
 s=sc();previous=s.frame_current;s.frame_set(f)
 rig=a.armature
 guard=a.prop=='pike'
 obj=next(o for o in a.co.objects if ('paired emitters' if guard else 'hilt • machined') in o.name)
 R=obj.matrix_world.inverted()
 scale=a.H*.0092/.016 if guard else .74*a.H/1.32
 for si,side in sides:
  hand=next(o for o in a.co.objects if 'Hand  /  '+side in o.name)
  blend=next(m for m in hand.modifiers if m.type=='SUBSURF')
  blend.show_viewport=False
  dag=b.context.evaluated_depsgraph_get()
  mesh=hand.evaluated_get(dag).data
  trans=R@hand.matrix_world
  T=trans.inverted().to_3x3()
  poses={g.index:(rig.pose.bones[g.name].matrix@a.bones[g.name].inverted()).to_quaternion().normalized() for g in hand.vertex_groups}
  ds={}
  for v,w in zip(mesh.vertices,hand.data.vertices):
   p=(trans@v.co)*1000/scale
   rho=hypot(p.x,p.y)
   if rho>=23 or abs(p.z+49.)>97:continue
   # 16 mm handle, 17.06 mm ribs plus clearance for subdivision.
   collar=0. if guard else step(p.z,42.,45.)
   delta=(17.18+collar*1.25)-rho
   push=.5*(delta+sqrt(delta*delta+.58**2))+.29*max(0.,delta-0.52)
   q0=poses[max(w.groups,key=lambda g:g.weight).group]
   accum=np.zeros(4)
   for g in w.groups:
    q=poses[g.group]
    accum+=np.array(q)*(g.weight if q.dot(q0)>0. else -g.weight)
   q=Q(accum).normalized()
   ds[v.index]=q.inverted()@(T@V((p.x,p.y,0)).normalized())*(push*scale*.001)
  blend.show_viewport=True
  hand.shape_key_add(name='Basis')
  key=hand.shape_key_add(name='Grip • palm and fingertips',from_mix=False)
  for i,d in ds.items():key.data[i].co+=d
  key.value=1.
  if 'knuckle' in s.get('Variant','').split('+'):
   from cast.compression import imprint
   imprint(rig,hand,obj,scale)
 s.frame_set(previous)

