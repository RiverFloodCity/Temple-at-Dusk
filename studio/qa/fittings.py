"""Check a performance and its worn kit without changing the scene file.
Run in Blender background mode. Example after -- :
  S06 Eran.Oren.Issa.Nalo --hands --exact
The pelvis projection is a conservative screen at 1.603 mm spacing,
restricted to the belt and walking hand region. All values are in mm.
Positive depth means the two ranges overlap in the lateral projection.
--exact checks candidates for triangle intersections. --hands includes
self-overlap without faces sharing vertices. These are diagnostic checks, not
the final visibility test. Inspect rapid gestures and intentional contacts.
"""
import argparse,os,sys,ctypes as ct,json,subprocess
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from lib.craft import *
from mathutils.bvhtree import BVHTree
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('shot')
parser.add_argument('roles')
parser.add_argument('--start',type=int,default=1)
parser.add_argument('--stop',type=int)
parser.add_argument('--every',type=int,default=1)
parser.add_argument('--hands',action='store_true')
parser.add_argument('--final-creases',action='store_true',help='Use final subdivision on the hand patches')
parser.add_argument('--exact',action='store_true')
parser.add_argument('--stage',default='delivery/Blender')
parser.add_argument('--label',default='')
a0=parser.parse_args(sys.argv[sys.argv.index('--')+1:])
tag=a0.shot
roles=a0.roles
src=ROOT/a0.stage/(tag+'.blend')
b.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
s=sc()
if a0.stop is None:a0.stop=s.frame_end
assert 1<=a0.start<=a0.stop<=s.frame_end and a0.every>0
P=ct.c_void_p;I=ct.c_int
src=Path(__file__).with_name('depth.cc')
lib=ROOT/'work/cache/costume.so'
lib.parent.mkdir(parents=True,exist_ok=True)
if not lib.is_file() or lib.stat().st_mtime<src.stat().st_mtime:
 tmp=lib.with_suffix('.%d.so'%os.getpid())
 subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++17','-fPIC','-shared',str(src),'-o',str(tmp)],check=True)
 tmp.replace(lib)
depth=ct.CDLL(str(lib)).surface
depth.argtypes=[P,I,I,P,P,I];depth.restype=None
actors={t:db.objects[t+'  •  performance'] for t in roles.split('.')}
cut={}
def group(t):
 for name,tags in (
    ('palm',('Hand  / ',)),
    ('cuff',('Left • stitched','Right • ridged','Kit / Right Gauntlet','Kit / Left Gauntlet','Vambrace','Wrist','Glove •','Forearm •','Buttoned cuff','Long glove •','Bracer •','Saber hand •')),
    ('case',('Fastenings','Weapon','Suspension','Long hilt','Short hilt','Cross belt','Service carrier','Dispatch','Pelvic guard','Webbing','Communicator','Service belt','Pouch','Pocket gusset','Tool pocket','Pistol •','Diagnostics •','Hip •','Abductor guard')),
    ('waist',('Waist','Double belt','Wound sash','Belt •','Belt ','Sash')),
    ('wool',('Eight gore','Split tabard','Surcoat •','Outer traveling','Travel • lower','Travel • turned','Cloak • back','Skirt','Jacket','Coverall leg','Wrap over','Inner gown','Inner facing','Cloth of state','Tabard','Brocade','Kama •','Hip panel •','Basque','Outer •','Crossed silk')),
    ('leg',('Trouser','Thigh','Shirt','Undertunic','Breeches'))):
  if t.startswith(tags):return name
for o in s.objects:
 if o.type!='MESH':continue
 head,_,label=o.name.partition(' • ')
 k=group(label)
 # Rill uses a single continuous skin from the neck to the fingers.
 if head=='Rill' and label.startswith('Head / '):k='continuous'
 if k and head in actors:
  cut[o]=(head,k)
  for m in o.modifiers:
   if m.type in ('BEVEL','WEIGHTED_NORMAL'):m.show_viewport=False
   if m.type=='SUBSURF' and k=='palm' and a0.final_creases:m.levels=m.render_levels
 else:o.hide_viewport=True
print('COSTUMES',[(r,{k:sum(t==r and j==k for t,j in cut.values()) for k in set(j for t,j in cut.values())}) for r in actors],flush=True)
tri={}
def geo(src,dg,inv):
 o=src.evaluated_get(dg)
 m=o.data;mat=inv@o.matrix_world
 v=np.empty((len(m.vertices),3),'f')
 m.vertices.foreach_get('co',v.ravel())
 v=(v@np.array(mat.to_3x3(),'f').T+np.array(mat.translation,'f'))*1000.
 key=(src,len(v))
 if key not in tri:
  t=np.empty((len(m.loop_triangles),3),'i');m.loop_triangles.foreach_get('vertices',t.ravel());tri[key]=t
 return v,tri[key]
def shear(items,sign,off,apply=False):
 W,H=388,372
 r=np.full((H,W),-8000.,'f')
 count=0
 for x,idx in items:
  if len(x)==0:continue
  p0=np.empty_like(x);p0[:,0]=(x[:,1]+386)*.624;p0[:,1]=(x[:,2]-off)*.624;p0[:,2]=x[:,0]*sign
  if apply:
   if np.max(p0[:,2])<0:continue
   if p0[:,2].min()<-10:
    idx=idx[np.min(p0[idx,2],axis=1)>-10]
   p0[:,2]*=-1.
  depth(r.ctypes.data,W,H,p0.ctypes.data,idx.ctypes.data,len(idx))
  count+=1
 return r if count else None
