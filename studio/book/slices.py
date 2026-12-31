"""Measured section lines through evaluated meshes, including collection instances.
No scripts from user models are enabled. Run inside Blender at the repository root.
"""
from pathlib import Path
import sys,os
import bpy as b
import numpy as np
R=Path(__file__).resolve().parents[2]
O=R/'work/audit/sections';O.mkdir(parents=True,exist_ok=True)
# Horizontal axis, plane location, drawing limits (metres), section identifiers.
sources={
 'WestPassage':[(1,.106,-37,117,-6.5,32,'door'),(1,10.49,0,117,-6.5,32,'column'),(0,88.47,1,135,-1.14,17,'library'),(0,92.997,1,135,-1.14,17,'wall')],
 'S13':[(0,.663,-13,42,-2.3,17,'tree'),(0,2.274,-13,42,-2.3,17,'garden')],
 'S16':[(1,.29,-10.18,9.7,-1.3,10.9,'lantern'),(1,1.189,-10.18,9.7,-1.3,10.9,'chair')],
 'S24':[(1,.026,-15.59,12,-.49,15.93,'liner'),(1,2.28,-15.59,12,-.49,15.93,'rib')],
}
def section(key):
 b.ops.wm.open_mainfile(filepath=str(R/'delivery/Blender'/(key+'.blend')),load_ui=False,use_scripts=False)
 scene=b.context.scene
 scene.frame_set(1 if key!='S16' else 48)
 dg=b.context.evaluated_depsgraph_get()
 import mathutils as mu
 local=mu.Matrix.Identity(4)
 if key=='S24':local=scene.objects['Hearth • unit 71'].matrix_world.inverted()
 pieces={k[-1]:[] for k in sources[key]}
 for it in dg.object_instances:
  obj=it.object
  if obj.type!='MESH' or obj.hide_render or not it.show_self:continue
  if obj.name.startswith(('Fine air','Cloud','Air •','Air space','Air /','Soft mist')):continue
  T=np.array(local@it.matrix_world)
  box=np.array(obj.bound_box)@T[:3,:3].T + T[:3,3]
  lo,hi=box.min(0),box.max(0)
  v=None
  for axis,plane,x0,x1,z0,z1,k in sources[key]:
   cross=1-axis
   if lo[2]>z1 or hi[2]<z0 or lo[axis]>x1 or hi[axis]<x0 or hi[cross]<plane or lo[cross]>plane:continue
   if v is None:
    mesh=obj.data
    a=np.empty((len(mesh.vertices),3),'f');mesh.vertices.foreach_get('co',a.ravel())
    v=a@T[:3,:3].T+T[:3,3]
    fs=np.empty((len(mesh.loop_triangles),3),'i');mesh.loop_triangles.foreach_get('vertices',fs.ravel())
   d=v[:,cross]-plane
   signs=(d>=0)[fs]
   triangles=fs[signs.any(1)&~signs.all(1)]
   if not len(triangles):continue
   twin=np.roll(triangles,1,axis=1)
   hit=(d[triangles]>=0)!=(d[twin]>=0)
   x,y=triangles[hit],twin[hit]
   cuts=v[x]+(v[y]-v[x])*(d[x]/(d[x]-d[y]))[:,None]
   s=cuts[:,[axis,2]].reshape(-1,2,2)
   # Ignore the background and geometry on floors outside the section.
   mid=s.mean(1)
   s=s[(mid[:,0]>=x0)&(mid[:,0]<x1)&(mid[:,1]>=z0)&(mid[:,1]<=z1)]
   if len(s):pieces[k].append(s)
 for k,q in pieces.items():
  z=np.vstack(q);z=z[np.linalg.norm(z[:,1]-z[:,0],axis=1)>.001]
  np.savez_compressed(O/(k+'.npz'),lines=z.astype('f'))
  print('SURVEY',k,len(z),z.reshape(-1,2).min(0).round(3),z.reshape(-1,2).max(0).round(3),flush=True)
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 for item in (args or sources):section(item)
 sys.stdout.flush();os._exit(0)

