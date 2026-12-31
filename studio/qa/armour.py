"""Measure the three line troops on the north platform.

In Blender, after --, give a path to a single S24.blend and a simple
label. Default: the film take. The output goes under work/audit. Run
from the project root with an empty factory scene and --disable-autoexec.

Distances are samples along local transverse rays, in millimetres,
from vertices to the torso or to the equipment around the waist.
Negative numbers indicate a possible overlap. A blank means no ray
hit the other part within 145 mm. For triangle intersections, see
rank.py --roles Ivory.Azure.Kite. Shoulder, elbow and wrist positions
are expressed in the pelvis frame with +X outward, +Y forward.
"""
import bpy as b
import sys, math, numpy as np, csv, hashlib
from mathutils.bvhtree import BVHTree
from pathlib import Path
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
src=Path(args[0] if args else 'delivery/Blender/S24.blend').resolve()
names=['Ivory','Azure','Kite']
step=1
label=args[1] if len(args)>1 else 'screen'
assert label.isalnum()
root=Path('work/audit')
root.mkdir(exist_ok=True,parents=True)
with src.open('rb') as h: sha=hashlib.file_digest(h,'sha256').hexdigest()
def measurements(rig,pelvic,side):
 bones=rig.pose.bones
 torso=bones['Chest'].bone.matrix_local@bones['Chest'].matrix.inverted()
 upper=bones['Arm.'+side];lower=bones['Sleeve.'+side]
 k=1 if side=='L' else -1
 u=(torso.to_3x3()@(upper.tail-upper.head)).normalized()
 angle=math.degrees(math.asin(np.clip(k*u.x,-1,1)))
 def xyz(p):
  v=pelvic@p
  return np.array([k*v.x,-v.y,v.z])*1000.
 x,y,z=xyz(upper.head),xyz(lower.head),xyz(lower.tail)
 v=y-x;w=z-y
 bend=math.degrees(math.acos(np.clip(v@w/(np.linalg.norm(v)*np.linalg.norm(w)),-1,1)))
 return np.round([angle,bend,*x,*y,*z],3)
keys=('shoulder','arm','forearm','hand')
moves={}
groups={
 'chest':('Cuirass','Abdominal','Service carrier','Propulsion','Front plate','Vacuum seal','Back plate'),
 'waist':('Belt •','Webbing','Hip •','Kama •','Pelvic guard','Pistol •','Thigh • external','Abductor guard','Rear service tab'),
 'shoulder':('Shoulder •','Spaulder •'),
 'arm':('Bicep •',),
 'forearm':('Bracer •',),
 'hand':('Glove •','Hand  /'),
}
def group(n):return next((g for g,tag in groups.items() if n.startswith(tag)),None)
with b.data.libraries.load(str(src),link=False) as (ref,links):
 links.objects=[a for a in ref.objects if any(a in (n+'  •  performance',n+' / blocking') or (a.startswith(n+' • ') and group(a.split(' • ',1)[1])) for n in names)]
s=b.context.scene
by={n:{k:[] for k in groups} for n in names}
for obj in links.objects:
 s.collection.objects.link(obj)
 if obj.type!='MESH':continue
 n,part=obj.name.split(' • ',1)
 for m in obj.modifiers:
  if m.type=='SUBSURF':m.levels=m.render_levels
 by[n][group(part)].append(obj)
for n,d in by.items():print('reading',n,*[k+':'+str(len(v)) for k,v in d.items()],flush=True);assert all(d.values())
def surface(o,frame,faces=False):
 v=o.evaluated_get(dg)
 mat=np.asarray(frame@v.matrix_world)
 x=np.empty((len(v.data.vertices),3),'f')
 v.data.vertices.foreach_get('co',x.ravel())
 p=x@mat[:3,:3].T+mat[:3,3]
 if faces:
  a=np.empty((len(v.data.loop_triangles),3),'i')
  v.data.loop_triangles.foreach_get('vertices',a.ravel())
  return p,a
 return p
def block(objs,frame):
 v=[];t=[];idx=[];j=0
 for o in objs:
  x,tri=surface(o,frame,True)
  v.append(x);t.append(tri+j);j+=len(x);idx.extend([o.name]*len(tri))
 v=np.vstack(v)
 return BVHTree.FromPolygons(v,np.vstack(t),all_triangles=True),v.min(0),v.max(0),idx
rows=[]
for f in range(1,193,step):
 s.frame_set(f)
 dg=b.context.evaluated_depsgraph_get()
 for n,d in by.items():
  rig=b.data.objects[n+'  •  performance']
  hip=rig.pose.bones['Base']
  M=hip.bone.matrix_local@hip.matrix.inverted()@rig.matrix_world.inverted()
  for side in 'LR':
   moves[n,side,f]=measurements(rig,hip.bone.matrix_local@hip.matrix.inverted(),side)
  walls={v:block(d[v],M) for v in ('chest','waist')}
  for k in ('shoulder','arm','forearm','hand'):
   for o in d[k]:
    arm=surface(o,M)
    side='L' if arm[:,0].mean()>0 else 'R'
    sign=1 if side=='L' else -1
    inward=(-sign,0.,0.)
    for groupName,(tree,lo,hi,materials) in walls.items():
     a=arm[(arm[:,1:]>=lo[1:]).all(1)&(arm[:,1:]<=hi[1:]).all(1)]
     if len(a)==0:continue
     # Start a little outside the shell to detect slight incursions too.
     x=sign*a[:,0];width=hi[0] if sign>0 else -lo[0]
     best=0.145;found=None
     for j in np.argsort(x):
      if x[j]-width>best:break
      p=a[j]+(.065*sign,0.,0.)
      co,normal,tid,r=tree.ray_cast(p,inward,best+.066)
      if tid is not None and r-.065<best:
       best=r-.065;found=(materials[tid],a[j])
     if found:
      mat,point=found
      rows.append([n,side,k,groupName,f,round(best*1000,2),o.name,mat,*np.round(point*1000,1)])
 if f%24==1:print('sweep',f,len(rows),flush=True)
clearance={}
for n,side,part,_,f,mm,*_ in rows:
 k=(n,side,f,part)
 clearance[k]=min(mm,clearance.get(k,mm))
header=['performer','side','frame','humerus_deg','bend_deg']
header += [i+'_'+j+'_mm' for j in ('shoulder','elbow','wrist') for i in 'xyz']
header += [k+'_gap_mm' for k in keys]+['blend_sha256']
out=root/('Armour_'+label+'.csv')
with out.open('w',encoding='utf-8',newline='') as h:
 w=csv.writer(h);w.writerow(header)
 for n,side,f in sorted(moves):
  w.writerow([n,side,f,*moves[n,side,f],*[clearance.get((n,side,f,k)) for k in keys],sha])
print('ARMOUR',out,len(moves),sha,flush=True)

