"""Contact between two groups of rigid or dressed objects.
Pass Blender arguments after --: work/brocade S20 'Eran • Saber hand' 'Eran • Travel' 80 90
Accepts alternatives separated by |. Use viewport or --exact for render subdivision.
No alterations are saved. Print support in the reference rig and pixels on the plate."""
import sys,math,bpy as b,numpy as np,argparse
from pathlib import Path
from mathutils.bvhtree import BVHTree
from mathutils import Vector as V
p=argparse.ArgumentParser(description=__doc__)
for a in ('stage','shot','first','second'):p.add_argument(a)
p.add_argument('frames',nargs='+',type=int)
p.add_argument('--exact',action='store_true')
k=p.parse_args(sys.argv[sys.argv.index('--')+1:])
path=Path(k.stage)/(k.shot+'.blend')
b.ops.wm.open_mainfile(filepath=str(path.resolve()),load_ui=False,use_scripts=False)
s=b.context.scene
l=set();r=set()
for o in s.objects:
 if o.type in ('ARMATURE','EMPTY','CAMERA'):continue
 if o.type=='MESH' and o.name.startswith(tuple(k.first.split('|'))):l.add(o)
 if o.type=='MESH' and o.name.startswith(tuple(k.second.split('|'))):r.add(o)
 if o not in l|r:o.hide_viewport=True
 elif k.exact:
  for md in o.modifiers:
   if md.type=='SUBSURF':md.levels=md.render_levels
print('Pieces',len(l),len(r),flush=True)
assert l and r
class Surface:
 def __init__(self,o,dg):
  base=o.evaluated_get(dg)
  v=base.data
  self.o=o
  a=np.empty((len(v.vertices),3),'f')
  v.vertices.foreach_get('co',a.ravel())
  self.w=base.matrix_world
  self.a=a@np.asarray(self.w.to_3x3()).T+np.asarray(self.w.translation)
  self.m=self.a.min(0)
  self.M=self.a.max(0)
  self.index=None
  self.v=v
 def tree(self):
  if self.index is None:
   self.tri=np.empty((len(self.v.loop_triangles),3),'i')
   self.v.loop_triangles.foreach_get('vertices',self.tri.ravel())
   self.index=BVHTree.FromPolygons(self.a,self.tri,all_triangles=True)
  return self.index
 def test(self,R):
  if self.o==R.o or (self.M<R.m).any() or (R.M<self.m).any():return
  hits=self.tree().overlap(R.tree())
  if not hits:return
  j=np.unique(self.tri[np.array(hits)[:,0]].ravel())
  world=self.a[j];q=world.mean(0)
  xy=vp@V((*q,1.))
  ndc=xy.xy/xy.w
  obj=np.asarray(self.o.data.vertices[int(j[0])].co) if j[0]<len(self.o.data.vertices) else None
  def mm(a):return ','.join('%d'%round(1000*i) for i in a)
  print(f,self.o.name+' / '+R.o.name,len(hits),'mm',mm(q),'first rest',mm(obj) if obj is not None else '-', 'screen',round(1920*ndc.x+1920),round(1080-1080*ndc.y),flush=True)
for f in k.frames:
 s.frame_set(f)
 dg=b.context.evaluated_depsgraph_get()
 c=s.camera;vp=c.calc_matrix_camera(dg,x=3840,y=2160)@c.matrix_world.inverted()
 q={o:Surface(o,dg) for o in l|r}
 for a in l:
  for other in r:q[a].test(q[other])

