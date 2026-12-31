"""Extend selected moves to the travel camera's clock. Keep the original
photographic stage, its material library and the two optical tracks intact.
The two index movements of the brass ring are read off the motor sound
schedule on this stage, rather than the 144-frame clock of the archive.
"""
from pathlib import Path
import sys,os,math,argparse
import bpy as b
from math import sin,cos,pi,tau,exp
from mathutils import Vector as V
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'studio'))
from lib.craft import key,linear_keys
from northline import SHIFT,FRAME_COUNT
from mathutils import Vector
db=b.data
def fresh(o):
 c=o.copy()
 c.name=o.name
 assert not c.library
 if c.animation_data and c.animation_data.action:
  c.animation_data.action=c.animation_data.action.copy()
 return c
def refit(holder,x,u):
 assert not holder.library and x.name in holder.objects
 holder.objects.unlink(x);holder.objects.link(u)
def locality(s,g):
 # Preserve both the direct light masks and the occluder masks.
 if not g.library:return g
 holders=[c for c in [s.collection,*db.collections] if not c.library and g in list(c.children)]
 assert holders,g.name
 local=g.copy()
 local.name=g.name
 for h in holders:
  assert len(h.children)==len(h.collection_children)
  state=h.collection_children[list(h.children).index(g)].light_linking.link_state
  h.children.unlink(g);h.children.link(local)
  h.collection_children[list(h.children).index(local)].light_linking.link_state=state
  print('REMAPPED',h.name,g.name,state,flush=True)
 return local
def valve(x):
 a=max(0.,min(1.,x))
 return a*a*a*(10.-15.*a+6.*a*a)
def stir(s):
 g=next(c for c in s.collection.children if c.name.startswith('19   /'))
 g=locality(s,g)
 banners=sorted([o for o in g.objects if o.name.startswith('The three teachings • ')],key=lambda o:(o.location.y,o.location.x))
 assert len(banners)==6
 for j,org in enumerate(banners):
  item=fresh(org)
  refit(g,org,item)
  pair=j//2
  side=(-1,1)[j%2]
  assert side*item.location.x>0.
  # Embroidery and damask on each drop have exactly the same drive.
  # Different air arrivals on opposite sides of the central aisle.
  co=item.instance_collection.copy()
  co.name='Nave • suspended cloth %d'%(j+1)
  item.instance_collection=co
  print('HANG',item.name,tuple(item.location),[v.name for v in co.objects],flush=True)
  st=1658+pair*207+int(32.*side)
  for f in range(189,2641,10):
   phase=f*.0373+1.437*side+pair*3.37
   pass1=sin(.484+f*.018117+pair*1.427)*.11+sin(.006127*f+.23*side)*.07
   gust=.30*math.exp(-.5*((f-st-218)/78.)**2)
   key(item,'rotation_euler',f,(.0038*(.89+gust+pass1)*sin(phase),0.,0.))
  for v in list(co.objects):
   w=fresh(v);w.data=v.data.copy()
   refit(co,v,w)
   blocks=w.data.shape_keys
   assert blocks is not None and blocks!=v.data.shape_keys and not blocks.library
   assert len(blocks.key_blocks)==4
   blocks.animation_data.action=blocks.animation_data.action.copy()
   for k,target in enumerate(list(blocks.key_blocks)[1:]):
    for f in range(191,2609,6):
     delay=6.79*sin(.0115*f+.74*pair)+side*(10.31+2.91*k)+4.9*pair
     a=(f-25*pair+delay)*tau/(175.-37*k)+.937*k+pair*2.116
     gust=.24*math.exp(-.5*((f-st-218-k*8)/64.)**2)
     drive=.654+.088*sin(.021*f+.317*side)+gust
     key(target,'value',f,drive*(.79*sin(a)+.202*sin(a*1.71+.4)))
