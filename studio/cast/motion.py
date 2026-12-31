"""Character blocking, gaze cues, pressure transfer and planted locomotion. Distances in metres."""
from cast.rig import *
def blend3(a,b,f):return tuple(V(a).lerp(V(b),sat(f)))
def patch(x,y,w):
 if isinstance(x,dict):
  z={k:(patch(x[k],y[k],w) if k in x and k in y else x.get(k,y.get(k))) for k in x.keys()|y.keys()}
  if 'stride_arc' in x and 'at' in y and 'phrase' in sc().get('Variant','').split('+'):
   z['acting']=max(z.get('acting',0.),w)
  return z
 if isinstance(x,(tuple,list,V)):return tuple(lerp(k,j,w) for k,j in zip(x,y))
 if isinstance(x,Q):return x.slerp(y,w)
 return lerp(x,y,w)
def cue(f,keys,ease=True):
 if f<=keys[0][0]:return keys[0][1]
 for (a,x),(b,y) in zip(keys,keys[1:]):
  if f<=b:
   k=(f-a)/max(.00001,b-a)
   return patch(x,y,smooth(k) if ease else k)
 return keys[-1][1]
def pulse(f,t,width=4):return (1-step(abs(f-t),0,width))
def facecue(f,blinks=(),smile=.04,brow=0.,squint=.055,part=0.,lip=0.):
 return dict(blink=max([0.]+[(step(f,n-2,n)*step(f,n+3.4,n)) for n in blinks]),smile=smile,brow=brow,squint=squint,part=part,lip=lip)
def blinkkeys(blinks):return [p+k for p in blinks for k in (-2,0,1,3,5)]
def rest_arms(a,lean=0,across=False):
 h=a.H
 if 'readers' in sc().get('Variant','').split('+'):
  if across and a.name in ('Dari','Una'):
   # Hold the sleeves above the bookseller's belt. One hand crosses
   # in front of the other, under the elbows rather than into the sash.
   return {S:dict(at=V((.059*s,-.189-.017*s,.654+.012*s))*h,pole=(s*.74,.43,-1.),fingers=(-s,-.17,.119*s),thumb=(-.04*s,-.21,1),curl=(.297,.165,.224,.269,.327)) for s,S in SIDES}
  if a.name in ('Tisse','Ilu'):
   return {S:dict(at=V((s*.164,-.134-.008*s,.563+.014*s))*h,pole=(s*.74,.497,-.621),fingers=(.028*s,-.37,-1.),thumb=(.11*s,-1,.05),curl=(.172,.21,.269,.28,.326)) for s,S in SIDES}
 if across:
  return {S:dict(at=V((.049*s,-.151-.021*s,.587+.009*s))*h,pole=(s*.8,.6,-1),fingers=(-s,-.23,.27*s),thumb=(0.,-.18,1),curl=(.42,.16,.18,.25,.32)) for s,S in SIDES}
 return {S:dict(at=V((s*.173,-.089-lean*.065,.510+lean*.026))*h,pole=(s*.45,1,-.45),fingers=(.067*s,-.24-lean*.57,-1.),thumb=(.12*s,-1,.05),curl=(.166,.165,.196,.23,.29)) for s,S in SIDES}
def quiet(a,look=0,pitch=2,relax=1,blinks=None,across=False,arms=None,phase=None,ground=.01,acting=None,extra=(),every=5,**extraargs):
 H=a.H;R=a.rng
 if phase is None:phase=R.random()*tau
 if blinks is None:blinks=[R.randint(25,100)]
 if arms is None:arms=rest_arms(a,0,across)
 def fn(t,f):
  s=(f-1)/24;u=sine(.261*s,phase);w=sine(.12*s,phase+1.04)
  q=dict(arms=arms,head=(pitch+.46*u*relax,.815*relax*w,look+1.1*w*relax),hip=(0,.53*w*relax,0),pelvis=V((.004*w*relax,0,ground+.0004*u*relax))*H,chest=(.41*u*relax,-.55*w*relax,.64*w*relax),gaze=(.41*w,1.2*u),express=facecue(f,blinks),**extraargs)
  if acting:acting(q,t,f)
  return q
 a.plan(fn,every,blinkkeys(blinks)+list(extra))
 return a
