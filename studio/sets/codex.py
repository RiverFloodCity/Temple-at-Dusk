"""Animated brass-and-quartz register. In-glass marks, bound to the archivist's finger."""
from lib.ornament import *
from lib.finish import emit
from cast.motion import cue

def contact(n,c,levels):
 m=emit('Register / '+n,c,.06)
 e=next(x for x in m.node_tree.nodes if x.type=='EMISSION')
 for f,w in levels:key(e.inputs[1],'default_value',f,w)
 m.cycles.emission_sampling='NONE'
 return m
def select_record(h,co,pad,r,warm,blue,fade):
 rng=random.Random(932);u=rng.uniform
 P=pad(0,0);R=(r,0,0)
 pulse=contact('Affirmation','#ffeabc',[(1,1.37),(20,1.37),(24,8.203),(34,2.357),(52,3.),(56,5.765),(68,1.79)])
 response=contact('Start of list','#72d9ff',[(1,.452),(24,.452),(31,1.971),(39,1.271)])
 brass=contact('Recall','#ffb54c',[(1,.29),(32,.334),(44,2.96),(53,2.11),(90,1.06)])
 steel=emit('Index • inlaid line','#2f7dba',.383)
 sea=emit('Index • milky glass','#4e97ce',1.733)
 g=Batch('Register • inner dials',co)
 # Slit scales respect the shape of the working hand.
 for j in range(60):
  a=tau*j/60
  with g.xf((-.146,-.004,.00034),a):
   g.block((0,.141,0),(.00138 if j%5 else .00206,.0037 if j%5 else .009,.00029),steel if j%5 else sea)
 for j in (1,2,3,4,5,6):
  a=.212+j*tau/7.
  g.band((-.146,-.004,.00048),.147,.148,.00037,sea if j==5 else steel,15,False,a,.841)
  g.band((-.146,-.004,.000496),.149,.152,.000372,brass if j in (1,2) else fade,7,False,a+.026,u(.112,.212))
 # Waypoints in a single path. Their outer edges pick up after a selection.
 for i,(x,y) in enumerate([(-.109,.115),(-.083,.052),(-.066,.033),(-.201,.063),(-.261,.041),(-.222,-.052),(-.257,-.072),(-.185,-.095)]):
  g.band((x,y,.00051),.00517,.00624,.00034,brass if i in (4,5,6) else sea,18,False)
  g.cyl((x,y,.000468),.00182,.00068,pulse if i==5 else response,10)
  if i not in (0,3,7):
   length=math.hypot(x-x0,y-y0)
   with g.xf(((x+x0)*.5,(y+y0)*.5,.00037),math.atan2(y-y0,x-x0)):
    g.block((0,0,0),(length-.012,.000622,.0005),sea)
  x0,y0=x,y
 # A repeated family of letterforms with a group header and a binding number.
 for i in range(11):
  y=-.131+.0237*i
  g.block((.181,y-.009,.000201),(.287,.00057,.00031),steel)
  for k in range(4):
   g.block((.037+.00353*k,y,.000354),(.001946,.003+u(.001,.009),.000409),sea if k<2 else steel)
  group=4 if i%4==1 else (6 if i%3 else 5)
  inscription(g,(.09,y,.000572),group*.009,.0122,.00059,brass if i in (3,8) else sea,319+i,group,'XY')
  for j in range(rng.randint(2,4)):
   x=.136+j*.039
   n=rng.randint(2,4)
   for k in range(n):g.block((x+k*.0083,y,.00043),(.00566,.0022,.00054),sea if j==0 else fade)
   g.block((x+.0123,y+.004,.00044),(.0291,.000893,.000511),response if j==0 and i%3==2 else steel)
  for k in range(rng.randint(1,4)):
   g.block((.317-k*.0042,y,.000612),(.00209,.0061,.00041),warm if (i*4+k)%13==0 else sea)
  g.band((.28,y,.000493),.00383,.0057,.000418,sea if i%4 else response,16,False,.681,4.89)
 # Astral symbol and the short titles set above the dividers.
 g.block((.017,0,.000215),(.000841,.296,.00035),steel)
 g.block((.176,.129,.000215),(.298,.00107,.00035),sea)
 g.block((.046,.13,.000496),(.034,.00289,.00046),warm)
 g.band((.048,.145,.000397),.00704,.009426,.00044,response,22)
 g.block((.048,.145,.00048),(.001416,.024,.000302),pulse)
 inscription(g,(.116,.145,.00046),.095,.014,.000667,response,416,8,'XY')
 for j in range(4):
  g.block((.216+j*.029,.145,.00045),(.026,.00584,.00062),sea if j==1 else steel)
 for x in [-.349,.345]:
  for y in [-.157,.156]:
   g.block((x,y,.000526),(.012,.0009,.00047),response)
   g.block((x,y,.000511),(.00109,.015,.00041),response)
 g.finish(P,R)
 # Each little drawer responds in turn. No temporal texture substitutions.
 for i in range(3,9):
  t=24+(i-3)*3
  last=i==8
  chan=contact('drawer %s'%i,'#ffd286' if last else '#459ee7',
           [(1,.014),(t-1,.014),(t+1,1.436 if last else .67),(t+5,.494 if last else .098),(t+12,.357 if last else .016)])
  g=Batch('Register • leaf %02d'%i,co)
  for k in (-1,1):
   g.block((.178,.00793*k,.000758),(.287,.00128,.00028),chan)
   g.block((.178+.147*k,0,.000731),(.00251,.0146,.000261),chan)
  g.finish(pad(0,-.131+.0237*i),R)
 # The four quadrants of the reticle remain open beneath the index.
 g=Batch('Search • selection',co)
 for i in range(4):
  with g.xf(r=i*pi/2):
   g.band((0,0,0),.024,.0264,.00034,warm,15,False,.083,1.327)
   g.block((.0266,0,0),(.016,.00154,.00041),pulse)
   g.block((.0113,0,.0001),(.00476,.00136,.00049),pulse)
 g.cyl((0,0,0),.00334,.00027,pulse,18)
 cur=g.finish((0,0,0),R)
 for f in range(1,70):
  x,y=cue(f,[(1,(-.222,-.052)),(23,(-.222,-.052)),(41,(-.104,.019)),(55,(.079,.052)),(68,(.114,.041)),(120,(.114,.041))])
  key(cur,'location',f,pad(x,y,.001414))
 for f,t in [(1,1.12),(19,1.08),(24,.81),(30,.941),(41,.923),(57,.77),(65,1.09)]:key(cur,'scale',f,(t,t,1))
 # Ring reflected under the glass. Thins on expansion.
 ring=contact('Tap','#62d4fb',[(1,0.),(21,0.),(25,2.613),(30,1.417),(41,0.)])
 g=Batch('Search • glint',co)
 for i in range(8):g.band((0,0,0),.023,.02366,.000312,ring,18,False,tau*i/8+.021,.745)
 echo=g.finish(pad(-.222,-.052,.000936),R)
 for f,t in [(1,.91),(22,.91),(30,2.151),(42,3.776)]:key(echo,'scale',f,(t,t,1))


def latch_time(f):
 from cast.motion import step
 return f+14.*step(f,20,33) if 'cadence' in sc().get('Variant','').split('+') else f

def force(f):
 from cast.motion import step
 f=latch_time(f)
 return step(f,4,20)*(1.-step(f,43,56))

def retainer(h,co,pad,angle):
 # A sprung index latch in a recessed bezel with an engraved collar.
 early=14 if 'cadence' in sc().get('Variant','').split('+') else 0
 lit=contact('Index latch','#ffc271',[(1,.041),(14,.053),(19,2.96),(26,1.625),(48-early,1.598),(56-early,.041)])
 g=Batch('Register • pressure key',co,bv=.00148)
 g.rounded((0,0,0),(.036,.052,.008),.008,h.steel)
 g.rounded((0,0,.00367),(.026,.042,.00097),.0059,lit)
 for i in (-1,1):g.block((0,.0131*i,.00417),(.0085,.00217,.00025),h.steel)
 keycap=g.finish((0,0,0),(angle,0,0))
 for f in range(1,62):
  gap=.00204-.002754*max(0,(force(f)-.796)/.204)
  key(keycap,'location',f,pad(.398,-.074,gap))

