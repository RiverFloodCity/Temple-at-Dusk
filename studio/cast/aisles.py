"""A public crossing in three planes, followed by a small exchange at the west turning."""
from cast.motion import *
from cast.arrival import cast_one,journey
from cast import exchange

def procession(co):
 for i,(n,x,y,yaw,speed) in enumerate([('Oren',.746,24.777,164.81,1.031),('Eran',2.076,24.431,164.1,1.09),('Issa',-.431,22.833,169.706,1.102),('Nalo',3.39,22.714,167.776,1.132)]):
  a=journey(Actor(n,co,(x,y,0.),yaw,lod=1,suit='page' if n=='Nalo' else None))
  def act(q,t,f):
   p,r,z=q['head']
   turn=step(f,26+8*i,63+8*i)*step(f,147,88+i*14)
   away=step(f,95,135)
   q['head']=(p-2.067-3.945*turn+2.88*away,r-.55*turn,z+[8.,27.,12.,21.757][i]*turn+[-18.,-5.,9.,-19.51][i]*away)
   q['gaze']=(-.391,turn*6.283-away*3.76)
  walk(a,speed=speed,phase=[7.03,13.149,1.631,9.411][i],stepframes=[13.317,12.906,12.441,12.077][i],blinks=[45+i*14],sway=.885,acting=act)
 # An informal line of pupils. One checks on the straggler, one has already turned towards the upper walk.
 for i,(n,x,y,speed) in enumerate([('Sora',2.13,35.976,1.016),('Kei',3.274,36.776,1.023),('Milo',4.233,36.947,1.036),('Nima',4.122,35.792,.996),('Pell',5.336,36.104,1.058),('Rani',6.396,36.591,1.114)]):
  if 'stagger' in sc().get('Variant','').split('+'):
   # Preserve Kei's eyeline and the two classmates' lateral separation.
   # The original second file came into alignment with the camera near the close.
   x+=(0.,-.128,-.341,.279,0.,0.)[i]
  if 'flock' in sc().get('Variant','').split('+'):
   # Offset the paths across the aisle as well as along it. Keeps the
   # trailing heel and the next pupil's leading toe apart in mid-step.
   x+=(-.107,-.085,.018,.036,.12,.19)[i]
   y+=(0.,-.051,.077,-.02,.05,.09)[i]
  a=Actor(n,co,(x,y,0),-91.826,lod=2 if i else 1)
  def look(q,t,f):
   turn=step(f,24+11*i,54+8*i)*step(f,148+i*6,98+i*6)
   p,r,z=q['head']
   q['head']=(p+(8 if i==0 else -7)*turn,r+.782*turn,z+turn*[-47.,-28.,-9.,34.,6.,9.5][i])
   if i==0:
    q['chest']=patch(q['chest'],(5.,1.,-21.),turn)
    q['arms']['R']=patch(q['arms']['R'],dict(at=(-.39,-.125,1.148),pole=(-.676,.433,-1),fingers=(-.984,-.123,.066),thumb=(.055,.791,.586),curl=(.33,.163,.14,.18,.264)),turn)
   if i==3:
    q['arms']['L']=patch(q['arms']['L'],dict(at=(.183,-.169,.856),pole=(.633,.621,-1),fingers=(-.612,-.678,.325),thumb=(-.61,.54,.69),curl=(.364,.396,.471,.438,.36)),turn)
   exchange.teacher(a,q,i)
  walk(a,speed=speed,phase=3.14*i+.331,stepframes=14.327 if i==0 else 10.94+.21*i,sway=1.087 if i else .935,acting=look)
 # The far pairs are seen before and after the moving group.
 for i,(n,x,y,w,v) in enumerate([('Suvi',-5.712,41.64,3.73,.91),('Tisse',-4.579,41.694,-.076,.911),('Voll',4.926,66.39,167.03,1.1),('Dari',2.232,77.168,-95.,1.223),('Una',-4.13,24.111,-107.61,.88),('Salme',-5.351,24.821,-96.9,.892),('Ilu',-1.588,57.492,-92.3,.961)]):
  if n=='Ilu':continue
  if i<2 and 'recess' in sc().get('Variant','').split('+'):
   y+=5.161
   x+=(.12 if i==0 else .361)
  if i<2 and 'prior' in sc().get('Variant','').split('+'):
   y-=5.511
   x+=(-.477 if i==0 else -.268)
  if i in (4,5):x=-13.11-i*.81;y=23.238+i*.517;w=-.87
  a=Actor(n,co,(x,y,0.),w,lod=2)
  def grade(q,t,f):
   if i in (1,3,4):exchange.wait(a,q,t,f)
   elif 'school' in sc().get('Variant','').split('+'):exchange.wings(a,q,f)
  walk(a,speed=v,stepframes=15.44 if i<2 else 14.32,phase=i*5.114,look=-22 if i in (1,5) else 21 if i==0 else -1.4,across=i in (1,3,4),acting=grade)
