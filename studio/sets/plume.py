"""Short, optically thin blue lobes at a T-6 thrust collar. No screen sprites.
They're evaluated on the curved outer boundary of the exhaust, from the
rounded lip out to a faint point. Hold the emitting aperture inside the lip.
"""
from lib.finish import *
def gas(mid=False):
 m,g=startmat('Stream / '+('inner' if mid else 'fringe'),'#b9e3ff',.79)
 uv=g.node('TexCoord').outputs['Generated']
 u=g.xyz(uv)[1]
 gate=g.map(u,.014,.974,.99,0.)
 n=g.node('NewGeometry').outputs
 front=g.map(n['Backfacing'],.16,.67,1.,0.)
 align=g.val('ABSOLUTE',g.dot(n['Normal'],n['Incoming']))
 edge=g.map(align,.09,.92,0.,1.)
 c=g.ramp(u,[(0.,'#c5f5ff'),(.27,'#7ac9ff'),(.63,'#3782ef'),(1.,'#255fc1')]) if mid else '#308cfe'
 w=g.mul(13.3 if mid else 1.57,front,edge,g.val('POWER',gate,1.66 if mid else 2.86))
 glow=g.wire(g.node('Emission'),c,w)
 g.result(g.wire(g.node('AddShader'),g.node('BsdfTransparent'),glow))
 return m
def outlet(source,air):
 def coat(name,c,metal=.58,rough=.34):return mat(name,c,rough,metal)
 deep=coat('Slip • vanes','#2f2c32');rim=coat('Slip • end cap','#827865',.82,.204)
 live=emit('Slip • interior','#4e9cf2',3.86)
 core=emit('Slip • iris','#abe2ff',10.98)
 if air:
  for item in (core,live,rim,deep):air.apply(item)
 a=Batch('Slip • retaining collars',source,bv=.009)
 j=Batch('Slip • jet cores',source)
 h=Batch('Slip • cooling mantle',source)
 inner=gas(True);edge=gas(False)
 for i,x in enumerate([2.839,-2.796,-.029]):
  # All three motors remain horizontal between the two banking positions.
  z=12.765
  base=(x,0.,z)
  with a.xf(base,(-pi/2.,0.,0.)),j.xf(base,(-pi/2.,0.,0.)),h.xf(base,(-pi/2.,0.,0.)):
   a.lathe((0,0,0),[(.896,9.917),(1.033,10.129),(.951,10.278),(.892,10.573),(.89,10.701),(.743,10.777),(.722,10.616),(.636,10.408)],[deep,rim,deep,rim,deep,rim,deep],48,True,False)
   a.band((.0,.0,10.468),.53,.733,.073,live,48)
   a.cyl((.0,.0,10.429),.576,.044,core,48)
   for k in range(18):
    with a.xf(r=k*tau/18.):
     a.block((.907,.0,10.467),(.047,.11,.325),deep)
   length=[2.43,2.794,2.586][i]
   j.lathe((0.,0.,10.471),[(.531,0.),(.646,.207),(.6,.631),(.424,1.331),(.014,length)],inner,44,True,False)
   h.lathe((0.,0.,10.707),[(.703,0.),(.89,.343),(.992,.807),(.767,1.831),(.09,length+.676)],edge,44,True,False)
 a.finish()
 for part in (h.finish(),j.finish()):
  part.visible_shadow=False
  part.visible_diffuse=False
  part.visible_transmission=False
  part.visible_glossy=False

