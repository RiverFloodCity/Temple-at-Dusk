"""Unit stills. Photograph the performance of an actor at a particular
instant, in the original set with its real lighting, reflections and cast.
Each still uses an additional independent vertical camera and a short
shutter. Neither the scene file nor the theatrical camera is changed.
Run in Blender, arguments after --, from the project root. The entries
in the plan are documented in frames, metres, degrees and lens mm.
"""
import os,sys,argparse,hashlib,shutil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from lib.craft import *

def rel(o,key):
 bone=o.pose.bones[key]
 return (o.matrix_world@bone.matrix@bone.bone.matrix_local.inverted()).to_3x3()
def level(theta):return V((sin(theta),-cos(theta),0))
def address(o):
 bones=o.pose.bones
 if o.get('Fit at jaw'):
  # The gaze bones still carry the intended directions. In a refitted
  # head, measure the centres of the two sockets themselves.
  role=o.name.partition('  •  ')[0]
  pivots=[sc().objects['Globe   /   '+role+'  '+s] for s in ('L','R')]
  assert all(x.parent==o for x in pivots)
  return [x.matrix_world.translation.copy() for x in pivots]
 if 'Gaze.L' in bones:
  return [o.matrix_world@bones['Gaze.'+s].head for s in ('L','R')]
 # Some nonhuman rigs have no independent eye aim.
 head=bones['Head']
 return [o.matrix_world@head.head+rel(o,'Head')@V((0.,-.081,.072))]
def focus(spec,fig):
 z=V((0,0,1))
 if 'anchor' in spec:
  frame=sc().objects[spec['anchor']].matrix_world
  aims=[frame@V(spec['local'])]
  look=(frame.to_3x3()@V(spec.get('ray',(0.,-1.,0.)))).normalized()
 elif 'spot' in spec:
  aims=[V(spec['spot'])]
  look=level(rad(spec.get('front',0.)))
 else:
  aims=address(fig)
  look=(rel(fig,'Head')@V((0.,-1.,0.))).normalized()
 eyes=sum(aims,V((0,0,0)))/len(aims)
 turn=atan2(look.x,-look.y)
 pitch=rad(spec['rise'])
 theta=rad(spec['yaw'])+turn*(0 if spec.get('absolute') else 1)
 flat=level(theta);right=z.cross(flat)
 ray=(cos(pitch)*flat+sin(pitch)*z).normalized()
 up=ray.cross(right)
 dp=spec['span']
 distance=dp*spec['lens']/32.
 # Screen position of the eye in fractions of the gate. Origin at
 # upper left, before the small iris pull towards the forward eye.
 tx,ty=spec['at']
 target=eyes+dp*((.5-tx)*.75*right+(ty-.5)*up)
 target+=V(spec.get('adjust',(0.,0.,0.)))
 seat=target+distance*ray
 near=min((seat-p).dot(ray) for p in aims)
 far=max((seat-p).dot(ray) for p in aims)
 depth=.783*near+.217*far+spec.get('pull',-.006)
 return seat,target,depth,eyes,look

def take(s,info,args,source):
 identifier=info['id']
 folder=args.path
 scene=info['shot']
 timecode=info['frame']
 target=folder/(identifier+'.exr')
 receipt=target.with_suffix('.json')
 if shutil.disk_usage(folder).free<45*(1<<30):raise OSError('Disk reserve')
 assert 1<=timecode<=s.frame_end
 if target.is_file():
  record=json.loads(receipt.read_bytes())
  assert record['spec']==info and record['model']==source and record['width']==args.width and record['samples']==args.samples
  print('Present',identifier,flush=True);return
 s.frame_set(timecode)
 actor=s.objects[info['role']+'  •  performance'] if not ('anchor' in info or 'spot' in info) else None
 seat,aim,lens,eyes,look=focus(info,actor)
 camera=cam('Gallery  /  '+identifier,seat,aim,info['lens'],ap=info['aperture'],focus=lens)
 data=camera.data;data.sensor_fit='VERTICAL';data.sensor_height=32.;data.sensor_width=24.
 data.dof.aperture_blades=9
 r=s.render;r.resolution_percentage=100;r.resolution_x=args.width;r.resolution_y=args.width*4//3
 r.image_settings.file_format='OPEN_EXR';r.image_settings.color_mode='RGB'
 r.image_settings.color_depth='16';r.image_settings.exr_codec='PIZ'
 r.use_border=False;r.use_motion_blur=False;r.use_persistent_data=True
 r.pixel_aspect_x=1;r.pixel_aspect_y=1
 s.cycles.device='CPU';s.cycles.denoising_use_gpu=False;s.cycles.use_denoising=True
 s.cycles.samples=args.samples;s.cycles.use_adaptive_sampling=args.samples>16
 s.cycles.adaptive_min_samples=max(4,round(args.samples*.132))
 s.cycles.adaptive_threshold=.0109
 d=dict(spec=info,model=source,eyes=list(eyes),axis=list(look),seat=list(seat),aim=list(aim),
        focus=lens,width=args.width,samples=args.samples,gate_mm=[24,32])
 r.filepath=str(folder/('.take_'+identifier+'.exr'))
 print('CAMERA',identifier,scene,timecode,tuple(round(x,3) for x in seat),round(lens,3),flush=True)
 start=time.perf_counter()
 b.ops.render.render(write_still=True)
 receipt.write_text(json.dumps(d,ensure_ascii=False,indent=1)+'\n')
 Path(r.filepath).replace(target)
 print('NEGATIVE',identifier,round(time.perf_counter()-start,2),target.stat().st_size,flush=True)
def main():
 p=argparse.ArgumentParser()
 p.add_argument('plan',type=Path)
 p.add_argument('path',type=Path)
 p.add_argument('--only',default='')
 p.add_argument('--width','-w',default=1536,type=int)
 p.add_argument('--samples','-s',default=76,type=int)
 a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
 assert a.path.resolve().is_relative_to(ROOT/'work') and a.width%3==0
 a.path=a.path.resolve();a.path.mkdir(exist_ok=True,parents=True)
 # The distributed Unit folder contains signed per-exposure receipts.
 # With a receipt folder as input, its own sampling and gate are used.
 receipts=a.plan.is_dir()
 if receipts:
  source_cards=[json.loads(f.read_bytes()) for f in sorted(a.plan.glob('[0-9][0-9].json'))]
  plan=[c['spec'] for c in source_cards]
 else:
  plan=json.loads(a.plan.read_bytes())
 assert len(plan)==len(set(c['id'] for c in plan))>0
 pending=set(a.only.split(',')) if a.only else set()
 if pending-set(c['id'] for c in plan):raise KeyError('Unknown unit portrait requested')
 active=None
 ids=a.only.split(',')
 for pos,item in enumerate(plan):
  if a.only and item['id'] not in ids:continue
  tag=item['shot']
  if tag!=active:
   stage=ROOT/'delivery/Blender'/(tag+'.blend')
   with stage.open('rb') as f:source=hashlib.file_digest(f,'sha256').hexdigest()
   b.ops.wm.open_mainfile(filepath=str(stage),load_ui=False,use_scripts=False)
   active=tag
  if receipts:
   c=source_cards[pos]
   a.width=c['width'];a.samples=c['samples']
   if c['model']!=source:raise ValueError('The shot differs from its performance record')
  take(sc(),item,a,source)
 print('COMPLETE',a.path,flush=True)
if __name__=='__main__':
 main()
 sys.stdout.flush();sys.stderr.flush();os._exit(0)

