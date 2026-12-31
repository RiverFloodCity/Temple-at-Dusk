"""North bridge. Continue the West Passage rail up the bow stair
of the Republic shuttle. The three millimetre joint at the archive and the main threshold
of West Passage remain at exactly the same level. Edit linked assets in the
original shot and run the two assembly programs again to propagate changes.
"""
import sys,os,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from lib.masonry import *
from lib.ornament import inscription
from atelier.passage import SCOUT
import bmesh
TARGET=SCOUT.with_name('Procession.blend')
DECK=SCOUT.with_name('S24.blend')
STONE=SCOUT.with_name('S02.blend')
OFFSET=1344
def reference(p,starts):
 with db.libraries.load(str(p),link=True,relative=False) as (i,o):
  o.collections=[n for n in i.collections if n.startswith(tuple(starts))]
 assert len(o.collections)==len(starts),[c.name for c in o.collections]
 o.collections[0].library.filepath=b.path.relpath(str(p),start=str(TARGET.parent))
 return sorted(o.collections,key=lambda c:c.name)
def copy_mesh(o,dest,edit):
 part=o.copy();part.data=o.data.copy();dest.objects.link(part)
 part.name='Splice • '+o.name;part.data.name=part.name
 bm=bmesh.new();bm.from_mesh(part.data)
 edit(bm)
 bm.to_mesh(part.data);bm.free()
 return part
def selectisland(bm,remove):
 # Elements built by Batch are discrete solids. For the pillars, we
 # withdraw entire elements so no uncapped planes are visible in section.
 for v in bm.verts:v.tag=False
 kill=[]
 for v in bm.verts:
  if v.tag:continue
  v.tag=True;visit=[v]
  for p in visit:
   for e in p.link_edges:
    q=e.other_vert(p)
    if not q.tag:q.tag=True;visit.append(q)
  if remove(np.array([k.co[:] for k in visit])):kill.extend(visit)
 if kill:bmesh.ops.delete(bm,geom=kill,context='VERTS')

def withdraw(a):
 mn=a.min(0);mx=a.max(0)
 return (mx[2]<136.18 or mn[2]<121.) and not (mn[1]>702.1 and mx[2]<97.37)
def join():
 stages=collection('23   /   North • flights and watch')
 dock,pad,boat,sunset=reference(DECK,('62   /','63  /','64  /','65  /'))
 bounce=collection('Sunset • local returns only',False)
 for o in sunset.objects:
  if o.type=='LIGHT' and o.data.type=='AREA':bounce.objects.link(o)
 quay=collection('Apron • pedestrian link',False)
 def foot(a):
  lo=a.min(0);hi=a.max(0)
  return hi[1]<709.3 and lo[1]>579 and hi[2]>97.9 and max(abs(lo[0]),abs(hi[0]))<23.82
 for o in dock.objects:
  if o.name.startswith(('Transfer deck •','Guide lights •','North berth • flight line','North berth • seams')):
   copy_mesh(o,quay,lambda b:selectisland(b,foot))
  elif not o.name.startswith(('Last departure','Near the waterworks')):quay.objects.link(o)
 shift=(0.,568.,-102.75)
 instance(quay,'Jetty • north',shift,stages,r=pi)
 for src in (pad,boat,bounce):
  instance(src,src.name,(24.64,-186.4,-4.422),stages,r=pi)
 # The stone mass in the aerial photograph is a closed mesh. The lower
 # edge is cut back to the roof of the navigable volume for the full move.
 shaft,port,towers,garden=reference(STONE,('10   /','11   /','12   /','13   /'))
 # The route is also a stage for reverse angles at eye level.
 # Reference the whole skyline, without copying any distant city backplate.
 for crown in (towers,garden):
  instance(crown,'North • '+crown.name,shift,stages,r=pi)
 west=collection('High piers • roof of transport hall',False)
 for o in list(shaft.objects)+list(port.objects):
  if o.type!='MESH':continue
  if o.name.startswith(('Slopes •','Four processional','Pier mouldings')):
   copy_mesh(o,west,lambda b:selectisland(b,withdraw))
 instance(west,'North • overcroft',shift,stages,r=pi)
 # Remove just the tall backing used for the angle from the hall.
 scene=sc()
 block=next(c for c in scene.collection.children if c.name.startswith('15   /'))
 work=collection('14   /   Drawn portico')
 for o in block.objects:
  if o.name.startswith('Four guardians'):
   copy_mesh(o,work,lambda b:selectisland(b,lambda a:a[:,2].max()>100.))
  else:work.objects.link(o)
 scene.collection.children.unlink(block)
 return stages

