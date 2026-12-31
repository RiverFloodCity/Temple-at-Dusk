"""North light. One continuous 154-second original environmental mix.

The audience is attached to the camera and glides without footsteps. The
gimbal, marks and speed of the camera never trigger mechanical sounds.
Dry sounds are synthesised here, at locations in the linked stage. Direct
sound accounts for relative motion of both listener and emitter. The
early field uses the measured distribution of visible surfaces. The late
field is a set of five overlapping spaces, not an architectural simulation.

Run qa/route_index.py and qa/earshot.py from Blender first.
Run this file with the project's Python environment.
"""
from acoustics import *
from mastering import limit,examine
from foley import impact,link,fabric
from atmosphere import dust,interior,distant
from scipy.ndimage import gaussian_filter1d
import argparse

FOLDER=ROOT/'work/trajectory'
SCENE=ROOT/'delivery/Documentation/Ledger'
FRAMES=3696
SEC=FRAMES/24
SAMPLES=FRAMES*2000
ARRAY=(SAMPLES,2)
SPEED=343.
DUR=np.arange(FRAMES,dtype=float)/24
LEVELS={'lock':-2.4,'deck':-4.6,'gate':-1.6,'nave':.5,'library':-.4}
ROOMS['lock']=(24,24,(2.76,5.65,2.84),(.881,.553,.349),'y')
def at(t,x,y):
 if np.ndim(y)==1:return np.interp(t,x,y)
 return np.stack([np.interp(t,x,q) for q in np.asarray(y).T],axis=-1)
def soften(x,seconds):
 return gaussian_filter1d(x,24*seconds,axis=0,mode='nearest')
def power(x):
 return np.sqrt(np.maximum(0.,x))
def dot(a,b):return np.sum(a*b,axis=-1)
def zone(t,a,b,c,d):return step(t,a,b)*step(t,d,c)
def read():
 track=np.genfromtxt(SCENE/'NorthLight.csv',delimiter=',',skip_header=1)
 assert track.shape==(FRAMES,8)
 x=np.load(FOLDER/'NorthLight.returns.npz')
 f=x['frames']-1
 assert f[0]==0 and f[-1]==FRAMES-1
 d=x['distance'][:,:96]
 incidence=x['cosines'][:,:96]
 directions=x['directions'][:96]
 assert d.shape==(617,96)
 nearby=step(d,30.,3.)*(.48+.52*incidence)
 def lerp(y,width=.19):return soften(at(DUR,DUR[f],y),width)
 field={'open':lerp(np.mean(step(d,59.,130.),axis=1)),
        'left':lerp(np.average(nearby,weights=step(directions[:,0],-.07,-.72),axis=1)),
        'right':lerp(np.average(nearby,weights=step(directions[:,0],.07,.72),axis=1)),
        'walls':lerp(np.mean(nearby,axis=1)),
        'step':lerp(np.percentile(d,[18,50,82],axis=1).T)}
 return track,field,x

# Design distinct sound sources, not a time-stretched library loop.
def sleeve(R,d):
 t=secs(d)
 return filt(fabric(R,d,.78),93.,6921.)*(.66+.31*slow(t,R,5.113))
def gas(R,d,pressure=1.,nozzle=.93):
 t=secs(d);speed=R.uniform(5.2,16.)
 a=air(t,R,788,6148)
 fray=.63+.37*np.tanh(.613*slow(t,R,speed)+.52*air(t,R,14,81))
 y=.539*a+.278*air(t,R,2317,9156)*fray+.271*air(t,R,280,1829)
 y+=.226*unit(ring(a,3177*nozzle,4.8))
 return y*taper(t,.032, min(d*.51,.83))*(.65+.35*fray)*np.exp(-pressure*t/d)
