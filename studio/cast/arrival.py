"""Returning party with measured tread positions. A two-step salute, an unhurried handover."""
from sets.north import *
from math import exp
from cast.props import *
from cast.field import journey
class Ascent(Steps):
 def __init__(self,a,j0,T,phase):
  self.j0=j0
  super().__init__(a,speed=D*24/T,stepframes=T,phase=phase,sway=.803)
 def path(self,f):
  t=(f-self.f0)/self.T;j=floor(t)+self.j0;q=t-floor(t)
  # Transfer weight onto the high foot, then compress before the next one.
  z=level(j-1)+(level(j)-level(j-1))*step(q,.038,.92)
  y=Y0+D*(t+self.j0+.306-.454-.016*sin(t*tau))
  return V((0,-y,z)),0.
 def feet(self,f,pos,yaw):
  t=(f-self.f0)/self.T;legs={}
  for si,S in SIDES:
   e=(t-(1 if si<0 else 0))%2
   j=self.j0+round(t-e);start=level(j);end=level(j+2);mid=level(j+1)
   y=Y0+(j+.307)*D
   if e<=1.068:
    h=start
    pitch=step(e,.688,1.083)*23.7-3.87*step(e,.238,0)
   else:
    q=(e-1.068)/.932
    # Dorsiflex before clearing the edge, bring the ball over the nosing and transfer.
    y+=2*D*step(q,.128,.963)
    h=start+(mid-start)*step(q,0,.275)+(end-mid)*step(q,.185,.566)
    h+=sin(q*pi)**1.144*(.106-.016*q)
    pitch=23.7+5.3*step(q,0,.163)-32.87*step(q,.136,.784)
   loc=V((self.H*.057*si,-y,h))-pos
   leg=ground_foot(self.a,S,loc,pitch,2.35*si)
   # The sole has a 2 ‰ toe bevel. Correct for the tiny lift as the heel rolls over the front.
   if pitch>0:
    R=rad(pitch)
    foot=min(.002-.016*sin(R)-.002*cos(R)+.121*sin(R),.002-.001*sin(R),.002-.002*sin(R)+.003*cos(R))
    leg['at'].z-=self.H*foot
   leg['pole']=(.124*si,-1,.071)
   legs[S]=leg
  return legs
 def __call__(self,f):
  q=super().__call__(f)
  t=(f-self.f0)/self.T;h=self.a.H
  x,y,z=q['chest']
  q['chest']=(x+5.786+.815*cos(t*tau),y*.79,z*.711)
  q['pelvis'].z-=.0127
  q['pelvis'].y-=.017
  q['head']=(-7.77+.886*cos(tau*t),-.994*sin(pi*t),4.3*sin(1.87*t))
  q['hem']=7.79+2.41*sin(tau*t-.86)
  for si,S in SIDES:
   q['arms'][S]['at'].y-=.063;q['arms'][S]['at'].z+=.026
   if self.a.edition==15 and si>0:q['arms'][S]['at'].x+=.039*step(t%2.,.074,.612)*step(t%2.,1.66,1.16)+.037*exp(-(((t-.762)%2.-1.)/.242)**2)
   z,r,k=q['folds'][S]
   q['folds'][S]=(z-8.,r,k)
  return q
ASCEND=[('Oren',-1.013,23,14.832,6.11),('Eran',1.221,22,14.249,3.828),('Issa',.171,19,13.984,9.893),('Nalo',2.761,17,13.457,7.314)]
def cast_one(n,co,x,y,lod=1):
 return journey(Actor(n,co,(x,y,0),180,suit='page' if n=='Nalo' else None,lod=lod))

def onstairs(co):
 for n,x,j,T,p in ASCEND:
  a=cast_one(n,co,x,0,1)
  if 'pace' in sc().get('Variant','').split('+'):
   # The leaders have climbed together. The two behind split the next
   # pair of footfalls. Offset the starting tread with the half cycle
   # to hold their places on the flight and keep the weight transfer.
   if n=='Issa':j+=1;p=T+11.98
   if n=='Nalo':j+=1;p=T+3.426
  stride=Ascent(a,j,T,p)
  def action(t,f):
   q=stride(f);pitch,roll,yaw=q['head']
   if n=='Eran':yaw+=16.2*step(f,12,43)*step(f,82,51)
   if n=='Oren':yaw-=15.66*step(f,35,61)*step(f,93,71)
   if n=='Issa':pitch-=11.362*step(f,56,98)
   q['head']=(pitch,roll,yaw);return q
  a.plan(action,every=1)
