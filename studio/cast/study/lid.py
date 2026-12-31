"""Upper/lower lid contact and the sweep of two sets of eyelashes.
The open shape is the original. Indices here are specific to the vertex
order of the verified import, not nearest-neighbour transfers."""
from .hinge import point,key,smooth
import numpy as np
def tracks(s,head):
 out={}
 keys=head.data.shape_keys
 if not keys or not keys.animation_data or not keys.animation_data.action:return {}
 for ly in keys.animation_data.action.layers:
  for strip in ly.strips:
   for group in strip.channelbags:
    for line in group.fcurves:
     if line.data_path.startswith('key_blocks['):
      name=line.data_path.split('"')[1]
      out[name]=np.array([line.evaluate(i+1) for i in range(s.frame_end)])
 return out
def split(b):
 # Keep the centre of the rim in front of the cornea at half stroke.
 return np.maximum(0.,4.*b*(1.-b))
def touch(u):
 return -7.28+.0097*(u-32.)**2+.021*(u-32.)
def ordinate(u,z,r=18.305):
 return -np.sqrt(np.maximum(19.44,r*r-(u-32.)**2-z*z))
def reach(u):
 return smooth(u,14.53,18.8)*smooth(u,50.9,45.9)
def close_face(v):
 p=v.copy();x,y,z=p.T
 u=abs(x);follow=reach(u)
 seam=touch(u)
 def line(ids,goal,rad,fraction=1.,back=0.):
  h=np.array(ids);g=fraction*follow[h]
  c=goal[h]
  x2=p[h,0]
  z2=(1.-g)*v[h,2]+g*c
  y2=(1.-g)*v[h,1]+g*(ordinate(u[h],z2,rad)+back)
  p[h,1]=y2;p[h,2]=z2
 # Upper and lower waterlines contact just *behind* the base of the lashes.
 line([309,310,306,304,302,300,298,296,294,292,1304,1303,1300,1298,1296,1294,1292,1290,1288,1286],seam-.28,18.826)
 line(list(range(1085,1096))+list(range(2007,2018)),seam-1.23,18.13)
 line([307,305,303,301,299,297,295,293,1302,1301,1299,1297,1295,1293,1291,1289],seam+5.08,18.83)
 line([314,315,316,317,318,1309,1308,1311,1312,1313],seam+13.24,18.72,.94)
 line([313,288,282,283,278,1310,1284,1283,1278],seam+18.37,18.,.35)
 line([1104,1105,1106,1107,1108,1109,1110,1111,2026,2027,2028,2029,2030,2031,2032,2033],seam-1.21,15.92,.99,.86)
 line([62,217,216,234,225,224,221,136,1219,1220,1236,1227,1228,1223],seam-.11,18.42)
 line([1097,1098,1099,1100,1101,1102,1103,2019,2020,2021,2022,2023,2024,2025],seam+1.026,17.45)
 line([215,233,226,223,219],seam-3.52,18.1,.95)
 for i in [215,233,226,223,219]:
  j=np.argmin(np.linalg.norm(v-v[i]*(-1,1,1),axis=1))
  if np.linalg.norm(v[j]-v[i]*(-1,1,1))<.5:p[j]=p[i]*(-1.,1.,1.)
 return p
def closure(p,top):
 x,y,z=p.T
 u=abs(x)
 seam=touch(u)
 t=[15.,17.,18.55,21.,24.,28.,32.,36.,40.,44.,46.,48.,50.,53.]
 if top:
  hy=[-8.,-10.,-13.,-14.14,-16.,-17.3,-17.73,-17.66,-16.,-13.51,-11.9,-8.,-6.2,-6.2]
  hz=[-6.,-3.,1.,3.1,5.7,7.1,7.93,8.4,8.,6.38,4.8,1.69,-.5,-.5]
  cz=seam-.126
  cy=ordinate(u,cz,19.076)
  ang=1.05
  ratio=.872
  gain=smooth(u,14.45,18.8)*smooth(z,-7.4,.81)
  gain*=np.where(u>47.,smooth(z,-6.,2.),1.)
 else:
  hy=[-8.6,-9.54,-11.,-12.79,-13.92,-14.8,-15.,-14.5,-13.2,-10.3,-8.,-5.,-3.,-3.]
  hz=[-8.7,-8.95,-9.6,-10.4,-11.37,-12.,-12.7,-12.94,-12.7,-11.6,-10.7,-9.3,-8.6,-8.6]
  cz=seam-.59
  cy=ordinate(u,cz,18.75)
  ang=-.267;ratio=.98
  gain=reach(u)
 hy=np.interp(u,t,hy);hz=np.interp(u,t,hz)
 a=y-hy;b=z-hz
 dy=cy+np.cos(ang)*a-.886*np.sin(ang)*b
 dz=cz+np.sin(ang)*a*ratio+.83*np.cos(ang)*b*ratio
 w=np.where(u>47.,np.maximum(.24,smooth(u,54.,47.)),1.)
 dy=dy*w+(y-1.43)*(1.-w)
 return p+gain[:,None]*np.c_[np.zeros_like(x),dy-y,dz-z]
def sweep(s,parts,rig,base):
 track=tracks(s,s.objects['Issa • Head / Issa'])
 times=np.clip(track['blink'],0.,1.) if 'blink' in track else []
 ratio=.0006494/.0006425
 for j in [2,0,1]:
  o=parts[j]
  p=point(o,base)/ratio
  closed=close_face(p) if j==2 else closure(p,j==0)
  shift=closed-p
  sag=np.zeros_like(p)
  sag[:,1]=-np.minimum(np.square(shift[:,2])/(8.*16.),2.79)
  key(o,'Lid   /   fold',shift*ratio,times)
  key(o,'Lid   /   arc',sag*ratio,split(np.asarray(times)))

