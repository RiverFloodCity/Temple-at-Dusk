"""Docked traffic. User-supplied Temple_Fleet.blend collection sources.
Survey axes are those of the north pier. Ship frame is actual metres, nose -Y.
The Nu faces across the passenger lane. Same derelict-free apron at blue hour.
"""
from lib.lookout import *
import bmesh
from mathutils.bvhtree import BVHTree
from types import SimpleNamespace

LIB=ROOT/'source/Temple_Ships'/'Temple_Fleet.blend'
if not LIB.is_file():LIB=AS/'ships/North.blend'
NU='05_Nu_Shuttle'
T6='06B_T-6_Horizontal'
GUN='01_LAAT-i'
ETA='07_Eta_Shuttle'
FIGHTER='02_Delta-7B'
DELTA='03_Delta-7'
# Front seal, top landing and heel of the ramp in the shuttle frame.
DATUM=(-24.64,754.4,98.328)
ANCHOR=(-13.104,12.938,0.)
BEARING=.847
HIGH=1.736
RUN=4.42
BRIDGE=-9.525

def opt(flag):return flag in sc().get('Variant','').split('+')
def varnish(name,c,m,r,wear=1.,gloss=0.,damage=True):
 name='Hangar • '+name
 if db.materials.get(name):return db.materials[name]
 mat0,g=startmat(name,c,r,m)
 P=g.node('TexCoord').outputs['Object']
 if damage and name.startswith("Hangar • Foreground ") and opt('fireclay'):
  from sets.keel import fired
  fired(g,P,c,m,r,wear,gloss,sc()['Variant'].split('+'))
  return mat0
 hull=g.noise(P,.827,6,.627,.37)
 micro=g.noise(P,41.8,3.8,.659,.317)
 grain=g.noise(P,311.,2.31,.627)
 stripe=g.noise(g.vec('MULTIPLY',P,(3.61,1.361,.321)),5.3,4.3,.621,.391)
 # Oil washed down over previously clean components, cold bare alloy
 # on the high spots. Damage follows local folded seams, not camera UV.
 grey=g.madd(hull,.778,.621)
 wash=g.madd(stripe,.756*wear,1.-.38*wear)
 finish=g.tint(c,g.mul(grey,wash,g.madd(micro,.413,.793)))
 rough=g.add(g.madd(micro,.394,r-.197),g.madd(stripe,.214,-.107),g.madd(hull,-.123,.064))
 if damage:
  stain=g.val('MINIMUM',hull,stripe)
  smudge=g.map(stain,.366,.209,0.,.643*wear)
  finish=g.mix(finish,'3b3029',smudge)
  patch=g.add(g.mul(micro,.613),g.mul(grain,.276),g.mul(stripe,.162))
  fleck=g.map(patch,.769-.014*wear,.764+.013*wear,0.,.765)
  finish=g.mix(finish,'938678',fleck)
  m=g.madd(fleck,.78-m,m,cl=True)
  rough=g.add(rough,g.mul(.124,smudge))
 normal=g.bump(micro,.000622,.473,g.bump(grain,.000135,.72))
 g.result(g.bsdf(finish,rough,m,normal,Coat_Weight=gloss,Coat_Roughness=.27))
 return mat0

