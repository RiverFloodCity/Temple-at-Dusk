"""Directional first arrivals for the empty temple tracking shot.
In Blender, after qa/route_index.py. Distances in metres, world coords.
96 directions on a Fibonacci sphere plus local L/R, zenith/nadir, front
and rear. A visibility guide for effects design, not an acoustics solver.
"""
import math,sys,os
from pathlib import Path
import numpy as np
import bpy as b
from mathutils import Vector as V
base=Path(__file__).resolve().parents[2]
root=base/'work/trajectory'
root.mkdir(parents=True,exist_ok=True)
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
name=args[0] if args else 'NorthLight.blend'
assert Path(name).name==name and name.endswith('.blend')
b.ops.wm.open_mainfile(filepath=str(base/'delivery/Blender'/name),load_ui=False,use_scripts=False)
s=b.context.scene
for ob in list(s.objects):
 if ob.type=='VOLUME' or ob.name.startswith('Fine air') or ob.hide_render:ob.hide_set(True)
dg=b.context.evaluated_depsgraph_get()
c=np.genfromtxt(base/'delivery/Documentation/Ledger/NorthLight.csv',delimiter=',',skip_header=1)
assert c.shape==(3696,8)
N=96
i=np.arange(N)+.5
zz=1.-i*(2./N);az=math.pi*(3.-math.sqrt(5))*i
r=np.sqrt(1.-zz**2)
dirs=np.vstack([np.column_stack([np.cos(az)*r,np.sin(az)*r,zz]),np.eye(3),-np.eye(3)])
frames=np.r_[np.arange(0,len(c),6),len(c)-1]
limit=132.
labels={None:0}
def wall(p,d):
 start=p;dz=0.
 for i in range(6):
  hit,loc,n,index,ob,M=s.ray_cast(dg,start,d,distance=max(.02,limit-dz))
  if not hit:return limit,0.,0
  dz=(loc-p).length
  if ob.hide_render or ob.type=='VOLUME' or ob.name.startswith(('Fine air','Smoke •','Fog •')):
   start=loc+.04*d
   continue
  return min(limit,dz),abs(n.dot(d)),labels.setdefault(ob.name,len(labels))
 return limit,0.,0
D=np.empty((len(frames),len(dirs),3),'f')
for j,k in enumerate(frames):
 p=V(c[k,3:6]);h=math.radians(c[k,6])
 side=V((math.cos(h),-math.sin(h),0.))
 front=V((math.sin(h),math.cos(h),0.))
 zen=V((0,0,1.))
 for i,(x,y,z) in enumerate(dirs):D[j,i]=wall(p,side*float(x)+front*float(y)+zen*float(z))
 if j%48==0 or j==len(frames)-1:
  print(k+1,round(float(c[k,2]),1),np.round(D[j,-6:,0],2),'open',round(float((D[j,:N,0]>120).mean()),2),flush=True)
assert (D[...,0]>.04).all()
np.savez_compressed(root/'NorthLight.returns.npz',frames=frames+1,distance=D[:,:,0],
 cosines=D[:,:,1],objects=D[:,:,2].astype('i'),names=np.array([x or 'clear' for x in labels]),
 directions=dirs.astype('f'),maximum=limit)
print('DIRECTIONS',len(dirs),'RECEIVERS',len(frames),'GEOMETRY',len(labels)-1,flush=True)
