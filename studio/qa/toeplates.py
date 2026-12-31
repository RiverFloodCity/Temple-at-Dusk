"""Low fixed test camera at an actor's left heel. Original shoe and action.
The test floor has a transverse brass inlay every 50 mm. It is a diagnostic
surface, not a shot of the finished set. Angles are not re-targeted.
Blender args after -- : work/shuffleA testlabel 21 1 24
"""
from pathlib import Path
import os,sys,bpy as b,math
from mathutils import Vector as V, Matrix as M
import numpy as np
root=Path(__file__).resolve().parents[2]
folder,label,i,start,end=sys.argv[sys.argv.index('--')+1:]
i=int(i);start=int(start);end=int(end)
source=root/folder/('S%02d.blend'%i)
output=root/'work/preview/mezzanine'/label
output.mkdir(exist_ok=True,parents=True)
role='Vela' if i==26 else 'Eran'
yaw=math.radians(96.28 if i==26 else -14.8)
q=M.Rotation(yaw,3,'Z')
b.ops.wm.read_factory_settings(use_empty=True)
sc=b.context.scene
sc.render.engine='CYCLES'
sc.render.fps=24
sc.cycles.device='CPU';sc.cycles.samples=11
sc.cycles.use_adaptive_sampling=True
sc.cycles.adaptive_threshold=.041
sc.cycles.use_denoising=True
sc.cycles.denoiser='OPENIMAGEDENOISE'
sc.cycles.max_bounces=4
sc.render.image_settings.file_format='PNG'
sc.render.resolution_x=800;sc.render.resolution_y=384;sc.render.resolution_percentage=100
sc.render.film_transparent=False
sc.render.use_motion_blur=False
sc.view_settings.view_transform='AgX'
sc.view_settings.look='AgX - Medium High Contrast'
w=b.data.worlds.new('Test grey');sc.world=w;w.color=(.086,.132,.193)
with b.data.libraries.load(str(source),link=False) as (L,P):
 P.objects=[x for x in L.objects if x.startswith((role+' • Fitted boot ',role+' • Boot leather ',role+'  •  performance'))]
assert len(P.objects)==5,[x.name for x in P.objects]
link=sc.collection.objects.link
for o in P.objects:link(o)
sc.frame_set(157 if i==20 else 1)
rig=next(o for o in P.objects if o.type=='ARMATURE')
if role=='Eran':mark=V((.463,.039,0.))
else:
 mark=rig.matrix_world@rig.pose.bones['Base'].head;mark.z=0.
def obj(name,data,pos):
 o=b.data.objects.new(name,data);link(o)
 o.location=mark+q@V(pos)
 return o
def aim(ob,point):
 ob.rotation_euler=(mark+q@V(point)-ob.location).to_track_quat('-Z','Y').to_euler()
cam=b.data.cameras.new('The 50 mm line');cam.lens=75.
eye=obj('Gauge',cam,(1.38,-.172,.089));aim(eye,(.025,-.12,.066))
sc.camera=eye
for j,(p,sz,energy,col) in enumerate([((.681,-.456,1.41),.882,49,(1.,.773,.59)),((-.513,.312,.651),.745,58,(.673,.836,1.)),((.352,.382,.426),.431,5,(1.,.645,.252))]):
 l=b.data.lights.new('Bar %02d'%j,'AREA')
 l.energy=energy;l.color=col;l.size=sz
 ob=obj(l.name,l,p);aim(ob,(0,0,.021))
def material(name,col,metal):
 m=b.data.materials.new(name);m.use_nodes=True
 n=m.node_tree.nodes.get('Principled BSDF')
 n.inputs['Base Color'].default_value=(*col,1.)
 n.inputs['Metallic'].default_value=metal;n.inputs['Roughness'].default_value=.35
 return m
def shape(name,planes,mat):
 mesh=b.data.meshes.new(name)
 v=[];f=[]
 for x,y,z,u,t in planes:
  n=len(v);f.append((n,n+1,n+2,n+3))
  v.extend([(x,y,z),(x+u,y,z),(x+u,y+t,z),(x,y+t,z)])
 mesh.from_pydata(v,[],f)
 mesh.materials.append(mat)
 ob=obj(name,mesh,(0,0,0));ob.rotation_euler.z=yaw
 return ob
shape('Test slate',[(-3.,-3.,-.00012,6.,6.)],material('Stone',(.191,.182,.164),.28))
shape('Gold line',[(-3.,.05*i,-.000046,6.,.0014 if i%2 else .0028) for i in range(-25,25)],material('Survey',(.637,.403,.13),.57))
shape('Notch',[(-.836,-.934,.000003,1.612,.017),(-.831,.555,.000003,1.62,.014)],material('Bound',(.073,.048,.043),.272))
print('SCENE',label,role,mark[:],i,[o.name for o in P.objects],flush=True)
for f in range(start,end+1):
 nf=f-10 if i==26 else f-156 if i==20 else f+12
 assert 1<=nf<=36
 sc.frame_set(f)
 sc.render.filepath=str(output/('S%02d_%04d.png'%(26 if i==26 else 21,nf)))
 b.ops.render.render(write_still=True)
print('OK',end-start+1,flush=True)
