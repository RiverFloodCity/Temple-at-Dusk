"""Effects tied to performance. All response kernels and excitations built here."""
from acoustics import *
from floor import shots,steps,project
def impact(t,R,body,decay,rough=.14,high=1.):
 # Non-harmonic surface resonances excited twice, by the strike and by weight transfer.
 x=R.uniform
 g=air(t,R,41.,8140.)*shape(t,.00018,.00084*decay)
 for k in range(R.integers(2,6)):
  at=x(.00082,.0091)
  g+=air(t,R,80.,3410.)*shape(np.maximum(0.,t-at),.00016,.00078)*x(.076,.54)
 y=np.zeros_like(t)
 for f,a,q in [(body,.71,5.4),(body*1.617,.71,4.6),(body*3.22,.42,6.8),(647,.31,10.2),(1129,.21,11.1),(1781,.13,17.9),(3721,.07,12.2)]:
  r=ring(g,f*x(.91,1.06),q*x(.82,1.28)*decay)
  y+=unit(r)*a*x(.66,1.19)*(1. if f<530 else high)
 y+=unit(g)*rough*high
 return y
def leather(t,R,wood=False):
 y=air(t,R,259,5400,2)
 n=R.integers(2,7)
 env=np.zeros_like(t)
 for _ in range(n):
  at=R.uniform(.014,.122)
  env+=np.exp(-((t-at)/R.uniform(.0017,.0156))**2)
 rub=np.tanh(1.8*air(t,R,230,460))*env
 return (.41*y+.76*rub+.33*air(t,R,1200,3700))*env
def step_pair(R,profile,h,stride=1,stair=False):
 t=secs(.386)
 u=R.uniform
 mass=(1.81/h)**.88
 body,tail,grit,hf,tilt=profile
 f=body*mass*u(.94,1.054)
 hard=impact(t,R,f,tail,grit,hf)
 soft=impact(t,R,1.283*f,tail*u(.78,.93),grit*.9,hf*1.41)
 dt=u(.047,.097) if stair else u(.043,.082)
 y=unit(hard)+unit(np.roll(soft,nsm(dt)))*u(.27,.76)
 heel=air(t,R,72.,242.)*shape(t,.003,.029)*4.5
 # Internal boot sole displacement and pressure release in the seam.
 sole=leather(t,R)
 sand=granular(t,R,u(60,127),.00009)*shape(t,.004,.051)
 y+=unit(heel)*.63*tilt+unit(sole)*u(.09,.229)*hf+unit(sand)*grit*u(.31,.83)
 if u(0,1)<.26 and h>1.58:
  r=R.uniform(0,1)
  y+=unit(ring(sand,563+352*r,7.11))*u(.054,.177)
 # The boot and insole compress the sharpest contacts.
 z=y*taper(t,.00051,.103)
 r=3.227*gain(z)
 return np.tanh(z/r)*r
def profile(name):
 R=rng('sole'+name)
 if name in ('Azure','Ivory','Kite'):return (R.uniform(84.,97.),1.273,.184,1.339,1.06)
 if name=='Rill':return (114.,1.266,.17,.816,.818)
 if name in ('Oren','Eran','Bari','Kesen'):return (R.uniform(83.,97.),1.42,.178,.973,1.142)
 if name in ('Vela','Suvi'):return (R.uniform(117.,139.),1.33,.242,1.53,.787)
 if name in ('Milo','Kei','Pell','Tero','Nima','Rani'):return (R.uniform(110.,132.),.86,.112,.76,.88)
 return (R.uniform(82.,128.),R.uniform(.93,1.369),R.uniform(.113,.202),R.uniform(.72,1.24),R.uniform(.81,1.09))
def fabric(R,d,heavy=.5):
 t=secs(d)
 rubbing=air(t,R,93,360,2)*(.28+.46*heavy)+air(t,R,359,936,2)*.72
 brushing=air(t,R,900,4293,2)*(.52-.22*heavy)+air(t,R,4400,12300)*.113
 u=R.uniform
 mult=(1.+.142*slow(t,R,61.)+.1*slow(t,R,122.)+.099*slow(t,R,240.)).clip(.13,2)
 grains=filt(granular(t,R,d*654,.00017),880,10120)
 tension=np.zeros_like(t)
 for j in range(int(u(2,4)+3.5*d)):
  b=u(.085*d,.891*d)
  tension+=np.exp(-((t-b)/u(.02*d,.18*d))**2)*u(.2,1.)
 y=(rubbing+.83*brushing+grains*.154)*mult*tension
 y+=.143*slow(t,R,19)*air(t,R,1520.,6470.)
 return y*taper(t,.117*d,.223*d)
