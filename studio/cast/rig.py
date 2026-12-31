"""Baked anatomical controls, two-link reach, planted footsteps and articulated fingers."""
from lib.craft import *
from cast import data
from cast.ensemble import CAST
from functools import lru_cache
SIDES=[(-1,'R'),(1,'L')]
Z=V((0,0,1));X=V((1,0,0));Y=V((0,1,0))
U=Q((1.,0,0,0))
# Local axes: back of hand, heel of palm, emitter. Preserve axial twist
# relative to the palm as the whole weapon moves through world space.
WRAP=(
 ((-12,-6,15),(-25,-12,0),(-7,-12,-11)),
 ((-20,-8,-2),(-17,9,-2),(-5,20,-2)),
 ((-25,-8,-1),(-17,14,-1),(1,20,-2)),
 ((-22,-9,0),(-17,10,-1),(-5,20,-1)),
 ((-10,-13,0),(-12,2,1),(-12,11,-1)))
def qq(axis,degrees):return Q(axis,rad(degrees))
def euler(ang):return Euler(tuple(map(rad,ang)),'XYZ').to_quaternion()
def about(rest,dest,rotation):
 return M.Translation(dest)@rotation.to_matrix().to_4x4()@M.Translation(-V(rest))
def frame2(xaxis,yaxis):
 y=V(yaxis).normalized()
 z=V(xaxis).cross(y).normalized()
 if z.length<.9:z=y.orthogonal().normalized()
 x=y.cross(z).normalized()
 return M((x,y,z)).transposed().to_quaternion()
def reach(shoulder,target,pole,a,b):
 v=target-shoulder;dist=max(.0001,min(a+b-.00001,v.length));f=v.normalized()
 h=(dist*dist+a*a-b*b)/(2*dist)
 s=sqrt(max(0,a*a-h*h))
 mid=shoulder+f*h+(pole-f*pole.dot(f)).normalized()*s
 return mid,shoulder+f*dist
def weight(obj,grp,w=1,ids=None):
 if ids is None:ids=list(range(len(obj.data.vertices)))
 vg=obj.vertex_groups.get(grp) or obj.vertex_groups.new(name=grp)
 if ids:vg.add(ids,w,'REPLACE')
def bind(obj,arm,bone=None,weights=None,smooth=True):
 if bone:weight(obj,bone)
 if weights is not None:
  bins=defaultdict(list)
  for i,pairs in enumerate(weights):
   for k,v in pairs.items():
    if v>.0005:bins[(k,round(float(v),3))].append(i)
  for (k,v),vs in bins.items():weight(obj,k,v,vs)
 mod=obj.modifiers.new('Performance','ARMATURE');mod.object=arm;mod.use_deform_preserve_volume=smooth
 if not any(m.type=='BEVEL' for m in obj.modifiers):obj.modifiers.move(len(obj.modifiers)-1,0)
 return obj
def linear_combo(a,b,t):
 t=sat(t)
 return {a:1-t,b:t}
def permatrix(pos,rot,rest):return about(rest,pos,rot)
def swing_twist(rest,dest,turn=0):
 d1=V(rest).normalized();d2=V(dest).normalized()
 return qq(d2,turn)@d1.rotation_difference(d2)
