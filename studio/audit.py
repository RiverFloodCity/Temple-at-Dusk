"""Open the saved sets without auto-run, audit internal and linked data, write a manifest.
Run in Blender from the root. No .blend or user preference is written."""
import sys,os,math,json,hashlib,csv
from pathlib import Path
import bpy
base=Path(__file__).resolve().parent.parent
out=base/'work'/'audit'
out.mkdir(exist_ok=True,parents=True)
names=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
shots={r['id']:r for r in csv.DictReader((base/'studio'/'shots.csv').open(encoding='utf-8-sig'))}
bad=[]
for n in names or shots:
 p=base/'delivery'/'Blender'/(n+'.blend')
 if not p.is_file():bad.append(n+' missing');continue
 bpy.ops.wm.open_mainfile(filepath=str(p),use_scripts=False,load_ui=False)
 s=bpy.context.scene;d=bpy.data;C=s.camera
 images=[];errors=[]
 for im in d.images:
  if not im.filepath or im.source!='FILE':continue
  pt=Path(bpy.path.abspath(im.filepath)).resolve()
  if not im.filepath.startswith('//') or not pt.is_relative_to(base):errors.append(im.name+' outside')
  if not pt.is_file() and not im.packed_file:errors.append(im.name+' missing')
  images.append(im.filepath)
 if d.libraries:errors.append('linked library')
 if s.frame_end!=round(24*float(shots[n]['seconds'])) or s.frame_start!=1:errors.append('frame range')
 if (s.render.resolution_x,s.render.resolution_y,s.render.resolution_percentage,s.render.fps,s.render.fps_base)!=(3840,2160,100,24,1.):errors.append('settings')
 if not C or C.type!='CAMERA':errors.append('no camera')
 traj=[]
 for f in sorted(set([1,round(s.frame_end/2),s.frame_end]+list(range(1,s.frame_end+1,12)))):
  s.frame_set(f)
  M=C.matrix_world
  lens=C.data.lens;focus=C.data.dof.focus_distance
  if not all(math.isfinite(q) for q in list(M.translation)+list(M.to_quaternion())+[lens,focus]):errors.append('nonfinite camera')
  traj.append([f]+[round(q,6) for q in (lens,focus,*M.translation,*M.to_quaternion())])
 row=dict(shot=n,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),version=list(d.version),imagePaths=sorted(set(images)),issues=errors,variant=s.get('Variant'),length=s.frame_end,camera=C.name,cameras=sorted(o.name for o in s.objects if o.type=='CAMERA'),performers=sorted(o.name for o in s.objects if o.type=='ARMATURE'),objects=len(d.objects),polygons=sum(len(m.polygons) for m in d.meshes),curves=len(d.hair_curves),animations=len(d.actions),lights=len(d.lights),cameras_xyz=traj)
 print(n,row['variant'],len(images),len(row['performers']),errors,flush=True)
 (out/('%s.json'%n)).write_text(json.dumps(row,indent=1,ensure_ascii=False)+'\n')
 if errors:bad.append(n+' '+str(errors))
print('AUDIT',bad or 'ok',flush=True)
sys.stdout.flush();os._exit(1 if bad else 0)
