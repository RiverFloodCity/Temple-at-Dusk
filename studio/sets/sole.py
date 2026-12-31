"""Mitred landing edge of the rigid Nu boarding leaf. Metres in service coordinates."""
from collections import Counter
import bmesh

def groups(m):
 seen=set()
 for v in m.verts:
  if v in seen:continue
  seen.add(v)
  stack=[v];part=[]
  while stack:
   a=stack.pop();part.append(a)
   for e in a.link_edges:
    w=e.other_vert(a)
    if w not in seen:stack.append(w);seen.add(w)
  yield part

def seat(o,shoe=False):
 """Plane the four overlong shells against the underside datum.
 Leave the twelve standing surfaces and the rail/cylinder assemblies untouched.
 """
 me=o.data
 m=bmesh.new()
 m.from_mesh(me)
 cut=.012
 near=[]
 pads=0
 above=Counter(v.co[:] for v in m.verts if v.co.z>cut+.00001)
 low=min(v.co.z for v in m.verts)
 assert -.177<low<-.175,(o.name,low)
 for island in groups(m):
  z=min(v.co.z for v in island)
  if z<0:
   near.append(island)
  elif z<.003 and len(island)==8:
   for v in island:
    if v.co.z<.003:v.co.z=0.;pads+=1
 assert len(near)==4 and pads==8
 for section in near:
  mat=section[0].link_faces[0].material_index
  edges=sorted({e for v in section for e in v.link_edges},key=lambda e:e.index)
  faces=sorted({f for v in section for f in v.link_faces},key=lambda f:f.index)
  result=bmesh.ops.bisect_plane(m,geom=section+edges+faces,dist=.000001,plane_co=(0,0,cut),plane_no=(0,0,1),clear_inner=True)
  edges=[e for e in result['geom_cut'] if isinstance(e,bmesh.types.BMEdge) and e.is_boundary]
  caps=bmesh.ops.holes_fill(m,edges=edges,sides=0)['faces']
  assert len(caps)==1,len(caps)
  for f in caps:
   f.material_index=mat;f.smooth=False
   f.normal_update()
   if f.normal.z>0:f.normal_flip()
   assert f.normal.z<-.999
 assert Counter(v.co[:] for v in m.verts if v.co.z>cut+.00001)==above
 assert not any(e for e in m.edges if not e.is_manifold)
 m.normal_update()
 assert min(v.co.z for v in m.verts)==0.
 assert not any(e for e in m.edges if not e.is_manifold)
 m.to_mesh(me);m.free();me.update()
 o['Landing leaf']='Four closed shells, two elastomer heel blocks, deck Z = 0'
 o['Toe clearance (m)']=cut
 if shoe:footplate(o)
 return o


def footplate(o):
 """Riveted side liners and replaceable pads under the lower lip."""
 from lib.craft import Batch
 from math import pi
 mat=list(o.data.materials)
 graphite,steel,rust,primer,gold,rubber,silver,black=mat[:8]
 g=Batch('Hearth • 111 | Landing shoe and ferrules',o.users_collection[0],bv=.00094,seg=2)
 y0=-13.945
 for k in (-1,1):
  # Narrow runners along the lower edge. A separate insert in each recess.
  g.rounded((k*.423,y0+.084,.014),(.806,.156,.026),.017,rubber)
  for j in range(4):
   x=k*(.126+.197*j)
   g.rounded((x,y0+.092,.005),(.188,.132,.010),.013,rubber)
  # Liner with slotted track, paired fasteners and a small ochre witness mark.
  outline=[(.006,.03),(.006,.088),(.039,.135),(.186,.135),(.23,.12),(.23,.055),(.186,.026),(.028,.026)]
  g.extrude([(y0+y,z) for y,z in outline],k*1.014,k*.010,graphite,'YZ')
  g.rounded((k*1.025,y0+.118,.082),(.004,.201,.075),.027,steel,'YZ')
  g.rounded((k*1.028,y0+.118,.082),(.003,.157,.039),.018,black,'YZ')
  g.rounded((k*1.0301,y0+.118,.082),(.003,.087,.012),.005,graphite,'YZ')
  g.rounded((k*1.025,y0+.116,.125),(.002,.053,.006),.002,gold,'YZ')
  for y in (.057,.179):
   with g.xf((k*1.028,y0+y,.082),(0.,k*pi/2,0.)):
    g.cyl((0,0,.002),.014,.007,graphite,24)
    g.cyl((0,0,.006),.0102,.007,silver,6,sm=False)
    g.cyl((0,0,.0097),.0048,.001,black,6,sm=False)
  # Keep the walking lane and the amber light entirely clear.
  g.rounded((k*.928,y0-.004,.022),(.151,.009,.025),.006,graphite,'XZ')
  for x in (.875,.928,.981):
   g.rounded((k*x,y0-.009,.022),(.035,.004,.009),.004,rubber,'XZ')
  with g.xf((k*.934,y0-.021,.079),(.37,0.,0.)):
   g.rounded((0.,-.0004,.0),(.093,.007,.032),.008,graphite,'XZ')
   g.rounded((0.,-.004,.0),(.077,.004,.019),.007,black,'XZ')
   for j in (-1,0,1):
    g.block((j*.019,-.006,.0),(.011,.003,.008),gold if j==0 else steel)
 return g.finish()

