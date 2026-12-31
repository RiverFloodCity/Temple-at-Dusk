"""The distant western slope and a pair of airship interchanges.
Project heights in the city grid. The NW light path remains open to the Temple.
"""
from lib.finish import *

def terraces(xp,y,r,h):
 # Coarse strata: the terminal precinct at the back of the west canal
 # is lower. Do not distribute all of the summits along one horizon.
 west=smooth((-xp-.041)/.059)*smooth((xp+.261)/.082)
 south=smooth((r-4480.)/3106.)
 line=.876+.129*sin((xp+.009)*93)+.117*cos(xp*39-1)+.068*sin(155*xp+.11)+.05*sin(y/1433.)
 level=lerp(h,h*line,west*south)
 if -.225<xp<-.06 and r>2752.:
  level*=1.-.31*math.exp(-((xp+.155)/.021)**2)
 return level

def banks(air,ma,details,layout):
 base,silver,void,hull,brass,warm,cool,red=details
 edge=collection('75  /  The antenna yards')
 g=Batch('Interchange • relay and rain collector',edge)
 def pos(u,d):return (.891*u+.454*d,.454*u-.891*d,-49.)
 # Keep low enough for the sun to clear the last aerial. The most
 # distant ranges carry a group of finer, slightly tilted profiles.
 spec=[
  (-.126,-5160,593,1,62.),(-.129,-4940,494,0,31.),(-.119,-5518,513,2,52.),
  (-.106,-4320,535,2,27.),(-.095,-3172,486,0,31.),(-.087,-4146,702,0,41.),
  (-.09,-3984,633,1,35.),(-.082,-3891,575,2,27.),(-.161,-3828,439,1,23.),
  (-.183,-2464,471,0,44.),(-.178,-2417,401,1,35.),(-.175,-2804,391,2,36.),
  (-.233,-2934,587,0,26.),(-.139,-1896,314,0,25.),(-.137,-1701,255,2,30.),
  (.157,-5869,763,2,35.),(.161,-5371,644,1,39.),(.151,-5906,512,0,31.),
  (.142,-3371,424,1,34.),(.179,-2721,536,0,38.),(.131,-2441,468,2,26.)]
 for i,(ratio,d,height,kind,width) in enumerate(spec):
  if 'southwind' in layout and ratio>0:continue
  if 'windward' in layout and ratio<0:continue
  if 'junction' in layout and i in (5,6,7):
   ratio-=.0105
   if i==5:height-=62.
   elif i==7:height-=53.
  u=(5660-d)*ratio-18.
  dark=ma[(i+2)%6];body=ma[(i+4)%6]
  with g.xf(pos(u,d),r=i*1.347,s=(width/50,width/50,(height+49.)/600.)):
   if kind==0:
    # Wind collector, with a taper rising from the central shaft.
    g.lathe((0,0,0),[(58,0),(58,194),(47,279),(47,348),(57,383),(62,396),(62,411),(55,419),
                      (39,432),(38,452),(22,478),(17,511),(14,516),(6.1,540),(2,577)],
      [body,base,dark,body,silver,dark,base,dark,hull,body,void,silver,body,dark],28,False)
    g.cyl((0,0,534),2.23,121,brass,8,False,.86)
    for z,r in [(291,48),(396,63),(412,63),(438,41),(454,38),(517,14)]:
     g.cyl((0,0,z),r,3.4,brass,24)
     g.cyl((0,0,z+.822),r+.59,.836,cool,24)
    for a in range(8):
     with g.xf(r=a*tau/8):
      g.taper(51,0,129,321,23,16,15,13,ma[3],-6)
      g.taper(52,0,321,403,17,9,23,15,silver,2)
      if a%2:g.cyl((54.,0.,426),.62,64,void,5)
   if kind==1:
    # A cluster of rectangular hulls, interrupted by two service platforms.
    for j in (-2,-1,0,1,2):
     p=j*22
     rise=452-abs(j)*52+22*sin(j*4.4+i)+int(j==0)*42
     g.taper(p,0,-1,rise,27,58,19,46,dark if j%2==0 else body,0,j*4.)
     g.block((p,j*4.,rise),(25,48,8),void)
     g.taper(p,j*4.,rise+3,rise+47,18,39,11,22,hull)
     g.rod((p,j*4.,rise+16),(p,j*4.,575 if j==0 else rise+90),1.6,brass,6,.95)
     g.block((p,j*3.-25,rise*.521),(2.47,3.3,rise*.818),ma[0])
    for z,r in [(246,71),(267,72),(321,60)]:
     g.rounded((2,0,z),(2*r,87,7),18,brass)
     g.rounded((2,0,z-4),(2*r-11,81,3),16,void)
     g.rounded((2,0,z-6),(2*r-9,83,1.2),16,warm)
   if kind==2:
    g.lathe((0,0,0),[(51,0),(46,227),(37,299),(35,311),(33,318),(31,412),(22,435),(17,441),(13,535),(9,550),(7,577),(2,590)],
        [dark,body,dark,silver,body,base,brass,body,void,body,hull],18,False)
    for a in range(4):
     with g.xf(r=a*tau/4):
      g.cyl((39,0,195),8,391,ma[0],9,False,5)
      g.rod((37,0,389),(12,0,511),5,brass,6,1)
      g.cyl((36,0,384),.91,128,void,6)
   if i in (3,5,13,15,19):
    if kind==1:g.cyl((0,0,579.5),1.33,14.,hull,7,False)
    g.oval((0,0,586),2.39,red,6,4)
 g.finish()


