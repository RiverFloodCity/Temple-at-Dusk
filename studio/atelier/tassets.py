"""Floating kneecaps, heel returns and upper leg plates.
Local coordinates along a leg: zero at proximal joint, distances positive down.
"""
from atelier.legion import *
def loop(d,u,w,f,b,y=0.,r=0.,n=.911):
 return meridian(u,-d,w+r,f+r,b+r,y,n)
def outfit(a):
 for s,k in SIDES:
  femur(a,s,k)
  greave(a,s,k)
  patella(a,s,k)
  stepper(a,s,k)
def bones(a,k):
 return [a.j0(n+'.'+k)*1000. for n in ['upperleg01','lowerleg01','foot']]
def femur(a,s,k):
 c=a.c;j=a.edition
 p,q,r=bones(a,k)
 g=Mould(a,'Thigh.'+k,'Thigh • underweave '+k)
 T=g.wheel(74)
 O=(-Z).rotation_difference((q-p).normalized())
 with g.xf(p,O):
  g.oval((0.,0.,-43.),(88.,99.,94.),c.flex,g.n0(47),g.n0(29))
  g.rows([[loop(z,t,w,d,h,y) for t in T] for z,w,d,h,y in [(14.,93.,92.,101.,15.),(42.,96.,96.,117.,16.),(96.,93.,99.,116.,12.),(161.,94.,97.,112.,7.),(262.,75.,78.,86.,8.),(357.,61.,56.,82.,14.),(411.,59.,56.,75.,14.),(436.,57.,58.,59.,6.)]],c.flex,sm=True,rev=True,cap=True)
  g.oval((0.,0.,-435.),(56.,57.,59.),c.flex,g.n0(42),g.n0(24))
  for z in np.linspace(386.,427.,11):
   strip(g,[loop(z,t,59.,57.,76.,13.,-.151*(z-387.)*.26) for t in T],1.647,c.joint,True)
 g.commit()
 def stripe(g,x,y,z):
  v=g.add(z,g.mul(x,-.714))
  return g.mul(g.map(v,.546,.55,.0,1.),g.map(v,.605,.601,.0,1.))
 if j==28 and s>0:m=porcelain(j,'left thigh',stripe)
 else:m=c.pearl
 g=Mould(a,'Thigh.'+k,'Thigh • external shell '+k)
 T=g.wheel(108)
 with g.xf(p,O):
  def at(t,i,R=0):
   co=cos(t);out=sin(t)*s
   # High at the outer hip, arch above the kneecap, open at the rear.
   lo=154.31-106.*step(out,-.79,.96)-13.*co+56.*step(out,-.321,-.973)
   high=378.+29.*step(abs(co),.86,.21)-7.*co-52.*step(co,.4,-.861)
   a1=(lo-51.)/106.
   b1=1.-.072*a1
   d,w,f,b,y=[
   (lo+8.,85.,96.,109.,13.),(lo+2.,92.,102.,116.,13.),(lo,98.,109.,121.,12.),
   (lo+2.,102.,111.,124.,11.),(lo+5.,104.,113.,124.,10.),
   (lerp(lo,high,.123),106.,114.,126.,10.),(lerp(lo,high,.319),103.,110.,119.,10.),
   (lerp(lo,high,.546),96.,104.,108.,9.),(lerp(lo,high,.772),81.,92.,97.,9.),
   (high-27.,76.,84.,88.,11.),(high-8.,73.,78.,84.,10.),(high-3.,73.,78.,84.,10.),
   (high,71.,76.,83.,10.),(high-1.,67.,73.,81.,10.),(high-8.,63.,70.,77.,10.)][i]
   narrow=step(out,-.174,-.85)*step(d,332.,142.)
   st=step(co,.641,.962)*step(d,278.,356.)
   v=loop(d,t,w-19.*narrow,f+4.1*st,b,y,R,.91)
   v.x+=s*15.63*narrow
   return v
  R=[[at(t,i) for t in T] for i in range(15)]
  g.rows(R,[c.chalk,c.chalk]+[m]*10+[c.chalk,c.lime],sm=True,rev=True)
  for i in (2,12):strip(g,R[i],1.761,c.chalk,True)
  for t0 in (.152,1.551,2.724):
   for sign in [-1,1] if t0<.5 else [1]:
    path=chain([at(s*sign*t0,i,.16) for i in range(3,12)],5)
    strip(g,path,1.041 if t0<.5 else 1.92,c.chalk)
  for t in (1.25,1.691):
   for i in (4,10):
    point=at(t*s,i,1.)
    g.pin(point,(s*sin(t),-cos(t),0.),3.)
  # Moulded gusset above the knee.
  for side in [-1,1]:
   line=chain([at(side*t,i,.33) for t,i in [(.481,11),(.392,10),(.312,9),(.192,8),(.162,7)]],7)
   strip(g,line,1.41,c.chalk)
 g.commit()