def sidehall(co):
 # The classmates meet the fork one step apart. The masters keep their direction.
 for i,(n,x,y,w,v) in enumerate([('Suvi',15.269,37.064,178,1.136),('Salme',16.569,38.77,180.,1.055),('Dari',17.984,54.441,181.14,1.229),('Tisse',15.036,64.732,-1.41,.832),('Voll',-5.611,91.224,-1.84,.994),('Maela',-16.,68.1,-2.361,.793)]):
  a=Actor(n,co,(x,y,0),w,lod=2)
  walk(a,phase=12.081*i,speed=v,stepframes=14.213,across=(i%3==0),acting=(lambda q,t,f:exchange.wait(a,q,t,f)) if i%3==0 else (lambda q,t,f:exchange.wings(a,q,f)) if exchange.signal() else None)
def stride_detail(a,q,i,f):
 # Free wrist lags the shoulder. Keep the belt side abeam of the hilt.
 H=a.H; t=pi*(f-(10.512 if i else 4.65))/(13.323 if i else 13.81)
 h,p,y=q['chest']
 close=step(f,13,33)*step(f,77,51) if not i else step(f,31,57)*step(f,96,71)
 salute=step(f,73,94)*step(f,128,112)
 q['chest']=(h+(1.191 if i else .63)+(.85 if i else 2.49)*close+1.61*salute,
             p+(-1.687 if i else 2.17)*close+.771*sin(t-.53),y+1.38*sin(t+.43))
 for sign,side in SIDES:
  arm=q['arms'][side]
  belt=side==('R' if i else 'L')
  w=sign*cos(t-.57+i*.112)
  lead=sign*sin(t-.11)
  front=step(-w,-.103,.871)
  move=.918 if i else 1.061
  excursion=1.-(.33 if belt else .21)*close
  at=arm['at']
  s=.008*lead-.004*w
  # There is room to move inwards in front of the belt.
  width=lerp((-.005 if belt else .003),(.018 if belt else .021),front)
  at.x+=H*sign*(s*.38-width)
  at.y+=H*((.028+.02*(1.-front))*excursion*move*w+.005*lead-.016*front)
  at.z+=H*(.0033*lead+.0141*front*move+(.011 if belt else 0)*close)
  arm['lift']=(sign*H*.0018*lead,sign*H*.0064*cos(t+.03),H*(.0021*w+.0017*lead-.0044 if belt else .0046*lead-.003))
  arm['pole']=(sign*(.267+.068*lead),.83-.12*front,-.56)
  arm['fingers']=(sign*(-.021+.078*w),-.211+.376*sign*cos(t-.975),-1.)
  arm['thumb']=(sign*.23,-1.,.183+.11*lead)
  grip=.041*front+.027*lead+.087*(belt and i==1)
  arm['curl']=tuple(d+grip for d in (.271,.189,.273,.335,.429))
  arm['spread']=1.66
def response(q,i,f):
 # Break the parallel arm poses and let each gesture finish.
 if not i:
  first=step(f,8,29)*step(f,75,42)
  second=step(f,72,95)*step(f,126,109)
  R=q['arms']['R'];L=q['arms']['L']
  # The messenger describes the way across, then draws his arm back.
  orient=cue(f,[(1,(0,0,0)),(19,(-.044,.062,.031)),(28,(-.051,-.048,.112)),(39,(.042,.025,.041)),(52,(.061,.024,-.036)),(72,(0,0,0))])
  R['at']=V(R['at'])+V(orient)*first
  R['fingers']=blend3(R['fingers'],(-.847,-.471,.418),first*step(f,16,32)*step(f,49,37))
  R['thumb']=blend3(R['thumb'],(.456,-.432,.806),first)
  R['lift']=V(R['lift'])+V((-.007,-.019,.013))*first
  L['at']=V(L['at'])+V((-.058*second,-.041,.061+.056*pulse(f,102,11)))*second
  L['fingers']=blend3(L['fingers'],(-.831,.101,.436),second*.774)
  L['lift']=V(L['lift'])+V((-.013,-.012,.004))*second
  L['thumb']=blend3(L['thumb'],(.381,-.341,.816),second*.748)
 else:
  # A tired listener. One hand stays half closed while the other answers.
  L=q['arms']['L']
  w=step(f,25,61)*step(f,105,76)
  L['at']=V(L['at'])+V((.016,-.065*pulse(f,67,14),.096-.049*step(f,65,79)))*w
  L['fingers']=blend3(L['fingers'],(-.763,-.567,.286),w)
  L['lift']=V(L['lift'])+V((-.014,-.017,.016))*w
  R=q['arms']['R']
  R['at'].y-=.027*(1.-w)
  R['at'].z+=.025+.024*(1.-w)
  R['fingers']=blend3(R['fingers'],(.119,-.501,-1.),.55)
 # At the wrist nearest the centre, describe a shallow arc *around* the
 # utility belt on the way up and on the way down.
 for sign,side in SIDES:
  g=q['arms'][side]
  a=V(g['at'])
  reach=step(-a.y,.264,.186)
  if side=='L':
   if i:
    u=step(f,25,40)*step(f,60,42)+step(f,70,91)*step(f,107,92)
    u=max(u,pulse(f,17,9)*.43)
   else:
    u=step(f,71,84)*step(f,96,87)+step(f,108,118)*step(f,129,120)
   a+=V((.04,-.159,.023))*u+V((.007,-.031,.018))*pulse(f,119,6)*(1-i)
  a.x+=sign*.018*reach
  g['at']=a

