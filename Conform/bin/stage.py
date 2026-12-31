"""Build independent .blend takes. All previous files are read only.
Usage from Conform: bash bin/roll stage build [S01 J10 ...]
                        bin/roll stage verify
A new, unparented optical assembly drives the saved scene. The director's takes
remain in the two source directories and are never saved in place.
"""
import bpy as b,math,os,sys,numpy as np,time,shutil
from pathlib import Path
sys.dont_write_bytecode=True
base=Path.cwd()
assert base.name=='Conform'
sys.path[:0]=[str(base/'bin'),str(base.parent/'studio'),str(base.parent/'Journey/bin')]
from survey import load,curves,camera
from mapcut import *
from lib.craft import linear_keys
from mathutils import Vector,Matrix
db=b.data
def path(k):return base/'shots'/(name(k)+'_'+k+'.blend')
def info(k):return json.loads((base/'cut'/(k+'.json')).read_text())
def open_take(k):
 b.ops.wm.open_mainfile(filepath=str(path(k)),load_ui=False,use_scripts=False)
 s=b.context.scene
 assert s['Source take']==k and s['Number']==name(k)
 return s
def translate(f,axis,value):
 for knot in f.keyframe_points:
  knot.handle_left[axis]+=value;knot.handle_right[axis]+=value;knot.co[axis]+=value
 f.update()
def block(ob,mode):
 # Translate a walk in space by its previous displacement. Retain its foot plants.
 for fc in curves(ob):
  if fc.data_path=='location' and fc.array_index in (0,1):
   a,b1=fc.evaluate(1),fc.evaluate(144)
   translate(fc,1,mode*(b1-a))
   print('BLOCK',ob.name,fc.array_index,round(a,3),round(b1,3),round(fc.evaluate(1),3),round(fc.evaluate(144),3))
def aircraft(k):
 count=0
 for ob in db.objects:
  if ob.type!='EMPTY' or not ob.instance_collection:continue
  fc=[f for f in curves(ob) if f.data_path=='location']
  if not fc:continue
  if k in ('J50','J46') and ob.name.startswith('Pale underwing'):
   # Its one hero crossing belongs to S23.
   ob.hide_render=True;ob.hide_viewport=True
   continue
  if k=='J54' and ob.name.startswith('The last courier'):
   ob.hide_render=True;ob.hide_viewport=True
   continue
  for f in fc:
   pts=f.keyframe_points
   if len(pts)<2 or any(p.interpolation!='LINEAR' for p in pts):continue
   f.extrapolation='LINEAR'
   # Offset the local traffic lanes by a few seconds to avoid the same ship
   # crossing twice on a cut. Preserve the actual velocity and heading.
   if k in ('J50','J46','J54'):
    dt={'J50':69,'J46':-73,'J54':92}[k]
    translate(f,0,dt)
   count+=1
 print('LANES',k,count)
def switches(k):
 if k in ('S21','J53'):
  count=0
  for ob in [*db.lights,*db.materials]:
   if not ob.name.startswith(('North berth • ','Switch • ')):continue
   source=ob.node_tree if isinstance(ob,b.types.Material) else ob
   if not source:continue
   for f in curves(source):
    # Maintain real two-frame rise and seven-frame decay for each relay.
    # Start the bridge on the crane; the two rings come on in the next view.
    first=f.keyframe_points[0].co.x
    translate(f,0,round(69+(first-49)*2.12)-first)
    count+=1
  assert count==160,count
  print('BERTH',k,count)
 elif k=='S22':
  count=0
  for l in db.lights:
   if not l.name.startswith('Votive flood'):continue
   f,=[fc for fc in curves(l) if fc.data_path=='energy']
   final=f.evaluate(180)
   assert final>0
   l.animation_data_clear();l.energy=final;count+=1
  assert count==69,count
  print('STEADY',count)
def seats():
 # The second tower exterior is after the lift, so its two passengers
 # are now seated. Append only their original, seated collections.
 hall=next(c for c in db.collections if c.name.startswith('Lantern 2 • first arrivals'))
 with db.libraries.load(str(Path(shots['S17']['file']).resolve()),link=False) as (src,dst):
  dst.collections=[n for n in src.collections if n.startswith(('Cast   /   02   /   Obi-Wan','Cast   /   09   /   Shaak'))]
 assert len(dst.collections)==2
 for c in dst.collections:
  hall.children.link(c);c.hide_render=False
  print('AFTER',c.name,len(c.all_objects))
