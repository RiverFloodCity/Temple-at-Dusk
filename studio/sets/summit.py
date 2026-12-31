"""Dispatch stations above the council approaches. The pad is shared by several
types. A circular jack at deck level takes the weight of a landing shuttle.
"""
from sets.fleet import *
STOP=444.48
def pavement(t):
 co=collection('High docks / a receiving circle',False)
 g=Batch('Ejector plate / locked position',co,bv=.018)
 g.cyl((0.,0.,-.23),8.41,.46,t.copper,112)
 for k,(a,b,n,mat0,mat1) in enumerate([(9.26,14.52,24,t.ash,t.copper),(14.58,20.65,32,t.ash,t.copper),(20.72,24.62,48,t.ash,t.trava)]):
  for j in range(n):
   s=j*tau/n
   g.band((0.,0.,-.219),a,b,.438,mat1 if (j*7+k)%13 in (5,11) else mat0,6 if n!=48 else 4,False,s+.002,tau/n-.004)
 for a,b in ((.46,.893),(3.12,3.23),(5.89,5.99),(7.48,7.98),(10.48,10.55),(14.64,14.82),(20.94,21.133),(23.14,23.819)):
  for j in range(12):
   if j%3==2 and a>22:continue
   g.band((0,0,-.015),a,b,.031,t.bronze if 2<a<22 else t.lime,8,False,j*tau/12+.017,tau/12-.036)
 for j in range(24):
  with g.xf(r=j*tau/24):
   for x in [-1.,1.]:g.block((x*.343,23.568,.008),(.136,1.156,.024),t.rail)
   if j%3==2:
    g.rounded((0.,19.362,.013),(1.837,1.826,.052),.312,t.slit)
    for y in range(5):g.block((0.,18.71+y*.33,.046),(1.364,.209,.057),t.copper)
    g.block((0.,20.081,.056),(1.189,.094,.043),t.nite)
   if j%6==0:
    for x in [-1.,1.]:g.block((x*1.624,15.161,.007),(.236,7.73,.019),t.trava)
    for n in range(4):
     g.extrude([(-.91,11.64+1.07*n),(.0,11.23+1.07*n),(.91,11.64+1.07*n),(.91,12.07+1.07*n),(.0,11.66+1.07*n),(-.91,12.07+1.07*n)],.002,.012,t.bronze,'XY')
 g.finish()
 return co
def wagon(t):
 co=collection('Tow tractor / two power banks',False)
 g=Batch('Tow tractor / open seat, battery enclosure',co,bv=.039)
 g.rounded((0,0,.384),(1.718,3.919,.445),.327,t.copper)
 g.rounded((0,.25,.73),(1.764,3.21,.51),.258,t.bronze)
 g.rounded((0,-1.595,.681),(1.678,.734,.221),.143,t.rail)
 for s in (-1,1):
  x=s*.732
  for y in (-1.326,1.33):
   g.rod((x-.189,y,.372),(x+.189,y,.372),.369,t.slit,20)
   g.rod((x,y,.372),(x+s*.209,y,.372),.234,t.copper,20)
  g.block((s*.427,-1.96,.683),(.517,.049,.097),t.panes)
  g.block((s*.635,1.862,.659),(.174,.042,.108),t.ruby)
  for k in range(5):g.block((x*1.214,.21+k*.263,.721),(.028,.118,.339),t.slit)
  g.rounded((s*.415,.989,1.16),(.758,1.383,.368),.097,t.ash)
  g.rounded((s*.415,.989,1.344),(.723,1.363,.129),.071,t.trava)
  g.rod((s*.27,-1.647,.741),(s*.27,-1.19,1.428),.042,t.copper)
 g.rod((-.361,-1.18,1.413),(.361,-1.18,1.413),.04,t.rail)
 g.rounded((0,-.433,1.088),(.75,.742,.236),.116,t.slit)
 g.rounded((0,-.098,1.29),(.72,.144,.614),.07,t.slit)
 g.finish()
 return co
