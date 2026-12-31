"""A pair of long, dressed ringlets held close under a lined velvet hood.
A centre-part and two banks of curls are drawn with filaments grown in head
space. Distribute strands between each lock's core and the looser outer flyaways.
All coordinates of the guides are in millimetres relative to the eye line.
"""
from cast.groom import *
from atelier.ease import sf
def centreline(knots,T):
 idx=np.clip(np.floor(T).astype(int),0,len(knots)-2)
 u=np.clip(T-idx,0.,1.)[...,None]
 a,b,c,d=(knots[np.clip(idx+i,0,len(knots)-1)] for i in (-1,0,1,2))
 return b+.5*u*((c-a)+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a)))
def part(c,sign):
 # Radial guide drawn back from a narrow irregular parting. Each tuft
 # combs round the curvature of the outer table before it turns south.
 a=c.a;R=c.R;H=c.H
 n=6237 if not c.small else 2518
 k=22 if not c.small else 15
 t=np.linspace(0.,1.,k)[None,:]
 def rd():return R.random((n,1))
 def rn():return R.normal(0.,1.,(n,1))
 q=(1.022+.081*np.exp(-(rd()/.23)**2))*rd()**.526
 q=np.minimum(1.054,q)
 theta=sign*(.009+.064/(q+.148)*rd()**1.35+.015*rn())-.016
 theta+=.013*np.cos(q*11)
 target=np.minimum(1.669,1.131+.396*rd()+.107*rn())
 T=theta+sign*t**.864*(target-theta*sign+.134*np.sin(t*pi+q*5.23)+.017*rn())
 clump=np.round(q*17)/17.
 root=q
 Q=root+(1.543+.201*rd()+.026*rn()-root)*t**1.42+.031*t*np.sin(9.7*t+21*clump)
 h=-.00096+.002*t+np.sin(2.43*t)**.535*(.0127+.00326*np.sin(19*clump-4.26*t)+.00236*np.sin(25*t+39*clump)+.0014*rn())
 h+=.0047*np.sin(t*pi)*rd()**6+.00067*t*np.sin(12*t+rd()*tau)
 c.filaments('Hair • satin parting',c.place(polar(T,Q),h),.941,.836)
