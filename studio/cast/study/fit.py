"""A uniform, reversible fit of a supplied head at the base of the jaw.
Place the correction in the bone attachment, upstream of the eyeball
centres. The original hair, skin, irises, lashes, skull, jaw and optional
headpiece share one similarity. No resculpting or changes to reference UVs."""
from pathlib import Path
from mathutils import Vector,Matrix
import bpy as b, numpy as np
from .library import forward
from .hinge import key, point, xyz, smooth
from .rest import response
import json
fits={'Oren':(1.231,-2.,27.3),
      'Eran':(1.195,1.,17.6),
      'Issa':(1.2707,-2.,-24.6,.913,.916,0.786,0.798,0.855,0.886)}

def head(s,arm,actor,params):
 assert arm['Native head']
 assert not arm.get('Fit at jaw')
 ratio,y,z=params[:3]
 mid=arm.data.bones['Gaze.L'].head_local.copy()
 mid.x=0;mid.y+=forward[actor]
 scale=Matrix.Translation(mid+Vector((0.,y*.001,z*.001)))@Matrix.Scale(ratio,4)@Matrix.Translation(-mid)
 hold=[]
 for o in s.objects:
  if o.parent!=arm or o.parent_type!='BONE' or o.parent_bone!='Head':continue
  if o.name.startswith('Globe ') or 'Native mesh SHA256' in o:
   o.matrix_parent_inverse=o.matrix_parent_inverse@scale
   hold.append(o)
 assert len(hold)=={'Eran':5,'Oren':7,'Issa':7}[actor],(actor,[(o.name,o.parent_type) for o in hold])
 arm['Fit at jaw']=[float(v) for v in params]
 arm['Fit specification']='Uniform multiple, eye offset Y and Z in mm. Additional values describe the costume.'
 print('Seat',actor,len(hold),ratio,flush=True)

