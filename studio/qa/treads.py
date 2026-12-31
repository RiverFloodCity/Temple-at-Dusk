"""Verify soles against the eleven steps in the actual shot file, in millimetres."""
from pathlib import Path
import sys,os,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sets.fleet import *
from cast.gangway import D,T,START
import argparse,csv
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('take',nargs='?',default='current',help='Directory in work or current for the released scene')
p.add_argument('--publish',action='store_true',help='Write landing times for the local soundtrack')
args=p.parse_args(sys.argv[sys.argv.index('--')+1:])
tag=args.take
s0=ROOT/('delivery/Blender' if tag=='current' else 'work/'+tag)/'S24.blend'
b.ops.wm.open_mainfile(filepath=str(s0),load_ui=False,use_scripts=False)
s=sc()
hull=s.objects['Hearth • unit 71']
ship=hull.instance_collection
H=hull.matrix_world.inverted()
print(hull.name,ship.name,H)
pts=[];faces=[]
for o in ship.all_objects:
 if o.type!='MESH' or not o.name.startswith(tuple('Hearth • '+str(n) for n in (110,111,112,114,101,102,103,104,105,106))):continue
 i=len(pts)
 pts.extend(o.matrix_world@v.co for v in o.data.vertices)
 faces.extend([tuple(k+i for k in t.vertices) for t in o.data.loop_triangles])
print('ramp',len(faces))
tree=BVHTree.FromPolygons(pts,faces,all_triangles=True)
rig=db.objects['Kite  •  performance']
boots={}
for o in s.objects:
 if o.type not in ('MESH','CURVE','LIGHT','CURVES'):continue
 name,_,label=o.name.partition(' • ')
 if name=='Kite' and label.startswith(('Fitted boot ','Field boot • toe and heel ')):
  boots[label[-1]]=o
 else:o.hide_viewport=True
print('Shoes',list(boots),flush=True)
assert len(boots)==2
records=defaultdict(list);summary={};prior={};head=[];bad=[]
for f in range(1,s.frame_end+1):
 s.frame_set(f);dg=b.context.evaluated_depsgraph_get()
 root=H@rig.matrix_world
 bones=rig.pose.bones
 if f==1: print('base',root.translation, list(v.name for v in bones if 'ead' in v.name))
 head.append(tuple(root@bones['Head'].tail))
 for side,ob in boots.items():
  thigh,shin=[bones[q+'.'+side] for q in ('Thigh','Shin')]
  local=bones['Base'].bone.matrix_local@bones['Base'].matrix.inverted()
  axis=local.to_3x3()@thigh.vector
  a=math.degrees(math.atan2(-axis.y,-axis.z));knee=math.degrees(thigh.vector.angle(shin.vector))
  e=ob.evaluated_get(dg);vs=np.empty(len(e.data.vertices)*3,dtype='f')
  e.data.vertices.foreach_get('co',vs)
  m=H@e.matrix_world
  v=vs.reshape(-1,3)@np.asarray(m.to_3x3()).T+np.asarray(m.translation)
  markat=(v[:,1]-(BRIDGE-RUN))/D;ls=np.ceil(markat).clip(0,12)
  level=ls.clip(0,11)*HIGH/11+np.choose((ls>0).astype(int)+(ls>11).astype(int),[0.,.003,.0045])
  below=(v[:,2]-level)*1e3;i=below.argmin()
  h=float(below[i]);j=int(ls[i])
  tri=BVHTree.FromPolygons(v,[tuple(t.vertices) for t in e.data.loop_triangles],all_triangles=True)
  overlap=tree.overlap(tri)
  if overlap or h<-.25:bad.append((f,side,round(h,2),j,round(float(markat[i]-j+1),3),len(overlap)))
  slip=0.
  if side in prior:
   u,prev=prior[side]
   common=np.flatnonzero((below<1.)&(prev<1.))
   if len(common):slip=min(float(x)*1e3 for x in np.linalg.norm(v[common,:2]-u[common,:2],axis=1))
  records[side].append([f,round(h,3),j,len(overlap),round(a,3),round(knee,3),round(slip,3)])
  prior[side]=(v,below)
 if f%40==1:print(f,head[-1],records['L'][-1],records['R'][-1],flush=True)
for side,v in records.items():
 a=np.array(v)
 summary[side]=dict(lowest=round(float(a[:,1].min()),3),highest=round(float(a[:,1].max()),3),hip_deg=[float(a[:,4].min()),float(a[:,4].max())],knee_deg=[float(a[:,5].min()),float(a[:,5].max())],loaded=int((a[:,1]<1.).sum()),slip=round(float(a[:,6].max()),3),hits=int((a[:,3]>0).sum()))
 print(side,summary[side])
h=np.diff(np.array(head)[:,2]*1000,n=2)
print('head d2',np.min(h),np.max(h),'peak f',np.argmax(abs(h))+2,'worst',np.argsort(abs(h))[-7:]+2)
print('bad',len(bad),bad[:10])
out=ROOT/'work/audit/stance'
out.mkdir(exist_ok=True,parents=True)
(out/('Treads_'+tag+'.json')).write_text(json.dumps(dict(columns=['frame','clearance_mm','riser','hits','thigh_deg','knee_deg','slide_mm'],summary=summary,details=records,bad=bad,head=head),ensure_ascii=False))

if args.publish:
 assert tag=='current'
 assert not bad,bad[:9]
 contacts=[]
 for side,rows in records.items():
  for a0,r0 in zip(rows,rows[1:]):
   if a0[1]<.75 or r0[1]>=.75 or r0[2]>11:continue
   f=START+T*r0[2]
   assert abs(r0[0]-f)<1.,(r0[:3],f)
   contacts.append([r0[2],side,round(f,3),r0[0],r0[1]])
 contacts.sort()
 assert [u[0] for u in contacts]==list(range(2,12))
 with (ROOT/'delivery/Review/Motion/Boarding.csv').open('w',encoding='utf-8-sig',newline='') as file:
  w=csv.writer(file)
  w.writerow(('riser','boot','impact_clock_frame','first_sample_supported','gap_mm'))
  w.writerows(contacts)
 (ROOT/'studio/sound/motion/Gangway.json').write_text(json.dumps(contacts)+'\n')
