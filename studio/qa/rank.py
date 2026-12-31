"""Check rigid kit clearance on S24. Use the rendered beading and bevels.
Separates shell-to-shell crossings from the soft interfaces at each attachment.
Example after -- : --stage delivery/Blender --every 3 --label check
"""
import sys,time,os,json,math,argparse
from collections import Counter
from pathlib import Path
import bpy as b,numpy as np
from mathutils.bvhtree import BVHTree
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[2]
p=argparse.ArgumentParser()
p.add_argument('--stage',default='delivery/Blender')
p.add_argument('--every',type=int,default=1)
p.add_argument('--label',default='screen')
p.add_argument('--helmet',action='store_true',help='Compare lower helmet against chest and mantle only')
p.add_argument('--roles',default='Hawk.Lark')
p.add_argument('--first',type=int,default=1)
p.add_argument('--last',type=int,default=192)
cfg=p.parse_args(sys.argv[sys.argv.index('--')+1:])
b.ops.wm.open_mainfile(filepath=str(ROOT/cfg.stage/'S24.blend'),load_ui=False,use_scripts=False)
sc=b.context.scene
def zone(n):
 for k,names in {
 'blade':['Shoulder • vaulted','Bicep • tapered','Spaulder •'],
 'lower':['Bracer •','Glove •','Hand  /'],
 'body':['Cuirass •','Service carrier','Abdominal reinforcement •','Propulsion unit •'],
 'belt':['Belt •','Webbing •','Hip •','Kama •','Pistol •','Thigh • external','Pelvic guard •','Abductor guard'],
 'helm':['Cheek •','Jaw tubes •','Filter bridge','Ear plates','Nape and ear','Bell and cheek','Long and short','Vocoder •','Sun visor','Domed crown'],
 'yoke':['Pauldron •'],
 'bib':['Mantle •']
 }.items():
  if n.startswith(tuple(names)):return k
roles=cfg.roles.split('.')
by={k:[] for k in roles}
for o in sc.objects:
 if o.type!='MESH':
  if o.type not in ('EMPTY','ARMATURE'):o.hide_viewport=True
  continue
 role,_,key=o.name.partition(' • ')
 k=zone(key)
 if k is None or role not in by:
  o.hide_viewport=True;continue
 for m in o.modifiers:
  if m.type=='SUBSURF':m.levels=m.render_levels
 by[role].append((k,o))
class Shell:
 def __init__(self,o,dg):
  v=o.evaluated_get(dg)
  m=v.data
  self.name=o.name.split(' • ',1)[1]
  a=np.empty((len(m.vertices),3),'f')
  m.vertices.foreach_get('co',a.ravel())
  self.xyz=(a@np.asarray(v.matrix_world.to_3x3(),'f').T)+np.array(v.matrix_world.translation,'f')
  self.lo=self.xyz.min(0);self.hi=self.xyz.max(0)
  self.m=m;self.index=None
 def mesh(self):
  if self.index is None:
   a=np.empty((len(self.m.loop_triangles),3),'i')
   self.m.loop_triangles.foreach_get('vertices',a.ravel())
   self.index=BVHTree.FromPolygons(self.xyz,a,all_triangles=True)
  return self.index
 def overlap(self,B):
  if (self.hi<B.lo).any() or (self.lo>B.hi).any():return 0
  return len(self.mesh().overlap(B.mesh()))
rows=[]
total=Counter()
for f in range(cfg.first,cfg.last+1,cfg.every):
 sc.frame_set(f)
 dg=b.context.evaluated_depsgraph_get()
 for role in by:
  shapes=[(k,Shell(o,dg)) for k,o in by[role]]
  for k,A in shapes:
   if cfg.helmet:
    if k!='helm':continue
   elif k not in ('lower','blade'):continue
   for j,B in shapes:
    if cfg.helmet:
     if j not in ('body','bib','yoke'):continue
    elif j not in ('body','belt','helm','yoke'):continue
    n=A.overlap(B)
    if n:
     name=' / '.join((role,A.name,B.name))
     total[name]+=1
     rows.append([f,name,int(n)])
 if f%24==1:print('CROSS',f,len(rows),flush=True)
out=ROOT/'work/audit/fittings'/('Kit_'+cfg.label+'.json')
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(json.dumps(dict(stage=cfg.stage,step=cfg.every,total=total,frames=rows),ensure_ascii=False,indent=1))
print('CROSSES',len(rows),total.most_common(12))
sys.stdout.flush();os._exit(0)
