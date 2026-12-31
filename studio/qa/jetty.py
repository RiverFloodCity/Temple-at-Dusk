"""Examine the circulating traffic and the surface below each parked vehicle.
Run on the common exterior of NorthLight. Library collections are only read.
Object isolation lasts for the current headless Blender process.
"""
from pathlib import Path
import sys, math, json, argparse, hashlib
import bpy as b
import numpy as np
from mathutils import Vector as V, Matrix
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'studio'))
from lib.optics import channels

def heading(src,final):
 b.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
 s=b.context.scene
 assert s.get('Western lanes') and s.get('Below the north walk')
 assert s.render.fps==24
 co,=[c for c in s.collection.children if c.name.startswith('25   /   Southbound and local traffic')]
 def sweep(o):
  bag=channels(o)
  fc=[bag[('location',n)] for n in range(3)]
  for c in fc:
   assert len(c.keyframe_points)==2 and c.keyframe_points[0].interpolation=='LINEAR'
  pts=np.array([[d.evaluate(f) for d in fc] for f in (1.,s.frame_end)])
  row=o['Order']
  assert o.instance_type=='COLLECTION'
  speed=o['m/s'];grade=o['Grade']
  assert abs(speed-24.*(pts[1,1]-pts[0,1])/(s.frame_end-1.))<.002
  assert abs((pts[1,2]-pts[0,2])/(pts[1,1]-pts[0,1])-grade)<.0001
  assert abs(pts[1,0]-pts[0,0])<.0001
  hulls=[m for m in o.instance_collection.objects if m.type=='MESH']
  dims=np.array([p for ob in hulls for p in ob.bound_box])
  unit=np.ptp(dims,axis=0)*np.array(o.scale)
  return row,pts,unit,speed
 traffic={o.name:sweep(o) for o in co.objects}
 s.collection.children.unlink(co)
 jetty=s.objects['Jetty • north']
 dock=jetty.instance_collection
 mx=jetty.matrix_world@Matrix.Translation(-dock.instance_offset)
 # Find the actual centres of the supports in the evaluated project.
 # Exclude the original pump cart in the rear parking bay and use only
 # the two local tenders and the two new repulsor trailers.
 bits=[ob for ob in dock.objects if not ob.library and ob.name.startswith(('Slip ','Post • '))]
 print('Isolating',len(bits),[u.name for u in bits],flush=True)
 from sets.sole import groups
 import bmesh
 feet=[]
 for item in bits:
  m=bmesh.new()
  m.from_mesh(item.data)
  for piece in groups(m):
   v=np.array([p.co[:] for p in piece])
   lo=v.min(0);hi=v.max(0);w=(hi-lo)
   if not (98.081<lo[2]<98.252 and .463<w[0]<.485 and .463<w[1]<.485 and .126<w[2]<.201):continue
   p=(lo+hi)*.5;p[2]=lo[2]
   foot=mx@item.matrix_world@V(p)
   if not -193.<foot.y<-120.:continue
   feet.append((item.name,foot))
  m.free()
  dock.objects.unlink(item)
 assert len(feet)==16,len(feet)
 for ob in list(s.objects):
  if ob.type=='VOLUME' or ob.name.startswith(('Fine air','Pollen','Upper air')) or ob.hide_render:ob.hide_set(True)
 s.frame_set(230)
 layer=b.context.evaluated_depsgraph_get()
 samples=[]
 for n,p in feet:
  hit,x,face,k,o,_=s.ray_cast(layer,p+V((0,0,.23)),(0.,0.,-1.),distance=.58)
  assert hit,n
  gap=round((p.z-x.z)*1000.,3)
  samples.append(dict(support=n,seat=o.name,point=[round(v,5) for v in p],error_mm=gap))
  print('Seat',n.split(' •')[0],[round(a,3) for a in p],o.name[:21],gap,flush=True)
 print('Feet',len(samples),max(abs(q['error_mm']) for q in samples),flush=True)
 checks=[]
 for order in sorted(set(v[0] for v in traffic.values())):
  hits=[]
  items=sorted([(n,p,d,v) for n,(r,p,d,v) in traffic.items() if r==order],key=lambda r:r[1][0,1])
  intervals=[b[1][0,1]-a[1][0,1]-.5*(a[2][0]+b[2][0]) for a,b in zip(items,items[1:])]
  gaps=[]
  radius=[]
  for n,p,d,speed in items:
   vec=V(p[1]-p[0])
   scale=d[1]*.5+.42
   height=.5*d[2]+.67
   radius.append((d[0]+.71*d[1])*.5)
   for x in (-scale,0.,scale):
    for z in (-height,0.,height):
     start=V(p[0])+V((x,0.,z))
     hit,q,m,k,o,_=s.ray_cast(layer,start,vec.normalized(),distance=vec.length)
     if not hit:continue
     frame=1+(q-start).length/vec.length*(s.frame_end-1.)
     hits.append([n,int(round(frame)),o.name,[round(e,2) for e in q]])
   gaps.append(abs(p[0,0])-d[1]*.5-42.)
  entry=dict(lane=order,ships=len(items),clear_run_m=round(float(min(intervals)),3),speed=speed,lower_bound_distance_m=round(float(min(gaps)),3),
             obstacle_rays=9*len(items),obstacle_hits=len(hits))
  checks.append(entry)
  print('Circulation',entry,'hit',hits[:4],flush=True)
  if final:assert len(hits)==0 and min(intervals)>36.
 report=dict(stage=src.name,sha256=hashlib.sha256(src.read_bytes()).hexdigest(),duration=s.frame_end,deck=samples,lanes=checks)
 dest=root/('delivery/Documentation/Ledger/Walk' if final else 'work/quays')
 if final:
  assert src.name=='NorthLight.blend'
  assert max(abs(q['error_mm']) for q in samples)<.5
 (dest/('Jetty.json' if final else src.stem+'_seat.json')).write_text(json.dumps(report,ensure_ascii=False,indent=1)+'\n')
 return report
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--stage',type=Path,default=root/'delivery/Blender/NorthLight.blend')
 p.add_argument('--publish',action='store_true')
 a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
 if a.publish:assert a.stage.resolve()==root/'delivery/Blender/NorthLight.blend'
 heading(a.stage.resolve(),a.publish)
