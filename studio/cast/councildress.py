"""A seated cut. The hanging cloth spans two separate knees, falls in front
of the boots and turns back to the upholstered lip. All coordinates in metres.
"""
from cast.seated import *

def ramp(x,a,b):
 t=np.clip((x-a)/(b-a),0.,1.)
 return t*t*(3.-2.*t)

def ease(x,sections):
 # Hermite interpolation for a family of adjacent meridians.
 u=np.array([p[0] for p in sections])
 val=np.stack(np.broadcast_arrays(*(y for _,y in sections),x)[:-1])
 i=np.clip(np.searchsorted(u,x)-1,0,len(u)-2)
 w=u[i+1]-u[i];a=np.clip((x-u[i])/w,0.,1.)
 j0=np.maximum(0,i-1);j1=np.minimum(len(u)-1,i+2)
 def p(k):return np.take_along_axis(val,k[None],axis=0)[0]
 v0=p(i);v1=p(i+1)
 m0=(v1-p(j0))*w/(u[i+1]-u[j0]);m1=(p(j1)-v0)*w/(u[j1]-u[i])
 return (1+2*a)*(1-a)**2*v0+(3-2*a)*a**2*v1+a*(1-a)*((1-a)*m0-a*m1)

def bell(x):return np.exp(-x*x)

