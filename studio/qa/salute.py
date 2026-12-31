"""Where the visitor looks on the flight line. Run in Blender, after -- pass
one or more stage directories containing S24.blend. Coordinates in degrees
relative to south (-Y), positive toward +X. An eye line is not a constraint."""
from pathlib import Path
import sys,csv,math,bpy
from mathutils import Vector as V
root=Path(__file__).resolve().parents[2]
def bearing(v):
 return math.degrees(math.atan2(v.x,-v.y))
def observe(d):
 p=root/d/'S24.blend'
 bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=False,use_scripts=False)
 s=bpy.context.scene
 for o in s.objects:
  if o.type not in ('EMPTY','ARMATURE'):o.hide_viewport=True
 def actor(n):return s.objects[n+'  •  performance']
 a=actor('Rill')
 b=actor('Hawk')
 def bone(act,k):
  return act.pose.bones[k]
 def eye(act):
  return act.matrix_world@((bone(act,'Gaze.L').head+bone(act,'Gaze.R').head)*.5)
 def ray(act,k):
  x=bone(act,k)
  return (act.matrix_world@x.matrix@x.bone.matrix_local.inverted()).to_3x3()@V((0,-1,0))
 rows=[]
 for f in range(113,193):
  s.frame_set(f)
  e=eye(a);t=eye(b)
  if 'highseal' in s.get('Variant','').split('+'):
   bd=bone(b,'Head')
   t+=(b.matrix_world@bd.matrix@bd.bone.matrix_local.inverted()).to_3x3()@V((0,0,.01563))
  sight=(ray(a,'Gaze.L')+ray(a,'Gaze.R')).normalized()
  head=ray(a,'Head')
  path=V((9.827,-14.779,1.836))-e
  gap=lambda x,y:math.degrees(x.angle(y))
  rows.append([f]+[round(q,3) for q in (bearing(t-e),bearing(head),bearing(sight),bearing(path),gap(sight,t-e),gap(sight,path),gap(ray(b,'Head'),e-t),gap(sight,last) if rows else 0.,*t,*e,math.degrees(math.asin(sight.z)),math.degrees(math.asin((t-e).normalized().z)))])
  last=sight
 dest=root/'work/audit/stance'/('S24_'+p.parent.name+'_salute.csv')
 dest.parent.mkdir(exist_ok=True,parents=True)
 with dest.open('w') as fp:
  w=csv.writer(fp)
  w.writerow(['frame','helmet','head','eyes','exit','to_helmet','to_exit','visor_miss','eye_travel','visor_x','visor_y','visor_z','eyes_x','eyes_y','eyes_z','pitch_eyes','pitch_target'])
  w.writerows(rows)
 print(p.parent.name,'closest to visitor',min(rows,key=lambda l:l[7]),'change',max(rows,key=lambda l:l[8]),flush=True)
for d in sys.argv[sys.argv.index('--')+1:]:observe(d)

