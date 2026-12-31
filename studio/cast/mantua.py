"""Relief embroidery. Work in the parametric coordinates of the garment
with the same uniform, periodic cubic basis as the Catmull-Clark limit."""
from cast.rig import *
from lib.finish import *

def cuff(a, S, rows):
 n,m=len(rows[0]),len(rows)
 r=np.array(rows)
 # Linear extension only across the last selvedge. No turn in the plane of the opening.
 r=np.concatenate([r,(r[-1:] *2.-r[-2:-1])],axis=0)
 def basis(t):
  return np.stack([(1-t)**3,3.*t**3-6*t*t+4,-3*t**3+3*t*t+3*t+1,t**3],axis=-1)/6.
 def pos(x,y):
  ix=np.floor(x).astype(int);iy=np.floor(y).astype(int)
  i=(ix[...,None]+np.arange(-1,3))%n
  j=iy[...,None]+np.arange(-1,3)
  return np.einsum('...i,...j,...ijc->...c',basis(x-ix),basis(y-iy),r[j[...,None,:],i[...,None],:])
 def surface(x,y,h):
  p=pos(x,y)
  length=pos(x+.002,y)-pos(x-.002,y)
  width=pos(x,y+.002)-pos(x,y-.002)
  normal=np.cross(length,width)
  return p+(h/np.linalg.norm(normal,axis=-1))[...,None]*normal
 b=a.group('Silk binding • bias cording / '+S)
 visitor=a.name=='Vela'
 sel=a.band if visitor else a.trim
 glint=mat('Couching / pale silk' if visitor else 'Couching / russet',('#e9c477' if visitor else '#9c6741'),.438,.276,Sheen_Weight=.177)
 field=mat('Couching / shadows' if visitor else 'Couching / antique',('#ab7335' if visitor else '#503326'),.623,.12)
 for h0 in (m-2,m-5):
  s=np.arange(n*5)/5.
  a0=np.ones_like(s)*h0
  h=.000389
  b.rope(surface(s,a0,h),.001113,sel,8,loop=True)
  t0=np.arange(n*4*5)/20.
  # A narrow strand wound around a heavier silk core. For the right
  # and left cuffs the two yarns are spun in opposite directions.
  freq=3 if h0==m-2 else 4
  ph=freq*t0*tau*(1 if S=='L' else -1)
  span=.113 if h0==m-2 else .049
  b.rope(surface(t0,h0+span*np.cos(ph),.000713+.000768*np.sin(ph)),.000389,glint,5,loop=True)
  # The needle enters and leaves the ground fabric. Thread is visible over the rim.
  turns=n*2
  z=np.linspace(0,1,7)
  u=np.arange(turns)[:,None]*n/turns+.18*z[None,:]
  d=h0+((.208 if h0==m-2 else .129)*(1-2*z))[None,:]+np.zeros_like(u)
  Y=surface(u,d,.000145+.001716*np.sin(pi*z))
  for path in Y:b.rope(path,.000326,field,5)
 # A quiet zig-zag in the welt. The outer lip is intentionally unadorned.
 if visitor:
  steps=21;z=np.linspace(0.,1.,steps,endpoint=False)
  u=(np.arange(n)[:,None]+z[None,:]).ravel()
  d=m-3.397+.82*np.cos(u*tau)
  b.rope(surface(u,d,.000224),.000513,field,5,loop=True)
  g=surface(u+.037,d,.000397)
  b.rope(g,.000351,glint,5,loop=True)
  centres=np.arange(n)+.5
  p=surface(centres,np.ones_like(centres)*(m-3.45),.000339)
  for item in p:b.oval(item,.000789,sel,9,6)
 # The tucked seed stitch of the inner poplin is taken separately below.
 ob=b.finish()
 attr(ob,'cut','FLOAT_VECTOR','POINT',b.v)
 a.bind(ob,'Sleeve.'+S)

def wristband(a,S,rows):
 b=a.group('Poplin • selvedge '+S)
 N=len(rows[-1])
 for j in (-2,-7):
  knots=rows[j]
  c=sum(knots,V())/N
  pts=[]
  for i,p in enumerate(knots):
   p=(knots[i-1]+4*p+knots[(i+1)%N])/6.
   pts.append(p+(p-c).normalized()*.00021)
  b.rope(pts,.000746,a.linen,6,loop=True)
  for k,p in enumerate(pts):
   q=pts[(k+1)%N]
   for i in (0,1):
    start=p.lerp(q,.5*i)
    end=start.lerp(q,.411*(i+1))
    b.rope([start,start.lerp(end,.5)+(start-c).normalized()*.00083,end],.000433,a.trim,5)
 ob=b.finish();attr(ob,'cut','FLOAT_VECTOR','POINT',b.v)
 a.bind(ob,'Sleeve.'+S)

