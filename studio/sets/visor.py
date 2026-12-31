"""Fore and aft stations beneath the Nu canopy.
The upper surface follows the outline of the source glass. The visibility
through the tint is deliberate. The cockpit is a separate volume from the
airlock directly beneath it, with space between their opposing surfaces.
"""
from lib.finish import *
from lib.ornament import inscription

X,Y,A,B=.046,-7.275,.754,1.621
Z_FLOOR=4.514
def aperture(poly):
 if max(t.z for t in poly)<Z_FLOOR or min(t.y for t in poly)>Y+B or max(t.y for t in poly)<Y-B or min(t.x for t in poly)>X+A or max(t.x for t in poly)<X-A:
  yield poly;return
 # Split faces against a convex seat for the pressure hull. Keep face
 # material and winding. The rim spans both sides of this cut.
 pts=poly
 def cutfaces():
  yield V((0.,0.,-1.)),-Z_FLOOR
  for i in range(52):
   n=V((cos(i*tau/52)/A,sin(i*tau/52)/B,0))
   yield n,.952+n.x*X+n.y*Y
 for normal,limit in cutfaces():
  outside=[];inside=[]
  prev=pts[-1];q=prev.dot(normal)-limit
  for v in pts:
   d=v.dot(normal)-limit
   if (d>0.) != (q>0.):
    hit=prev.lerp(v,q/(q-d));outside.append(hit);inside.append(hit)
   (outside if d>0. else inside).append(v)
   q=d;prev=v
  if len(outside)>=3:yield outside
  if len(inside)<3:return
  pts=inside

def shade(bright=False):
 m,n=startmat('Windscreen • laminated cobalt','163041',.161,.387)
 coord=n.node('TexCoord').outputs['Object']
 low=n.noise(coord,2.44,5.13,.573,.23)
 film=n.noise(coord,27.,3.45,.586,.112)
 streak=n.noise(n.vec('MULTIPLY',coord,(57.,.741,55.)),1.75,4.,.63)
 rough=n.add(n.madd(film,.089,.024),n.mul(streak,.074),n.mul(low,.052))
 normal=n.bump(film,.000066,.377,n.bump(low,.0011,.342))
 surf=n.bsdf('1e3850',rough,.579,normal,Coat_Weight=.65,Coat_Roughness=.093)
 trans=n.wire(n.node('BsdfTransparent'),'b9dce5' if not bright else 'd1e5ec')
 edge=n.wire(n.node('Fresnel'),1.52)
 n.result(n.blend(n.madd(edge,.891,.324 if bright else .514,cl=True),trans,surf))
 return m

def deck(u):
 # Least-squares fit to canopy heel, evaluated on a 46-section surface
 # survey. The profiled channel below covers the last 15 mm of variation.
 return 6.186647+u*(.746943+u*(-.200827+u*(.036002-.039108*u)))

def sheer(u):
 return .543-.11*u-.028*u*u

def hoop(theta,r,dz):
 y=r*sin(theta)
 return V((X+r*A*cos(theta),Y+B*y,deck(y)+dz))