def lock(c,sg,j,n,order):
 # Control in profile. The two or three most forward curls have open tips;
 # shorter lengths fold behind the ear. Carry the curl through the turns.
 a=c.a;R=c.R;H=c.H
 eye=a.j0('eye.L')
 E=np.array([0.,0.,eye.z])
 rank=(j+.31*R.random())/order
 depth=(j%3-1)*.69+R.uniform(-.33,.34)
 theta=.156+.884*rank+.08*R.random()
 phi=1.02-.611*rank+.11*R.random()
 lean=sin(1.632*j+1.25*sg)
 swing=R.uniform(-1,1)
 # The lower row curls towards the brooch, the top row towards the shoulder.
 endz=-166.+7.*swing+9*rank-4*depth+(4. if sg>0 else 0.)
 ax=84+rank*31+depth*6
 track=np.array([(12+64*rank,-116+68*rank,95+15*rank),
  (39+46*rank,-132+65*rank,91+16*rank+5*depth),
  (66+31*rank,-124+69*rank,54+24*rank),
  (80+21*rank+4*depth,-119+68*rank,19+6*rank),
  (82+23*rank+6*depth,-119+64*rank,-24),
  (80+32*rank+6*depth,-114+46*rank,-63+6*lean),
  (ax+9.*lean-3.,-127+37*rank,-101+6*lean),
  (ax+7*swing+5.,-126.+32*rank,-133+6*rank+6*lean),
  (ax+7*swing+18,-117.+34*rank,endz-13.*lean)],float)
 # Spline knots should never reverse order because of individual tip lengths.
 track[-1,2]=min(track[-1,2],track[-2,2]-13.)
 track[:,0]*=sg
 track[:,1]+=3.*swing
 n=int(n*(1.516 if j<2 else .838)*(.897+.19*R.random()))
 k=95 if not c.small else 58
 zero=np.zeros((n,1))
 def rn():return R.normal(0.,1.,(n,1))
 def rd():return R.random((n,1))
 t=np.linspace(0.,1.,k)[None,:]
 # Split a few smaller curls away from each main bundle.
 clump=np.floor(rd()*9.)
 skirt=rd()**14
 phase=R.uniform(.0,tau)+.084*np.sin(clump*4.728)+.062*rn()
 # Splintering the cut ends along the spiral gives a taper instead of
 # a brush tip. Keep the top of the wave quite densely dressed.
 t=t*(1.-t**1.6*(.041+.032*np.sin(clump*2.6)+.024*rn()+.263*skirt))
 T=(8.+.071*np.sin(3.426*clump)+.045*rn()-.154*skirt)*t
 s=centreline(track,T)
 # A loose spring whose core is bound to the sculpted mass of the hair.
 # The frequency increases as the curl descends towards the shoulder.
 cycles=R.uniform(4.626,6.517)+.86*(j%2)
 spin=phase+sg*(tau*cycles*t**1.312+.431*np.sin(3.13*t)+1.41*skirt*t)
 normal=unit(np.cross(np.gradient(s,axis=1),[0.,1.,0.]))
 side=unit(np.cross(np.gradient(s,axis=1),normal))
 amp=R.uniform(7.728,9.89)*(1.+.188*np.sin(11*t+phase)+.124*np.sin(18.31*t))+.693*rn()
 core=sf(t,.025,.302)*(.513+.487*sf(t,.257,.509))
 def vec(w):return w[...,None]
 radius=core*(amp+2.8*skirt)
 s+=normal*vec(radius*np.sin(spin))+side*vec(radius*.827*np.cos(spin))
 # Fray a few ends. Move by a correlated radial offset rather than perturbing
 # each vertex independently. This keeps highlights flowing around each ring.
 a0=tau*rd()
 r=(rd()**.524)*(4.7+1.7*rank+1.25*np.sin(6.7*t))*(1.+skirt*.79)
 r*=1.-.631*sf(t,.54,1.)
 r+=.793*np.cos(31*t+rd()*tau)
 w=a0+sg*(.189*spin+1.53*t)+skirt*np.sin(14*t+phase)
 s+=normal*vec(r*np.sin(w))+side*vec(r*np.cos(w))
 # Stagger the roots under the centre part and seat them on the true scalp.
 az=sg*theta+.139*rn();q=np.minimum(phi+.092*rn(),c.boundary(az)-.018)
 skin=c.place(polar(az,q),zero-.00069)
 d=polar(az+sg*1.09*t,q+(.901-q)*t)
 cover=c.place(d,(.0131+.00244*np.cos(7*az+4*t)+.00177*rn())*sf(t,0.,.169)-.00062)
 pts=mixn(cover,E+s*.001,vec(sf(t,.0,.267)))
 # Slide the small inner curls over the cheek. Recover clearance in 
 # head space over a continuous run so the lock doesn't flatten locally.
 u=unit(pts-c.cm)
 env=c.place(u,.00484)
 shift=np.maximum(0.,np.linalg.norm(env-c.cm,axis=2)-np.linalg.norm(pts-c.cm,axis=2))
 shift*=sf(t,.031,.279)*sf(pts[:,:,2],E[2]-.135,E[2]-.071)
 for _ in range(16):shift=np.maximum(shift,.977*(np.c_[shift[:,0],shift[:,:-1]]+np.c_[shift[:,1:],shift[:,-1]])*.5)
 pts+=u*shift[:,:,None]
 pts[:,0]=skin[:,0]
 c.filaments('Hair • curl '+('L' if sg>0 else 'R')+' %02d'%(j+1),pts,.689,.779)
def ringlets(c):
 a=c.a
 print('HAIR • half profile',np.round(c.cm,4),a.j0('eye.L'),a.neck,flush=True)
 for s in [-1,1]:
  part(c,s)
  count=33
  for i in range(count):lock(c,s,i,341 if not c.small else 159,count)

