"""Individually couched lines for 09. The red plane holds heights in the
two passing threads, green the metallic coverage, blue the cross grain.
One full repeat, borders and two pointed crosses of different size."""
import numpy as np,cv2
from scipy.ndimage import distance_transform_edt as dt
from pathlib import Path
cv2.setNumThreads(1)
P=Path(__file__).resolve().parents[1]/'assets/cast'
h=2952;w=1488
y,x=np.mgrid[0:h,0:w].astype('f')
x-=w/2;x*=200./w;y*=400./h
wire=np.zeros((h,w),'u1')
filler=wire.copy()
def line(img,A,k=1.2,m=216,loop=False):
 q=np.rint((np.array(A,dtype='f')+[100.,0.])*[w/200,h/400]).astype('i')
 if k<=0:cv2.fillPoly(img,[q],m,cv2.LINE_AA)
 else:cv2.polylines(img,[q],loop,m,int(w*k/200),cv2.LINE_AA)
for s in (-1,1):
 for edge,b,col in [(98,.92,195),(95,2.2,236),(91.32,1.1,247),(84.6,1.6,218),(82.,.53,208),(79.5,.615,205)]:
  line(wire,[(edge*s,-1.),(edge*s,401.)],b,col)
 for i in range(32):
  yy=(i+.5)*12.5
  line(wire,[(88*s,yy-4.35),(90.3*s,yy),(88*s,yy+4.35),(85.7*s,yy)],1.12,207,True)
 for i in range(4):
  yy=(i+.5)*100.
  uv=np.array([[40,-50],[77,-50],[77,50],[40,50],[59,24],[47,12],[55,0],[47,-12],[59,-24]])
  edge=uv*[s,1]+[0,yy]
  line(filler,edge,0,103+(i%2)*35)
  line(wire,edge,1.7,168,True)
  t=np.linspace(-1,1,100)
  line(wire,np.c_[s*(73.-9.*np.cos(.52*3.14*t)**3),yy+45*t],.891,222)
  line(wire,[(74*s,yy-6.),(74*s,yy+6.)],1.01,220)
for yy,size in [(100.,1.),(300.,.767)]:
 # Copper figure-eight over a ground of three small lozenges.
 for s in (-1,1):
  for n in (-1,1):
   def put(v):
    x,y=np.array(v).T
    return np.stack((s*x*size,yy+n*y*size),1)
   shoot=put([(0,29),(18,37),(26,53),(24,75),(15,84),(0,87)])
   line(filler,shoot,-1,124)
   line(wire,shoot,1.617,226)
   line(wire,put([(0,34),(13,41),(20,51),(19,70),(11,80),(0,82)]),1.19)
   line(wire,put([(0,44),(8,56),(0,72)]),2.137)
   blade=put([(0,5),(48,53),(48,74),(41,64),(36,67),(37,51),(0,16)])
   line(filler,blade,0,101)
   line(wire,blade,1.899)
   line(wire,put([(0,8),(43,51),(43,60)]),.91,167)
   ray=put([(17,1),(31,13),(29,19),(26,16),(31,25),(41,23),(36,6),(42,0)])
   line(wire,ray,1.83)
   line(wire,put([(0,94),(14,90),(22,86),(30,66),(27,49)]),1.)
   line(wire,put([(0,15),(16,25),(20,35)]),1.19)
 for v,r in [(7.,1.77),(13.,1.743),(16.,1.107)]:
  line(wire,[(-v,yy),(0,yy+v),(v,yy),(0,yy-v)],r,239,True)
rng=np.random.default_rng(2027)
f=filler.astype('f')/255.;m=wire.astype('f')/255.
width=dt(wire>10).astype('f')*200./w
high=np.sqrt(np.clip(width*1.39,0,1))
grid=np.cos((x+.231*np.sin(y*3.91))*11.497)*.018+.023*np.sin(17.4*y)
grain=.51+.337*np.sin(np.abs(x)*6.71+np.abs(y%200.-100.)*4.71+.133*np.cos(y*12.))
metal=np.maximum(f*(.854+.374*grain),m)
twin=high*(.61+.18*np.sin(x*12.3+y*4.12)+.067*np.cos(y*17.))
height=(.11+grid+.412*f+.251*f*grain+twin)*(1.+rng.normal(.0,.035,(h,w)))
out=np.clip(np.stack([grain,metal,height],2)*255.,0,255).astype('u1')
cv2.imwrite(str(P/'Compasses.png'),cv2.resize(out,(1068,2116),interpolation=cv2.INTER_AREA))
