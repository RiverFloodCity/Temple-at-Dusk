"""Rest poses and layered cloth cut to the supported silhouette."""
from cast.motion import *
from cast.costume import surfaceloft,fabric
from lib.finish import *
from lib.ornament import *
def pressed(a,n,rows,mats,select=None,wrap=True,rev=True,thick=.003,subd=1,pelvis=None):
 # All coordinates are in local metres of the seated subject. Pull through the inverse base pose.
 delta=V(pelvis if pelvis is not None else a.rest_offset)
 return surfaceloft(a,n,[[V(p)-delta for p in row] for row in rows],mats,bone='Base',wrap=wrap,subd=subd,thick=thick,rev=rev,sections=select)
def embroidery(a,name,rows,j,mat,diam=.0012,loop=True):
 g=a.group(name)
 g.rope([p-a.rest_offset for p in rows[j]],diam,mat,6,loop=loop)
 v=g.finish();attr(v,'cut','FLOAT_VECTOR','POINT',g.v);a.bind(v,'Base')
def exp2(x):return math.exp(-x*x)
def cushion(co,name,p,cloth,seam,occupied=True,rz=0.,r=.723):
 n=127
 profile=[(.01,.003),(.54,.003),(.825,.003),(.906,.005),(.947,.012),(.969,.021),(.981,.036),(.99,.049),(.998,.061),(1.,.074),(.998,.081),(.982,.083),(.979,.096),(.993,.101),(.999,.109),(.997,.134),(.984,.15),(.968,.166),(.935,.181),(.884,.193),(.816,.202),(.762,.21),(.711,.215),(.647,.219),(.603,.221),(.563,.223),(.523,.224),(.456,.227),(.38,.226),(.32,.225),(.28,.224),(.221,.225),(.15,.224),(.1,.223),(.05,.223),(.01,.222)]
 g=Batch(name+' • wadding',co)
 rows=[]
 for i,(s,h) in enumerate(profile):
  row=[]
  for k in range(n):
   t=tau*k/n
   a=t+.068*sin(s*3.14159+t*3)+.032*sin(6*t-.17*s)+.009*sin(9*s+t*2)
   f=step(h,0,.12)
   z=h
   x=s*r*sin(t);y=-s*r*.958*cos(t)
   if occupied:
    # Under the hips, knees and outer ankle the filling is visibly compressed.
    c=exp2(x/.327)*exp2((y-.143)/.264)*.079
    c+=exp2(x/.484)*exp2((y+.199)/.18)*.061
    c+=exp2((abs(x)-.352)/.121)*exp2((y+.106)/.184)*.056
    z-=c*step(h,0,.211)
   pin=.0023*sin(a*21+.37)+.0037*sin(a*31+4*s)+.0017*sin(a*48+12*s)+.0014*sin(t*52-s*13)
   d=.886*pin+.0067*sin(3*t+.67)+.0036*sin(8*t-.471)
   x+=d*sin(t)*s
   y-=d*cos(t)*s
   z+=.002*step(s,.46,.814)*sin(17*a)+pin*sin(pi*.87*s)*f
   row.append((x,y,z))
  rows.append(row)
 g.rows(rows,[cloth if j not in (9,10,11,12,13,18) else seam for j in range(len(rows)-1)],sm=True,cap=True)
 for j in (10,13,18,19):g.rope(rows[j],.0026 if j==10 else .00156,seam,7,loop=True)
 for i in range(n):
  p0=V(rows[15][i])
  p1=V(rows[15][(i+1)%n])
  m=p0.lerp(p1,.47)
  for k in range(2):
   pt1=p0.lerp(p1,k*.5);pt2=pt1.lerp(p1,.36+.29*k)
   pt3=pt1.lerp(pt2,.4)
   pt3+=V((pt3.x,pt3.y,0)).normalized()*.0021
   g.rope((pt1,pt3,pt2),.00077,seam,4)
 o=g.finish(p,rz);attr(o,'cut','FLOAT_VECTOR','POINT',g.v)
 return o
