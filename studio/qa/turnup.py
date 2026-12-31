"""Find intersections of the fitted breeches with lining and loose outer
coats. Test the final mesh including seam thickness, after skinning.
Run in Blender:  -P studio/qa/turnup.py -- S13 Rani.Milo.Kei --step 2
"""
from pathlib import Path
from mathutils.bvhtree import BVHTree
import argparse,sys,json,os,bpy,numpy as np,itertools
ROOT=Path(__file__).resolve().parents[2]
p=argparse.ArgumentParser()
p.add_argument('shot');p.add_argument('actors')
p.add_argument('--stage',default='delivery/Blender')
p.add_argument('--out',default='inspection')
p.add_argument('--step',type=int,default=1)
p.add_argument('--layers',action='store_true')
p.add_argument('--extra',action='store_true')
p.add_argument('--sleeves',action='store_true',help='Under sleeve against outer sleeve')
p.add_argument('--bands',action='store_true',help='Also check the sleeves and hands at the belt')
p.add_argument('--frame',type=int,default=0)
args=p.parse_args(sys.argv[sys.argv.index('--')+1:])
src=ROOT/args.stage/(args.shot+'.blend')
bpy.ops.wm.open_mainfile(filepath=str(src.resolve()),load_ui=False,use_scripts=False)
s=bpy.context.scene
roles=args.actors.split('.')
selected={n:{} for n in roles}
capture={};rigs={}
def layer(label):
 if label.startswith(('Trouser','Breeches')):return 0
 if label.startswith(('Inner facing','Inner gown','Skirt','Wrap over hip','Outer traveling','Stole')):return 1
 if args.extra and label.startswith(('Fitted boot','Boot leather')):return 2
 if args.extra and label.startswith(('Hand  /','Training hilt','Cuff •','Under sleeve','Draped sleeve')):return 3
 if args.sleeves and label.startswith('Outer • cropped sleeve'):return 3
 if args.bands and label.startswith(('Fastenings','Waist','Double belt','Wound sash','Belt •','Belt ','Sash','Service belt','Tool pocket','Pouch','Hip •')):return 4
 return -1
for o in s.objects:
 if o.type in ('EMPTY','CAMERA','ARMATURE'):continue
 name,_,tag=o.name.partition(' • ')
 if name in roles and o.type=='MESH' and not o.hide_render:
  if not name in rigs:rigs[name]=s.objects[name+'  •  performance']
  if layer(tag)>=0:
   selected[name][tag]=o
   for m in o.modifiers:
    if m.type=='SUBSURF':m.levels=m.render_levels
   continue
 o.hide_viewport=True
def want(u,v):
 if args.sleeves and u[-1]==v[-1] and (u.startswith('Under sleeve') and v.startswith(('Draped sleeve','Outer •')) or v.startswith('Under sleeve') and u.startswith(('Draped sleeve','Outer •'))):return True
 k=sorted((layer(u),layer(v)))
 return k in [[0,1],[1,2],[1,3],[3,4]] or args.layers and k==[1,1]
comb={n:[(u,v) for u,v in itertools.combinations(obs,2) if want(u,v)] for n,obs in selected.items()}
print('SELECTED',src,[(n,list(obs)) for n,obs in selected.items()],flush=True)
print('PAIRS',sum(len(p) for p in comb.values()),flush=True)
record={}
tasks=[args.frame] if args.frame else range(1,s.frame_end+1,args.step)
for f in tasks:
 s.frame_set(f);dg=bpy.context.evaluated_depsgraph_get()
 for n,scope in selected.items():
  if not comb[n]:continue
  inv=rigs[n].matrix_world.inverted()
  verts={};tris={};lo={};hi={};trees={}
  def tree(name):
   if name not in trees:
    e=BVHTree.FromPolygons(verts[name],tris[name],all_triangles=True)
    trees[name]=e
   return trees[name]
  for name,ob in scope.items():
   q=ob.evaluated_get(dg);me=q.data
   v=np.empty((len(me.vertices),3),'f')
   me.vertices.foreach_get('co',v.ravel())
   m=np.array(inv@q.matrix_world)
   v=(v@m[:3,:3].T+m[:3,3])*1.e3
   if ob.name not in capture:
    t=np.empty((len(me.loop_triangles),3),'i')
    me.loop_triangles.foreach_get('vertices',t.ravel())
    capture[ob.name]=t
   verts[name]=v;tris[name]=capture[ob.name];lo[name]=v.min(0);hi[name]=v.max(0)
  for u,v in comb[n]:
   if np.any(hi[u]<lo[v]) or np.any(hi[v]<lo[u]):continue
   hits=tree(u).overlap(tree(v))
   if not hits:continue
   au,av=np.array(hits).T
   q=verts[u][tris[u][au].ravel()]
   key=n+' | '+u+' | '+v
   record.setdefault(key,[]).append([f,len(hits),*[np.round(op(q,axis=0),1).tolist() for op in (np.min,np.max)]])
 if f%24==0:print('CHECKED',f,sum(len(p) for p in record.values()),flush=True)
base=ROOT/'work/audit/turnup';base.mkdir(exist_ok=True,parents=True)
(base/(args.shot+'_'+args.out+'.json')).write_text(json.dumps(dict(pairs=record,source=str(src),frames=list(tasks),actors=roles,variant=s.get('Variant',''))))
for k,values in record.items():print('HITS',k,len(values),'worst',max(values,key=lambda a:a[1]))
print('COMPLETE',len(tasks),len(record),'distinct pairs',flush=True)
sys.stdout.flush();os._exit(0)
