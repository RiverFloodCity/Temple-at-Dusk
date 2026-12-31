"""Supplementary check for adjacent fingers where a glove or motion may hide a seam.
After -- , give a path to the .blend, a dot-separated cast and a comma list of frames.
The two nearest weights label each cross-pair as a diagnostic only.
"""
from collections import Counter
from pathlib import Path
import sys,bpy,math
from mathutils.bvhtree import BVHTree
import numpy as np
path,roles,frames=sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.open_mainfile(filepath=str(Path(path).resolve()),load_ui=False,use_scripts=False)
s=bpy.context.scene
hands={}
for ob in s.objects:
 if ob.type in ('ARMATURE','EMPTY'):continue
 if 'Hand  /  ' in ob.name and ob.name.partition(' • ')[0] in roles.split('.'):
  for mod in ob.modifiers:
   if mod.type=='SUBSURF':mod.levels=mod.render_levels
  hands[ob]=(ob.name.partition(' • ')[0],ob.name.split('  /  ')[-1][0])
 else:ob.hide_viewport=True
cache={}
for f in map(int,frames.split(',')):
 s.frame_set(f)
 dg=bpy.context.evaluated_depsgraph_get()
 for o,(name,k) in hands.items():
  new=o.evaluated_get(dg);me=new.data
  if o not in cache:
   t=np.empty((len(me.loop_triangles),3),'i')
   me.loop_triangles.foreach_get('vertices',t.ravel())
   w={g.index:g.name.split('.')[0].replace('finger','') for g in o.vertex_groups}
   names=[max([(g.weight,w[g.group]) for g in v.groups]+[(0.,'base')])[1] for v in me.vertices]
   cache[o]=(t,names)
  t,names=cache[o];v=np.empty((len(me.vertices),3),'f')
  me.vertices.foreach_get('co',v.ravel());v*=1000
  tree=BVHTree.FromPolygons(v,t,all_triangles=True)
  counts=Counter()
  label=lambda i:Counter(names[x] for x in t[i]).most_common(1)[0][0]
  for i,j in tree.overlap(tree):
   if i>=j or not set(t[i]).isdisjoint(t[j]):continue
   counts[' / '.join(sorted((label(i),label(j))))]+=1
  arm=bpy.data.objects[name+'  •  performance'].pose.bones
  tails=[arm['finger%d-3.'%i+k].tail.copy()*1000 for i in range(1,6)]
  tips=[round((x-y).length,1) for x,y in zip(tails,tails[1:])]
  bend=[round(math.degrees(arm['Palm.'+k].vector.angle(arm['finger%d-1.'%i+k].vector)),1) for i in (1,2,3,4,5)]
  print(f,name,k,'at tips',tips,'bend',bend,dict(counts),flush=True)
