"""Probe the static masonry and the full lens cone at each camera centre.
Exclude mist boxes. The rays are a sampling diagnostic, not swept volume proof."""
import sys,os,csv
sys.path.insert(0,os.getcwd()+'/studio')
from atelier.passage import *
line=sys.argv[sys.argv.index('--')+1:]
publish='--publish' in line
line=[v for v in line if v!='--publish']
SCOUT=SCOUT.with_name(line[0] if line else "NorthLight.blend")
if publish:assert SCOUT.name=='NorthLight.blend'
b.ops.wm.open_mainfile(filepath=str(SCOUT),load_ui=False,use_scripts=False)
s=sc();cam=s.camera
for ob in list(s.objects):
 if ob.type=='VOLUME' or ob.name.startswith('Fine air'):ob.hide_set(True)
dg=b.context.evaluated_depsgraph_get()
for lib in db.libraries:
 assert os.path.isfile(b.path.abspath(lib.filepath)),lib.filepath
for v in [*db.objects,*db.meshes,*db.images,*db.collections]:
 assert not v.is_missing,v.name
for im in db.images:
 if not im.packed_file and im.source=='FILE':assert os.path.isfile(b.path.abspath(im.filepath,library=im.library)),im.filepath
def curves(o,k):
 a=o.animation_data
 bag=a.action.layers[0].strips[0].channelbag(a.action_slot)
 return [next(z for z in bag.fcurves if z.data_path==k and z.array_index==i) for i in range(3)]
fs=curves(cam,'location');gs=curves(cam,'rotation_euler')
points=[];rotations=[]
for f in range(1,s.frame_end+1):
 points.append(V([fc.evaluate(f) for fc in fs]))
 rotations.append(Euler([fc.evaluate(f) for fc in gs]).to_quaternion())
print('CAMERA',len(points),'frames',np.linalg.norm(np.diff(points,axis=0),axis=1).sum().round(2),'m',flush=True)
from lib.optics import channels
lens=channels(cam.data)
def value(k,i):
 fc=lens.get((k,0))
 return fc.evaluate(i+1) if fc is not None else getattr(cam.data,k)
assert cam.data.sensor_fit=='HORIZONTAL' and abs(s.render.resolution_y/s.render.resolution_x-.5625)<1e-6
edges=[];below=[];samples=[]
for i,(p,q) in enumerate(zip(points,rotations)):
 extent=cam.data.sensor_width/(2*value('lens',i))
 x=2*value('shift_x',i);y=2*value('shift_y',i)
 corners=[q@V(((a+x)*extent,(b0*.5625+y)*extent,-1.)).normalized() for a in (-1.,1.) for b0 in (-1.,1.)]
 centre=q@V((x*extent,y*extent,-1.)).normalized()
 start=len(edges)
 for axis in [(0,0,-1),(0,0,1),(1,0,0),(0,1,0),(-1,0,0),(0,-1,0),centre,*corners]:
  hit,loc,n,index,o,M=s.ray_cast(dg,p,axis,distance=4.752)
  if not hit:
   if i%30==0 and axis==(0,0,-1):print('Gap',i+1,p[:])
   continue
  dist=(loc-p).length
  if o.hide_render or o.type=='VOLUME' or o.name.startswith('Fine air'):
   if i%30==0 and axis==(0,0,-1):print('Ignore',i+1,o.name)
   continue
  edges.append((dist,i+1,tuple(p),o.name,tuple(axis)))
  if axis==(0,0,-1):below.append((dist,i+1))
 if len(edges)>start:
  nearest=min(edges[start:])
  floor=below[-1][0] if below and below[-1][1]==i+1 else None
  samples.append((i+1,round(nearest[0],5),round(floor,5) if floor is not None else '',nearest[3],*[round(v,5) for v in nearest[4]]))
 if i%300==0:print(i+1,p[:],round(min(edges)[0],4),flush=True)
a=np.array([x.rotation_difference(y).angle for x,y in zip(rotations,rotations[1:])])
d=np.linalg.norm(np.diff(points,axis=0),axis=1)
print('TURN',np.degrees(a.max()),a.argmax()+1,'STEP m',min(d),max(d),'blindspots',len(points)-len(below))
print('Gaps',[i for i in range(1,len(points)+1) if i not in [q[1] for q in below]][:35])
print('ARC',{j:[round(v[0],3),v[1],v[3]] for j in range(0,len(points),200) for v in [min(e for e in edges if e[1]>=j and e[1]<j+200)]})
print('CLEARANCE',sorted(edges)[:3],'floor',sorted(below)[:3],len(below),flush=True)




if publish:
 assert len(samples)==len(points)==len(below)==3696 and min(edges)[0]>.5
 with (ROOT/'delivery/Documentation/Ledger/Walk/Clearance.csv').open('w',encoding='utf-8-sig',newline='') as out:
  w=csv.writer(out)
  w.writerow('frame,closest_sample_m,below_m,mesh,ray_x,ray_y,ray_z'.split(','))
  w.writerows(samples)

