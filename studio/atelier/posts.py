"""Apron refit for the walk from the shuttle into the hall.
Keep all adjustments inside the local jetty instance. Never change the
library, the lighting rig, cast, boarding ramp or the position of the quay.
"""
from lib.masonry import *
from sets.pump import tender
from atelier.procession import selectisland
import bmesh

# x y yaw in the *local* coordinates of the north jetty.
jobs=((22.,752.,.541,98.206,3),(-13.23,698.,.412,98.196953,4))
def car(points):
 # A source island is either a whole subassembly of a cart, or it is
 # untouched. Do not cut a deck face at the edge of the clearance.
 if points[:,2].min()<98.08 or points[:,2].max()>100.93:return False
 for x,y,a,z,i in jobs:
  u=points[:,0]-x;v=points[:,1]-y
  r=u*cos(a)+v*sin(a);t=v*cos(a)-u*sin(a)
  if r.min()>(-13.08 if i==3 else -2.83) and r.max()<2.83 and max(abs(t))<1.52:return True
 return False
def seam(co):
 saved=0
 for pre in ('North berth • repair gantry','Splice • North berth • seams'):
  prop,=[obj for obj in co.objects if obj.name.startswith(pre)]
  assert prop.type=='MESH'
  origin=prop.data
  if prop.library:
   assert co in prop.users_collection and Path(prop.library.filepath).name=='S24.blend'
   ob=prop.copy();co.objects.link(ob);co.objects.unlink(prop)
   ob.name='Upper landing • refitted gantry'
  else:
   ob=prop
  ob.data=origin.copy()
  bm=bmesh.new();bm.from_mesh(ob.data)
  selectisland(bm,car)
  bm.to_mesh(ob.data);bm.free()
  freed=len(origin.vertices)-len(ob.data.vertices)
  print('Island',pre,freed,len(origin.vertices),flush=True)
  assert 18<freed<2000
  saved+=freed
 return saved
class Air:
 @staticmethod
 def apply(ma):return ma
class Shop:
 def __init__(self):
  def pick(tag):return next(m for m in db.materials if m.name=='Slip • '+tag)
  self.blank=pick('refractory lining')
  self.soot=pick('flex joint')
  self.dark=pick('composite')
  self.alu=pick('hammered stock')
  self.pin=pick('edge stock')
  self.rust=pick('pressure bottle')
  self.copper=pick('copper line')
  self.fair=pick('neutral flange')
  self.yellow=pick('safety paint')
  self.red=pick('ruby')
  self.aqua=pick('landing')
  self.lamp=pick('amber')
def trailer(s,g,d,b,canister):
 # Each module carries its own hollow drawbar and two shock mounts.
 for size,h,m,r in [((3.92,1.978,.249),.338,s.soot,.294),((4.197,2.138,.213),.497,s.alu,.388),
                   ((4.313,2.169,.184),.623,s.dark,.323),((4.103,2.083,.151),.779,s.fair,.33)]:
  g.rounded((0,0,h),size,r,m)
 for sign in (-1.,1.):
  for side in (-1.,1.):
   u=sign*1.303;v=side*.693
   g.cyl((u,v,.276),.348,.353,s.dark,28)
   d.band((u,v,.221),.32,.366,.057,s.fair,24)
   d.band((u,v,.121),.282,.322,.064,s.alu,24)
   d.cyl((u,v,.072),.238,.144,s.soot,20)
  d.block((1.834,sign*.392,.551),(.928,.191,.249),s.dark,.18*-sign)
  d.rod((1.918,.379*sign,.535),(2.789,.38*sign,.765),.08,s.alu,14)
  b.rod((1.927,.377*sign,.527),(2.296,.378*sign,.624),.108,s.copper,16)
  d.block((-2.112,sign*.391,.793),(.216,.249,.143),s.alu)
  d.cyl((-2.16,sign*.388,.881),.084,.068,s.dark,8)
  d.block((0.,1.071*sign,.54),(3.348,.058,.248),s.dark)
  for i in range(-4,5):
   d.block((i*.367,sign*1.1,.552),(.19,.054,.163),s.fair if i%3 else s.alu,(.0,.341,0.))
   b.rod((i*.367,1.087*sign,.553),(i*.367,1.135*sign,.553),.04,s.soot,9)
  for u in (-1.79,1.79):
   d.rounded((u,1.077*sign,.619),(.311,.095,.209),.051,s.soot,'XZ')
   d.block((u,1.134*sign,.614),(.193,.06,.112),s.lamp if u>0 else s.red)
 d.block((2.333,.0,.656),(.673,.644,.181),s.dark)
 d.rod((2.458,.0,.711),(2.805,.0,.861),.074,s.pin,14)
 if canister:
  canisters(s,g,d,b)
 else:
  cabinets(s,g,d,b)