def stress(R,mass=1.,hard=1.):
 t=secs(.663)
 x=impact(t,R,R.uniform(69.,244.)/mass,1.76,.13,hard)
 x=x/peak(x)
 for _ in range(R.integers(1,4)):
  ping=air(t,R,284.,11651)*shape(t,.00017,R.uniform(.0004,.001))
  trail=ring(ping,R.uniform(1510.,3896.)/mass,R.uniform(32.,77.))
  position(x,hard*R.uniform(.101,.412)*trail/peak(trail),R.uniform(.013,.076))
 return x
def cooling(R,d,size=1.):
 t=secs(d)
 # Air through a large grille, a worn bearing, and the residual spin
 # of a pressure pump. All three idle rates wander independently.
 rate=1.+.024*slow(t,R,.333)+.0028*slow(t,R,5.)
 flow=air(t,R,43,193)+.412*air(t,R,131,622)+.193*air(t,R,872,2401)
 flutter=(.77+.23*sine(t,(23.88+1.35*slow(t,R,2.821))*rate))
 contact=granular(t,R,len(t)/9,.0008)*.181
 motor=ring(flow+contact,173./size,3.7)+.617*ring(flow,R.uniform(92.,147.)/size,4.71)
 return (.491*flow*flutter+.568*motor+.072*air(t,R,1436.,5376.)+.253*contact)*(.86+.139*slow(t,R,.422))
def craft(R,d,scale=1.):
 t=secs(d)
 # A distant vessel heard through traffic. Spectral energy shifts
 # through three rough bands. Pitch comes from position and motion.
 rumble=air(t,R,54/scale,123/scale,3)
 turbine=unit(ring(air(t,R,69.,1204.),283./scale,9.1))
 loose=air(t,R,1060.,3887.)
 drift=1.+.083*slow(t,R,.704)+.09*slow(t,R,.247)
 rattle=.68+.32*air(t,R,18.,36.)
 brake=np.tanh(.918*rumble+.255*rattle*turbine+.117*turbine+.064*loose)
 stream=air(t,R,529.,2251.)*(.39+.61*np.abs(turbine))
 return (brake+.248*rumble+.11*air(t,R,105.,385.)+.087*stream)*drift
def servo(R,d,weight=1.):
 t=secs(d)
 v=step(t,.081,d*.367)*step(t,d-.034,.791*d)
 strain=air(t,R,140.,928.)
 grain=granular(t,R,len(t)/54,.00013)
 motor=unit(ring(grain,R.uniform(491.,823.)/weight,6.7))
 y=air(t,R,58.,176.)+.333*strain+.42*motor+.025*air(t,R,1937.,8239.)
 return y*v*(.62+.38*sine(t,(32.8*v+4.915)*(1.+.043*slow(t,R,3.32))))
def glass(R,d):
 t=secs(d);grain=granular(t,R,R.integers(68,377),.000097)
 f=R.uniform(1316.,3238.)
 return filt(grain,734.,7237.)*.461+unit(ring(grain,f,R.uniform(12,34)))*.52

