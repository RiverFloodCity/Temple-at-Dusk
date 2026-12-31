"""Measure the soles of the fitted boots on a level set.
Run in Blender after -- S24 Rill. Positions and distances are in millimetres.
For stairs use the individual tread geometry instead of this test.
"""
from pathlib import Path
import argparse,sys,os
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from lib.craft import *
q=argparse.ArgumentParser(description=__doc__)
q.add_argument('shot');q.add_argument('roles')
q.add_argument('--stage',default='delivery/Blender')
q.add_argument('--label',default='')
args=q.parse_args(sys.argv[sys.argv.index('--')+1:])
s0=ROOT/args.stage/(args.shot+'.blend')
b.ops.wm.open_mainfile(filepath=str(s0),load_ui=False,use_scripts=False)
s=sc()
actors={p:db.objects[p+'  •  performance'] for p in args.roles.split('.')}
boots={}
for o in s.objects:
 if o.type not in ('MESH','CURVE','LIGHT','CURVES'):continue
 name,_,label=o.name.partition(' • ')
 if name in actors and label.startswith(('Fitted boot ','Field boot • toe and heel ')):
  boots[name,label[-1]]=o
 else:o.hide_viewport=True
print('Shoes',list(boots),flush=True)
assert len(boots)==2*len(actors)
records=defaultdict(list);summary={};prior={}
def flex(a,b):
 return math.degrees(a.angle(b))
for f in range(1,s.frame_end+1):
 s.frame_set(f);dg=b.context.evaluated_depsgraph_get()
 for (name,side),ob in boots.items():
  code=name+'.'+side
  rig=actors[name];bones=rig.pose.bones
  thigh,shin=[bones[q+'.'+side] for q in ('Thigh','Shin')]
  local=bones['Base'].bone.matrix_local@bones['Base'].matrix.inverted()
  axis=local.to_3x3()@thigh.vector
  a=math.degrees(math.atan2(-axis.y,-axis.z));knee=flex(thigh.vector,shin.vector)
  e=ob.evaluated_get(dg);vs=np.empty(len(e.data.vertices)*3,dtype='f')
  e.data.vertices.foreach_get('co',vs)
  v=(vs.reshape(-1,3)@np.asarray(e.matrix_world.to_3x3()).T+np.asarray(e.matrix_world.translation))*1e3
  i=v[:,2].argmin()
  ground=float(v[i,2])
  slip=0.;travel=0.
  if code in prior:
   u,g,j=prior[code]
   common=np.flatnonzero((u[:,2]<g+.95)&(v[:,2]<ground+.95))
   if len(common):slip=min(float(x) for x in np.linalg.norm(v[common]-u[common],axis=1))
   else:slip=min(float(x) for x in np.linalg.norm(v[[j,i]]-u[[j,i]],axis=1))
   # At roll-over a heel or toe lifts vertically as the support point
   # changes. Track horizontal slip separately from that change in height.
   keep=common if len(common) else [j,i]
   travel=float(np.min(np.linalg.norm(v[keep,:2]-u[keep,:2],axis=1)))
  records[code].append([f,round(ground,3),round(slip,3),round(a,3),round(knee,3),round(travel,3)])
  prior[code]=(v,ground,i)
for k,v in records.items():
 a=np.array(v);h=a[:,1];level=float(np.quantile(h,.1))
 m=np.maximum(h[1:],h[:-1])<level+1.4
 d=a[1:,5][m]
 p=a[:,3]
 record=dict(floor_mm=round(level,2),lift_mm=round(float(h.max()-level),2),hip_deg=[round(float(p.min()),2),round(float(p.max()),2)],maximum_knee_deg=round(float(a[:,4].max()),2),stance_intervals=int(len(d)),worst_mm=round(float(max(d)),2) if len(d) else None,slip_frames=(np.flatnonzero(m&(a[1:,5]>3.))+2).tolist())
 print(k,record,flush=True)
 summary[k]=record
out=ROOT/'work/audit/stance'
out.mkdir(exist_ok=True,parents=True)
(out/(args.shot+args.label+'.json')).write_text(json.dumps(dict(columns=['frame','ground_mm','support_3d_mm','thigh_deg','knee_deg','slide_mm'],summary=summary,details=records),ensure_ascii=False))
sys.stdout.flush();sys.stderr.flush();os._exit(0)
