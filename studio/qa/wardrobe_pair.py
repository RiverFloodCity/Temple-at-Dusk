"""Compare edited wardrobe sets with the original shooting records.
    -P studio/qa/wardrobe_pair.py -- arrival --probe work/evidence/arrival
    -P studio/qa/wardrobe_pair.py -- lesson
"""
import sys,os
from pathlib import Path
import bpy as b
import argparse,json
from mathutils import Vector
base=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(base/'studio'))
from atelier.dressing import plates,sha,close,T

def audit(args):
 room=args.room
 folder=base/'delivery/Cast/Companion' if args.dir is None else args.dir.resolve()
 assert folder.is_relative_to(base)
 file=folder/(room.title()+'_Studies.blend')
 parts=plates(room)
 code,frame,players=T.LOCATIONS[room]
 source=json.loads((base/'delivery/Documentation/Ledger/CompanionStages.json').read_bytes())[room.title()]
 assert code==source['room'] and source['feature']==sha(base/'delivery/Blender'/(code+'.blend'))
 assert all(p['location_sha256']==source['photographed_from'] for p in parts)
 if args.dir is None:assert source['study']==sha(file)
 scene_sha=source['photographed_from'] if sha(file)==source['study'] else source['feature']
 b.ops.wm.open_mainfile(filepath=str(file),load_ui=False,use_scripts=False)
 scenes=sorted(b.data.scenes,key=lambda v:v.name)
 print('SCENES',[(v.name,len(v.objects),v.camera.name if v.camera else '-',v.users) for v in scenes],b.context.scene.name,flush=True)
 assert len(scenes)==3 and scenes[0]==b.context.scene
 eyes={int(j):val['eye'] for j,val in parts[0]['wardrobe'].items()}
 records=[]
 for scene,part in zip(scenes,parts):
  assert scene['Photograph']==part['id'] and scene['Backdrop']==code
  assert not scene['Feature shot'] and scene['Wardrobe study']==room.title()
  assert scene['Backdrop SHA256']==scene_sha
  assert list(scene['Cast IDs'])==players
  assert scene.frame_start==scene.frame_end==scene.frame_current==frame
  b.context.window.scene=scene
  scene.frame_set(frame)
  view=scene.camera
  r=scene.render
  assert [r.resolution_x,r.resolution_y]==part['lens']['gate'] and r.resolution_percentage==100
  assert not r.use_motion_blur and not r.use_border
  assert view['Study']==part['id']
  lens=part['lens']
  close(view.location[:],lens['seat'])
  look=view.matrix_world.to_quaternion()@Vector((0,0,-1.))
  aim=(Vector(lens['aim'])-view.matrix_world.translation).normalized()
  close(look,aim)
  close([view.data.dof.aperture_fstop,view.data.dof.focus_distance,view.data.lens],
        [lens['aperture'],lens['focus'],lens['lens']])
  group=[v for v in scene.objects if v.type=='ARMATURE']
  assert len(group)==2,[(v.name,v.get('Edition')) for v in group]
  shared=sorted(v.as_pointer() for v in group)
  if records:assert previous==shared
  previous=shared
  row=dict(scene=scene.name,view=part['id'],gate=lens['gate'],plate_sha256=part['sha256'],source_frame=frame,eye_error_m={},gaze_deg={})
  for j in players:
   obj,=[v for v in group if part['wardrobe'][str(j)]['actor']+'  •  performance'==v.name]
   p=sum(T.address(obj),Vector())*.5
   distance=(p-Vector(eyes[j])).length
   assert distance<.00003
   glance=sum((T.rel(obj,'Gaze.'+side)@Vector((0,-1,0)) for side in ('L','R')),Vector()).normalized()
   target=(Vector(eyes[next(k for k in players if k!=j)])-p).normalized()
   angle=glance.angle(target)*57.29578
   assert angle<.12
   row['eye_error_m'][str(j)]=distance
   row['gaze_deg'][str(j)]=angle
  records.append(row)
  print('CHECK',row,flush=True)
  if not args.probe:continue
  dst=args.probe.resolve()
  assert dst.is_relative_to(base/'work')
  dst.mkdir(exist_ok=True,parents=True)
  r.resolution_x,r.resolution_y=([480,640] if part['id'].isdecimal() else [640,360])
  r.image_settings.file_format='OPEN_EXR'
  scene.cycles.use_adaptive_sampling=False;scene.cycles.samples=18
  scene.cycles.device='CPU';scene.cycles.denoising_use_gpu=False
  r.filepath=str(dst/(part['id']+'.exr'))
  assert not Path(r.filepath).exists()
  b.ops.render.render(scene=scene.name,write_still=True)
 out=base/'work/audit/fittings'
 out.mkdir(exist_ok=True,parents=True)
 (out/(room+'.json')).write_text(json.dumps(dict(sha256=sha(file),file=file.name,shared_rigs=True,plates=records),indent=1,ensure_ascii=False)+'\n')
 print('Three views, two shared actors, one stage.',flush=True)
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('room',choices=T.LOCATIONS)
 parser.add_argument('--dir',type=Path)
 parser.add_argument('--probe',type=Path)
 audit(parser.parse_args(sys.argv[sys.argv.index('--')+1:]))
 sys.stdout.flush();sys.stderr.flush();os._exit(0)

