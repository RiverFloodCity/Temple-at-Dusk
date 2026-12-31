"""In the courtyard and the two waiting areas. No speech and no music.
Tracks are driven by the resampled animation in motion/, at 24 frames per second.
Separate motors for the neck turn, elbow, radar dome and wheel housing."""
from acoustics import *
from foley import link,fabric
from drive import coil,latch
from floor import shots,project
from spot import sound
from inhabitants import breath

def speed(x):
 return np.linalg.norm(np.gradient(x,axis=0),axis=1)*24.
def linkpan(q,x,t):
 return follow(t,project(q,x)[-1])
def rotor(stage,q,n,p,v,name,hz,level,room,heavy=.47,tilt=1.,high=6200.):
 """v is linear or angular speed in units of design speed, not position."""
 R=rng('shaft %d / '%n+name)
 t=secs(LENGTH[n]);amp=follow(t,v).clip(0.,1.4)
 a=uniform_filter1d(amp,nsm(.037))
 drive=np.tanh(a*1.24)
 pressure=step(a,.021,.41)*(.24+.76*drive)
 spin=(.283+drive*.72)*tilt
 hum=coil(R,LENGTH[n],hz,spin,rough=.34+.14*heavy)
 # The clearance in an old spindle is audible only at the extremes of its travel.
 # The ratio varies continuously with velocity. No looping samples.
 race=unit(ring(granular(t,R,len(t)*.019,.000313),1127*tilt,4.51))
 oil=air(t,R,76,768)*.75+air(t,R,642,2179)*.44+air(t,R,2715,6892)*.091
 rub=air(t,R,93,253)*.78+air(t,R,250,636)*.28
 side=sine(t,49+271.*drive)
 glass=sine(t,hz*3.793*spin+.027*hz*slow(t,R,47.1))
 sig0=hum*.723+side*oil*.319+.32*race*drive+.711*heavy*rub+.149*glass
 pan=linkpan(q,p,t)
 if n==24:
  _,_,uv,dist,_=project(q,p)
  pressure*=follow(t,(1.-.61*step(np.abs(uv[:,0]),.68,2.23))*(1.-.718*step(dist,5.1,10.221)))
 stage.put(time(n),sig0,level,pan,room,-10.81,name,env=pressure*taper(t,.024,.115),lp=high)
 # Light stop just after a definite fast move. Ignore minor balance adjustments.
 peaks=sig.find_peaks(np.r_[0.,v,0.],height=.475,prominence=.293,distance=15)[0]-1
 for k in peaks:
  rel=np.where(v[k:]<.135)[0]
  if not len(rel):continue
  j=int(k+rel[0])
  if j>k+23 or j>len(v)-2:continue
  y=latch(R,.743+.417*heavy,.22)
  stage.put(time(n,j+1.69),y,level-5.3,pan[min(j*2000,len(pan)-1)],room,-9.8,'detent / '+name,lp=high*.77)
def dome(stage,q,n,key,room='pier'):
 j=list(q['ships']).index(key+' / Turret')
 v=q['angles'][j,:,2]
 p=q['transit'][j]
 rotor(stage,q,n,p,np.abs(np.gradient(np.unwrap(v)))*24./1.82,
      key+' / rotary drive',589 if key=='R2' else 454,-32.96 if n==26 else -31.16,room,.229,1.13,7813.)
