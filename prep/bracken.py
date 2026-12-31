"""Kel Dor. Clay study from the supplied 06/03 close portrait and 06/01 figurine.
A field for the live skin, with radial lamellae and paired lateral chambers.
All dimensions in mm. The mask is made separately and has its own sockets."""
from model_clay import *
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def kel(px,y,z):
 x=np.abs(px)
 # Skull is tilted slightly towards the front. A tall, narrow middle keel,
 # broad flared cheek and a well behind the jaw, to receive the cheek lobes.
 skull=lobe(x,y,z,[(125,0,-26,1.4,4.),(119,0,-28,15,30),(102,0,-29,46,63),(81,0,-32,66,85),
 (63,0,-39,78,96),(41,0,-44,86,103),(28,0,-45,86,105),(13,0,-45,83,105),
 (1,0,-45,79,95),(-13,0,-46,76,95),(-27,0,-44,73,99),(-48,0,-41,66,93),
 (-69,0,-48,57,78),(-83,0,-53,53,71),(-102,0,-66,43,61),(-118,0,-79,27,43),(-125,0,-89,1.,3.)])
 temple=lobe(x,y,z,[(86,87,-18,1,2),(79,87,-18,10,16),(58,88,-21,23,32),
 (30,91,-23,29,49),(7,93,-27,38,61),(-22,92,-34,41,58),(-37,96,-43,34,48),(-51,91,-50,16,28),(-57,87,-51,2,6)])
 shell=union(skull,temple,14.)
 # Anterior cartilage. Several angled ribs nest in the cheek and point to
 # the two sensory cylinders ahead of the vertical plates of the helmet.
 for j,(X,Y,Z,A,B,C) in enumerate([
 (97,-65,22,19,26,20),(87,-64,5,22,31,19),(100,-70,-17,26,28,18),
 (109,-78,-31,20,24,16),(94,-77,-42,17,19,13),(112,-3,8,17,28,26),
 (115,-37,29,13,24,16),(103,-56,48,12,18,12),(124,-31,-11,14,27,16),
 (113,-20,-31,20,23,15),(76,-86,22,16,19,19),(65,-101,13,19,25,13),
 (62,-96,-15,24,34,17),(68,-103,-33,15,21,22),(81,-80,-38,21,17,17),
 (87,-56,56,13,21,23),(60,-13,58,27,47,19),(84,-82,-23,21,25,11),
 (94,-83,-7,12,15,12),(124,-47,-17,11,31,18),(102,-31,-46,16,27,8)]):
  l=el(x,y,z+.278*(x-X)+.172*(y-Y),(X,Y,Z),(A,B,C))
  shell=union(shell,l,6.6 if j>7 else 5.6)
 # Furrows diverge on either side of the long central crest.
 drift=.65*np.sin(.063*x+.049*y)+.74*np.sin(.094*px+.084*z+.041*y)
 k=ramp(y,-42.,-107.)*ramp(z,.0,21.)
 d=x*(1.+.14*ramp(z,45,91))+.68*drift
 h=z+drift+.49*np.sin(x*.27-z*.031)
 warp=np.zeros_like(shell)
 for j,(c,a,b,r,m) in enumerate([(8.,19.,-.0032,6.,8.6),(16.,24.,-.0038,5.1,7.2),(24,32,-.0034,5.5,6.6),(31,39,-.0029,4.2,4.3),(41,45,-.0036,4.6,3.3)]):
  # Main orbital volume, close supporting creases and secondary wrinkling.
  v=(h-c-(.79+.092*j)*d-b*(d*d)+.0136*d*d+.54*np.cos(x*.274+j))
  strength=ramp(d,1.3,14.)*ramp(d,88.-5.*j,60.-4.*j)
  warp+=m*strength*(np.exp(-(v/r)**2)-.46*np.exp(-((v-.88*r)/(r*.537))**2))
 warp+=5.6*np.exp(-((x+.071*z-15.)/6.)**2)*ramp(h,21.,53.)*ramp(h,123.,93.)
 warp-=4.21*np.exp(-((x+.34*drift)/2.91)**2)*ramp(h,12.,28.)
 warp+=1.48*np.cos(x*.37-h*.17)*ramp(h,34.,74.)
 shell-=k*warp
 # paired eye recesses, pinched toward the bridge.
 socket=el(x,y,z-.277*(x-33.),(34.,-148.,.6),(29.,32.,17.4))
 shell=subtract(shell,socket,4.1)
 # Uneven nodules, with less disturbed undersides.
 mar=np.sin(.184*x+.092*y+.038*z)*np.sin(.099*z-.09*y)+.427*np.cos(.413*z-.226*px)*np.sin(.31*y+.24*x)
 horn=ramp(x,56.,100.)*ramp(z,-71.,-28.)
 shell-=(.371+2.38*horn)*mar
 # The upright ear ridge separates the lateral chamber from the temple.
 seam=x-82.7-.051*y-.11*z+np.cos(z*.168)*1.9
 shell+=3.42*np.exp(-(seam/2.8)**2)*ramp(z,-43.,-11.)*ramp(y,-89.,-62.)
 return shell
def dye(v,f):
 # Signed curvature, measured on two scales from the one-ring and extended neighbourhood.
 n=len(v);u=f.ravel()
 e=coo_matrix((np.ones(len(u)),(u,np.roll(f,-1,axis=1).ravel())),shape=(n,n)).tocsr()
 e=e+e.T
 p,q,r=v[f[:,0]],v[f[:,1]],v[f[:,2]]
 nor=np.cross(q-p,r-p)
 N=np.zeros_like(v)
 for j in range(4):np.add.at(N,f[:,j],nor)
 N/=np.maximum(1.e-8,np.linalg.norm(N,axis=-1,keepdims=True))
 w=e@np.ones((n,1))
 a=v.copy()
 for t in range(29):
  a=.42*a+.58*(e@a)/w
  if t in (2,28):
   yield ((v-a)*N).sum(-1)
if __name__=='__main__':
 for tier,mm in [('player',2.83),('long',4.91),('hero',1.497)]:
  v,f=contour(kel,[(-156,156),(-184,78),(-142,142)],mm,1)
  low,high=dye(v,f)
  print('relief',np.quantile(low,[.01,.5,.99]),np.quantile(high,[.01,.5,.99]),flush=True)
  np.savez_compressed(root/'assets/cast'/f'Dor_{tier}.npz',v=v,f=f,cv=np.c_[low,high].astype('f'))
