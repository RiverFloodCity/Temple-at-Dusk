"""A pressure car arriving through the foot of the southern bay."""
from lib.masonry import *
from cast.motion import *
from cast.bench import where
GATE=-7.118
def opening(h,co,shot):
 # floor of the car lies over the drum casting. Doors have separate runners and overlapping tongues.
 car=(shot==15)
 g=Batch('Pressure car    /    three piece portal',co,bv=.0072,seg=3)
 j=Batch('Pressure car    /    bronze setting and floor markers',co,bv=.00197)
 shell=stone('Lift • pearl','#82695c',.273,'marble_01',2.7,.228,.177)
 jade=stone('Lift • green','#243438',.294,'marble_01',1.24,.199,.194,dark=True)
 with g.xf((0,GATE,0),pi),j.xf((0,GATE,0),pi):
  # gate lip: local -Y towards the seats
  for r,depth,w,d,ma in [(.123,.244,.116,.144,h.forge),(-.17,.37,.214,.191,h.tusk),(-.258,.167,.127,.26,h.bronze),(-.281,.122,.079,.292,h.lightgold)]:
   path=rounded(2.428+2*w,3.53+2*w,.301+w,14)
   g.border([(x,y+1.491) for x,y in path],r,depth,w,h.green if r>.1 else ma)
  for s in [-1,1]:
   g.taper(1.698*s,.167,-.137,3.403,.819,.878,.758,.796,h.grey,dy=.11)
   g.block((1.706*s,-.264,1.575),(.623,.148,3.197),h.umber)
   g.rounded((1.678*s,-.36,1.704),(.524,.134,3.267),.246,h.tusk,'XZ')
   for w0,z1,m,dim in [(.272,-.421,h.trim,2.51),(.214,-.442,h.lintel,2.405),(.157,-.462,h.walnut,2.33),(.057,-.472,h.globe,2.199)]:
    g.rounded((1.674*s,z1,1.869),(w0,.038,dim),w0*.497,m,'XZ',12)
   g.rounded((1.621*s,-.401,.268),(.591,.274,.63),.071,h.lacquer)
   for z0,d in [(.05,.07),(.441,.03),(.497,.019)]:g.rounded((1.621*s,-.405,z0),(.612,.28,d),.076,h.brass)
   for x in [1.398,1.47,1.902]:
    g.rod((s*x,-.361,.471),(s*x,-.361,3.18),.026,h.brass,12)
   # vestibule interior
   g.block((s*1.397,1.251,1.676),(.371,2.219,3.691),h.forge)
   g.rounded((s*1.231,1.344,1.716),(.118,2.124,3.47),.171,jade,'YZ')
   for y in np.linspace(.488,2.112,12):
    g.rounded((s*1.172,y,1.362),(.041,.097,2.614),.044,h.walnut,'YZ')
   for y in [.614,1.474,1.86]:
    g.rounded((s*1.113,y,1.481),(.161,.107,2.918),.034,h.lintel,'YZ')
    g.rounded((s*1.033,y,1.481),(.061,.057,2.709),.028,h.wick,'YZ')
   g.block((s*1.102,1.236,.077),(.196,2.118,.154),h.lintel)
   for y in [.632,1.377,1.926]:
    g.rod((s*.961,y,.966),(s*1.197,y,.966),.021,h.brass,16)
   g.rod((s*.961,.55,.966),(s*.961,2.138,.966),.034,h.brass,18)
   # a glowing call strip
   g.rounded((s*1.392,-.384,1.216),(.153,.09,.644),.044,h.bronze,'XZ')
   g.rounded((s*1.392,-.429,1.216),(.121,.016,.607),.036,h.screen,'XZ')
   for ii in range(5):
    g.rounded((s*1.392,-.44,1.114+.076*ii),(.066,.007,.037),.009,h.white if ii==4 else h.lightgold,'XZ')
   j.rod((s*1.392,-.445,1.015),(s*1.392,-.422,1.015),.024,h.jade,28)
   for y in [.241,.353]:
    g.rod((s*1.179,y,.181),(s*1.179,y,3.122),.026,h.steel,16)
  for y,w,d,m in [(-.319,.133,.006,h.brass),(-.253,.032,.005,h.bronze),(-.098,.219,.004,h.forge),(0,.023,.003,h.gap),(.139,.229,.004,h.bronze),(.277,.012,.006,h.brass)]:
   j.block((0,y,.002),(2.857,w,d),m)
  for k in range(16):j.block((0,-.223+k*.03,.007),(2.518,.008,.003),h.steel)
  g.block((0,1.187,3.502),(3.174,2.227,.244),h.lintel)
  g.rounded((0,1.29,3.381),(2.18,1.842,.147),.422,h.walnut)
  g.rounded((0,1.29,3.303),(2.08,1.739,.076),.382,h.globe)
  g.rounded((0,1.29,3.259),(1.98,1.657,.044),.349,jade)
  g.rounded((0,1.29,3.223),(1.263,1.226,.041),.255,h.white)
  g.block((0,1.57,-.065),(3.134,2.194,.137),h.slate)
  # rear chevron/physical window
  g.block((0,2.178,.41),(2.953,.211,.836),jade)
  g.block((0,2.178,3.136),(2.996,.211,.699),jade)
  g.block((0,2.174,1.823),(2.874,.012,2.051),glass('Sight glass','#ffd8b4',.143,.04))
  for x in [-1.088,0.,1.088]:
   g.block((x,2.127,1.856),(.13,.165,2.179),h.lintel)
   g.block((x,2.025,1.841),(.043,.047,2.147),h.brass)
  for z in [.093,.771,.837,2.829]:g.block((0,2.066,z),(2.695,.182,.075),h.brass)
  g.rod((-1.093,1.964,.963),(1.093,1.964,.963),.034,h.brass,18)
  g.taper(0,.192,3.389,5.548,4.335,.953,4.1,.721,h.grey,dy=-.248)
  for z,d,H,w,m in [(3.414,.436,.121,4.601,h.umber),(3.529,.442,.062,4.454,h.brass),(3.565,.47,.019,4.433,h.lightgold),(4.102,.42,.948,4.401,shell),(4.636,.427,.216,4.422,h.bronze)]:
   g.block((0,-.186,z),(w,d,H),m)
  with g.xf((0,-.424,4.12),(pi*.5,0,0)):
   g.cyl((0,0,0),.45,.152,h.brass,72)
   g.cyl((0,0,.099),.407,.073,h.ebony,72)
   wheel(g,(0,0,.144),.389,.026,h.brass,h.copper,16)
  for i in (-1,1):
   for k in range(3):g.block((i*1.216,-.414,4.051+.071*k),(1.466,.087,.032),h.lintel)
 g.finish();j.finish()
 # the two motors are deliberately offset by two frames
 for si in (-1,1):
  d=Batch('Lift    /    leaf '+str(si),co,bv=.0033)
  d.rounded((0,.022,1.625),(1.331,.124,3.42),.064,h.bronze,'XZ')
  for s in [-1,1]:
   y1=.022+s*.061
   d.rounded((0,y1,1.63),(1.184,.05,3.271),.227,h.lintel,'XZ')
   d.rounded((0,y1+.023*s,1.631),(1.121,.044,3.197),.194,jade,'XZ')
   d.rounded((0,y1+.043*s,1.633),(1.034,.014,3.117),.156,h.ebony,'XZ')
   for xx in [-.43,-.397,.397,.43]:
    d.block((xx,y1+s*.056,1.651),(.013,.031,2.871),h.brass)
   for x in np.linspace(-.321,.321,6):
    d.rounded((x,y1+.046*s,1.563),(.088,.021,2.724),.043,h.walnut,'XZ')
    d.rounded((x,y1+.057*s,1.563),(.016,.01,2.586),.008,h.bronze,'XZ')
   with d.xf((-si*.627,y1+.074*s,1.538),(-s*pi/2,0,0)):
    d.lathe((0,0,0),[(.408,-.03),(.411,.009),(.393,.031),(.38,.034),(.347,.022),(.334,.012),(.315,.029),(.292,.022),(.27,.011),(.216,.004)],[h.trim,h.copper,h.brass,h.lintel,h.trim,h.brass,h.lightgold,h.brass,h.ebony],50,False,False,False,a0=-pi/2 if si>0 else pi/2,arc=pi)
    # two half disks meet at the seal
    d.extrude([(si*.287*cos(t),.287*sin(t)) for t in np.linspace(-pi/2,pi/2,48)],-.047,.054,h.trim,'XY')
    for t in np.linspace(-1.333,1.333,10):
     d.extrude([(si*r*cos(t+d0),r*sin(t+d0)) for r,d0 in [(.073,0),(.23,.061),(.255,0),(.23,-.061)]],.007,.014,h.lightgold,'XY')
  d.block((-si*.637,.01,1.569),(.034,.21,3.129),h.brass)
  leaf=d.finish((si*.662,GATE,0))
  if car and 'meridian' in sc().get('Variant','').split('+'):
   from sets.emboss import chase
   chase(leaf,si,'frost')
  for f,d0 in [(1,0),(10+si,0),(17+si,.146),(28+si,.859),(36+si,1.251),(41+si,1.282),(44+si,1.274),(83,1.274),(107,1.274),(119,1.274)]:
   key(leaf,'location',f,(si*(.667+(d0 if car else (1.275 if shot==16 else 0.))),GATE,0))
 panel(co,'Lift ceiling',(0,GATE-1.245,3.142),(0,GATE-.995,1.038),1.39,1.416,17,'#fcc78b',101)
 for s in (-1,1):
  panel(co,'Lift side',(s*.966,GATE-.491,1.709),(s*.28,GATE-1.112,1.397),.121,1.94,5.7,'#ffd495',139)
  panel(co,'Gate bounce',(s*1.495,GATE+.633,2.16),(s*.412,GATE+1.739,.817),.371,2.433,15,'#ffba8c',104)
 if 'foyer' in sc().get('Variant','').split('+'):
  panel(co,'Cool return off stone',(-1.093,-6.023,2.012),(-.346,-8.573,1.707),1.426,1.776,7.71 if 'studious' in sc().get('Variant','').split('+') else 12.13,'#cedcff',86)
  o=panel(co,'Return from window',(2.337,-4.068,2.24),(.066,-6.631,1.62),2.681,1.774,21.3,'#bdcfff',113)
  if 'egress' in sc().get('Variant','').split('+'):
   for f,u in [(1,1.),(50,.86),(67,.512),(81,.49),(104,.761),(120,.794)]:key(o.data,'energy',f,21.3*u)