def visitors(stage):
 stage.lay('Servos')
 n=26;q=shots(n)
 dome(stage,q,n,'R2')
 k=list(q['names']).index('Orator')
 head=q['xyz'][k,:,1];hand=q['xyz'][k,:,5]
 vel=speed(q['gaze'][k])
 rotor(stage,q,n,head,vel/3.4,'Ambassador / neck bearings',335,-32.751,'pier',.307,.948,5948.)
 rotor(stage,q,n,hand,speed(hand)/.671,'Ambassador / ram',248,-35.57,'pier',.626,1.113,3986.)
 # Raised hand held for an answer. A soft, unvoiced ticking in the hand.
 R=rng('conductor')
 for f,p,lev in [(13,.433,-42.45),(32,.377,-37.44),(54,.277,-41.187),(76,.287,-38.674),(104,.489,-37.738)]:
  sound(stage,n,f,'Orator',5,latch(R,.767,.52),lev,'pier',-9.5,'linkage',near=3.3,lp=5217.)
 # One irregular burst of data from behind the lens. Band-limited and dry.
 t=secs(.391)
 gates=np.maximum.reduce([step(t,a,a+.005)*step(t,d,d-.012) for a,d in [(.006,.043),(.074,.162),(.174,.201),(.222,.364)]])
 drift=step(t,.06,.132)*step(t,.333,.283)
 carrier=1393.-517*drift+2210*(step(t,.212,.31)*step(t,.36,.33))+.143*air(t,R,110,370)+96.*slow(t,R,17.)
 y=np.tanh(sine(t,carrier)*(1.32+.484*sine(t,52+117*drift))+.47*sine(t,carrier*1.712)+.21*air(t,R,818,6210))
 sound(stage,n,95.65,'@R2 / Turret',0,y*gates,-34.481,'pier',-11.9,'astromech / data',near=4.,lp=4931.)
 stage.lay('Cloth')
 for f,d,p,lev in [(2,.68,-.541,-38.88),(14,.534,-.418,-37.81),(31,.61,-.378,-36.754),(42,.76,-.278,-34.97),(54,1.27,-.04,-32.47),(78,1.13,.66,-32.723)]:
  sound(stage,n,f,'Vela',(2,3),fabric(R,d,.773),lev,'pier',-10.47,'velvet turning away',near=3.4)
def held(stage):
 stage.lay('Court')
 R=rng('hairline')
 q=shots(25);t=secs(LENGTH[25])
 point=q['transit'][0]
 pan=linkpan(q,point,t)
 tip=q['xyz'][0,:,7]
 gap=np.linalg.norm(tip-point,axis=1)
 touch=int(np.argmin(gap))
 assert gap[touch]>.04
 # In contrast with the long, wide gusts, a single dry blade hesitates in the air.
 v=follow(t,speed(point));f=t*24.+1.
 mot=np.sqrt(np.clip(v/.591,0,1.))
 skirl=unit(ring(granular(t,R,560,.000113),1243,2.24))*.54
 rust=filt(granular(t,R,3191,.000107),1119.,9967.)
 breathy=.822*air(t,R,660,2688)+.447*air(t,R,3119,7393)
 haze=(.511+.28*slow(t,R,6.33)+.11*slow(t,R,15.)).clip(.22,.958)
 y=(skirl+.623*rust+breathy)*mot*haze
 stage.put(time(25),y*taper(t,.74,.821),-41.4,pan,'garden',-9.41,'fall of the leaf')
 # At the arrest of the leaf, low broad wind pressure is felt under a 
 # narrowing and then opening band of resonances. No impact on fingers.
 j=touch+1
 low=unit(ring(air(t,R,43,210),86,2.33))
 e=step(f,j-9,j+4)*step(f,116,80)
 shimmer=air(t,R,325,1530)
 partials=[]
 for i,(freq,centre) in enumerate([(175,45),(233,58),(292,71),(418,87)]):
  y=unit(ring(shimmer,freq,6.36))*np.exp(-((f-centre)/16.)**2)
  partials.append(y)
 wind=(low*.827+sum(partials)*.731+air(t,R,276,528)*.26+.167*air(t,R,1176,2403))
 stage.put(time(25),wind*e,-32.43,pan*.628,'garden',-8.321,'the pause')
 for i,(d,p,lev,kind) in enumerate([(.622,.713,-39.26,False),(1.099,.493,-35.672,True)]):
  q0=breath(R,d,1.52,kind)
  y=np.interp(np.arange(0,len(q0),1.392),np.arange(len(q0)),q0)
  sound(stage,25,[22,93][i],'Seed',1,y,lev,'garden',-12.76,'breath under the canopy',near=1.47,roll=16.)
 for frame,d,pan,lev in [(24,.569,.09,-36.668),(37,.401,.054,-34.931),(68,.723,.032,-40.217),(91,.78,.386,-38.4)]:
  sound(stage,25,frame,'Seed',5,fabric(R,d,.54),lev,'garden',-12.63,'cuff and lining',near=1.86)