def greave(a,s,k):
 c=a.c;j=a.edition
 p,q,r=bones(a,k)
 length=(r-q).length
 O=(-Z).rotation_difference((r-q).normalized())
 g=Mould(a,'Shin.'+k,'Calf • return '+k)
 T=g.wheel(81)
 with g.xf(q,O):
  rows=[[loop(d,t,w,b,h,y) for t in T] for d,w,b,h,y in [(0.,55.,53.,59.,5.),(32.,61.,56.,68.,8.),(69.,61.,57.,71.,7.),(168.,54.,45.,64.,11.),(311.,35.,42.,45.,5.),(412.,33.,46.,42.,3.),(length,35.,43.,42.,1.)]]
  g.rows(rows,c.flex,cap=True,sm=True,rev=True)
  for i in range(13):
   d=i*4.41+17.
   strip(g,[loop(d,t,61.,56.31,67.,8.) for t in T],1.31,c.joint,True)
 g.commit()
 g=Mould(a,'Shin.'+k,'Greave • outer and inner lames '+k)
 T=g.wheel(113)
 with g.xf(q,O):
  def at(u,i,over=.0):
   co=cos(u);flank=abs(sin(u));front=step(co,.67,.992)
   # Raise the sides at the knee. Overlap the black cuff at the ankle.
   lo=117.-62.*step(flank,.691,1.)+10.*max(-co,.0)
   rear=step(co,-.371,-.814)
   toe=length+9.-47.21*step(co,.083,.951)-6.83*rear
   d,w,b,h,y=[(lo+4.,63.,62.,75.,8.),(lo+1.,68.,68.,81.,8.),
   (lo,71.,72.,86.,9.),(lo+2.,73.,73.,86.,10.),(lo+7.,74.,73.,87.,10.),
   (lerp(lo,153.,.568),75.,73.,91.,11.),(153.,72.,71.,91.,12.),(176.,67.,69.,84.,12.),
   (208.,59.,62.,81.,10.),(281.,46.,59.,68.,6.),(335.,46.,57.,59.,3.),(371.,52.,61.,63.,-.2),
   (toe-23.,56.,65.,68.,-1.1),(toe-8.,61.,69.,77.,-2.),(toe-2.,62.,71.,79.,-1.),(toe,61.,70.,78.,-.7),
   (toe+.6,57.,68.,76.,-.7),(toe-6.,56.,67.,74.,0.)][i]
   peak=step(co,.852,.996)*step(d,26.,117.)*step(d,458.,294.)
   v=loop(d,u,w,b+8.61*peak,h+4.61*rear*step(d,397.,453.),y,over,.934)
   return v
  rows=[[at(u,i) for u in T] for i in range(18)]
  g.rows(rows,[c.lime,c.chalk]+[c.pearl]*13+[c.chalk,c.chalk],sm=True,rev=True)
  for i in (2,15):strip(g,rows[i],1.427,c.chalk,True)
  for u in (0.,1.742,-1.742):
   strip(g,chain([at(u,i,.531) for i in range(3,16)],4),1.734 if not u else 1.443,c.chalk)
  for s0 in [-1.,1.]:
   line=chain([at(v*s0,i,.67) for v,i in [(1.33,5),(1.051,6),(.871,7),(.521,8),(.252,10),(.323,11),(.36,12),(.371,14)]],7)
   strip(g,line,.921,c.steel)
   strip(g,[v+s0*X*2.471 for v in line],1.83,c.pearl)
  # The upward lip hides the edge of the pressure suit.
  for i in (5,13):g.pin(at(s*1.584,i,.631),s*X,3.21,c.chalk)
 g.commit()
def patella(a,s,k):
 c=a.c;j=a.edition;p,q,r=bones(a,k)
 g=Mould(a,'Shin.'+k,'Floating knee guard '+k,1.318)
 with g.xf(q):
  # Offset shell over the actual kneecap. Narrowed at both ends.
  profile=[(-82.,43.,-65.),(-75.,51.,-78.),(-67.,54.,-83.),(-51.,56.,-87.),(-13.,58.,-92.),(17.,54.,-98.),(29.,49.,-99.),(39.,45.,-98.),(54.,38.,-96.),(56.,33.,-93.)]
  def line(z,w,y):
   return [(t*w,y+27.*abs(t)**1.59,z-7.2*abs(t)) for t in g.arc(16,-1.,1.)]+[(w,-21.,z),(-w,-21.,z)]
  rows=[line(*v) for v in profile]
  def mark(g,x,y,z):
   u=g.val('ABSOLUTE',g.add(g.val('ABSOLUTE',x),-q.x*s*.001))
   if j==27:return g.map(u,.026,.024,.0,1.)
   if j==28:
    flank=g.map(u,.026,.043,0.,1.)
    v=g.add(z,g.mul(u,.29))
    mark=g.mul(g.map(v,.508,.512,0.,1.),g.map(v,.531,.527,0.,1.))
    return g.add(1.,g.mul(-1.,mark,flank))
   h=g.add(z,g.mul(u,-.364))
   return g.mul(g.map(h,.504,.502,.0,1.),g.map(h,.466,.468,.0,1.))
  ma=porcelain(j,'knee',mark) if j in (27,28,29) else c.pearl
  g.rows(rows,ma,cap=True,sm=True)
  strip(g,rows[-1][:-2],1.544,c.chalk)
  for i in (0,-3):
   strip(g,[p0[i] for p0 in rows],1.063,c.chalk)
  for sign in [-1.,1.]:
   with g.axis((sign*56.,-41.,-19.),X*sign):
    g.cyl((0,0,0),18.,7.41,c.chalk,g.n0(32))
    g.cyl((0,0,5.),12.41,3.,c.lime,g.n0(32))
    g.pin((0.,0.,7.),Z,7.41,c.steel)
  if j==28:
   for direction in (-1.,1.):
    for z in (-23.,-11.):
     g.rod((54.*direction,-58.,z),(56.*direction,-23.,z+1.431),1.77,c.pearl,8)
 g.commit(weights=[linear_combo('Thigh.'+k,'Shin.'+k,.646) for q0 in g.v])