def panels(co,p,clear=False):
 h=Batch('Hearth • 161 | Curved pressure screen',co)
 g=Batch('Hearth • 162 | Rolling sill',co)
 a=Batch('Hearth • 163 | Safety glazing straps',co)
 m=shade(clear)
 N=120
 # Join the pole explicitly. The mesh has continuous tangents across
 # all four panes. An independent bulkhead clips the shoulder plates.
 ring=[]
 for t in np.linspace(.028,pi*.5,43):
  r=sin(t)
  ring.append([hoop(x,r,.012+cos(t)*sheer(r*sin(x))) for x in np.arange(N)*(tau/N)])
 h.rows(ring,m,sm=True,rev=True)
 center=hoop(0.,0.,.012+sheer(0.))
 n=h.vid([center])
 for i in range(N):h.face((n,i,(i+1)%N),m,True)
 h.finish()
 bearings=[(.983,.043),(.983,-.136),(.872,-.163),(.846,-.084),(.846,-.054),(.911,.023),(.958,.12),(.981,.152),(1.013,.157),(1.028,.126),(1.04,.053),(1.072,.033),(1.09,-.014),(1.093,-.057),(1.072,-.068)]
 rings=[[hoop(i*tau/N,r,z) for i in range(N)] for r,z in bearings[2:]]
 g.rows(rings,[p.graphite,p.steel,p.black,p.black,p.black,p.sienna,p.red,p.red,p.sienna,p.steel,p.red,p.sienna,p.graphite],rev=True,sm=True)
 # The interior liner is deep enough that reflections never show the upper
 # face of the ceiling over the boarding door. Insulation covers the seam.
 tube=[[V((X+A*r*cos(i*tau/N),Y+B*r*sin(i*tau/N),k)) for i in range(N)] for r,k in ((.071,Z_FLOOR+.01),(.812,Z_FLOOR+.01),(.858,Z_FLOOR+.081))]
 tube.extend([[hoop(i*tau/N,.862,-.275) for i in range(N)],rings[0]])
 g.rows(tube,[p.dark,p.black,p.graphite,p.dark],rev=True,sm=True)
 g.cyl((X,Y,Z_FLOOR),.147,.032,p.dark,30)
 g.rope([hoop(x*tau/N,1.054,.05) for x in range(N)],.009,p.grey,7,True,True)
 # Three structural bows. A back-light at the top of the first two
 # panels picks up the profile of the neighbouring towers.
 def bow(v,lean=.0):
  w=sqrt(1.-v*v)
  for t in np.linspace(-pi*.472,pi*.472,63):
   x=w*sin(t)
   y=v+x*x*lean
   z=sqrt(max(0.,1.-x*x-y*y))*.999
   yield V((X+A*x,Y+B*y,deck(y)+.012+z*sheer(y)))
 for j,(v,i) in enumerate([(-.786,.045),(-.291,.035),(.384,-.029)]):
  path=list(bow(v,i))
  # The gasket must meet both sides of the rolling seal.
  a.rope([q-V((0,0,.018)) for q in path],.046,p.dark,12)
  a.rope(path,.039,p.rubber,14)
  a.rope([q+V((0.,-.008,.025)) for q in path],.034,p.sienna if j!=1 else p.steel,16)
  a.rope([q+V((0.,-.006,.034)) for q in path],.029,p.red,18)
  if j!=1:
   a.rope([q+V((0,.011,.048)) for q in path],.007,p.steel,8)
 # Individually secured retaining ring, with two physical catches.
 for i in range(60):
  angle=i*tau/60
  t=hoop(angle,1.007,.156)
  vec=V((.0,-.566+.239*sin(angle),1.)).normalized()
  a.rod(t-.012*vec,t+.006*vec,.011,p.grey,9)
  a.rod(t+.006*vec,t+.008*vec,.006,p.steel,6,sm=False)
 for s in (-1,1):
  for v in [-.715,.179,.628]:
   ang=asin(v);pt=hoop(ang if s>0 else pi-ang,1.048,.084)
   with a.xf(pt,(math.atan(.43-.244*v),0.,-.295*v*s)):
    a.rounded((0.,0.,0.),(.123,.205,.09),.031,p.graphite)
    a.block((0.,0.,.05),(.084,.146,.025),p.sienna)
    a.rod((0.,-.092,.05),(0.,.095,.05),.031,p.steel,16)
    for j in (-1,1):a.rod((0.,.06*j,.05),(0.,.084*j,.05),.034,p.black)
 g.finish();a.finish()

def chairs(co,p):
 a=Batch('Hearth • 164 | Tandem seats and rails',co,bv=.0042)
 h=Batch('Hearth • 165 | Instruments',co,bv=.0016)
 leather=mat('Command chair • claret padding','392c2d',.461)
 cool=emit('Sight line • mist','82b4d1',1.93)
 hot=emit('Sight line • ochre','ff6e31',2.3)
 for i,(y,z) in enumerate([(-7.722,5.018),(-6.614,5.623)]):
  # Vertical drop between the stations follows the rake of the windshield.
  with a.xf((X,y,z)),h.xf((X,y,z)):
   a.rounded((.0,.016,-.139),(.586,.49,.227),.087,p.black)
   a.rounded((.0,-.031,-.019),(.546,.557,.101),.083,leather)
   a.rounded((.0,.243,.368),(.523,.163,.863),.091,p.grey,'XZ')
   a.rounded((.0,.187,.348),(.494,.158,.738),.081,p.black,'XZ')
   a.rounded((.0,.152,.79),(.363,.161,.327),.052,p.graphite,'XZ')
   a.rounded((.0,.067,.791),(.286,.083,.259),.052,leather,'XZ')
   a.rounded((.0,.093,.52),(.412,.097,.26),.05,leather,'XZ')
   for s in (-1.,1.):
    a.rounded((.279*s,-.036,.184),(.071,.371,.109),.023,p.black)
    h.rod((.206*s,.085,.51),(.214*s,.06,.912),.018,p.steel)
    h.rope([(.186*s,.139,.752),(.188*s,.069,.651),(.142*s,.031,.523),(.136*s,.053,.409),
            (.119*s,.049,.249),(.18*s,.0,.068),(.226*s,-.118,.037)],.029,p.grey)
    h.block((.166*s,.064,.621),(.086,.048,.032),p.ochre)
    h.rod((s*.276,-.191,.227),(s*.243,-.22,.372),.018,p.dark)
    a.rounded((s*.276,-.227,.381),(.072,.061,.056),.018,p.grey)
    h.cyl((s*.265,-.222,.416),.015,.012,hot if s>0 else p.black,12)
   # Layered console. The instruments are in the cockpit, not painted on the glass.
   with a.xf((0.,-.531,.418),(.577,0,0)),h.xf((0.,-.531,.418),(.577,0,0)):
    a.rounded((0.,0.,0.),(.709,.288,.16),.032,p.graphite)
    h.rounded((0.,0.,.084),(.639,.243,.019),.031,p.black)
    h.rounded((0.,0.,.096),(.205,.151,.014),.014,p.steel)
    h.block((0.,0.,.107),(.174,.128,.015),cool)
    for s in [-1,1]:
     for j in range(4):
      for k in range(3):
       h.block(((.148+k*.052)*s,-.067+j*.044,.102),(.037,.021,.015),hot if k==2 and j<2 else cool if (k+3*j)%4==0 else p.grey)
    h.block((0.,-.142,.108),(.686,.035,.091),p.rubber)
    inscription(h,(.0,-.159,.111),.196,.041,.006,p.fog,21,6)
   for j in range(4):
    h.block((.0,.338,.878-.046*j),(.267,.034,.013),p.grey)
 a.finish();h.finish()

