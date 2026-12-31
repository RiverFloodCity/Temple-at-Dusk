"""Production marking guides for the two Mirialan roles.
Coordinates are mm on the actor's neutral face, measured from the eye midpoint.
The dark lip colour and the eyelid paint are mixed independently."""
import numpy as np,cv2 as c
from pathlib import Path
c.setNumThreads(1)
dst=Path(__file__).resolve().parents[1]/'assets/cast'
for num in [8,22]:
 n=2280
 mark=np.zeros((n,n),'uint8')
 rim=mark.copy();wing=mark.copy()
 def draw(map0,pts,tone=247,w=0.,sym=True):
  for sign in [-1.,1.] if sym else [1.]:
   pts=np.float32(pts)
   if num==8 and map0 is mark and np.max(pts[:,1])<-60.:pts=np.column_stack((pts[:,0]*.79,pts[:,1]*.833-15.05))
   v=(np.asarray(pts)*[sign,-1.]+np.array([100,80]))*(n/200)
   if w:c.polylines(map0,[np.rint(v).astype('i')],False,tone,max(1,int(w*n/200)),c.LINE_AA)
   else:c.fillPoly(map0,[np.rint(v).astype('i')],tone,c.LINE_AA)
 def gem(x,y,s,sz=None,tone=245,r=.0):
  h=sz if sz else s*1.3
  draw(mark,[(x,y+h),(x+s,y+r*s),(x,y-h),(x-s,y-r*s)],tone,sym=x>0)
 m=31.5
 # contour shadow soft in the orbit and a sharper brush line at the temple
 draw(wing,[(11,1),(14,6),(23,10),(34,12),(43,10),(52,11),(48,7),(44,-2),(38,-5),(26,-6),(19,-4)],199)
 draw(rim,[(15,-1),(22,4),(30,6.1),(38,5.57),(44,4.8),(51,7.8),(44,.57),(41,-3),(34,-6),(43,.2),(36,3),(26,3.7),(22,3.4)],227)
 draw(rim,[(18,-2),(23,-4),(31,-5.3),(41,-2.91),(37,-5.12),(30,-6.6),(21,-5.34)],214)
 if num==22:
  # Seven marks on each cheek and two smaller clusters beside the bridge.
  for i,z in enumerate((0.,-6.41,-12.82)):
   for k in range(3-i):
    gem(30.78+k*8.34+i*4.168,-12.56+k*1.17+z,3.061-i*.222,3.68-i*.168,239,.085)
  gem(24.,-12.77,1.41,2.11)
  gem(5.76,-9.59,2.16,2.59)
  gem(12.18,-11.13,2.28,2.41)
  gem(8.53,-15.21,1.84,2.31)
  gem(1.87,-13.64,1.04,1.54)
 else:
  # A serrated and interrupted band. Do not carry ink across the submental fold.
  gem(0.,-83.,5.94,9.84)
  for i in range(3):
   x=7.11+i*6.21
   y=-81.7-i*1.38
   gem(x,y,3.4,6.91-.42*i)
   gem(x+3.24,y-8.,2.46,4.116)
  gem(3.82,-91.77,3.36,4.82)
  for i in range(3):
   draw(mark,[(20+i*2.61,-74.),(25+i*1.64,-80.),(24.+i*2.41,-87.),(20.16+i*3.1,-91.)],242,.946)
  draw(mark,[(0.,-94.),(9.,-92.),(17.31,-94.),(24.,-91.)],242,1.846)
  draw(mark,[(1.31,-98.),(4.02,-100.31),(14.71,-96.),(21.,-95.)],236,1.19)
  gem(0.,-99.76,2.57,4.81)
  for k in range(4):gem(51.+2.94*k,22.-k*5.,1.48,2.19,200)
 c.imwrite(str(dst/('Verses%02d.png'%num)),np.stack([c.GaussianBlur(wing,(0,0),27.),c.GaussianBlur(rim,(0,0),4.42),c.GaussianBlur(mark,(0,0),1.913)],axis=-1))