def reed(s,arm,params):
 # One post-skin field for all connected fabrics and their accessories.
 # In body space, leave both toes and soles at their keyed footfalls.
 _,_,_,scale_x,scale_y,sash_x,sash_y,back_x,back_y=params
 root=arm.parent
 group=b.data.node_groups.new('Apprentice   /   cut of the travelling clothes','GeometryNodeTree')
 group.interface.new_socket(name='Geometry',in_out='INPUT',socket_type='NodeSocketGeometry')
 group.interface.new_socket(name='Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
 def give(typ,key,x,y):
  a=group.nodes.new(typ);a.label=key;a.location=(x,y);a.width=154
  return a
 def wire(sock,val):
  if isinstance(val,(int,float)):sock.default_value=val
  else:group.links.new(val,sock)
 def math(key,op,x,y,*values):
  a=give('ShaderNodeMath',key,x,y);a.operation=op
  for sock,val in zip(a.inputs,values):wire(sock,val)
  return a.outputs[0]
 pos=give('GeometryNodeInputPosition','After motion',0,0)
 split=give('ShaderNodeSeparateXYZ','Stage coordinates',204,0)
 wire(split.inputs[0],pos.outputs[0]);x,y,z=split.outputs
 def weight(title,low,high,x0,y0):
  n=give('ShaderNodeMapRange',title,x0,y0)
  n.interpolation_type='SMOOTHERSTEP';n.clamp=True
  for sock,val in zip(n.inputs,[z,low,high,0.,1.]):wire(sock,val)
  return n.outputs[0]
 boot=weight('Keep the soles',.079,.525,420,413)
 hip=weight('Fit over the hips',.592,1.009,420,84)
 neck=weight('Release before shoulder',1.342,1.047,420,-242)
 taper=math('Sash','MULTIPLY',632,0,hip,neck)
 chest=weight('Shoulder blades',1.002,1.257,420,-588)

 end=give('ShaderNodeCombineXYZ','Seam allowance',1762,100)
 for i,(name,upper,waist,field,top) in enumerate([('Across',scale_x,sash_x,x,283),('Depth',scale_y,sash_y,y,-12)]):
  q=math(name,'MULTIPLY_ADD',831,top,taper,waist-upper,upper-1.)
  cut=math(name+' / mantle','MULTIPLY_ADD',1046,top,chest,(back_x,back_y)[i]-upper,q)
  k=math(name+' / hem','MULTIPLY',1260,top,cut,boot)
  offset=math(name+' / fit','MULTIPLY',1480,top,k,field)
  wire(end.inputs[i],offset)
 src=give('NodeGroupInput','Motion',1761,380)
 tg=give('GeometryNodeSetPosition','Dressed',1995,268)
 wire(tg.inputs[0],src.outputs[0]);wire(tg.inputs['Offset'],end.outputs[0])
 dest=give('NodeGroupOutput','Cloth',2237,280);wire(dest.inputs[0],tg.outputs[0])
 applied=[]
 for o in s.objects:
  if o.hide_render or o.type!='MESH' or o.parent!=root or not o.name.startswith('Issa • '):continue
  assert np.allclose(o.matrix_basis, np.eye(4),atol=.00001),o.name
  mod=o.modifiers.new('Reed   /   travelling cut','NODES');mod.node_group=group
  applied.append(o.name)
 print('Finished cloth',len(applied),applied[-4:],flush=True)
 assert len(applied)>=40

def collar(s,arm,p):
 # In the closed collar, the bottom of the bust must follow the costumed
 # shoulders. Blend from the back of the jaw to a rounded neck ring.
 face=next(o for o in s.objects if o.parent==arm and o.get('Part')==2)
 ref=arm.data.bones['Gaze.L'].head_local.copy();ref.x=0;ref.y+=forward['Issa']
 src=point(face,ref)
 x,y,z=src.T
 r,dy,dz=p[:3]
 offset=np.array([0.,dy,dz])
 # Keep all of the chin. Nothing forward of it or higher can move.
 below=np.maximum(smooth(z,-82.,-103.)*smooth(y,3.,16.),smooth(z,-87.,-108.))
 radial=src[:,:2]-[0.,58.]
 radii=np.linalg.norm(radial,axis=1)
 factor=np.minimum(1.,(36.4+3.*smooth(z,-120.,-156.))/np.maximum(radii,.01))
 want=np.c_[radial*factor[:,None]+[0.,65.3],z*r+dz]
 neutral=src*r+offset
 result=neutral+(want-neutral)*below[:,None]
 w=below[:,None]
 target=(result-offset*(1.-w))/(r+w*(1.-r))
 head=face.data.shape_keys.key_blocks
 head['Costume   /   base of the bust'].value=0.
 mod=next(m for m in face.modifiers if m.type=='HOOK' and m.subtarget=='Chest')
 group=face.vertex_groups[mod.vertex_group]
 group.remove(list(range(len(src))))
 for j in np.flatnonzero(below>1.e-7):group.add([int(j)],float(below[j]),'REPLACE')
 delta=target-src
 assert np.max(np.abs(delta[z>-82.]))<1.e-5
 key(face,'Fit   /   standing collar',delta)

def axis(arm,name,co):
 b0=arm.data.bones[name]
 start=np.array(b0.head_local);v=np.array(b0.tail_local)-start
 t=(co-start)@v/(v@v)
 return start+t[:,None]*v,t

def field_notes(s,arm):
 collar(s,arm,arm['Fit at jaw'])
 for o in s.objects:
  if o.hide_render or o.type!='MESH' or o.parent!=arm.parent or not o.name.startswith('Issa • '):continue
  tag=o.name.split(' • ',1)[1].split('.')[0]
  side=tag[-1]
  if side not in 'LR':continue
  v=xyz(o.data.vertices).astype('d')
  x,y,z=v.T
  shift=np.zeros_like(v)
  if tag.startswith(('Fitted boot ','Boot leather ','Boot • instep','Gaiter •','Reed • boot tabs','Trouser leg ')):
   line,t=axis(arm,'Shin.'+side,v)
   fixed=arm.data.bones['Shin.'+side].tail_local
   # Taper the heavy overboot. The instep, clasps and their straps are
   # cut on the same last. Keep the sole height exactly.
   center=line[:,0]*smooth(z,.045,.156)+fixed.x*smooth(z,.156,.045)
   shift[:,0]=-.127*(x-center)*smooth(z,.415,.178)
   shift[:,1]=-.045*(y-line[:,1])*smooth(z,.088,.18)*smooth(z,.435,.26)
  elif tag.startswith(('Bound sleeve','Vambrace •')):
   line,t=axis(arm,'Sleeve.'+side,v)
   strength=smooth(t,-.14,.215)*smooth(t,1.033,.62)
   shift=-.109*(v-line)*strength[:,None]
   if tag.startswith('Bound sleeve'):
    assert len(o.data.materials)==4 and len(v)%42==0
    # The warm sleeve continues to the shoulder. Leave three wine bindings.
    m=len(v)//42
    for f in o.data.polygons:
     slot=min(f.vertices)//m
     if slot<12:f.material_index=0
    rr=v.reshape(42,m,3)
    center=rr.mean(1)
    shift.reshape(42,m,3)[7:13]-=(rr[7:13]-center[7:13,None,:])*np.array([0.,.032,.055,.06,.05,0.])[:,None,None]
  else:continue
  if np.max(np.abs(shift))>1.e-6:key(o,'Travel dress   /   turned seams',shift*1000.)

def field_kit(s,arm,role):
 # Fit only the independent armour. The reach, elbows and fingers retain
 # the existing controls and placement.
 for o in s.objects:
  if o.hide_render or o.type!='MESH' or o.parent!=arm.parent or not o.name.startswith(role+' • '):continue
  tag=o.name.split(' • ',1)[1]
  v=xyz(o.data.vertices).astype('d')
  shift=None
  if role=='Eran' and (tag.startswith('Campaign sleeve') or 'vambrace' in tag):
   side='R' if 'Right' in tag or tag.endswith(' R') else 'L'
   line,t=axis(arm,'Sleeve.'+side,v)
   strength=smooth(t,-.158,.257)*(.681+.319*smooth(t,.956,.421))
   shift=-.129*(v-line)*strength[:,None]
  if role=='Oren' and tag.startswith('Kit /') and tag.endswith('Bicep'):
   side='R' if 'Right' in tag else 'L'
   line,t=axis(arm,'Arm.'+side,v)
   bone=arm.data.bones['Arm.'+side]
   dist=(t-.73)*.279-.004
   shift=dist[:,None]*(np.array(bone.tail_local)-np.array(bone.head_local))
  if shift is not None:key(o,'Kit   /   fit of the field sleeve',shift*1000.)

def armhole(s,arm):
 # Turn the entire upper edge inward, including visible stitching.
 for suf in ('tunic','flat felled seams'):
  o=s.objects.get('Issa • Reed • '+suf)
  if not o:continue
  pts=xyz(o.data.vertices).astype(float)
  x,y,z=pts.T
  fall=smooth(z,1.220,1.323)*smooth(z,1.416,1.347)
  w=smooth(abs(x),.092,.157)*fall
  shift=np.c_[-.144*x,-.222*(y+.024),np.full_like(x,-.0073)]
  key(o,'Silk   /   turned armscye',shift*w[:,None]*1000.)
 for side in 'LR':
  o=s.objects['Issa • Bound sleeve '+side]
  v=xyz(o.data.vertices)
  q=v.reshape(42,-1,3)
  ring=q.mean(1)
  dis=np.zeros_like(q)
  outward=1 if side=='L' else -1
  dis[:7]=(q-ring[:,None,:])[:7]*np.array([0.,.03,.05,.102,.075,.031,0.])[:,None,None]
  dis[:6]+=(np.array([-.006*outward,-.0025,.0039])*np.array([0.,.1,.71,1.,.47,.05])[:,None])[:,None,:]
  key(o,'Silk   /   shoulder',dis.reshape(-1,3)*1000.)

def shoulder(s,arm):
 # Lift the shoulder seam and the upper arm as one piece, yielding toward the biceps.
 # The wrist, pose and grip do not move.
 lift=14.1
 for o in s.objects:
  if o.hide_render or o.type!='MESH' or o.parent!=arm.parent:continue
  if not o.name.startswith(('Issa • Reed • tunic','Issa • Reed • flat felled','Issa • Reed • pintuck','Issa • Reed • neck pin','Issa • Bound sleeve')):continue
  x,y,z=xyz(o.data.vertices).astype('d').T
  away=smooth(np.abs(x),.052,.139)
  shift=lift*away*smooth(z,1.15,1.322)
  shift-=6.5*(1.-away)*smooth(z,1.345,1.445)
  key(o,'Mantle   /   fall of shoulder',np.c_[.011*x*shift,np.zeros_like(z),shift])

def nape(s,arm):
 # Work below the jaw. Round out the back of the neck and broaden the
 # attachment to the clavicle beneath both the robe and the gorget.
 face=next(o for o in s.objects if o.parent==arm and o.get('Part')==11)
 ref=arm.data.bones['Gaze.L'].head_local.copy();ref.x=0;ref.y+=forward['Oren']
 src=point(face,ref)
 x,y,z=src.T
 below=smooth(z,-55.,-88.)*smooth(y,-1.,15.)
 vol=smooth(z,-64.,-126.)*below
 gain=1.159
 dx=x*(.182*below+.18*vol)
 dy=(y-60.)*(.16*below+.205*vol) -1.9*below
 # A little more volume on the descending cords under the ears.
 cord=np.exp(-((abs(x)+y*.23-46.)/12.)**2)
 dx+=2.11*np.sign(x)*cord*below
 dy-=3.0*cord*below
 q=np.c_[dx,dy,np.zeros_like(dx)]*gain
 key(face,'Costume   /   base of neck',q)

def reach(s,arm):
 # Put the deltoids on their own outward curve. The fit across the
 # wrists, belt, lower ribcage and walking equipment stays as before.
 span=21.6
 for o in s.objects:
  if o.hide_render or o.type!='MESH' or o.parent!=arm.parent:continue
  if not o.name.startswith(('Issa • Reed • tunic','Issa • Reed • flat felled','Issa • Reed • pintuck','Issa • Bound sleeve')):continue
  v=xyz(o.data.vertices).astype('d')
  x,y,z=v.T
  w=smooth(np.abs(x),.043,.162)*smooth(z,1.11,1.30)
  delta=np.sign(x)*span*w
  side=smooth(np.abs(x),.145,.196)
  vec=np.c_[delta,-.079*(y+.02)*w*1000.,-4.*w*side]
  if 'Bound sleeve' in o.name:
   width=len(v)//42
   # Preserve each circular band as a cross-section, avoiding a pinch
   # when a bent arm swings through the adjoining rings.
   t=np.array([-.243,-.194,-.148,-.058,.051,.129,.215]+[v+t for t in (.243,.39,.537,.684) for v in (0,.002,.011,.069,.081,.084)]+[.846,.932,.976,1.,1.07,1.14,1.26,1.41,1.72,1.94,2.])
   control=np.interp(t,[-.25,-.08,.18,.82,1.,1.11,1.2],[.81,.91,.98,.172,.02,0.,0.])
   blend=smooth(t,.04,.28)*(1.-smooth(t,1.,1.184))
   q=vec.reshape(42,width,3)
   q[:,:,0]=q[:,:,0]*(1.-blend[:,None])+np.sign(x.mean())*span*control[:,None]*blend[:,None]
   q[:,:,2]*=1.-blend[:,None]
   # Keep the deltoid cap and elbow. Turn all the bindings with the
   # sleeve on the path from the outer shoulder to the inner elbow.
   center=v.reshape(42,-1,3).mean(1)
   radius=v.reshape(42,-1,3)-center[:,None,:]
   turn=smooth(t,-.052,.378)*smooth(t,1.157,.778)
   u=.134
   q[:]-=radius*(1000.*u*turn)[:,None,None]
  key(o,'Mantle   /   outside seam',vec)

def contact(s,arm,actor,ratio,item):
 # Apply the pressure curves to the same head-to-neck registration
 # used in the fitting. The tracks are local to each shot and outfit.
 ref=arm.data.bones['Gaze.L'].head_local.copy()
 ref.x=0
 ref.y+=forward[actor]
 obj=next(o for o in s.objects if o.parent==arm and o.get('Part')==(3 if actor=='Issa' else 4))
 chart=json.loads(Path(__file__).with_name('rest.json').read_bytes())[item][actor]
 pos=point(obj,ref)
 for label,delta in response(actor,pos,ratio):
  amount=chart[label]
  if np.max(np.abs(amount))<1.e-6:continue
  if min(amount)==max(amount):
   key(obj,'Drape   /   '+label,delta*(min(amount)/ratio))
  else:
   assert len(amount)==s.frame_end,(item,s.name,s.frame_end,len(amount))
   key(obj,'Drape   /   '+label,delta/ratio,amount)
def adapt(s,actor,item):
 if actor not in fits:return
 arm=s.objects[actor+'  •  performance']
 params=fits[actor]
 head(s,arm,actor,params)
 if actor=='Issa':
  reed(s,arm,params)
  field_notes(s,arm)
  armhole(s,arm)
  shoulder(s,arm)
  reach(s,arm)
 else:field_kit(s,arm,actor)
 if actor=='Oren':nape(s,arm)
 else:contact(s,arm,actor,params[0],item)
 b.context.view_layer.update()
