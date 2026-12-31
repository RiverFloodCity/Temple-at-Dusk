"""A crewman boards the Nu. Every advance lands on one metal tread.
Local axes of the ship: facing -Y, the stair rises towards the pressure cabin.
"""
from cast.motion import *
from sets.fleet import HIGH,BRIDGE,RUN,BEARING,ANCHOR
from dataclasses import replace
from atelier.register import record

D=RUN/11
def transfer():
 return 'climb' in sc().get('Variant','').split('+')
T=14.635
START=-18.6

def hear():
 return 'whistle' in sc().get('Variant','').split('+')

def ascend():
 return 'porter' in sc().get('Variant','').split('+')

def mark(j):
 # Centre the flat part of the service boot, allowing for the toes projecting
 # 227 mm past the ankle. Ribbed anti-slip strips stand 3 mm above the plate.
 y=(j-.688)*D
 h=0. if j<=0 else HIGH*min(j,11)/11+(.00306 if j<=11 else .00461)
 return y,h

class Treadway(Steps):
 def __init__(self,a):
  super().__init__(a,speed=24.*D/T,stepframes=T,phase=START,sway=.734)
 def path(self,f):
  t=(f-self.f0)/self.T
  j=floor(t);q=t-j
  d=(t-.688-.528-.014*sin(tau*(q-.194)))*D
  # Most of the rise comes after the heel passes the riser. A little of
  # it carries across the next step. Never lower both heels together.
  _,z0=mark(j-1);_,z1=mark(j)
  z=lerp(z0,z1,.53*q+.47*step(q,.073,1.))
  if transfer():
   # Lift the hips while the leading boot is still flat. Blend across
   # adjacent treads instead of adding a fixed offset when the climb ends.
   _,z2=mark(j+1)
   lead=.396
   if hear():
    lead-=.044*pow(.5+.5*cos(tau*(q-.809)),3)
   z+=lead*lerp(z1-z0,z2-z1,step(q,.22,.985))
  return V((0.,-d,z)),0.
 def feet(self,f,pos,yaw):
  t=(f-self.f0)/self.T;legs={}
  for si,S in SIDES:
   e=(t-(1 if si<0 else 0))%2
   j=round(t-e)
   y,start=mark(j)
   y1,mid=mark(j+1);y2,end=mark(j+2)
   stairs=step(end-start,0.,.17)
   heel=lerp(19.,22.82 if transfer() else 29.,stairs)
   loose=1.033 if ascend() else 1.064
   if e<loose:
    h=start
    pitch=heel*step(e,.723 if ascend() else .763 if transfer() else .588,loose)-2.721*step(e,.188,0.)
   else:
    q=(e-loose)/(2.-loose)
    power=lerp(.034,.119,stairs)
    y=lerp(y,y2,step(q,.108,.978))
    h=start+(mid-start)*step(q,0.,.274)+(end-mid)*step(q,.194,.586)
    if transfer():
     power=lerp(.034,.052,stairs)
     h=start+(mid-start)*step(q,0.,.293)+(end-mid)*step(q,.342,.648)
    h+=power*pow(sin(q*pi),1.214)*(1.-.161*q)
    if ascend() and end-start>.24:
     # Arc over two landings with one change of vertical speed.
     # At the first riser the toe must already be above the lip.
     y=lerp(mark(j)[0],y2,step(q,.141,.973))
     h=lerp(start,end,step(q,.0,.581))+.0771*pow(sin(q*pi),1.131)*(1.-.211*q)
    pitch=heel+5.88*step(q,0.,.17)-(heel+8.601)*step(q,.14,.8)
   leg=ground_foot(self.a,S,V((si*.111,-y,h))-pos,pitch,3.17*si)
   leg['pole']=(.173*si,-1,.07)
   legs[S]=leg
  return legs
 def __call__(self,f):
  q=super().__call__(f)
  t=(f-self.f0)/self.T
  rise=step(t,12.66,10.27)
  look=step(f,5,28)*step(f,69,42)
  x,y,z=q['chest']
  q['chest']=(x+5.217*rise+.471*cos(tau*t),.84*y,.8*z-6.442*look)
  q['pelvis'].y-=.018*rise
  q['pelvis'].z-=(.00061 if transfer() else .012)*rise
  q['head']=(8.6*rise-11.3*look+2.76*pulse(f,36.,5.1)+.635*cos(tau*t),-1.382*look,2.7*sin(t*pi)-36.387*look)
  if ascend():
   q['pelvis'].z-=(.00697*pow(.5+.5*cos(tau*(t-.801)),3)+.0026)*rise
  if hear():
   # R2 runs on his left. The helmet turns first, the shoulders lag.
   # Open up to the edge of the visor, then resume watching the steps.
   shoulder=step(f,.5,21.)*step(f,61.,31.)
   glimpse=step(f,-3.,14.)*step(f,52.,30.)
   q['chest']=(x+5.8*rise+.471*cos(tau*t)-1.1*shoulder,.84*y-1.54*shoulder,.8*z+15.92*shoulder)
   q['head']=(8.25*rise-2.14*glimpse+4.71*pulse(f,24.3,5.41)+.635*cos(tau*t),3.08*glimpse,2.7*sin(t*pi)+57.83*glimpse-1.422*step(f,57.,69.))
  return q

def board(co):
 # Reuse the ordinary 501st suit and body without duplicating the named officers.
 p=V(ANCHOR)+qq(Z,math.degrees(BEARING))@V((.078,BRIDGE-RUN,0.))
 a=Actor('Kite',co,p,180.+math.degrees(BEARING),suit='Composite II',edition=29,lod=1,
         casting=record(replace(CAST['Azure'],name='Kite'),29))
 route=Treadway(a)
 a.plan(lambda t,f:route(f),1)
 a.steps=route
 return a

