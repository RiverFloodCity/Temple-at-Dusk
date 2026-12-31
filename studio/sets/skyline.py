"""Coruscant • metropolitan kit, lit traffic and the distant aerodromes."""
from lib.air import *
def fenestration(air,i,col,ident=14,d=286.0):
 name='Sector %02d • inhabited courses'%i
 m,g=startmat(name,col,.44,.32)
 geo=g.node('NewGeometry')
 pos=geo.outputs['Position']
 uv=g.vec('MULTIPLY',pos,(1/d,)*3)
 tex=g.tex(AS/f'derived/fenestration{ident}.png',uv,'Non-Color',True)
 ro=g.node('SeparateColor',mode='RGB');g.set(ro,0,tex.outputs[0]);R,G,B=ro.outputs[:3]
 up=g.val('ABSOLUTE',g.xyz(geo.outputs['Normal'])[2])
 notroof=g.map(up,.25,.45,1,0)
 pane=g.madd(B,.99,.54)
 depth=g.madd(G,1.1,.48)
 weather=g.noise(uv,7,3,.6)
 value=g.mul(g.madd(weather,.87,.53),pane,depth)
 tint=g.tint(col,value)
 k=g.mul(R,notroof,(3.18 if air.night else .22)*(.88 if i%3==0 else 1))
 if getattr(air,'service',False):
  # The same blocks stand beyond the landing. Their lower tiers are unoccupied machinery rooms.
  k=g.mul(k,g.map(g.xyz(pos)[2],-326,-155,.117,1))
 sh=g.bsdf(tint,g.add(g.madd(G,.3,.19),g.mul(up,getattr(air,'city_r',0))),.4,g.bump(G,.38,.63),glow=['#ffd89b','#adc4e3','#e78b5a','#e8e3d1','#f4ba70','#bddcff'][i%6],power=k)
 g.result(sh);return air.apply(m)
def finishes(air):
 mats=[fenestration(air,i,c,14 if i%2 else 24,240+i*11) for i,c in enumerate(['#787268','#989386','#81736a','#68574a','#aba79f','#655f5d'])]
 base=air.apply(surface('City • decks','#57524b',.59,.24,'concrete_floor_worn_001',repeat=75,grain=.84,bump=.76,variation=.71))
 alloy=air.apply(mat('City • palladium','#c4bba9',.24+getattr(air,'city_r',0)*.746,.7))
 void=air.apply(mat('City • shadow','#282835',.53,.2))
 hull=air.apply(mat('City • ashlar bands','#9b8b75',.39,.17))
 brass=air.apply(mat('City • copper','#bc8051',.33+getattr(air,'city_r',0)*.833,.68))
 glow=air.apply(emit('City • amber slot','#ffbb72',3.3 if air.night else .52))
 pale=air.apply(emit('City • cyan slot','#abd7fa',2.4 if air.night else .45))
 red=air.apply(emit('City • beacons','#ff381f',36 if air.night else 10))
 return mats,(base,alloy,void,hull,brass,glow,pale,red)
