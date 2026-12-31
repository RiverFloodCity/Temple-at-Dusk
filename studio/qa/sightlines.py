"""Projection audit for the architectural cut, using the actual animated gate.
The measure is the projected width of a 230 mm horizontal rule at eye
depth, as a percentage of the image width. It is a repeatable comparison
between shots, without assumptions about species or face bounds. A point
behind a column still registers. Review the image for occlusions and staging.
Angles and rates are sampled at the centres of successive exposure frames.
The axis rate follows the line of sight. Rotation also includes camera roll.
"""
from pathlib import Path
import sys,csv,json,os,math,hashlib,argparse
from mathutils import Vector
import bpy as b
import numpy as np
from bpy_extras.object_utils import world_to_camera_view
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'studio'))
from atelier.unit import address
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def audit(path,key,out):
 b.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
 s=b.context.scene
 lens=s.camera
 for o in s.objects:
  if o.type in ('MESH','CURVES','CURVE','LIGHT','FONT','VOLUME'):o.hide_viewport=True
 cast={o.name.partition('  •  ')[0]:o for o in s.objects if o.type=='ARMATURE' and 'Head' in o.pose.bones and not o.hide_render}
 frames=[]
 prev=None
 samples={n:[] for n in cast}
 for f in range(1,s.frame_end+1):
  s.frame_set(f)
  at=lens.matrix_world.translation.copy()
  q=lens.matrix_world.to_quaternion()
  axis=q@Vector((0.,0.,-1.))
  right=q@Vector((.23,0,0))
  u=0 if not prev else (at-prev[0]).length*24.
  w=0 if not prev else 24.*math.degrees(math.atan2(axis.cross(prev[1]).length,axis.dot(prev[1])))
  spin=0.
  if prev:
   step=prev[2].rotation_difference(q)
   theta=2.*math.atan2(math.hypot(step.x,step.y,step.z),abs(step.w))
   spin=24.*math.degrees(theta)
  prev=at,axis,q
  rate=0.;person='';points={}
  for name,o in cast.items():
   if o.hide_viewport:continue
   eyes=address(o)
   eye=sum(eyes,Vector())/len(eyes)
   x,y,z=world_to_camera_view(s,lens,eye)
   if z<=lens.data.clip_start or z>lens.data.clip_end:continue
   wid=abs(world_to_camera_view(s,lens,eye+right)[0]-x)*100.
   # Retain a small allowance at frame edges, also for actors crossing the gate.
   if not (-wid*.005<=x<=1.+wid*.005 and -wid*.01<=y<=1.+wid*.01):continue
   points[name]=[round(x,5),round(1.-y,5),round(wid,4)]
   samples[name].append((wid,f))
   if wid>rate:person=name;rate=wid
  frames.append(dict(f=f,x=[round(t,6) for t in at],axis=[round(t,7) for t in axis],
                     mm=round(lens.data.lens,4),focus=round(lens.data.dof.focus_distance,5),
                     velocity=round(u,5),angular=round(w,5),rotation=round(spin,5),rate=round(rate,5),role=person,marks=points))
 r=np.asarray([a['rate'] for a in frames])
 k=int(r.argmax())
 counts={n:dict(frames=len(v),width=round(max(v)[0],5),frame=max(v)[1]) for n,v in samples.items() if v}
 stats=dict(shot=key,sha256=sha(path),length=s.frame_end,eye_frames=int(np.sum(r>0.)),median=round(float(np.median(r)),4),
           max=frames[k]['rate'],role=frames[k]['role'],frame=k+1,velocity=max(v['velocity'] for v in frames),
           angular=max(v['angular'] for v in frames),rotation=max(v['rotation'] for v in frames),actors=counts)
 out.mkdir(exist_ok=True,parents=True)
 (out/(key+'.json')).write_text(json.dumps(dict(stats=stats,frames=frames),ensure_ascii=False,allow_nan=False)+'\n')
 print('VIEW',key,'median',stats['median'],'max',stats['max'],stats['role'],stats['frame'],
       'travel',stats['velocity'],'angle',stats['angular'],flush=True)
 return stats
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('shots',nargs='*')
 p.add_argument('--path',default='delivery/Blender')
 p.add_argument('--tag',default='views')
 p.add_argument('--publish',action='store_true')
 a=p.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
 shots=[s['id'] for s in csv.DictReader((root/'studio/shots.csv').open(encoding='utf-8-sig'))]
 out=root/'work/audit'/a.tag
 stats=[audit(root/a.path/(n+'.blend'),n,out) for n in a.shots or shots]
 if a.publish:
  assert not a.shots and a.path=='delivery/Blender'
  to=root/'delivery/Documentation/Ledger'
  with (to/'Sightlines.csv').open('w',encoding='utf-8-sig',newline='') as f:
   w=csv.writer(f)
   w.writerow(['shot','frames','eye_depth_frames','median_pct','peak_pct','actor','frame','max_m_s','max_axis_deg_s','max_rotation_deg_s','blend_sha256'])
   for v in stats:w.writerow([v[k] for k in ('shot','length','eye_frames','median','max','role','frame','velocity','angular','rotation','sha256')])
if __name__=='__main__':main()

