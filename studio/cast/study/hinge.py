"""Separate the portrait from the base of the bust, keeping every surface
in the supplied model. Re-register the centre of the globe without moving
it in its socket. Hold the gaze with an editable Blender constraint."""
import bpy as b
import numpy as np
from mathutils import Vector, Quaternion, Matrix
from math import radians
from pathlib import Path
def xyz(stuff):
 r=np.empty((len(stuff),3),'f')
 stuff.foreach_get('co',r.ravel());return r
def apply(m,a):
 t=np.array(m)
 return a@t[:3,:3].T+t[:3,3]
def point(o,base):
 return (apply(o.matrix_basis,xyz(o.data.vertices))-np.array(base))*1000
def ring(arm,pole,o,side,pivot,angles,delta=(0.,0.)):
 # Incoming angles are measured from texel/vertex poles of the iris.
 # Correct this one fixed angle, not the silhouette or the painted iris.
 r=arm.data.bones
 neck=r['Head']
 b0=neck.matrix_local@Matrix.Translation((0.,neck.length,0.))
 trans=Matrix.Translation(pole+.001*Vector(pivot))
 support=b.data.objects.new('Globe   /   '+arm.name.split()[0]+'  '+side,None)
 support.empty_display_type='CIRCLE';support.empty_display_size=.004
 o.users_collection[0].objects.link(support)
 support.parent=arm;support.parent_type='BONE';support.parent_bone=neck.name
 support.matrix_parent_inverse=b0.inverted();support.matrix_basis=trans
 c=support.constraints.new('COPY_ROTATION')
 c.name='Follow gaze   /   spherical joint'
 c.target=arm;c.subtarget='Gaze.'+side
 c.target_space='WORLD';c.owner_space='WORLD'
 z=lambda v:Quaternion((0.,0.,1.),radians(v))
 x=lambda v:Quaternion((1.,0.,0.),radians(v))
 q=z(delta[0])@x(-delta[1])@x(angles[1])@z(-angles[0])
 cal=r[c.subtarget].matrix_local.to_3x3().inverted().to_4x4()@q.to_matrix().to_4x4()@trans.inverted()
 return support,cal
def whole(ball,o):
 ob,cal=ball
 cache=o.matrix_basis.copy()
 o.parent=ob;o.parent_type='OBJECT';o.parent_bone=''
 o.matrix_parent_inverse=cal;o.matrix_basis=cache
def meshhook(o,target,inv,name,ids=None,w=None,sub=''):
 h=o.modifiers.new(name,'HOOK')
 h.object=target
 if sub:h.subtarget=sub
 h.matrix_inverse=inv@o.matrix_basis
 h.falloff_type='NONE'
 if ids is not None:h.vertex_indices_set(list(map(int,ids)))
 if w is not None:
  g=weighted(o,name,w)
  h.vertex_group=g.name
 return h
def weighted(o,name,w):
 g=o.vertex_groups.new(name=name)
 for i in np.flatnonzero(w>0.0000001):
  g.add([int(i)],min(1.,float(w[i])),'REPLACE')
 return g
def drift(o,arm,w):
 return meshhook(o,arm,arm.data.bones['Chest'].matrix_local.inverted(),'Neck   /   to shoulder',w=w,sub='Chest')
def mask(o,weight):
 g=weighted(o,'Collar   /   inside shirt',weight)
 h=o.modifiers.new('Beneath tunic','MASK')
 h.mode='VERTEX_GROUP';h.vertex_group=g.name
 h.threshold=.5;h.use_smooth=True
 return h
def smooth(v,a,z):
 u=np.clip((v-a)/(z-a),0.,1.)
 return u*u*(3.-2.*u)
def key(o,label,offset,track=None):
 if not o.data.shape_keys:o.shape_key_add(name='Basis',from_mix=False)
 before=xyz(o.data.shape_keys.key_blocks[0].data)
 a=o.shape_key_add(name=label,from_mix=False)
 co=before.copy()
 select=np.any(np.abs(offset)>1.e-10,axis=1)
 mat=np.array(o.matrix_basis)[:3,:3]
 co[select]+=(offset[select]*.001)@np.linalg.inv(mat).T
 a.data.foreach_set('co',co.ravel())
 o.data.update()
 if track is None:a.value=1.
 else:curve(a,track)
 return a
def curve(a,track):
 # Blender can initialise a newly added relative key at full weight.
 if len(track)==0:
  a.value=0.
  return
 if min(track)<0.:a.slider_min=-1.5
 if max(track)>1.:a.slider_max=1.5
 for i,t in enumerate(track,1):
  a.value=float(t)
  a.keyframe_insert(data_path='value',frame=i,group='Acting')
def neckline(o,rig,base,fit):
 a=point(o,base)
 x,y,z=a.T
 r=np.hypot(x,y-59.)
 if fit:
  # Non-destructive wardrobe key. No points at or above the jaw move.
  w=smooth(z,-96.,-121.)
  axis=np.c_[x,y-59.]
  rad=39.+4.*smooth(z,-121.,-150.)
  rf=np.minimum(rad/np.maximum(r,.1),1.)
  want=axis*rf[:,None]
  shift=np.c_[want[:,0],want[:,1]+59.+8.*smooth(z,-115.,-152.),z]
  key(o,'Costume   /   base of the bust',(shift-a)*w[:,None])
 drift(o,rig,smooth(z,-87.,-154.)*.86)
 if fit:mask(o,smooth(z,-186.,-158.))
 else:mask(o,np.maximum(smooth(z,-109.,-96.),np.minimum(smooth(z,-183.,-156.),smooth(r,59.,39.))))
def soft(s,native,rig,pole,choice):
 # All distances here are obtained from inkrose's model, in millimetres
 # after initial registration (one Blender unit is one metre).
 for part,side,centre,yaw,el in [(4,'L',(31.921,-.033,-.014),21.748,2.736),(7,'R',(-32.126,-.033,-.013),16.545,4.084)]:
  place=Vector(centre)*(.0006494/.0006425)
  pivot=ring(rig,pole,native[2],side,place,(yaw,el),(0.,-.39))
  for j in [part,part+1,part+2]:whole(pivot,native[j])
 neckline(native[2],rig,pole,'clip' not in choice)

