"""Cloth of state. A long half-circle opened over the two forearms and a
separate face-framing cowl. Cross sections of the latter are in millimetres
from the eyes. They return inside the pleat rather than ending at the edge.
"""
from atelier.cutpile import *
from atelier.flow import press
from math import exp
def cope(a,B):
 H=a.H
 n=184 if a.lod<2 else 82
 rows=[];W=[];uv=[]
 vals=np.r_[0.,.0035,.0087,.0166,.0252,np.linspace(.034,.989,87),.995,1.]
 for v in vals:
  row=[];d=[]
  for q in np.linspace(-1.,1.,n+1):
   h=abs(q)
   top=step(v,.707,.977)
   dart=step(v,.733,.926)
   spread=step(v,.991,.904)
   t=q*(1.604-.151*top+.321*step(v,.53,.13))
   u=t+.037*sin(3.14*q-.731*v)+.031*cos(9.61*q-1.07*v)+.028*sin(v*1.18)
   pinch=.012*cos(1.31*q+4*v)+.021*cos(5.9*q+1.34*v)
   p=u+pinch
   above=step(v,.801,.933)
   feed=(1.-v)**1.29
   stripe=(.0031+.0084*spread+.0311*feed)*(
     .513*cos(11.61*p+2.31*v)+.481*sin(17.*p+1.68*v)+.243*cos(26.71*p+3.1*v)+.217*sin(32.73*p+3.9*v)-.291*max(0.,cos(21.416*p))**4)
   stripe+=.00295*sin(43.26*p+v*4.14)*(.31+.69*spread)
   stripe+=.00413*cos(4.2*t+v*51.)*step(v,.905,.986)
   stripe+=.0069*exp(-((h-.974)/.018)**2)
   # Compressed by the slope of the shoulders and then released. The
   # back panels are longer than the side panels.
   xrad=.117+.026*spread+.15*feed+.033*step(v,.45,.021)-.032*step(v,.944,1.)
   yrad=.041+.026*spread+.164*feed
   xrad+=.0161*step(h,.647,.958)*step(v,.456,.139)
   x=(xrad+stripe)*sin(t)
   y=(yrad+stripe)*cos(t)+.022*step(v,.932,.575)+.089*feed
   y+=.045*step(h,.447,.899)*step(v,.994,.878)*step(v,.169,.513)
   y+=.011*sin(t*4.73+v*2.)+.0101*step(v,.356,.099)*step(h,.497,.167)
   # Roll the shoulder of the mantle under the hood; flatter over the
   # point of the sleeve and then back out at thumb level.
   y+=.0067*step(h,.318,.864)*step(v,.89,.711)*step(v,.316,.512)
   z0=.0112*step(h,.4,.966)*step(v,.947,1.)
   y-=.039*step(h,.668,.937)*top
   z=lerp(.0098+.0066*h**2-.0024*cos(7*t+.123)+.0022*sin(21.*u-.517),.844-.0186*h**1.62,v)
   z+=.006*step(h,.678,1.)*sin(4.76*t+3.81*v)*above
   z-=.011*step(v,.84,.96)*cos(t)**2+z0
   row.append(V((x,y,z))*H)
   d.append((q*2.41+.215,z*4.493+.064))
   W.append(B.weight(z) if z>.607 else foldweight(z,.613,pi-t))
  rows.append(row);uv.append(d)
 ob=mount(a,'Cloth of state • street cloak',rows,[a.coat,a.turning,a.border],uv,weights=W,rev=True,thick=.005927,
  sections=lambda i,j:2 if j in (0,n-1) or i==1 else 1 if i==0 or j in (1,n-2) else 0)
 press(a,ob,n+1,2.976)
