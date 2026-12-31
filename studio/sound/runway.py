"""Wind across plate 03. Nonmusical bearings, contact noise and air lines.
Coordinates are read from Blender, both the plate edges and the six wheel mounts.
No samples, voices, score, melodic lines, or imitation of an existing soundtrack.
"""
from acoustics import *
from hinges import dome,linkpan,speed
from drive import latch
from floor import shots,project
from foley import fabric,link,impact

def seams(plates,points):
 # Intersect the track with the open side of each joint. Use just the west
 # and south edge of each plate, even when the vehicle moves east to west.
 # The tiny bevel radius is negligible compared with tire deflection.
 for j,(a,b) in enumerate(zip(points[:-1],points[1:])):
  for axis in (0,1):
   if abs(b[axis]-a[axis])<1e-6:continue
   cross=1-axis
   delta=(plates[:,axis]-a[axis])/(b[axis]-a[axis])
   hit=a[cross]+delta*(b[cross]-a[cross])
   ids=(delta>=0.)&(delta<1.)&(hit>=plates[:,cross]-.007)&(hit<plates[:,cross+2]+.007)
   for u in delta[ids]:
    yield j+u,axis

def bearings(stage,q,name):
 R=rng('Pneumatic '+name)
 S=list(q['ships'])
 d=LENGTH[24];t=secs(d)
 def trace(part):return q['transit'][S.index(name+' / '+part)]
 p=trace('Axle')
 ref=name=='R2'
 vis,dep,uv,r,pan=project(q,p)
 focus=(.996-.66*step(np.abs(uv[:,0]),.646,2.17))*(.998-.814*step(r,5.486,10.012))
 motion=speed(p)
 a=follow(t,motion)
 drive=uniform_filter1d(step(a,.016,.36),nsm(.038))
 # Frosted paint under the treads. The noise does not rotate with the turret.
 env=taper(t,.116,.312)*follow(t,focus)*drive
 duration=env*(.194+.798*np.sqrt(a*.492))
 rhythm=(1.+.106*slow(t,R,12.)+.05*slow(t,R,57.))
 x=air(t,R,48,314)*.736+air(t,R,128,816)*.63+air(t,R,941,5103)*.176
 x+=.362*unit(ring(granular(t,R,len(t)*.032,.00054),227 if ref else 181,2.06))
 scrape=.454*air(t,R,431,1751)*sine(t,59.4+9.6*a)
 downwind=np.clip(1.-np.gradient(r)*24./343.,.946,1.081)
 speedshift=follow(t,downwind)
 bearing=(127.62 if ref else 99.33)*speedshift*(.314+.512*a)*(1.+.012*slow(t,R,6.86))
 # One side of the wheel runs less true. Distinct rates of revolution.
 harmonic=.531*sine(t,bearing)+.463*sine(t,bearing*2.974,.841)+.347*sine(t,bearing*4.546)
 runs=sine(t,a*(3.7 if ref else 2.49)+.38)
 w=np.tanh(x*.764+scrape+.36*harmonic)+.316*harmonic+.219*air(t,R,2734,8097)*(.48+.15*runs)
 stage.put(time(24),w,-29.33 if ref else -31.23,follow(t,pan)*.914,'deck',-10.58,name+' / tread',env=duration*rhythm,lp=6580.)
 for part in ['Nose wheel','Truck.L','Truck.R']:
  track=trace(part)
  for k,axis in seams(q['plates'],track):
   j=int(k)
   if motion[j]<.25 or focus[j]<.143:continue
   d0=secs(.273)
   bite=.252*link(R,1.468)[:len(d0)]
   click=impact(d0,R,R.uniform(136.,192.),1.33,.116,.78)
   z=unit(click)+unit(np.roll(click,307))*.224+unit(bite)*.217
   at=time(24,k+1)+max(0,r[j]/343.-.009)
   gain0=level(focus[j])+.79*level(motion[j]/1.933)
   vol=(-35.139 if ref else -36.242)+gain0+R.uniform(-1.21,1.17)
   if part=='Nose wheel':vol-=1.314
   if axis:vol-=5.263
   stage.put(at,z,vol,pan[j],'deck',-9.723,name+' / '+part+' joint %.2f'%(k+1),lp=4133.)
 dome(stage,q,24,name,'deck')
 if ref:
  for j,u,f in [(58,.969,-38.4),(68,.734,-32.19),(74,.914,-38.57),(85,.826,-34.73),(93,.981,-39.47)]:
   stage.put(time(24,j),latch(R,u,.21),f,pan[j-1],'deck',-12.41,'load transfer',lp=3213.)

