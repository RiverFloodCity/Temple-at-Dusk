"""Series of sanctuary portrait busts. A positive chased surface in the round,
with draped mantles, coiled braids and bronze collar plates. Local frame from
the source head, before the taller than life scaling of the maquette."""
from lib.masonry import *
from mathutils.bvhtree import BVHTree
from cast import data

def founder(h,co,idx,p,v,raw,j,scl,center,origin,scale,bronze,lock,flesh,polish):
 cy=origin[1];h0=origin[2];head=j['head____head']
 fs=np.array(data.base()[1])
 z=v[:,2]
 mask=(z>h0+.016)
 ids,back=np.unique(fs[np.all(mask[fs],axis=1)],return_inverse=True)
 face=v[ids].copy()
 # Close the cropped trunk inside a high collar. Preserve the underside of the chin.
 w=np.clip((face[:,2]-(eye_z:=j['eye.L____head'][2])+.099)/.028,0.,1.)
 w=w*w*(3.-2.*w)
 dx=face[:,0];dy=face[:,1]-cy-.012
 d=np.sqrt((dx/.029)**2+(dy/.0304)**2)
 rescale=w+(1.-w)/np.maximum(1.44,d)
 face[:,0]=dx*rescale
 face[:,1]=cy+.012+dy*rescale
 faces=back.reshape(-1,4).tolist()
 mesh('Founders • modelling of the cheek',((face-origin)*scale).tolist(),faces,flesh,co,sm=True,subd=1)
 eyes,ff,_,_,_=data.proxy(raw,'eyes','high-poly')
 mesh('Founders • polished eye',((data.interp(eyes)-center)*scl-origin)*scale,ff,polish,co,sm=True,subd=1)
 g=Batch('School of the founders  /  '+str(idx),co)
 etch=Batch('Chasing  /  '+str(idx),co)
 with g.xf(-V(origin)*scale,s=scale),etch.xf(-V(origin)*scale,s=scale):
  form=BVHTree.FromPolygons(face,faces)
  cover=mantle(g,etch,cy,h0,idx,bronze,lock,polish)
  coif(g,etch,form,cy,idx,j,bronze,lock,polish)
  if 'orators' in sc().get('Variant','').split('+'):
   orders(g,etch,form,cy,h0,idx,j,bronze,lock,polish,cover)
 g.lathe((0,0,0),[(.281,-.015,.203),(.318,0,.227),(.316,.023,.223),(.297,.03,.216),(.285,.042,.189),(.247,.075,.14)],[h.trim,bronze,h.brass,lock,bronze],72)
 g.finish();etch.finish()
 return co