def street(co):
 m=stone('Causeway • fossil bed','#b4a18b',.436,'concrete_floor_worn_001',4.211,.173,.327,True)
 sandstone=stone('Causeway • Syrian stone','#bea58c',.397,'grey_plaster_02',5.22,.163,.235)
 smoke=stone('Causeway • weathered base','#584844',.418,'granite_tile_03',3.116,.12,.286,True,True)
 grey=stone('Causeway • flecked marble','#958e87',.39,'smooth_concrete_floor',3.918,.188,.24,True)
 red=stone('Causeway • iron streak','#874736',.321,'marble_01',4.266,.167,.367,True)
 rim=alloy('Causeway • brass runners','#a87545','#346054',.321,.76,.836,1.804)
 greyiron=alloy('Causeway • clips','#534744','#353f39',.361,.81,.76,1.46)
 gold=alloy('Causeway • gilding','#d09c57','#315341',.322,.74,.699,1.192)
 lit=emit('Causeway • light amber','#ffc272',4.964)
 hot=emit('Causeway • light blue','#9cd3ff',3.064)
 deep=mat('Causeway • drainage','#231d1b',.612,.449)
 g=Batch('Causeway • abutment and slope',co,bv=.085)
 h=Batch('Causeway • buttress plinths',co,bv=.019)
 t=Batch('Causeway • side lamps and balustrade',co,bv=.0055)
 d=Batch('Causeway • axial inlay and expansion',co,bv=.00121)
 g.block((0.,-218.59,-7.253),(33.7,60.5,5.246),smoke)
 # The lowest step is 98.10 m above datum, the metal deck is 98.207 m.
 # A gently pitched joining table carries two bronze drainage channels.
 distance=75.98
 start=71.17
 count=30;length=distance/count
 slope=.126/distance
 rng=random.Random(18141)
 for i in range(count):
  y=-start-length*(i+.5)
  z=-4.65+(i+.5)*length*slope
  with t.xf((0,y,z),(-slope,0,0)),d.xf((0,y,z),(-slope,0,0)):
   for j in range(-10,10):
    x=2.146*(j+.5)
    ma=red if j in (-9,-4,3,8) else rng.choice((m,m,m,sandstone,grey))
    floortile(t,x,0.,0.,2.146,length,ma,.218,.009)
   for side in (-1.,1.):
    for u in (1.,6.,8.,9.):
     d.block((side*2.146*u,0.,-.003),(.007,length-.021,.011),rim)
    d.block((side*.184,0.,-.001),(.093,length-.01,.006),greyiron)
    d.block((side*.203,0.,.0021),(.017,length-.028,.002),gold)
    d.block((side*6.648,0.,-.001),(.096,length-.014,.006),rim)
    d.block((side*6.78,0.,-.001),(.033,length-.014,.006),gold)
    if i%5==2:
     for k in range(3):
      d.block((side*(6.859+.046*k),0.,-.001),(.032,.97-.082*k,.007),gold)
    d.block((side*18.769,0.,-.003),(.299,length-.018,.012),deep)
    for k in range(34):
     d.block((side*18.769,-length*.5+(k+.5)*length/34,.003),(.297,.047,.009),greyiron)
    if i<27:
     t.block((side*20.746,0,.395),(1.04,length-.015,1.06),m)
     t.block((side*20.746,0,.924),(1.147,length-.019,.109),rim)
     t.block((side*20.746,0,.99),(.773,length-.021,.077),grey)
     t.block((side*20.196,0,.815),(.099,length-.012,.071),greyiron)
     if i%3==0:
      t.block((side*20.138,0,.814),(.048,1.785,.043),hot)
      t.block((side*19.694,0.,.029),(.175,1.786,.071),hot)
   d.block((0.,0.,-.002),(.276,length-.013,.008),red)
   for k in range(8):
    y0=((k+.5)/8-.5)*length
    with d.xf((0.,y0,.0017),.785398):
     d.block((0.,0.,0.),(.133,.133,.004),rim)
     d.block((0.,0.,.002),(.098,.098,.003),deep)
     d.block((0.,0.,.003),(.036,.036,.003),hot if k==0 else gold)
 # Stone waymarks take the height of the old parapet at their waists.
 # The last tall pair makes a second opening before the stairs.
 for s in (-1.,1.):
  for i in range(6):
   y=-45.6-17.59*i
   x=18.066*s
   z=-4.65+max(0.,-y-start)*slope
   tall=i in (0,5)
   with h.xf((x,y,z)),t.xf((x,y,z)),d.xf((x,y,z)):
    h.block((0.,0.,.115),(2.64,3.066,.293),smoke)
    h.block((0.,0.,.284),(2.44,2.903,.084),rim)
    h.taper(0.,0.,.302,1.456,2.383,2.811,1.754,2.431,grey)
    h.block((0.,0.,1.49),(1.813,2.407,.109),greyiron)
    h.block((0.,0.,1.546),(1.794,2.412,.038),gold)
    a=6.21 if tall else 2.374
    h.taper(0.,0.,1.553,a,1.769,2.384,1.25,1.879,sandstone)
    if tall:
     for v in (-1.,1.):
      h.taper(.0,v*1.048,1.586,a,.647,.349,.401,.333,rim,0,-.211*v)
      t.block((v*.656,0.,3.551),(.231,1.681,2.955),red)
     for j in range(6):
      u=(j-2.5)*.229
      t.block((-s*.811,u,3.88),(.19,.143,3.968),greyiron)
      d.block((-s*.917,u,3.92),(.048,.068,3.661),gold if j in (0,5) else rim)
    for height,r,depth,ma in ((0.,1.507,.195,smoke),(.126,1.601,.113,rim),(.267,1.351,.168,greyiron),(.448,1.134,.257,lit),(.748,1.223,.331,greyiron),(.883,1.371,.084,rim),(.982,1.339,.128,grey)):
     t.rounded((0.,0.,a+height),(r,r*1.317,depth),r*.146,ma)
    for v in (-1.,1.):
     for j in range(-2,3):
      t.block((v*.568,j*.23,a+.389),(.143,.078,.481),greyiron)
     t.block((.0,v*.71,a+.481),(.762,.22,.157),lit)
     t.block((0.,v*1.409,.499),(1.279,.147,.277),greyiron)
     with d.xf((0.,v*1.499,.487),pi if v==1 else 0.):
      inscription(d,(0.,0.,0.),1.114,.188,.016,gold,516+i,5)
  # Raised wing walls give the close set its missing returns.
  for k in range(22):
   x=s*(57.54+10.88*k)
   for j in range(8):
    z=-61.+12.45*j
    g.block((x,15.43+1.47*j,z),(10.81,31.011-2.94*j,12.349),sandstone if (k+3*j)%5 else grey)
    if k%3==0:g.block((x,1.95+2.945*j,z),(2.117,9.422,12.604),smoke)
   h.block((x,19.314,12.),(10.673,2.64,.6),rim)
   h.block((x,21.915,18.),(10.723,2.641,1.386),greyiron)
   h.block((x,20.601,17.969),(7.491,1.141,.337),lit if k%4==2 else rim)
  g.block((s*48.,23.544,.0),(9.,41.,63.),smoke)
  g.block((s*93.,20.211,29.114),(94.,28.97,4.45),smoke)
  for j in range(13):
   x=s*(50.287+7.927*j)
   g.block((x,7.113,27.132),(7.872,5.28,5.176),sandstone)
   h.block((x,4.314,26.772),(7.672,1.816,.346),rim)
   h.block((x,4.085,27.424),(6.782,1.819,.403),greyiron)
 # Set back the shoulders of the foundation while keeping an open bay
 # at the reading room. No slab should run across the archive.
 for s in (-1.,1.):
  g.block((s*427.,105.,-16.831),(300.,127.2,87.886),smoke)
  g.block((s*280.,105.,-19.33),(284.,174.,94.17),smoke)
  g.block((s*438.,44.,23.19),(297.,10.,6.48),m)
  for k in range(24):
   x=s*(286.+12.533*k)
   for z in (-39.,-8.,17.):
    g.block((x,30.323,z),(12.386,23.,20.018),greyiron if k%5==0 else smoke)
    h.block((x,18.545,z+6.),(12.281,1.713,1.638),sandstone)
    t.block((x,17.619,z+4.712),(5.43,.617,.52),hot if k%7==1 else rim)
   g.taper(x,18.15,-61.,26.937,5.46,18.338,4.136,5.234,sandstone,0,8.)
   h.block((x,12.771,-5.),(3.12,1.991,39.167),rim)
  for i in range(18):
   x=s*(54.178+i*13.223)
   g.block((x,17.782,.77),(2.171,11.251,38.9),smoke)
   h.block((x,11.957,3.711),(1.383,1.311,23.463),greyiron)
   t.block((x,11.38,3.761),(.53,.193,22.457),rim)
  for i in range(15):
   x=s*(54.123+i*5.783)
   g.block((x,18.633,26.338),(5.702,7.437,2.604),grey)
   g.block((x,18.633,29.103),(5.702,7.231,2.659),smoke)
   t.block((x,14.88,29.409),(5.447,.796,.153),lit if i%3==0 else rim)
   for j in range(4):
    t.block((x+(j-1.5)*1.27,14.73,29.074),(.606,.774,2.45),sandstone)
 # The middle pier, seen here from the height of a standing figure,
 # carries the same engraving as the stair, at roughly 20:1 scale.
 g.block((0.,26.,34.85),(97.871,57.611,3.729),smoke)
 g.block((0.,21.434,37.116),(88.714,45.7,.858),m)
 for z,w,y,dz,ma in [(36.66,89.86,-1.822,.514,rim),(37.73,80.117,.132,1.192,smoke),(38.534,75.18,1.631,.424,gold),
                     (39.303,74.63,1.74,1.09,grey),(40.424,71.52,3.414,1.141,sandstone)]:
  g.block((0.,y+15.5,z),(w,31.043,dz),ma)
 for i in range(-7,8):
  x=4.634*i
  h.block((x,18.522,43.157),(4.557,26.919,4.612),grey if i%3 else sandstone)
  t.block((x,5.03,43.226),(3.533,.613,3.384),smoke)
  for j in (-1,0,1):
   t.block((x+j*.868,4.636,43.155),(.461,.372,2.776),rim if i%4 else gold)
  g.taper(x,6.38,45.337,54.114,4.533,2.722,4.39,2.513,sandstone,0,23.)
  h.beam((x,6.49,45.986),(x,29.84,54.393),.644,.788,rim)
 for i in range(-6,7):
  x=4.213*i
  g.block((x,32.167,82.465),(4.162,5.985,72.58),sandstone if i%4 else grey)
  h.block((x,28.611,81.962),(3.772,1.431,57.187),smoke)
  for j in (-1,0,1):
   h.block((x+j*.971,27.966,83.1),(.533,1.27,53.91),rim if i%3 else greyiron)
 for s in (-1.,1.):
  for j in range(4):
   x=s*(28.437+j*3.931)
   h.taper(x,29.184,37.117,107.-j*10.,4.04,14.271,2.367,8.23,smoke,0,10.73)
   h.beam((x,21.433,38.417),(x,34.159,106.-j*10.),1.43,1.856,rim)
  g.block((s*36.,46.4,69.),(17.12,23.88,61.19),m)
 from lib.ornament import wheel
 with h.xf((0.,26.871,66.453),(pi/2,0,0)):
  h.cyl((0.,0.,-.461),11.77,3.422,greyiron,96)
  h.band((0.,0.,1.214),11.287,11.95,1.255,rim,96)
  h.cyl((0.,0.,1.447),11.29,1.391,smoke,96)
  wheel(h,(0.,0.,2.074),10.983,.537,gold,rim,16)
 for q in (g,h,t,d):q.finish()


