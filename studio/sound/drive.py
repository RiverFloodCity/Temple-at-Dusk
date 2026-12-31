"""Original motor, plasma, shutter and switch sounds."""
from acoustics import *
from foley import impact,link
from floor import shots,project
from spot import sound
def coil(R,d,f,spin,load=None,rough=.31):
 t=secs(d)
 motion=(1.+.024*slow(t,R,7.6)+.006*slow(t,R,44.))
 pressure=1.+.071*slow(t,R,51.)+.23*slow(t,R,2.1)
 if load is None:load=1.
 p=spin*f*motion
 # Rotor slots passing a loose induction plate, breath through the vents.
 q=sine(t,p,.35)
 e=.513*q+.341*sine(t,1.994*p,R.uniform(0,2))+.092*sine(t,5.011*p)+.061*sine(t,8.71*p)
 b=air(t,R,49,271)+.412*air(t,R,332,1367)*q
 s=.19*air(t,R,1340,5711)+.11*air(t,R,5671,11741)
 y=np.tanh(e+rough*b)*pressure+rough*s
 return y*load*taper(t,.017,.021)
def discharge(R,power=True,big=1.):
 d=.448 if power else .561;t=secs(d);u=t/d
 x=(.781+.674*step(u,.0,.436)-.453*step(u,.263,.98)) if power else 1.19-.66*step(u,.04,.87)
 pulse=shape(t,.011,.115) if power else shape(t,.027,.192)
 y=coil(R,d,133/big,x,pulse,rough=.48)
 v=(.67*air(t,R,188,733)+.43*air(t,R,710,2614)+.182*air(t,R,3162,9119))*pulse
 y+=v*(.17+.743*step(u,.0,.327))+.47*air(t,R,65,152)*shape(t,.009,.166)
 if power:y+=.154*unit(ring(air(t,R),1541/big,10))*shape(t,.003,.039)
 else:y+=.31*unit(ring(air(t,R),663/big,7))*shape(t,.043,.132)
 return y*taper(t,.005,.14)
def returning_air(stage):
 # A low intake precedes lift. Use only the edge of the pressure wave.
 # Velocity controls the gate, so the two waves do not each open six times.
 q=shots(10)
 bodies=np.load(HERE/'motion/S10float.npz')
 k=87
 t=secs((len(q['cam'])-k)/24)
 for name in bodies.files:
  pts=bodies[name]
  R=rng(name+' / low intake')
  _,_,_,dist,pan=project(q,pts)
  speed=24.*np.maximum(0.,np.gradient(pts[:,2]))
  i=np.argmax(speed)
  assert i>k and speed[i]>3.4
  pos=t+k/24.
  v=follow(pos,speed)/6.
  early=follow(pos+.104,speed)/6.
  # The motor pulses as the vanes open, then falls away above the window.
  draft=unit(air(t,R,123,518))+.34*unit(air(t,R,604,1690))
  breath=unit(air(t,R,44,151))+.261*unit(air(t,R,2300,4410))
  draft*=.812+.170*sine(t,R.uniform(32.,47.)*(1.+.36*v))
  y=(draft*v+.75*breath*early**1.66)*taper(t,.26,.32)
  power=-46.4-14.*math.log10(max(3.,float(dist[i]))/7.3)
  stage.put(time(10,k+1)+float(dist[i])/343.,y,power,.62*follow(pos,pan),'school',-3.25,
   'return intake '+name,env=1.-.61*step(follow(pos,pts[:,2]),3.,6.8),lp=2160.)
