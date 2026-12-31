"""Dress the free ends at the shoulder. Offsets are applied after the
actor's own gravity and inertia keys, on the same original topology.
The rest of the head remains rigidly registered to the eyes."""
import numpy as np
def ease(x,a,b):
 v=np.clip((x-a)/(b-a),0.,1.)
 return v*v*(3.-2.*v)
def response(name,p,ratio):
 x,y,z=p.T
 v=-z
 if name=='Eran':
  # Short hanks at the nape fan out over the gorget.
  v=ratio*v-17.6
  low=ease(v,34.,165.)*ease(y,44.,106.)
  slope=np.column_stack((x*.076,(y-56.)*.085,np.full(len(x),48.5)))
  yield 'Nape',slope*low[:,None]
  return
 from .balance import modes
 a=p.copy()
 a[:,1]+=21.9
 a=p+next(modes(a))[1]
 front=ease(y,101.,68.)
 left=ease(x,-19.,19.)
 # The free ends lag behind the turn of the cranium. A rotation is
 # fitted across the length, by the sine and cosine modes at each end.
 anchor=np.column_stack((a[:,0],a[:,1]-54.,np.zeros(len(x))))
 tangent=np.column_stack((-anchor[:,1],anchor[:,0],np.zeros(len(x))))
 t=ease(v,43.,211.)**.884
 for n,op in enumerate((tangent,anchor,tangent,anchor)):
  yield 'Slip '+str(n+1),op*t[:,None]**(n+1)*ratio
 for title,side,w in [('Left',1.,front*left),('Right',-1.,front*(1.-left)),('Rear',0.,1.-front)]:
  # A shoulder takes the weight at the inside curve, not at the very tip.
  lift=ease(v,44.,117.)*(1.-.75*ease(v,102.,155.))
  tip=ease(v,84.,188.)
  f=ease(v,60.,143.)
  if side!=0.:
   pad=np.c_[side*lift*23.6,-f*10.,lift*18.0+f*4.6]
   wave=np.c_[side*(7.*f+lift*8.),-f*12.-tip*10.,f*11.+lift*18.+tip*8.]
  else:
   pad=np.c_[np.zeros(len(x)),lift*23.,lift*17.+f*6.]
   wave=np.c_[np.zeros(len(x)),f*18.+tip*12.+lift*8.,f*11.+lift*30.+tip*24.]
  yield 'Seat '+title,pad*w[:,None]
  yield 'Spring '+title,wave*w[:,None]