def link(R,big=1.):
 t=secs(.351);x=R.uniform
 e=np.zeros_like(t)
 for k in range(R.integers(2,5)):
  at=x(.017,.109) if k else 0.
  a=np.maximum(0.,t-at)
  e+=x(.21,.63)*shape(a,.00018,x(.00047,.0013))*R.standard_normal(len(t),dtype='f')
 y=unit(e)*.272
 for f,l,q in [(183,.66,7),(634,.48,12),(1221,.27,36),(2352,.51,83),(3971,.27,133),(7138,.12,124)]:
  y+=l*x(.81,1.2)*unit(ring(e,f*x(.963,1.035)/big,q*x(.71,1.31)))
 return filt(y,78,11800)*taper(t,.00041,.11)
ACTORS={
3:('Oren','Issa','Eran','Nalo'),4:('Oren','Eran','Nalo','Issa'),5:('Oren','Eran','Issa','Nalo','Kei'),6:('Eran','Oren','Issa','Nalo'),
7:('Nalo',),9:('Nalo',),10:('Sora','Issa'),12:('Sora','Kei'),13:('Kei','Sora'),15:('Oren','Suvi'),19:('Vela','Eran'),21:('Eran','Vela'),26:('Vela',),24:('Rill','Azure','Ivory')}
SPACE={3:'gate',4:'gate',5:'nave',6:'nave',7:'library',9:'library',10:'school',12:'school',13:'garden',15:'spire',19:'pier',21:'pier',26:'pier',24:'deck'}
def staircase(q):
 # The feet on the steep stone treads land with a different part of the
 # sole than on the flat. Read the mesh clock built from the final S03.
 contact=json.loads((HERE/'motion/Ascent.json').read_text())
 assert len(contact['marks'])==34
 names=list(q['names']);clock=np.arange(1.,len(q['cam'])+1.)
 for item in contact['marks']:
  name,side,f=item['actor'],item['foot'],item['frame']
  i=names.index(name);size=float(q['heights'][i])
  foot=q['xyz'][i,:,9 if side=='L' else 11]
  k=int(round(f))-1
  approach=np.linalg.norm(foot[k]-foot[max(0,k-9)])/size
  vis,depth,uv,dist,pan=project(q,np.array(item['point']))
  yield dict(name=name,side=side,i=i,height=size,frame=f,
             pan=float(np.interp(f,clock,pan)),distance=float(np.interp(f,clock,dist)),
             on=bool(vis[k]),stroke=float(approach))