joined={}
def fingers_of(obj,dg,side,geometry):
 verts,faces=geometry
 if (obj,side) not in joined:
  skin=obj.evaluated_get(dg)
  groups={g.index for g in skin.vertex_groups if g.name.startswith(('Palm.','finger')) and g.name.endswith('.'+side)}
  keep=np.array([sum(g.weight for g in v.groups if g.group in groups)>.24 for v in skin.data.vertices])
  ids=np.flatnonzero(keep)
  lookup=np.full(len(keep),-1,'i');lookup[ids]=np.arange(len(ids))
  filtered=lookup[faces[keep[faces].all(1)]]
  assert len(filtered)>100
  joined[obj,side]=ids,filtered
  print('Fingers',obj.name,side,len(ids),len(filtered),flush=True)
 ids,filtered=joined[obj,side]
 return verts[ids],filtered
rows=[]
for f in range(a0.start,a0.stop+1,a0.every):
 s.frame_set(f);dg=b.context.evaluated_depsgraph_get()
 for r,a in actors.items():
  p=a.pose.bones;T=p['Base'].bone.matrix_local@p['Base'].matrix.inverted()
  H=p['Arm.L'].bone.head_local.z*1.251*1000.;off=H*.32
  data=defaultdict(list);fingers={}
  for obj,(t,g) in cut.items():
   if t!=r:continue
   geometry=geo(obj,dg,T@a.matrix_world.inverted())
   if g=='continuous':
    for S in ('L','R'):
     fingers[S]=fingers_of(obj,dg,S,geometry)
     data['palm'].append(fingers[S])
   else:
    data[g].append(geometry)
    if g=='palm':fingers[obj.name.split('  /  ')[-1][:1]]=geometry
  for sign,side in ((1,'L'),(-1,'R')):
   u,w=p['Arm.'+side],p['Sleeve.'+side]
   elbow=(T@u.tail)*1000.;wrist=(T@w.tail)*1000.
   inv=p['Chest'].bone.matrix_local@p['Chest'].matrix.inverted()
   abd=math.degrees(math.asin(((inv@u.tail)-(inv@u.head)).normalized().x*sign))
   def pos(x):return list(int(i) for i in (x[0]*sign,x[1],x[2]))
   row=dict(role=r,side=side,f=f,E=pos(elbow),W=pos(wrist),A=round(abd,1))
   if a0.hands:
    if side in fingers:
     verts,triangles=fingers[side]
     tree=BVHTree.FromPolygons(verts,triangles,all_triangles=True)
     row['self_pairs']=sum(i<j and not set(triangles[i]).intersection(triangles[j]) for i,j in tree.overlap(tree))
   col={k:shear(data[k],sign,off) for k in ('waist','case','wool','leg')}
   for part in ('palm','cuff'):
    result={}
    D=shear(data[part],sign,off,True)
    if D is not None:
     for item,G in col.items():
      if G is None:continue
      hit=D+G
      z,y=np.unravel_index(np.argmax(hit),hit.shape)
      result[item]=[round(float(hit[z,y]),2),int(y/.624-386),int(z/.624+off),int(G[z,y]),int(-D[z,y])]
    row[part]=result
    if a0.exact and result:
     for layer,measurement in result.items():
      if measurement[0]<-.5:continue
      collisions=[]
      for v,t in data[part]:
       if np.max(v[:,0]*sign)<0:continue
       t=t[(v[t,0]*sign).min(1)>0]
       tree=BVHTree.FromPolygons(v,t,all_triangles=True)
       for body,ind in data[layer]:
        other=BVHTree.FromPolygons(body,ind,all_triangles=True)
        hits=tree.overlap(other)
        if hits:collisions.append(len(hits))
      row.setdefault('mesh_pairs',{})[part+'-'+layer]=sum(collisions)
   rows.append(row)
 if f%16==1:print('frame',f,flush=True)
if a0.hands and sum('self_pairs' in u for u in rows)!=len(rows):
 print('No separate hand mesh',sorted(set((u['role'],u['side']) for u in rows if 'self_pairs' not in u)),flush=True)
p=ROOT/'work/audit/fittings'/((tag+('_'+a0.label if a0.label else ''))+'.json')
p.parent.mkdir(parents=True,exist_ok=True)
p.write_text(json.dumps(dict(stage=a0.stage,shot=tag,first=a0.start,last=a0.stop,every=a0.every,details=rows),separators=(',',':'))+'\n')
suspects=sum(any(v[0]>.0 for x in ['cuff','palm'] for v in row[x].values()) for row in rows)
print('Rows',len(rows),'Overlapping projections',suspects,'Candidates with overlapping triangles',sum(any(r.get('mesh_pairs',{}).values()) for r in rows),'Self pairs',sum(r['self_pairs'] for r in rows if 'self_pairs' in r) if a0.hands else 'skipped',p,flush=True)
sys.stdout.flush();sys.stderr.flush();os._exit(0)