def canisters(s,g,d,b):
 for sign in (-1.,1.):
  # The straight barrel, valve carousels and reinforcement hoops are
  # coaxial. Leave a deep cavity around the handle in the last coupling.
  with g.xf((-.042,sign*.523,1.329),(.0,pi*.5,0.)),d.xf((-.042,sign*.523,1.329),(.0,pi*.5,0.)),b.xf((-.042,sign*.523,1.329),(.0,pi*.5,0.)):
   g.lathe((0,0,0),[(.283,-1.72),(.361,-1.677),(.441,-1.597),(.481,-1.463),
                  (.478,1.352),(.461,1.49),(.362,1.592),(.231,1.631)],s.rust,40)
   for a in (-1.354,-.71,.71,1.354):
    d.band((0,0,a),.447,.493,.159,s.soot if abs(a)>.8 else s.alu,36)
    d.band((0,0,a),.462,.504,.062,s.fair if abs(a)>.8 else s.blank,36)
   for a in (-1.,1.):
    d.cyl((0,0,a*1.712),.246,.156,s.dark,34)
    d.band((0,0,a*1.817),.113,.207,.091,s.copper,30)
    d.cyl((0,0,a*1.844),.126,.11,s.soot,24)
    b.hoop((0,0,a*1.927),.136,.031,s.alu,24,6)
    for i in range(6):
     u,v,w=polar(i*pi/3,.177,1.858*a);b.cyl((u,v,w),.022,.056,s.pin,6)
  for u in (-1.408,.0,1.314):
   d.rounded((u,.932*sign,1.018),(.228,.188,.474),.073,s.dark,'XZ',3)
   d.block((u,1.058*sign,1.091),(.196,.127,.248),s.alu)
   b.rod((u,1.081*sign,1.166),(u,1.154*sign,1.166),.047,s.soot)
  d.rope([(-1.901,.842*sign,1.177),(-1.865,.865*sign,1.643),(-1.788,.843*sign,1.749),
          (-1.585,.842*sign,1.799),(1.58,.832*sign,1.799),(1.761,.83*sign,1.737),
          (1.81,.832*sign,1.622),(1.822,.829*sign,.794)],.055,s.alu,10)
  d.block((-.017,1.024*sign,1.354),(.933,.075,.454),s.rust)
  d.block((-.238,1.076*sign,1.347),(.137,.04,.344),s.blank)
  b.block((.115,1.089*sign,1.361),(.388,.074,.213),s.dark)
  for k in range(4):b.block((-.01+.082*k,1.145*sign,1.356),(.037,.054,.121),s.yellow)
  d.rod((-1.991,1.04*sign,.668),(-1.992,.792*sign,1.608),.059,s.rust)
 for u in (-1.369,1.31):
  g.beam((u,-.963,1.871),(u,.963,1.871),.207,.102,s.fair)
  for a in (-1.,1.):d.beam((u,.921*a,1.895),(u,1.042*a,.863),.118,.14,s.fair)
 d.rope([(1.755,.565,1.349),(1.907,.513,1.366),(1.922,.346,1.551),(1.902,-.379,1.551),(1.809,-.545,1.377),(1.727,-.573,1.351)],.05,s.copper,12)
def cabinets(s,g,d,b):
 for n,u in enumerate((-1.379,-.148,1.274)):
  w=1.118 if n!=1 else 1.206
  h=1.082 if n==0 else .864 if n==1 else .984
  g.rounded((u,0.,.817+h*.5),(w,1.91,h),.169,s.blank if n!=1 else s.fair,'XY',4)
  g.rounded((u,.0,h+.803),(w+.036,1.989,.138),.186,s.alu,'XY',4)
  d.rounded((u,.0,h+.908),(w-.083,1.794,.134),.157,s.fair,'XY',4)
  for sign in (-1,1):
   d.rounded((u,sign*.974,h*.5+.82),(w-.223,.093,h-.228),.123,s.dark,'XZ')
   d.rounded((u,sign*1.016,h*.5+.81),(w-.399,.087,h-.325),.076,s.fair if n!=1 else s.soot,'XZ')
   if n==1:
    for a in range(-2,3):d.block((u,1.057*sign,.082*a+1.246),(w-.471,.078,.043),s.alu,(.31,0.,0.))
   else:
    d.block((u,sign*1.067,h+.482),(.379,.054,.133),s.soot)
    d.block((u,sign*1.093,h+.441),(.276,.021,.039),s.pin)
   for a in (-1.,1.):
    v=u+a*(w/2-.156)
    d.block((v,sign*1.019,h+.753),(.149,.122,.368),s.dark)
    b.block((v,sign*1.088,h+.681),(.106,.036,.153),s.alu)
    d.rod((v,-.957,h+.961),(v,.957,h+.961),.046,s.dark,10)
  if n==0:
   g.rounded((u,.381,h+1.024),(.819,.706,.214),.067,s.copper)
   b.block((u,.742,h+1.056),(.391,.034,.089),s.lamp)