def mantle(g,trim,y,h,k,body,fold,edge):
 phase=[0.,1.13,.611,-1.61,-1.213,.243,.513][k]
 b=.117+.006*(k%4)
 def path(t,s):
  side=sin(t);front=cos(t)
  # The cloth rises behind a shoulder and draws towards the opposite clavicle.
  v=t+phase*.32-s*.574*(1 if k%2 else -1)
  ripple=(.0023*sin(13*v+1.5*s)+.0017*cos(v*7.1-.12)-.00134*cos(v*19.01+s*2.34))*(1.-s*.732)
  r=b*1.016-(b-.043)*s**3.381+ripple
  lift=1.-.252*abs(side)**1.56-.151*front+.114*side*sin(phase)
  x=max(.04,r)*side
  yc=y+.006+.003*s-(.078-.029*s**2.25+ripple)*front
  z=h+.012+s*.107*lift+.0062*side*s+.0015*sin(3*t+phase)*s
  return V((x,yc,z))
 ring=np.arange(112)*tau/112
 us=[0.,.004,.016,.071,.131,.217,.301,.398,.465,.54,.617,.681,.749,.805,.841,.897,.919,.933,.952,.973,1.]
 mats=[body,fold,edge]+[body]*11+[fold,body,edge,fold,body,body]
 g.rows([[path(t,u) for t in ring] for u in us],mats,cap=True,sm=True)
 g.lathe((0,y+.009,h),[(.061,.051,.055),(.058,.074,.059),(.054,.094,.056),(.044,.102,.048),(.043,.104,.047),(.042,.111,.046),(.041,.113,.045),(.039,.114,.044),(.026,.107,.035)],[body,body,body,fold,body,edge,fold,fold],88)
 for j in range(3 if k%2 else 2):
  u=.867-j*.0532
  trim.rope([path(t,u) for t in ring],.00194 if not j else .00078,edge if j==1 else fold,7,True,True)
 # Deeply undercut pleats in front. They meet at one chased fastener.
 side=1 if k in (1,2,6) else -1
 for sign in [-1,1]:
  for i in range(5 if sign==side else 3):
   ctr=[];rad0=[];dist=[]
   for u in np.linspace(0,1,37):
    t=sign*(.91+.172*i)*(1.-u*.73)+side*.188*u
    t+=.117*sign*sin(u*pi)
    s=.76+.04*cos(i)-u*(.452+.071*i)+.107*cos(u*4.426-.7)
    s=.024+max(0.,s-.024)*.972
    # A cast fold is a swelling of the relief with both ends returned into the ground.
    weight=(sin(u*pi)**.67)*min(1.,s*11.)
    p=path(t,s)
    outward=V((.66*sin(t),-cos(t),.415+.43*s)).normalized()
    p-=outward*float(.00377*(1.-weight)**2)
    ctr.append(p);rad0.append((.0053-.00057*i)*(.134+.897*weight))
    dist.append(weight)
   g.rope(ctr,rad0,body if i!=1 else fold,11)
   if i==0:trim.rope([p+V((.00332*sign,-.00302,.00176))*w for p,w in zip(ctr,dist)],[.00034+.00079*w for w in dist],edge,7)
 q=path(side*.695,.571)
 with trim.xf(q,(pi/2,0,side*.36)):
  trim.lathe((0,0,0),[(.0181,-.004),(.0186,.002),(.017,.005),(.0141,.006),(.008,.005),(.006,.007),(.002,.008)],[fold,body,edge,fold,body,edge],18)
  for i in range(7):
   with trim.xf(r=i*tau/7):
    trim.oval((.0,.011,.006),(.0018,.0041,.00147),edge,6,4)
 return path
