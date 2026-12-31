"""Measure the turn from forearm to metacarpus on the baked rig.
Blender CLI example -- production:S21:Vela.Eran:1-36 alternate:S21:Vela.Eran:1-36
Angle is the total bend. The component along the thumb axis helps distinguish
a side bend from folding the hand towards the palm, independent of pronation.
"""
from pathlib import Path
import sys,os,math,csv
import bpy
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[2]
D=ROOT/'work/audit/stance'
D.mkdir(exist_ok=True,parents=True)
def measure(code):
 label,shot,names,span=code.split(':')
 path=ROOT/('delivery/Blender' if label=='production' else 'work/'+label)/(shot+'.blend')
 bpy.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
 arm={x:bpy.data.objects[x+'  •  performance'] for x in names.split('.')}
 s=bpy.context.scene
 for o in s.objects:
  if o.type not in ('EMPTY','ARMATURE'):o.hide_viewport=True
 start,stop=map(int,span.split('-'));rows=[];last={}
 for f in range(start,stop+1):
  s.frame_set(f)
  for name,ob in arm.items():
   bones=ob.pose.bones
   for side in ('L','R'):
    key=name+'.'+side
    def grab(n):return bones[n+'.'+side]
    ax=grab('Sleeve').vector.normalized()
    y=grab('Palm').vector.normalized()
    v=grab('finger2-1').head-grab('finger5-1').head
    z=v.cross(y).normalized()
    x=y.cross(z).normalized()
    def turn(axis):return math.degrees(math.atan2(-ax.dot(axis),ax.dot(y)))
    rot=grab('Palm').matrix.to_quaternion()
    u=last.get(key,rot).rotation_difference(rot).angle
    last[key]=rot
    rows.append([f,key]+[round(v,2) for v in (math.degrees(ax.angle(y)),turn(x),turn(z),math.degrees(min(u,2*math.pi-u)))])
 with (D/(shot+'_'+label+'_wrist.csv')).open('w') as file:
  w=csv.writer(file)
  w.writerow(['frame','role','bend_deg','toward_thumb_deg','normal_deg','rotation_per_frame_deg'])
  w.writerows(rows)
 for key in sorted(last):
  a=[r for r in rows if r[1]==key]
  peaks=[max(a,key=lambda r:abs(r[i])) for i in range(2,6)]
  print(shot,label,key,*['%.1f@%d'%(r[i],r[0]) for i,r in enumerate(peaks,2)],flush=True)
for arg in sys.argv[sys.argv.index('--')+1:]:measure(arg)
