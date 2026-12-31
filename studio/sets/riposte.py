"""Prompt return to guard in the first rank. Twist above the pelvis,
without heel slide or a change of the angle of either palm on the grip."""
from lib.craft import *
from cast.rig import about,qq,Z
def counter(degrees=25.4):
 s=sc()
 before=s.frame_current
 arm=next(o for o in s.objects if o.type=='ARMATURE' and o.name.startswith('Milo '))
 enabled=[o for o in s.objects if o.type in ('MESH','CURVES','CURVE') and not o.hide_viewport]
 for o in enabled:o.hide_viewport=True
 src={};orig={}
 bones=arm.pose.bones
 slots=['Base','Chest','Head','Prop']
 for f in range(55,98):
  s.frame_set(f)
  src[f]={j:bones[j].matrix@bones[j].bone.matrix_local.inverted() for j in slots}
  orig[f]={j:bones[j].rotation_quaternion.copy() for j in slots}
 # Match incoming / outgoing values and their tangents. The extra action
 # belongs to the wrist recovery, after the catching pose at full extension.
 for f,pose in src.items():
  u=step(f,56.,69.)*step(f,94.,70.)
  if u==.0:continue
  v=step(f,57.1,69.84)*step(f,94.7,71.01)
  origin=pose['Chest']@bones['Chest'].bone.head_local
  turn=about(origin,origin,qq(Z,u*degrees))
  pose['Chest']=turn@pose['Chest']
  pose['Prop']=turn@pose['Prop']
  point=turn@pose['Head']@bones['Head'].bone.head_local
  # Keep the head trained on the remote, with less than two frames of lag.
  pose['Head']=about(point,point,qq(Z,-v*degrees*.98))@turn@pose['Head']
  for j in ('Chest','Prop','Head'):
   pb=bones[j]
   loc=pb.bone.matrix_local
   value=pose[pb.parent.name].inverted()@pose[j] if pb.parent else pose[j]
   motion=loc.inverted()@value@loc
   q=motion.to_quaternion()
   if q.dot(orig[f][j])<0:q.negate()
   key(pb,'rotation_quaternion',f,q)
   key(pb,'location',f,motion.translation)
 for o in enabled:o.hide_viewport=False
 s.frame_set(before)
 s['Movement • recovery']='Chest, head and prop. Frames 57–93, '+str(degrees)+' degrees.'