def robe_lotus(a):
 # Radius along the knees, front and rear reach in plan, crown of the draped cloth.
 H=a.H;z0=a.bodice.mid*H+a.rest_offset.z
 if 'pooling' in sc().get('Variant','').split('+'):
  from cast.lotus import spread
  return spread(a,z0,pressed,embroidery)
 specs=[(.168,.162,.096,z0+.011),(.195,.185,.11,z0-.017),(.214,.205,.127,.412),(.286,.288,.15,.396),(.398,.412,.174,.382),(.474,.488,.176,.363),(.513,.53,.196,.345),(.553,.574,.206,.293),(.559,.594,.228,.231),(.588,.625,.247,.19),(.587,.633,.247,.179),(.584,.644,.26,.164),(.592,.663,.263,.161)]
 seatY=-.163
 def sample(t,u,layer):
  attr=list(zip(*specs))
  x0,d1,d2,z=[float(np.interp(u*(len(specs)-1),range(len(a0)),a0)) for a0 in attr]
  front=sat(.43+.68*cos(t));back=(1-front)
  Y0=.5*(d2-d1)
  t1=t+.074*sin(2*t+.71*u)+.042*cos(3.*t+u*3)+.023*sin(7*t-6*u)
  f=step(u,.02,.324)
  bias=.5+.5*sin(t*4+u*3)
  ridge=sin(t1*17+u*1.72)+.616*cos(t1*27-5*u)+.123*cos(36*t1+u*2)
  furrow=.76*sin(26*u+4.*cos(t1*3)+t1*18)+.41*sin(73*u+.48*cos(t1*10)+1.3*t)
  ripple=(.0107+.0069*bias)*ridge+.0061*furrow+.0035*sin(79*u+1.72*t1)
  lapse=exp2((abs(t-pi)-1.717)/.522)
  r=(ripple+layer*.0084)*f
  x=x0*sin(t)+sin(t)*r
  y=Y0-.5*(d1+d2)*cos(t)-cos(t)*r
  z+=f*step(u,.87,.67)*(.026*lapse+.014*exp2((u-.43)/.213)*cos(t*2.8)-.023*exp2(x/.107)*front)
  z+=(-.013*back-.008*sin(2*t+.116)+ripple*.849+layer*.01)*f
  z+=.009*step(u,.61,1.)*sin(13*t+3*u)
  bot=step(u,.789,1.)
  if bot:
   landing=.193+.017*exp2((y+.627)/.148)-.016*back-.012*exp2((abs(x)-.486)/.09)
   z=lerp(z,landing+layer*.008+max(0,ripple*.67),bot)
  # The hem gathers around the far ankle and pools in the valley between the knees.
  bag=step(u,.087,.473)*step(u,.986,.713)*front
  valley=exp2((x+.029+.087*y)/.203)
  z-=.079*valley*bag
  u0=x*.32+y
  z+=bag*valley*(.0193*sin(47*u0)-.006*sin(119*u0-.746))
  edge=step(u,.67,.894)*.489*step(u,1.,.913)
  z+=step(u,.14,.498)*step(u,.814,.589)*exp2((abs(x)-.423)/.125)*exp2((y+.265)/.138)*.019
  x=x*(1.-.091*exp2((y+.52)/.115)*step(u,.698,.961))
  y+=.066*edge*valley
  return V((x,y,z))
 for layer in range(3):
  start=[0,.616,1.467][layer]
  n=128 if not layer else 118
  rows=[];dim=[1.,.943,.969][layer]
  for j in range(52):
   u=dim*(j/51)
   row=[]
   for k in range(n):
    if not layer:t=k*tau/n
    else:
     edge=start+.178*sin(3.212*u)-.116*u
     t=lerp(edge,tau-edge,k/(n-1))
     t+=.097*sin(.712-3.21*u)*sin(1.513*t)*u
    w=u+.019*sin(3*t+layer)*u
    row.append(sample(t,w,layer))
   rows.append(row)
  def sel(i,j):
   if i in [47,49] or (layer and j in (1,n-3)):return 1
   if i==48 or (layer and j in (2,n-4)):return 2
   return 0
  pressed(a,['Lotus • folded linen','Lotus • first wrap','Lotus • overcoat'][layer],rows,[a.coat if not layer else a.trim if layer==1 else a.mantle,a.mantle,a.band],sel,wrap=not layer)
  embroidery(a,'Stitched lower border',rows,48,a.band,loop=not layer)
 # Two tapered lapels settling across the softer folds.
 for si in (-1,1):
  rows=[]
  for i in range(38):
   u=i/37;row=[]
   for j in range(14):
    t=si*(.342+.142*sin(3.937*u)+(j/13-.5)*.39)
    q=sample(t,.067+.797*u-.023*u*cos(j/13*pi),2)
    q.z+=.004*cos(j*1.24+u*.8);row.append(q)
   rows.append(row)
  pressed(a,'Lotus • front crossing',rows,[a.mantle,a.trim,a.band],lambda i,j:2 if j in (1,12) else 1 if j in (0,2,11) else 0,wrap=False,rev=si==1)
