"""A heavy travel wrap, drawn tight and caught in a bronze pin.
Radial coordinate runs from the base of the throat to the turned-under hem.
The coarser rumples are fixed by the clasp. The loose hem lags the turn."""
from cast.rig import *
from cast.costume import fabric,surfaceloft
from cast.regalia import applied

def cloth_lag(a,ob,coordinates):
 # The front part of the hanging cloth follows after the rib cage.
 # A broad movement and a finer wave cross the hem in opposite directions.
 n=len(coordinates)
 H=a.H
 p=np.array(coordinates,'f')/H
 collar=a.bodice.top
 x,y,z=p.T
 clip=lambda v:np.clip(v,0,1)
 reach=clip((collar-z-.022)*8.66)
 near_pin=1.-np.exp(-((x-.105)**2+(y+.111)**2+(z-collar+.049)**2)/.001935)
 spread=clip((.134-x)*5.684)*near_pin
 edge=reach*spread
 sway=np.stack([.0046+z*0.,-.0044+np.cos(18*y+4*x)*.00271,-.00467*np.sin(24*x+2.14)],1)*edge[:,None]
 caress=np.stack([np.cos(29*y)*.00247,-.0039*np.cos(28*x+1.21),.003155*np.sin(14*x+7*y)],1)*edge[:,None]
 ob.shape_key_add(name='Drape')
 offset={120:-120,168:0,96:168}.get(sc().frame_end,0)
 for ix,(arr,name) in enumerate([(sway,'After the shoulder'),(caress,'Take up the cloth')]):
  k=ob.shape_key_add(name=name,from_mix=False)
  k.slider_min=-1.
  k.data.foreach_set('co',np.ascontiguousarray((p+arr)*H,dtype='f').ravel())
  for f in range(-125,271,2):
   lam=step(f,-10,-54)+step(f,176,204)
   amp=.46*lam+.062
   u=f-(0 if ix==0 else 4)
   phase=.159*u+(.932 if ix else 0)
   flick=step(u,106,127)*step(u,147,128)-.67*step(u,123,143)*step(u,168,144)
   turn=step(u,148,164)*step(u,195,177)
   value=amp*sin(phase)+.177*sin(.072*u)+(.32 if ix else -.46)*flick+(.216 if ix else .528)*turn
   key(k,'value',f-offset,max(-1.,min(1.,value)))
