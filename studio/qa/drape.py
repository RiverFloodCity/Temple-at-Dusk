"""Moving camera test for a walking cuff. Load a performance in memory.
Use the actual posed meshes, keep the camera level relative to the root.
Example after --: S24 Rill left 81-135 --stage delivery/Blender
All images are for motion inspection. No changes are saved to the shot.
"""
from pathlib import Path
import argparse,sys,os
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from lib.craft import *
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('shot');p.add_argument('role');p.add_argument('side',choices=('left','right'))
p.add_argument('frames');p.add_argument('--stage',default='delivery/Blender')
p.add_argument('--floor',action='store_true')
p.add_argument('--treads',action='store_true',help='Use the deployed ramp from S24 in ship space, with near rail removed')
p.add_argument('--salon',action='store_true',help='Matched light and inlaid half-metre marks for an A/B comparison')
p.add_argument('--portrait',action='store_true',help='Include the final hair groom and place the witness floor at the stage marks')
p.add_argument('--palm',action='store_true',help='Centre on the middle joint of the selected hand')
p.add_argument('--tag',default='drape')
p.add_argument('--exposure',type=float,default=.3)
p.add_argument('-w',type=int,default=448);p.add_argument('-s',type=int,default=12)
p.add_argument('--at',nargs=3,type=float,default=(.196,-.049,.911))
p.add_argument('--view',nargs=3,type=float,default=(.855,-1.321,.076))
p.add_argument('--field',type=float,default=.862)
a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
if a.salon:a.floor=True;a.portrait=True
b.ops.wm.open_mainfile(filepath=str(ROOT/a.stage/(a.shot+'.blend')),load_ui=False,use_scripts=False)
s=sc();r=s.render
s.world=db.worlds.new('Bench • field')
s.world.use_nodes=True
sky=s.world.node_tree.nodes.get('Background')
sky.inputs[0].default_value=(.116,.146,.185,1.)
sky.inputs[1].default_value=.59
rig=s.objects[a.role+'  •  performance']
bones=rig.pose.bones
for o in s.objects:
 if o.type=='EMPTY' and o.instance_type=='COLLECTION':o.hide_render=True
 if o.type in {'CAMERA','EMPTY','ARMATURE'}:continue
 if a.portrait and o.parent==rig and o.type=='CURVES':continue
 if not o.name.startswith(a.role+' • '):
  o.hide_render=True;o.hide_viewport=True
print('Capture',sum(not o.hide_render for o in s.objects if o.type=='MESH'),'meshes',flush=True)
def place(data):
 t=db.objects.new('Witness • '+data.name,data)
 s.collection.objects.link(t)
 return t
if a.treads:
 ramp=s.objects['Hearth • unit 71']
 for obj in ramp.instance_collection.all_objects:
  if obj.name.startswith(('Hearth • 110 |','Hearth • 112 |')):
   plate=obj.copy()
   s.collection.objects.link(plate)
   plate.matrix_world=ramp.matrix_world@obj.matrix_world
elif a.salon:
 from qa.salon import atelier,lighting
 atelier(rig,1 if a.side=='left' else -1)
elif a.floor:
 # Grid fixed to world coordinates at the stage floor, so the sole can
 # be compared to the tile edge at the beginning and end of the stance.
 s.frame_set(1)
 z0=rig.matrix_world.translation.z
 print('Stance baseline',z0,flush=True)
 mat=[]
 for label,level in [('Warren',.110),('Stone',.138)]:
  m=db.materials.new(label)
  m.diffuse_color=(level,level*1.09,level*1.18,1.)
  m.use_nodes=True
  m.node_tree.nodes.get('Principled BSDF').inputs[0].default_value=m.diffuse_color
  mat.append(m)
 me=db.meshes.new('Half metre')
 pts=[(x*.50,y*.50,z0-.00042) for x in range(-40,41) for y in range(-40,41)]
 me.from_pydata(pts,[],[(i,i+81,i+82,i+1) for x in range(80) for y in range(80) for i in [x*81+y]])
 for m in mat:me.materials.append(m)
 for i,f in enumerate(me.polygons):f.material_index=(i//80+i)%2
 floor=place(me)
 if a.portrait:
  # Retain the tile phase while moving the test board across the site.
  x,y,_=rig.matrix_world.translation
  floor.location=(round(x),round(y),0.)
cam=place(db.cameras.new('Carriage'));s.camera=cam
cam.data.lens=36*V(a.view).length/a.field
cam.data.dof.use_dof=False
cam.data.clip_start=.015;cam.data.clip_end=32 if a.floor else 5
lamps=[]
for label,xyz,flux,rad,rgb in [
 ('Linen',(1.1,-1.65,1.21),127.,1.56,(1.,.86,.73)),
 ('Book',(-1.86,.17,.64),135.,1.7,(.91,.83,1.)),
 ('Line',(.23,1.09,.65),91.,.92,(.76,.85,1.))]:
 l=place(db.lights.new(label,'AREA'));l.data.energy=flux;l.data.color=rgb;l.data.shape='DISK';l.data.size=rad
 lamps.append((l,xyz))
if a.salon:lighting(lamps,sky)
s.cycles.device='CPU';s.cycles.denoising_use_gpu=False
s.cycles.samples=a.s;s.cycles.max_bounces=3;s.cycles.use_denoising=True
r.resolution_percentage=100;r.resolution_x=a.w;r.resolution_y=a.w
r.use_motion_blur=False;r.use_border=False;r.use_persistent_data=True
r.film_transparent=False
r.image_settings.file_format='PNG';r.image_settings.color_mode='RGB';r.image_settings.color_depth='8'
s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=a.exposure
sign=1 if a.side=='left' else -1
def reflect(pt):return V((sign*pt[0],pt[1],pt[2]))
folder=ROOT/'work/preview/motion'/a.tag
folder.mkdir(exist_ok=True,parents=True)
for group in a.frames.split(','):
 start,*end=map(int,group.split('-'))
 for f in range(start,(end[0] if end else start)+1):
  dest=folder/(a.shot+'_'+a.role+'_'+a.side+'_%04d.png'%f)
  if dest.exists():continue
  s.frame_set(f)
  root=rig.matrix_world@bones['Base'].matrix@bones['Base'].bone.matrix_local.inverted()
  if a.floor or a.treads:root=rig.matrix_world
  pivot=root@reflect(a.at)
  if a.palm:
   joint=bones['finger3-2.'+('L' if sign>0 else 'R')]
   pivot=rig.matrix_world@joint.head
  M=root.to_3x3()
  for ob,loc in lamps+[(cam,a.view)]:
   vec=M@reflect(loc)
   ob.location=pivot+vec;ob.rotation_euler=(-vec).to_track_quat('-Z','Y').to_euler()
  r.filepath=str(dest)
  b.ops.render.render(write_still=True)
  print('WITNESS',f,flush=True)
sys.stdout.flush();sys.stderr.flush()
os._exit(0)
