"""Measure a pair of eye-lines in a baked scene. Does not adjust faces.
Yaw and pitch are printed as deviations from the direction to the other
actor in the reference frame of the first actor's head. For example
-- work/inkE S08 Maela Nalo 50 120 2
"""
from pathlib import Path
from math import asin,atan2,degrees
import bpy,sys,csv
from mathutils import Vector as V
root=Path(__file__).resolve().parents[2]
d,shot,a,b,i,j,k=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.open_mainfile(filepath=str(root/d/(shot+'.blend')),load_ui=False,use_scripts=False)
sc=bpy.context.scene
for o in sc.objects:
 if o.type not in ('ARMATURE','EMPTY'):o.hide_viewport=True
def actor(n):return sc.objects[n+'  •  performance']
def midpoint(c):return c.matrix_world@((c.pose.bones['Gaze.L'].head+c.pose.bones['Gaze.R'].head)*.5)
def rel(o,key):
 x=o.pose.bones[key]
 return (o.matrix_world@x.matrix@x.bone.matrix_local.inverted()).to_3x3()
def shoot(o,q):
 inv=rel(o,'Head').inverted()
 delta=(midpoint(q)-midpoint(o)).normalized()
 gaze=(inv@(rel(o,'Gaze.L')@V((0,-1,0))+rel(o,'Gaze.R')@V((0,-1,0)))).normalized()
 aim=(inv@delta).normalized()
 pan=lambda u:degrees(atan2(u.x,-u.y))
 pitch=lambda u:-degrees(asin(u.z))
 return [degrees(aim.angle(gaze)),pan(aim)-pan(gaze),pitch(aim)-pitch(gaze),pan(gaze),pitch(gaze),pan(aim),pitch(aim)]
rows=[]
for f in range(int(i),int(j)+1,int(k)):
 sc.frame_set(f)
 A=actor(a);B=actor(b)
 rows.append([f]+[round(x,2) for x in shoot(A,B)+shoot(B,A)])
out=root/'work/audit/stance'/(shot+'_'+Path(d).name+'_'+a+'_'+b+'.csv')
out.parent.mkdir(exist_ok=True,parents=True)
with out.open('w') as src:
 w=csv.writer(src)
 w.writerow(['Frame']+[who+'_'+part for who in [a,b] for part in ['error','delta_yaw','delta_pitch','eye_yaw','eye_pitch','desired_yaw','desired_pitch']])
 w.writerows(rows)
print(out,flush=True)
