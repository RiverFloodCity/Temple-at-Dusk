"""Two supports for a small frame. The inner robe drapes between the
knees, the open mantle takes a different load at either side of them.
The breath is carried by a single rib-cage transform, the wrists
retain the surface of the lap."""
from atelier.cutter import *
from math import exp
def arrange(a,s,S,u):
 hip=V((s*.052,.003,.277))
 if a.form=='lotus':
  m=V((s*.158,.004,.348))
  w=V((s*.153,-.128,.357-.0006*s))
  d=V((-s*.36,-.894,-.176+.071*s)).normalized()
  if 'decrescendo' in sc().get('Variant','').split('+'):
   d=V((-s*(.586+.101*s),-.73,-.093)).normalized()
  thumb=V((s*.929,.011,.372))
  if 'decrescendo' in sc().get('Variant','').split('+'):
   thumb=V((s*.846,.517,.190))
  knee=V((s*.162,-.094,.263))
  ankle=V((s*.054,-.119-s*.041,.249))
  toe=ankle+V((-s*.067,-.012,-.022))
 else:
  m=V((s*.158,-.009,.354))
  w=V((s*.107,-.133,.3653+.0002*s))
  d=V((-s*.719,-.721,-.325+.036*s)).normalized()
  thumb=V((-s*.72,.106,.46))
  knee=V((s*.084,-.144,.271))
  ankle=V((s*.086,-.188,.12))
  toe=ankle+V((s*.029,-.067,-.044))
 a.limb(s,S,u,m,w,d,thumb)
 a.define('Thigh.'+S,hip,knee,'Base')
 a.define('Shin.'+S,knee,ankle,'Thigh.'+S)
 a.define('Boot.'+S,ankle,toe,'Shin.'+S)
def footform(a,fp,s,S):
 p=fp.copy()
 p[:,2]-=.046
 if a.form=='lotus':
  r=euler((-7.,s*58.,s*-83.))
  p[:,0]*=.866
  p[:,2]*=.706
  p[:,2]-=.031*np.clip((p[:,2]-.017)*26.,0.,1.)**1.45
 else:
  r=euler((2.3,s*-.618,s*12.4))
  p[:,0]*=.912
 out=p@np.asarray(r.to_matrix()).T+np.array(a.j0('Boot.'+S))
 if a.form=='chair':
  out[:,2]=.07004+np.logaddexp(0.,(out[:,2]-.0727)*1251.)/1251.
 else:
  out[:,2]=.19314+np.logaddexp(0.,(out[:,2]-.193)*324.)/324.
 return out
def under(a):
 # Split bloomers under the front. Their weight is taken by the
 # leather pad, over a wider area at the hip than at the knee.
 for s,S in SIDES:
  rows=[];W=[]
  arc=[(.124,.242,.036,.026),(.087,.263,.051,.049),(.054,.261,.056,.055),(.006,.269,.058,.054),(-.064,.271,.057,.052),
   (-.112,.27,.056,.046),(-.147,.257,.055,.044),(-.171,.232,.049,.039),(-.18,.207,.042,.042),(-.179,.184,.043,.038),(-.181,.169,.043,.04),(-.181,.154,.04,.038)]
  for j,(y,z,w,d) in enumerate(spline(arc,5)):
   q=j/55.
   row=[]
   for t in np.linspace(-pi,pi,56,endpoint=False):
    r=.00211*sin(t*14+4.*q)+.00214*cos(t*9-6*q)+.00316*cos(q*47+t*2.11)
    shift=pi*.5*step(q,.481,.783)
    x=(.063+.022*q)*s+(w+r)*sin(t)
    y0=y-(d+r)*cos(t)*sin(shift)
    z0=z+(d+r)*cos(t)*cos(shift)
    # Soft, short folds behind the heel.
    z0+=.0027*sin(t*7+3*q)*step(q,.84,.96)
    row.append(V((x,y0,z0)))
    W.append(linear_combo('Thigh.'+S,'Shin.'+S,step(q,.563,.821)))
   rows.append(row)
  surfaceloft(a,'Cloth • breeches '+S,rows,a.robe,weights=W,rev=True,wrap=True,thick=.002)
