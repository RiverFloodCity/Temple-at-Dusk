"""The long cloths of the north nave. The weave, selvedge, split fly and couched embroidery
are cut in flat coordinates and hung on the same pleated surface."""
from lib.masonry import *
from cast.costume import fabric
from lib.statuary import bust
def standard(h,i):
 co=collection('Woven • the three scales '+str(i),False)
 g=Batch('Braid and cast rod',co);d=Batch('Embroidered wing',co)
 tone=fabric(['1f3945','324757','273845'][i],'jacquard')
 band=fabric('bb985b','braid');inner=fabric('654438','braid')
 face=fabric('afa28b','silk')
 # Fabric starts 2.04m back from the carrier.
 L=[10.514,11.694,9.697][i];w=1.476;phase=1.46*i
 def uv(x,t,off=0):
  r=.714+.286*step(t,0,.8)
  X=(.973+.027*t)*x+.046*t*sin(phase+3*t+.8*x)
  y=.112*sin(5.32*x+.23*phase+.447*t)*r+.044*cos(9.7*x-.83*t)+.011*sin(18*x+3.14*t)
  y+=t*t*(.3*sin(phase+1.169*x)+.171*cos(11*t+.3*x))
  z=-.183-L*t+(1.214*abs(x/w)**1.75-.346*abs(x/w)**.34)*t**6-.031*sin(x*9.77)
  return (X,y+off,z)
 rows=[]
 for t in np.linspace(1,0,53):
  rows.append([uv(x,t) for x in np.linspace(-w,w,51)])
 g.rows(rows,tone,wrap=False,sm=True,rev=True)
 for s in [-1,1]:
  for x,r,m in [(1.456,.023,band),(1.408,.01,face),(1.362,.013,inner),(1.299,.022,band),(1.238,.017,band),(.981,.008,band)]:
   d.rope([uv(x*s,t,-.006) for t in np.linspace(.0,1,61)],r,m,6)
  for k in range(13):
   ty=.486+.033*k
   d.rope([uv((1.126+x)*s,ty+dt,-.015) for x,dt in [(-.078,0),(0.,-.012),(.081,0),(0.,.012),(-.078,0)]],.016,band,6)
  # A feather composition. Two long sweeps of gilt thread with an unembroidered centre.
  for j in range(3):
   path=bez((.067,.664-.025*j),(.314+.09*j,.655-.028*j),(.676+.069*j,.561-.035*j),(.652+.106*j,.446-.055*j),26)
   d.rope([uv(s*a,b,-.021) for a,b in path],[.018+.048*sin(pi*k/25) for k in range(26)],face if j==0 else band,7)
 for t,r,m in [(0,.041,inner),(.016,.026,band),(.021,.009,band),(.144,.017,band),(.153,.026,inner),(.166,.018,band),(.921,.013,band),(.952,.033,band),(.962,.01,face),(.986,.01,band),(1,.024,band)]:
  d.rope([uv(x,t,-.016) for x in np.linspace(-w,w,63)],r,m,6)
 d.rope([uv(0,t,-.014) for t in np.linspace(.234,.824,49)],[.019+.024*sin(k*pi/48) for k in range(49)],band,8)
 for r,wd in [(.881,.019),(.799,.028),(.714,.014),(.178,.044)]:
  d.rope([uv(r*sin(k),.334+r*cos(k)/L,-.013) for k in np.linspace(0,tau,91)[:-1]],wd,band,7,loop=True)
 for k in range(12):
  d.rope([uv(r*sin(k*tau/12),.334+r*cos(k*tau/12)/L,-.016) for r in [.205,.369,.631]],[.022,.033,.01],face,7)
 for x in np.linspace(-w,w,38):
  p=V(uv(x,1))
  h0=.248+.094*cos(19*x)+.041*sin(x*7)
  d.rod(p,p-V((0,.031,h0)),.018,band,6,.011)
  d.oval(p-V((0,.031,h0)),(.036,.036,.097),inner,8,5)
 for x in np.linspace(-1.341,1.341,6):
  g.rod(uv(x,.016),(x,0,.062),.053,h.wear,12)
 g.rod((-2.117,0,0),(4.216,0,0),.092,h.patina,20)
 g.rod((-1.353,0,.06),(2.997,0,1.361),.047,h.cast,12)
 for s in [-1,1]:
  for x in [1.647,1.729]:
   g.rod((x*s,0,0),((x+.05)*s,0,0),.131,h.acc,16)
 g.oval((-2.098,0,0),(.217,.143,.143),h.gilt,24,12)
 for k in range(3):
  g.rod((1.907+k*.148,0,0),(2.046+k*.148,0,0),.139,h.gilt if k!=1 else h.wear,20,.143)
 for b0 in (g,d):
  o=b0.finish()
  attr(o,'cut','FLOAT_VECTOR','POINT',b0.v)
  # Three long strands of draught reach the free end before the heavier middle.
  # Evaluate on rest coordinates. The embroidery incl. fringe and the damask
  # deform together. No cloth cache or Python driver is needed at playback.
  basis=o.shape_key_add(name='Suspended')
  xyz=np.array(b0.v,dtype=np.float32)
  u=xyz[:,0]/w;t=np.clip((-xyz[:,2]-.39)/L,0,1.04)
  for j in range(3):
   k=o.shape_key_add(name=['Passing air','Return current','Fringe'][j],from_mix=False)
   r=xyz.copy()
   if j==0:
    r[:,1]+=.131*t**2.1*(.91-.09*u)
    r[:,2]+=.012*t**3.8
    r[:,0]-=.027*t**2.1
   if j==1:
    r[:,1]+=.091*t**1.8*np.sin(4.239*t+u*1.25)
    r[:,2]-=.017*t**2.9*np.cos(4.239*t+u*1.25)
   if j==2:
    r[:,1]+=.053*t**4.8*np.sin(8.721*t-3.189*u)
    r[:,0]+=.016*t**5.3*np.cos(8.721*t-3.189*u)
   k.data.foreach_set('co',r.ravel())
   k.slider_min=-1
   for f in range(-7,sc().frame_end+13,6):
    a=(f-25*i)*tau/(175.-37*j)+.937*j+i*2.116
    key(k,'value',f,.79*sin(a)+.202*sin(a*1.71+.4))
 return co