def tracks():
 s=sc();c=s.camera
 s.name='Temple at Dusk   /   From the landing to the reading room'
 s.render.filepath='//../../Frames/North_'
 s.frame_end=1800+OFFSET
 s['Coverage']='S24 S02 S05 S07. Inspection route from the north apron to the archives.'
 for o in (c,c.data):
  ad=o.animation_data
  bag=ad.action.layers[0].strips[0].channelbag(ad.action_slot)
  for fc in bag.fcurves:
   for pt in fc.keyframe_points:
    pt.co.x+=OFFSET
    pt.handle_left.x+=OFFSET
    pt.handle_right.x+=OFFSET
   fc.update()
 for m in s.timeline_markers:m.frame+=OFFSET
 for f,name in ((1,'A • Nu shuttle'),(214,'B • Turn to the south'),(442,'C • Bridge'),(882,'D • Bronze diamonds'),(1123,'E • First light')):
  s.timeline_markers.new(name,frame=f)
 co=collection('00   /   North study positions')
 cam('Deck • from inside',(-3.26,10.344,2.348),(-2.154,-8.435,4.36),25.,co)
 cam('Deck • perspective',(15.37,-59.44,-3.021),(.88,-143.427,5.772),50.,co)
 cam('Deck • causeway',(-2.342,-132.846,-2.418),(4.22,-46.,19.85),33.,co)
 cam('Deck • full front',(-6.873,-116.237,12.673),(1.417,-4.55,31.572),31.,co)
 cam('Deck • ledge',(-14.343,-106.291,-3.211),(-18.163,-92.862,-1.331),44.,co)
 cam('Deck • gold',(-1.461,-97.847,-3.886),(.19,-96.673,-4.66),46.,co)
 cam('Deck • turn',(16.519,-162.234,3.217),(9.774,-123.115,-2.215),35.,co)
 s.camera=c
 from sets.fleet import ANCHOR,BEARING
 def prow(y,z):return tuple(V((24.64,-186.4,-4.422))-V(ANCHOR)-rot(BEARING)@V((0.,y,-z)))
 route=[
 (1,prow(-4.985,3.311),prow(-10.93,2.927),21.7),
 (37,prow(-8.,3.325),prow(-13.82,2.113),22.43),
 (55,prow(-9.593,3.262),prow(-14.87,1.845),23.64),
 (81,prow(-11.976,2.431),prow(-17.8,1.713),24.6),
 (105,prow(-14.319,1.684),prow(-18.923,1.708),25.56),
 (130,(24.606,-187.715,-2.736),(19.842,-183.806,-2.333),26.11),
 (187,(15.943,-181.51,-2.621),(7.919,-176.952,-1.437),27.8),
 (253,(7.431,-174.583,-2.42),(-1.639,-154.177,.58),29.2),
 (338,(2.892,-164.57,-2.222),(-.518,-121.145,5.751),26.368),
 (497,(2.252,-143.161,-1.885),(-1.692,-70.165,6.112),25.841),
 (608,(1.313,-128.811,-2.79),(1.266,-61.452,9.163),26.341),
 (762,(-.728,-108.61,-2.566),(3.141,-19.337,18.468),27.244),
 (957,(-3.112,-82.134,-2.498),(.7,-16.62,12.08),26.81),
 (1154,(-2.05,-55.117,-2.35),(-4.017,-1.431,9.299),25.664),
 (1274,(.429,-40.618,-2.513),(-2.189,-2.114,7.208),23.633)]
 c.rotation_euler=look(route[0][1],route[0][2]).to_euler()
 travel(c,[((f-1)/(s.frame_end-1),p,t,None,l) for f,p,t,l in route])
 s.frame_set(745)
def main():
 b.ops.wm.open_mainfile(filepath=str(SCOUT),use_scripts=False,load_ui=False)
 b.context.preferences.filepaths.save_version=0
 co=join();street(co);tracks()
 for im in db.images:
  if not im.library and im.source=='FILE' and im.filepath and not im.packed_file and os.path.isabs(im.filepath):
   im.filepath=b.path.relpath(im.filepath,start=str(TARGET.parent))
 b.ops.wm.save_as_mainfile(filepath=str(TARGET),compress=True,relative_remap=False)
if __name__=='__main__':main()
