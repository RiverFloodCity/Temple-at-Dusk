"""The north deck in the joined travelling shots. Replace the copied raised
lenses and service wheel with the later S24 cuts. Take the same notch from
each at the joint with the ceremonial causeway; never write to the library.
"""
from lib.masonry import *
from atelier.procession import selectisland
import bmesh
from sets.sole import groups
from collections import Counter

def notch(a):
 lo=a.min(0);hi=a.max(0)
 return hi[1]<709.3 and lo[1]>579 and hi[2]>97.9 and max(abs(lo[0]),abs(hi[0]))<23.82
def exchange(co):
 names=('Guide lights • transits, lifts, steps','North berth • seams and mooring joints')
 parts=[next(o for o in co.objects if o.name=='Splice • '+tag) for tag in names]
 quay=Path(b.data.filepath).with_name('S24.blend')
 if not quay.is_file():
  lib,=[lib for lib in db.libraries if Path(lib.filepath).name=='S24.blend']
  quay=Path(b.path.abspath(lib.filepath))
 with db.libraries.load(str(quay),link=True,relative=True) as (src,dst):
  assert all(n in src.objects for n in names)
  dst.objects=list(names)
 for old,new in zip(parts,dst.objects):
  assert new.library and not old.library
  assert np.max(abs(np.array(old.matrix_world)-np.array(new.matrix_world)))<1.e-6
  before=old.data
  assert before.users==1 and not before.library
  src=new.data.copy()
  bm=bmesh.new()
  bm.from_mesh(src)
  selectisland(bm,notch)
  bm.to_mesh(src);bm.free()
  src.update()
  label=before.name
  before.name=label+' (earlier)'
  src.name=label;old.data=src
  print('Deck',old.name,len(before.vertices),'to',len(src.vertices),flush=True)
 for lib in db.libraries:
  if Path(b.path.abspath(lib.filepath)).resolve()==quay.resolve():
   lib.filepath=b.path.relpath(str(quay),start=str(Path(b.data.filepath).parent))
def mill(co):
 # Transport skid, two buffer rails, and their covers are discrete solids.
 # Retain every stone from the annulus and each status bulb.
 def trim(obj):
  m=bmesh.new();m.from_mesh(obj.data)
  remove=[]
  tally=Counter()
  for piece in groups(m):
   if len(piece)!=8:continue
   points=np.array([v.co[:] for v in piece])
   x,y,z=points.mean(0)
   x,y,z=abs(x),793-y,z-97
   w,h,t=np.ptp(points,axis=0)
   # Unit 16 points from the turntable to the causeway.
   if (x<.01 and abs(y-34.)<.01 and abs(w-4.46)<.01) or (x<1.44 and abs(y-34)<.01 and abs(w-.48)<.01):
    remove.extend(piece);tally['centre']+=1
   elif x<10.5 and abs(y-79.55)<1.61 and (.719<w<2.89 or .289<w<1.11) and 3.9<h<9.71:
    if abs(z-1.45)<.018 or abs(z-1.79)<.018:
     remove.extend(piece);tally['rail']+=1
  if remove:bmesh.ops.delete(m,geom=remove,context='VERTS')
  m.to_mesh(obj.data);m.free();obj.data.update()
  return tally
 total=Counter()
 for pre in ('Splice • Guide lights','Splice • North berth • seams','Splice • North berth • flight line'):
  ob,=[o for o in co.objects if o.name.startswith(pre)]
  assert not ob.library and ob.data.users==1
  tally=trim(ob);total.update(tally)
  print('Cut',ob.name,dict(tally),flush=True)
 assert total['centre']==4 and total['rail']==8,total