def walkers(stage,selection=None):
 stage.lay('Steps')
 # Downmix focus. Close heels take priority over the surrounding congregation.
 balance={3:-26.9,4:-30.6,5:-29.1,6:-31.17,7:-29.6,9:-31,10:-31,12:-32.5,13:-28,15:-29.4,19:-28.731,21:-29.43,26:-30.26,24:-30.324}
 for n,featured in ACTORS.items():
  if selection is not None and n not in selection:continue
  q=shots(n)
  R=rng('walkers'+str(n))
  count=0
  hits=staircase(q) if n==3 else steps(q)
  for u in sorted(hits,key=lambda x:x['frame']):
   name=u['name'];near=name in featured
   if n==24 and name=='Kite':continue # timed from the mesh against each stair
   frame=u['frame']
   h,dist,pan=u['height'],u['distance'],u['pan']
   if not near and (not u['on'] or dist>25) and R.uniform()<.63:continue
   if n==21 and frame>55:continue
   if n==15 and frame<43 and name=='Oren' and h>1.8:atten=5
   elif n==19 and name=='Eran' and frame<70:atten=10.
   elif n==19 and 22<frame<54:atten=4.
   elif n==21:atten=max(0,frame-24)*.36
   elif n==6 and name=='Issa' and frame<53:atten=6.8
   elif n==24 and name=='Rill':atten=7.344*step(frame,161.,88.)
   elif n==24:atten=4.758+8.777*step(frame,132.,59.)
   elif n==6 and name=='Nalo':atten=8.
   else:atten=0.
   room=SPACE[n]
   if n==12 and frame>82:room='garden'
   if n==15 and frame<53:room='cabin'
   if n==15 and frame>86:atten=2.
   at=time(n,frame)+(dist/343. if n==3 else np.clip(dist/343.-.009,-.005,.061))
   vol=balance[n]+R.uniform(-1.67,1.91)-atten
   if not near:vol-=10.26 if n!=5 else 12.97
   if h<1.54:vol-=4.
   vol-=np.clip(13.2*np.log10(max(2.1,dist)*.221),-3.1,21.)
   vol+=np.clip(9.2*np.log10(u['stroke']/.562),-6.,1.86)
   lp=np.clip(15590.*np.exp(-max(0.,dist-2.)*.067),1373.,13950.)
   wet=min(1.,-8.9+dist*.687)
   if n in (5,6):wet+=1.16
   if n in (10,13,21):wet-=2.6
   sound=step_pair(R,profile(name),h,u['stroke'],n==3)
   if n==24:
    # Beneath the dry tread, a plated surface and its sub-frame.
    sound=sound+.084*gain(sound)*unit(ring(sound,178.61,16.)+.27*ring(sound,642.,11.61))
   stage.put(at,sound,vol,pan*.83,room,wet,'%s %s %s f%.2f'%(n,name,u['side'],frame),lp=lp)
   count+=1
   if n==24 and name in ('Azure','Ivory'):
    stage.put(at+R.uniform(.048,.105),link(R,1.29),vol-8.06,pan*.88,room,wet-2.13,'greave, '+name,lp=2239.)
   if near and R.uniform()<.46:
    stage.put(at-R.uniform(.173,.281),fabric(R,R.uniform(.187,.318),.53),vol-R.uniform(10,14),pan*.77,room,wet-2.4,'robe, '+name,lp=lp)
   if name in ('Eran','Oren','Vela') and R.uniform()<.33:
    stage.put(at+R.uniform(.043,.151),link(R,1.12 if name!='Vela' else .911),vol-R.uniform(12.,18.),pan*.66,room,wet-1.,'buckle, '+name,lp=lp)
  if n==24 and 'Kite' in q['names']:boarding(stage,q)
  print('walk',n,count,flush=True)


def boarding(stage,q):
 # The lightest ring comes from the top skin, the heavier return from
 # the folded underside. Each foot strike is measured on the deployed
 # ladder in the rendered shot. Distance is the time of flight to the mic.
 R=rng('Seventy one / port boarding')
 table=json.loads((Path(__file__).parent/'motion/Gangway.json').read_text())
 j=list(q['names']).index('Kite')
 for riser,side,frame,fcheck,clearance in table:
  k=fcheck-1
  p=9 if side=='L' else 11
  foot=q['xyz'][j,:,p:p+2].mean(axis=1)
  _,_,uv,distance,balance=project(q,foot)
  d=distance[k]
  at=time(24,frame)+np.clip(d/343.-.009,.001,.071)
  dry=step_pair(R,profile('Kite'),float(q['heights'][j]),.503,True)
  ring0=ring(dry,163.9+R.uniform(-5.,4.),27.)
  plate=ring(dry,544.7+R.uniform(-15.,21.),39.)
  clank=unit(dry)+.334*unit(ring0)+.216*unit(plate)
  clank+=.163*unit(np.roll(ring(plate,3474.1,17.2),659))
  clank*=taper(secs(len(clank)/FS),.00053,.11)
  level0=-35.86-12.4*np.log10(max(d,5.)/12.)+R.uniform(-.93,.91)
  level0-=4.7*step(frame,52.,106.)+7.67*step(abs(uv[k,0]),.73,2.618)
  pan=.94*balance[k]
  stage.put(at,clank,level0,pan,'deck',-7.31,'stair %02d / Kite %s f%.3f'%(riser,side,frame),lp=4330.-1097.*step(frame,59.,118.))
  if riser in (2,3,5,8):
   stage.put(at+.053+R.uniform(-.019,.014),link(R,1.132),level0-10.21,pan,'deck',-10.53,'stair %02d / shell'%riser,lp=2843.)

