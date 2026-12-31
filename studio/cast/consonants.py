"""Sculptural accents on the two speakers. Bind coordinates are in metres."""
import math
from cast.rig import *
from cast.motion import pulse
from lib.finish import *

def shape(a,ob,key,v):
 k=ob.shape_key_add(name=key,from_mix=False)
 k.data.foreach_set('co',np.float32(v).ravel())
 k.value=0.
 a.add_expr(k,key)

def cheek(a,head,verts):
 p=np.array(a.j0('oris05'));H=a.H
 x,y,z=(verts-p).T/H
 # Slightly different resting pull on the two sides. The cheek is soft,
 # so the high side travels with the corner of the mouth.
 z=z+.00768
 side=-1 if a.name=='Thenn' else 1
 t=x*side
 pull=np.exp(-.5*(((t-.0111)/.0082)**2+(z/.0084)**2+((y-.0007)/.0095)**2))
 late=np.exp(-.5*(((t+.0098)/.006)**2+(z/.0053)**2+((y+.00037)/.0087)**2))
 displacement=np.column_stack((side*(.00079*pull+.00028*late),.00063*pull-.00031*late,.00162*pull-.00057*late))
 shape(a,head,'cadence',verts+displacement*H)
 area=np.exp(-((abs(x)/.0128)**3+(z/.00354)**2+((y+.00015)/.0081)**2))
 corner=np.exp(-(((abs(x)-.011)/.0046)**2+((z+.00235)/.0061)**2+(y/.00914)**2))
 lower=np.clip(.5-223.*z,0,1)*area
 attr(head,'vermilion','FLOAT_VECTOR','POINT',np.column_stack((area,corner,lower)))

def tongue(a,pts):
 # The tongue rests behind the mandibular incisors. Tip and root move
 # separately. Keep the fold along the centre line as the tip rises.
 bottom=pts[2041:2104];z=max(bottom[:,2])-.00176
 y=max(bottom[:,1])+.00164
 w=np.ptp(bottom[:,0])/.008
 color=mat('Speech • inner tissue','#88434a',.389,Specular_IOR_Level=.186,Subsurface_Weight=.17,Subsurface_Scale=.0013)
 g=a.group('Speech • dorsum')
 poses=[[],[],[]];rows=[]
 for j in range(22):
  u=j/21
  cross=[]
  for k in range(28):
   t=tau*k/28.
   b=math.sin(pi*u)**.38
   wide=(.01385+.004*step(u,.1,.85))*b+.00025
   depth=.0061*b+.00018
   xi=cos(t)*wide
   zi=sin(t)*depth-.00116*math.exp(-(xi/.00342)**2)*b
   q=V((xi*w,y+.0424*u*w,z+(.00126*math.sin(4.8*u)+.0084*u+zi-.0056)*w))
   cross.append(q)
   poses[0].append(q)
   poses[1].append(q+V((0.,.0068*(1.-u),-.0131+.0092*u))*w)
   poses[2].append(q+V((.00034,-.0012,.00595))*w*(1.-u)**1.75)
  rows.append(cross)
 g.rows(rows,color,sm=True,cap=True,rev=True)
 o=g.finish()
 a.bind(o,'Head')
 o.shape_key_add(name='Basis',from_mix=False)
 shape(a,o,'part',poses[1]);shape(a,o,'tip',poses[2])

def murmur(q,name,F):
 # Delay the larger cheek motion and occasionally bring the tip to the ridge.
 lift=(106,119,143,153,172,179,191) if name=='Ysol' else (237,245,259,266,281,299,310,327,334)
 q['tip']=sum(pulse(F,p,4.64)*.836 for p in lift)
 q['cadence']=min(.916,.085+q['part']*1.24+.28*q['round']+.188*pulse(F,166 if name=='Ysol' else 288,12))

