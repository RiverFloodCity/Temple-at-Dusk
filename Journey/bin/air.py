"""Journey / near, reflected and distant sound, without score or dialogue.
The room is continuous across the cuts. Dry effects that meet picture
are retimed to their original source clocks before propagation."""
from propagation import *
import sys,runpy
sys.dont_write_bytecode=True
BOOK=sys.argv[1] if len(sys.argv)>1 else 'slate'
R=runpy.run_path('plans/'+BOOK+'.py')['rows']
ACT={};T={};L=0.
for r in R:
 n=int(r['id'][1:]);T[n]=L;ACT[n]=r;L+=r['sec']
T[0]=L
class Dubbing:
 def __init__(self):
  self.mix=np.zeros((int(L*FS),2),'f');self.events=[];self.refl={}
 def put(self,at,clip,vol=None,pan=0.,room=None,wet=-5.,tag='',lp=None):
  y=filt(clip,31.,lp) if lp else clip
  if vol is not None:y=y*(db(vol)/max(.000001,gain(y)))
  if y.ndim==1:y=pair(y,pan)
  if peak(y)<1e-7:return
  self.events.append((round(at,5),round(len(y)/FS,5),room,tag,round(float(level(gain(y))),1)))
  position(self.mix,y,at)
  if room:
   start=math.floor(at)-1
   if room not in self.refl:self.refl[room]=[]
   self.refl[room].append((at,db(wet)*y))
 def diffuse(self):
  for room,x in self.refl.items():
   offset=min(t for t,y in x);dt=max(t+len(y)/FS for t,y in x)-offset
   bus=np.zeros((nsm(dt)+2,2),'f')
   for t,y in x:position(bus,y,t-offset)
   ir=reflections(room)
   for c in [0,1]:position(self.mix[:,c],sig.oaconvolve(.77*bus[:,c]+.23*bus[:,1-c],ir[:,c]),offset)
  self.refl.clear()
  return self.mix
s=Dubbing()
def beds():
 # links deliberately anticipate changes in the picture, notably the terrace and tower
 for a,b,room,vol,window in [(1,6,'street',-32,.94),(6,10,'deck',-34,.85),(10,15,'gate',-36,.67),(15,19,'nave',-39,.19),(19,25,'nave',-38,.29),(25,28,'library',-42,.1),(28,34,'library',-41,.12),(34,35,'aloft',-34,.94),(35,38,'school',-37,.45),(38,43,'garden',-34,.82),(43,45,'cell',-42,.101),(45,56,'aloft',-32.4,.88),(56,47,'cabin',-40,.25),(47,50,'spire',-38.5,.24),(50,51,'aloft',-34,.86),(51,52,'pier',-36,.75),(52,54,'deck',-33.3,.88),(54,0,'evening',-32,.99)]:
  t0=T[a]-.76;t=secs(T[b]-T[a]+1.63);R0=rng('journey air '+room+str(a))
  low=interior(t,R0,.76+.28*window) if window<.5 else dust(t,R0,window)
  s.put(t0,low,vol,room=room,wet=-8.,tag='air / '+room)
  s.put(t0-.29,distant(t,R0,.87+.29*window),vol-10.+8.6*window,room=room,wet=-6.,tag='far lanes',lp=540+6550*window)
  if room in ['cell','library','spire','nave']:
   # quiet warm draught spilling through the reveal
   env=.65+.24*slow(t,R0,.15)+.084*slow(t,R0,1.1)
   w=(air(t,R0,151,410)+air(t,R0,461,1910)*.46)*env*taper(t,1.1,1.2)
   s.put(t0,w,-46.,.31,room,-1.9,'air in the reveal')
 for a,off,d,vol,side,room,size in [(1,1.6,6.72,-27.9,1,'street',.694),(2,2.3,8.52,-30.1,-1,'street',.58),(4,-1.86,5.43,-34.1,1,'street',1.4),(5,.9,6.2,-33,-1,'street',.84),(9,-1.33,5.92,-31.8,1,'deck',1.14),(10,.94,7.44,-34.9,1,'gate',1.2),(19,-1.4,7.32,-40.5,-1,'nave',.761),(34,-1.,5.84,-31.5,-1,'aloft',1.08),(41,-1.36,5.36,-37.1,1,'garden',1.42),(45,-1.,8.12,-31.8,-1,'aloft',.925),(50,-1.81,7.67,-33,1,'aloft',.861),(51,-.87,7.2,-37.4,-1,'pier',.831),(52,.41,9.41,-31.1,-1,'deck',.73),(54,-2.,8.71,-29.9,1,'evening',.687),(55,-1.86,8.23,-32.2,-1,'evening',1.216)]:
  fly(s,T[a]+off,d,vol,.827*side,-.897*side,room,size,focus=.474,fog=.66 if vol>-33 else .24,beacon='passing train / '+str(a))
