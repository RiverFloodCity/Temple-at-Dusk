"""Pattern for the lower half of the meditation habit.
A common set of meridians keeps the two wraps, linen and ornamental
front strips separated even in the deep fold between the legs.
"""
from cast.rig import *
from mathutils.bvhtree import BVHTree

def spread(a,waist,pressed,embroidery):
 pad=db.objects['Hand sewn bolster • wadding']
 chair=BVHTree.FromPolygons([v.co for v in pad.data.vertices],[f.vertices[:] for f in pad.data.polygons])
 def tap(x,y):
  hit=chair.ray_cast((x,y+.163,.38),(0.,0.,-1.),.373)[0]
  return hit.z-.001 if hit is not None else .129
 # Arc length in the visible silhouette, radius, front, back, height.
 stations=np.array([
  (0,.155,.147,.096,waist+.016),
  (.071,.184,.174,.127,waist-.008),
  (.14,.209,.211,.14,.411),(.21,.283,.305,.15,.397),
  (.31,.388,.407,.171,.383),(.408,.459,.478,.191,.364),
  (.496,.493,.529,.206,.339),(.58,.526,.571,.219,.297),
  (.654,.535,.588,.224,.251),(.707,.542,.597,.237,.232),
  (.792,.549,.614,.245,.196),(.851,.563,.629,.258,.185),
  (.94,.596,.655,.283,.180),(1,.622,.689,.298,.17)
 ])
 def dome(x):return np.exp(-x*x)
 def smooth(k,lo,hi):
  f=np.clip((k-lo)/(hi-lo),0,1);return f*f*(3-2*f)
 # The taller leg takes most of the right forearm's weight.
 n=112;r=76
 u=np.linspace(0.,1.,r+1)[:,None]
 x0,f,b,z=[np.interp(u,stations[:,0],a0) for a0 in stations[:,1:].T]
 w=np.linspace(-pi,pi,n*2+1)[None,:]
 t=w+.174*np.sin(3.289*u)*np.sin(w*1.14)*np.cos(.5*w)-.091*u*np.sin(w)+.06*np.sin(4.112*u+.357)*np.cos(w*.5)
 t1=t+.041*np.sin(3*t+u*2)+.017*np.cos(7*t-.814*u)+.09*np.sin(u*.76+4*t)
 ct=np.cos(t);st=np.sin(t)
 front=smooth(ct,.117,.708)
 fold=smooth(u,.036,.37)
 side=smooth(u,.476,.783)
 foot=smooth(u,.735,.981)
 rho=(.55+.38*np.sin(4*t+u*3))
 # Long ribs over the knees and fans of compression below the widest point.
 flute=np.sin(14*t1+u*1.711)+.51*np.cos(23*t1-u*3.961)+.182*np.cos(43*t1+u*.724)
 u0=u+.038*np.sin(4.*t-4.*u)+.035*np.sin(t*8.31+u*1.05)
 secondary=.0044*np.sin(42*u0+8.126*t1)+.0027*np.cos(81*u0-3.87*t)
 wave=fold*((.0089+.0062*rho)*flute+secondary)
 x=x0*st
 y=.5*(b-f)-.5*(f+b)*ct
 # Drag on the fabric pinches the turn at the carpet, making short diagonal flutes.
 pleat=side*(.0121*np.sin(18*t1+u*3.11)+.0051*np.cos(28*t1-.315*u))+side*.0086*np.cos(10*t-6*u)
 winding=wave*(.53+.47*side)+pleat+.0083*foot*np.cos(32*t1+1.)
 x+=st*winding
 y-=ct*winding
 # The fold is wider over the rear heel; gravity pulls the middle down.
 valley=dome((x+.027+.082*y)/.193)*front
 bag=fold*smooth(u,.874,.522)
 y+=.008*side*valley
 z=z+wave*(1-.77*side)-.0093*fold*np.sin(2*t+.832)
 z+=fold*(.022*dome((abs(t)-1.26)/.52)-.01*smooth(ct,.026,-.842))
 z+=bag*(.016*dome((np.abs(x)-.397)/.127)*dome((y+.263)/.201)-.069*valley)
 z+=bag*valley*(.0155*np.sin(43*(y+x*.228))-.0055*np.sin(87*(y+x*.29)-.713))
 # Below the knee each fold relaxes along a single meridian. Prevent
 # its phase from rolling through itself on the flattened hem.
 h=42
 q=u[h:];s=(q-q[0])/(1.-q[0])
 rise=(.077+.016*np.sin(t1[h]*5.8)+.014*ct[h])*(.417*s+.583*s*s)
 x[h:]=x[h]+rise*st[h]
 y[h:]=y[h]-rise*ct[h]
 z[h:]=z[h]-.141*np.sin(np.minimum(1.,s*1.44)*1.36)
 # Drape support is the actual triangulated, nonplanar pillow.
 support=np.reshape(np.fromiter((tap(xv,yv) for xv,yv in zip(x.flat,y.flat)),float,count=x.size),x.shape)
 ruffle=smooth(u,.55,.783)*(.0036+.0035*np.sin(21*t1[h]+.933)+.0071*dome((.7+np.cos(t1[h]*17+.84))/.39))
 z0=support+.00412+ruffle
 drop=smooth(u,.727,.94)
 z1=z*(1-drop)+z0*drop
 z=.5*(z1+z0+np.sqrt((z1-z0)**2+.000052*(1-drop)+.000001))
 # Mild compression where the palms receive the weight of the wrists.
 z-=dome((x-.3)/.116)*dome((y+.273)/.152)*.01877
 z-=dome((x+.29)/.116)*dome((y+.324)/.145)*.00335
 # Offset in the section plane, never down into the soft furnishing.
 out=.17+.82*smooth(u,.352,.578)-.637*smooth(u,.571,.818)
 up=.973-.214*side+.344*smooth(u,.564,.771)
 d0=np.stack([x,y,z],-1)
 nu,nv=np.gradient(d0,axis=(0,1))
 normals=np.cross(nu,nv)
 for q in range(2):
  normals[1:-1,1:-1]=(.36*normals[1:-1,1:-1]+.16*(normals[2:,1:-1]+normals[:-2,1:-1]+normals[1:-1,2:]+normals[1:-1,:-2]))
 normals/=np.maximum(np.linalg.norm(normals,axis=-1,keepdims=True),1e-8)
 normals[normals[:,:,2]<-.39]=np.array((0.,0.,0.))
 fraction=.737*smooth(np.abs(t),.828,1.556)+.598*smooth(u,.237,.082)*smooth(abs(t),1.533,.74)
 fraction*=smooth(u,.574,.382)*.279
 out=out+.213*smooth(abs(t),1.744,2.67)*smooth(u,.517,.669)
 direction=(1.-fraction[:,:,None])*np.stack((st*out,-ct*out,np.broadcast_to(up,x.shape)),-1)+normals*fraction[:,:,None]
 def panel(layer,rows,i,j):
  d=layer*(.0093+.0009*np.sin(t*9+.41*layer+u*2.)+.001*foot)
  q=d0+direction*d[:,:,None]
  if 'silks' in sc().get('Variant','').split('+'):
   # Use a common 3D deformation field. It vanishes where the skirt
   # settles and under the hands, so that contact is unchanged.
   qx,qy,qz=q.transpose(2,0,1)
   tx=np.arctan2(qx,-qy-.143)
   rr=np.hypot(qx,qy+.143)
   w=smooth(qz,.216,.257)*smooth(qz,.372,.321)*smooth(rr,.346,.491)
   crease=tx+.112*np.cos(3*tx+.32)+.03*np.cos(6*tx)
   location=.271+.0172*np.cos(3*tx+.46)+.0103*np.sin(7*tx)
   b0=qz-location
   lip=dome(b0/.018)
   tuck=dome((b0-.0275)/.0183)
   force=.531+.38*np.sin(tx*3.14-.457)+.103*np.cos(6*tx-.23)
   thread=(.55+.45*np.sin(tx*4.0))*np.cos(18*crease+17*qz)
   weight=w*(force*(.043*lip-.0116*tuck)+.013*thread+.008*np.cos(11*crease-42*qz))
   drag=w*(.018*np.sin(4*tx+.68)+.011*np.cos(6*tx-21*qz))
   qx+=np.sin(tx)*weight+np.cos(tx)*drag
   qy-=np.cos(tx)*weight-np.sin(tx)*drag
  return [[V(e) for e in line[i:j]] for line in q[:rows]]
 def stitch(i,j):
  if i in [69,72]:return 1
  return int(i in [70,71])*2
 base=panel(0.,77,0,-1)
 pressed(a,'Lotus • folded linen',base,[a.coat,a.mantle,a.band],stitch,thick=.0028)
 embroidery(a,'Rolled edge • inner',base,72,a.band,.00134)
 for ix,layer in enumerate((1.,2.)):
  sidegap=(22,51)[ix]
  length=(73,68)[ix]
  # Make the seam at the back; leave a V in front.
  full=panel(layer,length,0,None)
  P=[line[n+sidegap:]+line[1:n-sidegap+1] for line in full]
  width=len(P[0])
  def sel(i,j):
   if (i in [length-6,length-3]) or (j in (1,width-3)):return 1
   if (i in [length-5,length-4]) or (j in (2,width-4)):return 2
   return 0
  pressed(a,['Lotus • first wrap','Lotus • overcoat'][ix],P,[a.trim if not ix else a.mantle,a.mantle,a.band],sel,wrap=False,thick=.00209)
  embroidery(a,'Rolled edge • gown',P,length-4,a.band,.00112,loop=False)
 # The two binding strips share meridians with the foundation below.
 for si in [-1,1]:
  low,high=sorted([si*6,si*19])
  q=panel(1.,71,n+low,n+high+1)
  pressed(a,'Lotus • front crossing',q,[a.mantle,a.trim,a.band],lambda i,j:2 if j in (1,11) or i==67 else 1 if j in (0,2,10,12) else 0,wrap=False,thick=.0023)

