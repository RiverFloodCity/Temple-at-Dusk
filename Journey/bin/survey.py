import bpy as b, sys,os,json,math,collections
from pathlib import Path
from mathutils import Vector
D=b.data
def rnd(a):
 return [round(x,4) for x in a]
for k in sys.argv[sys.argv.index('--')+1:]:
 b.ops.wm.open_mainfile(filepath=str(Path('../delivery/Blender',k+'.blend').resolve()),load_ui=False,use_scripts=False)
 s=b.context.scene
 s.frame_set(int(s.frame_end*.54))
 views={}
 for x in s.objects:
  if x.type=='CAMERA':
   p=x.matrix_world.translation
   dist=x.data.dof.focus_distance
   if dist<1:dist=10
   views[x.name]=[rnd(p),rnd(p+x.matrix_world.to_quaternion()@Vector((0,0,-dist))),round(x.data.lens,2),round(x.data.shift_y,3)]
 c={x.name:[len(x.all_objects),x.hide_render] for x in s.collection.children}
 stat=dict(cam=s.camera.name,views=views,col=c,lights=[x.name for x in s.objects if x.type=='LIGHT'],end=s.frame_end,ev=s.view_settings.exposure,view=s.view_settings.view_transform,variant=s.get('Variant',''),size=len(s.objects))
 (Path('plans')/(k+'.json')).write_text(json.dumps(stat,indent=1,ensure_ascii=False))
 print(k,stat['size'],len(views),views[stat['cam']],stat['ev'],flush=True)
sys.stdout.flush()
os._exit(0)