def apron(s,co):
 # The S24 landing is 121 mm above the transfer deck. Return the
 # uncovered edge to it in two falls across a set of expansion drains.
 from sets.hardstanding import padmat
 g=Batch('Apron • return at the eastern ramp',co,bv=.004)
 d=Batch('Apron • lift handles and oil pans',co)
 a=Batch('Apron • scuff strips',co)
 rng=random.Random(411)
 burnt=padmat('D','67584c',.452,.353)
 alloy=padmat('E','6b6260',.428,.461)
 dull=padmat('F','61584e',.489,.438)
 honey=padmat('G','654930',.433,.416)
 carbon=mat('Apron • rubber seat','#292526',.592,.098)
 # Coordinates on the landing leaf. A recessed chequer immediately
 # below the original deck, laid in the transverse direction.
 def roundel(x,y,z):
  d.cyl((x,y,z-.018),.169,.046,carbon,30)
  d.cyl((x,y,z-.009),.131,.034,s.alu,32)
  d.cyl((x,y,z-.004),.091,.029,s.dark,24)
  a.block((x-.007,y,z+.010),(.121,.039,.0055),s.alu,.361)
  for i in range(6):
   t=tau*i/6+.2
   d.cyl((x+.112*cos(t),y+.112*sin(t),z+.0071),.011,.0036,carbon,7)
 def flag(u,v,z,w,h,ma,lock=False,slots=0):
  g.rounded((u,v,z-.055),(w-.026,h-.021,.11),.062,ma,'XY',4)
  for sign in (-1,1):
   x=u+sign*(w*.5-.119)
   for b0 in (-1,1):
    y=v+b0*(h*.5-.118)
    d.cyl((x,y,z-.013),.042,.029,s.dark,17)
    d.cyl((x,y,z-.012),.026,.029,s.fair,7)
    a.cyl((x,y,z-.01),.016,.027,carbon,6,False)
   if h>.759 and w>.87 and lock:
    roundel(u+sign*(w*.5-.355),v,z)
   if not slots and h>.451 and rng.uniform(0,1)>.78:
    for t in (-.06,-.029,.004):
     a.block((x,v+t,z+.0003),(.156,.024,.002),s.alu if t<0 else carbon)
  if slots:
   d.rounded((u,v,z-.033),(w-.484,h-.14,.069),.084,carbon,'XY',4)
   k=int((w-.39)/.078)
   for i in range(k):
    x=u+(i-k*.5+.5)*(w-.54)/k
    d.block((x,v,z+.00161),(.033,h-.19,.004),s.alu,.095)
 limits=[
  (3.015,18.366,-15.436,-6.68,5,3),
  (-16.486,18.366,-17.16,-15.436,12,1),
  (15.832,18.36,-6.68,16.382,1,8)]
 for i,(left,right,bottom,top,n,m) in enumerate(limits):
  w=(right-left)/n;t=(top-bottom)/m
  for j in range(n):
   u=left+(j+.5)*w
   for k in range(m):
    v=bottom+(k+.5)*t
    h=-.044 if i==1 or j==n-1 else -.024
    if i==0 and k==1:
     flag(u,v-.36,h,w,t-.72,rng.choice((dull,alloy,burnt)),True)
     flag(u,v+(t-.72)*.5,h,w,.72,s.alu,False,1)
     a.block((u,v+(t-.829)*.5-.368,h+.00021),(w-.214,.081,.0017),s.fair)
    else:
     flag(u,v,h,w,t,honey if i==1 and j%4==0 else rng.choice((alloy,dull,burnt)),(k+j)%2==0)
     if i==1:
      for q in (-1.,1.):a.block((u,v+q*.351,h+.00034),(w-.156,.052,.0012),s.alu)
      if j%3!=1:
       for q in range(4):a.block((u-.371+.248*q,v-.211,h+.00054),(.121,.201,.0021),s.fair,(0.,0.,.661))
 # A mitred strip rather than a vertical black edge on the cladding.
 for k in range(13):
  w=2.684;u=-16.486+w*(k+.5)
  g.extrude([(-17.157,-.044),(-17.673,-.113),(-17.639,-.172),(-17.154,-.172)],u-w*.5+.004,w-.012,s.dark if k%4==0 else s.alu,'YZ')
  d.block((u,-17.165,-.058),(w-.058,.057,.031),s.copper)
 for k in range(11):
  w=3.046;v=-17.165+w*(k+.5)
  g.extrude([(18.357,-.044),(18.946,-.114),(18.941,-.177),(18.357,-.177)],v-w*.5+.005,w-.01,s.fair if k%4==1 else s.alu,'XZ')
 for block in (g,d,a):block.finish(p=(-24.64,754.4,98.328))