def plasma(stage):
 stage.lay('Practice')
 for n in (10,11):
  data=np.load(HERE/'motion'/('S%dblade.npz'%n))
  q=shots(n)
  t=secs(LENGTH[n])
  for i,name in enumerate(data):
   v=data[name]
   R=rng(name+' ignition '+str(n))
   length=np.linalg.norm(v[:,3:]-v[:,:3],axis=1)
   l0,l1=length.min(),length.max()
   e=((length-l0)/max(.0001,l1-l0)).clip(0,1)
   motion=np.linalg.norm(np.gradient(v[:,3:],axis=0),axis=1)*24.
   # Distance and translation in the plane of the image follow the moving blade.
   a=v[:,:3]*.66+v[:,3:]*.34
   vis,depth,uv,dist,pan=project(q,a)
   u=follow(t,motion);live=follow(t,e)
   if n==11:live=follow(t,np.clip((length-.082)/.642,0.,1.))
   pan=follow(t,pan)*.728
   distance=follow(t,dist)
   spin=(1.01+u*.108)*(1.-.035*slow(t,R,.92))
   wobble=R.uniform(48.4,84.)
   l=88.4 if name=='Kei' else R.uniform(71.14,105.31)
   rot=coil(R,LENGTH[n],l,spin,rough=.306)
   buzz=coil(R,LENGTH[n],l*2.279,1.015+.108*u,rough=.319)
   grain=air(t,R,347,1193)
   hf=air(t,R,1547,6298)
   rotor=sine(t,(wobble+9.*u)*(.994+.021*slow(t,R,9.)))
   y=rot*.94+.413*buzz+.173*rotor*grain+.104*hf*(.81+.123*slow(t,R,13.))
   wind=air(t,R,101,464)+.46*air(t,R,479,1729)+.151*hf
   gain=(.47+.893*np.minimum(u,2.35))*(1.+.091*slow(t,R,4.))
   y=(y*gain+wind*.32*np.minimum(u,2.2)**1.21)*np.sqrt(live)
   y=y*taper(t,.086,.128)
   rel=(np.maximum(2.,distance)/7.2)**(-.86) if n==10 else (2.4/np.maximum(distance,1.9))**.723
   vol=(-31.24 if i==0 else -34.97) if n==10 else -24.68
   if n==11:
    # Transfer attention from the blade edge to the child's reaction.
    rel*=1.-.407*step(t,3.341,3.699)
   # Use the visible start or end of travel as the reference. The motor
   # follows the blade's midline. The contactor is down by the hilt.
   k=int(np.argmax(e>.03 if n==10 else e<.97))
   _,_,_,handle,hpan=project(q,v[:,:3])
   source=CUT[n]+k/24.
   lead=-.006
   distance0=float(handle[k])
   travel=distance0/343.
   # No extra delay on a moving tail. Its starting sample carries the offset.
   stage.put(CUT[n]+travel,y,vol,pan,'school',-5.91 if n==10 else -9.45,'induction '+name,env=rel)
   loss=0. if n==11 else 20.*math.log10(max(7.0,distance0)/7.45)
   wet=-5.7 if n==11 else -6.42+.79*loss
   level_on=-28.54-loss if n==10 else -27.03
   cutoff=None if n==11 else max(8700.,15800.-1270.*loss)
   f0=source+lead+travel
   stage.put(f0,discharge(R,n==10,88/l),level_on,pan[k*2000],'school',wet,'blade extends '+name if n==10 else 'power down '+name,lp=cutoff)
   stage.put(f0-.025,link(R,.811),-38.2-1.22*loss if n==10 else -31.3,hpan[k]*.728,'school',wet-2.6,'thumb switch '+name,lp=cutoff)
   if n==10 and name!='Kei':
    # The release points are read back from Blender. Measure distance at
    # the hilt, independently of where each pupil was on ignition.
    k=int(np.flatnonzero((np.arange(len(e))>80)&(e<.97))[0])
    assert e[k-1]>=.97 and e[-1]<.002
    d=float(handle[k])
    now=CUT[n]+k/24.+lead+d/343.
    loss=20.*math.log10(max(5.78,d)/7.45)
    wet=-5.18+.69*loss
    lp=max(7310.,13120.-1120.*loss)
    stage.put(now,discharge(R,False,88/l),-33.32-loss,pan[k*2000],'school',wet,'power down '+name,lp=lp)
    stage.put(now-.025,link(R,.856),-40.22-1.07*loss,hpan[k]*.728,'school',wet-2.4,'thumb release '+name,lp=lp)
   if n==11:
    stage.put(time(11,99),link(R,1.303),-37.31,.139,'school',-7.61,'return stop')
 returning_air(stage)
 # Lead with the small air jet from the foreground practice remote.
 # A low, diffuse intake is already present before its first appearance.
 R=rng('first float / air')
 u=secs(1.34)
 f=153.-38*step(u,.116,.89)+12*slow(u,R,9.5)
 w=unit(air(u,R,112,573))+.53*air(u,R,760,2526)
 w*=.82+.18*sine(u,f)
 w+=unit(air(u,R,47,141))*.59
 env=step(u,.0,.423)*step(u,1.31,.46)
 stage.put(time(10)-.396,w,-38.43,.023,'school',-2.7,'regulator in the foreground',env=env,lp=2461)
 # Only pressure pulses from the training floats. No hard clashes.
 for f,p,lev in [(44,-.1,-33.2),(51,.46,-36.7),(61,-.66,-35.8),(85,.64,-35.9),(91,-.297,-33.79)]:
  R=rng('float'+str(f));t=secs(.45)
  v=impact(t,R,R.uniform(126,188),.98,.152,1.17)
  v+=unit(air(t,R,366,1892)*shape(t,.001,.019))*.661
  stage.put(time(10,f),v,lev,p,'school',-2.46,'float air valve')
 R=rng('steady')
 t=secs(.621)
 v=unit(air(t,R,121,935)*shape(t,.004,.068))*.548+unit(impact(t,R,108,1.766,.13,.67))*.451
 v+=unit(air(t,R,3100,7190)*shape(t,.002,.043))*.221
 stage.put(time(11,43),v*taper(t,.001,.21),-25.96,-.215,'school',-5.3,'short brake at the guard')
 # A distant rank continues for a moment after the cut.
 t=secs(2.66)
 y=coil(R,2.66,96.31,.921+.11*slow(t,R,3.7),rough=.511)
 stage.put(time(12)-.772,y,-36.97,-.68,'school',-3.2,'practice behind us',env=taper(t,.49,1.8),lp=2240.)
 stage.put(time(12,22),discharge(R,False),-43.21,-.54,'school',-1.2,'second rank',lp=1303.)