def meditation(a):
 H=a.H
 z0=.32-a.j0('upperleg01.L').z
 a.rest_offset=V((0,0,z0))
 robe_lotus(a)
 wrap(a)
 arms={};legs={}
 for si,S in SIDES:
  arms[S]=dict(at=(.299*si,-.212,.43855-si*.0105),pole=(.739*si,.23,-1.),fingers=(.186*si,-.992,-.241),thumb=(.921*si,.057,.488),curl=(.236,.116,.141,.196,.234),spread=1.4)
  if 'offering' in sc().get('Variant','').split('+'):
   arms[S].update(at=(.299*si,-.212,.42735 if si==1 else .44564),fan=(10.-si,-4.6,-17.63,-23.39),curl=(.301,.097,.142,.163,.197),thumb=(.946*si,.067,.399))
  legs[S]=dict(at=(-.028*si,-.377-si*.076,.264+si*.029),angle=(17,si*58,-86*si),pole=(si*1.,-.282,-.069))
 def still(t,f):
  s=(f-1)/24
  # A slow exhale; wait before the next inspiration.
  e=cue(f,[(1,.767),(26,1.),(94,0.),(104,.03),(144,.782)])
  q=dict(pelvis=a.rest_offset,hip=(0,0,0),chest=(3.086-e*1.216,.68+.08*e,1.05-.141*e),head=(10.36-1.41*e,1.34+.114*e,-4.11+.276*e),arms=arms,legs=legs,gaze=(13,-2),express=dict(blink=1.,squint=.036,lip=.092-.051*e,brow=.036,smile=.084+e*.011,part=.024))
  return q
 a.plan(still,4)
 q=still(0,1);q.pop('express')
 D=a.solve(**q)
 for S in ['L','R']:
  print('LOTUS',S,'knee',tuple(round(k,4) for k in a.anchors['Knee.'+S]),'wrist',tuple(round(k,4) for k in a.anchors[S]),'tip',tuple(round(k,4) for k in D['finger3-3.'+S]@a.j1('finger3-3.'+S)),flush=True)
 return a


def wrap(a):
 if a.name=='Ruen' and 'cowl' in sc().get('Variant','').split('+'):
  from cast.cowl import mantle
  return mantle(a)
 # A single soft, heavy, bias-cut wool scarf. One end is folded back over the left shoulder.
 tailored=a.name=='Ruen' and 'steward' in sc().get('Variant','').split('+')
 rows=[];wts=[]
 b=a.bodice;H=a.H;N=149
 weave=fabric('533c35' if a.name=='Thenn' else '77563c','linen')
 piping=fabric('493529','jacquard')
 band=fabric('c99e5a','braid')
 for u in np.linspace(0,1,42):
  row=[]
  for i in range(N):
   t=i*tau/N
   x=sin(t);y=-cos(t);S='R' if x<0 else 'L'
   f=max(0,-y);rear=max(0,y)
   a1=t+.053*sin(t*3+u)
   a2=u+.042*cos(a1*3)+.028*sin(a1*8)
   fold=.0054*sin(10*a2+3.8*t)+.0026*sin(26*a2+1.82*t)+.00115*sin(54*a2-11*t)
   fold+=.0011*sin(33*a1+u*1.533)*step(u,.18,.671)
   radius=lerp(.043,.196,sin(u*pi*.473))+fold
   front=lerp(.046,(.117 if f else .11)+.026*abs(x),sin(u*pi*.505))+fold
   h=b.top+.018-.018*f-.004*x+.011*abs(x)*step(u,.079,.663)
   drop=.059+.046*(.5+.4*sin(t))+.039*rear+.039*f+.029*f**7+.004*cos(u*5)
   z=h-drop*u**1.65+fold*.734
   if tailored:
    off=f**3.531*(.0189+.0092*step(u,.018,.304))*(1.-.733*step(u,.46,.927))
    z-=off
    z+=.0034*f*sin(3*t+u*.631)
   if a.name=='Thenn':z-=.0125+.019*f-.015*abs(x)*u
   xx=x*radius
   yy=lerp(b.cy,-.021,u)+y*front
   row.append(H*V((xx,yy,z)))
   wts.append(linear_combo('Chest','Arm.'+S,step(u,.636,.987)*step(abs(x),.716,.987)*.34))
  rows.append(row)
 def sel(i,j):
  if i in (34,38,40):return 1
  if i in (36,39):return 2
  return 0
 surfaceloft(a,'Quiet wool',rows,[weave,piping,band],weights=wts,wrap=True,thick=.006,subd=1,rev=True,sections=sel)

