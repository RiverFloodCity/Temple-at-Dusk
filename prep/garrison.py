"""Couching pattern of the two front lappets. Dimensionless weave coordinates."""
import numpy as np,cv2 as c
from pathlib import Path
out=Path(__file__).resolve().parents[1]/'assets/cast/Plume.png'
a=np.zeros((2490,860),'uint8')
def draw(points,m=249,line=0,loop=True):
 p=np.array(points,dtype='i')*2
 if not line:c.fillPoly(a,[p],m,c.LINE_AA)
 else:c.polylines(a,[p],loop,m,2*line,c.LINE_AA)
for x,y,w,k in [(28,57,5,252),(39,71,2,171),(50,86,1,242)]:
 draw([(x,y),(430-x,y),(430-x,1244-y),(x,1244-y)],k,w)
draw([(63,1139),(63,946),(183,826),(364,708),(364,961),(186,1141)],239)
draw([(81,1131),(81,961),(202,835),(347,740),(346,956),(182,1131)],53,3)
draw([(74,1131),(74,957),(194,833),(355,726),(354,959),(183,1132)],22,2)
for s,h in [(0,69),(1,147)]:
 draw([(62,987-h),(179,866-h),(364,742-h),(364,719-h),(174,840-h),(62,943-h)],199 if s else 250)
draw([(59,167),(134,272),(134,679),(59,788)],187)
draw([(74,200),(112,277),(112,666),(74,750)],22)
draw([(356,170),(303,370),(305,509),(360,442)],235)
draw([(138,205),(248,638),(303,539),(231,139),(209,272),(176,144)],133,4)
draw([(220,261),(249,434),(257,515),(278,487)],215)
draw([(238,450),(253,518),(239,542),(226,498)],241)
for i in range(18):
 x=86;y=290+i*22
 draw([(x,y),(x+11,y+7),(x+10,y+12),(x,y+7)],168)
for j in range(3):
 d=14*j
 draw([(188+d,1120),(354,953+d)],165,3,False)
for y in (102,1148):
 for x in range(63,362,20):draw([(x,y),(x+6,y+6),(x,y+12),(x-6,y+6)],185)
c.imwrite(str(out),a)