def travel_wrap(a):
 from cast.attire import pin_clasp
 H=a.H;B=a.bodice;N=223;J=79
 press='twill' in sc().get('Variant','').split('+')
 dropedge='collarbone' in sc().get('Variant','').split('+')
 tweed=fabric('443332','linen');bark=fabric('513932','jacquard')
 lining=fabric('61443b','silk')
 def welt(d,width,down=.52):
  x=d/width
  return math.exp(-x*x)-down*math.exp(-((x-1.23)/.734)**2)
 def sample(t,v):
  sn=sin(t);cs=cos(t);front=max(0.,cs);rear=max(0.,-cs)
  load=.5-.5*sn
  u=v+.055*sin(t*2+.08)*sin(pi*v)
  # Clasp marks the focus of the two largest folds. A looser flap crosses them.
  j=step(sn,-.99,.58)*front**.37
  far=max(0,-sn)
  q=.758+.097*sin(t+.14)
  c0=lerp(.16+.062*far+.026*sin(5*t+1.78),q,j*.42)
  c1=lerp(.269+.124*far+.032*sin(6*t),q,j*.515)
  c2=lerp(.476-.123*sn+.048*sin(4*t-1.3),q,j*.577)
  c3=.723+.102*sn+.064*sin(4*t+.27)
  width=.78+.24*load+.143*sin(2*t-1.64)
  body=.0073*welt(u-c0,.073*width)+.00821*welt(u-c1,.064*width)
  body+=.00957*welt(u-c2,.071*(.791+.41*load),.64)
  body+=.006133*welt(u-c3,.065+.011*cs,.66)
  body*=.57+.49*front
  # The free end is folded over the right arm. Finer ridges return
  # through the back, where the two margins are caught at the pin.
  crease=.00583*welt(sn+.657+.381*(u-.23),.064)*front
  crease-=.00317*welt(sn+.363+.51*u,.074)*front*step(u,.53,.9)
  crease+=.00364*welt(sn-.541+.184*(1-u),.06)*front
  crease+=.00316*welt(sn-.683-.371*(1-u),.08)*front
  grain=.0016*sin(18*t+u*4.11+.97*sin(7*t))+.00069*sin(28*t+sin(3*t+8.66*u))
  grain+=.00084*cos(55*u-4*t+1.13*sin(9*t))+.00042*sin(82*u+3*t+sin(7*t)*2.01)
  near=math.exp(-((sn-.59)/.164)**2-((v-.773)/.191)**2)*front
  fold=(body+crease+grain)*step(u,0,.136)*(.67+.33*step(u,1.,.8))*(1.-near*.63)
  if press:
   # Press the collar flat and shape the two large ridges around
   # the sternum. Keep the opening of each fold broad, with one cut
   # return at its upper lip.
   a1=.392-.112*sn+.063*math.sin(3*t-.409)+.183*sn*sn
   a2=.679-.041*sn+.012*math.sin(4*t-.564)
   f3=.003725*welt(u-a1,.119,.53)+.004181*welt(u-a2,.101,.564)
   folded=(.53*body+.65*crease+.39*grain)
   base=.00256*sin(18*u+2.1*sn+.711*cos(4*t))+.001431*sin(39.1*u-.331*sin(7*t)+.211*sin(t*3))+.000661*sin(65.1*u+2.01*sin(t*3.))
   fold=.673*base+(.153+.78*step(u,.228,.583))*(.674*folded+f3)*(.97-.65*near)
   fold*=.793+.25*front
  swell=sin(u*pi*.467)
  outer=.159+.014*load+.002*cos(5*t)
  w=lerp(.0388,outer,swell)
  depth=lerp(.043,.114+.006*cs,swell)
  x=(w+fold*.942)*sn
  y=lerp(B.cy,-.017,u)-(depth+fold+.0078*front*swell)*cs
  drop=.067+.044*load**1.46+.079*front**5+.039*rear
  z=B.top+.0016-.012*front+.006*rear-.004*cos(4*t+.23)+.005*abs(sn)-drop*u**1.723
  z-=(.021*sin(2*t-1.071)*front+.0095*sin(4*t+.117)*far)*u**1.759
  if press:
   width=.164+.021*load+.0024*cos(4*t+1.21)
   x=(lerp(.039,width,swell)+fold)*sn
   y=lerp(B.cy,-.019,u)-(lerp(.041,.119+.012*cs,swell)+fold)*cs
   fall=.061+.06*load**1.29+.075*front**5+.037*rear
   z=B.top+.0078-.012*front-.0021*cos(4*t+.062)+.01*sqrt(sn*sn+.008)-fall*u**1.766
   z-=(.0187*sin(2.*t-1.009)*front+.00351*sin(4*t+.151)*far)*u**1.896
   z-=.0098*sn*sn*step(sn,.04,.93)*u**1.72
   z+=fold*.686
  else:z+=fold*(.272+.668*(1-u)**.724)
  if dropedge:
   neck=math.exp(-((sn+.317)/.693)**2)*front
   z-=.01267*neck*(1.-step(u,.21,.726))
   z-=.00373*(1.-step(u,.05,.366))
   y-=.0035*neck*(1.-step(u,.209,.673))
  return H*V((x,y,z))
 def weight0(t,u):
  arc=abs(sin(t));follow=step(arc,.634,.985)*step(u,.46,1.)
  return linear_combo('Chest','Arm.'+('L' if sin(t)>0 else 'R'),follow*.324)
 rows=[];ws=[]
 for j in range(J):
  v=j/(J-1)
  rows.append([sample(tau*i/N,v) for i in range(N)])
  ws.extend([weight0(tau*i/N,v) for i in range(N)])
 def sel(i,j):
  if i in (1,66,70,74):return 1
  if i in (64,65,73,75,76):return 2
  if i in (67,68,69,71,72,77):return 3
  return 0
 cloth=surfaceloft(a,'Linen • weighted stole',rows,[tweed,bark,lining,a.mantle],weights=ws,wrap=True,subd=1,rev=True,thick=.00479,sections=sel)
 cloth_lag(a,cloth,[p for r in rows for p in r])
 def frame(t,u):
  ex=(sample(t+.001,u)-sample(t-.001,u)).normalized()
  ey=(sample(t,u-.001)-sample(t,u+.001)).normalized()
  ez=ex.cross(ey).normalized()
  return ex,ez.cross(ex).normalized(),ez
 # Embossed binding on the bias. Use weighted points on the actual surface.
 g=a.group('Stole • binding');wg=[]
 for k in (65,67,70,74,76):
  points=[]
  for i in range(N*2):
   t=tau*i/(N*2);v=k/(J-1)
   points.append(sample(t,v)+frame(t,v)[2]*.00052)
   wg.extend([weight0(t,v)]*6)
  g.rope(points,.00089 if k in (67,74) else .000537,a.band if k in (67,74) else a.trim,6,loop=True)
 ob=applied(a,g,w=wg)
 cloth_lag(a,ob,g.v)
 # A clasp with a lip that bites into the folded cloth, a stone set in
 # darkened metal, and pins buried in the rim, in the local tangent frame.
 t=.661;u=.76
 normal=frame(t,u);matrix=M(normal).transposed().to_quaternion()
 p=sample(t,u)
 g=a.group('The crossing • plain clasp',.000127)
 pin_clasp(a,g,p+normal[2]*.00146,matrix)
 with g.xf(p,matrix,H):
  g.cyl((0,0,-.00141),.01715,.00642,a.black,54)
  g.hoop((0,0,.00172),.01737,.000802,a.gold,63,7)
  for i in range(28):
   with g.xf(r=i*tau/28):
    g.block((0,.01754,.00126),(.000457,.000792,.00212),a.gold)
 applied(a,g,'Chest')

