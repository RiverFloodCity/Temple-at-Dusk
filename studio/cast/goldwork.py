"""Laid gold: a cord in a double border, held to the curved silk with crossed stitches.
Subdivide both the pattern table and the joint weights in the warp and weft."""
from cast.rig import *
from lib.finish import mat
from cast.regalia import applied
def constellations(a,rows,weights,ts):
 r=np.asarray(rows,dtype=float)
 m,n=r.shape[:2]
 # Tensor-product cubic B-spline. The parameter t in the old table was the
 # actual angle; here use column number, wrap only that dimension at the selvedge.
 def centre(x,y):
  def basis(v):
   u=np.floor(v).astype(int)
   q=v-u
   k=np.stack([(1-q)**3,4-6*q**2+3*q**3,1+3*q+3*q**2-3*q**3,q**3],axis=-1)/6.
   return u[...,None]+np.arange(-1,3),k
  i,b=basis(x);j,d=basis(y)
  return np.einsum('...i,...j,...ijc->...c',b,d,r[j[...,None,:],(i%n)[...,None]])
 def gild(t,v,h):
  t,v,h=np.broadcast_arrays(t,v,h)
  x=t*n/tau;y=np.clip(np.interp(v,ts,np.arange(m)),1.031,m-2.031)
  A=centre(x,y)
  B=centre(x+.018,y)-centre(x-.018,y)
  C=centre(x,y+.018)-centre(x,y-.018)
  norm=np.cross(C,B)
  p=A+norm*(h/np.linalg.norm(norm,axis=-1))[...,None]
  return p
 def point_weight(t,v):
  value=.34*step(abs(sin(t)),.77,1.)*step(v,.57,.98)
  return linear_combo('Chest','Arm.'+('L' if sin(t)>0 else 'R'),value)
 g=a.group('Hand sewn filigree');wg=[]
 ground=mat('Or nué • sienna core','#986538',.613,.126,Sheen_Weight=.247)
 silk=mat('Or nué • candle silk','#e1bc76',.46,.236,Sheen_Weight=.218)
 gold=mat('Or nué • silver gilt','#c19447',.389,.592,Sheen_Weight=.087)
 dull=mat('Or nué • turn','#975b32',.473,.487)
 dark=mat('Or nué • blue return','#42768a',.543,.064,Sheen_Weight=.143)
 def cord(t,v,h,r0,ma,segments=6,loop=False):
  t,v,h=np.broadcast_arrays(t,v,h)
  coords=gild(t,v,h)
  g.rope(coords,r0,ma,segments,loop=loop)
  for th,d in zip(t,v):wg.extend([point_weight(th,d)]*segments)
 # A stem of couched thread and two radial leaves around the small hammered centre.
 # The large feather is flanked by two shorter ones on the same register.
 N=39;d=tau/N
 for j in range(N):
  T=j*d
  major=j%3==0
  x=np.linspace(0.,1.,27)
  lo=.216 if major else .291
  hi=.678 if major else .63
  if j==0:hi=.659
  v=lo+(hi-lo)*x
  ctr=T+d*(.025 if j%3==2 else -.025 if j%3==1 else 0.)*np.sin(x*pi)
  b=.036+.261*np.sin(pi*x)**1.161*(.693+.594*x)
  for s in (-1.,1.):
   t=ctr+s*d*b
   c0=.000994 if major else .000871
   cord(t,v,.000324,c0,ground,6)
   cord(t+.012*d*s,v,.001083,.000621 if major else .000526,gold if major else a.band,5)
   if major:
    cord(t-.053*d*s,v,.000651,.000482,silk,5)
    cord(ctr+s*d*(b-.156)*np.sin(x*pi),v,.000535,.000579,dark)
   # Silk picks over the cord, set at a small angle to avoid a row of dots.
   z=np.linspace(-1.,1.,7)
   for k in ([5,10,15,20,23] if major else [8,16,22]):
    cord(t[k]+d*.073*z,v[k]+.004*z*s,.000401+.00131*np.cos(z*pi*.5),.000311,silk if k%2 else dull,4)
  # The stitch is turned over at the centre, leaving the ground visible.
  vv=lo+(hi-lo)*.599
  num=len(g.v)
  p=gild(np.array([T]),np.array([vv]),np.array([.00062]))[0]
  g.oval(p,.00275 if major else .001823,gold if major else a.gold,11,6)
  wg.extend([point_weight(T,vv)]*(len(g.v)-num))
  k=17
  t=T+d*.5+np.linspace(-.083,.044,k)*d
  w=.368+.347*np.linspace(0.,1.,k)**.978
  cord(t,w,.000515,.000617,dull,5)
  w=np.linspace(.406,.708,k)
  cord(t,w,.00091,.000458,a.gold if j%3 else silk,5)
 for v in (.728,.789,.83,.903,.941,.984):
  t=np.arange(n*3)*tau/(n*3)
  cord(t,v,.000662,.00087,gold if v in (.789,.941) else a.band,6,True)
 assert len(wg)==len(g.v),(len(wg),len(g.v))
 ob=applied(a,g,w=wg)
 return ob


def girdle(a,bodice,rows,s):
 # Weighted diagonals sit in the shallow hollows of the stole. Match the
 # cubic weave of the tabard, even in the curved section close to the belt.
 base=np.asarray(rows,dtype=float)
 def pos(x,y):
  x,y=np.broadcast_arrays(x,y)
  def t(v):
   i=np.floor(v).astype(int)
   a0=v-i
   g=np.stack([(1-a0)**3,4.-6*a0**2+3*a0**3,1.+3*a0+3*a0**2-3*a0**3,a0**3],axis=-1)/6.
   return i[...,None]+np.arange(-1,3),g
  ix,a0=t(x);iy,b=t(y)
  return np.einsum('...i,...j,...ijc->...c',a0,b,base[iy[...,None,:],ix[...,None]])
 def point(x,y,add):
  p=pos(x,y)
  t=np.cross(pos(x+.01,y)-pos(x-.01,y),pos(x,y+.01)-pos(x,y-.01))*s
  return p+t*(add/np.linalg.norm(t,axis=-1))[...,None]
 g=a.group('Embroidery • interlocked lozenges')
 dark=mat('Tabard • spin','#77583d',.517,.188)
 for j in range(7,35,4):
  knots=np.array([[8,j],[11,j+2],[8,j+4],[5,j+2]])
  x,y=np.concatenate([np.linspace(k,q,9,endpoint=False) for k,q in zip(knots,np.roll(knots,-1,axis=0))]).T
  g.rope(point(x,y,.000324),.00161,dark,7,loop=True)
  g.rope(point(x,y,.00147),.00114,a.band,6,loop=True)
  for i in (3,8,14,21,26,32):
   c=np.linspace(-1.,1.,5)
   g.rope(point(x[i]+.311*c,y[i]+.05*c,.00079+.00181*np.cos(pi*.5*c)),.000384,a.gold,5)
 ob=applied(a,g,w=[bodice.weight(pt[2]/a.H) for pt in g.v])