def shrine(h,co,p,angle,k):
 g=Batch('Sunken memorial • slab '+str(k),co,bv=.009)
 d=Batch('Sunken memorial • masks',co,bv=.0024)
 with g.xf(p,angle),d.xf(p,angle):
  cornice(g,(0,0,0),1.741,1.141,[(0,.396,h.dark),(.17,.38,h.dark),(.248,.361,h.acc),(.288,.358,h.trim),(.423,.225,h.cha),(.523,.149,h.cha),(.628,.128,h.stainstone),(.703,.121,h.acc),(.747,.059,h.umber),(1.891,0,h.rose),(1.969,.041,h.pale),(2.19,.141,h.acc),(2.235,.177,h.gilt),(2.32,.196,h.patina),(2.413,.187,h.umber),(2.496,.279,h.pale),(2.53,.244,h.trim)],.261,6)
  nested(d,0,-.602,1.298,1.128,.746,[(0.,.03,h.cast),(.051,.061,h.gilt),(.074,.045,h.stain),(.094,.01,h.wear)],radius=.091)
  d.rounded((0,-.611,1.298),(.974,.037,.627),.045,h.patina,'XZ')
  inscription(d,(0,-.66,1.371),.74,.161,.037,h.gilt,k+441,7)
  inscription(d,(0,-.66,1.183),.543,.109,.03,h.gilt,k+67,6)
  for x in [-.781,.781]:
   d.rod((x,-.616,.762),(x,-.59,1.93),.042,h.cast,10)
  d.block((0,-.818,2.392),(1.756,.065,.025),h.globe)
 g.finish();d.finish()
 instance(bust(h,k%8),'The ancient ones',(p[0],p[1],p[2]+2.53),co,r=angle,s=2.473)