def paint(air=None,hero=False):
 def k(*args):return varnish(('Foreground ' if hero else 'Pier ')+args[0],*args[1:],damage=hero)
 p=dict(
 ivory=k('heat sheath','bcb6a6',.286,.414,1.15,.15),bone=k('porcelain','d4cdbc',.174,.379,.93,.181),
 fog=k('hand set enamel','959184',.36,.47,1.21),grey=k('primer','666769',.58,.438,1.1),
 red=k('iron oxide','902b24',.269,.369,1.14,.22),sienna=k('oxide edge','641f1b',.29,.437,1.29),
 ochre=k('chevron','c68226',.276,.461,1.13),brass=k('brazing','a47c48',.822,.32,1.121),
 steel=k('hammered alloy','787976',.706,.34,1.449),alloy=k('polished jack','c1c0b9',.867,.266,.42),
 graphite=k('graphite','393a40',.522,.445,1.314),black=k('insulation','202126',.193,.56,1.147),
 dark=mat('Hold • caulking','13151b',.587,.19),rubber=mat('Hold • rubber shoe','262529',.704),
 glass=mat('Hold • smoked glass','132539',.139,.673,Coat_Weight=.438,Coat_Roughness=.177),
 glow=emit('Hold • telltale','7fa4bd',.358),
 blue=emit('Hold • instrument','85dbff',3.4),wall=emit('Hold • frosted glass','edd1af',2.81),
 ruby=emit('Hold • pin spot','ff4520',5.12),lantern=emit('Hold • kerosene','ffb060',5.483))
 if air:
  p={name:air.apply(ma) for name,ma in p.items()}
 return p

def library(code):
 with db.libraries.load(str(LIB),link=False) as (f,t):
  assert code in f.collections,code
  t.collections=[code]
 col=t.collections[0]
 # Needed for object space under transformed empties before the object
 # transform is frozen. Never evaluate actions or run embedded text.
 sc().collection.children.link(col)
 b.context.view_layer.update()
 return col

def section(points):
 # Clip a clean, walkable well into the front. Crop only intersecting
 # triangles and retain their original winding and material.
 if min(p.y for p in points)>-3.62 or min(p.z for p in points)>4.146 or max(p.z for p in points)<1.701 or min(p.x for p in points)>1.061 or max(p.x for p in points)<-1.061:
  yield points;return
 inside=points
 for ax,bound,sign in ((0,1.061,1),(0,-1.061,-1),(2,4.146,1),(2,1.701,-1),(1,-3.62,1)):
  outer=[];keep=[]
  for i,p in enumerate(inside):
   q=inside[i-1];vp=(p[ax]-bound)*sign;vq=(q[ax]-bound)*sign
   if (vp>0.)!=(vq>0.):
    mid=p.lerp(q,vp/(vp-vq))
    outer.append(mid);keep.append(mid)
   (outer if vp>0. else keep).append(p)
  if len(outer)>=3:yield outer
  inside=keep
  if len(inside)<3:return

def merge(o,angle=32.,chamfer=0.):
 me=o.data;bm=bmesh.new();bm.from_mesh(me)
 bmesh.ops.remove_doubles(bm,verts=bm.verts[:],dist=.00026)
 bmesh.ops.dissolve_degenerate(bm,edges=bm.edges[:],dist=.000015)
 bm.normal_update()
 for f in bm.faces:f.smooth=True
 for e in bm.edges:e.smooth=e.is_manifold and e.calc_face_angle(1.)<rad(angle)
 bm.to_mesh(me);bm.free();me.update()
 if chamfer:
  bevel(o,chamfer,2,ang=37)
  o.modifiers[-1].weight=48

def finish_laat(o,air):
 for ma in o.data.materials:
  if not ma or ma.get('refit'):continue
  ma['refit']='Sundown'
  g=Graph(ma.node_tree,False)
  for n in list(g.ns):
   if n.type=='BSDF_PRINCIPLED':
    coords=g.node('TexCoord').outputs['Object']
    scatter=g.noise(coords,13.782,3,.672,.218)
    g.set(n,'Roughness',g.madd(scatter,.339,.281));g.set(n,'Metallic',.253)
    g.set(n,'Normal',g.bump(scatter,.000519,.42))
  if air:air.apply(ma)