class Pattern:
 def __init__(self,a,seat):
  self.a=a;self.seat=seat
  self.smooth='slipper' in sc().get('Variant','').split('+')
  self.quiet='quietfold' in sc().get('Variant','').split('+')
  self.sheaf='sheaf' in sc().get('Variant','').split('+')
  self.kr,self.kl=a.anchors['Knee.R'],a.anchors['Knee.L']
  self.ar,self.al=a.anchors['Boot.R'],a.anchors['Boot.L']
  self.deep=a.edition in (6,7) or a.suit in ('elder','chair','iris','archive','tutor','ochre')
  self.z0=a.bodice.mid*a.H+a.rest_offset.z
  self.hem=(.11+.036*sin(2.6*seat)) if self.deep else (.281+.037*cos(3.46*seat))
  if self.sheaf:self.hem+=.032 if self.deep else .0
  self.start=min(.223,.093*a.H*a.part.bulk)
 def point(self,s,t,layer):
  s,t=np.broadcast_arrays(s,t)
  i=self.seat;b=.071+i*.829
  r=np.abs(s)
  q=ramp(s,-.475,.475)
  xk=np.where(s>0,self.kl.x,-self.kr.x)
  xa=np.where(s>0,self.al.x,-self.ar.x)
  # Crown, fold and ankle on the two sides are independent.
  yk=-self.kr.y*(1-q)-self.kl.y*q
  ya=-self.ar.y*(1-q)-self.al.y*q
  zk=self.kr.z*(1-q)+self.kl.z*q
  e=np.where(s>0,1.,-1.)
  H=self.a.H;z0=self.z0;start=self.start
  side=ramp(r,.713,.994)
  face=1.-ramp(r,.746,.985)
  low=ramp(t,.369,1.006)
  top=ramp(t,.0,.124)*ramp(t,.464,.194)
  slope=ramp(t,.226,.409)
  # The lap has a long, quiet stretch over the patella. The weight
  # channels into a central crease, then two falling folds at the sides.
  valley=s+.037*np.cos(6*t+2.6*b)+.049*np.sin(i*1.77)
  trough=bell(valley/(.212+.038*np.sin(6*t)))
  pull=bell((r-.525)/.187)
  check=(1.-.896*pull*bell((t-.284)/.223))
  zhem=self.hem+.012*np.sin(8*s+b)+.0173*np.cos(4.26*s-b)+.031*side+.009*e*pull
  if self.smooth:
   even=ramp(r,.821,.962)
   zhem=zhem*(1.-even)+(self.hem+.02+.009*np.cos(i+e))*even
  z1=zk+.088+.012*pull
  A=.017+.096*H*self.a.part.bulk
  f0=A-.023
  d=(xk+.106)*(1.-low)+(xa+.112)*low
  d=np.maximum(.216,d)
  # There is no return under the seat. Ease in at the rail on either
  # side, with the outside hem escaping below the hand rest.
  y=ease(t,[(0,f0),(.055,f0+.035),(.157,(yk+f0)*.5+.046),(.246,yk+.006),
   (.303,yk+.055),(.366,yk+.099),(.418,yk+.111),(.601,yk*.64+ya*.36+.121),
   (.796,yk*.29+ya*.71+.135),(1.03,ya+.164)])
  z=ease(t,[(0,z0+.014),(.043,z0-.024),(.126,(z1+z0)*.5-.009),(.215,z1+.006),
   (.295,z1-.016),(.36,zk+.043),(.417,zk-.008),(.656,zk*.59+zhem*.41),
   (.841,zk*.255+zhem*.745),(1,zhem)])
  # Soft hand-set creases, extents track the separation of the knees.
  tuck=.031*bell((valley-.201-.044*np.sin(9.*t+b))/.082)*bell((t-.514)/.364)
  lip=.021*bell((valley+.21-.037*np.cos(11.*t-b))/.071)*bell((t-.48)/.365)
  flow=t+.114*valley+.018*np.cos(9*s+i)
  diagonal=(.012*bell((flow-.17)/.026)-.0098*bell((flow-.203)/.019))*bell((s+.14)/.672)
  diagonal+=.016*bell((flow-.291)/.024)*bell((s-.41)/.27)
  crease=.011*np.sin(15*s+2.7*t+.77*np.sin(6*s-3*t)+b)
  crease+=.0059*np.sin(29*s-3*t+.98*np.sin(13*s+t)+b*.62)
  crease+=.0026*np.cos(54*s+3*t+.886*np.sin(6*s+8*t-b))
  crease+=.0017*np.sin(83*t-4*s+2.9*np.cos(7*s+3*t+b))*bell((t-.128)/.392)
  crease+=.0038*np.cos(28*t+16*s+1.7*np.cos(8*s-3.4*t+b))*ramp(t,.35,.8)
  wrinkle=(crease*check+diagonal)*ramp(t,.016,.164)+lip+tuck
  y+=((wrinkle-.039*trough)*slope-.029*r**4*ramp(t,0,.17))
  z+=(wrinkle-.042*trough+.005*pull)*top
  # A lead crease cuts obliquely from outside knee to inside calf.
  y+=.019*bell((t+.41*r-.683)/.051)*bell((s+.44)/.387)
  y-=.009*bell((t+.42*r-.729)/.034)*bell((s+.44)/.364)
  if self.sheaf:
   # Relieve the boot tops. Keep space for the stiff toe below the hem.
   y+=.034*ramp(t,.19,.434)+.012*ramp(t,.6,1.)
   z-=.013*ramp(t,.046,.135)*ramp(t,.42,.302)
  yside=ease(t,[(0,.014),(.12,.061),(.24,.164),(.328,.224),(.429,.286),(.63,.323),(1.,ya-.095)])
  zside=ease(t,[(0,z0+.014),(.09,z0-.053),(.189,.508),(.295,.473),(.36,.462),(.414,.447),(.502,.363),(.659,.319),(1.,zhem)])
  if not self.deep:
   zside=ease(t,[(0,z0+.014),(.09,z0-.061),(.22,.484),(.36,.462),(.44,.443),(.617,.39),(1.,zhem)])
  if self.sheaf:
   side=ramp(r,.804,1.02)
   yside-=.039*bell((t-.28)/.152)
   zside-=.027*bell((t-.327)/.069)
   zside+=.009*bell((t-.417)/.039)
  if self.smooth:
   # Ease into the side seam without a high-curvature ridge. The cloth
   # accelerates down the outside leg after running along the lip.
   u=np.clip((r-.651)/.367,0.,1.)
   side=u**4*(35.+u*(-84.+u*(70.-20.*u)))
   yside=ease(t,[(0.,.015),(.146,.07),(.23,.114),(.327,.181),(.413,.28),(.568,.327),(.743,.344),(1.,.405+.231*(ya-.534))])
   zside=ease(t,[(0.,z0+.014),(.106,z0-.069),(.223,.48),(.309,.448),(.359,.445),(.412,.435),(.544,.418-.151*(.418-zhem)),(.726,.418-.449*(.418-zhem)),(1.,zhem)])
   if 'tailored' in sc().get('Variant','').split('+'):
    # Contact with the lip, measured on the subdivided and depressed leather.
    crush=[3.23,4.2,6.47,5.97,0.,3.49,3.99,6.31,0.,5.67,2.84,3.45][i]
    zside-=.001*crush*bell((t-.315)/.079)
   # Keep the warp tension over the change in slope. Put the deep
   # crease inside the knees, away from the welted outer edge.
   smoothside=ramp(r,.531,.784)
   z-=smoothside*wrinkle*top*.94
   y-=smoothside*wrinkle*slope*.76
  y=y*(1-side)+yside*side
  z=z*(1-side)+zside*side
  wx=start*(1-ramp(t,.0,.194))+d*ramp(t,.0,.194)
  # An oblique double pleat over the lateral hamstring. The fold is
  # shallow next to the arm, then draws out to its full width below it.
  x=wx*np.sin(s*1.225)/sin(1.225)
  x+=e*ramp(r,.586,.982)*(.017*np.cos(34*t+4.63*s-i)+.006*np.sin(58*t+9*s+2*b))*bell((t-.287)/.295)
  x+=crease*r*ramp(t,.238,.778)*.597
  limit=.222+.069*ramp(y,.365,.556)
  x=e*np.minimum(np.abs(x),limit)-e*.004*side*np.cos(19*t+2.2*r)
  # Turn the waist behind the belt. Spacing follows the cloth normal
  # as it rolls from the horizontal lap to the vertical pleat.
  inf=ramp(t,0,.119)
  y-=.025*r**2*(1.-inf)
  if self.sheaf:
   # The warp runs from the waist to the outside hem. Do not pinch
   # several meridians into one when the knees reach the rail.
   flare=.234+.009*sin(i*1.62)
   width=start+(flare-start)*ramp(t,.006,.18)
   width+=.0045*np.sin(33*t-b)*ramp(t,.221,.342)
   width-=.0016*np.cos(26*t+b)
   width+=.0068*ramp(t,.547,.995)
   if self.quiet:
    width=.238+.0021*sin(1.147*i)
    width=start+(width-start)*ramp(t,.0,.173)+.0027*ramp(t,.495,.952)
   x=s*(1.+.207*(1.-s**2))*width
   x+=layer*e*.0096*ramp(r,.586,.936)*(.78+.22*np.sin(7*t))
   x+=e*(.00021 if self.quiet else .00186)*ramp(r,.684,1.)*np.sin(23*t+7.*s-b)
   x-=(.00021 if self.quiet else .0041)*e*ramp(r,.744,.923)*bell((t-.39)/.11)
   if self.quiet:
    # Stretch from knee to hem, without ridges at the turn below the scroll.
    y+=.009*bell((r-.778)/.157)*ramp(t,.156,.417)
    y+=.0047*bell((t-.362)/.056)*ramp(r,.77,.993)
   k=layer*.00982*(1.+.119*np.sin(t*8-2.*s+b))
   y+=k*(.49+.51*slope)*(1.-.84*side)
   z+=k*(1.08-.93*slope)*(1.-.51*side)
   return np.stack((x,-y,z),axis=-1)
  gap=layer*(.00712+.00132*np.sin(5*t+3.46*s+1.4*b))
  x+=gap*e*ramp(r,.621,.911)
  y+=gap*(.18+.82*slope)*(1.-side)
  z+=gap*(1.-slope)*(1.-.824*side)
  return np.stack((x,-y,z),axis=-1)