def coif(g,etch,form,y,k,j,body,fold,gold):
 eye=V(j['eye.L____head']);core=V((.0,y+.0009,.944))
 # Cast radially on the skull. Chiselled locks sit on a solid cap
 # that terminates above the brow and which makes way for the ear.
 ringcount=84
 high=k in (1,6);wave=k in (3,4);large=k in (2,5)
 if k in (2,4) and 'orators' in sc().get('Variant','').split('+'):return
 def hairline(a):
  f=cos(a)
  return 1.164+.381*(1.-f)+.163*max(0.,-f)**2+.179*abs(sin(a))**2+.071*cos(5.*a+k)+.006*sin(19.*a+k)
 def cast(a,u):
  lat=hairline(a)*u+.001
  axis=V((sin(a)*sin(lat),-cos(a)*sin(lat),cos(lat)))
  p,n,i,d=form.ray_cast(core+axis*.143,-axis,.24)
  ideal=V((axis.x*.046,axis.y*.059,axis.z*.056))
  loc=(p-core) if p is not None else ideal
  if loc.length<.031 or loc.length>.074:loc=ideal
  p=core+loc.lerp(ideal,.136)
  return p,axis
 def shell(t,s,inc=0.):
  # From the roots at the temple up to the central coil.
  a=t+(.25 if k%2 else -.222)*sin(pi*s)+(.092 if wave else .034)*sin(5*s+t)
  p,axis=cast(a,1.-s)
  h=(.0056 if wave else .0131 if high else .00796)+.00126*sin(26*t+1.43*s)
  h*=.24+.76*min(1,s*8.5)
  if high:h+=.0033*cos(2*a)*sin(pi*s)
  return p+axis*(h+inc)
 angles=np.arange(ringcount)*tau/ringcount
 g.rows([[shell(t,s) for t in angles] for s in [0.,.026,.061,.116,.192,.262,.334,.405,.478,.538,.601,.662,.724,.789,.856,.915,.949,.985,.999]],[fold,body,fold]+[fold]*15,cap=False,sm=True)
 # Braided roots cast from several plaits rather than flat hair cards.
 for n in range(32 if not wave else 24):
  t=n*tau/(32 if not wave else 24)
  length=.814+.147*sin(t*4.+k)
  if wave:length=.466+.17*sin(3*t)
  pts=[];rads=[]
  for s in np.linspace(0.,1.,18):
   pts.append(shell(t+.061*sin(s*4.813+k),s*length,-.0003))
   rads.append(.000811+(.003131 if wave else .00264)*sin(pi*s)**.621)
  etch.rope(pts,rads,fold if n%4 else body,7)
 if k in (1,2,5,6):
  # Shallow conical bunched rolls; the braid crosses each twist.
  z=.965 if k in (1,6) else .939
  pos=(0.,y+.052,z)
  with g.xf(pos,(-.67 if k==1 else -.291,0,0)):
   g.oval((0,0,0),(.036,.034,.039),fold,24,14)
   for j0 in range(14):
    with g.xf(r=j0*tau/14):
     path=[(.0361*sin(v)*cos(.462*v),.0341*sin(v)*sin(.462*v),.04*cos(v)) for v in np.linspace(.041,pi-.04,17)]
     g.rope(path,.00391,body if j0%4 else fold,8)
   for v in [-.007,-.004,.014]:
    g.hoop((0,0,v),.0383 if v<0 else .0352,.0017,gold if v==-.004 else fold,36,6)
 if high or large:
  for i in range(2):
   pts=[];rr=[]
   for t in np.arange(147)*tau/147.:
    r=.056+.03*cos(2*t)
    # Alternating plaits frame the forehead.
    inc=.0012+.0021*sin(17*t+pi*i)
    pts.append(shell(t,.208+.026*sin(17*t+pi*i+1.571),inc))
    rr.append(.00356+.00044*cos(17*t+pi*i))
   etch.rope(pts,rr,gold if k==5 and i==1 else body if not i else fold,7,True,True)
 if k in (3,6):
  # A regent's low, broken circlet.
  etch.rope([shell(t,.142,.001) for t in angles],.00265,gold,7,True,True)
  for t in np.linspace(-1.76,1.76,17):
   q=shell(t,.141,.003)
   etch.oval(q,(.0027,.0027,.00523+.00256*cos(5*t)),body,7,6)