def transfer(s,co):
 # A walkable centre across the boarding wheel. Rise no more than
 # the curb of an existing runway slot. The two hatches share chamfers
 # and a maker's mark with the handrail on the shuttle.
 g=Batch('Transfer • the crossing',co,bv=.0032)
 d=Batch('Transfer • narrow grates',co)
 e=Batch('Transfer • concentric expansion joints',co)
 pitch=2*pi/32.
 copper=alloy('Approach • bearings','#8c6340','#435650',.331,.76,.59,1.844)
 tin=alloy('Approach • scraped edges','#928679','#515954',.363,.71,.631,1.932)
 slate=alloy('Approach • grooved slate','#4c4440','#393330',.449,.555,.497,4.12)
 iron=alloy('Approach • lugs','#615955','#373c45',.445,.761,.644,3.94)
 graphite=mat('Approach • blacking','#211f20',.536,.241)
 # Broken concentric lines. Fine dark cut in front of a bright one.
 for r,cnt in [(45.611,6),(48.91,7),(55.21,8),(60.71,7),(65.31,8),(67.08,7),(74.32,8),(76.416,8)]:
  step=pitch*.5
  h=1.212
  for i in range(-cnt,cnt):
   if r==45.611 and i==5:continue  # clean bearing below the parked pump
   angle=-pi*.5+step*i
   length=step-.00151
   e.band((0.,0.,h-.011),r-.088,r+.126,.024,graphite,8,False,angle,length)
   e.band((0.,0.,h-.007),r-.017,r+.041,.019,tin if i%3 else copper,8,False,angle,length)
   if r in (60.71,74.32):
    for t in (.24,.5,.76):
     with e.xf(r=angle+step*t):
      e.block((r-.252,0.,h-.002),(.202,.087,.012),s.fair)
   if r in (48.91,67.08):
    for t in range(15):
     with e.xf(r=angle+step*(t+.5)/15):
      e.block((r+.376,0.,h+.0005),(.329,.074,.014),iron if t%5 else tin)
 for j in range(-6,6):
  angle=-pi/2+pitch*.5*j
  with e.xf(r=angle):
   for r0,r1 in ((40.26,45.343),(45.87,48.59),(49.63,51.673),(55.56,60.127),(61.055,65.024),
                 (65.638,66.806),(67.817,71.334),(72.674,73.874),(74.591,76.21)):
    h=1.211
    e.block((.5*(r1+r0),.0,h-.01),(r1-r0,.047,.021),graphite)
    for r in (r0+.206,r1-.207):
     for u in (-.117,.117):
      e.cyl((r,u,h-.006),.041,.020,iron,10)
      e.cyl((r,u,h-.005),.023,.019,tin,6,False)
 for side in (-1.,1.):
  # Short marshalling rails in front of the causeway. A stack of three
  # independent telescoping sections replaces the tall plain bumper.
  for j,dy in enumerate((72.68,75.541,78.402)):
   u=7.137*side;v=-dy
   g.rounded((u,v,1.159),(.947,2.841,.146),.121,iron)
   g.rounded((u,v,1.248),(.771,2.815,.068),.088,slate)
   d.rounded((u,v,1.281),(.46,2.712,.019),.068,graphite)
   for q in (-1.,1.):
    d.block((u+q*.279,v,1.282),(.046,2.568,.024),tin)
    for y in (-1.11,.0,1.11):
     x=u+q*.319
     d.cyl((x,v+y,1.277),.059,.039,graphite,14)
     d.cyl((x,v+y,1.281),.034,.036,tin,6,False)
   for k in range(-6,7):
    d.block((u,v+k*.205,1.288),(.381,.142,.022),copper if j==2 and k in (-4,-3,3,4) else iron)
  for u,v in ((2.396*side,-58.764),(4.511*side,-71.481)):
   g.rounded((u,v,1.172),(.803,1.836,.103),.163,graphite)
   d.rounded((u,v,1.201),(.733,1.761,.059),.143,iron)
   d.rounded((u,v,1.211),(.571,1.577,.052),.133,slate)
   for n in range(-6,7):d.block((u,v+n*.105,1.236),(.426,.055,.017),iron if n%3 else tin)
  # Strips between the tow eyes curve towards the central lane.
  for t in (-1.,1.):
   for i in range(4):
    u=5.992*side+.433*t;v=-57.09-i*2.349
    d.block((u,v,1.215),(.036,2.329,.025),iron)
    d.block((u+.054*t,v,1.215),(.027,2.291,.027),tin)
  for dy in (56.763,63.897):
   u=5.992*side;v=-dy
   g.rounded((u,v,1.195),(.908,1.43,.101),.231,copper)
   d.rounded((u,v,1.237),(.801,1.334,.039),.217,slate)
   d.cyl((u,v,1.249),.288,.032,iron,36)
   d.band((u,v,1.262),.178,.216,.034,tin,32)
   d.cyl((u,v,1.259),.137,.031,graphite,28)
   d.block((u,v,1.269),(.226,.064,.023),s.fair,.292)
 for block in (g,d,e):
  block.finish(p=(0.,793.,97.))