def dress_lap(a,i):
 pat=Pattern(a,i);hi=a.lod<2
 rows=84 if hi else 41
 width=147 if hi else 75
 # Fewer separate panels on the most distant seats.
 def piece(label,pts,ma,sel,stitch=True):
  pressed(a,'Fall • '+label,pts,ma,sel,False,thick=.00143 if pat.smooth else .00236)
  if hi and stitch:
   embroidery(a,'Fall • edge seam',[[V(x) for x in pts[-3]]],0,a.band if a.formal else a.trim,.00083,False)
 T=np.linspace(0,1,rows)[:,None];S=np.linspace(-1,1,width)[None,:]
 cloth=pat.point(S,T,0)
 piece('gathered lap',cloth,[a.coat,a.trim,a.band],lambda j,k:1 if j in (rows-4,rows-2) else (2 if j==rows-3 and a.formal else 0))
 for side in [-1,1]:
  # A gap at the centre shows the inner fabric. The outer robe is
  # allowed to ride higher over one knee than the other.
  n=width//2-4;K=np.linspace(0,1,n)[None,::side]
  u=T*(.893+.036*side*cos(i*1.618)+.012*np.cos(3*K+i))*1.
  outer=.424+.044*np.sin(6.4*u+i*2.14)+.041*u
  cloth=pat.point(side*(outer*(1.-K)+.992*K),u,1)
  def sel(j,k):
   x=k if side==1 else n-k-2
   if a.formal and x in (2,3):return 2
   if x in (0,1,4) or j in (rows-5,rows-3):return 1
   return 0
  piece('crossover',cloth,[a.mantle,a.trim,a.band],sel)
  if a.edition==9:continue
  u=T*(.746+.067*side*sin(i*1.439))*(1.-.015*abs(K[:,:17]-.5))
  K=np.linspace(0,1,17)[None,::side]
  r=.213+.042*np.sin(4.33*u+i*1.889)+(.167-.038*u)*(K-.5)
  cloth=pat.point(side*r,u,.982)
  piece('bands',cloth,[a.mantle,a.band if a.formal else a.coat,a.trim],lambda j,k:1 if k in (1,14) else 2 if k in (0,2,13,15) else 0,False)


 if a.edition==9:
  from atelier.selvedge import lap
  lap(a,pat)