def latch(R,mass,plated=.7):
 t=secs(.648)
 y=impact(t,R,88/mass,1.9*mass,.19,plated)
 z=link(R,.92*mass)
 position(y,z*.381,.0191)
 pressure=air(t,R,33,102)*shape(t,.008,.101)
 y+=unit(pressure)*1.06
 return y*taper(t,.000479,.18)
def gate(stage,n,room,knots,force,vol,spread):
 # Two pressure seals, two travel curves, separate catches.
 for sign in (-1,1):
  R=rng('shutters'+str(n)+str(sign))
  length=(knots[-1][0]-knots[0][0])/24.+.721
  t=secs(length)
  base=time(n,knots[0][0])-.25+sign*.028
  acc=envelope(t*24-6+knots[0][0],knots)
  s=step(t,.114,.318)*step(t,length-.093,length-.491)
  spin=.637+.395*acc
  u=R.uniform
  y=coil(R,length,88./force+sign*1.7,spin,rough=.13)
  scuff=air(t,R,186,811)+.212*air(t,R,2706,4916)
  hiss=air(t,R,491,1643)+.392*air(t,R,2955,8151)
  servo=y+.57*air(t,R,31,116)+.142*hiss
  teeth=unit(ring(scuff,u(291,463)/force,6.7))
  rough=(.1+.268*acc)*scuff+.13*teeth
  gate=(servo*.86+rough)*(acc**.63+.14)*s
  stage.put(base,gate,vol,sign*spread*(.21+.79*step(t,.03,length-.64)),room,-5.43,'guide rail')
  load=hiss*shape(t,.045,.237)
  stage.put(base,load,vol-5.8,sign*.176,room,-5.3,'valve release')
  stage.put(base+.059,latch(R,force*.862,.93),vol-1.9,sign*.108,room,-4.4,'pressure seal')
  stage.put(base+length-.525,latch(R,force,.58),vol-.93,sign*spread,room,-4.64,'end damper')
