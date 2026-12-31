"""Wardrobe for the descent to council. Petal-cut overmantle and an arched clasp.
Measurements use the individually fitted collar and each actor's standing height."""
from cast.attire import *
from lib.finish import mat
def lantern_silk(a):
 H=a.H;B=a.bodice
 collar=fabric('244544','jacquard');lining=fabric('714229','silk')
 edge=fabric('c89447','braid');tape=fabric('352127','silk')
 N=152 if a.lod<2 else 76
 def cut(t,v,e=0):
  c=cos(t);s=sin(t)
  front=max(c,0.);back=max(-c,0.)
  # A stepped radial cut narrows over the upper arm. Small scallops inside each lobe.
  lobes=.68*cos(4*t)+.24*cos(8*t)+.062*cos(16*t)-.083*cos(12*t)
  slack=.0021*sin(25*t+.93*v)+.0012*sin(13*t-3.1*v)+.00088*sin(36*v+sin(10*t)*3.7)
  lip=(.011*lobes+slack)*v**2.16
  rx=.041+.119*sin(v*pi*.482)+lip*.72
  depth=.044+(.073+.010*c)*v**.843+lip*.32
  drop=.036+.009*abs(s)+.052*front**3+.039*back**1.6+.014*front**15-.007*sin(t)
  z=B.top+.01-.009*c-drop*v**1.62-lip+.0012*sin(3*t+29*v)
  return V((rx*s,lerp(B.cy,-.018,v)-depth*c,z))*H+V((s*.49,-c*.65,.81))*e
 def weight(t,v):
  side='L' if sin(t)>0 else 'R'
  return linear_combo('Chest','Arm.'+side,.341*step(abs(sin(t)),.66,.996)*step(v,.51,1.))
 rows=[];weights=[]
 levels=[0.,.013,.047,.058,.086,.111,.145,.251,.305,.391,.45,.518,.6,.654,.724,.767,.81,.828,.851,.873,.885,.912,.924,.937,.963,.974,.995,1.]
 for v in levels:
  row=[]
  for k in range(N):
   t=k*tau/N;row.append(cut(t,v));weights.append(weight(t,v))
  rows.append(row)
 def split(i,j):
  if i in (0,3,5,17,19,21,25):return 1
  if i in (1,2,4,18,20,26):return 3
  if i in (16,22,23,24):return 2
  return 0
 surfaceloft(a,'Reed green • petals',rows,[collar,edge,lining,tape],weights=weights,wrap=True,thick=.0043,sections=split,rev=True)
 g=a.group('Clouds • quatrefoils');wg=[]
 def cord(path,r,ma,loop=False):
  g.rope([cut(t,v,.0034) for t,v in path],r,ma,6,loop=loop)
  wg.extend([weight(t,v) for t,v in path for _ in range(6)])
 for j in range(16):
  t=j*tau/16
  for d in (-1,1):
   cord([(t+d*w,u) for w,u in [(.146,.33),(.095,.41),(.08,.488),(.105,.564),(.073,.603),(.039,.6),(.031,.564),(.058,.548)]],.00128,edge)
   cord([(t+d*w,u) for w,u in [(0,.215),(.054,.317),(.083,.368),(.128,.401),(.168,.513),(.157,.577),(.074,.689),(0,.79)]],.00157,edge)
  cord([(t+.037*sin(a0),.511+.128*cos(a0)) for a0 in np.linspace(0,tau,15)[:-1]],.00121,lining,True)
  cord([(t,.451),(t,.588)],.0026,a.gold)
 applied(a,g,w=wg)
 # A long irregular arch of small, individually set amber cabochons.
 g=a.group('December amber')
 amber=mat('Burnt amber','#b14619',.171,.26)
 origin=cut(.07,.77,.0071)
 with g.xf(origin,(.908,-.055,.067),H):
  g.rod((-.024,0,0),(.026,0,0),.0024,a.gold,13)
  for k in range(-4,5):
   x=.0051*k
   z=.0031+.0052*cos(x*61.737)
   g.oval((x,0,z),(.0037,.0059-.00047*abs(k),.0033),a.gold,12,7)
   g.oval((x,0,z+.0021),(.00241,.0042-.00031*abs(k),.0029),amber,14,7)
  for s in (-1,1):
   g.hoop((s*.026,0,0),.0049,.00123,a.gold,14,7)
  g.oval((0,-.011,.0041),(.0034,.0058,.0027),a.gold,12,8)
 applied(a,g,'Chest')
def duty(a):
 B=a.bodice;H=a.H
 g=a.group('Order of the eastern hand')
 # The older robe keeps the stamped fastening, with three short loose chains.
 for k in range(3):
  path=[]
  for t in np.linspace(-1,1,25):
   z=B.top-.095-.0091*k+.03*t*t+.007*t
   p=B.front(t*.046,z,.017+.0039*(1-t*t))
   p.y-=.011*(1-t*t)
   path.append(p)
  g.rope(path,.00198,a.gold if k==1 else a.trim,7)
 for si in [-1,1]:
  p=B.front(.046*si,B.top-.074+.007*si,.017)
  with g.xf(p,(1.19,0,.2*si),H):
   g.rounded((0,0,0),(.0127,.031,.004),.004,a.gold)
   g.rounded((0,0,.0021),(.0106,.029,.004),.004,a.black)
   for k in [-1,0,1]:g.oval((0,.0082*k,.0046),(.0034,.0032,.00187),a.gold,13,6)
 applied(a,g,'Chest')
def formal_visit(a):
 if a.edition in (2,9):return
 if a.name=='Suvi':lantern_silk(a)
 elif a.name=='Oren':duty(a)

