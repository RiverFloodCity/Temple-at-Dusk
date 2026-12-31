import cv2 as cv,numpy as np
from mapcut import *
cv.setNumThreads(2)
def table(out,w,cols,entries):
 h=round(w*9/16)
 canvas=np.full((((len(entries)+cols-1)//cols)*(h+21),cols*(w+2),3),16,'uint8')
 for index,(im,label) in enumerate(entries):
  a,b=divmod(index,cols);x=b*(w+2);y=a*(h+21)
  ih=min(h,round(w*im.shape[0]/im.shape[1]));iw=min(w,round(h*im.shape[1]/im.shape[0]))
  xx=x+(w-iw)//2;yy=y+(h-ih)//2
  canvas[yy:yy+ih,xx:xx+iw]=cv.resize(im,(iw,ih),interpolation=cv.INTER_AREA)
  cv.putText(canvas,label,(x+6,y+h+15),cv.FONT_HERSHEY_SIMPLEX,.43,(165,202,234),1,cv.LINE_AA)
 cv.imwrite('study/'+out+'.jpg',canvas,[cv.IMWRITE_JPEG_QUALITY,94])
def get(path):return cv.VideoCapture(path,cv.CAP_FFMPEG,[cv.CAP_PROP_N_THREADS,3])
if __name__=='__main__':
 readers={'S':get('../delivery/Film/Temple_at_Dusk_HD.mp4'),'J':get('../Journey/preview/Architectural_Journey_Preview.mp4')}
 for c in range(3):
  cards=[]
  for k in order[c*9:c*9+9]:
   r=shots[k];reader=readers[k[0]]
   for v in [0,.25,.5,.75,1]:
    j=round((r['frames']-1)*v)
    if not v and k=='S01':j+=16
    if v==1 and k=='S22':j-=26
    reader.set(cv.CAP_PROP_POS_FRAMES,j+r['off']);ok,im=reader.read();assert ok
    cards.append((im,r['num']+' '+k+'   '+str(j+1)))
  table('Sources'+str(c+1),262,5,cards)