def tower(s,g,d,b,k):
 # Keep the original tank body and its 12 faces. New top, drain,
 # liquid indicator, heavy insulation belt and transverse feeds.
 for h in (1.293,1.601,3.712,4.172):
  d.band((0,0,h),1.137,1.314,.157,s.dark,24)
  d.band((0,0,h),1.222,1.327,.048,s.alu,24)
 for h in (2.191,2.781,3.371):
  d.band((0,0,h),1.201,1.296,.176,s.rust if (k==1 and h==2.781) else s.fair,24)
 g.lathe((0,0,0),[(1.296,4.112),(1.211,4.32),(.988,4.438),(.769,4.511),(.625,4.529),(.625,4.716)],
         [s.fair,s.alu,s.fair,s.soot,s.copper],28)
 g.cyl((0,0,4.768),.556,.221,s.dark,24)
 d.band((0,0,4.843),.406,.573,.127,s.alu,24)
 for i in range(6):
  theta=i*tau/6.+.289
  with d.xf(r=theta),b.xf(r=theta):
   d.block((0.,-1.249,2.812),(.19,.199,2.777),s.dark)
   d.rod((0.,-1.354,1.624),(0.,-1.354,3.89),.079,s.alu,12)
   for z in (1.671,2.786,3.79):d.block((0.,-1.334,z),(.301,.196,.126),s.copper)
   if i in (0,3):
    d.block((-.43,-1.226,3.228),(.533,.214,.816),s.soot,.318)
    d.block((-.484,-1.325,3.218),(.327,.161,.572),s.copper,.318)
    b.block((-.558,-1.404,3.315),(.132,.1,.286),s.lamp if k!=1 else s.aqua,.318)
 d.rod((0.,-.011,4.87),(0.,-.01,5.057),.224,s.copper,20)
 d.hoop((0.,-.012,5.139),.286,.043,s.rust,24)
 if k!=2:
  d.rope([(.24,.106,4.718),(.351,.293,5.037),(.371,.61,5.199),(.374,2.596,5.199),(.364,2.92,5.037),(.237,3.132,4.76)],.102,s.alu,12)
 else:
  g.rod((.27,.178,4.412),(.32,.38,5.497),.113,s.alu,16)
  d.cyl((.32,.38,5.5),.173,.263,s.dark,18)
  d.cyl((.32,.38,5.694),.133,.197,s.red,20)
def remount(co):
 jetty=next(ob for ob in sc().objects if ob.name=='Jetty • north')
 dock=jetty.instance_collection
 assert not dock.library and not jetty.library
 from atelier.turntable import exchange,mill
 exchange(dock)
 mill(dock)
 n=seam(dock)
 for x,y,r,z,i in jobs:
  former=set(dock.objects)
  tender(dock,Air(),x,y,z,r,i)
  if i==4:
   # Conform the four short stops to the measured slope of the stone path.
   # The mesh is expressed in coordinates of the jetty, turned through pi.
   p=V((x,y,z+.001))
   adjust=M.Translation(p)@M.Rotation(math.atan(.126/75.98),4,'X')@M.Translation(-p)
   made=set(dock.objects)-former
   assert len(made)==3
   for ob in made:ob.data.transform(adjust);ob.data.update()
 print('Mooring • twins',len(jobs),n,'vertices exchanged',flush=True)
 s=Shop()
 from atelier.turntable import apron,transfer
 apron(s,dock)
 transfer(s,dock)
 g=Batch('Post • maintenance line',dock,bv=.022,seg=2)
 d=Batch('Post • every third valve',dock,bv=.006)
 b=Batch('Post • fuse links',dock)
 x,y,r,z,_=jobs[0]
 with g.xf((x,y,z),r),d.xf((x,y,z),r),b.xf((x,y,z),r):
  for n in (0,1):
   p=(-5.669-5*n,.0,.001)
   with g.xf(p),d.xf(p),b.xf(p):
    trailer(s,g,d,b,n==1)
 for index in (1,2):
  r=index*pi*.5+.777
  with g.xf((0,793,97),r),d.xf((0,793,97),r),b.xf((0,793,97),r):
   for side in (-1.,1.):
    for k in range(3):
     p=(side*13.,72.5+k*3.215,0.)
     with g.xf(p),d.xf(p),b.xf(p):tower(s,g,d,b,k)
    for k in (-1.,1.):
     x=side*14.61
     y=75.693+5.369*k
     d.cyl((x,y,2.037),.138,1.671,s.fair,18)
     d.cyl((x,y,2.94),.163,.207,s.lamp,20)
     d.cyl((x,y,2.555),.161,.174,s.rust,18)
    d.rod((x,70.343,2.627),(x,81.062,2.627),.069,s.dark,12)
    d.rod((x,70.341,1.944),(x,81.055,1.944),.059,s.alu,12)
    for i in (-1.5,-.5,.5,1.5):
     v=75.69+i*2.071
     d.cyl((x,v,1.897),.073,1.376,s.alu,12)
 for batch in (g,d,b):batch.finish()