def disembark(co,courteous=False):
 receive='receive' in sc().get('Variant','').split('+')
 for si,n in [(-1,'Oren'),(1,'Suvi')]:
  p=(si*.421,GATE-1.318-(.0 if receive else .102)*si,.002)
  a=Actor(n,co,p,180,suit='rest' if si<0 else 'ochre',lod=0,ceremonial=True)
  from cast.ceremony import formal_visit
  formal_visit(a)
  def glance(q,t,f):
   if a.edition==9:natural=q['arms'].copy()
   s0=step(f,35+si*4,55+si*5)
   s1=step(f,75+si*3,103+si*4)
   yaw0=(si*35.1)*(1-s0)+si*-14.*s1
   if si>0:
    # Gather the hands before stepping out. The forearms stay in front of the sash.
    # Her hand shape relaxes at the gold inlay on the floor.
    relax=step(f,68,117)
    breath=sin(.13*f-1.)
    p=V((-.113-.01*relax,-.29-.008*breath,1.091-.012*relax+.007*breath))+q['pelvis']
    q['arms']['R']=dict(at=p,pole=(-.47,.984,-1.),fingers=(.895,-.023,-.159-.061*relax),thumb=(.092,.29,.941),curl=(.22,.241,.237,.282,.31))
    q['arms']['L']=patch(q['arms']['L'],dict(at=V((.133-.002*relax,-.319-.008*breath,.9958-.018*relax+.007*breath))+q['pelvis'],pole=(.714,.768,-.86),fingers=(-.955,-.04,-.26),thumb=(-.449,-.248,.841),curl=(.255,.243,.281,.301,.351)),1.)
    q['head']=V(q['head'])+V((3.14*step(f,85,67),0,-6.24*pulse(f,76,25)))
   else:
    # First through the door. A short, angled invitation, just clear of the sash.
    invite=step(f,3,28)*step(f,74,44)
    hand=dict(at=(-.302,-.39,1.165+.044*pulse(f,38,9)),pole=(-.56,.47,-.87),fingers=(-.75,-.814,.13),thumb=(.721,-.651,.256),curl=(.196,.13,.216,.267,.334))
    if courteous:
     invite=step(f,9,28)*step(f,68,43)
     phi=step(f,12,29)*step(f,61,42)
     hand=dict(at=cue(f,[(1,(-.291,-.207,.984)),(18,(-.261,-.303,1.121)),(28,(-.292,-.393,1.201)),(36,(-.333,-.404,1.174)),(45,(-.38,-.371,1.109)),(56,(-.331,-.274,1.047)),(70,(-.297,-.183,.902))]),
       pole=(-.433,.467,-.943),fingers=(-.73+.168*phi,-.76,.19+.073*pulse(f,31,6)-.58*step(f,39,61)),thumb=(-.796*phi,-.446+.934*phi,.91-.644*phi),curl=(.146,.126,.133,.197,.243))
     # A small, asymmetrical opening of the palm.
     q['chest']=V(q['chest'])+V((.93*invite,1.42*invite,-4.9*invite))
    q['arms']['R']=patch(q['arms']['R'],hand,invite)
    if courteous:
     q['arms']['R']['lift']=(-.001*invite,-.011*invite,.008*invite)
     q['arms']['R']['spread']=1.23+.31*invite
     q['arms']['R']['turn']=24.19*phi
     # Let the receiving look last until the end of the small hand movement.
     yaw0-=8.16*pulse(f,42,12.)
     q['arms']['L']['at'].y-=.052*pulse(f,40,30)
    q['arms']['L']['curl']=(.38,.232,.287,.344,.47)
    q['arms']['L']['thumb']=(.14,-.96,.12)
    q['chest']=V(q['chest'])+V((.97,1.24,-5.96*(1-s0)))
   q['head']=V(q['head'])+V((3.49*pulse(f,58+si*11,12)-1.6*s1,1.672*si*(1.-s0),yaw0))
   q['gaze']=(.61,si*(13.661*step(f,42,24)-.441-6.821*pulse(f,75+si*3,12)))
   if courteous and si>0:
    q["head"]=V(q["head"])+V((6.11*pulse(f,48,11),-2.23*pulse(f,46,9),4.26*pulse(f,39,16)))
   # They acknowledge the chair before taking their places.
   greeting=pulse(f,107 if si<0 else 114,13)
   q['head']=V(q['head'])+V((greeting*7.36,0,5.55*si*greeting))
   q['chest']=V(q['chest'])+V((3.72*greeting,0,1.63*si*greeting))
   q['express']['smile']=.087*(1-s0)+.021
   q['express']['brow']=.076+.123*pulse(f,46-si*12,11)
   if receive:
    from cast.admission import ceremony
    ceremony(a,q,f)
   if a.edition==9:
    # Free both lobes to pass over the chest. The forward hand turns
    # in to acknowledge the invitation, then falls with the first step.
    q['arms']=natural
    gesture=step(f,29,45)*step(f,72,49)
    for sj,side in SIDES:
     arm=q['arms'][side]
     open_left=step(f,51,23) if sj>0 else 0.
     if sj>0 and 'nodding' in sc().get('Variant','').split('+'):
      open_left=step(f,59,34)
     arm['at']=V(arm['at'])+V((.011*sj+.044*open_left,.012+.085*open_left,.014*open_left))
     if sj>0:arm['pole']=V((.412,.86,-.51))
     arm['thumb']=(-sj*.079,-1.,.266)
     arm['curl']=(.229,.191,.221,.266,.317)
    q['arms']['R']=patch(natural['R'],dict(at=V((-.319,-.278,1.027))+q['pelvis'],fingers=(.363,-.628,-.821),pole=(-.452,.792,-.676),thumb=(.276,-.927,.41),curl=(.229,.074,.116,.179,.216)),gesture*.829)
  if receive:
   walk(a,stepframes=13.84 if si==1 else 14.3,phase=22+si*1,start=29 if si<0 else 38,speed=1.014 if si<0 else .87,stop=106 if si<0 else 114,sway=.66,acting=glance,blinks=[33 if si<0 else 46,103 if si<0 else 93],every=1)
  else:walk(a,stepframes=13.84 if si==1 else 14.3,phase=19+si*2,start=27+si*6,speed=.968 if si<0 else .883,stop=102 if si<0 else 112,sway=.73,acting=glance,blinks=[32 if si<0 else 47,103 if si<0 else 93])
