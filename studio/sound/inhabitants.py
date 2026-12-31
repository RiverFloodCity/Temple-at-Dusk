"""Small events. A leaf across the sill, a pause before speaking, buckles, woven sleeves."""
from acoustics import *
from spot import sound,track
# Cloth beats, in cue order. Let a few pupils answer across the practice
# floor, and alternate chair sounds around the circumference of the council.
movement={
 3:'Issa Nalo',5:'Issa Nalo Eran',7:'Nalo Nalo',10:'Milo Sora Nima',
 13:'Milo Rani Kei',16:'Suvi Salme Ysol',
 4:'Bari Kesen Kesen Bari',6:'Issa Issa Eran Nalo Oren Issa Oren',
 8:'Nalo Maela Maela Maela Nalo',9:'Nalo Nalo',
 11:'Kei Sora Kei Milo Sora Kei Rani',12:'Sora Rani',14:'Ruen',
 15:'Oren Suvi Una',17:'Ysol Ysol Oren Thenn Salme Thenn Voll',
 18:'Thenn Salme Ilu Ilu',19:'Eran Dari Vela Eran',
 20:'Vela Eran Vela Vela Eran Vela Vela',21:'Vela Eran Vela'}
wrists={(4,19):'Bari',(4,72):'Kesen',(6,30):'Issa',(6,77):'Oren',(8,52):'Maela',(9,54):'Nalo',
        (11,46):'Kei',(15,39):'Suvi',(17,18):'Ysol',(17,128):'Thenn',(19,22):'Eran',(20,93):'Vela',(21,21):'Vela'}
speakers={6:'Oren',8:'Maela',9:'Nalo',11:'Kei',14:'Ruen',15:'Suvi',17:'Ruen',18:'Ilu',20:'Vela'}
seated={(14,61):'Ruen',(16,14):'Suvi',(16,69):'Oren',(16,131):'Ysol',(17,39):'Una',(17,64):'Ruen',(17,121):'Thenn',(18,30):'Salme',(18,89):'Ilu'}
from foley import impact,link,step_pair,profile,leather,fabric
def canopy(stage):
 stage.lay('Court')
 R=rng('gingko')
 u=R.uniform
 for j in range(5):
  t=secs(11.6)
  gust=step(t,.12+j*.13,2.14+j*.39)*step(t,11.38,10.73)
  gust*=np.clip(.68+slow(t,R,.823)*.24+slow(t,R,3.1)*.096,.14,1.37)
  grain=np.zeros(len(t),dtype='f')
  # Thousands of tiny contacts grouped into distinct, differently sized gusts.
  for freq,decay,count,mag in ((1213,.0016,5200,.74),(2940,.0006,4100,.8),(5631,.00024,13000,.41),(9138,.00011,18022,.21)):
   excit=granular(t,R,count,decay)
   y=unit(ring(excit,freq*u(.85,1.1),u(.81,2.16)))
   grain+=mag*y
  grain+=air(t,R,177,706)*.72+air(t,R,690,2604)*.513
  w1=1.+slow(t,R,13)*.181+slow(t,R,34)*.158
  w2=np.clip(.7+slow(t,R,1.2)*.23+slow(t,R,5.7)*.111,.14,1.632)
  stage.put(time(12)-.03,grain*w1*w2,-40.1+u(-1.,1.),(-.866+j*.433)+.084*slow(t,R,.21),'garden',-11.,'wind in leaf cluster',env=gust)
 for offset,d,vol,pan in ((.61,.763,-44.2,.611),(1.81,.421,-41.51,.39),(3.74,.611,-39.68,.6),(5.27,.43,-38.44,-.41),(6.75,.973,-39.54,-.33),(8.11,.542,-37.14,.47),(9.24,1.07,-39.1,.633),(9.82,.441,-39.64,-.434)):
  t=secs(d)
  w=filt(granular(t,R,d*1147,.000104),856,13191)
  p=unit(ring(w,923,1.6))+.681*w+.49*air(t,R,2145,5771)
  e=taper(t,.335*d,.51*d)*(.6+.33*slow(t,R,11.))
  stage.put(time(12)+offset,p*e,vol,pan-.46*step(t,.0,d),'garden',-7.4,'dry leaf brushes paving')
 for offset,d,pan in [(2.377,1.16,.37),(6.341,1.42,.174),(9.762,.772,-.214)]:
  t=secs(d)
  e=air(t,R,154,866)*.49+unit(ring(granular(t,R,311,.0017),224.,8.6))+.53*air(t,R,65,211)
  e*=taper(t,d*.322,d*.422)*np.maximum(.12,1.+slow(t,R,11)*.49)
  stage.put(time(12)+offset,e,-40.,pan,'garden',-6.,'wood under torque')
