"""Plan view for the listening walk. Read the linked scenery after
modifiers and collection transforms. Three cuts, at shin, chest and
clerestory level. The bridge, steps and interior have different datums.
Run inside Blender from the project directory. Nothing is saved to a scene.
"""
import sys,os
from pathlib import Path
import numpy as np
import bpy as b
R=Path(__file__).resolve().parents[2]
stage=R/'delivery/Blender/NorthLight.blend'
dest=R/'work/audit/sections/north_plan.npz'
dest.parent.mkdir(parents=True,exist_ok=True)
b.ops.wm.open_mainfile(filepath=str(stage),load_ui=False,use_scripts=False)
s=b.context.scene
s.frame_set(1)
dg=b.context.evaluated_depsgraph_get()
layers={'toe':.346,'wall':1.366,'high':5.554}
sections={key:[] for key in layers}
# World plan map: west is left. NorthLight uses x west, y towards the Temple.
u0,u1=-62.,140.
v0,v1=-231.,139.
a,b0=-27.14,-8.9
slope=4.65/(b0-a)
def area(p):
 return (p[:,0]>=u0)&(p[:,0]<=u1)&(p[:,1]>=v0)&(p[:,1]<=v1)
def cross(v,tri,height):
 z=v[:,2]-height
 signs=(z>=0)[tri]
 mask=signs.any(axis=1)&~signs.all(axis=1)
 if not mask.any():return
 row=tri[mask];previous=np.roll(row,1,axis=1)
 changes=(z[row]>=0)!=(z[previous]>=0)
 j,k=row[changes],previous[changes]
 section=v[j,:2]+(v[k,:2]-v[j,:2])*(z[j]/(z[j]-z[k]))[:,None]
 return section.reshape(-1,2,2)
def section(v,faces,d):
 for lo,hi,c,q in [(v0,a,0,-4.65),(a,b0,slope,-4.65-slope*a),(b0,v1,0,0)]:
  if v[:,1].max()<lo or v[:,1].min()>hi:continue
  pieces=cross(v,faces,c*v[:,1]+q+d)
  if pieces is None:continue
  # Clip at the two elevation changes, even on very long flights.
  valid=(pieces[:,:,1].max(axis=1)>lo)&(pieces[:,:,1].min(axis=1)<=hi)
  pieces=pieces[valid]
  for i in (0,1):
   anchor=pieces[:,i]
   yat=anchor[:,1]
   edge=yat.clip(lo,hi)
   cond=np.where(yat!=edge)[0]
   if cond.size:
    dv=pieces[cond,1-i]-anchor[cond]
    w=(edge[cond]-yat[cond])/dv[:,1]
    anchor[cond]+=w[:,None]*dv
  mid=pieces.mean(axis=1)
  within=area(mid)&(np.linalg.norm(pieces[:,1]-pieces[:,0],axis=1)>.006)
  if within.any():yield pieces[within].astype('f')

count=0
for item in dg.object_instances:
 o=item.object
 if o.type!='MESH' or o.hide_render or not item.show_self:continue
 if o.name.startswith(('Fine air','Cloud','Air •','Air space','Air /','Soft mist','Far city','Atmosphere')):continue
 M=np.asarray(item.matrix_world)
 hull=np.asarray(o.bound_box)@M[:3,:3].T+M[:3,3]
 lo,hi=hull.min(axis=0),hull.max(axis=0)
 if lo[0]>u1 or hi[0]<u0 or lo[1]>v1 or hi[1]<v0 or lo[2]>6 or hi[2]<-4.65:continue
 if max(hi[:2]-lo[:2])<.048:continue
 mesh=o.data
 p=np.empty((len(mesh.vertices),3),'f')
 mesh.vertices.foreach_get('co',p.ravel())
 points=p@M[:3,:3].T+M[:3,3]
 tri=np.empty((len(mesh.loop_triangles),3),'i')
 mesh.loop_triangles.foreach_get('vertices',tri.ravel())
 for label,offset in layers.items():
  if lo[2]>offset or hi[2]<offset-4.65:continue
  sections[label].extend(section(points,tri,offset))
 count+=1
pack={key:np.vstack(l) for key,l in sections.items()}
np.savez_compressed(dest,**pack)
print(stage.name,count,{k:v.shape[0] for k,v in pack.items()},flush=True)
sys.stdout.flush();os._exit(0)