def telegraph(stage,q):
 # A warning from a mechanical transducer and a much quieter, interrupted reply.
 for name,frame,dur,level0 in [('R4',62.74,.314,-30.164),('R2',77.27,.453,-29.36)]:
  R=rng('packet '+name);t=secs(dur)
  red=name=='R4';s=t/dur
  p=q['transit'][list(q['ships']).index(name+' / Turret')]
  pos=project(q,p)[-1]
  pan=curve(s,np.linspace(0.,1.,8),pos[int(frame)-1:int(frame)+7])
  if red:
   vib=1373.-891.*step(s,.23,.89)+86*slow(s,R,14.)
   env=step(s,.012,.13)*step(s,.98,.41)*(1.-.768*step(s,.19,.216)*step(s,.313,.26))
  else:
   vib=689.+838.*step(s,.03,.537)-713*step(s,.63,.99)+43*slow(s,R,13.)
   env=(step(s,.003,.071)*step(s,.283,.195)+step(s,.34,.375)*step(s,.923,.829))*(.88+.118*slow(s,R,36.))
  crackle=air(t,R,1115,5616)
  flux=.312*sine(t,66.+31*sine(t,14.17))
  pulse=sine(t,vib+16.3*crackle)
  receiver=np.tanh(.913*pulse+.181*sine(t,vib*2.591,.722)+flux*pulse+.256*crackle)
  band=filt(receiver,721.,3936.)
  stage.put(time(24,frame),band,level0,pan,'deck',-11.931,name+' / packet',env=env)

def cooling(stage,q):
 R=rng('Hearth / 71')
 # Heard before the cut, end of the turbine run-down. Its quiet, metallic
 # return is on the same wing as the illuminated strip in the image.
 stage.lay('Plant')
 d=7.47;t=secs(d)
 rate=.041+.99*np.exp(-.619*t)
 slip=1.+.011*slow(t,R,1.873)
 s=sine(t,slip*(38.+149.*rate))
 broad=air(t,R,48,328)+.314*air(t,R,261,841)+.133*air(t,R,711,3287)
 high=air(t,R,913,4072)*sine(t,(536.*rate+89.)*slip)
 bearings=.261*high+.43*s+.292*sine(t,91*rate+38.,.49)
 thrust=np.tanh(.581*broad+.331*s*broad+bearings)
 # Where the exhausts and the lock are actually seen from below,
 # including sound reaching the camera just after the visible motion.
 n=np.arange(len(q['cam']))/24.
 *_,dist,p=project(q,q['aft'])
 *_,ld,lp=project(q,q['lock'])
 travel=curve(t-.586,n+dist/343.,p)*.94
 pressure=np.interp(16.328/24,n+ld/343.,lp)
 stage.put(time(24)-.586,thrust,-29.391,travel,'deck',-6.173,'engine scroll',env=taper(t,.794,3.728)*(.37+.71*np.exp(-t*.41)))
 for i,x in enumerate([7.8,15.16,24.08,43.27,68.27,111.,121.]):
  pan=np.interp(x/24.+.586,t,travel)
  y=link(R,R.uniform(.834,1.781))
  stage.put(time(24,x),y,-37.47-.674*i,pan,'deck',-8.541,'cooling metal',lp=3641.)
 h=secs(1.78)
 relief=air(h,R,357,3528)+.366*air(h,R,2106,8321)
 valve=(.247+.753*step(h,.036,.127))*(1.+.217*slow(h,R,17.36))*shape(h,.011,.483)
 stage.put(time(24,17.328),relief*valve,-34.346,pressure,'deck',-11.639,'valve release',lp=6973.)
def runway(stage):
 q=shots(24)
 cooling(stage,q)
 stage.lay('Servos')
 bearings(stage,q,'R4');bearings(stage,q,'R2')
 telegraph(stage,q)
 stage.lay('Cloth')
 R=rng('uniforms')
 for name,frame,d,v in [('Anet',22,.79,-39.62),('Anet',86,.63,-38.36),('Corren',118,.38,-42.72),('Lark',108,.935,-36.31),
                       ('Lark',142,.896,-36.411),('Hawk',137,.74,-36.54),('Hawk',155,.68,-34.929),('Rill',149,.513,-37.787),('Rill',174,.625,-34.614)]:
  k=list(q['names']).index(name)
  _,_,_,r,p=project(q,q['xyz'][k,:,5])
  i=int(frame+7)-1
  stage.put(time(24,frame),fabric(R,d,.611),v,p[i],'deck',-12.331,'gesture / '+name,lp=6751.)
  if name in ('Lark','Hawk','Rill'):
   stage.put(time(24,frame+6.35),link(R,1.241),v-2.94,p[i],'deck',-9.327,'strap / '+name,lp=5348.)
