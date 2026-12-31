"""Resolve optical centre and orientation as distinct spatial trajectories.
Source frames are geometric samples only. No times on an actor, ship or
object path are scaled. All output rows are new camera keys at 24 Hz.
The baked keys have eight additional frames at either end for shutter handles."""
from measure import *
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.integrate import cumulative_trapezoid
from scipy.linalg import lstsq
handles=8
def lerp(t,a,b):return a+t*(b-a)
def arc(v):
 a=np.r_[0,v.cumsum()]
 return a/a[-1] if a[-1]>1.e-9 else np.linspace(0,1,len(a))
def norm(v):return np.linalg.norm(v,axis=-1)
def basis(u,degree):
 z=np.atleast_1d(u)
 return np.stack([z*(1-z)*(2*z-1)**i for i in range(degree-1)],axis=-1)
def fit(t,arr,degree=3,bend=1.):
 # Exact anchors. A low order least-squares curve removes the joins of
 # the old polylines and suppresses single-axis AUTO handle overshoot.
 a,b=arr[0],arr[-1]
 w=np.maximum(0,np.gradient(t))[:,None]**.5
 B=basis(t,degree)
 coef=lstsq(w*B,w*(arr-lerp(t[:,None],a,b)))[0]
 def evaluate(u):return lerp(u[:,None],a,b)+bend*basis(u,degree)@coef
 return evaluate
def reparam(fn,x,t,rotation=False):
 # Quaternion arc lengths integrate orientation change, not q component deltas.
 u=np.linspace(0.,1.,4097)
 vals=fn(u)
 if rotation:
  q=R.from_rotvec(vals)
  ar=arc((q[:-1].inv()*q[1:]).magnitude())
 else:ar=arc(norm(np.diff(vals,axis=0)))
 if np.any(np.diff(ar)<1e-12):return fn(t)
 return fn(PchipInterpolator(ar,u)(x))
def bearing(pan,tilt):
 # Camera +X right, +Y up, -Z towards the subject.
 p=np.radians(pan);d=np.radians(tilt)
 right=np.stack([np.cos(p),-np.sin(p),np.zeros_like(p)],-1)
 fwd=np.stack([np.sin(p)*np.cos(d),np.cos(p)*np.cos(d),np.sin(d)],-1)
 return R.from_matrix(np.stack([right,np.cross(right,fwd),-fwd],-1))
def angles(q):
 f=q.apply([0,0,-1])
 return np.degrees(np.unwrap(np.arctan2(f[:,0],f[:,1]))),np.degrees(np.arcsin(f[:,2]))