def runoff(air,ma,details):
 # Smaller vertical structures relieve the broad roof piers below the high towers.
 rng=random.Random(887);r=rng.uniform
 base,silver,void,hull,brass,warm,cool,red=details
 co=collection('77  /  Reclamation stacks')
 g=Batch('Overflow and cisterns',co)
 step=0
 for i in range(7):
  d=r(-3320,-500);u=r(1022,1555)
  for k in range(3+i%4):
   x=u+.454*(d+1320)*.203+(k-2)*55.432;y=d+k*23.861
   h=r(133,285)-abs(k-2)*22
   with g.xf((.891*x+.454*y,.454*x-.891*y,0),.122):
    w=r(19,31)
    g.block((0,0,h/2-33),(2*w,2.83*w,h+66),ma[k%6])
    g.block((0,0,h),(2.04*w,2.95*w,5),base)
    g.block((.36*w,.3*w,h+6),(1.01*w,1.876*w,9),void)
    if k%3:
     g.lathe((0,0,h),[(13,0),(13,22),(10,26),(9,59),(6,63),(4,77)],[ma[2],void,silver,base,hull],12)
     g.cyl((0,0,h+79),.87,27,hull,7,False)
    else:
     g.taper(0,0,h,h+38,34,42,23,27,ma[0],3)
     g.block((0,0,h+30),(27,32,2),brass)
    for j in range(2):
     g.cyl((-w*.84,w*(j-.4),h+14),.61,r(33,71),void,6,False)
   step+=1
 g.finish()

