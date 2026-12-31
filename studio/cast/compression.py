"""Relax inner creases of a closed grip in a rigid handle's coordinate frame.
The pad lies against the handle. Preserve silhouette vertices and nails when
redistributing the short loops between phalanges.
"""
import numpy as np
from mathutils.bvhtree import BVHTree

def creases(points,tri):
 tree=BVHTree.FromPolygons(points,tri,all_triangles=True)
 return [(i,j) for i,j in tree.overlap(tree) if i<j and not set(tri[i]).intersection(tri[j])]

def relieve(points,tri,edges,floor,tries=28,verbose=False,strength=.621):
 p=points.astype('d').copy()
 un=np.r_[edges[:,0],edges[:,1]];other=np.r_[edges[:,1],edges[:,0]]
 den=np.maximum(1.,np.bincount(un,minlength=len(p)))
 def diffusion(u):
  return np.bincount(un,weights=u[other],minlength=len(p))/den
 def width(x):return np.linalg.norm(x[:,:2],axis=1)
 # Preserve the interior grip diameter and avoid expanding the palm
 # on the far side of the handle.
 margin=np.minimum(width(p),floor)
 for i in range(tries):
  bad=creases(p,tri)
  if verbose:
   print('ITER',i,len(bad),'peak',round(float(np.max(np.linalg.norm(p-points,axis=1))),3),flush=True)
  if not bad:break
  hot=np.zeros(len(p));hot[tri[np.asarray(bad,dtype=int)]]=1.
  hot=np.maximum(hot,np.minimum(1.,diffusion(hot)*1.87))
  hot=np.maximum(hot,diffusion(hot)*.913)
  hot=np.maximum(hot,diffusion(hot)*.641)
  for k in range(2):
   delta=np.stack([diffusion(y) for y in p.T],axis=1)-p
   p+=delta*(strength*hot[:,None])
   r=width(p)
   p[:,:2]*=np.maximum(1.,margin/np.maximum(.011,r))[:,None]
 return p


def imprint(rig,hand,grip,scale,debug=False):
 import bpy as b
 from mathutils import Vector, Quaternion
 blend=next(m for m in hand.modifiers if m.type=='SUBSURF')
 flag=blend.show_viewport;blend.show_viewport=False
 b.context.view_layer.update()
 dag=b.context.evaluated_depsgraph_get()
 ob=hand.evaluated_get(dag)
 me=ob.data
 trans=grip.matrix_world.inverted()@ob.matrix_world
 inv=trans.inverted().to_3x3()
 p=np.asarray([trans@v.co for v in me.vertices],dtype='d')*(1000./scale)
 faces=np.array([t.vertices[:] for t in me.loop_triangles])
 edges=np.array([e.vertices[:] for e in me.edges])
 # Keep the four-sided pattern unbiased at the short crease on the
 # first knuckle. The lower bound is in millimetres on the wrapped hilt.
 z=relieve(p,faces,edges,17.31,verbose=debug)
 before=len(creases(p,faces));after=len(creases(z,faces))
 poses={g.index:(rig.pose.bones[g.name].matrix@rig.data.bones[g.name].matrix_local.inverted()).to_quaternion().normalized() for g in hand.vertex_groups}
 ds=z-p
 peak=float(np.linalg.norm(ds,axis=1).max())
 blend.show_viewport=flag
 key=hand.shape_key_add(name='Grip • folded creases',from_mix=False)
 for i in np.flatnonzero(np.linalg.norm(ds,axis=1)>.0001):
  w=hand.data.vertices[int(i)]
  q0=poses[max(w.groups,key=lambda g:g.weight).group]
  accum=np.zeros(4)
  for g in w.groups:
   q=poses[g.group]
   accum+=np.array(q)*(g.weight if q.dot(q0)>0. else -g.weight)
  q=Quaternion(accum).normalized()
  key.data[int(i)].co+=q.inverted()@(inv@Vector(ds[i]))*(scale*.001)
 key.value=1.
 print('CREASE',hand.name,'initial',before,'target',after,'mm',round(scale*peak,3),flush=True)