def aisle(s):
 # One rigid correction for both cameras, about the same pivot. The
 # student's shoulder must clear the projecting copper lip of the desk.
 ob=db.objects['Nalo / blocking']
 assert not ob.parent
 axis=db.objects.new('03  /  Clear of the desk',None)
 s.collection.objects.link(axis)
 pivot=Vector((.05,-33.225,0))
 rot=math.radians(2.99)
 axis.location=pivot-Matrix.Rotation(rot,3,'Z')@pivot
 axis.rotation_euler.z=rot
 ob.parent=axis
def finish_drill(s):
 # The other pupils already lower their blades at the end of the first
 # exercise. Close the remaining blue emitter before the new exercise.
 blade,=[o for o in s.objects if o.name.startswith('Kei • Teaching blade')]
 lights=[o for o in s.objects if o.type=='LIGHT' and o.name.startswith('Spill • Kei')]
 assert len(lights)==4
 for obj,prop in [(blade,'scale')]+[(o,'location')for o in lights]+[(o.data,'energy')for o in lights]:
  for fc in curves(obj):
   if fc.data_path!=prop:continue
   points=fc.keyframe_points
   low=fc.evaluate(1);high=fc.evaluate(74)
   points[-1].co.y=low
   for frame,u in ((108,1.),(111,.91),(115,.58),(119,.09),(121,0.)):
    points.insert(frame,low+(high-low)*u,options={'FAST'})
   fc.update()
 print('DIM',blade.name)
def continuity(s,k):
 import mill
 if k in ('S03','S05','S07','S24','S13'):
  mill.fit(k,s,True,2)
 if k=='S06':mill.acanthus()
 if k=='S02':
  mill.roofs(s,1)
  db.objects['Broken cloud • rake'].data.energy=1.24
  db.objects['Sky • soft return'].data.energy=.39
 if k=='S07':block(db.objects['Dari / blocking'],-1.)
 if k=='J28':
  for label in ('Nalo','Suvi','Pell'):
   block(db.objects[label+' / blocking'],1.)
  for f in curves(db.objects['Astrolabe • orbital scales']):
   if f.data_path=='rotation_euler':translate(f,1,f.evaluate(144)-f.evaluate(1))
 if k in ('S07','J28'):aisle(s)
 if k=='J36':
  for who in ['Sora','Issa']:block(db.objects[who+' / blocking'],-1.)
  finish_drill(s)
 if k=='S21':
  for co in db.collections:
   if co.name.startswith(('60  /  The last guests','Cast   /   03   /   Anakin','Cast   /   35   /   Padm','97    /   Eye light')):
    co.hide_render=True;co.hide_viewport=True;print('OFF',co.name)
 if k in ['S21','J53','S22']:switches(k)
 if k in ['J53','J50','J46','J54']:aircraft(k)
 if k=='J46':seats()
