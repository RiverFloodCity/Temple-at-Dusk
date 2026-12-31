"""A viewfinder crop for watching fly-bys at real cadence. Uses the principal
camera and its motion blur, without reorienting it or affecting the flight.
For blocking only. The finished film uses the entire 3840 by 2160 gate.
"""
import bpy
import sys,shutil,time,json,math,argparse
from pathlib import Path
from bpy_extras.object_utils import world_to_camera_view
p=argparse.ArgumentParser(description=__doc__)
p.add_argument('source',type=Path)
p.add_argument('out',type=Path)
p.add_argument('first',type=int);p.add_argument('last',type=int)
p.add_argument('--step',type=int,default=1)
p.add_argument('--samples',type=int,default=10)
p.add_argument('--target')
p.add_argument('--measure',action='store_true')
p.add_argument('--crop',nargs=2,type=int,default=[368,252])
a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
tag=a.source.stem
root=a.out.resolve()
root.mkdir(exist_ok=True,parents=True)
bpy.ops.wm.open_mainfile(filepath=str(a.source.resolve()),load_ui=False,use_scripts=False)
s=bpy.context.scene
name=a.target or {'S01':'First messenger','S02':'Outbound','S22':'The last courier'}[tag]
craft=s.objects[name]
r=s.render
W,H=3840,2160;w,h=a.crop
r.resolution_x=W;r.resolution_y=H;r.resolution_percentage=100
r.use_border=True;r.use_crop_to_border=True
r.use_persistent_data=True
s.cycles.device='CPU';s.cycles.denoising_use_gpu=False
s.cycles.samples=a.samples
s.cycles.use_adaptive_sampling=False;s.cycles.use_denoising=True
r.image_settings.file_format='OPEN_EXR'
r.image_settings.color_mode='RGB';r.image_settings.color_depth='16';r.image_settings.exr_codec='PIZ'
shots=[]
for f in range(a.first,a.last+1,a.step):
 t=time.monotonic()
 if shutil.disk_usage(root).free < (45<<30):raise OSError('Not enough free disk space for this study')
 s.frame_set(f)
 u=world_to_camera_view(s,s.camera,craft.matrix_world.translation)
 cx,cy=(u.x*W,(1.-u.y)*H)
 bx=min(max(0,round(cx-w*.5)),W-w);by=min(max(0,round(cy-h*.5)),H-h)
 shots.append(dict(frame=f,x=bx,y=by,w=w,h=h,center=[cx,cy]))
 if a.measure:continue
 r.border_min_x=(bx+.012)/W;r.border_max_x=(bx+w+.012)/W if bx+w<W else 1.
 r.border_min_y=(H-by-h+.012)/H;r.border_max_y=(H-by+.012)/H if by else 1.
 dst=root/f'{tag}_{f:04d}.exr'
 if dst.is_file() and dst.stat().st_size>5000:continue
 temp=dst.with_name('.tmp_'+dst.name)
 r.filepath=str(temp)
 bpy.ops.render.render(write_still=True)
 temp.replace(dst)
 print('WING',tag,f,bx,by,round(cx,1),round(cy,1),round(time.monotonic()-t,2),flush=True)
(root/'plane.json').write_text(json.dumps(shots,indent=1))
print(len(shots),shots[0],shots[-1],flush=True)