def archetype(i,ma,details):
 rng=random.Random(i*523+55);u=rng.uniform;c=rng.choice
 base,silver,void,hull,brass,warm,cool,red=details
 co=collection('City catalogue • %02d'%i,False)
 g=Batch('Spire %02d'%i,co)
 body=ma[i%len(ma)];side=c(ma);trim=c([silver,brass,hull,base]);l=c([cool,warm,void,void])
 j=i%9;k=16 if i>=9 else 24
 # Towers share the podium, but have different floorplates and silhouettes.
 g.cyl((0,0,24),74,68,base,k,False,60)
 if j==0 or j==3:
  profile=[(57,33),(53,152),(54,160),(47,170),(45,238),(27,306),(24,340),(17,344),(16,398),(11,426),(7,452)]
  if j==3:profile=[(44,35),(43,146),(48,150),(48,155),(34,164),(33,258),(27,260),(27,376),(12,403),(9,446)]
  g.lathe((0,0,0),profile,[body,trim,void,body,body,hull,trim,side,body,trim],k,False)
  for a in range(7 if j==0 else 4):
   h=u(158,323);rr=u(8,15)
   with g.xf(r=a*tau/(7 if j==0 else 4)):
    g.cyl((42,0,h/2),rr,h,side,8,False,rr*.73)
    g.cyl((42,0,h+5),rr*.75,10,trim,8,False,rr*.45)
    if i<16:g.cyl((44,0,h+16),.9,24,void,6)
  g.cyl((0,0,466),2.5,38,trim,8)
  if i<10:g.cyl((0,0,476),2.4,3,red,8)
 elif j==1:
  g.lathe((0,0,0),[(55,20),(39,246),(39,290),(36,292),(35,333),(39,341),(39,349),(33,354),(31,375),(19,407),(8,419),(7,460)],[body,body,trim,side,trim,void,trim,body,hull,trim,side],k)
  for h in [170,187,195,262,288,313,351,370]:
   r=46 if h<200 else 41 if h<300 or h==351 else 37
   g.cyl((0,0,h),r,2.7,trim,k);g.cyl((0,0,h-2),r-.4,1.3,l,k)
  g.cyl((0,0,475),1.4,60,void,7)
 elif j==2 or j==7:
  for k0 in range(5 if j==2 else 7):
   yy=u(-16,16)
   x=13*(k0-(2 if j==2 else 3));h=u(319,373)-2.5*abs(x)
   if k0==(2 if j==2 else 3):h=444
   w=c([16,21,29]);d=u(39,62)
   g.block((x,yy,h/2),(w,d,h),body if k0%3 else side)
   g.taper(x,yy,h,h+u(9,34),w,d,w*.55,d*.75,trim)
   g.block((x+w*.29,yy-d/2-1,h*.56),(1.9,2,h*.84),hull)
   if i<15:g.block((x-w*.3,yy-d/2-.12,h*.73),(1.3,1,h*.43),l)
   g.cyl((x,yy,h+23),1.2,61,trim,5)
 elif j==4:
  g.lathe((0,0,0),[(68,0),(48,204),(70,241),(70,264),(60,280),(45,291),(44,329),(31,345),(9,361),(7,395)],[body,hull,side,trim,void,side,silver,silver,hull],k)
  for h in [238,249,261,265]:g.cyl((0,0,h),72 if h!=238 else 69,2.1,l if h==261 else trim,k)
  for k0 in [-1,1]:g.rod((k0*28,0,310),(k0*28,0,u(405,472)),2.8,trim,8,1)
 elif j==5:
  g.cyl((0,0,97),62,194,body,k,True,47)
  g.lathe((0,0,0),[(49,193),(46,270),(44,274),(38,282),(37,318),(34,330),(25,340),(13,346),(1,349)],[side,silver,trim,side,hull,hull,hull,hull],k)
  for h in [189,195,275,286,317]:g.cyl((0,0,h),53 if h<260 else 46 if h<280 else 40,3,c([trim,hull,l]),k)
  g.cyl((0,0,360),2,33,hull,6)
 elif j==6:
  g.taper(0,0,13,390,84,98,53,63,body,4,8)
  for z in (139,180,242,307,340,372,395):
   w=92-z*.08
   g.block((4,8,z),(w,w+11,7),trim)
   if z>300:g.block((4,8,z-4.2),(w-3,w+9,1.6),l)
  for si in [-1,1]:
   g.block((si*27,2,237),(10,37,426),side)
   g.cyl((si*27,1,463),2,39,trim,5)
 else:
  g.lathe((0,0,0),[(55,3),(39,230),(33,277),(32,318),(20,328),(7,441),(6,483),(2,497)],[body,void,side,hull,body,side,trim],k)
  for k0 in range(4):
   with g.xf(r=k0*pi/2):
    g.cyl((32,0,140),12,280,side,11,False,6)
    g.rod((32,0,275),(32,0,309),1,trim,5)
 if i<16:
  for _ in range(12):
   angle=u(0,tau);x,y,z=polar(angle,u(44,57),0);h=u(48,136);r=u(3,8)
   g.cyl((x,y,h*.5),r,h,c([hull,trim,side]),6,False)
   g.cyl((x,y,h+2),r*1.1,4,void,6,False)
 g.finish()
 return co