def orders(g,etch,form,y,h,k,j,metal,fold,gold,cover):
 # Three of the later castings come from different orders.
 x0,y0,z0=j['eye.L____head']
 if k==2:
  # An archivist's sweeping crest and an openwork band.
  center=V((0,y,.949))
  g.oval((0,y+.028,.979),(.049,.061,.045),fold,30,14)
  for i in range(-3,4):
   d=abs(i)/3
   q=bez((i*.0107,y-.039,.975),(i*.0168,y-.01,1.037),(i*.0104,y+.049,1.083),(i*.0074,y+.106,1.062-d*.061),21)
   g.rope(q,[.0011+.0106*(1.-u**2.46) for u in np.linspace(0,1,len(q))],metal if i%2 else fold,12)
   if i==0:etch.rope([p+V((0,-.0053,.00886))*float(1-u*u) for p,u in zip(q,np.linspace(0,1,len(q)))],.001916,gold,6)
  for v in (0.,.0068,.009):
   pts=[(.0507*sin(t),y-.0614*cos(t),.952+.0117*cos(t)+.0032*abs(sin(3*t))+v) for t in np.arange(68)*tau/68.]
   etch.rope(pts,.00285 if v==0 else .00139,gold if v==.0068 else metal,8,True,True)
  for s in (-1,1):
   g.rod((s*.047,y-.005,.957),(s*.0514,y-.0142,.904),.00485,gold,10,.00249)
   g.oval((s*.0514,y-.0142,.904),(.00594,.00594,.014),metal,13,7)
 if k==4:
  # Two oblique planes against a fitted cap. A woman's and a man's
  # inscribed tablet recur on opposite sides of the hall.
  for s in [-1,1]:
   path=bez((s*.026,y-.011,.957),(s*.042,y+.011,.962),(s*.078,y+.032,.967),(s*.061,y+.094,1.01),27)
   g.rope(path,[.0195*(1-u**1.73)+.00066 for u in np.linspace(0,1,len(path))],metal,19)
   for u in [.258,.322]:
    q=int(len(path)*u)
    g.rod(path[q],path[q+1],.0198*(1-u**1.73)+.00123,gold,20)
  etch.rope([(.0474*sin(t),y-.0581*cos(t),.952+.0115*cos(t)) for t in np.arange(64)*tau/64],.0021,gold,8,True,True)
 if k in (2,4,6):
  s=1 if k==4 else -1
  # A shallow V, cast as two sets of three cords from the clasps.
  for side in [-1.,1.]:
   q=cover(side*.715,.562)
   if side!=s:
    with etch.xf(q,(pi/2,0,side*.49)):
     etch.lathe((0,0,0),[(.0101,-.006),(.0119,.003),(.0098,.0061),(.0058,.0079),(.0011,.009)],[fold,metal,gold,fold],12)
     etch.oval((0,0,.009),(.0044,.0044,.0036),gold,10,7)
   for i in range(3):
    pts=[]
    for u in np.linspace(0.,1.,39):
     t=side*(.715-u*.7)
     w=sin(u*pi)**.517
     s0=.562*(1.-u)+.271*u+(.0285*i-.078)*w
     p=cover(t,s0)
     p+=V((.414*sin(t),-cos(t),.19))*(.0048*w-.00044+.00183*(1.-u))
     pts.append(p)
    etch.rope(pts,.001211 if i!=1 else .001544,gold if i!=1 else metal,8)
  # An elongated precious stone plate over the sternum.
  with etch.xf((0,y-.072,h+.042),(pi/2,0,-.031)):
   etch.lathe((0,0,0),[(.021,-.007,.025),(.022,.003,.028),(.019,.006,.026),(.017,.007,.024),(.016,.008,.023)],[fold,metal,gold,fold],8)
   etch.oval((0,0,.007),(.0061,.0151,.0052),gold,16,7)
 if k==3:
  # A low sculpted beard using a raking tool, following the positive profile.
  for i in range(-16,17):
   t=i/16
   x=t*.033
   start=V((x,y-.103,z0-.071+.036*abs(t)**2))
   p,n,tri,d=form.ray_cast(start,V((0,1,0)),.151)
   if p is None:continue
   z=abs(t)
   q=bez(p,p+V((.001*sin(i),-.008,-.017)),(x*.873,y-.049,z0-.103+.011*z),(x*.719,y-.04,z0-.113+.022*z+.0028*cos(i*3.93)),15)
   g.rope(q,[.00026+.003841*max(0,sin(u*pi))**.439 for u in np.linspace(.112,.998,len(q))],fold if i%3 else metal,7)
 if k==6:
  for i in range(-2,3):
   g.rod((i*.0092,y+.047,.965),(i*.019,y+.062,1.027-.01*abs(i)),.005,metal,9,.00146)
   etch.oval((i*.019,y+.062,1.027-.01*abs(i)),.0041,gold,9,6)

