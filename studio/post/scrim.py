"""Projection of the boy and the archivist through the physical lens at shutter centre."""
from pathlib import Path
import os,sys,ctypes as ct,subprocess
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from lib.craft import *
def run():
 lib=ROOT/'work/cache/scrim.so'
 lib.parent.mkdir(exist_ok=True,parents=True)
 subprocess.run([os.getenv('CXX','g++'),'-std=c++17','-O3','-shared','-fPIC',str(HERE/'scrim.cc'),'-o',str(lib)],check=True)
 P=ct.c_void_p;I=ct.c_int
 hold=ct.CDLL(str(lib)).hold
 hold.argtypes=[P,I,I,P,P,I];hold.restype=None
 b.ops.wm.open_mainfile(filepath=str(ROOT/'delivery/Blender/S07.blend'),load_ui=False,use_scripts=False)
 s=sc();c=s.camera
 cast=[]
 for o in s.objects:
  if o.type=='MESH' and not o.hide_render and o.name.startswith(('Nalo • ','Maela • ')):
   if any(k in o.name for k in ['Fitted boot','Boot leather','Trouser','Wrap over hip']):continue
   for m in o.modifiers:
    if m.type=='SUBSURF':m.levels=min(1,m.render_levels)
   cast.append((o,int(o.name.startswith('Maela'))))
  elif o.type not in ('EMPTY','ARMATURE','CAMERA'):o.hide_viewport=True
 x0,y0,w,h=2160,1300,416,480
 masks=[]
 for f in range(1,s.frame_end+1):
  s.frame_set(f);dg=b.context.evaluated_depsgraph_get()
  tr=c.matrix_world.inverted()
  F=c.data.lens*3840./c.data.sensor_width
  cx=1920.-3840*c.data.shift_x-x0;cy=1080.+3840*c.data.shift_y-y0
  planes=np.zeros((2,h,w),'uint8')
  for src,j in cast:
   o=src.evaluated_get(dg);data=o.data;matrix=tr@o.matrix_world
   v=np.empty((len(data.vertices),3),np.float32);data.vertices.foreach_get('co',v.ravel())
   v=v@np.array(matrix.to_3x3(),np.float32).T+np.array(matrix.translation,np.float32)
   xy=np.ascontiguousarray(v[:,:2]*np.array([-F,F],'f')/v[:,2:]+np.array([cx,cy],'f'))
   if xy[:,0].max()<0 or xy[:,0].min()>w or xy[:,1].max()<0 or xy[:,1].min()>h:continue
   idx=np.empty((len(data.loop_triangles),3),'i');data.loop_triangles.foreach_get('vertices',idx.ravel())
   hold(planes[j].ctypes.data,w,h,xy.ctypes.data,idx.ctypes.data,len(idx))
  if f%10==1: print('mask',f,planes.sum(axis=(1,2)),flush=True)
  masks.append(np.packbits(planes,axis=-1))
 np.savez_compressed(HERE/'lamp.npz',offset=np.array([x0,y0]),masks=np.stack(masks))
 print('Done',len(masks))
if __name__=='__main__':
 run()
 sys.stdout.flush();os._exit(0)

