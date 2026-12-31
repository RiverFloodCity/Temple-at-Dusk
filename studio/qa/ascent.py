"""Read the real soles of the four walkers in the saved S03. Evaluate
clearance against the modelled tread heights, including each 19.5 mm nosing.
The tread surface model is conservative at chamfers and the gaps between tiles.
The audiovisual clock numbers frames from 1. No action or mesh is modified.
"""
from pathlib import Path
import sys,argparse,csv,os,json,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sets.north import *
from mathutils.bvhtree import BVHTree
args=argparse.ArgumentParser()
args.add_argument('--stage',default='delivery/Blender')
args.add_argument('--id',default='walk')
args.add_argument('--publish',action='store_true')
a=args.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
if a.publish:assert a.stage=='delivery/Blender'
b.ops.wm.open_mainfile(filepath=str(ROOT/a.stage/'S03.blend'),load_ui=False,use_scripts=False)
s=sc();boots={};paving=s.objects['Bridge • paving, risers and nosings'];names=('Oren','Eran','Issa','Nalo')
for o in s.objects:
 if o.type not in ('MESH','CURVE','LIGHT','CURVES'):continue
 n,_,id=o.name.partition(' • ')
 if n in names and id.startswith(('Fitted boot ','Field boot • toe and heel ')):
  boots[n,id[-1]]=o
  for m in o.modifiers:
   if m.type=='SUBSURF':m.levels=m.render_levels
 elif o!=paving:o.hide_viewport=True
print('Feet',list(boots),flush=True)
assert len(boots)==8 and s.frame_end==120
def readsole(o,dg):
 obj=o.evaluated_get(dg);mesh=obj.data
 coords=np.empty((len(mesh.vertices),3),'f')
 mesh.vertices.foreach_get('co',coords.ravel())
 A=np.array(obj.matrix_world)
 x,y,z=(coords@A[:3,:3].T+A[:3,3]).T
 stepid=np.floor((y-Y0+.0195)/D).astype('i')
 dz=(z-Z[stepid])*1000.
 k=int(dz.argmin())
 return dz[k],int(stepid[k]),np.array([x[k],y[k],z[k]])*1000.,np.stack((x,y,z),axis=1),dz
def support(reference,world,delta):
 # Check the coarse support conclusion on the actual, dressed mesh.
 # Only test points close to the conservative full projection of the tread.
 # Catch a theoretical contact falling over a repair or a recessed joint.
 ids=np.flatnonzero(delta<1.5)
 if not len(ids):return 0,''
 down=(0.,0.,-1.)
 actual=[]
 for x,y,z in world[ids]:
  v,n,_,_=reference.ray_cast((x,y,z+.037),down,.060)
  if v is not None and n[2]>.45:actual.append((z-v[2])*1e3)
 if not actual:return 0,''
 return int((np.asarray(actual)<1.5).sum()),round(float(min(actual)),4)
Z=np.array([level(i) for i in range(40)])
grounded=np.zeros((120,len(names),2),'i')
rows=[];prior={};gaps=np.empty((120,4,2));skids={}
for f in range(1,121):
 s.frame_set(f);dg=b.context.evaluated_depsgraph_get()
 if f==1:
  assert np.allclose(np.asarray(paving.matrix_world),np.eye(4))
  paved=BVHTree.FromObject(paving,dg)
 for i,n in enumerate(names):
  for j,foot in enumerate(('L','R')):
   tag=(n,foot)
   gap,index,point,xyz,d=readsole(boots[tag],dg)
   number,dressed=support(paved,xyz,d)
   grounded[f-1,i,j]=number
   gaps[f-1,i,j]=gap
   slip=None
   if tag in prior:
    prev,dist=prior[tag]
    planted=(dist<1.5)&(d<1.5)
    if planted.sum()>=5:
     slip=round(1e3*np.percentile(np.linalg.norm(prev[planted,:2]-xyz[planted,:2],axis=1),50),3)
     skids.setdefault(n,[]).append((slip,f,foot))
   prior[tag]=xyz,d
   rows.append((f,n,foot,index,round(float(gap),3),*[round(float(p),3) for p in point],slip,number,dressed))
for i,n in enumerate(names):
 h=gaps[:,i,:];z=h.min(axis=1)
 print(n,'low / high planted',np.round((z.min(),z.max()),3),'frames below -1',np.where(z<-1.)[0]+1,'worst stance',max(skids[n]),'contacts',[(int(k)+2,'LR'[j]) for k,j in zip(*np.where((h[1:]<1.5)&(h[:-1]>=1.5)))],flush=True)
print('Frames lacking support by the finished treads',
      {n:(np.where(grounded[:,j,:].max(1)==0)[0]+1).tolist() for j,n in enumerate(names)},flush=True)
if a.publish:assert np.min(grounded.max(axis=2))>0
status=(gaps[:,:,0]-gaps[:,:,1])
inphase=(np.sum(status>.5,axis=1)==4)|(np.sum(status<-.5,axis=1)==4)
print('Frames with the same foot leading on all four',sum(inphase),flush=True)
path=(ROOT/'delivery/Review/Motion/Steps.csv' if a.publish else ROOT/'work/audit'/('Stairs_'+a.id+'.csv'))
with path.open('w',encoding='utf-8-sig',newline='') as file:
 w=csv.writer(file);w.writerow(['frame','actor','foot','step','gap_mm','x_mm','y_mm','z_mm','median_contact_travel_mm','support_points','finished_surface_min_mm']);w.writerows(rows)
print(path,len(rows),flush=True)
# The heel may not be the first part of the sole to touch on an ascent.
# Locate the true first support in each landing, then sample the physical
# clearance against the dressed work, including at subframes.
def soundmarks():
 marks=[]
 for k,i,j in zip(*np.where((grounded[1:]>0)&(grounded[:-1]==0))):
  label=names[i];side='LR'[j];foot=boots[label,side]
  def gap(f):
   s.frame_set(int(f),subframe=float(f%1))
   _,step,point,xyz,delta=readsole(foot,b.context.evaluated_depsgraph_get())
   n,dist=support(paved,xyz,delta)
   return (np.inf if not n else dist),step,point*.001
  first=int(k)+2
  start=first-1.
  stop=float(first)
  if gap(stop)[0]>.5:stop+=1.
  assert gap(start)[0]>.5 and gap(stop)[0]<=.5,(label,first,gap(stop))
  for _ in range(8):
   mid=.5*(start+stop)
   if gap(mid)[0]<=.5:stop=mid
   else:start=mid
  dz,riser,p=gap(stop)
  marks.append(dict(actor=label,foot=side,first=first,frame=round(stop,7),step=riser,point=p.round(6).tolist(),gap_mm=dz))
 assert len(marks)==34
 return sorted(marks,key=lambda t:(t['frame'],t['actor']))
landings=soundmarks()
clock=(ROOT/'studio/sound/motion/Ascent.json' if a.publish else path.with_suffix('.json'))
src=ROOT/a.stage/'S03.blend'
report=dict(stage=hashlib.sha256(src.read_bytes()).hexdigest(),clearance_mm=.5,marks=landings)
clock.write_text(json.dumps(report,indent=1)+'\n')
print('Contact timing',len(landings),'events',[(r['actor'],r['foot'],round(r['frame'],3)) for r in landings[:5]],flush=True)
sys.stdout.flush();os._exit(0)