def sofa(name,thickness):
 """A local contact field after armature and subdivision. Leaves the
 raised wrist free. Support asymptotically flattens the underside."""
 old=db.node_groups.get(name)
 if old:return old
 g=db.node_groups.new(name,'GeometryNodeTree')
 g.interface.new_socket(name='Sleeve',in_out='INPUT',socket_type='NodeSocketGeometry')
 g.interface.new_socket(name='Fold',in_out='OUTPUT',socket_type='NodeSocketGeometry')
 def put(name,x,y,label=''):
  node=g.nodes.new(name);node.location=(x,y);node.label=label
  return node
 def link(v,p):
  if isinstance(v,(int,float)):p.default_value=v
  else:g.links.new(v,p)
 def op(tag,x,y,*args,label=''):
  m=put('ShaderNodeMath',x,y,label);m.operation=tag
  for i,v in enumerate(args):link(v,m.inputs[i])
  return m.outputs[0]
 def satmap(src,lo,hi,x,y,label):
  m=put('ShaderNodeMapRange',x,y,label);m.interpolation_type='SMOOTHSTEP';m.clamp=True
  for j,v in enumerate((src,lo,hi,0.,1.)):link(v,m.inputs[j])
  return m.outputs[0]
 def mul(a,c,x,y):return op('MULTIPLY',x,y,a,c)
 pos=put('GeometryNodeInputPosition',-1560,220)
 components=put('ShaderNodeSeparateXYZ',-1360,220)
 link(pos.outputs[0],components.inputs[0])
 x,y,z=components.outputs
 absx=op('ABSOLUTE',-1120,660,x)
 zone=satmap(absx,.168,.244,-922,680,'Inside scroll')
 end=satmap(y,-.501,-.384,-922,395,'Front of the grip')
 on=mul(zone,end,-652,636)
 pitch=op('MAXIMUM',-916,-66,0.,op('ADD',-1117,-66,y,.159))
 rise=op('POWER',-702,-66,pitch,1.82)
 crest=op('MULTIPLY_ADD',-490,-66,rise,.184,.70184+thickness,label='Aniline surface')
 d=op('SUBTRACT',-281,-66,crest,z)
 r=op('MULTIPLY_ADD',-60,-150,d,d,.000148)
 smooth=op('SQRT',155,-153,r)
 fade=op('ADD',390,-33,d,smooth,label='Turn the underside')
 t=mul(fade,.5,591,75)
 height=mul(on,t,808,170)
 offset=put('ShaderNodeCombineXYZ',1027,174)
 link(height,offset.inputs[2])
 surface=put('GeometryNodeSetPosition',1240,386)
 ins=put('NodeGroupInput',1002,459)
 link(ins.outputs[0],surface.inputs[0])
 link(offset.outputs[0],surface.inputs['Offset'])
 out=put('NodeGroupOutput',1462,385)
 link(surface.outputs[0],out.inputs[0])
 return g
def rail(a):
 for ob in a.co.objects:
  if ob.type!='MESH':continue
  k=ob.name.split(' • ',1)[-1]
  if k.startswith(('Cloak • sleeve','College • blouse','Robes • bishop sleeve')):label,mm='Coat',.00131
  elif k.startswith(('Cloak • inner cuff','Robes • narrow')):label,mm='Under turn',.00592
  elif k.startswith('Cuff'):label,mm='Seam',.00014
  elif k.startswith('Draped sleeve'):label,mm='Wool',.00126
  elif k.startswith('Under sleeve'):label,mm='Linen',.00434
  else:continue
  mod=ob.modifiers.new('Weight over armrest','NODES')
  mod.node_group=sofa('Contact   /   '+label,mm)

