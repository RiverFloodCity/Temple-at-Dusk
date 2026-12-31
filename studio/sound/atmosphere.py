"""The city is heard from different distances. The same slow air returns at the end."""
from acoustics import *
from floor import shots,project

def dust(t,R,open_air):
 # Breath length gusts, independent turbulent vorticity, treble sliding up with wind speed.
 k=step(t,-.17,.941)*step(t,t[-1]+.25,t[-1]-.66)
 g1=slow(t,R,.47);g2=slow(t,R,.159);g3=slow(t,R,1.6)
 gust=.62+.16*g2+.131*g1+.051*g3
 gust=gust.clip(.17,1.14)
 rv=stereo(t,R,31,112,.491)*.92
 mid=stereo(t,R,94,377,.71)*.482+stereo(t,R,374,1058,.47)*.173
 hiss=stereo(t,R,752,2340,.721)*.125+stereo(t,R,2157,7354,.743)*.093
 return (rv+mid*gust[:,None]+hiss*(gust*open_air)[:,None]**1.457)*(gust*k)[:,None]
def interior(t,R,weight=1.):
 # Ventilation across lattices; subtly hollow penthouse air.
 sweep=1.+perturb(t,R,.17)
 plank=stereo(t,R,37,105,.44)*.7+stereo(t,R,125,321,.58)*.41+stereo(t,R,362,1611,.65)*.16
 breeze=stereo(t,R,1109,6802,.71)*.114*weight
 low=R.uniform(62,127)
 motor=unit(ring(R.standard_normal(len(t),dtype='f'),low,6.1))
 return (plank+(motor*.25)[:,None]+breeze)*(sweep*taper(t,.67,.9))[:,None]
def distant(t,R,speed=1.):
 # Several unrelated, slightly asymmetrical waves of engine activity just beyond the windows.
 u=R.uniform
 y=np.zeros((len(t),2),dtype='f')
 for j in range(round(len(t)/FS*.87)+2):
  d=u(2.6,6.31)/speed;w=secs(d)
  at=u(-d*.81,t[-1]-.41)
  a=u(-.7,.27);b=u(.44,.93)
  left=R.uniform()>.49
  p=a+(b-a)*step(w,0,d)
  p=p if left else -p
  x=step(w,0,d*u(.34,.61))*step(w,d,d*u(.413,.586))
  v=u(52.,196.)
  lo=air(w,R,v*.682,v*1.09,2)
  whirr=air(w,R,v*1.453,v*1.99,2)*.49+air(w,R,355,805,2)*.14
  coarse=air(w,R,613,2342)*.094+air(w,R,3211,6427)*.048
  z=lo+whirr+coarse
  mod=1.+.021*slow(w,R,.9)
  z+=sine(w,v*(1.106-.232*step(w,.12,d-.11))*mod)*u(.13,.388)
  position(y,pair(z*x*(1.+.09*slow(w,R,13.))*u(.37,1.24),p),at)
 return y*taper(t,.73,.926)[:,None]
def turbofan(t,R,sweep,scale=1.,soft=1.):
 # A filtered turbulent fan and a slowing toothed compressor. Quasi-periodic pressure peaks,
 # detuned by the changing speed and by airflow, rather than by a composed pitch sequence.
 w=sine(t,scale*(21.11+.7*slow(t,R,3.55))*sweep)
 uneven=1.+.041*slow(t,R,1.8)+.009*slow(t,R,21.)
 pressure=air(t,R,32,136)*.94+air(t,R,119,443)*.78
 turbine=scale*(67.78+2.9*slow(t,R,.74))*sweep
 fundamental=sine(t,turbine*uneven,.51)
 roar=pressure*(1.+.13*w+.083*fundamental)+fundamental*.629
 high=air(t,R,472,1527)*.26+air(t,R,1189,4700)*.167+air(t,R,4500,11500)*.075
 for k,g in [(2.073,.212),(3.721,.137),(6.146,.085),(13.477,.034)]:
  freq=turbine*k*(1.+.003*slow(t,R,4.4))
  tone=sine(t,freq,R.uniform(0,TAU))
  high+=tone*g*(.6+.327*slow(t,R,6.1))
 y=roar+high*(1.31*soft)
 return np.tanh(y*(.421+.117*step(sweep,.81,1.25)))*(1.+.17*perturb(t,R,.91))
def fly(stage,at,d,vol,pan0,pan1,room,scale,focus=.48,fog=1.,beacon='passing flight',shot=None):
 # First messenger and outbound use the actual camera-facing tracks.
 R=rng(str(at)+beacon)
 t=secs(d)
 near=d*focus
 x=(t-near)/(.19*d)
 bend=x/(1+x*x)**.5
 if shot:
  q=shots(shot);car=q['delta'] if shot==24 else q['transit'][0]
  vi,dp,uv,dist,pan=project(q,car)
  u=t+at-CUT[shot]
  turn=curve(u,np.arange(len(pan))/24,uv[:,0])
  pan=np.clip(turn*.67,-.82,.82)
  speed=np.gradient(dist)*24
  f=curve(u,np.arange(len(speed))/24,speed)
  sweep=(343./(343.+f.clip(-137,192)*.727))*(.99-.067*bend)
 else:
  pan=pan0+(pan1-pan0)*step(t,.065*d,.884*d)
  sweep=1.-.19*bend
  turn=bend*1.18
 y=turbofan(t,R,sweep,scale,fog)
 env=(1./(1.+(.97*x)**2))**.863*taper(t,.16*d,.26*d)
 if shot:env=env*(.38+.62*np.exp(-.881*turn**2))
 stage.put(at,y*env,vol,pan,room,-8.36,beacon,lp=360+8540*fog)
 w=air(t,R,46,248,2)+.333*air(t,R,260,614)
 stage.put(at+.115,w*taper(t,.21*d,.38*d)*(1.+.084*slow(t,R,3.15)),vol-6.7,
           -.44*pan,room,-4.,'wake from '+beacon,lp=901)
