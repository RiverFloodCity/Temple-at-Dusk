"""Local second unit work only. All additions live in the loaded copy."""
from lib.craft import *
import bpy
def choose(*names):
 return [db.materials[n] for n in names]

def mantle():
 # The bronze veil hangs from a ribbed arch. A lifted centre keeps the brow in shadow.
 co=db.collections['A • Keeper of time']
 core,rim,pale,seam=choose(*['Metalwork • '+n for n in ['fire patina','ceremonial gold','pale inlay','blue patina']])
 g=Batch('02 • North gate | cast cowl, inner and outer fillet',co)
 def hood(u,v):
  a=abs(u);s=1 if u>=0 else -1
  t=min(1.,a/.676)*pi*.5
  end=max(0,(a-.676)/.324)
  fold=(.006*sin(u*29+v*2.65)+.0022*cos(u*48-v*1.53))*sin(v*2.81)
  x=s*(sin(t)*(.145+.033*v+fold)+end**1.53*.087)
  y=-.173+.294*v+.028*sin(t)**2+.019*v*sin(t)-end**1.3*.093
  z=1.81+(.175+.038*sin(3.13*v)+fold)*cos(t)-.224*v**3-.175*end-.018*abs(sin(u*8.49))*math.exp(-8*a)
  return V((.017+x*cos(.214)-y*sin(.214),-.024+y*cos(.214)+x*sin(.214),z))
 rows=[[hood(i/64,j/32)for i in range(-64,65)] for j in range(33)]
 g.rows(rows,core,wrap=False,sm=True)
 for j,r,m in [(0,.009,rim),(1,.0044,pale),(2,.007,seam),(3,.0043,rim),(7,.0032,rim),(8,.0018,pale)]:
  g.rope(rows[j],r,m,9)
 for i in range(-59,60,5):
  g.rope([row[64+i]for row in rows[3:]],.0028,rim if i%2 else seam,7)
 for i in range(-10,11):
  q=i*.084
  g.rope([hood(q+x,v) for x,v in ((0,.103),(-.019,.168),(0,.212),(.019,.168))],.0023,pale,6,loop=True)
 g.finish()
 f=Batch('02 • North gate | blade and sunrise',co,bv=.00145)
 with f.xf((.054,-.199,1.964),r=.214):
  f.extrude([(-.031,.036),(0,-.033),(.031,.036),(0,.111)],-.01,.016,rim)
  f.extrude([(-.021,.035),(0,-.013),(.021,.035),(0,.082)],-.011,.006,seam)
  f.extrude([(-.008,.035),(0,.013),(.008,.035),(0,.062)],-.013,.006,pale)
 f.finish()
def acanthus():
 # Each frond sits in the bay between two existing radial webs.
 dark,gold,light=choose('Metalwork • worked bronze','Metalwork • ceremonial gold','Metalwork • immemorial • highlights')
 for c in db.collections:
  if not c.name.startswith(('Axis   /   ','Crossing   /   ')) or not any(o.name.startswith('Drums') for o in c.objects):continue
  g=Batch('02 • Lotus | rolled edges and keels',c)
  for i in range(24):
   with g.xf(r=tau*(i+.5)/24):
    def point(t,s=0):
     z=19.557+.992*t
     r=1.418+.396*t+.237*t*t+.028*sin(pi*t)-s*s*.034
     w=.008+.115*(sin(pi*t)**.74)*(1.+.45*t)
     return V((w*s,-r,z))
    rows=[[point(j/24,k/6)for k in range(-6,7)] for j in range(25)]
    g.rows(rows,gold if i%3==0 else dark,wrap=False,sm=True)
    for k in [0,12]:g.rope([r[k]for r in rows],.0091,gold,8)
    g.rope([r[6]for r in rows],.013,light,8)
    g.oval((0,-1.39,19.532),(.064,.052,.061),gold,14,8)
    for h in [-1,1]:
     g.rod((h*.032,-1.377,19.53),(h*.14,-1.351,19.427),.011,gold,7,.008)
  for r,z in [(1.405,19.52),(1.371,19.413),(2.047,20.556)]:g.hoop((0,0,z),r,.017,gold,124,8)
  g.finish()
def scales(s):
 # Attach a calibrated inner dial to the existing rotating table.
 o=next(o for o in s.objects if o.name.startswith('Astrolabe • orbital scales'))
 g=Batch('02 • Almanac | 24 hour equator',o.users_collection[0],parent=o)
 mat,metal,ink=choose('Gold • hammered' if 'Gold • hammered' in db.materials else 'Metalwork • immemorial • highlights','Metalwork • temple gilt','Ebony • turned')
 with g.xf((0,0,5.112),r=(.0,.214,0)):
  g.band((0,0,0),2.057,2.233,.044,ink,177)
  for r in (2.05,2.231,2.309):
   g.hoop((0,0,.024),r,.011,mat,168,6)
  for i in range(120):
   with g.xf(r=tau*i/120):
    if i%5==0:
     g.extrude([(-.036,2.131),(0,2.066),(.036,2.131),(0,2.22)],-.026,.059,mat,'XY')
     g.rod((0,2.218,0),(0,2.316,0),.018,mat,8)
    else:g.block((0,2.165,0),(.008,.104 if i%2 else .061,.053),metal)
 g.finish()