def ground_foot(a,side,base,pitch,yaw=0):
 H=a.H
 w=a.j0('foot.'+side);z=w.z+.015*H
 # Heel and toe each rotate about the contact patch, including local sole thickness.
 r=euler((pitch,0,yaw))
 ref=V((0,-.121 if pitch>0 else .032,0.002 if pitch>0 else 0.))*H
 line='meridian' in sc().get('Variant','').split('+') and a.edition in (12,17,18,19,20,21,25,26)
 if 'footfall' in sc().get('Variant','').split('+'):line=True
 if line:
  # True support on the joined heel / forefoot profile. This also keeps
  # the small horizontal roll about the ankle continuous between pivots.
  arc=[(-.122,.002),(-.02,0.),(.032,0.),(.031,.002)]
  y0,z0=min(arc,key=lambda u:u[0]*sin(rad(pitch))+u[1]*cos(rad(pitch)))
  ref=V((0.,y0,z0))*H
 if a.edition in (27,28,29,30):
  # Contact patch measured on the rolling sole of the service boot.
  arc=[(-227.,12.),(-224.,8.),(-216.,5.),(-196.,1.62),(-178.,0.),(62.,0.),(72.,3.),(76.,9.)]
  y0,z0=min(arc,key=lambda u:u[0]*sin(rad(pitch))+u[1]*cos(rad(pitch)))
  ref=V((0.,y0,z0))*.001
 q=V(base)+qq(Z,yaw)@ref+r@(Z*z-ref)
 if line or a.edition in (27,28,29,30):q.z-=ref.z
 return dict(at=q,angle=(pitch,0,yaw))
def eased_distance(f,interval,speed,feather):
 # Integral of a cosine ramp. The path can be sampled at future stance times.
 begin,end=interval
 if end is not None and begin is not None:feather=min(feather,(end-begin)*.5)
 def g(x):
  if x<=0:return 0.
  if x>=feather:return x-.5*feather
  return .5*(x-feather/pi*sin(pi*x/feather))
 d=f if begin is None else g(f-begin)
 if end is not None:d-=g(f-end+feather)
 return speed/24*d
