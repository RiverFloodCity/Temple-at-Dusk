"""Ink, brocade and gilt transfers, drawn in the warp direction."""
import numpy as np,cv2 as c
from pathlib import Path
from math import *
c.setNumThreads(1)
dst=Path(__file__).resolve().parents[1]/'assets/cast'
def start(h=2):
 global mat,W,H
 W=1080;H=int(W*h)
 mat=np.zeros((H,W),'uint8')
def strip(poly,col=163,s=0,mirror=True,repeat=True):
 for sign in ([-1.,1.] if mirror else [1.]):
  flat=np.float32(poly)*[sign*W,-H]+[W/2,H]
  for off in ([-1,0,1] if repeat else [0]):
   v=np.int32(flat+[0,off*H])
   if s>0:c.polylines(mat,[v],False,col,round(W*s),c.LINE_AA)
   else:c.fillPoly(mat,[v],col,c.LINE_AA)
def bez(p):
 a=np.array(p);out=[]
 for i in range(0,len(p)-1,3):
  for t in np.linspace(0.,1.,111):
   out.append(np.array([(1-t)**3,3*t*(1-t)**2,3*(1-t)*t*t,t**3])@a[i:i+4])
 return out
def stem(p,col=222,s=.018):strip(bez(p),col,s)
def stroke(p,col=222):strip(bez(p),col)
def circ(x,y,rx,ry,col):strip([(x+rx*cos(t),y+ry*sin(t)) for t in np.linspace(0,tau,100)],col)
def diamond(x,y,s,r,col):strip([(x,y+r),(x+s,y),(x,y-r),(x-s,y)],col)
def save(n):c.imwrite(str(dst/(n+'.png')),c.GaussianBlur(mat,(0,0),1.24))
start(2.41)
# Heart of the tabard. Raised border, knotted heart, split fan and diamond.
for k in range(4):
 x=.496-k*.0087
 strip([(x,-.02),(x,1.02)],219,.003 if k else .0121)
for y in np.linspace(.0,1.,58,endpoint=False):diamond(.451,y,.008,.0048,238)
for y in (0,.424):
 circ(.0,y,.121,.061,104)
 circ(.0,y,.116,.059,8)
 diamond(.0,y,.087,.054,244)
 diamond(.0,y,.044,.037,55)
stem([(0.,.432),(.08,.433),(.357,.352),(.32,.267),(.275,.182),(.112,.226),(.149,.251)],128,.065)
stem([(0.,.033),(.12,.066),(.016,.157),(.144,.197),(.36,.267),(.417,.112),(.307,.102),(.199,.092),(.16,.139),(.268,.147)],194,.0361)
stem([(0.,.033),(.12,.066),(.016,.157),(.144,.197),(.36,.267),(.417,.112),(.307,.102),(.199,.092),(.16,.139),(.268,.147)],54,.0116)
stroke([(.078,.324),(.151,.279),(.159,.191),(.08,.207),(.0,.211),(.019,.299),(.078,.324)],167)
stem([(.0,.464),(.132,.489),(.441,.427),(.415,.341),(.406,.3),(.402,.277),(.41,.245)],226,.026)
stem([(.257,.279),(.403,.328),(.276,.395),(.0,.396)],203,.0094)
stroke([(.034,.539),(.147,.561),(.211,.701),(.385,.685),(.557,.542),(.224,.438),(.166,.518),(.142,.542),(.356,.501),(.295,.567),(.218,.616),(.056,.488),(.034,.539)],143)
stem([(.034,.539),(.147,.561),(.211,.701),(.385,.685),(.557,.542),(.224,.438),(.166,.518)],240,.0086)
for j in range(4):diamond(.171+.056*j,.572+.025*j,.0167,.0074,246)
stem([(.012,.922),(.016,.835),(.344,.8),(.406,.75),(.287,.698),(.0,.676),(.03,.597)],229,.032)
stem([(.012,.922),(.016,.835),(.344,.8),(.406,.75),(.287,.698),(.0,.676),(.03,.597)],85,.011)
stroke([(.03,.785),(.273,.753),(.012,.742),(.0,.689),(-.012,.733),(.017,.774),(.03,.785)],106)
stroke([(.129,.964),(.343,.985),(.404,.912),(.409,.802),(.284,.839),(.264,.904),(.129,.964)],174)
stem([(.202,.927),(.264,.902),(.355,.882),(.409,.802)],69,.008)
save('Vespers')
start(1.11)
# Jacquard for the outside of the hood. Stagger at each repeat.
for j in range(3):
 x=(j-.5)*.34
 if x>.43:continue
 for y in (0,.52):
  stem([(x-.154,y),(x-.034,y+.054),(x+.242,y+.218),(x+.120,y+.324),(x+.008,y+.412),(x-.055,y+.271),(x+.056,y+.262)],159,.03)
  stem([(x-.117,y-.036),(x-.01,y+.025),(x+.146,y+.059),(x+.148,y+.193)],210,.007)
  stem([(x+.048,y+.136),(x-.01,y+.234),(x-.13,y+.346),(x-.053,y+.408)],113,.024)
  circ(x-.051,y+.402,.019,.019,145)
  diamond(x+.132,y+.453,.041,.062,169)
  diamond(x+.132,y+.453,.015,.026,34)
save('Eventide')
start(1.74)
for j in range(4):
 y=j*.25
 stem([(-.65,y-.075),(-.28,y-.15),(-.084,y+.061),(.017,y+.085),(.163,y+.117),(.294,y+.172),(.46,y+.015)],245,.127)
 stem([(-.65,y-.075),(-.28,y-.15),(-.084,y+.061),(.017,y+.085),(.163,y+.117),(.294,y+.172),(.46,y+.015)],19,.046)
 for t in np.linspace(0,.24,7):diamond(.45,y+t,.009,.009,200)
save('Gyre')