def veil(a,B):
 e=a.j0('eye.L')
 O=V((0.,0.,e.z))
 # Interpolating the entire silhouette produces a continuous grain
 # from the crown to the two rolled points over the clavicle.
 rail=[
 [(0,-124,113),(37,-124,106),(70,-127,84),(93,-129,47),(108,-132,3),(124,-135,-61),(150,-146,-118),(176,-152,-154),(172,-159,-174),(155,-166,-197),(121,-168,-196),(87,-150,-180),(58,-76,-206)],
 [(0,-50,138),(47,-61,131),(87,-72,108),(114,-83,64),(134,-91,12),(144,-90,-59),(178,-91,-111),(206,-77,-146),(202,-74,-173),(169,-81,-189),(131,-82,-181),(90,-92,-179),(61,-51,-202)],
 [(0,17,135),(53,8,123),(92,2,99),(119,-2,66),(141,-4,9),(153,-6,-64),(181,-8,-110),(199,-7,-141),(193,-6,-157),(163,-1,-162),(117,3,-156),(86,3,-164),(53,0,-181)],
 [(0,92,68),(44,78,66),(81,68,53),(112,60,25),(135,57,-27),(157,59,-85),(187,62,-121),(193,57,-141),(181,45,-155),(155,42,-161),(114,51,-160),(84,47,-145),(52,29,-141)],
 [(0,149,-85),(38,139,-76),(67,122,-72),(94,109,-76),(119,106,-98),(136,108,-130),(151,113,-159),(152,103,-176),(141,94,-191),(120,91,-194),(96,84,-183),(68,73,-161),(46,51,-154)],
 [(0,164,-269),(34,161,-266),(63,148,-254),(84,135,-236),(101,126,-219),(111,121,-205),(122,116,-197),(127,106,-201),(115,96,-207),(86,81,-196),(61,66,-174),(37,53,-152),(19,41,-145)]]
 n=7 if a.lod==0 else 5
 sections=[spline(r,n) for r in rail]
 intervals=16 if a.lod<2 else 9
 grain=[spline(t,intervals) for t in zip(*sections)]
 m=len(grain)-1
 rows=[];W=[]
 length=(len(rail)-1)*intervals
 vals=np.r_[.0,.0027,.0062,.0116,.0168,.022,.0287,.036,np.arange(4,length+1)/length]
 anchor='tuck' in sc().get('Variant','').split('+')
 for v in vals:
  row=[]
  for j in range(-m,m+1):
   q=j/m;h=abs(q);s=1 if j>=0 else -1
   g=grain[abs(j)]
   ix=min(int(v*length),length-1)
   x,y,z=g[ix].lerp(g[ix+1],v*length-ix)
   # An irregular shallow bias fold on the facing, the larger
   # shoulder pleats begin at the side of the forehead.
   seam=(4.2*cos(v*39-1.36)+1.94*sin(72*v+2.96))*step(v,.171,0.)
   w=step(h,.148,.423)*step(h,.866,.526)
   bell=step(h,.215,.562)
   tuck=(7.13*cos(24.17*v+q*4.3)+4.67*sin(48.14*v+q*3.61)+5.44*sin(10.52*v-7.14*q+.34))
   eddy=3.42*sin(14*q-5.71*v)*(.48+bell)+1.7*cos(21*q+7.38*v)
   edge=2.1*step(v,.018,0.)+2.54*exp(-((v-.034)/.014)**2)
   x=s*(x+(seam+edge+eddy)*(w+.529*step(h,.066,.193))+tuck*w)
   z+=((seam+edge)*step(h,.32,0.)+eddy*.532)+tuck*bell*step(h,.466,.748)*.817
   y+=step(v,.57,.88)*(4.52*sin(18*q+1.377)+1.21*sin(47*q+3.14*v))+2.566*sin(9*q+v*5.)
   if anchor:
    # In profile the last centimetre of the rolled facing turns down
    # into the shoulder seam, even with the head raised and turned.
    reach=step(h,.765,.998)*step(v,.629,.159)
    z-=reach*(22.+14.*step(h,.911,1.))
    if 'dart' in sc().get('Variant','').split('+'):
     deep=step(h,.836,.974)*step(v,.373,.018)
     z-=deep*19.
     y+=deep*17.
     x+=s*deep*8.42
    x+=s*reach*3.5
    y+=reach*2.5
   k=min(.987,.832*step(z,-32.,-193.)**1.88*(.671+.329*step(v,.093,.279))+.594*step(v,.603,.961)+.073*bell+.43*step(h,.837,.988))
   if a.edition==21:
    # A broad, biased monk's hood with a folded peak and deep return.
    lip=step(v,.591,.019)
    spine=math.exp(-abs(q)*14.5)*step(v,.81,.229)
    roll=8.1*sin(37*v+3.8*q+.57)*step(h,.036,.258)*step(h,.798,.576)
    z+=31.77*spine+8.4*step(h,.518,.187)-11.*bell+4.*sin(19*q)*lip
    x=.973*x+s*(roll+4.19*sin(23*v+3.33*q)*step(h,.048,.39))
    y+=-43.*lip*(1.-.309*bell)-13.*spine-23.*step(h,.489,.291)*step(v,.12,0.)+12.*bell
    z-=step(h,.316,.787)*step(v,.412,.0)*33.
    y-=19.*step(v,.19,.0)*step(h,.27,.0)
    y+=28.*step(h,.412,.703)*step(v,.233,.019)
    z-=17.*step(h,.489,.512)*step(h,.941,.804)
   row.append(O+V((x,y,z))*.001)
   W.append(linear_combo('Head','Chest',k))
  rows.append(row)
 if a.edition==35 and 'filaree' in sc().get('Variant','').split('+'):
  from atelier.filaree import facing
  return facing(rows,a,W)
 mount(a,'Cloth of state • lined hood',rows,[a.coat,a.turning,a.border],weights=W,thick=.004648,
  sections=lambda i,j:2 if i==1 else 1 if i in (0,2,6) else 0)

