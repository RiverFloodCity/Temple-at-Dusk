"""Frame the entire set of graduated circles, measured on the saved lens.
Re-evaluates the actual collection instance and the camera projection matrix
in a fresh Blender session. Includes the camera's rise and the ring markers.
Frame numbers in this record belong to NorthLight.blend, not S07.
"""
from pathlib import Path
import argparse,sys,csv,time
import bpy as b
import numpy as np
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'studio'))
from northline import SHIFT,FRAME_COUNT
obj='Astrolabe • orbital scales'
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--publish',action='store_true')
p.add_argument('--stride',type=int,default=1)
a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
assert a.stride>0 and (not a.publish or a.stride==1)
b.ops.wm.open_mainfile(filepath=str(root/'delivery/Blender/NorthLight.blend'),load_ui=False,use_scripts=False)
s=b.context.scene
assert s.camera.name==SHIFT and s.frame_end==FRAME_COUNT
size=(s.render.resolution_x,s.render.resolution_y)
assert size[0]*9==size[1]*16 and s.render.pixel_aspect_x==s.render.pixel_aspect_y
scope=range(3325,FRAME_COUNT+1,a.stride)
rows=[]
t0=time.monotonic()
start=None
for frame in scope:
 s.frame_set(frame)
 dg=b.context.evaluated_depsgraph_get()
 camera=s.camera.evaluated_get(dg)
 proj=camera.calc_matrix_camera(dg,x=size[0],y=size[1])
 view=camera.matrix_world.normalized().inverted()
 points=[]
 for item in dg.object_instances:
  o=item.object
  if o.name!=obj or o.hide_render:continue
  co=np.empty((len(o.data.vertices),3),'f')
  o.data.vertices.foreach_get('co',co.ravel())
  affine=np.asarray(proj@view@item.matrix_world)
  v=co@affine[:,:3].T+affine[:,3]
  assert v[:,3].min()>.01 and (abs(v[:,2])<v[:,3]).all()
  xy=.5+.5*v[:,:2]/v[:,3:4]
  points.append(xy)
 if len(points)!=1:raise ValueError((frame,len(points)))
 xy=points[0]
 if start is None:
  start=len(xy)
  print(len(xy),'vertices in the active camera',flush=True)
 assert start==len(xy)
 l,d=xy.min(axis=0)
 r,u=1.-xy.max(axis=0)
 result=[frame,start,camera.data.lens,camera.data.shift_y,*[v*100. for v in (l,r,d,u)]]
 if (frame-3325)%60==0:print(frame,np.round(result[4:],4),round(time.monotonic()-t0,2),flush=True)
 rows.append(result)
m=np.array(rows)
for i,name in enumerate(('left','right','bottom','top')):
 k=m[:,4+i].argmin()
 print(name,int(m[k,0]),'%.5f %%'%m[k,4+i],flush=True)
if a.publish:assert len(rows)==372 and m[:,4:].min()>2.
out=root/('delivery/Documentation/Ledger/Walk' if a.publish else 'work/audit')/'Rim.csv'
with out.open('w',newline='') as f:
 w=csv.writer(f)
 w.writerow(['frame','vertices','lens_mm','shift_y','left_pct','right_pct','bottom_pct','top_pct'])
 for r in rows:w.writerow(r[:2]+[round(float(x),6) for x in r[2:]])