def lap(a):
 rows=[];seat=a.form=='chair'
 if not seat:
  # From the belt outward. Relief is increased over each kneecap.
  shape=[(.086,.078,.073,.365),(.088,.079,.082,.348),(.097,.091,.084,.334),(.105,.098,.092,.327),(.119,.13,.093,.318),
    (.151,.161,.099,.315),(.171,.191,.102,.311),(.193,.214,.113,.299),(.203,.231,.116,.281),(.214,.241,.119,.266),
    (.221,.247,.121,.245),(.231,.259,.129,.22),(.23,.268,.134,.21),(.237,.276,.138,.207),(.242,.28,.139,.21)]
 else:
  shape=[(.086,.078,.073,.365),(.088,.079,.082,.348),(.097,.091,.084,.334),(.105,.098,.092,.327),(.117,.126,.093,.323),
    (.14,.151,.099,.32),(.147,.176,.103,.308),(.153,.187,.111,.296),(.156,.204,.114,.275),(.153,.216,.112,.246),
    (.161,.244,.107,.235),(.168,.246,.103,.216),(.164,.254,.093,.194),(.166,.25,.086,.18),(.164,.252,.081,.179)]
 for w,front,back,z in spline(shape,5):
  row=[]
  for t in np.linspace(-pi,pi,161 if not a.lod else 101,endpoint=False):
   # Increasing projected depth only on the forward side would leave
   # a sharp crease at the seam. Shift the entire grain instead.
   b=cos(t);s=sin(t)
   k=step(z,.348,.267)
   q=t+.081*cos(3*t+9.6*z-.259)+.093*sin(5*t-13.1*z)
   f=.0041*cos(q*12+z*13.)+.0031*sin(q*21-z*11.21)+.0023*sin(q*32.+z*4.)
   f+=k*(.0045*sin(q*17.-7.41*z)+.0026*cos(66*z+q*7))
   f*=.45+.676*step(z,.347,.291)
   x=(w+f)*s
   y=.002-.5*((front-back)+(front+back)*b)-b*f
   toe=step(z,.274,.139)
   plinth=step(z,.276,.206)
   if seat:
    # Return the trailing hem under the thighs against the bolster.
    y-=.241*step(z,.244,.178)*step(b,.78,-.94)+.0129*step(b,.339,.779)*step(z,.272,.196)
    x*=1.-.212*step(b,.46,-.993)*toe
   drum=exp(-((abs(x)-(.09 if seat else .154))/.046)**2-((y+.111)/.111)**2)
   line=.0158*drum-.0089*exp(-(x/.067)**2)*step(y,-.114,-.182)
   u=step(z,.348,.316)*step(z,.24,.308)
   z0=z+line*u+f*.73*u+.0036*sin(7*t-23*z)*k
   if seat:
    z0+=.057*step(b,.763,-.633)*step(z,.262,.175)
    z0+=.007*sin(7*t+.527)*toe
   else:
    z0+=.0027*sin(t*4+1.18)*plinth+.004*cos(3*q)*plinth+.007*step(z,.24,.201)*step(y,-.082,-.201)
   # Roll the closed top edge under the sash. Leave the slack over
   # the knees so that it can be caught by the side light.
   tuck=step(z,.315,.336)
   x*=1.-.121*tuck
   y*=1.-.136*tuck
   if not seat:
    # Zero compression at the knees, pressed tubular return immediately
    # below the sash. The narrowest gathers lie on the inner turn.
    flange=step(z0,.307,.328)
    rad0=math.hypot(x*1.021,y-.002)
    u=min(1.,.0738/max(.001,rad0))
    x*=1.-flange*(1.-u)
    y=.002+(y-.002)*(1.-flange*(1.-u))
   row.append(V((x,y,z0)))
  rows.append(row)
 surfaceloft(a,'Cloth • folded across the knees',rows,[a.robe,a.fault,a.obi],bone='Base',rev=True,wrap=True,thick=.003,
  sections=lambda i,j:1 if i in (len(rows)-6,len(rows)-2) else 2 if i==len(rows)-4 else 0)
