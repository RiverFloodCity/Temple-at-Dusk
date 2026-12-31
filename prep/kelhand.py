"""Four articulated digits. Move a stream of sections from the wrist
into the palm. The terminals carry independent translucent claw meshes.
The reference points are from the actual left hand of the 06 armature."""
from model_clay import *
from pathlib import Path
root=Path(__file__).resolve().parents[1]
wrist=np.array([513.23,-209.36,1174.48])
elbow=np.array([377.76,-18.03,1302.85])
thumb=[[514.41,-258.82,1167.8],[491.18,-282.47,1159.19],[477.23,-317.83,1145.14],[471.28,-341.9,1126.61]]
index=[[544.25,-316.34,1133.43],[548.03,-340.2,1117.55],[547.29,-359.11,1100.01],[543.11,-379.23,1078.42]]
middle=[[562.54,-297.21,1120.67],[570.58,-321.06,1092.55],[573.3,-340.81,1069.31],[572.94,-358.15,1044.87]]
third=[[570.68,-278.26,1111.37],[581.19,-295.,1084.65],[585.94,-309.96,1061.91],[588.33,-323.21,1035.50]]
pink=[[572.28,-257.,1100.67],[579.11,-266.29,1079.93],[580.93,-273.16,1064.13],[583.58,-281.52,1043.82]]
digits=np.array([thumb,index,.66*np.array(middle)+.34*np.array(third),pink])
digits[1,1:]+=np.array([-.3,-2.,.9])
digits[2,1:]+=np.array([2.13,-.74,-2.46])
digits[3,1:]+=np.array([.1,1.3,-5.])
def norm(v):return v/np.linalg.norm(v)
u=norm(wrist-elbow)
v=norm(np.cross(u,digits[3,0]-digits[1,0]))
w=norm(np.cross(v,u))
def segment(x,y,z,P,Q,r,s):
 a,b,c=(x-P[0]),(y-P[1]),(z-P[2])
 d,e,f=Q-P
 t=np.clip((a*d+b*e+c*f)/(d*d+e*e+f*f),0,1)
 dx,dy,dz=a-d*t,b-e*t,c-f*t
 return np.sqrt(dx*dx+dy*dy+dz*dz)-r-(s-r)*t,t
def body(x,y,z):
 P=wrist-u*107
 d,t=segment(x,y,z,P,wrist,38,26)
 for i in range(3):
  q=digits[i+1]
  p=wrist+(q[0]-wrist)*.494+2.72*v
  d=union(d,segment(x,y,z,wrist+(i-1)*9*w,p,21.,23.-2.2*i)[0],12.8)
  d=union(d,segment(x,y,z,p,q[0],22.2-1.2*i,16.7-i)[0],10.7)
 # Thumb pad and palmar edge. The central muscle passes across two digits.
 d=union(d,segment(x,y,z,wrist-u*11.+v*2,digits[0,0],21.4,24.)[0],11.)
 d=union(d,segment(x,y,z,digits[1,0]-u*22.,digits[3,0]-u*24.,16.,14.6)[0],12.)
 for i,chain in enumerate(digits):
  A=[1.131,.974,1.071,.929][i]
  for j,(p,q) in enumerate(zip(chain[:-1],chain[1:])):
   radius=[14.,12.1,10.3,7.]
   dd,h=segment(x,y,z,p,q,A*radius[j],A*radius[j+1])
   dd+=1.11*np.sin(3.41*h)**2+.56*np.exp(-((h-.74)/.056)**2)-.44*np.exp(-((h-.84)/.041)**2)
   d=union(d,dd,4.86 if j==0 else 2.17)
 d+=.372*np.sin(.44*x+.63*y-.22*z)*np.cos(.178*z+.189*x)
 return d
def skin(v0):
 # Nearest bent chain, softened across its root. The wrist makes a
 # small gradual transition from the long bone into the palm.
 k=np.arange(4)
 L=len(v0);q=v0.T
 dist=np.full((L,4),1.e4)
 frac=np.zeros((L,4))
 for i,chain in enumerate(digits):
  for j in range(3):
   a,t=segment(*q,chain[j],chain[j+1],0,0)
   ok=a<dist[:,i]
   frac[ok,i]=(j+t[ok])
   dist[ok,i]=a[ok]
 I=dist.argmin(1)
 n=np.arange(L)
 T=frac[n,I]
 signs=v0-digits[I,0]
 dv=digits[I,1]-digits[I,0]
 h=(signs*dv).sum(1)/np.linalg.norm(dv,axis=1)
 W=np.zeros((L,14))
 W[:,0]=ramp((v0-wrist)@u,21.,-26.)
 W[:,1]=1.-W[:,0]
 fall=ramp(dist[n,I],31.,14.)
 c1=ramp(h,-12.,14.)*fall*W[:,1]
 W[:,1]-=c1
 p=2+I*3
 c2=c1*ramp(T,.69,1.31)
 c3=c1*ramp(T,1.734,2.236)
 W[n,p]=c1-c2;W[n,p+1]=c2-c3;W[n,p+2]=c3
 tips=[]
 for i,c in enumerate(digits):
  e=norm(c[-1]-c[-2])
  up=norm(np.cross(np.cross(e,v),e))
  tips.append((c[-1],e,up))
 return W.astype('f'),np.asarray(tips,'f'),T,I
if __name__=='__main__':
 for j,mm in enumerate((1.79,3.1,1.071)):
  pts,fs=contour(body,[(392,636),(-409,-77),(997,1286)],mm,1)
  W,tips,T,i=skin(pts)
  np.savez_compressed(root/'assets/cast'/('Dor_palm%d.npz'%((1,2,0)[j])),v=pts,f=fs,W=W,tips=tips,bend=T,digit=i)