def stagger(scene):
 # The two following walkers come off the stairs on different paths.
 # At the door the apprentice stays between the mentors. The other
 # walker passes behind the sentry and continues into the far aisle.
 offsets={'Issa':.434, 'Nalo':2.619}
 for name,dx in offsets.items():
  pivot=scene.objects[name+' / blocking']
  if pivot.parent is not None or pivot.delta_location.length>1e-6:raise ValueError(name)
  pivot.delta_location.x=dx
 return offsets

def openhands(co):
 # After the second landing the leaders compress briefly to give the guard space.
 for i,(n,x,y0,speed,phase) in enumerate([('Oren',-.739,-5.176,1.037,8.833),('Eran',.673,-5.597,1.132,14.77),('Issa',-.267,-7.034,1.188,2.32),('Nalo',1.074,-7.896,1.109,9.847)]):
  a=cast_one(n,co,x,y0,0 if i<3 else 1)
  def action(q,t,f):
   pitch,roll,turn=q['head']
   s=1 if i%2==0 else -1
   gesture=step(f,16+i*12,43+i*12)*step(f,84+i*9,52+i*9)
   salute=pulse(f,51+i*11,14+2*i)
   q['head']=(pitch+8.37*salute-1.52,roll+.882*gesture,turn+s*(24.8*gesture-3.111))
   q['gaze']=(1.,s*6.8*gesture)
   if n=='Issa':
    q['arms']['L']['at']+=V((.026,-.116,.061))*gesture
    if 'stride_arc' in q['arms']['L']:q['arms']['L']['acting']=.82*gesture
   q['express']=facecue(f,[34+13*i],smile=.02+.11*gesture,squint=.13*gesture)
  walk(a,stepframes=13.119+i*.293,speed=speed,phase=phase,blinks=[34+13*i],acting=action)

