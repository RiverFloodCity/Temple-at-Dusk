from stock import *
from daylight import printgrade
import argparse,runpy
from pathlib import Path
def rowset(book):
 rows=runpy.run_path('plans/'+book+'.py')['rows']
 return {r['id']:r for r in rows}
def picture(file,r,f,trim=0.):
 k=r.get('stock',r['scene'])
 if not k[1:].isdigit():k='S05'
 im=linear(file)
 res=process(im,k,f,r.get('v',2),False,.0013,r.get('ev',0)+trim,principal=False)
 res=printgrade(res,r.get("finish",0))
 return np.rint(np.clip(res[:,:,::-1],0,1)*255).astype('uint8')
def make_table(files,labels,width,cols,out):
 h=width//2
 m=math.ceil(len(files)/cols)
 board=np.full((m*(h+21),cols*(width+2),3),18,'uint8')
 for i,(im,key) in enumerate(zip(files,labels)):
  y=(i//cols)*(h+21);x=(i%cols)*(width+2)
  board[y:y+h,x:x+width]=cv.resize(im,(width,h),interpolation=cv.INTER_AREA)
  cv.putText(board,key,(x+5,y+h+15),cv.FONT_HERSHEY_SIMPLEX,.45,(164,199,239),1,cv.LINE_AA)
 cv.imwrite(str(out),board,[cv.IMWRITE_JPEG_QUALITY,93])
import math
if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('book');p.add_argument('roll');p.add_argument('prefix')
 p.add_argument('width',type=int);p.add_argument('cols',type=int);p.add_argument('name')
 p.add_argument('--ev',type=float,default=0.)
 a=p.parse_args()
 root=Path('exposures')/a.roll;out=Path('lab')/a.roll;out.mkdir(exist_ok=True)
 frames=[];captions=[]
 for k,v in rowset(a.book).items():
  if not any(k.startswith(x) or x=='*' for x in a.prefix.split(',')):continue
  for src in sorted(root.glob(k+'_????.exr')):
   f=int(src.stem[-4:]);dest=out/(src.stem+'.jpg')
   if not dest.exists() or src.stat().st_mtime>dest.stat().st_mtime or a.ev:
    x=picture(src,v,f,trim=a.ev)
    if not a.ev:cv.imwrite(str(dest),x,[cv.IMWRITE_JPEG_QUALITY,97])
   else:x=cv.imread(str(dest))
   frames.append(x);captions.append(src.stem if v.get('sec') else k)
 print(len(frames))
 if frames:make_table(frames,captions,a.width,a.cols,Path('lab')/(a.name+'.jpg'))