def turn(wheel,direction):
 # Preserve the opening shape for the directional acoustic probes.
 # The massive brass scales turn through two small increments, arriving
 # in the position used for the last protected shot of the instrument.
 wheel.animation_data_clear()
 for frame in [1,980,2412,3237,*range(3432,3623),3696]:
  sec=(frame-1)/24.
  motor=valve((sec-143.36)/2.643)*.096+valve((sec-148.619)/1.724)*.064
  value=.50+direction*(motor-.16) if frame>980 else .34
  key(wheel,'rotation_euler',frame,(0.,0.,value))
 linear_keys(wheel)
 print('INDEX',wheel.name,'direction',direction,'spindle',len(wheel.data.vertices),'vertices',flush=True)
def archive(s,direction):
 col=next(c for c in db.collections if not c.library and c.name=='Archive • level approach')
 old=next(x for x in col.objects if x.name=='Astrolabe • orbital scales')
 wheel=fresh(old)
 refit(col,old,wheel)
 assert wheel.name=='Astrolabe • orbital scales'
 assert abs(wheel.rotation_euler.z-.34)<.00001
 turn(wheel,direction)
 # A little air in the high reading room. Move the suspended dust
 # independently from the source shot. Never repeat the lens trajectory.
 box=next(o for o in s.objects if o.instance_collection and o.instance_collection.name=='Last light')
 assert not box.library
 group=box.instance_collection.copy()
 group.name='Last light • across the readers'
 box.instance_collection=group
 mote=next(o for o in group.objects if o.name.startswith('Pollen / fine suspended stone'))
 lift=fresh(mote)
 refit(group,mote,lift)
 for frame in range(204,3830,48):
  u=frame/24.
  key(lift,'location',frame,(.234*cos(.078*u),.117*sin(.062*u+.52),.167*sin(.144*u+.91)))

def limit(r):
 t=min(1.,max(0.,r))
 return t*t*(3.-2.*t)
def transmission(x,y,layer,strength):
 d=float(layer)*14.7
 # A long warm shadow with two openings. Keep the outer edge soft even
 # before angular convolution with the source. Coordinates are local to
 # the moving volume, hence translation never changes its optical depth.
 u=(x+.28*y+8.*sin(y*.043+d)+2.6*cos(x*.092+y*.077)-3.5*sin(.21*x-.037*y))
 a=.721+.068*cos(.029*y-d)+.053*sin(.102*y+.016*x+d)
 f=exp(-.5*((u-11.*cos(.027*y)) / 34.)**2)
 v=exp(-.5*((u-.31*y+68.+6.*cos(.094*y+d))/15.)**2)
 trough=.404*exp(-.5*(((x+31.)/19.)**2+((y-47.)/29.)**2))
 edge=limit((218.-abs(x))/75.)*limit((242.-abs(y))/109.)
 tau=strength*edge*max(0.,a*f+.401*v-trough)
 return (exp(-1.08*tau),exp(-.998*tau),exp(-.91*tau),1.)
def front(s,co,sun,j,strength,time,speed,reach):
 n=sun.matrix_world.to_quaternion()@V((0,0,1))
 assert n.z>0.
 U=V((0,0,1)).cross(n).normalized()
 VERTICAL=n.cross(U).normalized()
 center=n*reach+V((-16.,-43.,30.))
 pos=[];faces=[];rgba=[]
 count=129
 for m in range(count):
  for k in range(count):
   x=4.*(k-64);y=4.*(m-64)
   pos.append(U*x+VERTICAL*y)
   rgba.append(transmission(x,y,j,strength))
   if m*k:
    i=len(pos)-1
    faces.append((i-count-1,i-count,i,i-1))
 mesh=b.data.meshes.new('Upper air • west column '+str(j))
 mesh.from_pydata(pos,[],faces)
 mesh.update()
 att=mesh.color_attributes.new(name='Transmission',type='FLOAT_COLOR',domain='POINT')
 att.data.foreach_set('color',[v for p in rgba for v in p])
 mat=b.data.materials.new('Light through vapour '+str(j))
 mat.use_nodes=True
 nt=mat.node_tree;nt.nodes.clear()
 out=nt.nodes.new('ShaderNodeOutputMaterial');out.location=(310,0)
 trans=nt.nodes.new('ShaderNodeBsdfTransparent');trans.location=(70,0)
 attr=nt.nodes.new('ShaderNodeVertexColor');attr.location=(-200,0)
 attr.layer_name=att.name
 nt.links.new(attr.outputs['Color'],trans.inputs['Color'])
 nt.links.new(trans.outputs[0],out.inputs['Surface'])
 mesh.materials.append(mat)
 o=b.data.objects.new('Upper air • moving over '+sun.name,mesh)
 co.objects.link(o)
 o.display_type='WIRE';o.visible_camera=False
 o.visible_glossy=False;o.visible_diffuse=False
 o.visible_transmission=False;o.visible_volume_scatter=False
 o.visible_shadow=True
 o['Distance m']=reach;o['Projected speed m/s']=speed
 o['Optical density']=strength
 for frame in (1,3696):
  key(o,'location',frame,center+U*(speed*((frame-1.)/24.-time)))
 linear_keys(o)
 print('BANK',sun.name,tuple(round(c,4) for c in n),strength,min(v[1] for v in rgba))
 return o
