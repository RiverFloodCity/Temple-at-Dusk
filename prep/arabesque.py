"""A hand-drawn damask repeat. Three registers of cut pile and seed pearls.
The sampler is seamless in the warp direction. White is a raised satin float.
"""
from pathlib import Path
import numpy as np,cv2 as cv
from math import *
N=1536
plate=np.zeros((N,N),np.uint8)
def pen(P,tone,size,x0=0.,y0=0.,width=1.,height=1.,both=True):
 steps=np.linspace(0.,1.,131)[:,None]
 b=np.hstack([(1.-steps)**3,3*steps*(1.-steps)**2,3*steps**2*(1.-steps),steps**3])
 coords=np.concatenate([b@np.array(P[k:k+4]) for k in range(0,len(P)-1,3)])
 for s in ([-1.,1.] if both else [1.]):
  pt=coords*[width*s,-height]+[.5+x0,1.-y0]
  for u in [-1.,0.,1.]:
   for v in [-1.,0.,1.]:
    p=np.round((pt+[u,v])*N).astype('int32')
    if p[:,0].max()<-20 or p[:,0].min()>N+20 or p[:,1].max()<-20 or p[:,1].min()>N+20:continue
    if size:cv.polylines(plate,[p],False,tone,round(size*N),cv.LINE_AA)
    else:cv.fillPoly(plate,[p],tone,cv.LINE_AA)
def medallion(x,y,w=1.,h=1.):
 def line(P,value,width):pen(P,value,width,x,y,w,h)
 wing=[(.012,.014),(.031,.042),(.051,.058),(.093,.057),(.19,.052),(.239,.139),(.32,.037),(.256,.091),(.274,-.015),(.127,.021),(.078,.032),(.031,.021),(.012,.014)]
 line(wing,142,0)
 line([(.131,.043),(.211,.044),(.239,.111),(.291,.06)],57,.0052)
 line([(.062,.019),(.164,-.021),(.288,.019),(.328,.033),(.244,.018),(.194,-.065),(.062,.019)],185,0)
 line([(.043,.011),(.136,-.032),(.121,-.079),(.027,-.081),(-.029,-.082),(-.063,-.051),(-.044,-.029),(-.021,-.005),(.002,-.069),(.019,-.073)],195,.0089)
 line([(.007,.012),(.003,-.032),(.073,-.055),(.028,-.094),(-.025,-.137),(-.019,-.166),(.004,-.187)],171,.0074)
 line([(.008,.051),(.029,.107),(.016,.131),(0.,.147),(0.,.103),(-.009,.09),(.008,.051)],160,0)
 line([(.064,.072),(.115,.079),(.148,.069),(.209,.131),(.178,.097),(.106,.121),(.064,.072)],171,0)
 line([(.002,.143),(.122,.179),(.146,.186),(.286,.151),(.49,.101),(.378,.001),(.517,.0)],88,.0063)
 line([(.086,-.091),(.204,-.03),(.316,-.026),(.315,-.079),(.307,-.116),(.261,-.105),(.246,-.086)],133,.0068)
 line([(.083,-.08),(.096,-.121),(.171,-.139),(.178,-.112),(.168,-.108),(.131,-.103),(.083,-.08)],158,0)
 for k in range(12):
  t=2*pi*k/12.
  X=.043*cos(t);Y=.043*sin(t)
  coords=[[X+.0048*cos(a),Y+.0048*sin(a)] for a in np.linspace(0.,tau,13)]
  pen(coords,219,0,x,y,w,h,False)
 for k in range(6):
  r=.013*(1.-k*.11)
  v=.127+.028*k
  u=.116-.004*k*k
  line([(v-r,u),(v,u+r),(v,u+r),(v+r,u),(v,u-r),(v,u-r),(v-r,u)],196,0)
medallion(.0,.5,1.,.886)
medallion(.5,.0,1.,.886)
Out=Path(__file__).resolve().parents[1]/'assets/cast'
cv.imwrite(str(Out/'Damask35.png'),cv.GaussianBlur(plate,(3,3),.576))

