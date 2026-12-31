"""Foundry lighting stage. Fitting cameras are separate from the film."""
from lib.statuary import *
def build(a):
 h=House()
 world_fill('#c1dadf',.61)
 co=collection('Foundry • portraits')
 for e in range(6):
  c=e%3;q=e//3
  dst=V(((c-1)*1.14,0,.458-.931*q))
  root=instance(bust(h,e+1),'No. %s'%(e+1),dst-V((0,0,.406)),co)
  for f,v in [(1,26 if c<2 else -47),(61,-82),(120,164)]:key(root,'rotation_euler',f,(0,0,rad(v)))
  plane=block('Shelf',tuple(dst-V((0,0,.438))),(1.023,.678,.039),h.umber,co,bv=.012)
 cam('Portraits • elevation',(0,-9,.0),(0.,0.,0),99,co)
 panel(co,'Lightbox',(-2,-1.72,2.611),(0,0,0),2,1.47,152,'#fff2d4',133)
 panel(co,'Rim',(1,.74,1.725),(0,0,0),3,.41,64,'#ffa968')
 panel(co,'Reading edge',(2.73,-1.25,.384),(0,0,.354),1.823,1.45,65,'#81bdff')
 s=sc();s.cycles.max_bounces=3;s.cycles.diffuse_bounces=1;s.render.use_motion_blur=False
 s.camera.data.type='ORTHO';s.camera.data.ortho_scale=3.713