def openfold(a,z,x,y,z0,t,h,r):
 shift=step(z,.361,.186)
 u=step(z,.344,.074)
 plinth=step(z,.266,.041)
 seam=step(h,.695,.975)
 if a.form=='lotus':
  # A long, continuous seam from shoulder to the roll on the cushion.
  # The front edge rolls onto the thigh, then breaks down its side
  # without cutting across the lower, tightly woven robe.
  blend=step(z,.364,.274)
  if blend>0:
   k=step(z,.326,.072)
   l=step(z,.241,.046)
   j=step(z,.148,.021)
   side=step(h,.553,.953)
   alpha=tau*.5-(.691+.353*l-.037*seam)
   angle=alpha*h
   r0=.69*r+.0043*cos(97*z+angle*7)+.0024*sin(4*t-101*z)
   r0=r0*.75+.0087*step(h,.939,.993)+.004*k*step(h,.719,.977)
   rx=.141+.083*k+.042*l+.034*j
   front=.15+.079*k+.061*l+.031*j
   back=.109+.021*k+.039*l+.038*j
   z1=.331-.027*k-.061*l-.041*j
   dt=step(h,.423,.799)*step(z,.29,.121)
   z1+=.0067*cos(11.*t+.91)*dt+.0037*sin(23*t+1.73)*l
   z1+=.0046*sin(6.1*t+19.*z)+.0032*cos(11.31*t-36*z)
   z1+=.022*side*step(z,.25,.132)*k*(1.-j)
   x1=(rx+r0)*sin(angle)
   y1=.003+.5*((back-front)+(front+back)*cos(angle))+r0*cos(angle)
   y1-=.011*side+.017*seam
   x=lerp(x,x1*(1 if t>0 else -1),blend)
   y=lerp(y,y1,blend)
   z0=lerp(z0,z1,blend)
 else:
  # The velvet returns toward the middle of the seat at the
  # hip, then spills forward over the bullnose beneath the knee.
  edge=step(h,.531,.89)
  seam=step(h,.75,.966)
  blend=step(z,.38,.24)
  if blend>0.:
   s=1 if t>0 else -1
   inward=step(z,.346,.148)
   length=step(z,.189,.038)
   neck=step(z,.318,.205)
   t0=abs(t)-h*.269*neck
   t0+=.112*length*h
   pr=.543*r+.0033*cos(97*z+.5*t)+.0021*cos(t*16+14*z)
   pr+=.0067*step(h,.895,.948)*step(h,.975,.94)
   width=.121+.072*step(z,.348,.175)+.014*length
   x1=sin(t0)*(width+pr)+.007*seam
   y1=cos(t0)*(.121+.076*inward+pr)-.057*neck-.013*length
   y1-=.019*edge+.029*seam+.018*step(h,.31,.482)*step(z,.202,.114)
   y1+=.014*step(h,.244,.021)
   z1=.323-.061*inward-.021*length
   z1-=.009*sin(86*z+3.*h)+.008*sin(t*7+9*z)+.011*inward
   z1+=.0049*cos(9*t+5*z)*length+.015*step(h,.4,.779)*step(z,.17,.046)
   z1-=.119*step(h,.513,.846)*length
   x=lerp(x,x1*s,blend)
   y=lerp(y,y1,blend)
   z0=lerp(z0,z1,blend)
 if a.form=='chair':
  chest=step(z0,.283,.326)*step(z0,.421,.367)*step(h,.605,.965)
  y+=.042*chest
  q=step(h,.648,.981)*step(z,.324,.218)*step(z,.113,.168)
  y-=.023*q
  z0+=.017*q-.014*step(h,.736,.891)*step(z0,.32,.226)*step(z0,.151,.219)
 return x,y,z0
def gather(a,pt,inner,t,er):
 # The free portion of the bell spreads over the supporting thigh.
 x,y,z=pt
 if a.form=='chair':
  base=.335-.011*step(abs(x),.138,.19)-.007*step(y,-.096,-.162)
  base+=.0028*cos(11.67*t+13.*er.x)
  z+=.924*step(t,.439,1.126)*max(0.,base-z)
  x-=.013*step(abs(x),.179,.228)*(1 if x>0 else -1)
  return V((x,y,z))
 k=step(y,.014,-.098)
 k*=step(abs(x),.223,.13)
 l=.3194+.009*step(y,-.032,-.102)+.0039*cos(t*15.+1.21)
 if z<l:
  p=k*step(t,.256,1.51)
  f=(l-z)*p
  z+=.87*f
  x+=.38*f*(1 if x>0 else -1)
  y-=.117*f
 clearance=step(abs(x),.209,.163)
 if inner:
  zmin=.3298-.0017*step(y,.001,-.122)
  if z<zmin:z+=.78*(zmin-z)
  return V((x,y,z))
 zmin=.332-.0051*step(y,.007,-.069)+.0022*sin(17*t+er.x*6.31)
 zmin-=.019*step(y,-.113,-.175)
 w=step(t,.261,.453)
 dz=max(0.,zmin-z)
 z+=w*dz*(.96+.026*clearance)
 x+=.437*w*dz*(1 if x>0 else -1)
 return V((x,y,z))