def gate(s):
 r=s.render
 r.resolution_x=768;r.resolution_y=432;r.resolution_percentage=100
 r.pixel_aspect_x=1.;r.pixel_aspect_y=1.;r.fps=24;r.fps_base=1.
 r.use_motion_blur=False;r.motion_blur_shutter=.38
 r.use_persistent_data=True;r.use_border=False;r.use_compositing=False;r.use_sequencer=False
 r.image_settings.file_format='OPEN_EXR';r.image_settings.color_mode='RGB'
 r.image_settings.color_depth='16';r.image_settings.exr_codec='ZIP'
 r.engine='CYCLES'
 c=s.cycles;c.device='CPU';c.samples=12;c.seed=23;c.use_animated_seed=False
 c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_use_gpu=False;c.use_adaptive_sampling=False
 c.max_bounces=min(c.max_bounces,5);c.diffuse_bounces=min(c.diffuse_bounces,2)
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 s.view_settings.exposure=0.
def insert(s,k):
 r=info(k);start,end=r['interval']
 for m in list(s.timeline_markers):s.timeline_markers.remove(m)
 old=s.camera;d=old.data.copy();d.animation_data_clear()
 d.name='03  /  '+k;d.sensor_fit='HORIZONTAL';d.sensor_width=36.;d.dof.focus_object=None
 cam=db.objects.new(name(k)+'  /  '+k+'  /  Camera',d)
 s.collection.objects.link(cam);s.camera=cam
 cam.rotation_mode='QUATERNION';cam['Source']=shots[k]['camera'];cam['Travel']=r['mode']
 for frame,p in enumerate(r['keys'],r['first']):
  cam.location=p[0:3];cam.rotation_quaternion=p[3:7]
  d.lens=p[7];d.dof.focus_distance=p[8];d.shift_x=p[9];d.shift_y=p[10]
  for prop in ['location','rotation_quaternion']:cam.keyframe_insert(data_path=prop,frame=frame)
  for prop in ['lens','shift_x','shift_y']+(['dof.focus_distance'] if d.dof.use_dof else []):d.keyframe_insert(data_path=prop,frame=frame)
 for ob in [cam,d]:
  linear_keys(ob)
  for c in curves(ob):c.extrapolation='LINEAR'
 for scene in list(db.scenes):
  if scene!=s and not scene.library:db.scenes.remove(scene)
 for o in list(db.objects):
  if o.type=='CAMERA' and o!=cam and not o.library and (o.name.startswith('Camera  /  J') or o==old):db.objects.remove(o,do_unlink=True)
 for key in ['Take','Camera move','Source begin','Source end','Clock rate','Unit','Exposure trim','Published','Camera','Presence','Action','QC','Shot','Picture','Length at 24 fps']:
  if key in s:del s[key]
 s.name=name(k)+'  /  '+shots[k]['label']
 s['Number']=name(k);s['Source take']=k;s['Movement']=r['mode'];s['Clock']=1.;s['Frames']=end-start+1
 s.frame_start=start;s.frame_end=end;s.use_preview_range=False
 s.timeline_markers.new(name(k)+'  /  '+k,frame=start);s.timeline_markers.new('CUT',frame=end+1)
 for scr in db.screens:
  for a in scr.areas:
   if a.type=='VIEW_3D':
    v=a.spaces.active;v.shading.type='SOLID';v.camera=cam
    v.overlay.show_overlays=False;v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=0;v.clip_end=78000
 for doc in list(db.texts):
  if doc.name.startswith('00  ·  Architectural Journey') and not doc.library:db.texts.remove(doc)
 data=db.texts.new('00  ·  '+name(k))
 data.write(s.name+'\n原镜号 '+k+'\n'+r['mode']+'\n原场景时钟 24 fps，摄影机两端各多留 8 帧。\n')
 s.render.filepath='//../cache/'+name(k)+'/'
 s.frame_set((start+end)//2)
def save(k):
 s=load(k);continuity(s,k)
 gate(s);insert(s,k)
 b.context.preferences.filepaths.save_version=0
 dest=path(k);tmp=dest.with_name('staging_'+dest.name)
 assert not tmp.exists() and not dest.is_symlink()
 rc=b.ops.wm.save_as_mainfile(filepath=str(tmp),compress=True,relative_remap=True,check_existing=False)
 assert 'FINISHED'in rc;tmp.replace(dest)
def check(k):
 s=open_take(k);cam=s.camera;r=info(k);a,z=r['interval']
 assert len(db.scenes)==1 and s.frame_start==a and s.frame_end==z and z-a+1==shots[k]['frames']
 assert not(cam.parent or cam.constraints or cam.data.dof.focus_object)
 assert s.render.frame_map_old==s.render.frame_map_new and s.render.fps==24 and s.render.fps_base==1.
 for ob in (cam,cam.data):
  assert not ob.animation_data.drivers and not ob.animation_data.nla_tracks
  for f in curves(ob):
   assert not f.modifiers and len(f.keyframe_points)==z-a+17 and all(p.interpolation=='LINEAR'for p in f.keyframe_points)
 missing=[f for f in b.utils.blend_paths(absolute=True,packed=False)if f and not os.path.exists(f) and not f.startswith('<') and not f.endswith(('.exr','/'))]
 assert not missing,missing[:3]
 # Check the actual set for the first, central and last exposures.
 # The same independent camera is also evaluated in an empty scene on every
 # frame and on both shutter handles without solving the entire cast twice.
 def sample(sc,i):
  sc.frame_set(i);p=camera(sc);q=r['keys'][i-r['first']]
  assert max(abs(u-v)for u,v in zip(p[:3],q[:3]))<.001
  assert abs(1.-abs(sum(u*v for u,v in zip(p[3:7],q[3:7]))))<1e-5
  assert abs(p[7]-q[7])<.0001
  return p
 for i in (a,(a+z)//2,z):sample(s,i)
 sc=db.scenes.new('Isolated optics');sc.collection.objects.link(cam);sc.camera=cam
 b.context.window.scene=sc
 actual=[sample(sc,i)for i in range(a-8,z+9)]
 Path('log/'+k+'_camera.json').write_text(json.dumps(actual))
 print('CHECK',k,z-a+1,len(missing),cam.name,flush=True)
if __name__=='__main__':
 mode,*args=sys.argv[sys.argv.index('--')+1:]
 assert mode in ('build','update','verify')
 for k in args or order:
  if shutil.disk_usage(base).free<64<<30:raise RuntimeError('Disk')
  if mode=='update' or (mode=='build' and not path(k).is_file()):
   assert args or mode!='update'
   save(k)
  if mode=='build' and Path('log/'+k+'_camera.json').exists():continue
  check(k)
 print('DONE',mode,flush=True)
 os._exit(0)