def brief(co,weight=False):
 for i,(n,x,y,speed) in enumerate([('Oren',15.694,80.124,1.098),('Eran',16.94,80.278,1.118)]):
  if exchange.signal() and i:y=exchange.follow
  if 'jib' in sc().get('Variant','').split('+'):
   y+=(.081 if i else -.306);x+=(-.048 if i else .055)
  a=cast_one(n,co,x,y,0);blinks=[41,96] if i==0 else [24,106]
  if i and 'farewell' in sc().get('Variant','').split('+'):blinks=[24,115]
  # Nods, small mouth movements. Nobody speaks to camera.
  def act(q,t,f):
   if weight:stride_detail(a,q,i,f)
   if i==0:
    side=cue(f,[(1,-12.8),(16,-47.7),(40,-53.7),(57,-43.),(72,-16.),(92,31.66),(113,39.63),(135,11.47),(144,-2.56)])
    chin=cue(f,[(1,4.55),(32,1.13),(61,3.141),(87,1.62),(104,11.35),(121,1.231),(143,2.735)])
    gaze=cue(f,[(1,-13.11),(15,-16.24),(47,-13.88),(61,-5.16),(68,13.88),(92,16.),(112,8.4),(120,-9.04),(141,-5.)])
    beat=step(f,10,32)*step(f,77,43)
    syllables=sum(pulse(f,m,4.2) for m in [18,25,36,44,51])
    chief=step(f,72,93)*step(f,125,112)
    q['arms']['R']=patch(q['arms']['R'],dict(at=(-.378-.054*syllables,-.344,1.177+.047*syllables),pole=(-.47,.351,-1.),fingers=(-.907,-.509,.163+.206*syllables),thumb=(.414,-.876,.311),curl=(.187,.146,.193,.344,.366)),beat)
    q['arms']['L']=patch(q['arms']['L'],dict(at=(.253,-.292,1.091),pole=(.44,.49,-1.),fingers=(-.743,-.225,.33),thumb=(.433,-.168,.871),curl=(.315,.198,.216,.227,.236)),chief)
    q['express']=facecue(f,blinks,.023+.283*chief,.131*beat+.106*chief,.119+.132*chief,.292*syllables+.023)
   else:
    side=cue(f,[(1,39.),(25,46.4),(44,54.3),(56,49.626),(68,29.),(85,9.6),(99,34.),(116,30.),(136,7.8),(144,-6.5)])
    chin=cue(f,[(1,-1.64),(28,3.78),(44,-.351),(52,6.66),(63,.678),(81,1.755),(104,-3.34),(113,6.71),(126,1.85),(144,2.38)])
    gaze=cue(f,[(1,17.288),(38,18.63),(48,15.52),(60,-7.),(79,3.),(86,16.),(113,13.36),(120,-10.),(131,-4.932),(144,-2.4)])
    syllables=sum(pulse(f,m,4.626) for m in [62,69,74])
    beat=step(f,31,60)*step(f,103,71)
    q['arms']['L']=patch(q['arms']['L'],dict(at=(.208,-.356,1.006+.081*beat),pole=(.54,.75,-.94),fingers=(-.613,-.716,.029),thumb=(-.117,.377,.882),curl=(.32,.265,.27,.352,.37)),beat)
    q['express']=facecue(f,blinks,.038+.249*beat,.058+.181*step(f,30,57)*step(f,92,68),.086+.119*syllables,.031+.226*syllables)
   if weight:response(q,i,f)
   pq,r,z=q['head']
   q['head']=(chin,r+.987*sin(t*6.32+i*4),z+side);q['gaze']=(.643*sin(7.693*t),gaze)
   u,v,w=q['chest'];q['chest']=(u+.441,v,w+side*.237)
   if exchange.signal():exchange.adjust(a,q,f,i)
  walk(a,speed=speed,stepframes=13.323 if i else 13.81,phase=10.512 if i else 4.65,blinks=blinks,acting=act,sway=.884,every=1 if weight else 2)
