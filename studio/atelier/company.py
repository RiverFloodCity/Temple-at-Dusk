"""Rig for bodies that do not share the human joint layout. All mesh data
are in local metres. Angles are in the parent rest frame of the joint."""
from types import SimpleNamespace
from cast.rig import *
from atelier.register import announce,RISE,TITLES
from lib.finish import *
class Player(Actor):
 def __init__(self,j,name,co=None,p=(0,0,0),yaw=0,form='stand',lod=0,suit='traveller',**style):
  self.edition,self.name,self.p,self.yaw,self.suit=j,name,V(p),yaw,suit
  self.H=RISE[j];self.form=form;self.lod=lod;self.style=style
  self.co=collection('Cast   /   '+name,co)
  self.root=obj(name+' / blocking',None,self.co,p=p,r=rad(yaw))
  self.root['Role']=name;self.root['Wardrobe']=suit
  self.parents={};self.bones={};self.j={};self.expressions=[];self.previous={};self.axes={}
  self.part=SimpleNamespace(name=name,H=self.H,dye='baa890')
  self.rng=random.Random(227+j)
 def define(self,n,head,tail,parent=None):
  assert n not in self.axes and (not parent or parent in self.axes),(n,parent)
  self.axes[n]=(V(head),V(tail),parent)
  self.parents[n]=parent
  self.j[n+'____head']=V(head);self.j[n+'____tail']=V(tail)
 def assemble(self):
  d=db.armatures.new(self.name+'  •  rig')
  o=obj(self.name+'  •  performance',d,self.co,self.root);self.armature=o
  o.display_type='WIRE';d.display_type='STICK'
  b.context.view_layer.objects.active=o;o.select_set(True);b.ops.object.mode_set(mode='EDIT')
  for n,(p,q,parent) in self.axes.items():
   bone=d.edit_bones.new(n);bone.head=p;bone.tail=q
   if parent:bone.parent=d.edit_bones[parent]
  b.ops.object.mode_set(mode='OBJECT');o.select_set(False)
  for bone in d.bones:
   self.bones[bone.name]=bone.matrix_local.copy()
   o.pose.bones[bone.name].rotation_mode='QUATERNION'
  assert len(self.bones)==len(self.parents)
  announce(self)
 def solve(self,angles=None,travel=None,world=None):
  D={}
  angles=angles or {};travel=travel or {};world=world or {}
  for n,(p,q,parent) in self.axes.items():
   A=D[parent] if parent else M.Identity(4)
   r=angles.get(n,(0,0,0));v=V(travel.get(n,(0,0,0)))
   if isinstance(r,(tuple,list,V)):r=euler(r)
   D[n]=world[n] if n in world else A@about(p,p+v,r)
  return D
 def cue(self,f,angles,travel=None,expr=None,world=None):
  return self.pose(f,angles=angles,travel=travel,express=expr,world=world)
 def surface(self,name,vs,fs,ma,bone=None,uvs=None,weights=None,subd=0,**kw):
  ob=self.mesh(name,np.array(vs).tolist(),np.array(fs).tolist(),ma,bone,weights,subd=subd,uvs=uvs,**kw)
  attr(ob,'cut','FLOAT_VECTOR','POINT',vs)
  return ob
 def formkey(self,o,name,x):
  if not o.data.shape_keys:o.shape_key_add(name='At rest',from_mix=False)
  g=o.shape_key_add(name=name,from_mix=False)
  g.data.foreach_set('co',np.asarray(x,'f').ravel())
  self.add_expr(g,name)
  return g
def annotated(a,src):
 import json
 note=json.loads(str(src))
 for k in ['author','license','origin','sha256','path']:
  a.co['Source '+k]=note[k]
 a.co['Adaptation']='Tower Light / local non-commercial study'