def surround(co,p,H):
 from lib.masonry import panel
 g=Batch('Hearth • 166 | Canopy runners',co)
 a=Batch('Hearth • 167 | Ceramic coaming',co,bv=.0022)
 # Climb the upper chin without projecting a decal onto the glass.
 def q(x,y,e):
  pt,k=H.hit(3,x,y,e)
  assert pt is not None and pt.z>4.735,(x,y,pt)
  return pt
 # A continuous pressed plate bounded by an ellipse nesting under the bead.
 front=-9.001
 rows=[]
 for y in np.linspace(front,-8.361,33):
  u=(y-Y)/B
  w=.962
  inner=.0 if abs(u)>w else A*math.sqrt(w*w-u*u)
  edge=1.213+.118*smooth((y-front)/.64)
  rows.append((y,inner,edge))
 for s in (-1.,1.):
  side=[]
  for y,r0,r1 in rows:
   line=[]
   for x in np.linspace(r0,r1,28):
    xx=X+s*x
    a0,k=H.hit(3,xx,y,.014)
    if a0 is None or a0.z<4.939:a0=q(X+s*.937,y,.014);a0.x=xx
    line.append(a0)
   side.append(line)
  g.rows(side,p.red,wrap=False,sm=True,rev=s<0)
  rim=[v[-1] for v in side]
  # A thin metal return on the outboard edge, broad ivory in the centre.
  g.rope(rim,.011,p.sienna,9)
  g.rope(side[0],.012,p.sienna,10)
  for t in (3,10,20,28):
   w=side[t][-2]
   a.rod(w-V((.0,.0,.006)),w+V((.0,.0,.009)),.014,p.grey,7)
  y0,y1=-8.371,-5.817
  inner,outer=.921,1.432
  corners=[(inner+.058,y0),(outer-.064,y0),(outer,y0+.064),(outer,y1-.078),
           (outer-.078,y1),(inner+.067,y1),(inner,y1-.067),(inner,y0+.058)]
  run=[]
  for i,(x,y) in enumerate(corners):
   p0,r=corners[i-1]
   for k in np.linspace(0,1,max(3,round(hypot(x-p0,y-r)/.039)),endpoint=False):
    run.append(q(s*(p0+(x-p0)*k),r+(y-r)*k,.0061))
  g.rope(run,.0081,p.graphite,8,True,True)
  for t in (-8.248,-7.731,-7.17,-6.607,-5.963):
   start=q(s*1.016,t,.007)
   a.cyl(start,.021,.026,p.graphite,7)
   a.cyl(start+V((0.,0.,.014)),.015,.014,p.alloy,6)
  for v in (-7.693,-6.595):
   g.rope([q(s*x,v,.0051) for x in np.linspace(inner,outer,19)],.007,p.graphite,8)
  for k in (0,1):
   y=-8.793+k*.129
   p0=q(s*1.003,y,.031)
   with a.xf(p0,(.672,0,0)):
    a.rounded((0.,0.,.0),(.303,.087,.032),.033,p.sienna)
    a.rounded((0.,0.,.016),(.196,.044,.014),.016,p.dark)
    a.block((0.,.0,.032),(.138,.02,.016),p.fog if k==0 else p.ochre)
 for i,(y,z) in enumerate([(-7.722,5.018),(-6.614,5.623)]):
  # The strip is hidden behind the rim, below the raw edge of the glass.
  for s in (-1.,1.):
   light_card=panel(co,'Hearth • instrument bounce',(.382*s+.046,y-.344,z+.633),
    (.012,y+.091,z+.674),.233,.104,(.64 if s<0 else .331)*(.84 if i==0 else 1.),'84baff' if s<0 else 'ffa763',103)
   light_card.visible_glossy=False;light_card.visible_volume_scatter=False
 g.finish();a.finish()
