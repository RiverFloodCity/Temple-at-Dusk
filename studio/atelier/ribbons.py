"""Belt fittings for the scout. Each flap moves as an assembly, from its
own point of suspension. The lace, bindings and hide share one displacement
field. Save only ordinary editable shape keys. This module does not need a
cloth cache or any playback code in the shot.
"""
import math
import numpy as np
def ss(x,a,b):
 u=np.clip((x-a)/(b-a),0.,1.)
 return u*u*(3.-2.*u)
def hinge(v,y,z,angle):
 q=v.copy()
 c,s=np.cos(angle),np.sin(angle)
 x=(v[:,1]-y);h=(v[:,2]-z)
 q[:,1]=y+x*c+h*s
 q[:,2]=z+h*c-x*s
 return q
def shift(v,L,R,part,history=None):
 # Legs are posed in the frame of the belt. Angles are offsets to vertical.
 # Only the lifting leg needs to carry the lower edge.
 x,y,z=v.T
 act=np.radians(np.array([L,R]))
 lift=np.maximum(0.,act-.135)
 trail=np.maximum(0.,.071-act)
 def roll(side,a):
  p=.62+.38*ss(side*x,-.084,.064)
  return p*a
 if part in ('front','back'):
  back=part=='back'
  left,right=trail if back else lift
  u=roll(1.,left);w=roll(-1.,right)
  rad=(np.hypot(u-w,.028)+u+w)*.5-.014
  # Taper the two corners independently. Both bindings move with their seams.
  if back:
   a=-rad*1.146
   g=ss(z,.916,.865)
   out=hinge(v,.101,.911,a*g)
  else:
   a=rad*1.189
   g=ss(z,.904,.853)
   out=hinge(v,-.16,.903,a*g)
   out[:,1]-=.0033*g*ss(rad,.08,.26)
  return out
 if part=='saber':
  # The hilt can rotate on a swivel but it cannot bend.
  q=ss(L,14.8,32.8)
  res=hinge(v,-.128,.940,.193*q)
  h=res[:,2]-.940;u=res[:,0]-.183
  c=math.cos(.039*q);s=math.sin(.039*q)
  res[:,0]=.183+u*c-h*s
  res[:,2]=.940+h*c+u*s
  return res
 # One attachment per strip. The longer, outboard strip is held just
 # inside the weapon, the inner strip sits on the outside of the leg.
 left=part[0]=='l';outer=part[1]=='2'
 k=0 if left else 1
 sign=1 if left else -1
 hi=.932 if left else .926
 arc=lift[k]
 leave=trail[k]
 gain=ss(z,hi-.012,hi-.095)
 free=ss(z,.858,.582)
 arcgain=1.059 if outer else .941
 a=arc*arcgain
 if history is not None:
  # The cropped ends continue travelling a little beyond the knee.
  drag=np.radians(history[k])
  a+=free*((max(0.,drag-.135)*.96-arc)*.74-.266*max(.0,.071-drag))
 a-=.096*leave*free
 if left and outer:a=np.maximum(.023*free,a)
 u=hinge(v,-.125 if outer else -.138,hi-.01,gain*a)
 u[:,1]-=(.015 if outer else .006)*gain*ss(arc,.112,.317)*(1.-free)
 if left and outer:
  # The webbing under the scabbard runs forward of the activation collar.
  u[:,1]-=.0093*ss(z,.866,.768)
 u[:,0]+=sign*gain*(.0042*ss(arc,.082,.361)-.008*free)
 return u
def install(a):
 from atelier.ease import ease,skinning
 from lib.craft import sc
 if 'gusset' not in sc().get('Variant','').split('+'):return
 class Suspend:
  def __init__(self):
   self.members=[]
   self.legs=[]
   self.last=None
   for side in ('L','R'):
    self.legs.append((side,a.j0('lowerleg01.'+side)-a.j0('upperleg01.'+side)))
   for ob in a.co.objects:
    label=ob.name.split(' • ',1)[-1]
    part=None
    if label.startswith('Hip panel'):part=label.split(' • ')[1]
    elif label.startswith('Keeper'):part=''.join(label.split()[-2:]).lower()
    elif label.startswith('Weapon • Estuary'):part='saber'
    elif label.startswith('Field binding'):part='back' if label.endswith('.001') else 'front'
    if part:
     hook=ease(a,ob,0,None,None)
     self.members.append((part,hook))
   print('FITTING',[(k,h.o.name) for k,h in self.members],flush=True)
   assert len(self.members)==10
  def capture(self,f,D):
   inv=D['Base'].inverted()
   F={k:inv@D[k] for k in ['Base','Thigh.L','Thigh.R']}
   angles=[]
   for side,axis in self.legs:
    r=F['Thigh.'+side].to_3x3()@axis
    angles.append(math.degrees(math.atan2(-r.y,-r.z)))
   for part,hook in self.members:
    desired=shift(hook.v,*angles,part,self.last)
    if part[0] in 'lr':
     posed,rot=skinning(hook.n,hook.weights,F,hook.v)
     hook.frames[f]=(rot.transpose(0,2,1)@(desired-posed)[...,None])[:,:,0]
    else:hook.frames[f]=desired-hook.v
   self.last=np.asarray(angles) if self.last is None else .516*np.asarray(angles)+.484*self.last
  def set(self):
   for part,hook in self.members:hook.set()
 if not hasattr(a,'patterns'):a.patterns=[]
 a.patterns.append(Suspend())