def breathe(a):
 for f in range(0,150,2):
  e=.782*step(f,-4,28)+.564*step(f,100,151)+.512-.994*step(f,28,95)
  ell=step(f,27,87)
  A={'Chest':(-.136+1.68*e,.253-.136*e,-1.38+.39*e),'Head':(2.267+2.834*e,.631+1.121*e,1.61-1.14*ell)}
  for s,S in SIDES:
   A['Gaze.'+S]=(-14.,0.,-s*1.3)
   A['Pinna.'+S]=(.8*e,-s*.77*e,s*1.1*ell)
   for j,u in enumerate(['thumb','index','outer']):
    for k,g in enumerate([-2.241,-6.16,-4.43]):
     A[u+str(k+1)+'.'+S]=qq(V(a.armbasis[S][1]),s*g*((.36,1.06,1.414)[j]+.097*ell))
  F={r+'.'+S:M.Identity(4) for r in ('Arm','Sleeve','Palm') for S in ('R','L')}
  a.cue(f,A,expr={'Lids':1.,'Smile':.118+.053*e,'Brow':.047+.114*e,'Breath':.154-.041*e},world=F)
def cell(co,h,rz):
 from cast.seated import cushion,fabric
 from atelier.reed import Elder
 from lib.masonry import Batch
 c=qq(Z,rz)@V((0,-.071,0))
 g=Batch('Ashwood under the bolster',co,bv=.0031,seg=3)
 g.lathe((0,0,0),[(.389,.0),(.436,.009),(.453,.031),(.452,.063),(.432,.072),(.392,.083),(.361,.111),
  (.353,.138),(.359,.154),(.384,.166),(.435,.179),(.475,.193),(.482,.204),(.476,.213),(.447,.218),(.002,.218)],
  [h.ebony,h.walnut,h.umber,h.brass,h.walnut,h.walnut,h.ebony,h.bronze,h.walnut,h.walnut,h.walnut,h.brass,h.ebony,h.walnut,h.walnut],156)
 for r,z,m in [(.453,.036,h.brass),(.455,.049,h.umber),(.437,.067,h.brass),(.361,.119,h.bronze),(.471,.193,h.trim)]:g.hoop((0,0,z),r,.0026,m,136,8)
 g.finish(c+.023*Z,rad(rz))
 o=cushion(co,'Reed seed • down cushion',c+.239*Z,fabric('574035','jacquard'),fabric('ba8f59','braid'),True,rad(rz))
 o.scale=(.579,.579,.693)
 for vert in o.data.vertices:
  x,y,z=vert.co
  r=hypot(x,y*1.04)
  z0=.1181+.017*step(r,.178,.251)+.0094*step(r,.278,.416)+.024*step(r,.411,.529)
  m=step(z,.102,.15)*step(r,.578,.417)
  dent=step(r,.443,.21)*step(y,.063,-.181)*.0121
  vert.co.z=lerp(z,min(z,z0-dent+.0074*sin(x*39+y*17)*step(r,.326,.541)),m)
 o.data.update()
 a=Elder(collection('40   /   Cypress'),(0,0,.1324),rz,form='lotus')
 breathe(a)
 return a
