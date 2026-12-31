"""Thin lights facing west and north. The old tree is anticipated by a few two-colour inserts.
The thin transmission lobe preserves the motion of the airways through the glass.
"""
from lib.masonry import *
def original(h):
 m,g=startmat("Salle • cool flats with runoff",'#c9d9e1',.052)
 p=g.node('TexCoord').outputs['Object']
 x,y,z=g.xyz(p)
 flecks=g.noise(g.vec('MULTIPLY',p,(13.,6.,1.89)),2.25,4,.51,.528)
 patched=g.noise(p,1.68,4,.574,.86)
 near=g.map(z,1.426,.834,0.,1.)
 high=g.map(z,5.58,6.261,0.,1.)
 marg=g.map(g.val('ABSOLUTE',x),1.628,2.184,0.,1.)
 frame=g.map(g.val('ABSOLUTE',g.add(z,-3.45)),.21,.044,0.,1.)
 rim=g.add(near,high,marg,frame)
 lime=g.map(g.add(flecks,g.mul(rim,.166),g.madd(patched,.26,-.121)),.49,.94,.0,.96)
 clearing=g.madd(lime,.141,.054)
 normal=g.bump(flecks,.000319,.46)
 normal=g.bump(patched,.00131,.81,normal)
 fresnel=g.wire(g.node('Fresnel'),1.53,normal)
 weight=g.add(.037,g.mul(fresnel,.91),g.mul(lime,.097))
 hits=g.node('LightPath')
 weight=g.mul(weight,g.val("SUBTRACT",1,hits.outputs['Is Shadow Ray']))
 tint=g.mix((.967,.981,.998),(.847,.795,.694),lime)
 g.result(g.blend(weight,g.wire(g.node('BsdfTransparent'),tint),g.bsdf('#cddae0',clearing,.88,normal)))
 return m

def stain(n,tint,ink):
 m,g=startmat('Plant glass • '+n,ink,.188)
 f=g.node('LightPath')
 p=g.node('TexCoord').outputs['Object']
 mark=g.noise(p,48,5,.562,.391)
 n=g.bump(mark,.000563,.357)
 glass=g.wire(g.node('BsdfTransparent'),g.tint(tint,g.madd(mark,.23,.763)))
 fac=g.mul(g.madd(mark,.125,.146),g.val('SUBTRACT',1,f.outputs['Is Shadow Ray']))
 g.result(g.blend(fac,glass,g.bsdf(ink,.183,.54,n)))
 return m
def sheet(m,xz,y,g):
 g.add([(x,y,z) for x,z in xz],[tuple(range(len(xz)))],m)