def roofs(s,level):
 co=collection('02 • Cornice and roof | north dial')
 # Second sun low over the same side as the original, to bring detail to horizontal surfaces.
 light('Broken cloud • rake',(-1080,1350,593),'SUN',2.78 if level==1 else 4.6,'#ffd3a3',co,(0,0,0),3.1)
 light('Sky • soft return',(270,-452,1660),'SUN',.62,'#a8cdff',co,(0,0,0),29)
 core,edge,light0,base=choose(*['Temple • '+n for n in ['blued bronze','hammered orichalcum','amber inlay','marble']])
 g=Batch('02 • Four axial promenades | paired lamps and angled stone cheeks',co,bv=.052)
 for j in range(4):
  with g.xf(r=j*pi/2):
   for sign in [-1,1]:
    for i in range(12):
     y=93+i*21.
     with g.xf((sign*30.2,y,441.76)):
      g.taper(0,0,0.,1.97,2.08,3.8,1.41,2.49,core)
      g.block((0,0,1.94),(1.6,2.6,.23),edge)
      g.block((0,0,2.45),(1.19,2.27,.804),light0)
      g.block((0,0,2.94),(1.58,2.52,.28),edge)
      if i%3==0:
       g.taper(0,0,3,5.7,1.04,2.24,.31,.87,base)
       g.block((0,0,5.7),(.45,.95,.28),edge)
    for k in range(72):
     g.block((sign*26.14,80.4+k*3.63,441.625),(.77,3.59,.13),edge)
 g.finish()
def fit(k,s,live,level):
 if level>=2 and k=="S24":deck()
 if level>=2 and k in ("S07","S08"):indexes()
 if k=="S15" and live:
  for co in db.collections:
   if co.name.startswith(("Cast   /   02   /   Obi-Wan","Cast   /   09   /   Shaak","97    /   Eye light")):
    co.hide_render=co.hide_viewport=True
 if k=='S02':roofs(s,level)
 if k in ('S03','S05'):
  if 'A • Keeper of time' in db.collections:mantle()
  acanthus()
  if k=="S05":
   light("02 • Clerestory | bounce",(-4.6,31.1,16.21),"AREA",594,"#ffc788",s.collection,(-10,29.5,20.5),4.15,1.5)
 if k in ("S13","S25"):
  from atelier.leafcurl import windrows
  windrows(s,k)
 if k in ('S07','S08'):scales(s)
 b.context.view_layer.update()


def indexes():
 from lib.ornament import inscription
 from lib.finish import emit
 trim,amber,dark=choose('Metalwork • temple gilt','Metalwork • immemorial • highlights','Ebony • turned')
 glass=emit('02 • amber memory pin','#ffb353',2.18)
 numerals=emit('02 • fibre optic numerals','#ffcf8b',.73)
 # The row indicated on each shoe repeats at the end of an aisle.
 for c in db.collections:
  if not c.name.startswith('Records • case'):continue
  z0=.037;dz=.361
  g=Batch('02 • Archive | recessed case indexes',c)
  for i in range(1,10):
   for j in range(4):
    x=(j-1.5)*.79
    z=z0+i*dz
    g.rounded((x,-.155,z),(.252,.016,.047),.007,trim,'XZ',3)
    g.rounded((x,-.165,z),(.242,.008,.038),.004,dark,'XZ',2)
    g.block((x-.096,-.17,z),(.023,.002,.014),glass if (j+i)%5==0 else amber)
    inscription(g,(x+.012,-.171,z),.152,.019,.001,numerals,233+4*i+j,7)
    g.rod((x-.113,-.173,z),(x-.113,-.161,z),.0025,amber,8)
    g.rod((x+.113,-.173,z),(x+.113,-.161,z),.0025,amber,8)
    for s0 in [-1,1]:g.block((x+s0*.26,-.155,z),(.218,.005,.004),trim)
  g.finish()
def deck():
 from lib.finish import emit
 dark,ox,bright=choose('Landing plate • carbon joint','Landing plate • etching','Landing plate • glints')
 vis=emit('02 • Taxi light | continuous green','#aae9ff',2.84)
 stop=emit('02 • Hold | amber','#ff8a30',3.6)
 c=collection('02 • Berth | threshold indicators')
 g=Batch('02 • Berth | inset lights and two-way marking',c,bv=.00072)
 for x in [-10.71,-4.563,1.875,7.973,13.571]:
  for k in [-1,1]:
   with g.xf((x+k*.543,-1.496,.001)):
    g.rounded((0,0,.001),(.161,.263,.004),.026,dark)
    g.rounded((0,0,.0022),(.149,.25,.003),.023,bright)
    g.rounded((0,0,.0033),(.133,.219,.002),.016,ox)
    g.rounded((0,0,.004),(.109,.183,.002),.015,dark)
    for i in range(6):
     g.rounded((0,(i-2.5)*.026,.005),(.081,.018,.003),.005,vis if i!=0 else stop,n=2)
    for u in [-1,1]:
     for v in [-1,1]:g.cyl((.049*u,.099*v,.0046),.006,.0024,bright,8)
  for u in [-1,1]:
   g.block((x,-1.496+.148*u,.001),(.874,.011,.0011),bright)
   for r in range(3):
    xx=x+u*(.86+r*.17)
    g.extrude([(xx+u*dx,dy-1.496) for dx,dy in [(-.107,-.12),(0,-.12),(.069,0),(0,.12),(-.107,.12),(-.038,0)]],.00092,.001,ox,'XY')
 g.finish()

