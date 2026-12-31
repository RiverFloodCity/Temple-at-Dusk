"""Three small fingers. All dimensions are millimetres. Smooth unions
through the palmar pad retain the cut between each pair of fingers."""
from model_clay import *
from pathlib import Path
R=Path(__file__).resolve().parents[1]/'assets/cast/Parts'
hand=np.array([
 [[118.,-49.,128.],[114.,-56.,126.],[109.,-60.,123.],[106.,-61.9,117.]],
 [[123.,-49.,118.],[124.8,-51.,111.],[124.1,-52.4,104.],[121.31,-52.,98.62]],
 [[124.,-37.,119.],[126.3,-36.,112.],[125.,-34.,105.],[122.37,-35.,101.1]]])
toes=np.array([[24.,-51.,7.1],[39.,-57.,6.61],[53.,-46.,6.97]])
def segment(x,y,z,p,q,r=0,s=0):
 d,e,f=(x-p[0]),(y-p[1]),(z-p[2])
 a,b,c=q-p
 t=np.clip((a*d+b*e+c*f)/(a*a+b*b+c*c),0.,1.)
 return np.sqrt((d-t*a)**2+(e-t*b)**2+(f-t*c)**2)-r-(s-r)*t,t
def palm(x,y,z):
 base=np.array([119.,-41.,137.])
 a=segment(x,y,z,np.array([101.,-17.,153.]),base,13.,9.1)[0]
 a=union(a,el(x,y,z,(121.17,-43.,124.3),(8.61,14.19,13.71)),4.31)
 a=union(a,el(x,y,z,(117.,-48.6,126.93),(6.1,8.1,10.83)),2.73)
 a=union(a,el(x,y,z,(122.7,-42.1,118.7),(6.4,12.,8.6)),3.)
 for i,points in enumerate(hand):
  radii=[6.26,4.66,3.72,2.78]
  for k in range(3):
   v,t=segment(x,y,z,points[k],points[k+1],radii[k],radii[k+1])
   v+=.37*np.sin(t*np.pi)**2+.179*np.exp(-((t-.723)/.099)**2)
   a=union(a,v,2.007 if k==0 else 1.17)
 a+=.121*np.sin(x*2.83+y*.11+z*1.917)*np.exp(-((x-121)/11.)**2)
 return a
def sole(x,y,z):
 d=el(x,y,z,(34.,-13.,13.),(22.,33.,15.3))
 d=union(d,el(x,y,z,(34.,2.,35.),(16.,16.,28.)),7.6)
 d=union(d,el(x,y,z,(37.,-29.,11.4),(23.,15.411,12.4)),4.3)
 for i,q in enumerate(toes):
  p=np.array([33.+(i-1)*12.,-31.,12.22])
  d=union(d,segment(x,y,z,p,q,9.37,5.53)[0],3.1)
 return np.maximum(d,-z+.1)
def bind(v):
 x,y,z=v.T
 idx=np.arange(len(v))
 near=np.full(len(v),1e5);p=np.zeros(len(v));finger=np.zeros(len(v),int)
 for i,chain in enumerate(hand):
  for k in range(3):
   d,h=segment(*v.T,*chain[k:k+2])
   sel=d<near
   finger[sel]=i;p[sel]=k+h[sel];near[sel]=d[sel]
 tendon=hand[finger,1]-hand[finger,0]
 t=((v-hand[finger,0])*tendon).sum(1)/np.linalg.norm(tendon,axis=1)
 end=ramp(t,-4.1,5.3)*ramp(near,9.,4.)
 W=np.zeros((len(v),11))
 W[:,0]=ramp(z+(y+41.)*.71,131.,146.)
 W[:,1]=(1.-W[:,0])*(1.-end)
 wt=(1.-W[:,0])*end
 a=ramp(p,.611,1.411);b=ramp(p,1.66,2.308)
 W[idx,2+3*finger]=wt*(1-a)
 W[idx,3+3*finger]=wt*(a-b)
 W[idx,4+3*finger]=wt*b
 return W.astype('f')
for lod,h in enumerate([.719,1.377]):
 v,f=contour(palm,[(81.,145.),(-74.,2.),(89.,175.)],h,2)
 u,i=contour(sole,[(3.,74.),(-68.,29.),(-6.,72.)],h*1.74,3)
 np.savez_compressed(R/f'Listener{lod}.npz',p=v*.001,f=f,w=bind(v),b=hand*.001,s=u*.001,i=i,toes=toes*.001)
 print(lod,v.shape,u.shape,abs(1-bind(v).sum(1)).max(),u[:,2].min())

