"""The supplied single mesh includes the eyes and the eyelids. Use its
authored blend shapes, with a reversible join to the dress under the hood."""
import numpy as np
from .hinge import point,smooth,key,drift,curve
from .lid import tracks
def fit(s,o,rig,pole):
 x,y,z=point(o,pole).T
 # The bottom edge runs on a diagonal from the throat up to the nape.
 edge=-151.36+.418*(y-30.56)
 w=smooth(z-edge,43.,1.5)*smooth(z,-92.,-108.)*smooth(y,8.,21.)
 delta=w[:,None]*np.c_[-.121*x,11.1-.166*(y-73.),-217.-edge]
 key(o,'Costume   /   rim under the cowl',delta)
 drift(o,rig,.938*w)
 cues=tracks(s,s.objects['Vela • Head / Vela'])
 if not cues:return
 keys=o.data.shape_keys.key_blocks
 blink=np.clip(cues['blink'],0.,1.)
 for side,weight in [('L',1.),('R',.807)]:
  curve(keys['EyeBlink_'+side],blink)
  curve(keys['EyeSquint_'+side],.31*cues['squint']*(1.-blink))
  curve(keys['BrowsU_'+side],.233*weight*cues['brow'])
  curve(keys['MouthSmile_'+side],.356*weight*cues['smile'])
 curve(keys['JawOpen'],.078*cues['part'])

