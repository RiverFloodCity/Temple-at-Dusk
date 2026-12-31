"""The lower courses as seen from the procession. Dimensions in metres.
An inset stone plaque with separate squeezed edge, pins and retaining strip.
The bottom mould is drawn to the earlier footprint at every bed joint.
"""
from lib.masonry import *
from lib.ornament import inscription

def moulding(h,co,mode,rich):
 # Height, projection from the stone core, finish of the following rise.
 # Eased arrises flank the two deeply recessed dry joints. The projecting
 # brass line catches the travelling streak of sun at ankle height.
 g=Batch('Stereotomy   /   return at the base',co)
 if rich:
  bed=[
   (-.658,.31,h.blueshale),(-.082,.31,h.stainstone),(.014,.304,h.stainstone),
   (.020,.304,h.trim),(.024,.294,h.trim),(.032,.294,h.bronze),
   (.035,.304,h.bronze),(.053,.300,h.stainstone),(.061,.298,h.stainstone),
   (.103,.255,h.cha),(.108,.251,h.cha),(.117,.250,h.cha),(.231,.243,h.cha),
   (.237,.242,h.basalt),(.241,.231,h.gap),(.246,.231,h.trim),(.25,.244,h.trim),
   (.255,.244,h.cha),(.261,.242,h.cha),(.298,.237,h.lightgold),
   (.303,.237,h.wear),(.321,.236,h.patina),(.327,.234,h.ink),(.329,.223,h.ink),
   (.333,.221,h.wear),(.422,.211,h.wear),(.429,.21,h.gilt),(.432,.209,h.gilt),
   (.437,.208,h.cha),(.484,.169,h.cha),(.488,.166,h.cha),
   (.539,.148,h.cha),(.546,.143,h.ink),(.551,.139,h.ink),
   (.558,.14,h.fawn),(.564,.142,h.fawn),(.657,.101,h.fawn),
   (.667,.097,h.bronze),(.672,.093,h.bronze),(.677,.092,h.patina),
   (.687,.091,h.gilt),(.691,.091,h.fawn),(.747,.088,h.fawn),(.754,.086,h.patina)]
 else:
  bed=[(-.658,.31,h.blueshale),(-.082,.31,h.stainstone),(.062,.298,h.stainstone),(.108,.25,h.cha),
       (.261,.242,h.cha),(.304,.236,h.acc),(.333,.222,h.wear),(.434,.21,h.wear),(.488,.166,h.cha),
       (.548,.144,h.grey),(.677,.092,h.fawn),(.754,.088,h.patina)]
 rings=[]
 for z,d,_ in bed:
  r=.819+.23*d
  rings.append([(x,y,z) for x,y in rounded(3.953+2*d,3.953+2*d,r,54)])
 g.rows(rings,[m for z,d,m in bed],cap=True,sm=True)
 p=g.finish()
 p.data.set_sharp_from_angle(angle=rad(6.))
 if not rich:return
 # Restrained interruptions on the long flats show how the cast strip
 # is held. Offset the stone seams from the brass ones.
 q=Batch('Joinery   /   folded copper and inset cramps',co,bv=.00082,seg=2)
 for side in range(4):
  with q.xf(r=side*pi/2):
   for k in [-1,1]:
    # Follow the slope of the toe in local Y. Negative Y faces the nave.
    x=k*1.071
    q.taper(x,-2.227,.112,.238,.006,.003,.006,.003,h.stainstone,0,.0078)
    q.taper(x,-2.220,.254,.298,.006,.003,.006,.003,h.stainstone,0,.005)
    q.taper(x,-2.199,.333,.431,.012,.003,.012,.003,h.trim,0,.012)
    q.taper(x,-2.147,.487,.547,.006,.004,.006,.004,h.stain,0,.027)
    q.taper(k*.813,-2.120,.563,.667,.005,.003,.005,.003,h.umber,0,.045)
    for t in (-1,1):
     with q.xf((x+t*.031,-2.195,.383),(pi*.5-.12,0,0)):
      q.cyl((0,0,.001),.0081,.009,h.trim,18)
      q.cyl((0,0,.007),.0059,.004,h.gilt,18)
   # A single flush swallow-tail was let into a damaged block.
   if side==(mode*3)%4:
    with q.xf((-1.074,-2.223,.195),(.061,0,0)):
     q.extrude([(-.065,-.024),(-.019,-.011),(.019,-.011),(.065,-.024),
        (.065,.024),(.019,.011),(-.019,.011),(-.065,.024)],-.006,.012,h.bronze,'XZ')
 q.finish()

def tablet(g,h,k,mode):
 z=1.806
 g.rounded((0,-1.835,z),(.771,.101,.529),.044,h.bronze,'XZ')
 g.rounded((0,-1.892,z),(.777,.038,.516),.039,h.trim,'XZ')
 g.rounded((0,-1.914,z),(.738,.027,.479),.03,h.umber,'XZ')
 nested(g,0,-1.927,z,.748,.487,[
   (0,-.02,h.bronze),(.007,.004,h.brass),(.013,.007,h.gilt),
   (.019,.006,h.trim),(.027,-.001,h.umber)],radius=.034)
 marks=[v for v in sc().get('Variant','').split('+') if v in ('zenithmark','cutmark')]
 if marks:
  from atelier.die import strike
  strike(g,h,k,mode,marks[0])
 else:inscription(g,(0,-1.937,1.828),.634,.188,.024,h.gilt,k+2,5)
 for u in (-1,1):
  for v in (-1,1):
   with g.xf((u*.315,-1.929,z+v*.162),(pi/2,0,0)):
    g.band((0,0,.0005),.009,.015,.004,h.bronze,28)
    g.lathe((0,0,0),[(.008,-.002),(.008,.004),(.006,.006),(.003,.0065)],h.lightgold,16)
 # Two broken inlays, one of which registers the type of stone behind.
 for u in (-1,1):
  g.block((u*.18,-1.929,z-.146),(.189,.006,.005),h.gilt)
 for i in range(mode+1):
  g.block(((i-mode/2)*.022,-1.93,z-.146),(.008,.007,.014),h.brass)

def refit_columns(choice):
 """Look development, on a loaded file. Replace only the pier prototypes."""
 from sets.atrium import mats, equip_gate, great_column
 h=mats(equip_gate(House()))
 sc()['Variant']+='+'+choice
 for mode,name in enumerate(('Shale and rose','Silver and gold','Dried madder')):
  prev=db.collections['Axis   /   '+name]
  posts=[o for o in sc().objects if o.instance_collection==prev]
  newer=great_column(h,mode)
  assert posts,name
  for o in posts:o.instance_collection=newer