def ready(code,air=None,hero=False,board=False):
 suffix=' • service' if hero else ' • flight'
 wanted='Fleet / '+code+suffix
 if db.collections.get(wanted):return db.collections[wanted]
 col=library(code)
 fittings=[]
 for o in list(col.all_objects):
  if o.type!='MESH':continue
  fittings.append((o,o.matrix_world.copy(),[m.name.split(' | ')[1] if m else 'steel' for m in o.data.materials]))
 off=col.instance_offset.copy()
 p=paint(air,hero)
 parts=collection(wanted,False)
 parts['Source']='Temple_Ships/Temple_Fleet.blend / '+code
 parts['Forward']='−Y, Z up, metres'
 parts['Service']='Attached undercarriage; adapted finish'
 block=SimpleNamespace(**p)
 points=[];faces=[];trim=[]
 for i,(o,T,mats) in enumerate(fittings):
  me=o.data.copy()
  me.transform(M.Translation(-off)@T)
  if T.is_negative:me.flip_normals()
  name=code.split('_',1)[1]+' / '+str(i+1).zfill(2)+' • '+mats[0]
  if code==GUN:
   ob=obj(name,me,parts)
   finish_laat(ob,air)
   continue
  if code==NU and board:
   if i in (4,26,27,28,29,30,31):continue
   if opt('thruster') and i in (45,52):
    # Move the original emission plates behind the recessed mouths.
    me.transform(M.Translation((0.,-.341 if opt("smolder") else -.193,0.)))
   if opt('laminated') and i in (62,63,64):continue
   # Apertures and underside of the boarding leaf are modelled below.
   # Pair of red hinge housings below the pilot deck. Their spherical
   # counterweights extend to X=.78; machine a common seat behind both grilles.
   if i in (39,40,41,42,46,38,56,57,58,60):
    g=Batch(name,parts)
    pts=[vert.co.copy() for vert in me.vertices]
    for tri in me.loop_triangles:
     for polygon in section([pts[h] for h in tri.vertices]):
      if opt('laminated'):
       from sets.visor import aperture
       clipped=aperture(polygon)
      else:clipped=(polygon,)
      for poly in clipped:g.add(poly,[tuple(range(len(poly)))],p[mats[tri.material_index]])
    if not g.v:continue
    ob=g.finish()
   else:
    ob=obj(name,me,parts)
    for j,c in enumerate(mats):me.materials[j]=p[c]
  else:
   ob=obj(name,me,parts)
   for j,c in enumerate(mats):me.materials[j]=p[c]
  if code==NU and mats[0]=='steel' and i in (39,56):ob.data.materials[0]=p['fog']
  if code==NU and i==46:ob.data.materials[0]=p['sienna']
  if code==NU and i==38:ob.data.materials[0]=p['graphite']
  merge(ob,36 if 'glass' in mats else 25,.013 if hero and len(ob.data.polygons)>22 and 'glass' not in mats else 0.)
  if hero:
   a=ob.data;n=len(points);points.extend(v.co.copy() for v in a.vertices)
   faces.extend(tuple(n+x for x in t.vertices) for t in a.loop_triangles)
   trim.extend([mats[0]]*len(a.loop_triangles))
 sc().collection.children.unlink(col)
 if hero:
  from sets.embark import detail
  detail(parts,block,BVHTree.FromPolygons(points,faces,all_triangles=True),trim)
 elif code==NU and opt('fireclay'):
  from sets.keel import beacon
  beacon(parts,block)
 if opt('refit') and code!=NU:
  from sets.paintshop import fit
  fit(parts,code,block,air)
 if code==T6:feet(parts,block,'T')
 if code in (FIGHTER,DELTA):feet(parts,block,'D')
 if code==GUN:feet(parts,block,'G')
 return parts