def diegetic():
 # Local stems made for the first picture. Never lift the old dub.
 old={};p=0
 with open('../studio/shots.csv',encoding='utf-8-sig') as f:
  for q in csv.DictReader(f):
   old[q['id']]=(p,float(q['seconds']));p+=float(q['seconds'])
 def conform(num,room,levels):
  r=ACT[num];scene=r['scene'];prior,length=old[scene]
  end=length*24;step0=r.get('rate',1.)
  dx=(r.get('at',(end+1)/2)-.5)/24
  dur=r['sec'];source=prior+dx+step0*(secs(dur)-dur*.5)
  taper0=taper(secs(dur),.154,.34)
  for label,trim in levels.items():
   path=Path('../work/sound')/(label+'-dry.wav')
   x,sr=sf.read(path,dtype='float32',start=nsm(prior),frames=nsm(length))
   assert sr==FS
   xp=secs(length)
   y=np.stack([np.interp(source-prior,xp,v) for v in x.T],axis=1).astype('f')
   y*=taper0[:,None]*db(trim)
   # Only the distant reflection follows the viewer through the cut.
   s.put(T[num],y,room=room,wet=-3 if room in ('nave','library','cabin','spire') else -5.1,tag=r['id']+' / '+label,lp=4950 if label not in ['Practice','Court'] else 11750)
 for j in (7,9):conform(j,'deck',dict(Servos=-8 if j==7 else -5.4,Plant=-2.7,Steps=-4))
 for j in [11,13]:conform(j,'gate',dict(Steps=-3.6 if j==11 else -8.4,Cloth=-5.8))
 for j in [15,20,24]:conform(j,'nave',dict(Steps=-6.9 if j!=24 else -2.3,Cloth=-6.5 if j==20 else -3.))
 for j in [26,27,28,29]:conform(j,'library',dict(Mechanisms=.8 if j in (26,29)else -3.5))
 conform(29,'library',dict(Steps=-4,Cloth=-5.3))
 conform(36,'school',dict(Cloth=-4,Practice=1.7,Steps=-1.2))
 for j in [38,39,40,41,42]:
  conform(j,'garden',dict(Court=1.4 if j in (39,40) else -3.))
 conform(42,'garden',dict(Steps=-3,Cloth=-4))
 conform(56,'cabin',dict(Mechanisms=-.65))
 for j in [48,49]:conform(j,'spire',dict(Cloth=-1.3,Steps=-6))
 conform(51,'pier',dict(Cloth=-6.,Steps=-7.))
 for j in [52,53]:conform(j,'deck',dict(Mechanisms=2.6 if j==53 else -1.7))