class Divide(Steps):
 def __init__(self,a,speed,T,p,x0,r,si):
  self.si=si
  self.gate=x0
  self.rad=r
  super().__init__(a,speed,T,p,sway=.85)
 def path(self,f):
  d=(f-1)*self.v/24
  if d<=self.gate:return V((0,-d,0)),0.
  track=d-self.gate;corner=min(pi/2,track/self.rad)
  tail=track-corner*self.rad
  x=self.si*(self.rad*(1-cos(corner))+tail)
  y=self.gate+self.rad*sin(corner)
  return V((x,-y,0)),math.degrees(corner)*self.si
def goodbye(co,weight=False):
 for i,(n,x,y,v) in enumerate([('Issa',14.489,80.68,1.293),('Nalo',18.147,81.303,1.239)]):
  if exchange.signal() and not i:y,v=exchange.lead,exchange.stride
  if 'jib' in sc().get('Variant','').split('+') and not i:y+=.132;x+=.023
  a=cast_one(n,co,x,y,0 if not i else 1)
  side=-1 if i else 1
  path=Divide(a,v,12.164 if i else 12.461,11.31 if not i else 4.123,(87.177 if i else 87.419)-y-1.461,1.461,side)
  if exchange.signal() and not i:path=Divide(a,v,12.461,4.123,84.984-y,1.038,side)
  blinks=[26,93] if not i else [57,110]
  def act(t,f):
   q=path(f)
   p,r,w=q['head'];angle=q['yaw']-180
   if not i:
    z=cue(f,[(1,-7.23),(35,-30.7),(58,-15.8),(79,-48.155),(101,-54.11),(116,-42.73),(137,6.333),(144,4.167)])
    dip=pulse(f,94,12)
    pitch=cue(f,[(1,3.1),(49,.23),(75,-2.34),(116,-1.71),(144,2.8)])+11.35*dip
    tilt=-2.113*dip
    salute=step(f,62,87)*step(f,123,99)
    q['arms']['R']=patch(q['arms']['R'],dict(at=(-.054,-.267,1.21+.069*salute),pole=(-.74,.468,-1.),fingers=(.908,.15,.235),thumb=(-.227,.05,.919),curl=(.24,.143,.096,.17,.168)),salute)
    q['arms']['L']=patch(q['arms']['L'],dict(at=(.317,-.162,.897),pole=(.44,.731,-.416),fingers=(.057,-.36,-1),thumb=(-.07,-1,.16),curl=(.266,.219,.258,.273,.313)),salute)
    if weight:
     # Issa brushes her clasp. Knuckles clear the belt before turning in.
     intensity=step(f,62,72)*step(f,86,74)+step(f,100,112)*step(f,124,114)
     q['arms']['R']['at']=V(q['arms']['R']['at'])+V((-.048,-.211,.013))*intensity+V((0,-.042,0))*salute
    h,s,u=q['chest'];q['chest']=(h+3.91*dip,s,u-13.66*salute)
    q['express']=facecue(f,blinks,.08+.29*salute,.174*salute,.061+.171*salute,.039)
    q['gaze']=(1.267*sin(9.03*t),cue(f,[(1,3.),(22,-13.),(45,-9.),(55,5.),(70,-17.41),(103,-16.91),(111,5.06),(118,16.37),(133,1.)]))
   else:
    z=cue(f,[(1,3.1),(22,24.73),(47,32.7),(63,3.19),(92,-23.737),(114,-15.62),(137,1.211)])
    pitch=-1.17+5.214*pulse(f,53,18);tilt=.764*sin(t*9)
    q['gaze']=(.113,z*.36);q['express']=facecue(f,blinks,.041,brow=.071)
   q['head']=(pitch,r+tilt,w+z)
   if exchange.signal() and not i:exchange.answer(a,q,f)
   return q
  a.plan(act,every=1 if exchange.signal() else 2,extra=blinkkeys(blinks))
def act(a,h):
 co=collection('20   /   In transit')
 if a.shot=='S05':procession(co)
 else:sidehall(co);brief(co,'weight' in a.variant);goodbye(co,'weight' in a.variant)