class Rail:
 def __init__(self):
  track,self.field,self.probes=read()
  self.track=track
  self.xyz=track[:,3:6]
  self.yaw=np.deg2rad(track[:,6])
  self.dry=np.zeros(ARRAY,'f')
  self.feed=np.zeros(ARRAY,'f')
  self.events=[]
  self.room={
   'lock':step(DUR,5.8,2.54),
   'deck':zone(DUR,2.5,5.8,62.,71.),
   'gate':zone(DUR,57.,69.,77.5,84.),
   'nave':zone(DUR,72.,81.,109.,117.),
   'library':step(DUR,111.,120.)}
 def meter(self,line,signal):
  print(line,round(float(level(rms(signal))),2),round(float(level(peak(signal))),2),flush=True)
 def route(self,mark,seconds,pos):
  # Compute retarded time at 240 Hz, resample the dry waveform once.
  # Distance is from the emitted position to the receiver at arrival.
  delay=np.zeros_like(seconds)
  for j in range(3):
   direction=pos-at(seconds+delay,DUR,self.xyz)
   distance=np.maximum(.16,np.linalg.norm(direction,axis=1))
   delay=distance/SPEED
  heading=at(seconds+delay,DUR,self.yaw)
  ray=direction/distance[:,None]
  c=np.cos(heading);s=np.sin(heading)
  pan=ray[:,0]*c-ray[:,1]*s
  depth=ray[:,0]*s+ray[:,1]*c
  a=seconds+delay
  assert (np.diff(a)>0).all(),mark
  return a,distance,pan,depth
 def point(self,start,source,wave,volume,mark,spread=.87,wet=-5.,fall=.86,radius=4.,env=None,shelf=.94):
  # Fast motion is confined to the source path, never the playback clock.
  stop=start+(len(wave)-1)/FS
  times=np.linspace(start,stop,max(12,1+math.ceil((stop-start)*240)))
  src=np.zeros((len(times),3))+np.asarray(source(times) if callable(source) else source)
  arrival,distance,pan,depth=self.route(mark,times,src)
  level0=volume-level(gain(wave))
  head=step(depth,-.89,.783)
  near=power((radius**2+9.)/(radius**2+distance**2))**fall
  # Preserve the bed in a mono fold-down and leave deep bass centred.
  near*=.844+.156*head
  k=pan*spread
  t=np.arange(nsm(arrival[0]),nsm(arrival[-1])+1)/FS
  scale=near*db(level0)*(env(times-start) if env is not None else 1.)
  index=np.arange(len(wave))/FS
  dr=np.asarray(wave,dtype='f')
  dull=filt(dr,26.,984.,2);bass=filt(dull,0.,146.)
  sparkle=dr-dull
  vis=shelf*(.56+.44*head)*np.exp(-.0052*distance)
  result=np.empty((len(t),2),'f')
  for j,s in enumerate([-1.,1.]):
   emit=at(t,arrival-s*.000243*k,times-start)
   wall=vis*(.83+.17*k*s)
   mid=power(1.+k*s)
   signal=np.interp(emit,index,dull-bass).astype('f')
   signal+=np.interp(emit,index,sparkle).astype('f')*curve(t,arrival,wall)
   signal*=curve(t,arrival,scale*mid)
   b0=np.interp(emit,index,bass).astype('f')
   result[:,j]=signal+b0*curve(t,arrival,scale*power(1.+.32*k*s))
  f=np.linspace(0.,1.,min(135,len(result)//4),dtype='f')[:,None]
  result[:len(f)]*=f;result[-len(f):]*=f[::-1]
  position(self.dry,result,t[0])
  position(self.feed,result*db(wet),t[0])
  i=int(np.argmin(distance))
  self.events.append([mark,round(start,4),round(arrival[0],4),round(arrival[-1],4),
       *(round(float(x),3) for x in src[i]),round(distance[i],3),round(pan[i],3),
       round(float(level(gain(result))),2),round(wet,2)])
 def bed(self,start,sound,level0,env,room=-13.2):
  t=secs(len(sound)/FS)+start
  signal=sound*(np.asarray(env(t)*db(level0)/rms(sound),'f'))[:,None]
  position(self.dry,signal,start);position(self.feed,signal*db(room),start)
 def next_to(self,sec):
  return at(np.asarray(sec),DUR,self.xyz)
 def environment(self):
  # Overlap continuous strips of air. Keep the air mass moving through
  # the bronze gate even when most of the city has fallen away.
  R=rng('western weather')
  street=step(self.field['open'],.012,.446)
  inward=step(self.xyz[:,1],-9.,19.)
  inside=step(self.xyz[:,0],25.,39.)*step(DUR,108.,117.)
  vent=at(DUR,[0,2.9,4.8,5.8,39,58,62,66,71,77,109,114,117,124,130,142,154],
                  [.12,.17,.86,1.,1.,1.,.94,.82,.66,.07,.01,0.,.11,.2,.13,.1,.05])
  gust=soften(power(street)*.74+vent*.322,.12)
  self.bed(.0,dust(secs(86.),R,1.08),-34.3,lambda t:curve(t,DUR,.041+1.136*gust)*step(t,85.,78.),-13.)
  self.bed(.0,distant(secs(84.),R,.79),-35.32,lambda t:curve(t,DUR,.024+.974*power(gust))*step(t,83.,79.),-10.3)
  # Several thousand metres of imagined depth below the platform.
  r=secs(78.);y=stereo(r,R,39,94,.351)+.483*stereo(r,R,89,162,.712)
  self.bed(.0,y,-39.7,lambda t:curve(t,DUR,gust)*step(t,.4,7.)*step(t,77.5,60.),-11.)
  self.bed(.0,interior(secs(11.),R,.733),-37.,lambda t:step(t,8.3,2.7),-8.)
  self.bed(58.,interior(secs(67.),R,.85),-35.,
       lambda t:curve(t,DUR,.51+.517*inward-.28*inside)*zone(t,58.,72.,108.,124.),-4.)
  self.bed(101.,interior(secs(53.),R,.769),-36.1,
       lambda t:step(t,104.,115.)*(.714+.621*zone(t,113.,117.,124.,127.)),-7.)
  # Passing piers break the wind at the microphones asymmetrically.
  breeze=secs(63.);wall=np.column_stack([self.field[x] for x in ('left','right')])
  pressure=np.clip(1.22-at(breeze+22.,DUR,wall)*1.31,.14,1.)
  r=stereo(breeze,R,137,613,.82)+stereo(breeze,R,740.,4021.,.814)*.246
  self.bed(22.,r*pressure.astype('f'),-39.41,lambda t:zone(t,23.,35.,64.,84.),-13.7)
  self.meter('air',self.dry)

 def vessels(self):
  # Local transform from atelier/procession.py. Hull and airlock are
  # measured on the same ship that appears at the beginning of the film.
  R=rng('shore batteries')
  with np.load(HERE/'motion/S24.npz') as data:
   def world(name):
    return np.array([24.64,-186.4,-4.422])+np.array([-1.,-1.,1.])*data[name].reshape((-1,3))[0]
   latch=world('lock');aft=world('aft')
  right=np.array([.662,.749,0.])
  self.point(-3.2,aft,cooling(R,34.,1.27),-23.5,'01  Aftercooler',.81,-9.,.94,13.,env=lambda t:step(t,33.,26.))
  self.point(-2.,latch+right*.89,cooling(R,16.9,.71),-28.53,'02  Pump under floor',.934,-3.,1.53,1.549,env=lambda t:step(t,16.2,10.8))
  # Preload in the raised boarding plate. A long hiss gives way to the deck.
  self.point(.747,latch-right*.673,stress(R,.93,.62),-29.4,'03  Retainer',wet=-4.)
  self.point(1.14,latch+right*.76,gas(R,3.88,1.76,.8),-30.21,'04  Bypass',.81,-2.7,1.44,1.09)
  self.point(3.6,latch-right*.911,link(R,.75),-36.3,'05  Coupling',wet=-5.)
  self.point(4.832,latch+np.array([-.39,.47,-.72]),stress(R,1.54,.376),-30.7,'06  Deck spring',wet=-7.8)
  self.point(6.63,(26.65,-189.54,-3.44),gas(R,2.796,.713,1.15),-32.371,'07  Steam at hull',.771,-8.,1.47,1.61)
  for i,k in enumerate((3.81,6.86,10.312,11.425,13.931,18.778)):
   pos=np.array([32.08,-194.,.33])+R.uniform(-2.67,1.44,3)
   self.point(k,pos,stress(R,R.uniform(.71,1.632)),R.uniform(-37.,-31.),'08  Cooling alloy %02d'%i,wet=-9.,radius=6.)
  def passby(t0,rel,v,length,level0,mass,caption):
   origin=self.next_to(t0)+rel
   d=np.asarray(v)
   def source(t):return origin+(t-t0)[:,None]*d
   self.point(t0-length/2.,source,craft(R,length,mass),level0,caption,.94,-11.,1.,19.,
     env=lambda t:zone(t,.0,.295*length,.748*length,length))
  # Transit outside the empty stage. Most of the sound travels up from
  # a lower lane. The large, slow vessel sweeps beyond the buttresses.
  passby(15.91,[-34.,13.,-31.],[12.,26.,2.3],12.41,-22.1,.721,'09  Lower lane • northbound')
  passby(21.715,[49.,-14.,-42.],[-12.,-48.,-.76],9.,-22.6,.637,'10  Lower lane • return')
  passby(36.43,[31.,18.,-49.],[22.,-36.,4.1],17.45,-17.7,1.76,'11  Cross freight')
  passby(47.98,[-37.,-4.,-12.],[3.61,54.,-.51],9.622,-23.1,.738,'12  Traffic in the cut')
  passby(62.3,[-41.,-51.,-12.],[-23.,22.,-3.32],17.15,-19.911,1.12,'13  Last passage')
  # Gentle singing of wind at irregular joints, never pitched in sequence.
  for i,(y,s,ch) in enumerate([(-146.,1.,.95),(-126.1,-1.,1.24),(-92.93,1.,1.342),(-62.8,-1.,1.479)]):
   t0=DUR[np.argmin(np.abs(self.xyz[:,1]-y))]
   td=secs(13.4);excite=air(td,R,236.,2793.)
   row=ring(excite,684./ch,2.7)+.372*ring(excite,1382./ch,7.6)
   row+=.18*air(td,R,1922.,6517.)
   row*=taper(td,4.34,4.7)*(.67+.24*slow(td,R,.982))
   self.point(t0-6.7,(8.21*s,y,-3.24),row,-28.81,'14  Joint in side rail %02d'%i,.72,-5.,1.152,4.)
  self.meter('traffic',self.dry)

 def building(self):
  R=rng('mineral texture')
  # No sound of walking under this camera. Objects beyond the frame
  # answer the empty halls. The main doors are already open.
  for i,(p,centre,loud) in enumerate([((-6.208,-12.613,2.69),65.5,-37.),((6.008,1.312,5.68),72.5,-33.316)]):
   self.point(centre-8.,p,cooling(R,16.,1.23),loud,'15  Gate flue %d'%i,.795,-4.,1.,5.,env=lambda u:zone(u,0.,4.,12.,16.))
  self.point(68.523,(-6.31,-8.42,7.3),stress(R,1.67,.515),-31.8,'16  Shoulder of bronze',.682,1.,radius=8.)
  self.point(72.14,(7.337,.416,2.852),link(R,1.841),-31.1,'17  Latch in the return',.845,3.,radius=6.)
  self.point(72.211,(7.431,.611,2.343),gas(R,1.771,1.82),-31.93,'18  Intake under stairs',wet=-.721,radius=8.)
  for i,t0 in enumerate([79.441,86.39,99.4,107.696]):
   pos=self.next_to(t0)
   pos[0]=(-1. if i in [1,2] else 1.)*10.487
   pos[1]=8.225+10.68*round((pos[1]-8.225)/10.68)
   pos[2]=R.uniform(4.6,9.1)
   self.point(t0,pos,sleeve(R,R.uniform(.812,1.77)),-31.8,'19  Hanging fabric %d'%i,wet=3.,radius=8.3,shelf=.766)
  for i,t0 in enumerate((81.213,81.966,96.179,113.12)):
   pos=[(-22.1 if i<2 else 22.3),32.2 if i<2 else 75.69,4.91]
   self.point(t0,pos,stress(R,2.61,.49),-26.41 if i<2 else -26.7,'20  Offstage latch %d'%i,wet=5.,radius=10.,shelf=.79)
  self.point(87.55,(-23.1,65.71,11.75),servo(R,5.74,1.161),-25.73,'21  High dais',wet=4.,radius=18.,shelf=.36)
  # Service lift beyond the west turn, heard first through the stone.
  q=(-16.155,88.242,2.932)
  self.point(99.7,q,servo(R,4.383,1.73),-25.81,'22  Cross-gallery lift',.722,2.7,1.1,12.,shelf=.51)
  self.point(103.721,q,stress(R,1.63,.387),-25.03,'23  Lift stops',.517,5.4,1.1,17.)
  self.point(103.832,q,link(R,2.18),-25.72,'24  Second return',.594,4.5,1.1,17.)
  # High, wind-driven cloth wakes up only as the sunlit bays open
  # beside the camera. The last two grilles are occluded by the arch.
  P=rng('elastic creak')
  for j,(t0,s) in enumerate([(79.31,-1.),(93.18,1.),(107.26,-1.)]):
   pos=(s*18.2,self.next_to(t0)[1]+4.,12.03)
   h=secs(10.2);knots=step(h,.0,4.81)*step(h,10.13,5.51)
   feel=unit(ring(air(h,P,303.,3183.),755.,2.62))
   r=feel+.491*air(h,P,2104.,6063.,3)
   r*=knots*(.59+.301*slow(h,P,.717)+.174*slow(h,P,6.4))
   self.point(t0-5.1,pos,r,-28.62,'20b  High opening %02d'%j,.748,.25,radius=14.,shelf=.69)
  self.meter('gallery',self.dry)

 def readers(self):
  R=rng('bronze sleeves')
  # Scrubbers hidden in the writing gallery alternate across the
  # passage. Let the next aperture interrupt the closest grille.
  for j,s in [(0,-1.),(2,1.),(4,-1.)]:
   p=(27.716+2.301+j*4.28,88.325-3.451*s,1.28)
   centre=DUR[np.argmin(np.linalg.norm(self.xyz-p,axis=1))]
   self.point(centre-5.,p,cooling(R,10.,.64),-36.3,'25  Return grille %d'%j,.79,-7.,1.22,1.71,env=lambda t:zone(t,0.,2.,7.8,10.))
  self.point(122.83,(51.,89.751,1.16),glass(R,.149),-40.3,'26  Door scanner',.83,-6.)
  self.point(123.11,(51.,89.736,1.16),servo(R,.551,.56),-37.2,'27  Scanner retracts',.87,-3.,shelf=.691)
  index=(90.37-23.729,88.325-1.612,1.06)
  self.point(126.6,index,cooling(R,13.91,.676),-39.7,'28  Index table fan',.78,-3.84,1.12,2.63,env=lambda t:zone(t,0.,2.37,11.1,13.91))
  for i,t0 in enumerate((128.1,131.641,132.37,135.,139.4)):
   loc=([index[0],index[1]+.24,index[2]] if i in [1,2] else (R.uniform(65.,84.),88.325+(-4.291 if i==0 else 4.291),R.uniform(2.1,4.4)))
   self.point(t0,loc,glass(R,R.uniform(.37,.93)),R.uniform(-39.7,-35.5),'29  Data pulse %d'%i,.934,-1.,radius=4.3)
  # A bronze armillary at the crossing. The bearings are quiet enough
  # that the upper stacks are heard in its gaps.
  hub=(90.37,88.325,2.53)
  self.point(138.64,hub,cooling(R,19.,1.78),-35.42,'30  Instrument casing',.771,-2.,radius=3.72,env=lambda t:step(t,0.,4.4))
  for i,(t0,d) in enumerate([(143.36,2.751),(148.619,1.832)]):
   pos=hub+np.array([(-1.)**i*1.26,-1.2,1.303])
   self.point(t0,pos,servo(R,d,.86),-34.61,'31  Spindle %d'%i,.83,-.81,radius=3.6,shelf=.551)
   self.point(t0+d-.108,pos,link(R,1.83),-32.17,'32  Bearing %d'%i,.78,2.,radius=3.4,shelf=.61)
  P=rng('cooling shutters')
  for j,(pos,t0) in enumerate([((65.71,93.324,2.73),131.17),((79.312,83.112,1.505),137.18),((95.13,84.257,3.629),146.235)]):
   self.point(t0,pos,gas(P,3.024,2.462,.77),-35.81,'33  Shutter air %02d'%j,.89,-1.,radius=4.7,shelf=.69)
  self.meter('dry',self.dry)

 def early(self):
  # Recalculate the early pressure field at two stations per second,
  # interpolating adjacent responses with a partition of unity. The
  # captured angular samples are a distribution of nearby reflectors.
  notes=self.probes
  c=notes['directions'][:96]
  scatter=rng('early reflections on stone')
  polarity=scatter.choice([-1.,1.],96)
  fields=np.zeros_like(self.feed)
  source=filt(self.feed,87,6550)
  reach=.243*FS
  period=FS//2
  offset=scatter.uniform(.0009,.002853,96)
  for i in range(0,len(notes['frames']),2):
   now=nsm((notes['frames'][i]-1)/24)
   r=notes['distance'][i,:96]
   cost=notes['cosines'][i,:96]
   weight=np.where(r<40.,(.27+.73*cost)/(1.+r*.283)**1.26,0.)*step(r,40.,26.)
   a,b=max(0,now-period),min(SAMPLES,now+period)
   if not weight.any() or b<=a:continue
   envelope=.5+.5*np.cos(math.pi*(np.arange(a,b)-now)/period)
   chain=source[a:b]*envelope.astype('f')[:,None]
   filt0=np.zeros((int(reach),2),'f')
   floor=np.maximum(1.,np.linalg.norm(weight))
   for j,ear in enumerate([-1.,1.]):
    gain0=power(1.+.832*ear*c[:,0])*polarity*weight
    samples=(2.*r/SPEED+offset-.000231*ear*c[:,0])*FS
    ok=(samples>0)&(samples<reach-1)
    idx=samples[ok].astype('i');frac=samples[ok]-idx
    np.add.at(filt0[:,j],idx,(1.-frac)*gain0[ok])
    np.add.at(filt0[:,j],idx+1,frac*gain0[ok])
   entry=.397*(chain*.67+.33*chain[:,::-1])
   y=sig.fftconvolve(entry,filt0/floor,axes=0)
   fields[a:min(a+len(y),SAMPLES)]+=y[:SAMPLES-a]
  self.meter('early',fields)
  return fields
 def late(self):
  t=np.arange(SAMPLES,dtype='f')/FS
  mixed=np.zeros_like(self.dry)
  for name,keys in self.room.items():
   active=np.nonzero(keys>1.e-5)[0]
   lo=max(0,int(active[0]-2)*2000);hi=min(SAMPLES,int(active[-1]+3)*2000)
   kernel=reflections(name)
   feed=self.feed[lo:hi].copy()
   feed*=power(curve(t[lo:hi],DUR,keys))[:,None]
   feed=.67*feed+.33*feed[:,::-1]
   # Distant, decorrelated tails. The dense field recedes under
   # open sky. Reflections at the gate persist into the high hall.
   y=sig.oaconvolve(feed,kernel,axes=0)
   size=min(lo+len(y),SAMPLES)-lo
   pressure=curve(t[lo:lo+size],DUR,.524+.779*power(self.field['walls']))
   mixed[lo:lo+size]+=y[:size]*(db(LEVELS[name])*pressure[:,None])
  self.meter('late',mixed)
  return mixed
 def log(self,outdir):
  with (outdir/'Diegetic.csv').open('w',encoding='utf-8-sig',newline='') as out:
   w=csv.writer(out)
   w.writerow('event start_s arrival_s end_s x y z min_m pan_at_nearest dry_dbfs_50ms send_db'.split())
   w.writerows(sorted(self.events,key=lambda e:e[2]))
  fields=self.field
  summary=np.c_[self.track[:,0],self.track[:,2],fields['open'],fields['walls'],
        fields['left'],fields['right'],fields['step']]
  np.savetxt(outdir/'Aperture.csv',summary,delimiter=',',
    fmt=['%d']+['%.4f']*8,comments='',header='frame,metres,visible_open,nearby,left,right,p18_m,p50_m,p82_m')

def mastering(stereo,folder,volume):
 # Match the main film's dynamics without forcing the inner room
 # up to the level of the return platform.
 assert stereo.shape==ARRAY and np.isfinite(stereo).all()
 stereo=filt(stereo,31.,17550.,3)
 origin=sig.sosfiltfilt(butter(0.,93.),.5*(stereo[:,0]-stereo[:,1])).astype('f')
 stereo[:,0]-=origin*.65;stereo[:,1]+=origin*.65
 t=secs(1.);stereo[:len(t)]*=step(t,.008,.783)[:,None]
 t=secs(4.);stereo[-len(t):]*=step(t,3.951,.917)[:,None]
 path=folder/'NorthLight.wav'
 tmp=folder/'Room.incoming.wav'
 sf.write(tmp,stereo,FS,subtype='FLOAT')
 stats=examine(tmp);print('raw',stats,flush=True)
 adj=volume-stats['integrated']
 for i in range(3):
  x=limit(stereo*db(adj),-2.67)
  r=rng('brass quantizer')
  x+=(r.random(x.shape,dtype='f')-r.random(x.shape,dtype='f'))*2.**-23
  x[-1920:]=0.;x[:360]=0.
  sf.write(tmp,x,FS,subtype='PCM_24')
  test=examine(tmp)
  if abs(test['integrated']-volume)<.24 and test['peak']<-1.73:break
  adj+=min(volume-test['integrated'],-2.1-test['peak'])
 else:raise ValueError('Reassess mix '+str(test))
 pl=x.reshape((-1,FS,2))
 record=[]
 for i,x0 in enumerate(pl):
  corr=np.corrcoef(x0.T)[0,1]
  mono=x0.mean(1)
  record.append((i,level(rms(x0)),level(peak(x0)),level(rms(x0[:,0])/rms(x0[:,1])),corr,level(rms(mono)/rms(x0))))
 np.savetxt(folder/'Monitor.csv',record,delimiter=',',comments='',header='seconds,rms_dbfs,peak_dbfs,lr_db,corr,fold_db',fmt=['%d']+['%.3f']*5)
 print('range by seconds',np.round(np.percentile(np.array(record)[1:-2,1:],[0,50,100],axis=0),2),flush=True)
 assert sf.info(tmp).frames==SAMPLES
 tmp.replace(path)
 (folder/'Environment.json').write_text(json.dumps(dict(audio=test,frames=FRAMES,rate=FS,depth=24,source='Original, North Light',stations=617,convolution='first returns at 2 Hz + five room fields'),ensure_ascii=False,indent=2)+'\n')
 print(str(path),test,flush=True)
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--take',default='')
 p.add_argument('--volume',type=float,default=-20.9)
 p.add_argument('--split',action='store_true')
 p.add_argument('--dry',action='store_true')
 p.add_argument('--refresh',action='store_true')
 a=p.parse_args()
 folder=(FOLDER/a.take).resolve()
 if not folder.is_relative_to(FOLDER):raise ValueError('Use a subdirectory in work/trajectory')
 if not a.refresh and (folder/'NorthLight.wav').exists():raise FileExistsError('Use --take to preserve the previous print')
 folder.mkdir(exist_ok=True,parents=True)
 rail=Rail()
 rail.environment()
 rail.vessels()
 rail.building()
 rail.readers()
 rail.log(folder)
 mix=rail.dry.copy()
 if not a.dry:
  stage={'Floor':rail.dry,'Nearby':rail.early(),'Room':rail.late()}
  mix+=stage['Nearby']+stage['Room']
  if a.split:
   for name,source in stage.items():sf.write(folder/(name+'.wav'),source,FS,subtype='FLOAT')
 mastering(mix,folder,a.volume)
if __name__=='__main__':main()