def city(air,full=True,roof=False,detail=True,approach=False):
 # Along the NW approach a lower band of distant blocks keeps a clear aperture
 # to the sun. Preserve the actual cast shadows of the returning ship and gate.
 def limit(x,y,extra=0):
  if not approach:return 1e6
  u=sin(rad(-35.6));v=cos(rad(-35.6))
  along=x*u+(y-568.)*v;cross=abs(x*v-(y-568.)*u)
  if along<0 or cross>112.+.018*along+extra:return 1e6
  return 64.+.055*along
 rng=random.Random(1051);u=rng.uniform;c=rng.choice
 ma,details=finishes(air)
 base,silver,void,hull,brass,warm,cool,red=details
 far=collection('70 / Coruscant • acclivity')
 mid=collection('71 / Coruscant • summit district')
 near=collection('72 / Coruscant • street levels')
 g=Batch('Lower city • deck 512',near)
 g.block((0,0,-130),(52000,52000,110),base)
 t=[archetype(i,ma,details) for i in range(22)]
 # Principal landmarks are fixed in global space, visible again on the skyline.
 landmarks=[(-5140,4240,1118,1,1.29),(-4270,2540,793,5,1.26),(-4280,2380,802,8,1.11),(-3150,2770,551,4,1.6),(700,3250,756,0,1.1),(1210,3435,891,3,1.2),(970,3105,682,6,1.4),(-2790,1330,526,2,1.15),(-3460,-1350,645,3,1.13),(-2100,-2330,411,7,1.15),(-1740,1650,566,5,.97)]
 for i,(x,y,h,kind,sw) in enumerate(landmarks):
  instance(t[kind],'Sentinel %02d'%i,(x,y,-48),mid,s=(sw,sw,(h+48)/475))
 if full and getattr(air,'districts',False):
  # Two clusters of accreted telecom towers at different distances.
  # Use the NW/SE avenues as axes. There is a much lower district
  # around the bases, through which the northbound lanes disappear.
  for i,(u0,d0,h,kind,sw) in enumerate([(1495,-4710,607,4,1.16),(1547,-4637,542,12,.906),
        (1442,-4845,429,18,1.04),(1326,-4045,278,7,1.),(1166,-3489,309,10,.74),
        (1288,-2081,386,1,.68),(2201,-6737,634,0,1.16),(2384,-7033,526,8,1.36)]):
   instance(t[kind],'Relay %02d'%i,(.891*u0+.454*d0,.454*u0-.891*d0,-48),mid,s=(sw,sw,(h+48)/489))
 # A city with vertical development in several radii.
 zones=[(1800,3600,225,130,590),(3500,6400,510,220,715),(6400,10600,888,304,842),(10600,17500,980,350,942),(17500,24500,840,370,1040)]
 if not full:zones=[(m,n,int(k*.72),a,d) for m,n,k,a,d in zones]
 for lo,hi,num,h0,h1 in zones:
  for i in range(num):
   r=u(lo,hi)
   if full:a=rng.triangular(.23,3.90,2.06) if i%5 else u(.35,4.2)
   else:a=u(-pi,pi)
   x,y=r*cos(a),r*sin(a)
   if full and (y<-1400 and x>800 or abs(.891*x+.454*y)>(5680-.454*x+.891*y)*.56):continue
   if full and y<-700 and r<3200:continue
   h=u(h0,h1)*(1+.19*(sin(x/900)*cos(y/1700)))*.84+30
   if rng.random()<.048:h*=1.25
   if full:
    xp=(.891*x+.454*y)/(5680-.454*x+.891*y)
    if abs(xp)<.12:h=min(u(398,542),h)
    elif xp>.12:h*=.82+.14*cos(39*xp)
    if abs(xp+.137)<.045:h=min(u(424,567),h)
    if -.22<xp<-.18:h*=.78
    if getattr(air,'districts',False) and xp>.071:
     step=min(1.,max(0.,(xp-.071)/.041))
     level=.48+.115*sin(57*xp-.47)+.075*cos(133*xp-1.8)+.076*sin(y/807.)
     h*=1+step*step*(3-2*step)*(level-1)
    if getattr(air,'meridian',False):
     from sets.meridian import terraces
     h=terraces(xp,y,r,h)
   h*=.89 if full else 1.0
   h=min(h,(limit(x,y)+56)*.79)
   sw=u(.38,1.22)*(1 if r<7500 else 1.3)
   kind=rng.randrange(22) if lo<=4000 else rng.randrange(9,22)
   instance(t[kind],'District %d'%lo,(x,y,-56),mid if lo<6400 else far,r=u(0,tau),s=(sw,sw,h/466))
 # Middle ground low stepped districts, distant platforms and skybridges
 for ix in range(-20,21):
  for iy in range(-16,22):
   x,y=ix*288,iy*288
   if max(abs(x),abs(y))<915:continue
   if full and (y<-4180 or x>3980 or abs(.891*x+.454*y)>(5680-.454*x+.891*y)*.45):continue
   r=hypot(x,y);ang=abs(atan2(y,x)+1.10)
   z=u(20,147) if r>2350 else u(-12,70)
   if y<0 and r<4200:z=z*.19-23
   z=min(z,limit(x,y,245)-36)
   g.block((x,y,(z-80)/2),(271,268,z+80),c(ma))
   g.block((x,y,z+1),(272,268,4),base)
   for k in range(2):
    w=u(80,126);h=u(122,251);ht=u(22,108)*(1.6 if r>2600 and y>0 else .46)
    X=x-67+k*134;Y=y+u(-12,12);H=z+ht
    H=min(H,limit(X,Y,154)-28);ht=H-z
    g.block((X,Y,z+ht*.5),(w,h,ht),c(ma));g.block((X,Y,H+1),(w+2,h+3,3.8),base if y<0 else c([base,hull,void]))
    if r<4750 and y<0 and full:
     # Parapets, nested inside roof flashes
     for s in (-1,1):
      g.block((X+w*.49*s,Y,H+4),(2.8,h,3),void)
      g.block((X,Y+h*.49*s,H+4),(w,2.8,3),hull)
      g.block((X+w*.41*s,Y,H+3.7),(1.41,h*.89,1),silver)
     # sunk ventilation panels and stair cores
     for dy in (-.34,-.13,.21):
      g.block((X,Y+dy*h,H+3.21),(w*.7,h*.148,.71),void)
      g.block((X-w*.28,Y+dy*h,H+4.01),(w*.05,h*.148,1.3),hull)
      for k0 in range(6):
       g.block((X+w*(k0-2.5)*.08,Y+dy*h,H+3.9),(w*.051,h*.136,.8),base)
     g.block((X-w*.34,Y,H+5.2),(2.4,h*.85,4.6),void)
     g.block((X-w*.31,Y,H+5.1),(1.13,h*.85,2.2),brass)
     if ix%3==0:
      g.cyl((X+w*.16,Y+h*.29,H+10),w*.18,15,base,16,False)
      g.cyl((X+w*.16,Y+h*.29,H+17.81),w*.19,2.3,void,16,False)
      g.cyl((X+w*.16,Y+h*.29,H+19),w*.16,2.3,hull,16,False)
    if r<4800 and y<1024:
     for jj in range(rng.randint(3,8)):
      xx=X+u(-.4,.4)*w;yy=Y+u(-.4,.4)*h
      hh=u(2,24)
      g.block((xx,yy,H+hh/2),(u(10,25),u(5,32),hh),c([void,base,hull,ma[2]]))
      if rng.random()<.18:g.cyl((xx,yy,H+hh+18),.82,36,void,5)
    if r<3460 and rng.random()<.17 and not (y<-600 and abs(.891*x+.454*y)<1050):
     sr=u(.3,.78);height=u(113,339)*(1 if r<2600 else 1.2)
     if y<-10 and x>0:height*=.32
     if full and abs(.891*x+.454*y)<1450:height*=.65
     height=min(height,max(22.,(limit(X,Y)-H+20.)*.77))
     # A short beacon on the north servicing block, under the departure
     # lanes. Leave the main landmarks in their surveyed positions.
     if 'beacon' in sc().get('Variant','').split('+') and abs(X+221.)<2 and abs(Y-1150.)<23:
      height=68.33
     instance(c(t),'Service spire',(X,Y,H-20),mid,r=u(-pi,pi),s=(sr,sr,height/441))
   if rng.random()<.08 and r>2550 and not (full and y<-500 and abs(.891*x+.454*y)<970):
    g.cyl((x,y,z+46),67,118,c(ma),20);g.cyl((x,y,z+108),78,17,base,20)
    g.cyl((x,y,z+119),72,12,void,24);g.cyl((x,y,z+126),54,14,hull,24)
    g.band((x,y,z+132),62,69,6,c([hull,base]),24,False)
    g.cyl((x,y,z+138),43,11,base,20)
    g.cyl((x,y,z+148),21,30,void,20)
    g.cyl((x,y,z+166),.8,45,silver,6)
 g.finish()
 if not detail:return
 g=Batch('Raised avenues / tram lines',near)
 for a in [0,pi/2,pi,1.5*pi]:
  with g.xf(r=a):
   for jj in range(3):
    y=-822-jj*590;z=[18,73,98][jj]+(0 if a==0 or a==pi else 18)
    g.block((0,y,z),(10800,58,13),void)
    g.block((0,y,z+7),(10800,50,2),base)
    for y0 in [-26,26]:
     g.block((0,y+y0,z+7),(10800,2,9),hull)
     g.block((0,y+y0,z+10.5),(10800,2.6,2.1),void)
     g.block((0,y+y0,z+12),(10800,1.6,.9),brass)
     g.block((0,y+y0,z-1),(10800,7,2),base)
    for k in [-22,22,-2,2]:g.block((0,y+k,z+8),(10800,1.7,1.4),silver if abs(k)>5 else hull)
    for k in range(-55,56):
     x=k*98
     g.taper(x,y,-100,z,24,38,20,18,base)
     g.taper(x,y,z-21,z-5,20,18,30,58,hull)
     g.block((x,y+29,z+4),(91,2,2),brass)
     if k%3==0:g.block((x,y-30,z+1),(54,.7,1.1),warm if jj!=2 else cool)
     if jj==0:
      g.block((x,y-16,z+10),(29,4,4),hull)
      for ix in range(-4,5):g.block((x+ix*10,y+u(-18,16),z+8.72),(u(4,9),1.4,.9),c([void,hull,warm,cool,base]))
   for i in [-3,-2,-1,1,2,3]:
    x=i*181;h=u(5,23);w=u(104,168)
    g.block((x,-645,h-39),(w,105,88),c(ma))
    g.block((x,-647,h+5),(w+4,108,6),base)
    for j in range(8):
     l=u(3,16)
     g.block((x+u(-.42,.42)*w,-645+u(-42,42),h+6+l/2),(u(8,28),u(9,21),l),c([silver,void,base,hull]))
 g.finish()
 return ma,details