def breath(R,d,kind=.65,out=True):
 t=secs(d);k=R.uniform(.911,1.104)
 throat=air(t,R,87,2806)
 width=.85 if out else 1.13
 y=unit(ring(throat,(367+97*kind)*k,1.74))*.52
 y+=unit(ring(throat,1314*k*width,3.1))*.82
 y+=.514*unit(ring(throat,2317*k,4.2))+.18*air(t,R,3630,7584)+.31*air(t,R,191,681)
 if out:
  y+=.41*unit(ring(throat,230*k,4.6));env=taper(t,d*.286,d*.613)
 else:env=taper(t,d*.57,d*.351)
 return y*env*(1.+.151*slow(t,R,8.)+.076*slow(t,R,23.))
def seat(R,d):
 t=secs(d)
 crackle=granular(t,R,d*328,.00067)
 scrape=ring(crackle,R.uniform(413,614),3.11)+.61*ring(crackle,R.uniform(142,374),6.88)
 low=air(t,R,113,427)*.6+air(t,R,37,160)*.411
 w=unit(scrape)+low+.164*air(t,R,1411,3363)
 return w*taper(t,d*.16,d*.49)*(1.+.323*slow(t,R,8.544)+.136*slow(t,R,28.))
def clothturns(stage):
 stage.lay('Cloth')
 R=rng('movement')
 for scene,room,events in [
  (3,'gate',[(15,.51,-38.,-.27),(87,.57,-38.6,.331)]),
  (4,'gate',[(11,.61,-31.52,-.57),(33,.629,-35.18,.27),(55,.79,-31.2,.49),(96,.632,-33.4,-.46)]),
  (5,'nave',[(32,1.34,-37.31,-.63),(86,1.39,-40.74,.53),(143,.64,-35.24,.46)]),
  (6,'nave',[(6,.629,-33.4,.476),(28,.63,-34.1,.529),(42,.68,-35.5,-.349),(60,.86,-34.,-.38),(84,.61,-32.72,.28),(101,1.14,-31.06,.657),(128,.48,-34.1,.463)]),
  (7,'library',[(19,.89,-37.336,.391),(76,.82,-38.,.17)]),
  (8,'library',[(3,.38,-36.,-.26),(31,1.011,-35.68,-.116),(53,.63,-32.81,.178),(72,.41,-34.771,.226),(100,.68,-34.59,-.344)]),
  (9,'library',[(19,.77,-39.,-.195),(46,1.268,-32.,.261)]),
  (10,'school',[(20,.711,-33.72,.331),(63,.412,-33.24,-.44),(112,1.021,-37.71,.145)]),
  (11,'school',[(8,.719,-32.51,.131),(27,.597,-32.3,.018),(40,.591,-30.77,.044),(57,.382,-36.97,.29),(74,.763,-32.47,.25),(86,.781,-31.2,-.131),(102,.643,-34.51,.53)]),
  (12,'school',[(20,.841,-35.,.49),(69,.52,-33.9,-.374)]),
  (13,'garden',[(41,.604,-37.4,.28),(82,.766,-35.41,-.452),(126,.721,-34.14,.15)]),
  (14,'cell',[(62,1.27,-42.3,-.18)]),
  (15,'spire',[(26,.69,-33.6,.162),(58,.491,-34.38,-.36),(102,.744,-35.3,.317)]),
  (16,'spire',[(45,.871,-40.8,.418),(85,.517,-37.2,-.482),(125,.743,-37.6,-.331)]),
  (17,'spire',[(6,.61,-34.831,-.292),(29,.521,-34.4,-.34),(57,.638,-34.34,.046),(88,.773,-37.41,.368),(108,.62,-34.45,.16),(131,.63,-34.33,.345),(158,.481,-35.72,.572)]),
  (18,'spire',[(15,1.2,-34.78,.321),(40,.513,-34.551,.413),(76,.72,-33.993,-.14),(93,.68,-31.98,.038)]),
  (19,'pier',[(5,.711,-34.27,.31),(48,.51,-35.63,-.63),(86,.82,-32.43,-.181),(108,.509,-34.7,.26)]),
  (20,'pier',[(13,.712,-32.56,-.29),(20,.61,-35.274,.27),(48,.49,-39.513,.018),(84,.64,-37.117,-.25),(113,.737,-36.611,.351),(126,.61,-32.66,.082),(139,1.01,-31.16,-.641)]),
  (21,'pier',[(7,.592,-32.25,-.443),(17,.66,-30.881,.46),(22,.49,-30.31,-.61)])]:
  group=movement[scene].split()
  assert len(group)==len(events)
  for who,(f,d,vol,p) in zip(group,events):
   y=fabric(R,d,R.uniform(.17,.93))
   # Keep a little of the combined fabric of the group on wide shots.
   wide=scene in (3,5,7,10,13,16)
   sound(stage,scene,f,who,(2,3),y,vol,room,-8.71,'sleeves S%02d'%scene,
         near=4.2 if wide else 2.85,roll=10.2 if wide else 12.)
 for n,f,r,p,vol in [(4,19,'gate',-.263,-35.32),(4,72,'gate',.54,-36.05),(6,30,'nave',.48,-38.74),(6,77,'nave',.043,-38.11),(8,52,'library',.329,-38.89),(9,54,'library',.34,-39.6),
                  (11,46,'school',.21,-36.643),(15,39,'spire',-.43,-37.68),(17,18,'spire',.131,-37.114),(17,128,'spire',.342,-39.04),
                  (19,22,'pier',.652,-37.377),(20,93,'pier',-.3,-40.23),(21,21,'pier',-.474,-36.523)]:
  sound(stage,n,f,wrists[n,f],5,link(R,R.uniform(.713,1.041)),vol,r,-6.7,'metal at the wrist',roll=10.)
 # The guards shift their grips with a slight delay between them.
 for f,who,hand in [(18,'Bari',4),(63,'Kesen',5)]:
  t=secs(.517);l=leather(t,R)
  y=impact(t,R,183,1.478,.11,1.313)+unit(l)*.568
  sound(stage,4,f,who,hand,y,-31.71,'gate',-5.67,'staff in leather',near=4.5,roll=11.)
