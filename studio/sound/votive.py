"""A small source at the votive stand. Positions and intensity are from
studio/qa/tapers.py. State of the shared Foley stream is preserved through
the transition to the following scene, even when a tick is silent.
"""
import hashlib
from acoustics import HERE,FS,air,np,secs,shape,taper,time,slow,json
from spot import markers,project
def table():
 p=HERE/'motion'
 data=json.loads((p/'Tapers.json').read_bytes())
 assert data['tracking']==hashlib.sha256((p/'S14.npz').read_bytes()).hexdigest()
 q=markers(14)
 tracks=[project(q,np.array(h)) for h in data['position_m']]
 assert all(v[0].all() for v in tracks)
 power=np.array(data['luminous_power'])
 assert np.all(power>0) and power.shape==(144,3)
 return power,np.stack([t[3] for t in tracks],axis=1),np.stack([t[4] for t in tracks],axis=1)
def pulse(f,dev,j):
 # Find the steepest short rise of this flame around a chosen beat.
 i=round(f)-1
 d=dev[3:,j]-dev[:-3,j]
 a=max(0,i-7)
 b=min(len(d),i+4)
 k=a+int(np.argmax(d[a:b]))
 return k+2.5
def taper_sounds(stage,R):
 power,d,angle=table()
 dev=power/power.mean(axis=0)
 strength=power/d**2
 track=np.sum(angle*strength,axis=1)/np.sum(strength,axis=1)
 avg=(power/power.sum(axis=1,keepdims=True)*d).sum(axis=1)
 frames=np.arange(1,len(power)+1)
 t=secs(6.56);u=1.+(t-.247)*24.
 y=air(t,R,680,3370)*(.19+.11*slow(t,R,11.))
 a=np.interp(u,frames,track)
 # Flame flutter and inverse distance both modulate the hush.
 env=np.interp(u,frames,np.clip(1.+(dev.mean(axis=1)-1.)*3.6,.62,1.38)*avg.mean()/avg)
 stage.put(time(14)-.247+avg[0]/343.,y*taper(t,.89,.92)*env,-50.48,a,'cell',-11.17,'wicks')
 for k,f in enumerate((17,26.1,32.74,67.12,72,112,117.5)):
  t=secs(.198)
  w=air(t,R,600,9163)*shape(t,.00033,R.uniform(.004,.013))
  vol=R.uniform(-48.62,-41.69)
  j=min(2,int(R.uniform(0.,3.)))
  # Preserve the gap as the cushion settles and the robe moves.
  if k not in (0,2,4,6):continue
  j=(1,0,0,0,1,0,2)[k]
  f=pulse((15,0,38,0,80,0,118)[k],dev,j)
  vol=(-47.86,0.,-44.84,0.,-49.17,0.,-44.91)[k]
  D=np.interp(f,frames,d[:,j]);pan=np.interp(f,frames,angle[:,j])
  stage.put(time(14,f)+D/343.,w,vol,pan,'cell',-9.8,'small wax pop')