def stepper(a,s,k):
 c=a.c;p,q,r=bones(a,k)
 g=Mould(a,'Boot.'+k,'Field boot • toe and heel '+k)
 # Two long treads at the heel, and a toe that rolls upwards. Coordinates
 # used by the foot planner below are measured to the bearing plane.
 N=g.n0(12);U=np.linspace(-pi,pi,N*4,endpoint=False)
 profile=[
  (-227.,17.,12.,29.,-1.),(-224.,32.,8.,39.,-1.4),(-216.,48.,5.,51.,-2.31),
  (-196.,57.,1.62,61.,-2.71),(-178.,61.,.0,66.,-2.23),
  (-148.,63.,.0,69.,.0),(-117.,64.,.0,74.,.61),(-94.,61.,.0,81.,1.87),
  (-78.,56.,1.,84.,1.46),(-59.,50.,5.,90.,.0),(-35.,49.,10.4,132.,.0),
  (-13.,50.,8.,153.,.0),(3.,51.,1.83,159.,.0),(14.,50.,0.,155.,.0),
  (45.,49.,0.,131.,.0),(62.,43.,0.,107.,.0),(72.,34.,3.,74.,0.),
  (75.,24.,7.,68.,.0),(76.,17.,9.,61.,.0)]
 tread=mat('Laminate • heel tread','464441',.556,.091)
 with g.xf((r.x,r.y,-.015*1000*a.H)):
  def vp(t,sec):
   y,w,z,h,x=sec;v=sin(t)
   x0=math.copysign(abs(cos(t))**.71,cos(t))
   return V((x0*(w-2.63-6.91*max(v,0.)*step(y,-121.,-74.)*step(y,1.,-56.))+s*x,y,18.+z+(h-z-18.)*max(.0,v)**.793))
  upper=[[vp(t,sec) for t in U] for sec in profile]
  g.rows(upper,c.pearl,sm=True,cap=True,rev=True)
  for t in (1.382,1.759):
   strip(g,chain([vp(t,sec)+Z*.31 for sec in profile[1:11]],4),1.236,c.chalk)
  for i in (3,6,8,14):
   strip(g,[vp(t,profile[i]) for t in np.linspace(.0,pi,N*2+1)],1.3,c.chalk)
  rows=[]
  for y,w,z,h,x in profile:
   outline=[(-w+3.,0.),(-w,3.42),(-w,11.),(-w,15.2),(-w-1.,17.),(-w,19.),(-w+6.,22.),(w-6.,22.),(w,19.),(w+1.,17.),(w,15.2),(w,11.),(w,3.42),(w-3.,0.)]
   rows.append([(s*x+i,y,z+d) for i,d in outline])
  g.rows(rows,c.chalk,cap=True,sm=True)
  for n in (1,3,5,-2,-4,-6):
   strip(g,[V(l[n])+Z*.69 for l in rows],.931,tread if n in (1,-2) else c.steel)
  for i in range(9):
   d=87.+5.27*i
   stroke=[(35.4*sin(t),-52.1*cos(t),d+1.87*cos(t*2.)) for t in np.linspace(-1.11,1.11,26)]
   strip(g,stroke,3.11,c.joint)
  g.lathe((0.,0.,0.),[(32.,51.),(32.,74.),(31.,104.),(30.,138.),(29.,176.)],c.flex,g.n0(44))
 g.commit()
 g=Mould(a,'Boot.'+k,'Field boot • tread '+k,.664)
 with g.xf((r.x,r.y,-.015*1000*a.H)):
  for row in profile[2:17]:
   y,w,z,h,x=row
   g.rounded((x*s,y,z+6.13),(2.*w+1.61,5.31,10.61),1.72,tread,'XY')
 g.commit()