def feet(co,p,typ):
 # Exception for the T-6 ventral fin and LAAT front turret. Tripods
 # meet an existing underside, never a free-hanging box around it.
 g=Batch('Landing locks • '+typ,co,bv=.006)
 pts=dict(T=[(0.,-4.74,2.72),(-3.37,2.646,3.37),(3.37,2.646,3.37)],D=[(0.,-2.03,.88),(-.834,1.52,.83),(.834,1.52,.83)],G=[(0.,-3.,.98),(-1.027,.926,.67),(1.027,.926,.67)])[typ]
 base={'T':.224,'D':.537,'G':.323 if opt('refit') else .021}[typ]
 if typ=='G' and opt('refit'):
  pts=[(-.39,-4.053,.51),(.92,-4.001,.51),(-1.08,1.216,.52),(1.204,1.313,.52)]
 for x,y,h in pts:
  w={'T':.61,'D':.243,'G':.312}[typ]
  with g.xf((x,y,-base)):
   g.rounded((0,0,w*.149),(w*1.74,w*2.378,w*.301),w*.255,p.rubber)
   g.rounded((0,0,w*.314),(w*1.47,w*1.974,w*.232),w*.239,p.steel)
   g.cyl((0,0,w*.487),w*.523,w*.32,p.graphite,24)
   g.rod((0,0,.46*w),(0,0,h),.374*w,p.alloy,22)
   g.rod((0,0,h*.53),(0,0,h),w*.514,p.steel,22)
   for z in [.42,.53,.65,.91]:g.cyl((0.,0,h*z),w*.548,.107*w,p.graphite,22)
   g.beam((0,.53*w,w*.461),(0,1.49*w,h+.082),w*.364,w*.314,p.fog)
 g.finish()

def shiftbird(co,air,p0,p1):
 from sets.transit import flight
 d=collection('Fleet / airborne • local X',False)
 craft=ready(DELTA,air)
 for g in craft.objects:
  if not g.name.startswith('Landing locks'):d.objects.link(g)
 bank=collection('Fleet / outbound • local X',False)
 instance(d,'Starfighter • in flight',(0.,0.,0.),bank,r=pi/2)
 return flight(co,bank,'Last departure',p0,p1,scale=1.,bank=-8,frame=(.28,1.51))

def berth(co,air,near):
 # Three different purposes and a clear radial pedestrian lane.
 for code,at,turn in [(T6,(-41.46,819.36,98.424),-.572),
                      (GUN,(36.28,828.81,98.523 if opt('refit') else 98.221),-1.084),
                      (FIGHTER,(39.671,764.561,98.737),.856),
                      (ETA,(5.086,843.865,98.2),1.138)]:
  flight=ready(code,air)
  instance(flight,'Docked • '+code,at,co,r=turn)
 if not near:
  ship=ready(NU,air)
  instance(ship,'Docked • Republic transport',V(DATUM)+V(ANCHOR),co,r=BEARING)
 shiftbird(co,air,(-14.,842.,114.),(-175.,882.,147.))

def transfer(co):
 source=ready(NU,None,True,True)
 obj0=instance(source,'Hearth • unit 71',ANCHOR,co,r=BEARING)
 obj0['Landing deck']=98.328
 obj0['Clear height']=4.146-HIGH
 obj0['Ramp']=RUN
 return obj0

def pilot(air,kind='T'):
 # Collection origins used for display are on the ground. Centre a bank
 # on the thrust line instead. The source local -Y becomes flight +X.
 T=kind=='T';code='06_T-6_Vertical' if T else ETA
 group=collection('Departures / '+('T-6' if T else 'Eta'),False)
 source=ready(code,air)
 if not T and opt('refit'):
  from sets.paintshop import unmoor
  source=unmoor(source,air)
 source['Service']='Airborne / re-centred on the thrust line'
 obj0=instance(source,'Shuttle / cruise',(0.,0.,-12.765 if T else (-3.846 if opt('refit') else -3.048)),group,r=pi/2)
 if T:
  if opt('sliplight'):
   from sets.plume import outlet
   for item in list(source.objects):
    if ' • glow' in item.name:source.objects.unlink(item)
   outlet(source,air)
  else:
   thrust=emit('Departure • drive chamber','#9cd5ff',9.167)
   if air:thrust=air.apply(thrust)
   for item in source.objects:
    if ' • glow' in item.name:
     item.data.materials[0]=thrust
 else:
  if opt('refit'):return group
  exhaust=emit('Departure • ion wash','#ffe0a1',4.77)
  if air:exhaust=air.apply(exhaust)
  for item in source.objects:
   if ' • glow' in item.name:item.data.materials[0]=exhaust
 return group

