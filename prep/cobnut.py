"""Prepare the supplied child head. Adaptation of mister dude, CC BY 4.0.
The body and three-finger rig are made separately. The two 32-edge
openings winding inside the head are socket rims, not the visible lids.
Fit the edge of each lid in a series of transverse sections.
"""
from players import *
import shutil
def sf(x,a,b):
 t=np.clip((x-a)/(b-a),0.,1.)
 return t*t*(3.-2.*t)
def cap(z,i,p):
 t=sf(z,i,p)
 return t
def make():
 z,inf=recent(67)
 assert inf['license']=='CC-BY-4.0'
 h=Surface(67,1);b=h.block(1)
 for k in (0,2):
  f='texture%02d.png'%k
  shutil.copyfile(SRC/'067'/f,PARTS/('Cobnut_'+f))
 # Broaden the temples, turn the high corners of both ears forwards.
 # The crown sits a handspan above the breastbone.
 p=(b['p']-[0.,-.4697,4.106])*np.array([76.6,73.1,77.16])
 f=b['f'];U=b['u']
 X,Y,Z=p.T;u=abs(X)
 ear=sf(u,59.,161.)
 p[:,1]-=15.*ear+6.*np.sin(ear*np.pi)
 p[:,2]+=4.*ear+1.83*np.sin(ear*np.pi)
 p[:,2]-=np.exp(-((u-55.)/31.)**2)*sf(Z,42.,-18.)*sf(Y,22.,-8.)*2.61
 p[:,1]-=np.exp(-((u-29.)/38.)**2)*sf(Y,18.,-11.)*sf(Z,49.,31.)*sf(Z,-45.,-18.)*1.37
 p[:,1]+=np.exp(-(u/7.9)**2-((Z+7.)/9.9)**2)*sf(Y,9.,-11.)*1.81
 p[:,2]+=np.exp(-(u/12.7)**2-((Z+7.)/7.9)**2)*sf(Y,9.,-11.)*2.31
 # Mask in normalised socket space. Retain the depth of the rim and
 # the wrinkle below it. A shallow slope from each inner to outer canthus.
 r=19.06
 origin=np.array([32.125,.52,-.833])
 X,Y,Z=p.T;u=abs(X)
 S=np.where(X>0,1.,-1.)
 C=np.array([S*origin[0],np.full(len(X),origin[1]),np.full(len(X),origin[2])]).T
 R=p-C
 x,y,q=R.T;l=abs(X)-origin[0]
 ycut=sf(y,8.,-8.)
 a=(u-origin[0])/19.1
 socket=sf(np.hypot(a,q/14.),1.64,1.)*sf(y,5.,-11.)
 # Give the iris a deep clear meniscus and overlap the lids. The
 # innermost return is hidden behind the cornea on open eyes.
 want=-np.sqrt(np.maximum(0.,(r+1.5)**2-l*l-q*q))
 p[:,1]+=socket*np.minimum(0.,want-y)
 # Simulate the curvature of the two lids as the brow drops.
 # Leave the tear duct visible on the outer edges of the blink.
 X,Y,Z=p.T
 low=-1.8+.87*(l/16.)**2-.087*l
 slit=q-low
 edge=np.clip(1.-(l/17.95)**2,0.,1.)**.59
 eyelock=sf(abs(l),21.,14.)*sf(y,9.,-5.)
 top=slit>0
 # Build the two folds, working in outer rim space.
 base=sf(slit,31.,12.)*sf(slit,-22.,-9.8)
 taper=sf(abs(l),19.2,14.8)
 raise0=sf(q,-14.,10.)
 upper=np.maximum(0.,12.08*edge)
 lower=np.maximum(0.,8.66*edge)
 def shut(w):
  out=p.copy()
  t0=low+(1.-w)*upper;t1=low-(1.-w)*lower
  delta=np.where(top,-w*(upper+1.21),w*(lower+1.36))
  shift=delta*base*sf(y,9.,-6.)*sf(abs(l),22.,14.)
  out[:,2]+=shift
  q0=out[:,2]-origin[2]
  visor=sf(abs(l),21.,15.)*sf(y,9.,-9.)*sf(abs(q0),22.,16.)
  diff=np.sqrt(np.maximum(0.,(r+1.92)**2-l*l-q0*q0))
  out[:,1]+=visor*np.minimum(0.,-diff-(out[:,1]-origin[1]))
  out[:,1]+=w*sf(abs(slit),9.,3.)*sf(y,0.,-8.)*1.15
  out[:,1]-=sf(abs(slit),19.,9.)*np.where(top,1.11,-.31)*w*visor
  return out
 E=sf(y,8.,-10.)
 brow=np.exp(-((u-26.)/19.)**2-((q-22.)/12.4)**2)*E
 wake=np.exp(-((u-31.)/15.)**2-((q-13.)/6.)**2)*E
 smile=np.exp(-((u-19.3)/10.4)**2-((q+25.)/14.)**2)*E
 nose=np.exp(-(u/7.)**2-((q+8.)/8.)**2)*E
 offset=np.array([0.,-46.,289.])
 d=dict(v=(p+offset)*.001,f=f,u=U,credits=z['credits'],centre=(origin+offset)*.001,r=r*.001,
        blink=(shut(1.)-p)*.001,wrap=(shut(.5)-.5*(shut(1.)+p))*.001,
        brow=np.c_[-1.02*S*brow,-1.3*brow,2.351*brow]*.001,
        wake=np.c_[.31*S*wake,-.821*wake,1.83*wake]*.001,
        smile=np.c_[1.47*S*smile,-.977*smile,2.41*smile]*.001,
        breath=np.c_[.877*S*nose,-.44*nose,.92*nose]*.001)
 # Remainder of the palms from the original for measurement of claws.
 B=h.block(0)
 x,y,z=B['p'].T
 for k in np.arange(1.34,2.75,.14):
  mask=(abs(z-k)<.071)&(x>1.19)
  if mask.sum():print('HAND',round(k,2),mask.sum(),np.r_[x[mask].min(),x[mask].max(),y[mask].min(),y[mask].max()].round(3))
 d.update(bodyp=B['p'],bodyu=B['u'],bodyf=B['f'])
 print('v',d['v'].min(0),d['v'].max(0),'eyes',origin+offset)
 np.savez_compressed(PARTS/'Cobnut.npz',**d)
if __name__=='__main__':make()