def tide(g,sh,p,inc,dist,dp,night,amount):
 # Two levels of haze: a bright curtain over the west bank and blue exhaust
 # caught under the high road. Depth clamps keep the closer traffic clear.
 axis=V((.454,-.891,0));v=V((.891,.454,0))
 u=g.dot(p,axis);den=g.val('MAXIMUM',.2,g.dot(inc,axis))
 ray=dp.outputs['Is Camera Ray']
 for depth,peak,yield0 in [(1268.,203.,.245),(2740.,81.,.133)]:
  d=g.val('DIVIDE',g.add(depth,g.mul(u,-1.)),den)
  point=g.vec('ADD',p,g.vec('MULTIPLY',inc,g.combine(d,d,d)))
  z=g.xyz(point)[2];x=g.dot(point,v)
  salt=g.noise(g.vec('MULTIPLY',point,(.00171,.00123,.00513)),1.,5.4,.604,.118)
  pennant=g.add(g.mul(z,1.),-peak,g.madd(salt,138.,-69.),g.mul(x,.117))
  rise=g.map(g.val('ABSOLUTE',pennant),48.,322. if depth<2100 else 174.,1,0)
  wind=g.map(x,-717,288,1.,.126)
  if depth<2100:
   tint=g.mix((.065,.062,.132) if night else (.218,.114,.164),(.124,.098,.157) if night else (1.011,.396,.153),wind)
   weight=g.madd(wind,.741,.29)
  else:
   tint=g.mix((.019,.048,.121) if night else (.081,.115,.175),(.166,.126,.123) if night else (.321,.118,.091),wind)
   weight=g.madd(wind,-.533,1.13)
  f=g.mul(g.map(d,-282,280,0,1),g.map(g.add(dist,g.mul(d,-1)),-210,260,0,1),rise,ray,
     g.map(salt,.37,.63,.663,1.241),weight,amount*yield0*(.75 if night else 1.))
  sh=g.blend(f,sh,g.em(tint))
 return sh

def wind(w,night,intensity=1.):
 # Consolidate the scud into a cloud over the east end of the avenue.
 g=Graph(w.node_tree,False)
 bg=[n for n in g.ns if n.type=='BACKGROUND'][-1]
 src=bg.inputs[0].links[0].from_socket
 uv=next(n for n in g.ns if n.type=='TEX_COORD').outputs['Generated']
 z=g.xyz(uv)[2]
 x=g.dot(uv,V((.891,.454,0)))
 line=g.add(z,-.038,g.mul(x,-.158))
 def air(k):
  v=g.combine(g.mul(x,8.537),g.mul(g.dot(uv,V((-.454,.891,0))),12.),g.madd(line,37.7,k))
  v=g.vec('ADD',v,(4.37,.753,5.15))
  f=g.noise(v,1.404,6.47,.613,.463)
  small=g.noise(v,4.97,5.4,.587,.318)
  return g.add(f,g.madd(small,.447,-.2235))
 m=air(.0)
 under=air(.334)
 margin=g.map(x,-.175,.168,0,1)
 ceiling=g.add(line,g.madd(m,.0961,-.04805))
 edge=g.map(ceiling,-.012,.013,0,1)
 height=g.map(line,-.038,.05,1.,.344)
 amount=g.mul(margin,edge,height,g.map(m,.371,.651,.21,1.),intensity)
 rim=g.map(g.add(m,g.mul(under,-1)),.032,.136,0,1)
 side=g.map(x,-.017,.208,0.,1.)
 body=g.mix((.183,.093,.165) if night else (1.266,.436,.218),(.032,.048,.134) if night else (.308,.156,.174),side)
 blend=g.mix(src,body,amount)
 crest=g.mul(rim,edge,margin,g.map(line,-.046,.034,1.,.086),.681*intensity)
 blend=g.mix(blend,(.188,.047,.07) if night else (1.541,.517,.148),crest,'ADD')
 g.set(bg,0,blend);g.arrange(next(n for n in g.ns if n.type=='OUTPUT_WORLD'))


def standardize(t):
 # The portico is also opened as an independent interior set in III and IV.
 # In the long shot, its embedded mesh instances need the very same extinction
 # curve as the masonry either side, including the material slots inside them.
 visited=set()
 def grade(co):
  if not co or co.name in visited:return
  visited.add(co.name)
  for ob in co.all_objects:
   if ob.instance_type=='COLLECTION':grade(ob.instance_collection)
   if ob.type!='MESH':continue
   for m in ob.data.materials:
    if not m or m.get('air') or not m.node_tree:continue
    surface=next((o for o in m.node_tree.nodes if o.type=='OUTPUT_MATERIAL'),None)
    if surface and surface.inputs[0].is_linked:t.air.apply(m,.081)
 for co in [t.core,t.terraces,t.towers,t.fittings]:
  grade(co)

