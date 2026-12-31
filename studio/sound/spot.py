"""Position the smaller practical sounds in the same space as the visible bodies.
The source is attached to the performance marker during the sound. The mic
sits on the animated camera. A short, softened falloff leaves the diffuse
room audible when the nearer transients recede, particularly overhead.
"""
from acoustics import FS, time, lru_cache, np
from floor import shots,project

@lru_cache(None)
def markers(n):
 with shots(n) as z:return {key:z[key] for key in ('names','xyz','cam','focal','transit','ships','shift') if key in z}
@lru_cache(None)
def track(n,who,bone):
 q=markers(n)
 if who.startswith('@'):
  p=q['transit'][list(q['ships']).index(who[1:])]
 else:
  joints=q['xyz'][list(q['names']).index(who)]
  if isinstance(bone,tuple):p=joints[:,bone,:].mean(axis=1)
  else:p=joints[:,bone]
 _,_,_,dist,pan=project(q,p)
 return dist,pan

def sound(stage,n,f,who,bone,y,vol,room,wet,label,near=2.85,roll=12.,lp=10300.):
 dist,pan=track(n,who,bone)
 clock=f-1+np.arange(len(y),dtype='f')*(24./FS)
 frames=np.arange(len(pan))
 a=np.interp(clock,frames,pan)
 d=float(np.interp(clock[0]+.36*(clock[-1]-clock[0]),frames,dist))
 loss=float(np.clip(roll*np.log10(max(d,near)/near),0.,13.8))
 direct=vol-loss
 stage.put(time(n,f)+d/343.,y,direct,a,room,min(-1.45,wet+loss*.64),label,
           lp=max(2760.,lp/(1.+.048*max(0.,d-near))))