def picture(a,co):
 if 'reveal' in a.variant or 'last' in a.variant:
  o=cam('XV  /  the calling light',(1.477,-3.448,1.461),(0,-7.074,1.501),52,co,3.7,3.863)
  if 'spangle' in a.variant:o.data.dof.aperture_fstop=5.02
  welcome="arrival" in a.variant
  travel(o,[(0,(.562,-4.017,1.573),(-.036,-7.081,1.619),(0,-7.113,1.54),49),(.221,(.831,-3.951,1.575),(-.053,-7.231,1.479),(.062,-8.352,1.685) if welcome else (.1,-7.79,1.56),44.4),(.403,(1.55,-4.069,1.609),(-.037,-7.172,1.461),(.017,-7.999,1.64) if welcome else (.04,-7.467,1.49),41),(.631,(2.737,-4.622,1.622),(.173,-6.437,1.412),(.007,-6.873,1.611) if welcome else (.203,-6.64,1.563),40),(.873,(3.77,-5.001,1.57),(.083,-5.611,1.411),(.195,-5.811,1.563) if welcome else (.313,-5.842,1.541),41),(1,(4.088,-5.11,1.551),(-.147,-4.623,1.415),(.332,-4.986,1.61),42)])
 elif 'track' in a.variant:
  o=cam('XV  /  crossing',(3.373,-4.881,1.333),(0,-6.684,1.56),46,co,4.1,4.38)
  travel(o,[(0,(2.758,-4.922,1.337),(.486,-7.006,1.663),(0,-7.15,1.55),42),(.266,(2.931,-5.071,1.371),(.291,-7.135,1.516),(0,-7.36,1.517),44),(.565,(3.336,-5.407,1.424),(.205,-6.589,1.413),(.32,-6.935,1.536),43),(.892,(3.912,-5.358,1.521),(.0,-5.472,1.396),(.35,-5.581,1.597),39),(1,(4.157,-5.197,1.548),(0,-4.74,1.411),(.41,-4.871,1.504),39)])
 else:
  o=cam('XV  /  floor 167',(-2.74,-4.697,1.392),(0,-7.1,1.218),36,co,4.6,3.96)
  travel(o,[(0,(-2.147,-4.588,1.384),(-.267,-7.111,1.591),(0,-7.1,1.49),42),(.372,(-2.737,-4.576,1.394),(-.144,-7.061,1.445),(0,-7.549,1.551),37),(.699,(-3.533,-4.476,1.393),(-.321,-6.138,1.388),(-.411,-6.344,1.631),41),(1,(-4.47,-4.216,1.387),(-.62,-4.996,1.341),(-.397,-4.982,1.631),49)])