def background(stage):
 stage.lay('City')
 # Negative offsets join the adjoining perspectives by sound in advance of the cut.
 settings=[(1,24,-34.7,-34.4,1.),(24,3,-35.6,-37.1,.793),(3,5,-38.7,-42.4,.65),(5,7,-42.,-50.,.17),(7,10,-45.72,-53.6,.108),
           (10,12,-42.9,-47.2,.322),(12,14,-34.8,-37.31,1.),
           (14,23,-47.4,-52.2,.067),(23,15,-35.9,-38.7,.891),(15,26,-42.7,-42.96,.393),
           (26,19,-37.6,-39.72,.831),(19,22,-38.69,-38.4,.881),(22,None,-35.13,-33.73,.96)]
 for a,b,vol,cars,air0 in settings:
  R=rng('city'+str(a))
  t=secs((CUT[b] if b is not None else SPAN)-CUT[a]+1.52);at=CUT[a]-.68
  env=1.
  if a==12:
   env=(.153+.847*step(t,.447,2.67))*(1.-.57*step(t,11.52,14.3))
  if a==23:env=(.477+.523*step(t,.29,1.76))*(1.-.57*step(t,4.325,5.96))
  if a==15:env=.3+.7*step(t,.94,2.38)
  if a==19:
   # Simpler and nearer at the instant the two hands meet.
   env=.983-.46*step(t,5.24,7.24)+.576*step(t,10.23,12.96)
  if a==22:env=1.047-.417*step(t,4.47,8.12)
  bed=dust(t,R,air0) if air0>.44 else interior(t,R,air0)
  stage.put(at,bed,vol,tag='air S%02d'%a,env=env)
  stage.put(at,distant(t,R),cars,tag='aerolanes',env=env,lp=590+6100*air0)
 fly(stage,-.615,5.91,-25.8,-.89,.82,'street',.93,.404,.93,'First messenger',1)
 fly(stage,3.19,4.638,-34.57,.79,-.31,'street',1.42,.56,.4,'bridge below')
 fly(stage,7.217,5.141,-26.43,-.213,.7,'street',1.183,.234,.873,'Outbound',2)
 fly(stage,time(24)-.313,6.62,-33.89,.72,-.78,'deck',1.347,.477,.538,'Delta / outbound',24)
 fly(stage,time(3)-1.009,5.81,-27.9,-.794,.857,'gate',.721,.317,.753,'approach corridor')
 fly(stage,time(4)+0.343,4.771,-40.03,.38,-.83,'gate',.634,.323,.32,'past the doors')
 fly(stage,time(5)+3.114,4.622,-41.8,-.66,.24,'nave',.844,.29,.15,'high windows')
 fly(stage,time(9)+0.836,3.873,-46.15,-.33,.41,'library',1.164,.41,.137,'beyond the stacks')
 fly(stage,time(12)+1.117,5.341,-33.04,.83,-.62,'garden',.819,.59,.77,'light on the copper wall')
 fly(stage,time(13)+1.7,4.1,-39.,-.67,.84,'garden',1.562,.58,.72,'mail from the west')
 fly(stage,time(14)+0.43,3.403,-44.85,.48,-.28,'cell',.55,.36,.088,'across the cell')
 fly(stage,time(23)-.307,5.648,-28.45,.58,-.78,'aloft',1.22,.73,.815,'Pale underwing',23)
 fly(stage,time(16)+1.342,4.935,-40.03,-.32,.56,'spire',.944,.51,.164,'sixth loop')
 fly(stage,time(17)+3.811,3.674,-41.9,-.54,.71,'spire',1.337,.626,.281,'reply')
 fly(stage,time(18)-0.816,4.356,-32.9,.79,-.83,'spire',.68,.391,.303,'glass')
 fly(stage,time(26)+.058,4.252,-34.62,-.78,.83,'pier',.932,.422,.752,'gallery express')
 fly(stage,time(19)-0.259,3.495,-31.07,.66,-.36,'pier',1.264,.404,.76,'at reception')
 fly(stage,time(20)+1.219,6.45,-37.8,-.651,.813,'pier',.871,.453,.57,'out beyond the parapet')
 fly(stage,time(21)+0.21,4.456,-31.6,.443,-.641,'pier',1.062,.577,.64,'looking down')
 fly(stage,time(22)+0.043,6.76,-28.05,.87,-.776,'evening',.761,.45,.882,'The last courier',22)

