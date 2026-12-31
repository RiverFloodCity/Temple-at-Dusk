"""A closer look at the east cornice on the tree-court well.
Settle the dry leaves on the drain, stonework and the leaves underneath.
Evaluate the two drifts in order. A sheet may flex at an edge while
the shape of its midrib resists sharper changes of elevation.
"""
from sets.ochre import Pavement
from lib.craft import Batch,rounded
import bmesh
from mathutils.bvhtree import BVHTree
import numpy as np

class Grounding:
 def __init__(self,collection):
  self.floor=Pavement(collection)
  self.tiles={}
  self.lowered=[]
  self.lifted=[]
 def cells(self,blade):
  p,q=(np.floor(x[:2]*4).astype(int) for x in (blade.min(axis=0),blade.max(axis=0)))
  return [(x,y) for x in range(p[0],q[0]+1) for y in range(p[1],q[1]+1)]
 def limits(self,blade,tiles):
  down=(0.,0.,-1.)
  pts=blade[:,:2]
  rows=np.asarray([self.floor.z(x,y) for x,y in pts])
  neighbors=sorted({j for square in tiles for j in self.tiles.get(square,[])},key=id)
  for x0,y0,x1,y1,tree in neighbors:
   keep=np.flatnonzero((pts[:,0]>=x0)&(pts[:,0]<=x1)&(pts[:,1]>=y0)&(pts[:,1]<=y1))
   for j in keep:
    hit=tree.ray_cast((pts[j,0],pts[j,1],1.),down,1.2)[0]
    if hit is not None:rows[j]=max(rows[j],hit.z)
  return rows
 def place(self,blades,z0,indices,faces,rows,cols):
  x,y,z=blades[:,4].T
  local=indices[(x[indices]>25.06)&(x[indices]<29.58)&(y[indices]>-5.423)&(y[indices]<2.051)]
  leaves=local[np.argsort(z0[local],kind='stable')]
  grid=np.asarray(faces).tolist()
  for j in leaves:
   blade=blades[j]
   cells=self.cells(blade)
   limit=self.limits(blade,cells)
   u=blade[:,2]
   # A leaf against the side-wall rests at the foot of the riser. A ray
   # which also crosses the projecting lip of the planter is ambiguous.
   if limit.max()>.14 and np.ptp(limit)>.143:continue
   need=limit+.00025-u
   shift=need.max()
   # Flex near the corners. The peak of a quadratic field is an actual contact.
   length=np.linalg.norm(blade[-5]-blade[4])
   width=np.linalg.norm(blade[rows//2*cols]-blade[(rows//2+1)*cols-1])
   sx=np.arange(rows)*length/(rows-1);sy=np.arange(cols)*width/(cols-1)
   # Across a step the projecting end droops with its own weight.
   crease=np.clip((np.ptp(limit)-.013)/.041,.0,1.)
   warp=(sx[:,None]-sx[None,:])**2*(3.15+crease*6.96)
   roll=(sy[:,None]-sy[None,:])**2*(5.14+crease*12.14)
   A=need.reshape(rows,cols)
   along=np.max(A[None,:,:]-warp[:,:,None],axis=1)
   surf=np.max(along[:,None,:]-roll[None,:,:],axis=2)
   # Soften the creases where two loaded zones meet.
   diff=np.maximum(surf,shift-.038-crease*.064)
   for _ in range(3):
    d=np.pad(diff,1,mode='edge')
    diff=np.maximum(surf,.39*diff+.1525*(d[1:-1,2:]+d[1:-1,:-2]+d[2:,1:-1]+d[:-2,1:-1]))
   diff-=np.min(diff-A)
   u+=diff.ravel()
   assert -.0000001<np.min(u-limit-.00025)<.0000001
   z0[j]=np.min(u)
   tree=BVHTree.FromPolygons(blade.tolist(),grid)
   item=(*blade[:,:2].min(axis=0),*blade[:,:2].max(axis=0),tree)
   for square in cells:self.tiles.setdefault(square,[]).append(item)
   (self.lifted if shift>0 else self.lowered).append(shift)
  arr=np.asarray(self.lifted+self.lowered)
  print('CONTACT',len(arr),'lift',len(self.lifted),'lower',len(self.lowered),'range',np.round(np.percentile(arr,[0,15,50,85,100])*1000.,3).tolist(),flush=True)


def edgework(s):
 o=next(x for x in s.objects if x.name.startswith('Well • drift and storm drains'))
 co=o.users_collection[0]
 m=o.data
 n=13
 mat=m.materials
 a=np.asarray([v.co[:] for v in m.vertices[:80*n]]).reshape(n,4,20,3)
 centre=np.array([23.949,.821])
 for i,ring in enumerate(a):
  r=float(np.max(ring[0,:,0])-centre[0]);inner=float(np.max(ring[2,:,0])-centre[0])
  z=float(ring[0,0,2]);depth=float(ring[1,0,2]-z)
  assert .009<=depth and r>inner+.012 and 2.7<inner<3.7,(i,depth,r,inner)
  assert np.max(np.ptp(ring[:,:,2],axis=1))<.000005
  ix=m.polygons[i*80].material_index
  assert all(p.material_index==ix for p in m.polygons[i*80:i*80+80])
  band=mat[ix]
  g=Batch('Millwork  /  %02d'%(i+1),co,o.parent,bv=min(.00375,depth*.155),seg=5)
  with g.xf((23.949,.821,0)):
   g.surround(rounded(2*r,2*r,.176,32),rounded(2*inner,2*inner,max(.02,.176-.4*(r-inner)),32),z,depth,band,'XY',sm=True)
  q=g.finish();q.matrix_world=o.matrix_world.copy()
  print('EDGEWORK',i,band.name,round(depth,4),flush=True)
 bm=bmesh.new();bm.from_mesh(m);bm.verts.ensure_lookup_table()
 bmesh.ops.delete(bm,geom=[bm.verts[j] for j in range(n*80)],context='VERTS')
 bm.to_mesh(m);bm.free();m.update()