def fixtures():
 # One-off sounds of the building: metal strip under pressure, cloth, bearings and louvers.
 R0=rng('Guide rail')
 def contact(shot,at,room,pan,vol,hz,fall):
  t=secs(.39+fall*5)
  bang=air(t,R0,68,1781)*shape(t,.0019,.019)
  for f0,w in [(hz,.389),(hz*1.82,.213),(hz*4.14,.15)]:
   bang+=sine(t,f0)*shape(t,.001,fall*w*2.8)*w
  s.put(T[shot]+at,bang,vol,pan,room,-3.45,'detent')
 for j,at,room in [(8,.58,'deck'),(8,2.66,'deck'),(14,1,'gate'),(18,-.49,'nave'),(25,.91,'nave'),(26,2.87,'library'),(30,1.8,'library'),(31,1.38,'library'),(32,.19,'library'),(43,.5,'cell'),(43,2.13,'cell'),(56,.34,'cabin'),(56,2.54,'spire'),(51,2.1,'pier')]:
  contact(j,at,room,R0.uniform(-.68,.68),R0.uniform(-43,-36.3) if j!=43 else -47,R0.uniform(70,310),R0.uniform(.043,.137))
 for j,off,d,level,room in [(16,1.8,4.6,-38,'nave'),(17,3.1,6.5,-35.4,'nave'),(20,.64,5.5,-37.8,'nave'),(21,-.2,3.7,-36.6,'nave'),(39,-.63,5.,-41.7,'garden'),(40,.31,6.,-37.7,'garden')]:
  t=secs(d);gust=step(t,.13,d*.38)*step(t,d-.1,d*.53)
  mod=np.clip(.568+.23*slow(t,R0,1.61)+.101*slow(t,R0,6.72),.045,1.26)
  roll=(air(t,R0,72,251)+.318*air(t,R0,353,1307)+.066*air(t,R0,1487,4356))*gust*mod
  s.put(T[j]+off,roll,level,-.31+.66*step(t,.13,d-.22),room,-3.2,'silk and air')
 t=secs(T[33]+2-T[30]);u=(1+.21*slow(t,R0,.521))
 shaft=air(t,R0,63,182)+.27*air(t,R0,235,1288)
 wob=sine(t,5.619+.13*slow(t,R0,2.1))
 bearing=unit(ring(air(t,R0,30,1600),184,11.7))*.52
 fric=(shaft*(1+.17*wob)+bearing)*u*taper(t,1.8,2.61)
 s.put(T[30]-.7,fric,-33,.39-.81*step(t,0,t[-1]),'library',-5,'bronze ball race')
 t=secs(7.25);env=step(t,.17,2.)*step(t,7.23,5.01)
 y=granular(t,R0,111,.00033)
 s.put(T[43]-.8,(.61*air(t,R0,214,612)+.13*air(t,R0,711,3400)+.038*y)*env,-41.6,-.08,'cell',-5.3,'three wicks')
 t=secs(2.8);env=step(t,.21,.74)*step(t,2.3,1.86)
 s.put(T[44]+1.43,(air(t,R0,46,156)+.27*air(t,R0,411,1219))*env,-37,.24,'cell',-3.,'louvre slide')
 contact(44,3.64,'cell',.26,-38.6,96.3,.122)
if __name__=='__main__':
 for proc in [beds,diegetic,fixtures]:
  proc();print(proc.__name__,len(s.events),flush=True)
 audio=s.diffuse();assert np.isfinite(audio).all()
 audio=filt(audio,31,16720,3)
 bass=sig.sosfiltfilt(butter(0.,89.,2),.5*(audio[:,0]-audio[:,1])).astype('f')
 audio[:,0]-=.64*bass;audio[:,1]+=.64*bass
 t=secs(.858);audio[:len(t)]*=step(t,0.,.818)[:,None]
 t=secs(3.8);audio[-len(t):]*=step(t,3.72,.26)[:,None]
 tmp=TEMP/'meter.wav';dest=TEMP/'Atrium.wav'
 sf.write(tmp,audio,FS,subtype='FLOAT');before=examine(tmp);print('pre',before,flush=True)
 out=limit(audio*db(-21.8-before['integrated']))
 sf.write(dest,out,FS,subtype='PCM_24')
 tmp.unlink()
 with open(TEMP/'Cues.csv','w',encoding='utf-8-sig')as f:
  w=csv.writer(f);w.writerow(['Start','Duration','Room','Cue','Loudest 50ms dB']);w.writerows(sorted(s.events))
 print('print',examine(dest),len(out),flush=True)

