from pathlib import Path
import cv2 as cv, numpy as np,sys
cv.setNumThreads(2)
L=[]
for p in sorted(Path('assets/raw/haven').glob('*2k.hdr')):
 x=cv.imread(str(p),-1)
 light=x.mean(2);y,i=np.unravel_index(light.argmax(),light.shape)
 a=np.roll(x,1024-i,axis=1)
 print(p.name,i,y,'alt',90-y*180/1024,'max',round(light.max(),1),'p50/90/95/99', np.round(np.percentile(light[:512],[50,90,95,99]),2))
 a=cv.resize(a[330:522,476:1572],(680,120),interpolation=cv.INTER_AREA)
 a=a/(np.percentile(a,60)*2)
 b=(np.minimum(1,np.maximum(0,a/(1+a)))**0.48*255).astype('uint8')
 cv.putText(b,p.stem,(8,17),cv.FONT_HERSHEY_SIMPLEX,.48,(0,0,0),2,cv.LINE_AA)
 cv.putText(b,p.stem,(8,17),cv.FONT_HERSHEY_SIMPLEX,.48,(255,255,255),1,cv.LINE_AA)
 L.append(b)
if L:cv.imwrite('work/preview/skies.jpg',np.concatenate(L))