def cloud(s,mult):
 co=b.data.collections.new('88   /   One passing cloud')
 s.collection.children.link(co)
 front(s,co,s.objects['West reflectors • facade'],0,1.1*mult,33.4,10.6,1527.)
 front(s,co,s.objects['Last shaft of daylight'],1,.75*mult,39.83,12.7,2780.)
 s['Western cloud amount']=mult

def prepare(s,direction=1.,amount=1.6):
 """Extend the linked stage, or revise the two optional controls on a local copy."""
 assert s.camera.name==SHIFT and s.frame_end==FRAME_COUNT
 assert direction in (-1.,1.) and 0.<=amount<=3.
 s.frame_set(1)
 if 'Drive through the high hall' not in s:
  stir(s)
  archive(s,direction)
  s['Drive through the high hall']='Six paired damask and gilt cloths. Delayed draught measured in frames. Two spindle movements at 143.36 s and 148.619 s.'
 else:
  col=next(c for c in db.collections if not c.library and c.name=='Archive • level approach')
  wheel=col.objects['Astrolabe • orbital scales']
  assert not wheel.library
  turn(wheel,direction)
 if 'Western cloud amount' not in s:cloud(s,amount)
 else:
  cover=next(c for c in s.collection.children if c.name=='88   /   One passing cloud')
  assert not cover.library and len(cover.objects)==2
  for j,(label,density) in enumerate([('West reflectors • facade',1.1),('Last shaft of daylight',.75)]):
   obj=cover.objects['Upper air • moving over '+label]
   assert not obj.library and not obj.data.library and len(obj.data.vertices)==129*129
   obj['Optical density']=density*amount
   data=obj.data.color_attributes['Transmission']
   data.data.foreach_set('color',[v for y in range(-64,65) for x in range(-64,65)
                          for v in transmission(4.*x,4.*y,j,density*amount)])
   obj.data.update()
  s['Western cloud amount']=amount
 s.frame_set(1)

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('out',type=Path,help='A new .blend file. Existing files are protected.')
 p.add_argument('--source',type=Path,default=root/'delivery/Blender/NorthLight.blend')
 p.add_argument('--reverse',action='store_true',help='Turn against the orbit of the lens')
 p.add_argument('--amount',type=float,default=1.6,help='Relative optical density, 0 to 3')
 args=p.parse_args(sys.argv[sys.argv.index('--')+1:])
 src=args.source.resolve()
 dst=args.out.resolve()
 if src.suffix!='.blend' or dst.suffix!='.blend' or not src.is_file():raise ValueError('Supply Blender files')
 if dst.exists():raise FileExistsError(dst)
 if not 0<=args.amount<=3:raise ValueError('Check density')
 dst.parent.mkdir(exist_ok=True,parents=True)
 b.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
 b.context.preferences.filepaths.save_version=0
 prepare(b.context.scene,-1. if args.reverse else 1.,args.amount)
 b.ops.wm.save_as_mainfile(filepath=str(dst),compress=True,relative_remap=True)
 print('CLOUD',args.amount,'REVERSE',args.reverse,dst,flush=True)
if __name__=='__main__':main()

