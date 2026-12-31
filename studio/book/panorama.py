"""Spherical location plates. Render from the actual stage, in RAM, with the
factory startup. The camera is level, with no border, DOF or motion blur.
Yaw is clockwise looking down at the floor, measured from local +Y.
The Procession cameras are linked into the continuous route.
"""
import argparse,os,sys,time,json,shutil
from pathlib import Path
from math import atan2,pi,radians,degrees
ROOT=Path(__file__).resolve().parents[2]
PATH=ROOT/'work/preview/sphere'
TARGET=ROOT/'delivery/Review/Sphere'
# stage / frame / camera or xyz / yaw and initial pitch / rating EV / empty
rooms={
 'lock':('Procession',20,None,None,-7.,.093,True),
 'bay':('Procession',124,(34.243,-181.362,-2.731),169.,8.,.127,True),
 'step':('Procession',1012,None,None,14.,.064,True),
 'gate':('Procession',1362,None,None,20.,.218,True),
 'aisle':('Procession',1845,None,None,13.,.393,True),
 'west':('Procession',2528,None,None,5.,.529,True),
 'record':('Procession',2819,None,None,16.,.241,True),
 'index':('Procession',3110,None,None,16.,.17,True),
 'lesson':('S10',31,(4.335,-7.028,1.658),-21.,3.,-.083,False),
 'tree':('S13',51,(17.863,-5.214,1.613),35.,19.,-.041,False),
 'cell':('S14',39,(.655,-2.081,.876),-16.,5.,.710,False),
 'tower':('S16',84,(.0,-2.887,1.619),0.,-3.,-.043,False),
 'blue':('S19',54,(-2.334,-4.442,1.621),12.,.0,.044,False)
}
def capture(q,fid):
 import bpy as b
 from mathutils import Vector
 name,fr,where,yaw,pitch,ev,vacant=rooms[fid]
 d=PATH/q.tag
 d.mkdir(parents=True,exist_ok=True)
 dest=d/(fid+'.exr')
 if dest.is_file() and not q.force:return
 assert shutil.disk_usage(d).free>(45<<30)
 start=time.monotonic()
 lib=ROOT/'delivery/Blender'/(name+'.blend')
 b.ops.wm.open_mainfile(filepath=str(lib),load_ui=False,use_scripts=False)
 s=b.context.scene
 s.frame_set(fr)
 if vacant:
  for co in b.data.collections:
   if co.name.startswith('Cast   /   '):co.hide_render=True
 cam=s.camera
 if where is None:where=tuple(cam.matrix_world.translation)
 if yaw is None:
  target=cam.matrix_world.to_3x3()@Vector((.0,.0,-1.))
  yaw=degrees(atan2(target.x,target.y))
 lens=b.data.cameras.new('Sphere • '+fid)
 lens.type='PANO';lens.panorama_type='EQUIRECTANGULAR'
 lens.clip_start=.018;lens.clip_end=100000.
 lens.dof.use_dof=False
 lens.longitude_min=-pi;lens.longitude_max=pi;lens.latitude_min=-pi*.5;lens.latitude_max=pi*.5
 c=b.data.objects.new('Sphere • '+fid,lens)
 s.collection.objects.link(c)
 c.location=where;c.rotation_euler=(pi*.5,0.,-radians(yaw))
 s.camera=c
 r=s.render
 r.use_motion_blur=False;r.use_border=False;r.resolution_percentage=100
 r.resolution_x=q.width;r.resolution_y=q.width//2
 r.image_settings.file_format='OPEN_EXR';r.image_settings.color_mode='RGB'
 r.image_settings.color_depth='16';r.image_settings.exr_codec='PIZ'
 s.cycles.device='CPU';s.cycles.denoising_use_gpu=False
 s.cycles.samples=q.samples;s.cycles.use_denoising=True;s.cycles.use_adaptive_sampling=q.samples>14
 if q.samples>14:s.cycles.adaptive_threshold=.021
 part=dest.with_name('.temporary_'+dest.name)
 r.filepath=str(part)
 meta=dict(name=name,frame=fr,x=where,yaw=yaw,pitch=pitch,ev=ev,width=q.width,samples=q.samples,vacant=vacant,camera=c.name)
 print('OBSERVE',fid,meta,flush=True)
 b.ops.render.render(write_still=True)
 part.replace(dest)
 meta.update(seconds=round(time.monotonic()-start,2))
 dest.with_suffix('.json').write_text(json.dumps(meta,indent=1))
 print('PLATE',fid,meta['seconds'],flush=True)
if __name__=='__main__':
 q=argparse.ArgumentParser()
 q.add_argument('keys')
 q.add_argument('--tag',default='east')
 q.add_argument('--width',type=int,default=1384)
 q.add_argument('--samples',type=int,default=8)
 q.add_argument('--force',action='store_true')
 a=q.parse_args(sys.argv[sys.argv.index('--')+1:])
 assert a.tag.isalnum() and a.width%8==0
 for key in rooms if a.keys=='all' else a.keys.split(','):
  capture(a,key)
 sys.stdout.flush();sys.stderr.flush();os._exit(0)
