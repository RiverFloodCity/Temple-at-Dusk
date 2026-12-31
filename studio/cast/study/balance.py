"""Follow the neck aperture, with damped lag in the distal tips.
Never change the cap, the markings or the outline above the roots.
One fitting, one lag, three pressure responses, a matrix of independent
tilt responses. All deltas act on the original topology."""
import numpy as np
def s(x,a,b):
 v=np.clip((x-a)/(b-a),0.,1.)
 return v*v*(3.-2.*v)
def modes(p):
 x,y,z=p.T
 front=s(y,130.,88.)
 left=s(x,-22.,22.)
 brace=np.zeros_like(p)
 sail=np.zeros_like(p)
 feel={}
 v=-z
 low=s(v,132.,211.)
 lift=s(v,90.,208.)
 for k,q in [('L',front*left),('R',front*(1.-left)),('Back',1.-front)]:
  if k=='Back':
   heading=np.tile([0.,1.,0.],(len(x),1))
   basic=s(v,51.,152.)
   up=lift*19.
   base=[32.,18.]
   amount=np.array([19.,4.,27.])
  else:
   si=1. if k=='L' else -1.
   heading=np.tile([si*.198,-.98,0.],(len(x),1))
   basic=s(v,49.,148.)*(1.-.766*s(v,120.,204.))
   up=lift*9.
   base=[21.,5.]
   amount=np.array([15.,19.,15.])
  primary=basic*q
  tip=low*q
  swing=heading[:,[1,0,2]]*[-1.,1.,1.]
  brace+=(primary*base[0]+tip*base[1])[:,None]*heading+q[:,None]*up[:,None]*[0.,0.,1.]
  sail+=tip[:,None]*swing*14.
  feel[k]=(amount[0]*primary+tip*amount[1])[:,None]*heading+q[:,None]*(s(v,76.,151.) if k=='Back' else lift)[:,None]*[0.,0.,amount[2]]
 yield 'Facing',brace
 yield 'Drift',sail
 for k,a in feel.items():yield 'Rest on cloth   '+k,a
 # Fixed modes for damped counter rotation of the hanging portion.
 m=(p+brace-[0.,74.,-40.])*s(v,56.,145.)[:,None]
 for i in range(3):
  for j in range(3):
   off=np.zeros_like(p);off[:,i]=m[:,j]
   yield 'Tilt   '+'XYZ'[i]+'XYZ'[j],off
def apply(o,rig,pole,sub,choice):
 from .hinge import key,point
 from pathlib import Path
 import json
 p=point(o,pole);p[:,1]+=21.9
 motion=json.loads((Path(__file__).parent/'balance.json').read_bytes())
 track=motion.get(sub,{})
 for k,a in modes(p):
  mode=None if k=='Facing' else track.get(k,[])
  key(o,'Lekku   /   '+k,a,mode)