def presence(stage):
 R=rng('film / presence')
 stage.lay('Presence')
 for n,room,f,d,p,vol in [(6,'nave',71,.67,.25,-40.93),(8,'library',62,.71,.27,-40.8),(9,'library',37,.62,.271,-42.2),
                        (11,'school',20,.571,.181,-35.23),(11,'school',56,.97,.135,-34.73),(11,'school',85,.561,-.118,-35.721),
                        (14,'cell',5,2.39,-.141,-36.901),(14,'cell',79,2.217,-.141,-34.983),
                        (15,'cabin',40,.641,-.313,-41.6),(17,'spire',82,.67,.211,-39.541),(18,'spire',56,1.66,.352,-37.944),
                        (20,'pier',45,.71,-.32,-37.83),(20,'pier',97,1.09,.343,-37.14),(20,'pier',132,.66,-.361,-34.883)]:
  who='Eran' if n==20 and f==97 else 'Sora' if n==11 and f==20 else speakers[n]
  sound(stage,n,f,who,1,breath(R,d,out=f not in (5,20,82,132)),vol,room,-9.1,'breathing',near=2.05,roll=16.)
 # Muffled air from beyond the lens. Unintelligible syllable envelopes only, no words.
 def room_air(start,d,vol,room,p,anchors=None,seat=None):
  t=secs(d)
  env=np.zeros(len(t),dtype='f')
  if anchors:
   for f0,w in anchors:
    env+=(.41+.4*R.uniform())*np.exp(-((t-f0)/(w*.835))**2)
  else:env=np.maximum(.16,.5+.285*slow(t,R,3.6)+.17*slow(t,R,8.4))
  n=air(t,R,90.,1789.)
  loose=unit(ring(n,282*R.uniform(.8,1.2),4.1))
  middle=unit(ring(n,483*R.uniform(.8,1.2),3.4))
  clear=unit(ring(n,1339*R.uniform(.8,1.2),4.6))
  y=loose*.739+middle*.644+clear*.393+.13*air(t,R,1860,3969)
  y*=env*(1.+.227*slow(t,R,11.73))*taper(t,.169*d,.13*d)
  if seat:
   # Same pair of voices on the three shots, no individual syllables.
   # Interpolate the diffuse image over each cut, keeping the timing of
   # all emphases. The second voice stays close to the left of the ring.
   arc=[track(n,seat,1) for n in (16,17,18)]
   distance,angle=[np.concatenate(z) for z in zip(*arc)]
   code=(start-CUT[16])*24
   theta=np.convolve(np.pad(angle,5,mode='edge'),np.hanning(11)/5.,'valid')
   p=.81*np.interp(code+t*24,np.arange(len(theta)),theta)
   start+=float(distance[round(code)])/343.
  stage.put(start,y,vol,p,room,1.31,'far side of the room')
 for start,d,vol,room,p in [(time(4)+1.55,3.47,-42.89,'gate',-.313),(time(5)-0.12,6.31,-41.7,'nave',.627),(time(5)+2.28,4.47,-42.5,'nave',-.415),
                            (time(6)-0.31,4.66,-38.581,'nave',.149),(time(6)+2.2,2.59,-41.2,'nave',-.414),(time(7)+0.44,3.816,-46.7,'library',-.47),(time(8)+1.67,2.61,-42.21,'library',.21),
                            (time(10)+1.12,2.33,-43.83,'school',.641),(time(15)+2.339,4.27,-44.77,'spire',-.614),(time(19)+0.04,1.86,-40.74,'pier',-.628)]:
  room_air(start,d,vol,room,p)
 for first,end,vol,p,key in [(83,194,-36.11,-.22,[93,101,109,116,132,139,149,157,165,179,187]),
                        (233,342,-36.75,.231,[241,250,261,266,281,287,298,305,313,325,334])]:
  room_air(time(16,first),(end-first)/24,vol,'spire',p,[((f-first)/24,R.uniform(.111,.257)) for f in key],'Ysol' if first==83 else 'Thenn')
 for n,f,d,vol,p in [(14,61,.619,-43.8,.17),(16,14,.792,-36.16,.21),(16,69,.718,-39.7,-.43),(16,131,.42,-39.46,-.13),
                   (17,39,.73,-37.65,.35),(17,64,.413,-36.404,.061),(17,121,.57,-36.6,.171),(18,30,.873,-35.3,.281),(18,89,.878,-32.41,.08)]:
  y=seat(R,d)
  sound(stage,n,f,seated[n,f],0,y,vol,'cell' if n==14 else 'spire',-8.17,'cushion taking weight',roll=11.)
 from votive import taper_sounds
 taper_sounds(stage,R)
 # A fingertip changes direction, then the sound cue outside the frame releases the hands.
 t=secs(.334)
 y=air(t,R,321,2716)*shape(t,.03,.046)+.316*leather(t,R)
 sound(stage,20,41.78,'Vela',(4,5),y,-36.41,'pier',-11.7,'fingers touch',near=1.88,roll=15.)
 # A second, unseen watch passes outside the room on the right. The
 # sentinel in view on the far left stays at her post throughout the take.
 for f,v,a in [(108,-34.47,.73),(122,-31.884,.691),(136.4,-30.98,.61),(151,-32.18,.54),(165.7,-33.2,.49)]:
  stage.put(time(20,f),step_pair(R,profile('Kesen'),1.766),v-4.2,a*.91,'pier',1.41,'off-screen sentinel',lp=2481)