def vigilance(a,side,close=True,period=None):
 # One deliberate step back and to the side. Plant first, clear the lane, then let the skirt follow.
 si=side
 H=a.H
 S='L' if side>0 else 'R'
 delta=V((.302*si,.262,0)) if a.edition==16 else V((.507*si,.172,0))
 offset=0 if si>0 else 14
 def act(t,f):
  if period is not None:t=(f-1)/(period-1)
  f=f-offset if close else -80
  q=step(f,19,55)
  sway=pulse(f,23,9)-pulse(f,44,11)
  turn=step(f,4,28)*step(f,105,72)
  nod=pulse(f,56,15) if si>0 else pulse(f,50,13)
  root=a.p+qq(Z,a.yaw)@(q*delta)
  yaw=a.yaw-11.36*si*turn
  base=qq(Z,a.yaw-yaw)
  legs={}
  for k,F in SIDES:
   lead=(k==si)
   t0=step(f,19,37) if lead else step(f,38,55)
   foot=V((k*.059*H,(-.023 if lead else .024)*H,0))+delta*t0
   foot.z+=(.058 if a.edition==16 else .081)*sin(pi*t0)
   legs[F]=ground_foot(a,F,base@(foot-q*delta),2.*sin(t0*tau),k*6.2+a.yaw-yaw-8.67*si*t0)
   legs[F]['pole']=(k*.248,-1,0)
  pelvis=V((-si*.028*sway,-.006*nod,-.046*sin(pi*q)-.011*pulse(f,28,16)+.0015*sin(t*6.2)))
  if a.edition==16:pelvis.z+=.022*sin(pi*q)
  qh=step(f,6,33)
  chest=(1.53*nod+.41*sin(7*t+si),si*1.227*sway,si*3.772*turn)
  aa=cue(f,[(0,22.),(42,38.),(66,43.),(88,54.),(120,32.)])
  hel=(1.417+13.41*nod+.677*sin(3*t),si*1.174*nod,-si*(aa-(21. if si>0 else 14.)))
  if not close and 'watchman' in sc().get('Variant','').split('+'):
   hel=(3.04+.916*sin(4.6*t),.86,18.21-11.471*step(t,.113,.537))
  if a.style.get('parade'):
   hel=(.51+2.623*pulse(t,.668,.173),.71*sin(t*6.),-12.91*step(t,.168,.727))
  grip=(si*(.346+.011*turn),-.303+.008*nod,1.076+.046*turn-.051*sin(pi*q)+.01*nod)
  axis=(si*(.399-.069*qh),.19+.073*turn,1.)
  chime=a.edition==16
  if chime:
   hel=(hel[0]-5.44*nod,hel[1],hel[2]);grip=V(grip)+V((.031*si,-.016,.012))
  if chime and 'baldric' in sc().get('Variant','').split('+'):
   from cast.threshold import sentry
   prop=sentry(a,si,S,grip,axis,turn)
  elif a.style.get('grasp'):
   prop=hold(a,grip,axis,qq(Z,44.*si)@(-Y),s=S,pole=(.427*si if chime else -.293*si,.327,-.887))
  else:prop=hold(a,grip,axis,s=S)
  other='R' if si>0 else 'L'
  prop['arms'][other]=dict(at=(-si*.198,-.272-.015*turn,1.011+.038*turn-.052*sin(pi*q)),pole=(-.581*si,.889,-.637),fingers=(.793*si,-.163,-.516),thumb=(.467*si,.091,.72),curl=(.232,.165,.194,.214,.257))
  if chime:
   free=prop['arms'][other];free['pole']=(-.929*si,.694,-.49)
   free['at']=V(free['at'])+V((-.039*si,-.053,0.))
  hem=.51+5.9*pulse(f,38,19)+1.14*pulse(f,61,11)
  folds={F:(-2.13-4.8*pulse(f,34 if k==si else 49,18),si*(-5.68*pulse(f,32,17)+3.63*pulse(f,55,18)-.78*pulse(f,72,15)),2.61*k*sway) for k,F in SIDES}
  pose=dict(root=root,yaw=yaw,pelvis=pelvis,hip=(0,-2.17*si*sway,-2.634*si*turn),chest=chest,head=hel,arms=prop['arms'],prop=prop['prop'],hem=hem,folds=folds,legs=legs)
  if a.style.get('grasp'):
   from cast.flex import release
   g=pose['arms'][other]
   g['at']=V(g['at'])+V((-.019*si,-.029 if si>0 else -.003,-.019))*(.731+.269*turn)
   g['curl']=tuple(i+.067*nod+.062 for i in g['curl'])
   if chime and close and 'accord' in sc().get('Variant','').split('+'):
    # Fingers first come to the sternum, then the hand opens to the inner hall.
    bow=step(f,16,43)*step(f,88,60)
    send=step(f,54,81)*step(f,121,99)
    b0=V((-si*.292,-.271,.995))
    g['at']=b0.lerp(V((-si*.126,-.326,1.299)),bow).lerp(V((-si*.422,-.321,1.147)),send)
    g['at'].y-=.071*sin(pi*bow)
    g['pole']=(-si*.674,.321,-.892)
    g['fingers']=blend3(blend3((.102*si,-.243,-1.),(.813*si,-.247,.496),bow),(-si*.421,-.928,.033),send)
    g['thumb']=blend3(blend3((.026*si,-.996,.311),(-si*.26,-.481,.852),bow),(-si*.882,.393,.462),send)
    g['curl']=tuple(lerp(u,v,max(bow,send)) for u,v in zip((.268,.245,.328,.366,.401),(.242,.111,.168,.227,.337)))
    g['spread']=.591+.536*send
    if si>0:pose['head']=(hel[0],hel[1],hel[2]+13.*step(f,21,55)-3.*step(f,87,113))
   if chime and 'threshold' in sc().get('Variant','').split('+'):
    from cast.threshold import greet
    greet(a,pose,si,f,close)
   release(a,pose,.876,14.,[other])
  elif chime and not close and 'threshold' in sc().get('Variant','').split('+'):
   from cast.threshold import greet
   from cast.flex import release
   greet(a,pose,si,f,close)
   release(a,pose,.876,14.,[other])
  return pose
 a.plan(act,every=1 if a.style.get('grasp') else 2 if close else 10)
 if a.style.get('grasp'):
  from cast.pressure import fitwrap
  fitwrap(a,sides=((si,S),))
 return act
def returnees(a,h):
 co=collection('16   /   Back from the front')
 if 'empty' in a.variant:return
 if a.shot=='S03':onstairs(co)
 else:openhands(co)
 for s in [-1,1]:
  n='Bari' if s>0 else 'Kesen'
  matched='guardseam' in a.variant
  g=Actor(n,co,(s*2.134,-2.115-.386*s,0),-s*(8.633 if s>0 else 17.),lod=0 if a.shot=='S04' else 1 if matched else 2,suit='vigil',prop='pike',grasp=matched or (a.shot=='S04' and 'sentinel' in a.variant))
  vigilance(g,s,a.shot=='S04')
 # Several people on the far landings link the two aisles.
 for i,(n,x,y,w,speed) in enumerate([('Salme',-6.424,-5.331,151,.638),('Suvi',6.313,-3.914,32,.811)]):
  g=Actor(n,co,(x,y,0),w,lod=2)
  def respond(q,t,f):
   if 'sentinel' not in a.variant:return
   from cast.flex import release
   for s,S in SIDES:
    q['arms'][S]['at']+=V((.008*s,-.068,-.004*s))
   release(g,q,.69,20.)
  walk(g,speed=speed,stepframes=15.69,phase=7.41*i+3,stop=82 if i else None,across=True,acting=respond)