def find(t):
 # Seen from NW. The consular vessel stands upright and the T-6 parks
 # with its wing lying across the deck. No deployed hyperdrive ring.
 consular=opt('embassy')
 P=pavement(t)
 cart=wagon(t)
 for i in range(4):
  a=i*tau/4
  p=rot(a)@V((268.,-258.,STOP))
  instance(P,'Receiving circle %s'%(i+1),p,t.fittings,r=a+.074)
  if i==3:continue
  if opt('floodlamps'):guide(t,p,a,i)
  if i==1:
   jobs=[(FIGHTER,-4.02,.61,.829),(FIGHTER,3.548,-2.277,1.135)]
  elif (i==2)==consular:jobs=[(ETA,0.,0.,.563 if i==2 else 2.472)]
  else:jobs=[(T6,0.,0.,.648 if i==2 else 2.31)]
  for code,x,y,r in jobs:
   z={T6:.224,FIGHTER:.537,ETA:0.}[code]
   craft=ready(code,t.air)
   q=p+rot(a)@V((x,y,z))
   inst=instance(craft,'Aerie / '+code,q,t.fittings,r=a+r)
   inst['Loaded height']=STOP
  for j,(x,y,r) in enumerate([(17.382,3.58,-1.33),(-6.966,-18.72,2.344)]):
   if i==1 and j==1:continue
   instance(cart,'Aircraft tug %d'%j,p+rot(a)@V((x,y,0.)),t.fittings,r=a+r)
  g=Batch('Power cells and leadposts',t.fittings,bv=.031)
  for j in range(4):
   with g.xf((16.662+(j%2)*1.086,-.38-(j//2)*1.536,0.),.116):
    g.rounded((0,0,.413),(.962,1.36,.811),.099,t.copper)
    g.rounded((0,0,.774),(.947,1.336,.127),.086,t.rail)
    for y in [-.397,.397]:g.block((0,y,.424),(.978,.121,.844),t.bronze)
  for j in range(3):
   x=-10.-.682*j
   y=-15.711+j*.461
   g.cyl((x,y,.52),.321,1.046,t.trava,16)
   g.cyl((x,y,1.07),.232,.168,t.bronze,16)
   g.cyl((x,y,.847),.336,.189,t.copper,16)
   g.cyl((x,y,1.18),.11,.102,t.panes,16)
  g.finish(p,a)

def guide(t,p,a,i):
 from lib.masonry import panel
 g=Batch('Dock arms / sodium sweeps',t.fittings,bv=.034)
 for j,phi in enumerate((-1.31,1.164)):
  b=V((24.266*cos(phi),24.266*sin(phi),0.))
  # Tilt the optical heads back from the boundary of the 20 m clear zone.
  with g.xf(b,phi):
   for z,r,h,m in [(.231,1.038,.461,t.copper),(.478,.801,.171,t.ash),(.639,.646,.234,t.bronze),(1.462,.545,1.45,t.ash),(2.173,.564,.089,t.lime),(3.46,.295,2.72,t.copper),(4.767,.338,.274,t.bronze)]:
    g.cyl((0.,0.,z),r,h,m,16)
   for n in range(6):
    g.cyl((0,0,2.78+n*.131),.33,.063,t.slit,12)
   for s in (-1,1):
    g.rod((0.,s*.128,4.879),(.09,s*1.028,5.524),.114,t.ash)
    g.rod((.07,s*.125,.7),(.063,s*.776,.22),.097,t.bronze)
   with g.xf((0.,0.,5.664),(0.,-.147,0.)):
    g.rounded((.0,0.,0.),(.474,2.364,1.114),.113,t.copper,'YZ')
    g.block((-.237,0.,.566),(.856,2.461,.068),t.rail)
    for k in range(3):
     g.rounded((-.242,(k-1)*.76,0.),(.074,.721,.997),.067,t.slit,'YZ')
     for z in (-.18,.18):
      g.rounded((-.287,(k-1)*.76,z),(.058,.592,.269),.081,t.nite if j==0 else t.panes,'YZ')
   g.cyl((.181,0.,6.39),.106,.348,t.slit,12)
   g.cyl((.181,0.,6.592),.083,.16,t.ruby,12)
  if i==2 and t.detail:
   pos=p+rot(a)@(b+V((-.43*cos(phi),-.43*sin(phi),5.528)))
   o=panel(t.fittings,'High dock • work lamp',pos,p+V((1.,1.5,3.46)),2.16,1.03,(1410.,891.)[j],('#c2deff','#ffd39a')[j],57,spec=.59)
   o.visible_glossy=False
 g.finish(p,a)


