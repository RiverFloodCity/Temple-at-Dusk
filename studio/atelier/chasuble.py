"""Shaped shoulder leaves. Each leaf is held by the shoulder seam and
can glide over either sleeve. Polar pressure chart in fitted chest space."""
from atelier.cutter import *
from atelier.ease import sf,skinning,ease
class saddle(ease):
 def capture(self,f,D):
  N,src,radial,start,axis,ang=self.aux
  C=D['Chest'].inverted()
  H=self.a.H;ko=self.sign
  pad=.00492
  # Cast from the armpit. Grid stores the greatest radius, hence the
  # shoulder resolves against sleeve, armhole and rear bodice in one pull.
  tmax,imax=139,69
  dt=.038;dx=.00267
  def coord(x):
   u,v=x[:,1]-start[1],x[:,2]-start[2]
   return np.clip(((x[:,0]*ko-.014)/dx).astype(int),2,imax-3),np.clip(((np.arctan2(u,v)+2.488)/dt).astype(int),3,tmax-4),np.hypot(u,v)
  catch=np.full((imax,tmax),.0)
  for geom,cols in src:
   forward={k:C@D[k] for k in geom.n}
   x,r=skinning(geom.n,geom.weights,forward,geom.v)
   grid=x.reshape(-1,cols,3)/H
   grid=grid[:12] if 'bishop' in geom.o.name else grid[-83:]
   grid=np.concatenate([grid,.5*(grid[1:]+grid[:-1])],axis=0)
   g=np.concatenate([grid,.5*(grid[:,1:]+grid[:,:-1])],axis=1).reshape(-1,3)
   x=g[(g[:,0]*ko>.014)&(g[:,2]>.661)&(g[:,0]*ko<.213)]
   r,t,h=coord(x)
   np.maximum.at(catch,(r,t),h)
  for _ in range(10):
   q=catch
   bound=np.maximum(np.maximum(np.r_[q[:1],q[:-1]],np.r_[q[1:],q[-1:]])-.00149,np.maximum(np.c_[q[:,:1],q[:,:-1]],np.c_[q[:,1:],q[:,-1:]])-.00211)
   catch=np.maximum(bound,catch)
  x=self.v/H
  i,k,h=coord(x)
  w=axis
  r=(catch[i,k]+pad-h).reshape(w.shape)
  r=np.maximum(0.,r)*sf(w,.0,.121)*sf(abs(ang),2.37,1.91)
  for _ in range(25):
   a=.313*(np.c_[r[:,:1],r[:,:-1]]+np.c_[r[:,1:],r[:,-1:]])+.187*(np.r_[r[:1],r[:-1]]+np.r_[r[1:],r[-1:]])
   r=np.maximum(r,.991*a)
  for _ in range(15):
   r=.328*(np.c_[r[:,:1],r[:,:-1]]+np.c_[r[:,1:],r[:,-1:]])+.172*(np.r_[r[:1],r[:-1]]+np.r_[r[1:],r[-1:]])
  r*=sf(abs(ang),2.248,1.426)*sf(w,.001,.167)
  self.frames[f]=radial*r.ravel()[:,None]*H

def leaves(a):
 n=32 if a.lod==0 else 27
 arr=np.r_[.0,.012,np.linspace(.027,.969,n-4),.987,1.]
 w,th=np.meshgrid(arr,np.linspace(-2.296,2.261,91 if a.lod==0 else 69))
 Z=.724+a.bodice.d
 cen=(.0,-.012,Z)
 st=np.sin(th);ct=np.cos(th)
 tow=sf(abs(th),.811,2.322)
 for si,S in SIDES:
  q=th+si*.026
  fold=(.00261*np.sin(10.24*w+1.367*q)+.00246*np.sin(19*w-.61*q)+.00187*np.sin(5.344*q+.37*w))
  fold+=.00236*np.exp(-((w-.94)/.042)**2)+.00167*np.exp(-((w-.05)/.036)**2)
  rd=.095+.0123*ct-.0218*w+.005*np.sin(th-.31)-.012*tow-.041*sf(abs(th),1.687,2.264)
  rd+=fold-.014*sf(w,.18,.01)
  x=si*(.052+.0934*sf(w,-.183,1.12)+(.0569-.1097*w)*tow+.00407*np.sin(3.*q-.276))
  x+=si*(.008+.0026*np.cos(3.83*q))*sf(w,.693,1.)*(1.-tow)
  h=rd+.00174*np.sin(17.*th-.44*w)*sf(w,.0,.388)
  rows=np.stack((x,cen[1]+h*st,cen[2]+h*ct),axis=-1)*a.H
  radial=np.stack((np.zeros_like(x),st,ct),axis=-1).reshape(-1,3)
  ob=surfaceloft(a,'Robes • shoulder leaf '+S,list(rows),[a.mantle,a.band,a.shadow],bone='Chest',thick=.00477,rev=si<0,sections=lambda i,j:2 if j==n-3 else 1 if j in (1,n-4,n-2) else 0)
  src=[]
  for o in a.co.objects:
   if 'Robes • draped' in o.name:cnt=a.silk_width
   elif 'Robes • bishop sleeve '+S in o.name:cnt=a.bishop_width
   else:continue
   src.append((ease(a,o,si,None,None),cnt))
  if not hasattr(a,'patterns'):a.patterns=[]
  a.patterns.append(saddle(a,ob,si,(n,src,radial,cen,w,th),None))