def listening(h,throne,group,shot,lod=1):
 from lib.thrones import chair
 from lib.masonry import Batch
 from cast.bench import alpha,where,point
 from atelier.reed import Elder
 names=set(throne.objects)
 chair(h,throne,1,where(0),alpha(0),'Ruen',-.126)
 # Keep the cast metal base and narrow the seat. The telescoping
 # post extends, leaving a working foot platform clear of its skirt.
 for ob in throne.objects:
  if ob in names:continue
  me=ob.data
  xyz=np.empty((len(me.vertices),3),'f')
  me.vertices.foreach_get('co',xyz.ravel())
  xyz[:,:2]*=.831
  q=np.clip((xyz[:,2]-.072)/.1,0.,1.)
  xyz[:,2]=xyz[:,2]*.81+.398*q*q*(3.-2.*q)
  me.vertices.foreach_set('co',xyz.ravel())
  me.update()
 g=Batch('Seat 01    /    retractable step',throne,bv=.0029,seg=3)
 for s in (-1,1):
  g.rod((s*.152,-.148,.438),(s*.152,-.352,.574),.0164,h.lintel,21)
  g.rod((s*.152,-.148,.432),(s*.152,-.335,.578),.0081,h.brass,18)
 g.rounded((0,-.294,.579),(.427,.242,.023),.044,h.lacquer)
 g.rounded((0,-.298,.593),(.421,.238,.008),.044,h.brass)
 g.rounded((0,-.303,.601),(.401,.208,.009),.039,h.inset)
 for i in range(11):
  g.block((.029*i-.145,-.324,.6056),(.0097,.132,.0008),h.piping)
 g.finish(where(0),rad(alpha(0)))
 a=Elder(group,point(0,0,-.066,.536),alpha(0),form='chair',lod=lod)
 hear(a,shot)
 return a
def hear(a,shot):
 start={16:0,17:144,18:312,15:-120,14:-120-sc().frame_end}[shot]
 def blink(f,start,n=4.):
  return step(f,start-n,start)*step(f,start+n+1,start+.5)
 def accent(f,mid,w):
  return exp(-((f-mid)/w)**2)
 for f in range(-2,sc().frame_end+5):
  F=f+start
  f0=step(F,5,93)
  t=F/24.
  breath=sin(t*1.59+.37)+.14*sin(t*4.103)
  turn=step(F,196,222)
  look=step(F,191,213)
  lift=step(F,193,204)*step(F,234,207)
  ease=step(F,321,358)
  chest=5.3+6.1*f0-22.1*step(F,193,227)+5.1*ease
  angle=11.4+39.61*f0-103.22*turn+37.4*ease
  target=14.9+58.5*step(F,-2,82)-146.8*look+52.3*step(F,318,341)
  pitch=2.1-4.41*f0+6.59*lift-1.19*ease-.517*breath
  pitch-=.756*accent(F,158,18)-1.3*accent(F,294,21)
  lean=1.15-.51*breath+2.41*lift
  roll=-1.6-1.49*f0+6.07*turn-1.817*ease
  A={'Chest':(lean,.418,chest),'Head':(pitch-lean,roll,angle-chest)}
  for s,S in SIDES:
   A['Gaze.'+S]=(-5.95-pitch-.83*accent(F,158,18)+.427*sin(t*4),0.,min(32.,max(-32.,target-angle))-s*.514)
   bend=(step(F,199,219)-step(F,196,216))*37.
   A['Pinna.'+S]=(-.153*breath+.83*lift,-s*(2.11*lift-.611*breath+.28*cos(t*4.16+s)),s*(1.31*lift+.73*breath)+bend)
   for j,u in enumerate(['thumb','index','outer']):
    w=(.7,1.1,1.47)[j]+.314*accent(F,179,17)-.14*turn
    for k,g in enumerate([-2.73,-5.13,-5.27]):
     A[u+str(k+1)+'.'+S]=qq(V(a.armbasis[S][1]),s*g*w)
  Fm={r+'.'+S:M.Identity(4) for r in ('Arm','Sleeve','Palm') for S in ('R','L')}
  closure=max(blink(F,r,n) for r,n in [(-138,4),(-91,7),(46,4),(201,2.17),(302,5),(391,5)])
  face={'Lids':closure,'Brow':.197+.435*accent(F,163,33)+.191*step(F,221,246),'Smile':.146*accent(F,278,32)+.044,
   'Look up':.517+.226*accent(F,127,31)-.314*lift,'Breath':.138+.049*breath+.143*lift}
  a.cue(f,A,expr=face,world=Fm)