def private_light(photo):
 # Pick up the lacquer of the far handrail and the warm reflections in
 # the two temples. A strip reflected in the eyes travels off at the door.
 people=collection('Reflectors • two arrivals',False)
 for o in sc().objects:
  if o.name.startswith(('Oren • ','Suvi • ')) or o.type=='CURVES' and o.name.split(' · ')[-1].split('.')[0] in ('Oren','Suvi'):
   if o.type in ('CURVES','MESH'):people.objects.link(o)
 def bounce(tag,p,to,size,w,col,spread,fall):
  o=panel(photo,'Reflection • '+tag,p,to,*size,w,col,spread)
  o.light_linking.receiver_collection=people
  o.visible_volume_scatter=False
  for f,r in fall:key(o.data,'energy',f,w*r)
  return o
 back=[(1,1.),(33,1.),(49,.87),(61,.22),(70,.0)]
 door=[(1,.23),(21,.66),(28,1.),(42,1.04),(55,.342),(64,.031),(72,.0)]
 for si in (-1,1):
  side='port' if si<0 else 'starboard'
  mark=(si*.37,-8.401,1.762)
  bounce('rim of the car '+side,(si*.867,-8.961,2.106),mark,(.242,.669),1.423 if si<0 else .736,'#93bfff',44,back)
  bounce('linen '+side,(-si*.779,-7.841,2.208),mark,(.613,.351),.513 if si<0 else .314,'#ffdfb4',33,door)
  bounce('inner rail '+side,(-si*.293,-8.175,1.823),mark,(.066,.133),.0291,'#f1f6ff',19,door)
  # Long soft glancing light from outside the car.
  lean=bounce('fan '+side,(-si*1.412,-6.627,2.044),(si*.392,-6.962,1.67),(.16,1.681),2.734,'#ffae70',43,[(1,.0),(29,.0),(49,.584),(65,1.),(82,.336),(90,.0)])
 print('DOOR LIGHT',len(people.objects),flush=True)

