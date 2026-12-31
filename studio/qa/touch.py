"""Screen the opposing hands in S20 at render subdivision. In the region
about the meeting point, project the hand vertices onto the opposite
surface. Negative local separations indicate small compression, not a
global test of garment intersections. Open cuffs are outside this region.
Blank fields mean that no vertex lies in the selected region.
Example after -- : --start 27 --stop 136
"""
import sys,os,csv,argparse
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'studio'))
from lib.craft import *
from mathutils.bvhtree import BVHTree
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('--stage',default='delivery/Blender')
p.add_argument('--start',type=int,default=27)
p.add_argument('--stop',type=int,default=136)
p.add_argument('--output',default='work/audit/Touch.csv')
args=p.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
b.ops.wm.open_mainfile(filepath=str(ROOT/args.stage/'S20.blend'),load_ui=False,use_scripts=False)
s=sc()
for ob in s.objects:
 if ob.type not in ('ARMATURE','EMPTY') and not ('Hand  /  ' in ob.name):ob.hide_viewport=True
 if 'Hand  /  ' in ob.name:
  for mod in ob.modifiers:
   if mod.type=='SUBSURF':mod.levels=mod.render_levels
cache={}
def surface(name,dg):
 obj=db.objects[name].evaluated_get(dg)
 m=obj.data
 v=np.empty((len(m.vertices),3),'f')
 m.vertices.foreach_get('co',v.reshape(-1))
 v=v@np.asarray(obj.matrix_world.to_3x3()).T+np.asarray(obj.matrix_world.translation)
 if name not in cache:cache[name]=[tuple(f.vertices) for f in m.polygons]
 return BVHTree.FromPolygons(v.tolist(),cache[name]),v
def pressure(a,t,sign):
 # Skip regions of either forearm that could give false signed distances due to the open wrist cuff.
 near=a[(a[:,0]*sign>-0.031)&(a[:,2]<1.017)&(a[:,2]>.764)]
 l=[]
 if not len(near):return [None]*5
 for v in near:
  p=V(v)
  pt,n,i,d=t.find_nearest(p)
  l.append((d*1000*(-1 if n.dot(p-pt)<0 else 1),*v))
 lo=min(l)
 return [*lo,sum(1 for x in l if x[0]<0)]
assert s.frame_start<=args.start<=args.stop<=s.frame_end
out=ROOT/args.output
out.parent.mkdir(exist_ok=True,parents=True)
hits=[]
with out.open('w',encoding='utf-8-sig',newline='') as stream:
 writer=csv.writer(stream)
 writer.writerow('frame,intersecting_face_pairs,left_min_mm,left_x_m,left_y_m,left_z_m,left_negative_vertices,right_min_mm,right_x_m,right_y_m,right_z_m,right_negative_vertices'.split(','))
 for f in range(args.start,args.stop+1):
  s.frame_set(f);dg=b.context.evaluated_depsgraph_get()
  u,A=surface('Vela • Hand  /  L',dg)
  v,B=surface('Eran • Hand  /  R',dg)
  n=len(u.overlap(v))
  a=pressure(A,v,1);b0=pressure(B,u,-1)
  row=[f,n,*[round(float(w),7) if w is not None else None for w in a+b0]]
  writer.writerow(row)
  if n:hits.append(row)
  if f%12==0:print('TOUCH',row,flush=True)
if hits:
 print('Frames with contact',len(hits),'range',hits[0][0],hits[-1][0],
       'minimum mm',[min((x[i] for x in hits if x[i] is not None),default=None) for i in (2,7)])
else:print('No surface overlap')
sys.stdout.flush();sys.stderr.flush();os._exit(0)

