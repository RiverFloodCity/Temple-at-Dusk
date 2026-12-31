"""The north berth. Local level 0 of the platform is +97 m on the survey."""
from lib.lookout import *
from sets.transit import ships,flight

def apron(a,h,air,origin):
 root=sc().collection;before=set(root.children)
 visiting=getattr(air,'berth',False)
 grounded='quoin' in a.variant.split('+')
 t=Temple(air,True,not visiting)
 t.nite=t.accents=t.copper
 t.gate();t.foundation()
 co=collection('62   /   The apron • lights in relay')
 g=Batch('Transfer deck • centre, refuelling and freight',co,bv=.079)
 d=Batch('Guide lights • transits, lifts, steps',co)
 rng=random.Random(479);c=rng.choice;u=rng.uniform
 def lamp(n,f,col='#9ae4ff',power=19):
  m=emit('North berth • '+str(n),col,.06)
  if visiting:return air.apply(m)
  node=next(n for n in m.node_tree.nodes if n.type=='EMISSION')
  for k,v in [(-1,.015),(1,power*.92),(3,power*1.06),(7,power)]:
   key(node.inputs[1],'default_value',int(f+k),v)
  return air.apply(m)
 red=air.apply(emit('Mooring • identification','#ff461f',13.6))
 amber=air.apply(emit('Mooring • kitchen','#ffb960',2.58))
 cyan=air.apply(emit('Mooring • link','#7ed4ff',2.67))
 warm=air.apply(emit('Mooring • return','#ffdb91',6.79))
 with g.xf((0,793,97)),d.xf((0,793,97)):
  # The wheel and paired incisions recur on the paving of the great hall.
  g.cyl((0,0,.96),84.41,.41,t.copper,128)
  for i in range(32):
   a0=tau*i/32
   for j,(r,r1) in enumerate([(22,34.91),(35.12,52.1),(54.,67.57),(68.01,76.89),(77.2,83.88)]):
    d.band((0,0,1.147),r,r1,.12,c(t.plates[1:]) if j in (0,3) else (t.ash if j==1 else t.copper),6,False,a0+.002,tau/32-.004)
   with g.xf(r=a0),d.xf(r=a0):
    if abs(sin(a0))>.254 or cos(a0)>0:
     onset=59+1.303*abs(i-16)
     m=lamp('Rim %02d'%i,onset,'#ffbd67' if i%4==0 else '#a0e8ff',17.7)
     g.block((0,90.44,1.36),(7.65,3.66,1.012),t.copper)
     d.block((0,90.44,1.88),(5.365,1.278,.59),m)
     for y in [85.23,87.68]:
      d.block((0,y,1.341),(2.375,1.41,.356),m)
     if i%4==0:
      g.cyl((0,94.66,2.681),1.31,4.52,t.bronze,10,False,.61)
      d.cyl((0,94.66,5.112),.48,.875,red,10)
     else:
      for x in (-3.6,3.6):d.block((x,79.88,1.293),(.596,4.3,.154),t.rail)
    d.block((0.,56.64,1.189 if grounded else 1.237),(.412,5.226,.078 if grounded else .112),t.rail)
    if i%2==0:
     if grounded:
      # 2.34 × 3.75 m refuelling hatch. Cast surround, separate
      # leaves, recessed handle pads and a painted line between bolts.
      # All fastening layers turn down into the deck, including the
      # little running joints visible in the low view under the wing.
      with d.xf((0.,62.47,0.)):
       d.rounded((0,0,1.186),(2.476,3.844,.064),.093,t.slit,'XY',5)
       d.rounded((0,0,1.211),(2.416,3.811,.028),.076,t.rail,'XY',4)
       d.rounded((0,0,1.216),(2.374,3.763,.028),.063,t.slit,'XY',4)
       for side in (-1,1):
        d.rounded((side*.589,0,1.219),(1.153,3.727,.032),.059,t.bronze,'XY',5)
        for n in range(8):
         x=1.096*side;y=-1.731+.495*n
         d.cyl((x,y,1.234),.035,.006,t.slit,14)
         d.cyl((x,y,1.237),.023,.005,t.rail,6)
        for k in (-1,1):
         d.block((side*.56,k*1.756,1.2354),(.786,.053,.002),t.lime)
         x=.178*side;y=k*1.145
         d.rounded((x,y,1.234),(.212,.533,.013),.045,t.ash,'XY',6)
         d.rounded((x,y,1.24),(.171,.51,.011),.037,t.slit,'XY',5)
         d.block((x,y,1.247),(.047,.41,.016),t.copper)
         for s1 in (-1.,1.):
          d.block((x,y+.197*s1,1.249),(.126,.064,.016),t.rail)
        for q in range(12):
         d.block((side*.629,-.628+.114*q,1.236),(.634,.049,.004),t.slit,.114*side)
     else:d.block((0.,62.47,1.237),(2.34,3.746,.135),t.bronze)
    if i%8==0:
     d.block((0,34,1.34),(4.46,27.142,.33),t.slit)
     for x in (-1.43,0.,1.43):d.block((x,34,1.54),(.48,19.79,.21),t.rail)
     for x in (-9,9):
      for y in range(16,53,6):
       signal=lamp('Line %d %d %d'%(i,x,y),88-y*.143,'#ffd595',6.87)
       if 'levelling' in a.variant.split('+'):
        # The four principal radial lanes cross the service wheel.
        # The cover plate is keyed into the lower deck, which drops
        # 42 mm at the inspection channel. Flush lenses, hard curbs.
        d.rounded((x,y,1.17),(.782,3.508,.129),.091,t.slit,'XY',5)
        d.rounded((x,y,1.224),(.739,3.451,.038),.079,t.rail,'XY',5)
        d.rounded((x,y,1.24),(.551,3.308,.028),.069,t.slit,'XY',5)
        for sgn in (-1,1):
         d.rounded((x+.132*sgn,y,1.254),(.211,3.178,.019),.061,signal,'XY',5)
         for h0 in (-1.473,-.548,.548,1.473):
          d.cyl((x+.321*sgn,y+h0,1.245),.026,.013,t.slit,8)
          d.cyl((x+.321*sgn,y+h0,1.251),.016,.006,t.rail,6)
       else:d.block((x,y,1.349),(.713,3.41,.246),signal)
  for r,w,ma in [(9,.821,t.bronze),(13,.563,t.lime),(21,1.45,t.rail),(29,.41,t.slit),(31,.28,t.slit),(35,.91,t.bronze),(53,.43,t.lime),(54,.63,t.lime),(66,.61,t.bronze),(75,.511,t.slit),(85.55,.616,t.rail)]:
   if 'dockmaster' in a.variant and r>20:
    d.band((0,0,1.187),r-w,r,.045,ma,240,False)
   elif visiting and r in (29,31,35,53,54):
    d.band((0,0,1.222),r-w,r,.047,ma,240,False)
   else:d.band((0,0,1.367),r-w,r,.27,ma,128,False)
  for i in range(8):
   if visiting and i in (4,5):continue
   if grounded:
    start=tau*i/8+.064;span=tau/8-.128
    d.band((0,0,1.191),51.782,52.811,.078,t.slit,64,False,start,span)
    d.band((0,0,1.228),51.821,52.751,.021,t.copper,64,False,start+.0004,span-.0008)
    strip=lamp('Inner ring %d'%i,83+abs(4-abs(i-3.5)),power=4.89)
    for seg in range(12):
     pos=start+span*seg/12
     d.band((0,0,1.238),51.868,52.697,.016,t.rail,7,False,pos+.0007,span/12-.0014)
     d.band((0,0,1.245),51.93,52.618,.015,t.slit,7,False,pos+.0011,span/12-.0022)
     for r0 in (52.044,52.386):
      d.band((0,0,1.254),r0,r0+.119,.009,strip,7,False,pos+.0017,span/12-.0034)
   else:d.band((0,0,1.515),51.883,52.71,.224,lamp('Inner ring %d'%i,83+abs(4-abs(i-3.5)),power=4.89),24,False,tau*i/8+.064,tau/8-.128)
  # Removable pod service stations are off the cross-axes.
  for i in range(4):
   with g.xf(r=i*pi*.5+.777),d.xf(r=i*pi*.5+.777):
    g.block((0,76.26,3.614),(21.39,12.674,4.847),t.copper)
    g.block((0,76.72,5.803),(19.24,10.187,.52),t.bronze)
    d.block((0,75.72,4.773),(21.91,12.024,1.195),amber)
    for k in range(7):
     d.block((-7.613+k*2.512,76,6.165),(1.66,6.596,.44),t.slit)
    for s in [-1,1]:
     for k in range(3):
      g.cyl((s*13,72.5+k*3.215,2.741),1.275,2.93,c([t.trava,t.copper,t.bronze]),12)
     for k in range(4):
      g.block((s*(8.57-k*2.931),64.112,u(1.712,2.38)),(2.503,3.7,1.69),t.ash)
  for j in range(16):
   y=-197+j*7.89;m=lamp('Axial %d'%j,50+j*.693,power=18)
   for s in [-1,1]:
    d.block((s*16.77,y,1.819),(1.27,4.933,.542),m)
    d.block((s*9.16,y,1.178),(.461,5.99,.23),t.rail)
    if j%4==2:
     g.block((s*20.72,y,3.827),(2.3,1.97,5.541),t.copper)
     d.block((s*20.72,y,6.983),(1.511,1.228,.71),amber)
 # Service buildings below the concourse. Nested plates and off-axis air bridges.
 for side in (-1,1):
  for j in range(3):
   for i in range(5):
    x=side*(169.+153*j+u(-17,12));y=519+i*102.+u(-9,9);z=u(-51,42)
    w=u(89,119);v=u(44,83)
    g.block((x,y,-111+z*.5),(w,v,222+z),t.copper)
    for k in range(3):
     g.block((x,y,z-18*k),(w+7.5,v+6.1,3),t.ash)
     d.block((x,y,z-18*k-4.6),(w+.51,v+.718,1.337),c([t.inter,t.slit,amber]))
    for k in range(8):
     xx=x+u(-w*.411,w*.411);yy=y+u(-v*.41,v*.41);hh=u(5,37)
     if k%2:
      g.block((xx,yy,z+hh*.5),(10.7,13.,hh),t.ash)
      d.block((xx,yy,z+hh),(11.,13.67,1.51),c([t.slit,t.copper,t.bronze]))
     else:
      g.cyl((xx,yy,z+hh*.5),6.305,hh,t.copper,16,False,5.173)
      d.band((xx,yy,z+hh+.419),4.992,5.643,1.59,c([t.slit,t.inter,t.ash,cyan]),18,False)
    for k in range(14):
     d.block((x+u(-41,41),y+u(-29,29),z+2.501),(u(1,4),1.19,1.415),c([amber,t.copper,warm,t.slit,t.inter]))
  for j in range(5):
   x=side*(67+j*87.313)
   z=-17.+j*8.
   if j==0:x*=2.92
   g.block((x,822,z),(18,551,8.861),t.copper)
   for k in [-1,1]:
    for i in range(53):d.block((x+7*k,551+i*10.2,z+4.612),(1.19,4.79,.424),c([t.inter,t.inter,amber,cyan]))
 for j in range(4):
  g.block((0,671+j*97,-37+j*12),(941,14.3,6.172),t.copper)
  for k in range(-46,46):
   d.block((k*10,665+j*97,-33.+12*j),(.953,2.787,1.536),c([amber,cyan,t.inter]))
 if getattr(air,'service',False):
  from sets.slip import cityfront
  cityfront(t,co,air)
  if visiting and 'outfall' in a.variant:
   from sets.perimeter import oculus,tender
   oculus(t,co,air)
   if 'dockmaster' not in a.variant:tender(co,t,air)
   if 'rivet' in a.variant:
    from sets.perimeter import kiosks
    kiosks(t,co,air)
  if "slip" in a.variant:
   from sets.slip import landing
   landing(t,co,air)
  if "relay" in a.variant:
   from sets.slip import relays
   relays(co,.66 if "dim" in a.variant else 1.)
 g.finish();d.finish()
 ships0=ships(air,True)
 for i,p in enumerate([(-41.46,819.36,101.83),(39.671,764.561,101.115),(36.28,828.81,101.39),(-29.88,762.,100.37)]):
  if visiting and i==3 or 'dockmaster' in a.variant:continue
  instance(ships0[[5,4,1,3][i]],'Docked • '+str(i),p,co,r=-.572+i*1.441,s=[.89,1.08,.98,.97][i])
 if 'dockmaster' in a.variant:
  from sets.fleet import berth
  berth(co,air,visiting)
 else:flight(co,ships0[-1],'Last departure',(-14.,842.,107.),(-175.,882.,144.),scale=.873,bank=-8,frame=(.28,1.51))
 for j in range(16):
  x=u(-388,388);y=u(883,939);z=u(60,121)
  s=(-1)**j
  flight(co,c(ships0[:-1]),'Near the waterworks',(x,y,z),(x+194*s,y+22*s,z-1),scale=u(.419,.87),bank=u(-4,6))
 for p,w,col in [((11.,823.,151.81),29000,'#95cbff'),((-26.,763.,146.),21800,'#ffad60')]:
  if visiting:continue
  panel(co,'Gantry bounce',p,(p[0],p[1]+5,97),39,46,w,col,126)
 bank=collection('North berth • absolute',False)
 for col in set(root.children)-before:
  bank.children.link(col);root.children.unlink(col)
 instance(bank,'Below the terrace',-V(origin))

