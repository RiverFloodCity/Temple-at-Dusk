"""Orthogonal and camera-relative movement of real banner tips and brass.
Loads the actual linked capture. Tests on the suspended edge use the two
loaded mesh histories (damask and embroidery). Optical projection is before
occlusion, with the camera held fixed over a 16-frame interval."""
import json,sys,csv,hashlib
import numpy as np
import bpy as b
from mathutils import Vector,Euler
from pathlib import Path
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'studio'))
from lib.optics import channels
from northline import SHIFT
book=root/'delivery/Documentation/Ledger/Walk'
def gather(curves,ob,field,axis,F):
 if (field,axis) in curves:
  fc=curves[field,axis]
  return np.asarray([fc.evaluate(j) for j in F])
 return np.full(len(F),getattr(ob,field)[axis] if field in ('location','rotation_euler') else getattr(ob,field))
def trip(obj,field,F):
 curves=channels(obj)
 return np.stack([gather(curves,obj,field,i,F) for i in range(3)],axis=1)
def R(e):
 return np.asarray([np.array(Euler(t).to_matrix()) for t in e],dtype=np.float64)
def audit(src):
 b.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
 s=b.context.scene
 assert s.camera.name==SHIFT and s.camera.parent is None
 cam=s.camera
 F=list(range(1281,2562));n=len(F)
 loc=trip(cam,'location',F)
 rot=R(trip(cam,'rotation_euler',F))
 p=cam.data
 assert p.sensor_fit=='HORIZONTAL'
 fx,yshift=[gather(channels(p),p,z,0,F)[:,None] for z in ('lens','shift_y')]
 f=fx/p.sensor_width*1920.
 def projection(world):
  x,y,zz=np.moveaxis(np.einsum('bkj,bji->bki',world-loc[:,None],rot),-1,0)
  z=(-zz).clip(min=.01)
  return np.stack([x*f/z+960,540-y*f/z+1920*yshift,z],axis=-1)
 labels=sorted([o for o in s.objects if o.name.startswith('The three teachings • ')],key=lambda o:(o.location.y,o.location.x))
 print('BANNERS',len(labels),flush=True)
 assert len(labels)==6
 report=[]
 for j,o in enumerate(labels):
  assert o.parent is None
  mats=R(trip(o,'rotation_euler',F))
  c=o.instance_collection
  assert c is not None and len(c.objects)==2
  basis=[]
  for mesh in c.objects:
   key=mesh.data.shape_keys
   assert key and len(key.key_blocks)==4
   bag=channels(key)
   data=np.zeros((n,3))
   for h,block in enumerate(list(key.key_blocks)[1:]):
    curve=bag.get((block.path_from_id('value'),0))
    assert curve
    data[:,h]=[curve.evaluate(q) for q in F]
   basis.append(data)
   if 'Embroidered' in mesh.name:
    sub=mesh
  assert np.array_equal(*basis)
  # Follow the same sampled point indices throughout the move.
  verts=[]
  for k in sub.data.shape_keys.key_blocks:
   flat=np.empty(3*len(k.data),'f');k.data.foreach_get('co',flat)
   verts.append(flat.reshape(-1,3))
  bottom=verts[0][:,2]
  xx=verts[0][:,0]
  ids=np.unique([np.argmin(bottom+np.abs(xx-a)*5.) for a in np.linspace(np.min(xx),np.max(xx),15)])
  xyz=np.stack(verts).astype('d')[:,ids]
  pos=xyz[0]+np.einsum('bh,hji->bji',data,xyz[1:]-xyz[0])
  mat=np.asarray(sub.matrix_world)
  points=(pos@mat[:3,:3].T+mat[:3,3]-np.array(c.instance_offset))*o.scale[:]
  world=np.einsum('bki,bji->bkj',points,mats)+np.asarray(o.location)[None,None,:]
  step=np.linalg.norm(np.diff(world,axis=0),axis=2)
  px=projection(world)
  resting=projection(np.tile(np.mean(world,axis=0),(n,1,1)))
  following=projection(np.concatenate((world[16:],world[-16:])))
  keep=(px[...,2]>.1)&(px[...,0]>3.)&(px[...,0]<1917)&(px[...,1]>3)&(px[...,1]<1077)
  frames=np.where(keep.any(axis=1))[0]
  shift=np.linalg.norm((px-resting)[...,:2],axis=-1)*keep
  swing=np.linalg.norm((px-following)[...,:2],axis=-1)*keep
  k=int(np.unravel_index(np.argmax(swing),swing.shape)[0])
  report.append(dict(index=j+1,first=F[frames[0]] if len(frames) else None,last=F[frames[-1]] if len(frames) else None,
        swell_mm=round(float(1000*step.max()),2),span_cm=round(float(100*np.ptp(world,axis=0).max()),2),
        position_px=round(float(shift.max()),3),travel_px=round(float(swing.max()),3),peak_frame=F[k]))
  print('Cloth',report[-1],flush=True)
  # Verify reconstruction against evaluated geometry and lens.
  for tid in [k,447+17*j]:
   s.frame_set(F[tid]);dg=b.context.evaluated_depsgraph_get()
   t=0
   for item in dg.object_instances:
    part=item.object
    if part.name!=sub.name or part.original!=sub:continue
    mp=item.matrix_world
    arr=np.array([mp@part.data.vertices[int(i)].co for i in ids])
    dev=np.max(np.abs(world[tid]-arr))
    if dev>1.:continue
    assert dev<.0001,(dev,sub.name)
    camera=cam.evaluated_get(dg)
    proj=camera.calc_matrix_camera(dg,x=1920,y=1080)@camera.matrix_world.normalized().inverted()
    affine=np.array(proj)
    screen=arr@affine[:,:3].T+affine[:,3]
    sample=screen[:,:2]/screen[:,3:]*np.array([960,-540])+np.array([960,540])
    if keep[tid].any():assert np.max(abs(sample[keep[tid]]-px[tid,keep[tid],:2]))<.08
    t+=1
   assert t==1,(t,sub.name)
 assert len(report)==6 and all(0<r['travel_px']<60 and r['swell_mm']<18 for r in report)
 # Release and catch of the two teeth are carried by actual spot effects.
 # The air path between the brass and the listener moves the audible attack
 # slightly past the physical release. Use the source clock, not arrival.
 with (book/'Diegetic.csv').open('r',encoding='utf-8-sig',newline='') as fp:
  cues={row['event']:row for row in csv.DictReader(fp)}
 steps=[]
 w=next(x for x in b.data.collections if x.name=='Archive • level approach' and not x.library)
 ring=w.objects['Astrolabe • orbital scales']
 assert not ring.library
 ticks=np.arange(3325,s.frame_end+1)
 seconds=(ticks-1)/24.
 measured=gather(channels(ring),ring,'rotation_euler',2,ticks.tolist())
 direction=np.sign(measured[-1]-measured[0])
 assert direction in (-1,1)
 expected=np.full_like(seconds,measured[0])
 for j,span in enumerate([.096,.064]):
  cue=cues['31  Spindle '+str(j)]
  catch=cues['32  Bearing '+str(j)]
  t0=float(cue['start_s'])
  t1=float(catch['start_s'])
  tau=np.clip((seconds-t0)/(t1-t0),0,1)
  shaped=tau**3*(10.-15.*tau+6.*tau**2)
  expected+=shaped*direction*span
  start=int(np.nonzero(seconds<=t0)[0][-1])
  stop=int(np.nonzero(seconds>=t1)[0][0])
  deg=(measured[stop]-measured[start])*180./np.pi
  steps.append(dict(start_s=t0,bearing_s=t1,arrival_s=float(cue['arrival_s']),
    first=int(ticks[start]),last=int(ticks[stop]),angle_degrees=round(float(deg),6)))
  # Confirm the action selected by the evaluated scene, including instancing.
  for t in [start,(start+stop)//2,stop]:
   s.frame_set(int(ticks[t]))
   dg=b.context.evaluated_depsgraph_get()
   samples=[q.object.rotation_euler[2] for q in dg.object_instances if q.object.original==ring]
   assert len(samples)==1 and abs(samples[0]-measured[t])<1.e-5
  print('Spindle',steps[-1],flush=True)
 delta=float(abs(measured-expected).max())
 assert np.min(direction*np.diff(measured))>=-1.e-6 and delta<.000001
 return dict(stage=src.name,sha256=hashlib.sha256(src.read_bytes()).hexdigest(),
             optics_px=[1920,1080],move_interval_frames=16,occultation=False,cloth_frames=[F[0],F[-1]],
             cloth=report,mechanism=steps,peak_error_rad=delta,cloud=s.get('Western cloud amount',0.))
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 publish='--publish' in args
 assert not set(args)-{'--publish'}
 stats=audit(root/'delivery/Blender/NorthLight.blend')
 out=book if publish else root/'work/audit'
 out.mkdir(parents=True,exist_ok=True)
 (out/'Draught.json').write_text(json.dumps(stats,indent=1,ensure_ascii=False)+'\n')

