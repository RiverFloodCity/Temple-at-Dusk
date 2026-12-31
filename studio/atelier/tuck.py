"""Kel Dor robe. Close the floating ends of the lap braid at the waist.
All geometry here is in the neutral coordinates of the seated costume."""
from lib.craft import *
from cast.rig import bind

def sstep(t):
 t=np.clip(t,0.,1.)
 return t*t*(3.-2.*t)
def smoothstep(lo,hi,x):
 return sstep((x-lo)/(hi-lo))
def local(o):
 buf=np.empty((len(o.data.vertices),3),'f')
 o.data.vertices.foreach_get('co',buf.ravel())
 return buf
def imprint(o,buf):
 assert o.data.users==1 and not o.data.shape_keys
 arr=buf.astype('f').ravel()
 o.data.vertices.foreach_set('co',arr)
 if (cut:=o.data.attributes.get('cut')):cut.data.foreach_set('vector',arr)
 o.data.update()

def taper(o):
 p=local(o)
 x,y,z=p.T
 cy=-.052
 r=np.hypot(x/.224,(y-cy)/.162)
 if 'Robes' in o.name:
  # Compress the wool as the gathers go under the girdle.
  k=smoothstep(1.067,1.118,z)*smoothstep(1.251,1.191,z)
  target=.955+.041*np.tanh(2.18*(r-.974))
  fade=.991*k
 else:
  # Draw the loose warp in behind the wound band instead of clipping
  # the visible upper edge with an abrupt horizontal row of vertices.
  rows=84
  assert len(p)%rows==0
  v=np.repeat(np.linspace(0,1,rows),len(p)//rows)
  target=.872+.034*np.tanh(2.71*(r-.965))
  fade=np.minimum(smoothstep(1.071,1.121,z),smoothstep(.112,.033,v))
  fade*=smoothstep(.402,.236,-y)
 factor=1.+(target/np.maximum(.31,r)-1.)*fade
 x*=1.-.078*smoothstep(1.020,1.108,z)*smoothstep(1.317,1.215,z)
 x*=factor;y[:]=cy+(y-cy)*factor
 imprint(o,p)

def weave():
 upper=db.objects['Thenn • Robes • draped']
 rig=db.objects['Thenn  •  performance']
 name='Thenn • Bindings • '
 parent=upper.parent;group=upper.users_collection[0]
 assert not any(o.name.startswith(name) for o in group.objects)
 under,warm,clay=list(upper.data.materials)
 robes=[k for k in group.objects if k.name.startswith(('Thenn • Fall • bands','Thenn • Fall • crossover','Thenn • Fall • gathered lap'))]
 assert len(robes)==5 and len(upper.data.vertices)==23958
 for mantle in group.objects:
  if mantle.name.startswith('Thenn • Robes • bishop sleeve'):brush(mantle)
 for o in [upper,*robes]:taper(o)
 R,D=.2048,.164
 C=-.052
 def at(t,v,x=0,layer=0):
  # At the rear the band rises away from the cushion. Two small diagonal
  # creases describe the wrap around the torso.
  a=sin(t);d=cos(t)
  w=1.1614+.0037*sin(t+.25)-.0043*cos(2.*t-.36)+.0022*sin(4*t+.88)
  bend=.00431*sin(3*t+.71)*v+.0015*sin(7.*t+.21)*v*v
  z=w+.0511*v+bend
  z-=.0041*cos(3*t+.226)-.00078*v
  wave=(.0031*sin(6.373*v+1.7*a+2.11)+.0018*sin(9.634*v-1.18*d+4.22*a)+.0018*cos(15.947*v+2.*t))
  roll=.0048*math.exp(-((abs(v)-.9)/.094)**2)
  drift=.0027*cos(5*t+.799*v)+.00253*sin(8*t+v)
  depth=x+drift+.0011*sin(3.*t-1.)+(.57*wave+roll if layer==0 else .001*sin(t+v))
  if layer==0:
   # Roll the facing at both ends into the pile.
   depth-= (.0191-.0043*sin(5*t+.417))*smoothstep(.848,1.,abs(v))
  return ((R+depth)*a,C-(D+depth)*d,z)
 def seal(o):
  # Weights match the bottom of the robe at the plane where it turns inwards.
  vs=local(o)
  blend=np.interp(vs[:,2],[1.114,1.131,1.148,1.168,1.190,1.216,1.244],[0,.185,.238,.307,.389,.488,.596])
  weights=[{'Base':1.-h,'Chest':h} for h in blend]
  attr(o,'cut','FLOAT_VECTOR','POINT',vs);bind(o,rig,weights=weights)
 def ring(n,mat,fn,cuts,edge):
  g=Batch(name+n,group,parent)
  steps=224
  rows=[]
  for v in cuts:
   rows.append([fn(j*tau/steps,v) for j in range(steps)])
  g.rows(rows,mat,sm=True)
  ob=g.finish(subd=1);seal(ob)
  m=ob.modifiers.new('Selvage','SOLIDIFY');m.thickness=edge;m.offset=-.75
  return ob
 seq=np.r_[-1.,-.985,np.linspace(-.957,.961,29),.983,1.]
 sel=[warm]*(len(seq)-1)
 for i in (2,len(sel)-3):sel[i]=clay
 ring('Bunched wool',sel,lambda t,v:at(t,v),seq,.00372)
 # Turned diagonal overflap, tapering to the two anchoring stitches.
 def tie(t,v):
  u=.17*sin(t+.917)-.139*sin(t*2.0+.602)
  return at(t,u+v*.45,.0094+.0015*sin(v*8.-t)+.0014*cos(t*4.+v),1)
 seq=np.r_[-1.,-.965,np.linspace(-.902,.902,17),.962,1.]
 mats=[under]*(len(seq)-1)
 for i in (1,len(mats)-2):mats[i]=warm
 ring('Return fold',mats,tie,seq,.0031)


def brush(ob):
 # Fit the inner fold of each coat sleeve around the cushioned body.
 # Position is in chair space, after posing and contact with the armrest.
 # The Base stays at z -0.4478 for the entire shot. The cloth can slide
 # over the compressed facing, leaving the raised wrist unaffected.
 label='Thenn   /   Soft compression over turned hem'
 mod=ob.modifiers.new('Sleeve against hip','NODES')
 g=db.node_groups.get(label)
 if g:
  mod.node_group=g
  return
 g=db.node_groups.new(label,'GeometryNodeTree')
 g.interface.new_socket(name='Cloth',in_out='INPUT',socket_type='NodeSocketGeometry')
 g.interface.new_socket(name='Contact',in_out='OUTPUT',socket_type='NodeSocketGeometry')
 def node(t,x,y,label=''):
  m=g.nodes.new(t);m.location=(x*201,y*217);m.label=label;return m
 def link(a,b):
  if isinstance(a,(int,float)):b.default_value=a
  else:g.links.new(a,b)
 def calc(t,x,y,*args,flag=''):
  n=node('ShaderNodeMath',x,y,flag);n.operation=t
  for i,v in enumerate(args):link(v,n.inputs[i])
  return n.outputs[0]
 def fade(t,x,y,lo,hi,flag):
  n=node('ShaderNodeMapRange',x,y,flag);n.interpolation_type='SMOOTHERSTEP';n.clamp=True
  for j,v in enumerate((t,lo,hi,0.,1.)):link(v,n.inputs[j])
  return n.outputs[0]
 p=node('GeometryNodeInputPosition',-10,1)
 q=node('ShaderNodeSeparateXYZ',-9,1)
 link(p.outputs[0],q.inputs[0])
 x,y,z=q.outputs
 # Smooth elliptical approximation to the moving wrap.
 u=calc('MULTIPLY_ADD',-8,1,y,1/.199,.056/.199,flag='Walk around facing')
 sq=calc('MULTIPLY',-7,1,u,u)
 ax=calc('ABSOLUTE',-4,2,x)
 sign=calc('SIGN',-1,3,x)
 r=calc('SQRT',-5,1,calc('SUBTRACT',-6,1,1.,sq))
 b=calc('MULTIPLY_ADD',-4,1,r,.2289,.0017,flag='Side seam')
 dx=calc('SUBTRACT',-3,1,b,ax)
 d=calc('SQRT',-1,1,calc('MULTIPLY_ADD',-2,1,dx,dx,.000281))
 dist=calc('ADD',0,1,d,dx,flag='Smooth compression')
 v=calc('MULTIPLY',1,2,dist,sign)
 f=fade(z,-4,-1,.586,.666,'Cushion')
 j=fade(z,-3,-1,.868,.784,'Under arm')
 cover=calc('MULTIPLY',-1,-1,f,j)
 roll=calc('MULTIPLY',0,-1,cover,.5)
 drift=calc('MULTIPLY',2,1,v,roll)
 shift=node('ShaderNodeCombineXYZ',3,1)
 link(drift,shift.inputs[0])
 plate=node('GeometryNodeSetPosition',4,2)
 link(node('NodeGroupInput',3,3).outputs[0],plate.inputs[0])
 link(shift.outputs[0],plate.inputs['Offset'])
 link(plate.outputs[0],node('NodeGroupOutput',5,2).inputs[0])
 mod.node_group=g