class Steps:
 def __init__(self,a,speed=None,stepframes=None,phase=None,start=None,stop=None,ease=13,turn=0,sway=1,ground=None):
  self.a=a;self.H=H=a.H
  if stepframes is None:stepframes=13.7 if not a.child else 11.45
  if speed is None:speed=(.283*H)*24/stepframes
  self.T=stepframes;self.v=speed;self.f0=phase if phase is not None else a.rng.random()*2*stepframes
  self.start=start;self.stop=stop;self.ease=ease;self.turn=turn;self.sway=sway
  self.ground=ground
  opts=sc().get('Variant','').split('+')
  self.even=ground is None and ('level' in opts or (a.edition==12 and 'slipper' in opts))
  self.roll=self.even and 'roll' in opts
  self.weight_transfer=self.roll and 'grounded' in opts
  self.footfall=self.weight_transfer and 'footfall' in opts
  self.wait_on_mark=self.footfall and 'atrest' in opts
  self.pickup=self.footfall and 'prestep' in opts
  self.vertical=None
  self.base=eased_distance(1,(start,stop),speed,ease)
 def path(self,f):
  d=eased_distance(f,(self.start,self.stop),self.v,self.ease)-self.base
  if abs(self.turn)<.0001:return V((0,-d,0)),0.
  r=1/rad(self.turn)
  return V((r*(1-cos(d/r)),-r*sin(d/r),0)),math.degrees(d/r)
 def planted(self,f,si):
  H=self.H;T=self.T
  # foot anchor near the centre of stance
  sample=f+T*(.49720 if self.footfall else .49)
  if self.wait_on_mark:
   # A short cosine lead-in or run-out can leave a second landing a few
   # centimetres from a stationary heel. Keep that foot on the last real
   # footprint. A small stagger reads better than a slide or a tap in place.
   if self.start is not None and sample<self.start:
    start=sample+2*T*math.ceil((self.start-sample)/(2*T))
    if (self.path(start)[0]-self.path(self.start)[0]).length<.049*H:sample=start
   if self.stop is not None and sample>self.stop:
    end=sample-2*T*math.ceil((sample-self.stop)/(2*T))
    if (self.path(end)[0]-self.path(self.stop)[0]).length<.049*H:sample=end
  p,w=self.path(sample)
  p+=qq(Z,w)@V((si*.054*H,-.006*H,0))
  if self.ground:p.z=self.ground(p.x,p.y)
  return p,w
 def feet(self,f,pos,yaw):
  H=self.H;T=self.T;legs={}
  local=qq(Z,-yaw)
  for si,S in SIDES:
   t=((f-self.f0)/T-(1 if si<0 else 0))%2
   c=f-t*T
   p,r=self.planted(c,si);n,u=self.planted(c+2*T,si)
   delta=sat((n-p).length/(.502*H))
   prev0,_=self.planted(c-2*T,si)
   prior=sat((p-prev0).length/(.502*H))
   if self.roll:
    from cast.roll import shoe
    pitch,lift,w=shoe(t,prior,delta,self.footfall)
    if self.pickup and delta<.52:
     # On the short first or last step the boot is still a full-size
     # boot. Lift the toe early instead of scaling clearance all the
     # way down to the distance of the shuffle. Keep the strike clock.
     pickup=step(delta,.008,.061)*step(delta,.512,.106)
     lift+=.00321*pickup*step(t,1.148,1.294)*step(t,1.976,1.881)
    target=p.lerp(n,w)
    target.z+=lift*H
    rot=lerp(r,u,w)
   elif self.even:
    # Flat deck. Roll to the toe before the heel lifts, then pass near
    # the floor at mid-swing. Keep step timing and both footprint anchors.
    release=1.135
    if t<release:
     pitch=-6.2*(1.-step(t,.0,.21))*prior+21.9*step(t,.798,release)*delta
     target=p;rot=r
    else:
     q=(t-release)/(2.-release)
     w=smooth(q);target=p.lerp(n,w)
     pitch=(21.9+6.57*step(q,.016,.225)-34.67*step(q,.191,.806))*delta
     drift=.0061+.0079*step(q,.668,.181)+.012*step(q,.565,.827)
     target.z+=sin(pi*q)**1.28*drift*H*delta
     rot=lerp(r,u,w)
   elif t<1.174:
    gain=step(t,.85,1.174)
    pitch=-6.2*(1-step(t,0,.20))*prior+16.8*gain*delta
    target=p;rot=r
   else:
    q=(t-1.174)/.826
    w=smooth(q)
    target=p.lerp(n,w)
    lift=sin(pi*q)**1.23*(.061-.015*q)*H*delta
    if 'carpet' in sc().get('Variant','').split('+') and self.a.edition in (2,9):
     # A short toe release. Recover the sole close to the floor and
     # lead with the heel as the next step reaches the brass line.
     lift*=.326+.118*step(q,.68,.19)
     pitch=(16.8+3.3*step(q,0,.217)-26.3*step(q,.156,.833))*delta
    else:pitch=(16.8+10.5*step(q,0,.31)-33.5*step(q,.34,.914))*delta
    target.z+=lift
    rot=lerp(r,u,w)
   foot=ground_foot(self.a,S,local@(target-pos),pitch,rot-yaw+si*4.2)
   foot['pole']=(si*.126,-1,0)
   legs[S]=foot
  return legs
 def _stride(self,f):
  a=self.a;H=self.H;T=self.T;t=(f-self.f0)/T
  p,r=self.path(f)
  root=a.p+qq(Z,a.yaw)@p
  legs=self.feet(f,p,r)
  amp=sat((self.path(f+T*.77)[0]-self.path(f-T*.77)[0]).length/(.398*H))
  u=cos(t*pi-.286);w=sin(t*pi-.197)
  # Slip-free stance at changing stride lengths, side shift peaks over supporting leg.
  x=.016*w*amp
  z=.0105+amp*(-.0065-.0087*cos((t-.155)*tau))
  y=-.003*amp
  if self.roll:z=.0105+amp*(-.00267-.00576*cos((t-.116)*tau))
  if self.footfall:z=.0105+amp*(-.0064-.006852*cos((t-.13827)*tau))
  center=V((x,y,z))*H
  # Lower pelvis just enough that both IK targets stay within reach.
  hip=(.68*amp,-2.66*w*amp,-3.8*u*amp)
  for si,S in SIDES:
   q,k,d=[a.j0(n+'.'+S) for n in ('upperleg01','lowerleg01','foot')]
   h=a.HP+euler(hip)@(q-a.HP)+center
   reach=(q-k).length+(d-k).length-.0019
   goal=legs[S]['at']
   maxz=sqrt(max(0,reach*reach-(h.x-goal.x)**2-(h.y-goal.y)**2))+goal.z
   d=maxz-h.z
   if a.edition and 'glide' in sc().get('Variant','').split('+'):
    center.z+=.5*(d-sqrt(d*d+.0098**2))
   else:center.z+=min(0,d)
  return root,r,legs,amp,u,w,x,hip,center
 def __call__(self,f):
  a=self.a;H=self.H;T=self.T;t=(f-self.f0)/T
  root,r,legs,amp,u,w,x,hip,center=self._stride(f)
  if self.weight_transfer:
   if self.vertical is None:
    from cast.roll import transfer
    # Work through a stride on either side of the shot. A cut must
    # not introduce its own braking or lifting motion.
    frames=range(-17,sc().frame_end+20)
    values=[self._stride(j)[-1].z for j in frames]
    smooth_height=transfer(values,T,relief=1.022 if self.footfall else 1.62)
    self.vertical=dict(zip(frames,smooth_height))
   i=floor(f)
   if i in self.vertical and i+1 in self.vertical:
    center.z=min(center.z,lerp(self.vertical[i],self.vertical[i+1],f-i))
  chest=(1.26*amp,3.08*w*amp,7.81*u*amp*self.sway)
  from cast.locomotion import enabled,contribution
  free=enabled(a)
  arms={};folds={}
  for si,S in SIDES:
   v=si*amp*cos(t*pi-.41)
   l=sin(t*pi-.54)*si*amp
   start=a.j0('upperarm01.'+S);el=a.j0('lowerarm01.'+S);hand=a.j0('wrist.'+S)
   origin=a.HP+center+euler(hip)@(a.j0('spine03')-a.HP)+euler(hip)@euler(chest)@(start-a.j0('spine03'))
   reach=(el-start).length+(hand-el).length
   radial=.187-.025*step(-v,.13,.82) if a.suit in ('vigil','envoy','archive','rest','chair','elder','iris','field') else .182-.015*step(-v,.23,.83)
   if a.name in ('Oren','Eran','Issa','Nalo','Suvi','Vela'):
    radial=.194-.022*step(-v,-.11,.93)
   q=V((si*radial+x,-.097+.098*v*self.sway,.49))*H
   q=origin+(q-origin).normalized()*reach*(.976-.036*step(-v,-.3,.95))
   if a.name in ('Oren','Eran','Issa','Nalo','Suvi','Vela'):
    q.x+=si*H*(.0083+.0143*step(v,-.68,.476))
   arms[S]=dict(at=q,pole=(.38*si,.77,-.56),fingers=(si*.062,-.327+.27*v,-1),thumb=(si*.11,-1,.22),curl=(.19,.159,.224,.247,.29))
   if free:contribution(a,arms[S],S,t*pi,amp,self.sway,f)
   # folds stay clear of the leading knee and trail the recovering foot
   lead=si*cos(pi*t+.32)
   rise=si*sin(pi*t+.44)
   poke=max(0,lead-.44*rise)
   folds[S]=(-2.4-amp*(2+11*poke),-.35*si*w*amp,.62*l)
  return dict(root=root,yaw=a.yaw+r,arms=arms,legs=legs,pelvis=center,hip=hip,chest=chest,head=(1.1,-.52*w,-3.25*u*amp),hem=amp*(4.25+1.87*sin(t*tau-1.2)),folds=folds)
