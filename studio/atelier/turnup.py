"""Cloth allowance for breeches inside the narrow double tunics.
Cage rows run hip to ankle. Slack returns below the coat, so the knee
and the cuff entering the boot retain their outline and weight map.
"""
import numpy as np

def smooth(t,a,b):
 u=np.clip((t-a)/(b-a),0.,1.)
 return u*u*(3.-2.*u)

def trousers(ob,edition,stage='',fold=False,school=False):
 v=ob.data.vertices
 points=np.empty((len(v),3),'f')
 v.foreach_get('co',points.ravel())
 t=np.array([-.1,.02,.14,.2,.34,.52,.64,.72,.86,.94,.98,1.04,1.09,1.15,1.21,1.28,1.34,1.4,1.53,1.63,1.74])
 q=points.reshape(len(t),-1,3)
 center=q.mean(axis=1)
 d=q-center[:,None]
 quiet=.598 if edition==0 else .781
 r=1.-(1.-quiet)*smooth(t,.936,.252)
 # Hip bone origins are wider than the circumferential centre line of
 # the pressed cloth. Put the ease to the inside of each dart.
 u=smooth(t,.902,.143)
 r-=(.066 if edition!=20 else .024)*smooth(t,.028,.28)*smooth(t,.901,.615)
 if stage=='Pell':
  r-=.038*smooth(t,.24,.58)*smooth(t,.982,.714)
  if fold:r-=.096*smooth(t,.258,.55)*smooth(t,1.032,.762)
 if school and stage=='Rani':
  # The short pupil in the last file has a deep heel recovery.
  # Take in the fabric behind the front knee before the lining swings in.
  r-=.083*smooth(t,.244,.493)*smooth(t,1.034,.785)
 center[:,0]*=1.-.274*u
 center[:,1]-=.0041*u
 q[:,:,:2]=center[:,None,:2]+d[:,:,:2]*r[:,None,None]
 if stage in ('Rani','Kei','Milo'):
  # Curve the side seam inward under the double pleat. The elbow
  # compresses both layers here once the arm returns to the side.
  x=q[:,:,0]
  pinch=smooth(t,.622,.273)[:,None]*smooth(abs(x),.042,.078)
  x-=np.sign(x)*pinch*.00475
  if fold and stage=='Kei':
   # Curved yoke, with the dart ending above the quadriceps. Reduce
   # only the high, outer-facing part, behind the crossing of the belt.
   zone=smooth(t,.512,.147)[:,None]*smooth(abs(x),.034,.067)
   x-=np.sign(x)*.0035*zone
   q[:,:,1]-=.0023*zone*smooth(q[:,:,1],-.017,-.04)
 v.foreach_set('co',points.ravel())
 ob.data.update()
