"""Radius check along linear collection-instance flights, in stage metres.
Call with a .blend path, optionally a different animated empty name.
Checks static renderable mesh surfaces in the evaluated scene at mid-flight.
The sphere contains the articulated hull at any bank, including its nose.
Traffic and volumetric boundaries are excluded from the architectural test.
"""
import argparse,sys,math,os,json
from pathlib import Path
import bpy
import numpy as np
from mathutils import Matrix,Vector
from mathutils.bvhtree import BVHTree
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('file',type=Path)
p.add_argument('--craft')
p.add_argument('--reach',default=72.,type=float)
p.add_argument('--interval',default=.3,type=float)
p.add_argument('--out',type=Path,default=Path('work/audit/airspace'))
a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
s=a.file.stem
name=a.craft or {'S01':'First messenger','S02':'Outbound','S22':'The last courier','S24':'Last departure'}[s]
bpy.ops.wm.open_mainfile(filepath=str(a.file.resolve()),load_ui=False,use_scripts=False)
scene=bpy.context.scene
subject=bpy.data.objects[name]
def verts(me,M):
 v=np.empty(len(me.vertices)*3,'f')
 me.vertices.foreach_get('co',v)
 return v.reshape(-1,3)@np.array(M.to_3x3(),dtype='d').T+np.array(M.translation,dtype='d')
skip=set()
def hull(o,M):
 if o.name in skip and o.type!='MESH':return
 skip.add(o.name)
 if o.instance_collection:
  col=o.instance_collection
  for q in col.all_objects:
   yield from hull(q,M@Matrix.Translation(-col.instance_offset)@q.matrix_world)
 if o.type=='MESH' and len(o.data.vertices):
  yield verts(o.data,M)
def location(f):
 scene.frame_set(f)
 d=bpy.context.evaluated_depsgraph_get()
 for it in d.object_instances:
  if it.object.name==name:return it.matrix_world.copy()
 raise ValueError('Empty not evaluated: '+name)
frames=[1,round(scene.frame_end*.25),round(scene.frame_end*.74),scene.frame_end,round(scene.frame_end*.5)]
matrices=[location(f) for f in frames]
x,y,z,w,m=[np.array(t.translation,dtype='d') for t in matrices]
scale=np.array(matrices[-1].to_scale(),dtype='d')
assert np.max(np.abs(scale-scale[0]))<.001
start=x;end=w
direction=end-start
length=np.linalg.norm(direction);direction/=length
for t in (y,z,m):
 d=(t-start)@direction
 assert -.01<=d<=length+.01 and np.linalg.norm(t-start-d*direction)<.003
c=np.concatenate(list(hull(subject,Matrix.Identity(4))),0)
R=float(np.linalg.norm(c,axis=1).max()*scale[0])
print('Airspace',s,name,frames,start,end,'radius',R,flush=True)
# Trim the fixed triangles into an oriented rectangular tube, then
# sample its minimum distance to the flying origin on the centreline.
v0=np.cross(direction,np.array((0.,0.,1.)))
v0/=np.linalg.norm(v0);v1=np.cross(direction,v0)
basis=np.stack([direction,v0,v1],axis=1)
r=a.reach+R
lo=np.array([-r]*3);hi=np.array([length+r,r,r])
d=bpy.context.evaluated_depsgraph_get()
seen=set();pts=[];faces=[];labels=[];offset=0
excluded=set()
for it in d.object_instances:
 o=it.object
 if o.type!='MESH' or o.hide_render or o.name in skip:continue
 pa=it.parent
 if (pa and pa.animation_data and pa.animation_data.action) or (o.animation_data and o.animation_data.action):
  if pa:excluded.add(pa.name)
  continue
 if any(t in o.name for t in ['Fine air','Aerosol','Atmosphere','Fog volume','Air vessel','Steam •']):continue
 M=it.matrix_world.copy()
 if len(o.data.vertices)<3:continue
 box=(np.array(o.bound_box)@np.array(M.to_3x3()).T+np.array(M.translation)-start)@basis
 if np.any(box.min(0)>hi) or np.any(box.max(0)<lo):continue
 key=(o.name,tuple(np.array(M).round(5).flat))
 if key in seen:continue
 seen.add(key)
 if o.data.materials and all(m and m.node_tree and any(n.type=='OUTPUT_MATERIAL' and n.inputs['Volume'].is_linked and not n.inputs['Surface'].is_linked for n in m.node_tree.nodes) for m in o.data.materials):continue
 cloud=(verts(o.data,M)-start)@basis
 tri=np.empty((len(o.data.loop_triangles),3),'i')
 o.data.loop_triangles.foreach_get('vertices',tri.ravel())
 good=np.ones(len(tri),bool)
 for k in range(3):
  q=cloud[tri,k]
  good&=(q.min(1)<=hi[k])&(q.max(1)>=lo[k])
 if not np.any(good):continue
 ids,idx=np.unique(tri[good],return_inverse=True)
 pts.append(cloud[ids]);faces.append(idx.reshape(-1,3)+offset)
 offset+=len(ids)
 labels.extend([o.name]*len(faces[-1]))
n=math.ceil(length/a.interval)
minimum=r;frame_x=None;surface=None;near=None
if faces:
 bvh=BVHTree.FromPolygons(np.concatenate(pts),np.concatenate(faces),all_triangles=True)
 for q in np.linspace(0.,length,n+1):
  point,normal,i,dist=bvh.find_nearest((q,0.,0.),minimum)
  if dist is not None and dist<minimum:
   minimum=dist;frame_x=q;surface=labels[i]
   near=(start+np.array(point,dtype='d')@basis.T).tolist()
reserve=minimum-R-.5*length/n
info={'shot':s,'craft':name,'length':round(length,3),'radius':round(R,3),'step':round(length/n,4),'count':n+1,'distance_to_mesh':round(minimum,3),'sphere_margin':round(reserve,3),'from_start':None if frame_x is None else round(frame_x,3),'near':near,'surface':surface,'triangles':len(labels),'exclusions':'Animated parents, animated geometry and volume bounds. Static mesh sample at the middle of shot.'}
print(json.dumps(info,default=float,ensure_ascii=False),flush=True)
a.out.mkdir(exist_ok=True,parents=True)
(a.out/(s+'_'+a.file.parent.name+'.json')).write_text(json.dumps(info,default=float,ensure_ascii=False,indent=2)+'\n')