def path(k):
 r=readpath(k);x=np.array(r['path']);n=len(x)
 assert not r['constraints'] and not r['parent'] and not r['markers'] and r['remap']==[100,100] and r['sensor']==36.
 assert not r['obj']['drivers'] and not r['data']['drivers'] and r['focus'] is None
 t=np.linspace(0,1,n)
 p=x[:,:3];q=getr(x)
 ds,da,_=split(x)
 d=arc(ds);a=arc(da)
 l=x[:,7];lens=np.exp(lerp(t,np.log(l[0]),np.log(l[-1])))
 sx=lerp(t,x[0,9],x[-1,9]);sy=lerp(t,x[0,10],x[-1,10])
 mode='空间等距，转角等分'
 # Curved paths that need their bends; single dolly tracks stay straight.
 deg,bend={'S01':(3,.73),'S02':(3,.91),'S24':(6,1.),'S03':(3,.92),'S05':(3,.91),'S06':(4,.92),'S07':(3,.85),'S10':(4,1.),'S11':(2,.93),'S12':(2,.7),'S13':(3,.99),'S14':(2,.65),'S15':(2,.85),'S17':(2,.4),'S23':(4,1.),'S26':(2,.97),'S21':(5,1.),'S22':(3,.82),'J36':(3,1.)}.get(k,(2,0.))
 P=fit(d,p,deg,bend)
 if not bend:mode='直轨，转角等分'
 move=t.copy()
 if k=='S23':
  # The tower aperture comes four times closer. Allocate extra travel
  # time to the near windows, without braking at the cut.
  u=np.linspace(0,1,5017)
  pos=P(u)
  dr=arc(norm(np.diff(pos,axis=0)))
  near=norm(pos-[147,-147,648.5])-10.
  size=arc(abs(np.diff(np.log(near))))
  move=PchipInterpolator(.32*dr+.68*size,dr)(t)
  mode='推近环窗，按空间距离与窗框张角共同分配'
 eye=reparam(P,move,t)
 # Use the least curved orientation that retains the original framing.
 q0=q[0]
 rv=(q0.inv()*q).as_rotvec()
 gd,amp={'S24':(5,.95),'S06':(3,.89),'S10':(4,.95),'S11':(3,.77),'S12':(2,.45),'S15':(2,.57),'S26':(2,.65),'S23':(3,.85),'S03':(3,.81),'S05':(2,.71),'S21':(4,.87),'S17':(2,.99)}.get(k,(2,.65 if k[0]=='S' else .25))
 Q=fit(a,rv,gd,amp)
 rot=q0*R.from_rotvec(reparam(Q,t,t,True))
 if k=='S24':
  # The apron first reveals the ramp, then looks across the boarding line.
  yaw,pitch=angles(q)
  angle=fit(a,np.c_[yaw,pitch],5,.965)
  arcangles=reparam(angle,t,t)
  rot=bearing(*arcangles.T)
 if k=='S23':
  # Preserve the target wall at the end and a little more of the roof at the start.
  yaw,pitch=angles(rot)
  rot=bearing(yaw,pitch)
 # Distance is measured in metres. For an iris pull, preserve the
 # source focus-vs-position relation, independently of old handle times.
 F=fit(d,x[:,8:9],min(5,deg+1),.83)
 focus=np.maximum(.14,F(move).ravel())
 if k=='S23':focus=norm(eye-[147.,-147.,648.])
 if k=='S21':
  eye,rot,lens,focus=terrace(t,x)
  mode='越栏俯摇，协调焦距与栏杆视差'
 # Keep the 36 mm gate, retaining horizontal coverage of the entire J cameras.
 # All of the extra height is rendered scene geometry.
 sy+=dict(J46=.056,J54=-.019).get(k,0.)
 quats=rot.as_quat()[:,[3,0,1,2]]
 for i in range(1,n):
  if np.dot(quats[i-1],quats[i])<0:quats[i]*=-1
 z=np.c_[eye,quats,lens,focus,sx,sy]
 lead=np.arange(-handles,0)[:,None];trail=np.arange(1,handles+1)[:,None]
 keys=np.concatenate((z[0]+lead*(z[1]-z[0]),z,z[-1]+trail*(z[-1]-z[-2])))
 keys[:,3:7]/=norm(keys[:,3:7])[:,None]
 keys[:,8]=keys[:,8].clip(.05)
 start={'J10':1732,'J28':1,'J34':1,'J36':1,'J50':1,'J46':1,'J49':19,'J53':97,'J54':13}.get(k,1)
 ret=dict(key=k,num=name(k),source=r['camera'],interval=[start,start+n-1],first=start-handles,mode=mode,keys=keys.tolist())
 return ret,x,z
def terrace(t,x):
 # A new single crane on the same axis. Lift just enough to see past the
 # rail, preserve the horizon in the upper bay, complete the pitch on the pad.
 p=np.array([[.07,-4.22,4.02],[-.09,-2.32,4.10],[-.23,.06,3.84],[-.393,2.10,3.43],[-.61,3.827,2.815]])
 u=arc(norm(np.diff(p,axis=0)))
 eye=reparam(fit(u,p,3,.96),t,t)
 # Mix degrees and angular image displacement to avoid a violent zoomed-in sweep.
 yaw,pitch=angles(getr(x))
 l0,l1=25.05,x[-1,7]
 lens=l0*(l1/l0)**t
 u=.27*t+.73*(1-l0/lens)/(1-l0/l1)
 rot=bearing(lerp(u,-3.32,yaw[-1]),lerp(u,-6.08,pitch[-1]))
 focus=1/((1-t)**3/7.85+t/561)
 return eye,rot,lens,focus
def main():
 for k in (sys.argv[1:] or order):
  if not Path('study/'+k+'.json').is_file():continue
  info,x,z=path(k)
  m=[rateprofile(v)for v in split(z)]
  print(k,*(tuple(round(float(e),3)for e in v)for v in m[:2]),'lens',np.round([min(z[:,7]),max(z[:,7])],3),'focus',np.round([min(z[:,8]),max(z[:,8])],2))
  Path('cut/'+k+'.json').write_text(json.dumps(info,ensure_ascii=False))
if __name__=='__main__':main()

