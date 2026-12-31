"""Read a camera and its action without the set, measure the optical path
and its speed on a subframe grid. Columns are dimensioned for Blender units.
"""
from pathlib import Path
import sys, bpy as b, numpy as np
from mathutils import Euler
opt=sys.argv[sys.argv.index('--')+1:]
stage=Path(opt[0] if opt else 'delivery/Blender/Procession.blend')
out=Path(opt[1] if len(opt)>1 else 'work/audit/rail.npz')
name=opt[2] if len(opt)>2 else 'Walk • from the steps into the archive'
with b.data.libraries.load(str(stage.resolve()),link=False) as (src,dest):
 assert name in src.objects,src.objects[:5]
 dest.objects=[name]
c,=dest.objects
def get(o):
 ad=o.animation_data
 if not ad or not ad.action:return {}
 curves=ad.action.layers[0].strips[0].channelbag(ad.action_slot).fcurves
 return {(fc.data_path,fc.array_index):fc for fc in curves}
keys=get(c);optics=get(c.data)
n=int(max(k.range().y for k in keys.values()))
grid=np.arange(1,n+.124,.25)
def series(a,tag,d=1):
 return np.array([[a[tag,i].evaluate(t) for i in range(d)] for t in grid])
p=series(keys,'location',3);r=series(keys,'rotation_euler',3);lens=series(optics,'lens')[:,0] if ('lens',0) in optics else np.full(len(grid),c.data.lens)
m=np.array([np.array(Euler(v,c.rotation_mode).to_matrix()) for v in r])
out.parent.mkdir(parents=True,exist_ok=True)
print(stage,grid[0],grid[-1],c.rotation_mode,c.data.sensor_width,c.data.dof.use_dof)
steps=np.diff(p,axis=0);# The Frobenius length of the rotation difference is sqrt(8) sin(theta/2).
# Avoid the large error of acos(trace) when reading a slow pan in float32.
rot=np.linalg.norm(np.diff(m,axis=0),axis=(1,2))
omega=2*np.arcsin(np.clip(rot/np.sqrt(8),0.,1.))*96.*180/np.pi
speed=np.linalg.norm(steps,axis=-1)*96.
length=np.r_[0,np.cumsum(speed)/96.]
print('distance',round(length[-1],4),'peak m/s',round(speed.max(),4),'peak °/s',round(omega.max(),4))
np.savez(out,f=grid,x=p,rot=r,mat=m,mm=lens,l=length)
for i in range(0,n-1,120):
 a=speed[i*4:(i+120)*4];w=omega[i*4:(i+120)*4]
 print(f'F{i+1:04} {length[4*i]:6.1f}m {a.min():4.2f}–{a.mean():4.2f}–{a.max():4.2f} m/s. {w.max():4.1f}°/s {lens[4*i]:4.1f}mm')
