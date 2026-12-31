"""The visitor's earrings. Baked pendulum motion at the ear stud.
Local dimensions in mm in the goldsmith's blocks, metres in the solver."""
from cast.rig import *
from lib.finish import *

def drops(a):
 gold=mat('Vermeil • rubbed lip','#f0bc68',.217,.847,Coat_Weight=.104)
 core=mat('Vermeil • dark stippled reverse','#a46237',.358,.671)
 gilt=mat('Pale gold granulation','#ffdea2',.166,.831)
 glass=mat('Lagoon • blue green enamel','#137081',.182,.28,Coat_Weight=.63,Coat_Roughness=.102)
 trail=mat('Lagoon • pale vein','#4db0a9',.222,.361,Coat_Weight=.69)
 a.pendants={};a.pendant_path={}
 for si,s in SIDES:
  p=V(a.v[12340 if si==1 else 5743])+V((.0004*si,-.00065,.0031))*a.H
  b=a.group('Stud '+s)
  with b.xf(p,s=.001):
   b.rod((-3*si,0,0),(4*si,0,0),1.055,gold)
   b.oval((2.8*si,0,0),(2.8,5.05,5.32),core)
   with b.xf((4.51*si,0,0),(0,si*pi/2,0)):
    b.hoop((0,0,0),4.24,.672,gold,37,7)
    b.oval((0.,0.,.8),(3.28,3.28,1.93),glass)
    b.hoop((0,0,1.),3.31,.366,gilt,34,6)
    for k in range(13):b.oval(polar(k*tau/13,4.06,.47),.539,gilt,8,4)
   b.rod((3.6*si,0,-2.1),(4.4*si,0,-6.9),1.08,gold,10)
   b.oval((4.4*si,0,-6.94),1.704,gilt,14,7)
  a.bind(b.finish(),'Head')
  anchor=p+V((4.4*si,0.,-6.943))*.001
  b=Batch('Vela • Pendant '+s,a.co)
  with b.xf(s=.001):
   b.rod((-1.962,0,0),(1.962,0,0),1.489,gold,13)
   b.oval((1.968*si,0,0),1.038,gilt,12,8)
   # Pierced, cut from two leaves. A night stone in a closed bezel.
   def leaf(t,r=1.):
    return (0.,14.83*r*sin(t)*(1.-.266*cos(t)),16.8*(cos(t)*r-1.))
   ts=np.arange(64)*tau/64
   b.rope([leaf(t) for t in ts],.96,gold,8,loop=True)
   b.rope([leaf(t,.857) for t in ts],.638,gilt,7,loop=True)
   for i in range(2,29):
    t=i*tau/30
    b.oval(leaf(t,.924),1.083 if i%3==0 else .731,core if i%3 else gold,9,6)
    if i%3==0:b.oval(V(leaf(t,.924))+X*(si*.81),.57,gilt,9,5)
   b.rod((0,0,-1.15),(0,0,-8.64),.72,gold)
   b.oval((0,0,-8.1),(1.17,1.95,2.663),gilt,13,7)
   b.oval((si*.861,0,-8.1),(.742,1.34,1.844),glass,12,9)
   b.oval((0.,0.,-32.43),(2.65,5.0,7.51),core,21,13)
   b.oval((si*1.44,0,-32.51),(2.57,4.014,6.34),glass,24,17)
   b.oval((-si*1.44,0,-32.51),(1.44,4.014,6.34),glass,16,11)
   b.rope([(si*2.05,4.53*sin(t),6.923*cos(t)-32.46) for t in ts],.637,gilt,7,loop=True)
   for sign in [-1,1]:
    b.rope([(si*1.2,sign*5.1,-31.1),(si*1.1,sign*4.42,-27.03),(si*.98,sign*2.64,-24.39),(si*.6,0,-21.16)],.494,gold,7)
   b.oval((0.,0.,-21.682),1.43,gilt,10,6)
   b.oval((0.,0.,-40.19),1.28,trail,10,6)
   b.oval((0.,0.,-41.53),.856,gilt,10,6)
  o=b.finish()
  o.rotation_mode='QUATERNION'
  o['Pivot']='Ear '+s+' / local X'
  a.pendants[si]=anchor,o

def place(a,D,root,yaw):
 return M.Translation(V(root) if root is not None else a.p)@qq(Z,a.yaw if yaw is None else yaw).to_matrix().to_4x4()@D['Head']

def settle(a,shot):
 path=dict(a.pendant_path)
 if shot=='S21':
  from cast.passage import waited
  pose=waited(a)
  for f in range(-38,1):
   q=pose(f+168)
   r=q.pop('root',None);yaw=q.pop('yaw',None);q.pop('express',None)
   path[f]=place(a,a.solve(**q),r,yaw)
 lo,hi=min(path),max(path)
 assert len(path)==hi-lo+1
 for si,(anchor,o) in a.pendants.items():
  ps={f:t@anchor for f,t in path.items()}
  tick=sc().render.fps
  dt=1./(tick*9.)
  def acc(f):
   i=min(hi-1,max(lo+1,f))
   return ((ps[i+1]-ps[i])-(ps[i]-ps[i-1]))*tick**2
  # Damped physical pendulum. Distance below hinge weighted for the
  # bezel and stone, using effective length I/(m d). Small substeps.
  L=.0291;drag=2.*.301*sqrt(9.81/L)
  theta=0.;omega=0.;previous=None;values=[]
  for f in range(lo,hi+1):
   x=path[f].to_3x3()@X
   rot=Q(Z,atan2(x.y,x.x)-si*.152)
   ay=rot@Y
   force=.163*acc(f-1)+.674*acc(f)+.163*acc(f+1)
   if f==lo:prior=force.copy()
   for j in range(9):
    a0=prior.lerp(force,(j+.5)/9)
    half=theta+.5*dt*omega
    g=-((9.81+a0.z)*sin(half)+a0.dot(ay)*cos(half))/L
    v=(omega+dt*(g-.5*drag*omega))/(1.+.5*dt*drag)
    theta+=.5*dt*(omega+v);omega=v
    if abs(theta)>.446:theta=math.copysign(.446,theta);omega*=-.14
   prior=force.copy()
   q=rot@Q(X,theta)
   if previous and previous.dot(q)<0:q.negate()
   previous=q
   if f<1:continue
   values.append(round(math.degrees(theta),2))
   key(o,'location',f,ps[f]);key(o,'rotation_quaternion',f,q)
  print('GOLD',shot,si,min(values),max(values),values,flush=True)