def walk(a,look=0,pitch=1.1,blinks=None,across=False,acting=None,extra=(),every=2,**kwargs):
 steps=Steps(a,**kwargs)
 if blinks is None:blinks=[a.rng.randint(20,103)]
 def fn(t,f):
  q=steps(f)
  x,y,z=q['head']
  q['head']=(x+pitch,y,z+look)
  q['gaze']=(-.5,.76*sin(t*tau))
  q['express']=facecue(f,blinks,smile=.043)
  if across:
   arms=rest_arms(a,across=True)
   for S in arms:arms[S]['at']+=q['pelvis']
   q['arms']=arms
  if acting:acting(q,t,f)
  return q
 a.plan(fn,every=every,extra=blinkkeys(blinks)+list(extra));a.steps=steps
 return a

def fingertip(a,s,target,fingers=(0,-1,-.2),thumb=None,which=2,curl=None,pole=None,pad=0,**kwargs):
 """Reverse the FK finger chain at a given articulation, then place the wrist by IK."""
 si=1 if s=='L' else -1
 cfg=dict(fingers=fingers,thumb=thumb if thumb is not None else (-si,0,0),pole=pole or (.71*si,.57,-.67),curl=curl if curl is not None else (.224,.025,.316,.40,.49),spread=.92,**kwargs)
 probe=a.solve(arms={s:cfg})
 kn='finger%d-3.%s'%(which,s)
 off=probe[kn]@a.j1(kn)-a.anchors[s]
 cfg['at']=V(target)-off+Z*pad
 return cfg
def reach_error(a,pose,frame,side='R',finger=2,spot=None):
 control={k:v for k,v in pose.items() if k not in ('express','root','yaw')}
 D=a.solve(**control)
 delta=a.anchors[side]-V(control['arms'][side]['at'])
 kn='finger%d-3.%s'%(finger,side)
 tip=D[kn]@a.j1(kn)
 tip_world=V(pose.get('root',a.p))+qq(Z,pose.get('yaw',a.yaw))@tip
 print('CONTACT',a.name,frame,side,'wrist mm',round(1000*delta.length,3),'tip',tuple(round(v,4) for v in tip_world),'delta mm',None if spot is None else round(1000*(tip_world-V(spot)).length,3),flush=True)
 return tip_world

