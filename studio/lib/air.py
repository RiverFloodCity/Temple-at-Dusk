"""Analytic, camera-relative aerial perspective for a city ~30 km wide."""
from lib.finish import *
class Air:
 def __init__(self,az=-35.6,alt=1.,state='gold',near=0,density=.00024,amp=1.0):
  self.v=sunvec(az,alt);self.state=state;self.near=near;self.density=density;self.amp=amp
  self.night=state in ('indigo','blue')
  self.schemes={
  'gold':[(.105,.067,.069),(.346,.145,.052),(.684,.26,.083),(1.26,.6,.249),(2.65,1.47,.64)],
  'peach':[(.10,.115,.157),(.44,.238,.201),(1.04,.48,.28),(1.72,.95,.535),(3.3,2.2,1.22)],
  'indigo':[(.033,.052,.11),(.101,.132,.215),(.24,.182,.259),(.472,.277,.211),(.638,.304,.201)],
  'blue':[(.017,.034,.097),(.05,.073,.177),(.113,.123,.153),(.147,.099,.156),(.249,.11,.118)]}
  self.cache={}
 def function(self,k=1.):
  if k in self.cache:return self.cache[k]
  group=db.node_groups.new('Aerial perspective • '+self.state+' '+str(k),'ShaderNodeTree')
  group.interface.new_socket(name='Subject',in_out='INPUT',socket_type='NodeSocketShader')
  group.interface.new_socket(name='Composite',in_out='OUTPUT',socket_type='NodeSocketShader')
  g=Graph(group);start=g.ns.new('NodeGroupInput');end=g.ns.new('NodeGroupOutput')
  geom=g.node('NewGeometry');p=geom.outputs['Position'];inc=geom.outputs['Incoming']
  dot=g.dot(inc,-self.v)
  # optical depth, biased by altitude and grazing angle
  dist=g.node('CameraData').outputs['View Distance']
  d=g.val('MAXIMUM',0,g.add(dist,-self.near))
  a=g.madd(dot,1.,0.,cl=True)
  z=g.xyz(p)[2]
  den=g.map(z,0,920,1.22,.72)
  if self.near>2000 and k>.5:
   # The arriving camera is in the same clear air pocket as the plateaux.
   den=g.mul(den,g.map(dist,5425,8290,.088,1.))
  tr=g.val('EXPONENT' ,g.mul(d,-self.density*k,den))
  # Mie forward scatter grows towards the last visible limb of the sun
  c=self.schemes[self.state]
  levels=(8.,50.,161.,700.)
  cols=times(c[0],self.amp)
  for i,pw in enumerate(levels):
   cols=g.mix(cols,times(c[i+1],self.amp),g.val('POWER',a,pw))
  if not self.night:
   vfac=g.map(g.xyz(inc)[2],.008,.155,1,.045)
  else:vfac=g.map(g.xyz(inc)[2],.02,.27,1,.26)
  if getattr(self,'rim',False):
   # A softer horizon on the sun-facing reverse. The ground must vanish
   # into a pool of reflected skylight long before the far plane.
   f=g.map(dist,1000,6200,0,1)
   blend0=g.map(g.xyz(inc)[2],.018,.456,.96,.154)
   vfac=g.add(vfac,g.mul(g.add(blend0,g.mul(vfac,-1)),f))
  sky=g.em(cols,vfac)
  dp=g.node('LightPath')
  fac=g.mul(g.val('SUBTRACT',1,tr),g.add(dp.outputs['Is Camera Ray'],dp.outputs['Is Glossy Ray']))
  sh=g.blend(fac,start.outputs[0],sky)
  if getattr(self,'strata',0):
   from lib.horizon import trace
   sh=trace(g,sh,p,inc,dist,a,dp,self.night,self.strata)
  if getattr(self,"loess",0):
   from lib.horizon import valley
   sh=valley(g,sh,p,inc,dist,a,dp,self.night,self.loess)
  if getattr(self,'mistin',0):
   from lib.horizon import relief
   sh=relief(g,sh,p,inc,dist,a,dp,self.night,self.mistin)
  if getattr(self,'tide',0):
   from sets.meridian import tide
   sh=tide(g,sh,p,inc,dist,dp,self.night,self.tide)
  if getattr(self,'harbour',0):
   from sets.slip import lowcloud
   sh=lowcloud(g,sh,p,inc,dist,dp,self.harbour)
  if getattr(self,'dapple',0):
   from sets.embankment import streetlight
   sh=streetlight(g,sh,p,dist,dp,self.dapple)
  g.set(end,0,sh);g.arrange(end);self.cache[k]=group
  return group
 def apply(self,m,k=1.):
  if m.get('air'):return m
  g=Graph(m.node_tree,False);o=next(n for n in g.ns if n.type=='OUTPUT_MATERIAL')
  base=o.inputs[0].links[0].from_socket
  op=g.node('Group',node_tree=self.function(k));g.set(op,0,base);g.set(o,0,op)
  g.arrange(o);m['air']=True;m.cycles.emission_sampling='NONE'
  return m