def controls(stage):
 stage.lay('Mechanisms')
 gate(stage,12,'school',[(0,.081),(12,.34),(21,.71),(31,1.),(43,.83),(53,.6),(64,.218),(72,0)],1.28,-30.31,.767)
 gate(stage,15,'cabin',[(10,.01),(16,.64),(21,1.),(28,.83),(35,.36),(41,.007)],.917,-30.318,.627)
 R=rng('stopped by the ring')
 t=secs(1.86)
 hum=coil(R,1.86,68.,1.2-.41*step(t,.17,1.38),rough=.32)
 stage.put(CUT[15]-.671,hum,-30.11,0.,'cabin',-6.87,'deceleration',env=taper(t,.571,.94))
 stage.put(CUT[15]+.085,latch(R,1.437,.46),-27.17,.054,'spire',-5.07,'brake carriage')
 # Interleaved changing indexing servos. No recorded system chimes or speech.
 R=rng('catalogue')
 t=secs(14.342)
 chamber=air(t,R,132,278)+air(t,R,294,432)*.46+air(t,R,725,1627)*.33
 charge=sine(t,111.54*(1.+.011*slow(t,R,2.16)))
 chamber+=(charge*.69+sine(t,257.6*(1.+.019*slow(t,R,2.7)))*.41)*(.79+.18*slow(t,R,2.1))
 stage.put(time(7)-.389,chamber*taper(t,.89,1.26),-39.3,.17*slow(t,R,.4),'library',-8.45,'archive ventilation')
 for f,p in [(23,-.556),(76,.318),(107,-.34)]:
  stage.put(time(7,f),latch(R,.736,.454),-41.13,p,'library',-4.76,'case actuator',lp=2497.)
 # Sweep of a hand across ceramic ribs, followed by the guide moving once.
 t=secs(2.19)
 z=coil(R,2.19,311.,.681+.4*step(t,.23,1.42)-.31*step(t,1.45,2.1),rough=.2)
 h=air(t,R,923,3267)*.133+air(t,R,1454,7146)*.096
 s=1.+.24*slow(t,R,26.)
 sound(stage,8,20,'Maela',7,(z+h)*taper(t,.721,.73)*s,-31.35,'library',-7.71,'guide tracks the index',roll=10.3)
 for j,f in enumerate([10.,21.8,28.2,32.5,36.15,39.19,42.05,45.,48.25,52.46,56.32,62.37]):
  t=secs(.213)
  p=impact(t,R,R.uniform(363,543),.62,.111,.784)
  r=unit(ring(p,1704.*R.uniform(.948,1.057),65))
  sound(stage,8,f,'Maela',7,p+.471*r,-38.5 if j not in (0,1,10,11) else -34.3,'library',-8.72,'index detent')
 sound(stage,8,69,'Maela',7,link(R,.978),-34.3,'library',-5.57,'reader locks')
 stage.put(time(9,49),latch(R,.891,.55),-36.82,.161,'library',-6.44,'air behind the secure door',lp=1021.)
 # Through stone, the switching noises are heard as low pulses in the structure.
 for j,f in enumerate((51,64,77,86)):
  stage.put(time(21,f),latch(R,1.372,.45),-39.3+.416*j,.123*j-.24,'pier',-6.,'ramp contactor',lp=413.)
 for j,f in enumerate((17,52,82)):
  stage.put(time(22,f),latch(R,1.521,.22),-40.46-.72*j,.33-j*.124,'evening',-2.9,'distant relay',lp=271.)


