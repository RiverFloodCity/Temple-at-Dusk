"""Draw original seamless building service and fenestration masks. 288 x 288 m."""
from pathlib import Path
import random, numpy as np, cv2 as cv
root=Path('assets/derived')
root.mkdir(parents=True,exist_ok=True)
for seed in [14,24]:
 rng=random.Random(seed);u=rng.uniform
 choice=rng.choice
 size=2304;tex=np.zeros((size,size,3),np.uint8)
 # channels: red light, green recess depth, blue metal/tint variation
 def rect(x,y,w,h,r,g,a):
  if w>0 and h>0:tex[max(0,y):y+h,max(0,x):x+w,:]=a,g,r
 y=0
 while y<size:
  n=choice([1,2,3,4,6,8]);pitch=32 if seed==14 else 36
  height=n*pitch
  rect(0,y,size,height,0,72,60)
  x=0
  while x<size:
   w=choice([24,30,34,40,57]) if seed==14 else choice([48,66,92,104])
   N=choice([3,4,5,6,9,12])
   style=choice([0,1,1,1,1,2,2,3,3,4])
   value=rng.randint(45,160)
   rect(x,y+3,w*N,height-4,0,122,value)
   for row in range(n):
    Y=y+row*pitch
    v=rng.randint(75,222)
    rect(x,Y,w*N,2,0,158,85)
    for k in range(N):
     X=x+k*w;lit=int(v*u(.23,1.14)) if u(0,1)>.61 else 0
     pad=[0,6,3,9,5][style]
     h=[0,10,14,17,7][style]
     rect(X,Y,2,pitch,0,71,79)
     if style!=0:
      rect(X+pad-2,Y+5,w-pad*2+4,h+5,0,48,40)
      rect(X+pad,Y+8,w-pad*2,h,lit,59,rng.randint(30,72))
      if style in (3,4):rect(X+w//2,Y+8,2,h,0,76,80)
      if style==2:rect(X+pad,Y+15,w-pad*2,2,0,76,72)
      if style==1:rect(X+5,Y+24,w-11,2,0,92,58)
     else:
      rect(X+4,Y+4,w-8,pitch-8,0,rng.randint(100,160),value)
   rect(x,y,5,height,0,158,161)
   x+=w*N
  if rng.random()<.27:
   for dx in range(6,size,12):rect(dx,y+height-5,6,3,62,18,86)
  y+=height
 cv.imwrite(str(root/f'fenestration{seed}.png'),tex,[cv.IMWRITE_PNG_COMPRESSION,6])