def insert(h,co,select):
 palette=[stain('Last leaves','#ffd08a','#e69845'),
          stain('Lower veins','#9adbd0','#85aca0'),
          stain('Dry leaves','#f6935b','#e18241')]
 m=original(h)
 q=Batch('True light • rippled glass',co)
 d=Batch('True light • came and solder',co,bv=.0026,seg=2)
 p=Batch('True light • cheeks and fastenings',co)
 for z0,z1 in [(.782,3.454),(3.456,6.167),(6.169,7.618)]:
  def width(z):return 2.43-.044*z
  # The panes stand 7 cm behind the face of the posts.
  for j in range(3):
   left=lambda z: -width(z) if j==0 else (-.811 if j==1 else .811)
   right=lambda z: width(z) if j==2 else (-.811 if j==0 else .811)
   sheet(m,[(left(z0),z0),(right(z0),z0),(right(z1),z1),(left(z1),z1)],.05,q)
 def lead(vertices,ma=h.trim,w=.018,v=-.052,closed=False):
  path=vertices+[vertices[0]] if closed else vertices
  for u,u1 in zip(path,path[1:]):
   d.beam((u[0],v,u[1]),(u1[0],v,u1[1]),w,w*1.54,ma)
 def leaf(x,z,ww,hh,dx,c):
  vertices=[(x,z),(x+ww+dx*.46,z+hh*.46),(x+dx,z+hh),(x-ww+dx*.46,z+hh*.46)]
  sheet(palette[c],vertices,-.047,q)
  lead(vertices,h.bronze,.019,-.057,True)
  lead([(x,z),(x+dx*.64,z+hh*.61)],h.brass,.009,-.075)
 for side in (-1,1):
  # Hanging leaves of a double bough just below the exterior sun-break.
  k=side
  if 'gilding' in select:
   lead([(0.,5.513),(.437*k,5.78),(.762*k,5.631),(1.267*k,5.927),(1.443*k,5.752),(1.898*k,6.143)],h.trim,.028,-.174)
   lead([(0.,5.598),(.429*k,5.868),(.761*k,5.714),(1.246*k,6.02),(1.435*k,5.853)],h.brass,.017,-.198)
   leaf(k*.178,5.629,.112,.489,.139*k,0)
   leaf(k*.582,5.381,.111,.241,.15*k,1)
   leaf(k*.964,5.218,.139,.572,.082*k,0)
   leaf(k*1.314,5.467,.121,.362,.061*k,2)
   leaf(k*1.499,5.839,.086,.246,.121*k,1)
   lead([(.98*k,5.183),(.782*k,5.049),(.782*k,4.839)],h.trim,.018,-.066)
   for j in range(3):
    x=side*(.867+.091*j)
    lead([(x,5.967),(x,6.129)],h.trim,.018,-.159)
   # Only two coloured pieces descend on the edge: centre of the window is clear.
   for j in range(2):
    leaf(k*(1.888-.054*j),3.256+.236*j,.111,.242,-.041*k,1-j)
   for l in range(3):
    x=k*(.42+.143*l)
    leaf(x,1.051,.054,.143+.09*l,.074*k,1 if l==2 else 0)
   lead([(k*.257,.964),(k*.759,1.493),(k*.969,1.499),(k*1.47,.969)],h.bronze,.024,-.142)
  # A real frame at the transoms, and small working hinges on the lower lights.
  for k in range(2):
   x=side*(.773+.076*k)
   d.block((x,.027,3.369),(.012,.068,5.133),h.copper)
   for z in (.978,3.435,6.108):p.block((x,-.064,z),(.062,.194,.111),h.brass)
  for u in (.811,1.747,2.241):
   x=u*side
   p.block((x,-.16,.971),(.158,.338,.079),h.umber)
   p.block((x,-.334,.968),(.112,.034,.043),h.brass)
  for j in (0,1):
   x=(.811+.824*j)*side
   p.block((x,-.168,3.461),(.174,.061,.177),h.bronze)
   p.rod((x,-.201,3.467),(x,-.246,3.467),.056,h.brass,12)
   p.rod((x,-.242,3.467),(x,-.261,3.467),.022,h.copper,8)
 q.finish();p.finish();d.finish()

def wall_light(h,g):
 # Sandwiched opal, old bronze face. Brightness falls toward the heavy base.
 cove(g,(0,-.437,2.503),.524,2.462,emit('Clerestory • linen','#ffd490',.863),h.bronze,h.brass)
 for s in [-1,1]:
  g.block((s*.259,-.486,2.503),(.04,.084,2.5),h.trim)
  g.block((s*.152,-.496,2.503),(.018,.034,2.393),h.bronze)
  for z in [1.394,3.612]:
   g.block((s*.245,-.531,z),(.12,.094,.13),h.umber)
   g.block((s*.245,-.587,z),(.067,.042,.086),h.brass)
 for i,z in enumerate([1.411,1.547,1.758,2.097,2.849,3.224,3.46,3.61]):
  g.block((0,-.499,z),(.486,.045,.033 if i in (3,4) else .022),h.trim)
 for j in [-1,1]:
  for s in [-1,1]:
   g.beam((s*.204,-.54,2.474),(0,-.54,2.474+j*.483),.034,.036,h.bronze)
   g.beam((s*.137,-.543,2.474),(0,-.543,2.474+j*.276),.023,.034,h.brass)
  g.block((0,-.536,2.47+j*.863),(.043,.051,.701),h.trim)
 for z in [1.28,3.71]:g.block((0,-.48,z),(.639,.241,.088),h.bronze)