class Actor:
 def __init__(self,name,co=None,p=(0,0,0),yaw=0,suit=None,lod=0,form='stand',height=None,wardrobe=True,prop=None,**style):
  from atelier.register import resolve,record,announce
  self.edition=resolve(name,style.get('edition'))
  self.name=name;self.part=P=style.get('casting') or record(CAST[name],self.edition);self.lod=lod;self.form=form;self.style=style;self.prop=prop
  self.suit=suit or P.cloth;self.child=P.age<-.45;self.H=H=height or P.H
  self.rng=random.Random(1311+sum((k+1)*ord(t) for k,t in enumerate(name)))
  self.co=collection('Cast   /   '+name+'  ·  '+self.suit,co)
  self.root=obj(name+' / blocking',None,self.co,p=p,r=rad(yaw));self.root['Role']=name;self.root['Wardrobe']=self.suit
  self.p=V(p);self.yaw=yaw;self.deform=[];self.expressions=[];self.armature=None
  self.raw=data.raw(P.sex,P.age,P.mix,P.edits)
  if self.edition==5:self.H=H=1.806
  if self.edition==9:self.H=H=1.762
  self.v,self.scale,self.center=data.normalize(self.raw,H)
  self.j={k:V(w) for k,w in data.joints(self.v).items()}
  if self.edition==7:
   from atelier.nautilus import centre
   centre(self)
  if self.edition in (5,11,24):
   from atelier.proctor import sculpt
   sculpt(self)
  if self.edition in (4,9,8,22,12):
   from atelier.tide import features
   features(self)
  self.HP=self.j['root____tail'];self.neck=self.j['neck01____head']
  self.shifts={};self.anchors={};self.bones={};self.parents={};self.palms={}
  self.make_rig()
  announce(self)
  if self.suit!='vigil' and self.edition not in (27,28,29,30):
   from cast.features import face
   face(self)
  if wardrobe:
   from cast.costume import costume
   from atelier.register import dresscode
   if not dresscode(self):costume(self)
   if self.child and self.edition in (0,13,20) and {'waistband','tierce'}.intersection(sc().get('Variant','').split('+')):
    from atelier.waistband import fit
    fit(self)
  if prop:
   from cast.props import equip
   equip(self)
 def j0(self,n):return self.j[n+'____head']
 def j1(self,n):return self.j[n+'____tail']
 def mesh(self,n,vs,fs,ma,bone=None,weights=None,sm=True,subd=0,**kw):
  ob=mesh(self.name+' • '+n,vs,fs,ma,self.co,self.root,sm=sm,subd=subd,**kw)
  return bind(ob,self.armature,bone,weights)
 def group(self,n,bv=0):return Batch(self.name+' • '+n,self.co,self.root,bv=bv)
 def make_rig(self):
  H=self.H
  d=db.armatures.new(self.name+'  •  rig')
  o=obj(self.name+'  •  performance',d,self.co,self.root);self.armature=o
  o.display_type='WIRE';o.show_in_front=False
  b.context.view_layer.objects.active=o;o.select_set(True)
  b.ops.object.mode_set(mode='EDIT')
  def bn(n,p,q,parent=None):
   bone=d.edit_bones.new(n);bone.head=p;bone.tail=q
   if parent:bone.parent=d.edit_bones[parent]
   self.parents[n]=parent
  bn('Base',self.HP,self.j1('spine03'))
  bn('Chest',self.j0('spine03'),self.neck,'Base')
  bn('Head',self.j0('head'),self.j1('head'),'Chest')
  bn('Hem',self.HP+Y*.07*H,self.HP+Y*.13*H-Z*.42*H,'Base')
  for si,S in SIDES:
   def L(n):return n+'.'+S
   def a(n):return self.j0(L(n))
   def end(n):return self.j1(L(n))
   bn(L('Gaze'),a('eye'),end('eye'),'Head')
   bn(L('Arm'),a('upperarm01'),a('lowerarm01'),'Chest')
   bn(L('Sleeve'),a('lowerarm01'),a('wrist'),L('Arm'))
   bn(L('Palm'),a('wrist'),a('finger3-1'),L('Sleeve'))
   self.palms[S]=frame2(a('finger2-1')-a('finger5-1'),a('finger3-1')-a('wrist'))
   for f in range(1,6):
    for k in range(1,4):
     n=f'finger{f}-{k}'
     bn(L(n),a(n),end(n),L('Palm' if k==1 else f'finger{f}-{k-1}'))
   bn(L('Thigh'),a('upperleg01'),a('lowerleg01'),'Base')
   bn(L('Shin'),a('lowerleg01'),a('foot'),L('Thigh'))
   bn(L('Boot'),a('foot'),end('foot'),L('Shin'))
   bn(L('Fold'),a('upperleg01')-Y*.07*H,a('upperleg01')-Y*.12*H-Z*.37*H,'Base')
  if self.edition==12:
   from atelier.tributary import crest
   crest(self,bn)
  if self.edition in (4,9):
   from atelier.tide import joints
   joints(self,bn)
  if self.edition==4:
   for si,S in SIDES:bn('Suspender.'+S,V((.141*si,-.122,.94)),V((.141*si,-.163,.74)),'Base')
  bn('Prop',V((0,0,0)),V((0,0,.24)),'Base' if self.edition in (14,15) else None)
  b.ops.object.mode_set(mode='OBJECT')
  o.select_set(False);d.display_type='STICK'
  for bone in d.bones:
   self.bones[bone.name]=bone.matrix_local.copy()
   o.pose.bones[bone.name].rotation_mode='QUATERNION'
  self.previous={}
 def bind(self,ob,name):return bind(ob,self.armature,name)
 def add_expr(self,keydata,m):
  self.expressions.append((keydata,m))
 def expression(self,f,expr):
  if self.edition==7:
   w=expr.get('blink',0.)
   expr['blink_wrap']=4.*w*(1.-w)
  for keyblock,what in self.expressions:key(keyblock,'value',f,expr.get(what,0.))
 def solve(self,pelvis=(0,0,0),hip=(0,0,0),chest=(0,0,0),head=(0,0,0),gaze=(0,0),arms=None,legs=None,hem=0,folds=None,prop=None):
  """Everything in local metres, except specified angles in degrees."""
  H=self.H;A=self.j0
  D={};base_rot=euler(hip);offset=V(pelvis)
  D['Base']=about(self.HP,self.HP+offset,base_rot)
  spine=A('spine03')
  chestrot=base_rot@euler(chest)
  D['Chest']=about(spine,D['Base']@spine,chestrot)
  cranium=A('head')
  rot=chestrot@euler(head)
  D['Head']=about(cranium,D['Chest']@cranium,rot)
  if self.edition==12:
   from atelier.tributary import settle
   settle(self,D,rot,chestrot)
  if self.edition in (4,9):
   from atelier.tide import tails
   tails(self,D,rot,chestrot)
  D['Hem']=about(self.HP,D['Base']@self.HP,base_rot@qq(X,hem))
  for si,S in SIDES:
   def place(k):return A(k+'.'+S)
   def setd(n,mat):D[n+'.'+S]=mat
   eye=place('eye')
   setd('Gaze',about(eye,D['Head']@eye,rot@euler((gaze[0],0,gaze[1]-si*.65))))
   # Sleeve and hand • 3D analytical elbow control
   g=arms.get(S,{}) if arms else {}
   base=place('upperarm01');middle=place('lowerarm01');wrist=place('wrist')
   start=D['Chest']@base+V(g.get('lift',(0,0,0)))
   if self.edition in (27,28,29,30):
    start+=D['Chest'].to_3x3()@X*(si*.0238)
   if self.edition in (14,15):
    start+=D['Chest'].to_3x3()@X*(si*H*(.0172 if self.edition==14 else .0092))
   upper=middle-base;lower=wrist-middle
   if 'at' in g:goal=V(g['at'])
   else:goal=D['Chest']@V((si*H*.134,-.071*H,self.H*.495))
   pole=V(g.get('pole',(si*.37,.81,-.58)))
   if self.edition==4 or (self.edition==9 and self.form=='stand' and 'runoff' in sc().get('Variant','').split('+')) or (self.suit in ('field','knight') and 'ease' in sc().get('Variant','').split('+')) or (self.name=='Oren' and self.form!='chair' and 'receive' in sc().get('Variant','').split('+')):
    # Smooth extension before the elbow locks. Keep the joint slightly
    # flexed on the back swing to allow wrist lag and the next gesture.
    reach0=goal-start
    length=upper.length+lower.length
    margin=(.033 if self.edition==4 else .061)*length
    anchor=(.954 if self.edition==4 else .926)*length
    if reach0.length>anchor:
     extension=anchor+margin*(1.-math.exp((anchor-reach0.length)/margin))
     goal=start+reach0.normalized()*extension
   if self.edition in (27,28,29,30):
    outward=D['Chest'].to_3x3()@X*si
    pole+=outward*.211
    goal+=outward*.0141
    if self.edition==27:
     # Keep the outside of each glove clear of the drop holster. Ease
     # the correction as the wrist swings in front of the belt line.
     at=D['Base'].inverted()@goal
     weight=step(at.y,-.209,-.044)*step(at.z,1.17,1.03)
     goal+=outward*(.046*weight+.006)
     goal-=D['Base'].to_3x3()@Y*(.029*weight)
    # Avoid snapping into hyperextension.
    ray=goal-start
    hi=upper.length+lower.length
    if ray.length>hi-.037:
     goal=start+ray.normalized()*(hi-.037*math.exp(-(ray.length-hi+.037)/.037))
   if self.edition in (14,15):
    # The elbow passes clear of a rigid biceps guard and the belt pouches.
    outward=D['Chest'].to_3x3()@X*si
    depth=-(goal-start).dot(D['Chest'].to_3x3()@Y)/H
    t=step(depth,.153,.071)
    if 'at' in g:
     gap=(goal-start).dot(outward)
     bound=H*(.082 if self.edition==14 else .082)
     if 'jib' in sc().get('Variant','').split('+'):
      bound-=H*(.0193 if self.edition==15 else .0144)
     if 'cuff' in sc().get('Variant','').split('+') and self.edition==15:
      z0=goal.z/H
      d=step(z0,.585,.544)
      bound+=.025*step(depth,.184,.118)*d
     goal+=outward*(max(0.,bound-gap)*t)
     if self.edition==15 and si<0:
      goal+=outward*.026*step(depth,.224,.152)
    pole+=outward*(.921 if self.edition==14 else .404)
   if (self.edition in (2,3) or (self.edition in (18,19,21) and self.suit=='rest')) and self.form=='stand':
    # Travel cloak and suspended weapon. Keep the outside hand clear
    # of the hanger when the other hand moves towards the visitor.
    q=D['Base'].inverted()@goal
    ax=D['Base'].to_3x3()@X*si
    capacity=step(-q.y/H,.167,.102) if si<0 else 1.
    repose='repose' in sc().get('Variant','').split('+')
    margin=H*((.191 if si>0 else .18) if repose else (.215 if si>0 else .214))
    if si>0:margin-=.0121*g.get('around',0.)
    d=margin-q.x*si
    slide=.5*(d+sqrt(d*d+.009**2))
    goal+=ax*(capacity*slide)
    pole+=ax*((.27 if repose else .41)*capacity)
    if self.edition==3 and self.name=='Eran' and 'passing' in sc().get('Variant','').split('+'):
     # The index fingers carry the contact, then uncurl outwards.
     # Preserve the trajectory of the fingertips across the common
     # plane of contact as the arm is raised.
     bend=step(-q.y/H,.163,.105)
     if si>0:bend=step(-q.y/H,.146,.115)
     elif not repose:pole+=ax*.296*bend
     aim=D['Base'].inverted()@goal
     lift=((.519 if si>0 else .511) if repose else (.552 if si>0 else .556))*H-aim.z
     goal+=D['Base'].to_3x3()@Z*(.5*(lift+sqrt(lift*lift+.0001))*bend)
     g=dict(g)
     free=V((si*.166,-.127,-.98)) if repose else V((si*.079,-.34,-.929))
     if si>0:free.x-=.053*g.get('around',0.)
     g['fingers']=V(g.get('fingers',free)).lerp(D['Base'].to_3x3()@free,bend*.861)
     g['thumb']=V(g.get('thumb',-Y)).lerp(D['Base'].to_3x3()@V(((-.146 if repose else -.36)*si,-1.,.071)),bend*.661)
     g['spread']=lerp(g.get('spread',1.),.872,bend)
   if g.get('unwind',0.):
    u=g['unwind']
    g['fingers']=V(g['fingers']).lerp(V((.081 if si>0 else -.212,-.274 if si>0 else -.195,-.969)),u)
    g['thumb']=V(g['thumb']).lerp(V((-.639 if si>0 else .68,-.853,.192)),u)
    g['curl']=tuple(lerp(x,y,u) for x,y in zip(g['curl'],(.291,.112,.177,.231,.34)))
    g['spread']=lerp(g['spread'],1.43,u)
    if g.get('beckon',0.):
     g['fingers']=V(g['fingers']).lerp(V((-.281,-.161,-.919)),u)
     g['thumb']=V(g['thumb']).lerp(V((-.318,-.91,.085)),u)
     g['curl']=tuple(lerp(x,y,u) for x,y in zip(g['curl'],(.326,.098,.181,.273,.391)))
     g['spread']=lerp(g['spread'],2.61,u)
     if 'delay' in g:
      g['thumb']=V(g['thumb']).lerp(V((-.566,-.823,.163)),u)
      g['fingers']=V(g['fingers']).lerp(V((-.353,-.187,-.9)),u)
      g['curl']=tuple(lerp(x,y,z) for x,y,z in zip(g['curl'],(.306,.097,.179,.201,.235),(u,u,u,g['delay'],g['delay'])))
      g['spread']=lerp(g['spread'],1.458,u)
      if 'cord' in sc().get('Variant','').split('+'):
       rest=tuple((3.33-i)*g['spread']-g.get('adduct',0.)*(0,0,0,.044,.278,1.)[i] for i in range(2,6))
       g['fan']=tuple(lerp(x,y,u) for x,y in zip(rest,(3.07,.137,-5.4,-13.11)))
   # Keep an unused arm relaxed even after collision offsets were added.
   # The cap is expressed as a fraction of measured reach. It blends to
   # zero before the fingertips enter a specified point of contact.
   breath=g.get('reserve_bend',0.)
   if breath:
    reach0=goal-start
    length=upper.length+lower.length
    reach1=reach0.length/length
    cap=.9858
    d=reach1-cap
    if reach1>.70:
     length1=reach1-.5*(d+sqrt(d*d+.012**2))
     goal=start+reach0*(lerp(min(1.,reach1),length1,breath)/reach1)
   el,hand=reach(start,goal,pole,upper.length,lower.length)
   if 'stride_arc' in g:
    from cast.locomotion import finish
    start,el,hand,g=finish(self,D,S,g,start,el,hand,upper.length,lower.length)
   if 'release' in g:
    from cast.weightshift import separate
    separate(self,S,g,(hand-el).normalized())
   if g.get('around',0.):
    # Swivel the plane of flexion around the shoulder-wrist line.
    # The hand can stay on its exact path even through the palm contact.
    line=(hand-start).normalized()
    side=(D['Chest'].to_3x3()@X*si).normalized()
    hip=el-start;mid=line*line.dot(hip)
    r=(hip-mid).length
    want=upper.length*(.182+.029*g.get('stillness',0.))
    h=hip.dot(side)-want
    squash=(h+sqrt(h*h+.012**2))*.5
    normal=side-line*line.dot(side)
    if r>1.e-4 and normal.length>1.e-3:
     amount=g['around']*.91
     nx=normal.normalized()
     old=(hip-mid).normalized()
     # Choose the half containing the original elbow. The small factor
     # on a vanishing sine prevents a branch change on near-full reaches.
     across=old-nx*old.dot(nx)
     if across.length>1.e-5:
      u=max(-.972,min(.99998,old.dot(nx)-amount*squash/(r*normal.length)))
      target=(nx*u+across.normalized()*sqrt(1-u*u))
      el=start+mid+r*old.slerp(target,step(across.length,.021,.262)*step(r,.014,.064))
   armrot=swing_twist(upper,el-start,g.get('twist',0))
   lowerrot=swing_twist(lower,hand-el,g.get('turn',0))
   setd('Arm',about(base,start,armrot));setd('Sleeve',about(middle,el,lowerrot))
   if 'rotation' in g:rotation=g['rotation']
   else:
    palm=g.get('fingers',(hand-el).normalized())
    if 'blade_relax' in g:palm=V(palm).lerp((hand-el).normalized(),.38*g['blade_relax'])
    thumb=g.get('thumb',(0,-1,.17))
    rotation=frame2(thumb,palm)@self.palms[S].inverted()
   self.anchors[S]=hand
   self.anchors["Elbow."+S]=el
   setd('Palm',about(wrist,hand,rotation))
   grasp=g.get('curl',.26)
   for fi in range(1,6):
    direction=rotation.copy()
    for ki in range(1,4):
     kn=f'finger{fi}-{ki}';pos=place(kn)
     parent=D[('Palm' if ki==1 else f'finger{fi}-{ki-1}')+'.'+S]
     curl=grasp[fi-1] if isinstance(grasp,(list,tuple)) else grasp
     if fi==1:
      if ki>1 and 'thumb_flex' in g:curl+=g['thumb_flex'][ki-2]
      twist=[26,5,0][ki-1]
      delta=qq(Y,si*twist*curl)@qq(X,-si*(15,15,27)[ki-1]*curl)@qq(Z,(24,21,9)[ki-1]*curl)
     else:
      angle=([57,77,41][ki-1]*curl)*(1+(fi-3)*.032)
      adduct=g.get('adduct',0.)*(0,0,0,.044,.278,1.)[fi]
      sp=g.get('spread',2.2)
      if fi!=2:sp=g.get('shelter',sp)
      sweep=(g['fan'][fi-2] if 'fan' in g else (3.33-fi)*sp-adduct) if ki==1 else 0.
      delta=qq(X,-si*angle)@qq(Z,sweep)
     if fi==1 and ki==1 and 'opposition' in g:
      swing,step_out=g['opposition']
      delta=qq(Y,-si*swing)@qq(Z,step_out)@delta
      if 'palmar_arc' in g:
       delta=qq(X,si*g['palmar_arc'])@delta
     if 'wrap' in g:
      target=g['wrap']@V(WRAP[fi-1][ki-1])
      direction=rotation@swing_twist(self.j1(kn+'.'+S)-pos,rotation.inverted()@target)
     elif fi==1 and g.get('grip'):
      ray=V(((.49,.65,-si*.56),(-.08,.69,-si*.73),(-.89,.46,si*.11))[ki-1])
      target=rotation@self.palms[S]@ray
      direction=swing_twist(self.j1(kn+'.'+S)-pos,target)
     elif g.get('grip'):
      tilt=(.19,.105,-.03,-.138)[fi-2] if ki==1 else (0.,.021,.04,.08)[fi-2]
      ray=V(((-tilt,(.347,.274,.365,.65)[fi-2],-si*.93),(-.095,-.81,-si*(.59 if fi<5 else .71)),(-.11,-.92,si*(.333 if fi<5 else -.105)))[ki-1])
      direction=swing_twist(self.j1(kn+'.'+S)-pos,rotation@self.palms[S]@ray)
     else:direction=direction@self.palms[S]@delta@self.palms[S].inverted()
     setd(kn,about(pos,parent@pos,direction))
   # Legs • ankle location targets with flexible toe pitch
   cfg=legs.get(S,{}) if legs else {}
   thigh=place('upperleg01');knee=place('lowerleg01');ankle=place('foot')
   high=D['Base']@thigh
   dest=V(cfg.get('at',(si*H*.071,-.009*H,ankle.z+.015*H)))
   up=knee-thigh;dn=ankle-knee
   kn,foot=reach(high,dest,V(cfg.get('pole',(si*.148,-1,0))),up.length,dn.length)
   self.anchors['Boot.'+S]=foot;self.anchors['Knee.'+S]=kn
   legrot=cfg.get('thigh',swing_twist(up,kn-high))
   setd('Thigh',about(thigh,high,legrot))
   setd('Shin',about(knee,kn,swing_twist(dn,foot-kn)))
   setd('Boot',about(ankle,foot,euler(cfg.get('angle',(0,0,si*5)))))
   drape=(folds or {}).get(S,(0,0,0))
   setd('Fold',about(thigh,high,base_rot@euler(drape)))
  if self.edition==4:
   for si,S in SIDES:D['Suspender.'+S]=D['Base']
  D['Prop']=M.Identity(4) if prop is None else prop
  return D
 def pose(self,f,root=None,yaw=None,express=None,**kwargs):
  D=self.solve(**kwargs)
  for pattern in getattr(self,'patterns',[]):pattern.capture(f,D)
  if hasattr(self,'pendant_path'):
   from cast.jeweller import place
   self.pendant_path[f]=place(self,D,root,yaw)
  if root is not None:key(self.root,'location',f,root)
  if yaw is not None:key(self.root,'rotation_euler',f,(0,0,rad(yaw)))
  if express is not None:self.expression(f,express)
  for name,F in D.items():
   parent=self.parents[name]
   pb=self.armature.pose.bones[name]
   local=(D[parent].inverted()@F if parent else F)
   m=self.bones[name];q=m.inverted()@local@m
   p=q.to_translation();r=q.to_quaternion().normalized()
   if name in self.previous and self.previous[name].dot(r)<0:r.negate()
   self.previous[name]=r
   key(pb,'rotation_quaternion',f,r)
   key(pb,'location',f,p)
  return D
 def local(self,point):return rot(-rad(self.yaw))@(V(point)-self.p)
 def facing(self,point,z=.93):
  v=self.local(point)-V((0,-.04*self.H,z*self.H));return (-math.degrees(atan2(v.z,hypot(v.x,v.y))),0,math.degrees(atan2(v.x,-v.y)))
 def plan(self,fun,every=4,extra=()):
  if self.edition==7 and 'strand' in sc().get('Variant','').split('+'):
   from atelier.sounding import hydra
   hydra(self)
  if every==2 and 'plant' in sc().get('Variant','').split('+'):every=1
  frames=sorted(set(list(range(1,sc().frame_end+1,every))+[1,sc().frame_end]+list(extra)))
  if (('roundel' in sc().get('Variant','').split('+') and self.edition in (14,15,4)) or
      ('baton' in sc().get('Variant','').split('+') and self.edition==8)):
   from cast.locomotion import continuity
   plan=[(f,fun((f-1)/max(1,sc().frame_end-1),f)) for f in frames]
   continuity(self,plan)
   for f,spec in plan:self.pose(f,**spec)
  else:
   for f in frames:
    t=(f-1)/max(1,sc().frame_end-1)
    spec=fun(t,f)
    self.pose(f,**spec)
  if hasattr(self,'patterns'):
   from atelier.ease import resolve
   resolve(self)
  return self
def sine(t,phase=0):return sin(t*tau+phase)
def idle(a,look=0,relax=.6,pitch=3,phase=None,arms=None,**kw):
 if phase is None:phase=a.rng.random()*tau
 def fn(t,f):
  s=(f-1)/24
  breath=sine(.23*s,phase)
  g=look+relax*1.8*sine(s*.27,phase+.4)
  return dict(arms=arms,head=(pitch+.7*relax*breath,relax*.74*sine(s*.19,phase),g),chest=(.85+breath*.59*relax,0,0),gaze=(0,1.45*sine(.26*s,phase)),**kw)
 return a.plan(fn,9)

