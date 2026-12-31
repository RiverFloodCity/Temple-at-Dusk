"""Level floor. Synchronized heel roll, sole clearance and forward travel.
Phase 0 is heel strike. Phase 1 is the other heel strike. Phase 2 repeats.
The artist's keys below are values and tangents on the actor's stride,
fitted against velocities of the pelvis, knee and ankle on several rigs.
Endpoint tangents allow either foot to hold at a fixed floor position.
"""
from bisect import bisect_right
def spline(table,t):
 if t<=table[0][0]:return table[0][1]
 if t>=table[-1][0]:return table[-1][1]
 i=bisect_right(table,(t,float('inf')))
 a,x,dx=table[i-1];b,y,dy=table[i]
 q=(t-a)/(b-a);p=1.-q
 return x+(y-x)*q*q*(3.-2.*q)+(b-a)*p*q*(p*dx-q*dy)
ANGLE=(
 (0.,-9.7,0.),(.203,0.,0.),
 (.811,0.,0.),(.913,2.35182,45.2049),(1.027,10.0022,87.1778),
 (1.137,21.4415,120.031),(1.234,31.8625,68.7818),(1.37,31.2977,-59.3044),
 (1.509,18.9217,-110.305),(1.628,6.39116,-84.322),(1.728,.650364,-34.6288),
 (1.822,-1.67435,-22.4608),(1.912,-5.04608,-62.3397),(2.,-9.7,0.))
PROGRESSION=(
 (1.148,0.,0.),(1.228,.017213,.483759),(1.351,.127583,1.22931),
 (1.51,.366595,1.72731),(1.668,.654296,1.83487),(1.801,.871581,1.28666),
 (1.926,.980222,.497389),(2.,1.,0.))
CLEARANCE=(
 (1.148,.0,.0),(1.228,.00307,.0591289),(1.351,.00928094,.0284118),
 (1.51,.00914662,-.0134239),(1.668,.00891227,.0183257),(1.801,.0112264,-.00775086),
 (1.926,.00492319,-.0893707),(2.,0.,0.))
# Fitted to the articulated boot and moving pelvis together. This second
# profile lengthens the loading response at the heel on a level surface.
LEVEL_ANGLE=(
 (0.,-10.65004,0.),(.262,0.,0.),(.811,0.,0.),
 (.913,2.836087,47.71285),(1.027,10.18056,84.42542),
 (1.137,21.016593,104.20638),(1.234,28.765998,33.63166),
 (1.37,24.17624,-72.88369),(1.509,12.887924,-86.73402),
 (1.628,3.826107,-52.65332),(1.728,.139621,-35.88334),
 (1.822,-3.823508,-41.72029),(1.912,-7.53457,-47.11581),(2.,-10.65004,0.))
LEVEL_TRAVEL=(
 (1.148,0.,0.),(1.228,.0155678,.4836832),(1.351,.1350025,1.3559286),
 (1.51,.394437,1.8179514),(1.668,.6827971,1.7430582),(1.801,.8843315,1.2038209),
 (1.926,.9861328,.4070079),(2.,1.,0.))
LEVEL_AIR=(
 (1.148,0.,0.),(1.228,.0042783,.0730906),(1.351,.0098647,.0119905),
 (1.51,.0074616,-.0186749),(1.668,.0063447,-.0037133),
 (1.801,.0062722,.0099123),(1.926,.0048715,-.0701203),(2.,0.,0.))
def shoe(t,prior,delta,weighted=False):
 u=spline(LEVEL_TRAVEL if weighted else PROGRESSION,t)
 h=spline(LEVEL_AIR if weighted else CLEARANCE,t)
 # Do not drag the toe while leaving the ground at very short strides.
 # At either end of the swing, let the air gap open first.
 if h<.00346 and (u<.052 or u>.948):
  r=max(0.,h/.00346)
  r=r*r*(3.-2.*r)
  u=u*r if u<.5 else 1.-(1.-u)*r
 pitch=spline(LEVEL_ANGLE if weighted else ANGLE,t)
 return pitch*(prior if t<.45 else delta),h*delta,u

def transfer(heights,period,anchor=0.,relief=1.):
 """Solve for weight transfer over the step, allowing both feet to plant.
 heights are per-frame upper bounds determined by the two leg lengths.
 Only vertical hip position is changed. Keep the foot anchors, horizontal
 path, head turns, hand beats, gait phase and shoulder rotation untouched.
 Smooth the pre-contact dip and release with bounded second and third
 differences. One unit of time is one frame at 24 fps.
 """
 import numpy as np
 upper=np.array(heights,'d')
 v=np.clip(period/13.,.77,1.14)
 k2=4.87*v**4*relief;k3=4.41*v**6*relief
 mu=1./(1.+16.*k2+64.*k3)
 beta=(1.-mu**.5)/(1.+mu**.5)
 target=upper+anchor
 x=upper.copy();y=upper.copy()
 for i in range(208):
  dd=y[2:]+y[:-2]-2.*y[1:-1]
  ddd=dd[1:]-dd[:-1]
  dd*=k2
  dd[1:]+=k3*ddd;dd[:-1]-=k3*ddd
  g=y-target
  g[:-2]+=dd;g[2:]+=dd;g[1:-1]-=2.*dd
  z=np.minimum(y-mu*g,upper)
  y=z+beta*(z-x);x=z
 return x

