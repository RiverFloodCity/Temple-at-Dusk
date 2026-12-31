"""Surface-following clumps. Each family of guide hairs parts at different
elevations. The smaller strokes bunch together at the brush tips."""
from cast.groom import *
def sweep(c,amount=1.):
 a=c.a;R=c.R
 # Stacks above the left temple, over rather than across the brow
 k=20 if not c.small else 15
 groups=112 if not c.small else 77
 hairs=121 if not c.small else 56
 w=np.linspace(0.,1.,k)[None,:]
 def line(side):
  def seed(fuzz,low=0.,high=1.):return np.repeat(R.uniform(low,high,(groups,1)),hairs,axis=0)+R.normal(0,fuzz,(groups*hairs,1))
  def bend(f):return np.stack((np.sin(f),np.cos(f)),-1)
  offset=seed(.027,0,1)
  sweep=seed(.013,.16,.95)
  q0=seed(.014)
  t=lerp(.53,1.24,offset) if side==1 else lerp(-1.04,.49,offset)
  Q0=c.boundary(t)*(.628+.309*q0)+.019*np.cos(15*t)
  gust=R.random(t.shape)**16
  height=seed(.023,.159,1.)
  phase=seed(.16,-pi,pi)
  tilt=np.sin(w*pi)
  turn=(.338+.229*offset+.315*sweep) if side==1 else (-.571-.37*offset-.25*sweep)
  omega=(.28 if side==1 else .08)*tilt
  # The tresses collect into a swept fan. Keep some broken tips along both temples.
  b=polar(t,Q0)
  aim=unit(np.array([.86,.39,.162] if side==1 else [-.493,.729,.527])+R.normal(0,.024,(len(t),1,3)))
  tilt=tilt*(.53+.47*height)
  T=t+turn*(w*.87+.114*tilt)
  end=np.clip((Q0+.05)*(1-w*.495)+omega+.122*sweep*np.sin(w*6.21+.311),.16,1.34)
  d=unit(mixn(polar(T,end),aim,(.68*w+.124*tilt)[...,None]))
  d=unit(mixn(d,b,((1.-np.clip(w*3.1,0,1))**2)[...,None]))
  wisp=R.normal(.0,.0112,(len(t),1))
  d=unit(d+np.cross(d,aim)*((.029*np.cos(6.472*w+phase)+.029*np.cos(11*w+2*phase)+wisp)*np.sin(w*2.54))[...,None])
  volume=(.018 if side==-1 else .0115)*amount
  h=volume*(.78+height*.461)*np.sin(w*2.611)
  h+=.0018*np.sin(13*w+phase)*np.sin(2.83*w)+.0019*np.sin(9*w+phase)*w+.0061*gust*w
  h+=.0015*np.cos(7.81*t-3*w)+.0011*np.cos(11*t+7*w)
  h-=.00157
  pts=c.place(d,a.H*h)
  c.filaments('Reader • parted locks',pts,.929,.897)
 line(-1);line(1)
def learner(a):
 return a.name=='Nalo' and 'folio' in sc().get('Variant','').split('+')
def placket(a,B,rows,s):
 H=a.H
 # The ivory weave closes in small points along one side of the seam.
 g=a.group('Facings • three rows of woven return')
 for j in (0,1,15):
  path=[]
  for i,row in enumerate(rows):
   p=V(row[j])
   p.y+=-.0028 if i<42 else .0027 if i>56 else -.003*cos((i-42)*pi/14)
   p.z+=.0021*sin(pi*(i-42)/14) if 42<=i<=56 else 0
   path.append(p)
  g.rope(path,.0017 if j==1 else .00131,a.strap if j==1 else a.linen,7)
  if j==1:
   for i in range(13,39):
    p,q=path[i],path[i+1]
    g.rope([p.lerp(q,.11),p.lerp(q,.41)+V((.00196*s,-.00185,.0009)),p.lerp(q,.75)],.000669,a.band,5)
 if g.v:
  ob=g.finish()
  attr(ob,'cut','FLOAT_VECTOR','POINT',g.v)
  bind(ob,a.armature,weights=[B.weight(p[2]/H) for p in g.v])
def neck(a,B):
 from cast.costume import surfaceloft,fabric
 H=a.H;N=98
 # The two ends of a tightly pleated strip cross at the left throat.
 plain=fabric('795945','linen');edge=fabric('ead1ac','linen')
 m=fabric('a08168','silk')
 rows=[]
 for i in range(17):
  v=i/16.
  row=[]
  for j in range(N+1):
   u=j/N;t=lerp(-.23,tau+.125,u)
   h=sin(t+.467);w=.98+.03*sin(t*3+.15)
   raised=.0071*h-.0062*cos(t)
   z=B.top+lerp(-.027,.014,v)+raised
   fold=.00155*cos(v*8.94+t*2.541)+.00144*sin(8*t+v)
   r=lerp(.051,.043,v)+fold+.003*step(u,.87,1.)+.0011*sin(t*4.1)
   row.append(H*V((r*sin(t),B.cy-r*cos(t),z)))
  rows.append(row)
 surfaceloft(a,'Collar • leaf fold',rows,[m,edge,plain],bone='Chest',thick=.0034,sections=lambda i,j:2 if i in (3,13) or j==98 else (1 if i>9 or j==97 else 0))

