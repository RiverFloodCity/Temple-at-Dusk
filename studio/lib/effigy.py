"""Casts for the north wall. Use the life casts only as an armature study, freeze in bronze,
then cut the long mantle, nimbus, finials and bases to architectural proportions."""
from lib.masonry import *
from cast.motion import *
from cast.props import hold

def founding_materials(h):
 h.cast=alloy('processional bronze','#8b6e4a','#315251',.396,.632,.733,.816)
 h.gilt=alloy('ceremonial gold','#c49d5e','#724928',.302,.792,.593,.863)
 h.wear=alloy('fire patina','#635041','#244447',.42,.68,.852,.974)
 h.stain=alloy('blue patina','#454037','#263d35',.554,.573,.94,.518)
 h.flesh=alloy('rubbed highlights','#bd9466','#42615b',.342,.679,.434,.771)
 h.sun=alloy('pale inlay','#efd19f','#74583d',.278,.821,.308,.512)

def founder(h,t):
 name=['Bearer of fire','Keeper of time','Singer of the passage','Keeper of tides'][t]
 if db.collections.get('A • '+name):return db.collections.get('A • '+name)
 co=collection('A • '+name,False)
 cast=collection('Pattern')
 # A quiet, inward inclination of the head, not the posture of a sentry on duty.
 ref=['Tisse','Voll','Salme','Una'][t];si=1 if t in (0,1) else -1
 side='L' if si>0 else 'R'
 suit=['archive','elder','chair','envoy'][t]
 flutes='flutes' in sc().get('Variant','').split('+')
 p=Actor(ref,cast,(0,0,0),0,suit=suit,lod=2,monument=flutes)
 H=p.H
 f=Batch('Votive   /   brasswork',co)
 arc=t in (0,3)
 if not arc:
  r=V((si*.013,-.217,.667))*H
  u=V((.041*si,-.061,1)).normalized()
  q=hold(p,r,u,(-si*.606,-1,-.14),s=side,other=-.162*H,forward2=(si*.544,-1,0))
 else:
  r=V((si*.211,-.165,.656))*H;u=V((si*.191,-.067,1)).normalized()
  q=hold(p,r,u,(-si*.133,-1,-.162),s=side)
  q['arms']['R' if si>0 else 'L']=dict(at=V((-.087*si,-.171,.699))*H,pole=(-si*.341,.31,-1),fingers=(si*.73,.118,.713),thumb=(-si*.653,.122,.636),curl=(.391,.148,.173,.18,.231))
 p.pose(1,head=(8.+t,si*3.,si*(14.61 if arc else 11)),chest=(-1.31,si*.8,si*(7 if arc else 3.9)),arms=q['arms'],pelvis=(0,0,.009),express={'blink':.872})
 sc().frame_set(1);b.context.view_layer.update()
 dg=b.context.evaluated_depsgraph_get()
 # Bake real posed pieces. Actors and armatures aren't dependencies of these sculptures.
 for ob in list(cast.all_objects):
  n=ob.name
  if ob.type!='MESH' or any(k in n for k in ['eyelashes','eyebrows','teeth']):continue
  e=ob.evaluated_get(dg)
  me=db.meshes.new_from_object(e,depsgraph=dg)
  o=obj('Bronze / '+n.split(' • ')[-1],me,co)
  o.matrix_world=e.matrix_world.copy()
  if flutes and any(label in n for label in ('Wrap over hip','Inner gown','Outer traveling coat')):
   # Place inlay against the actual cast. The changing arc length follows
   # each ridge and return; worn bronze catches light at the fracture of a fold.
   N=192;M=47
   assert len(me.vertices)==N*M
   def dotAt(i,j):return o.matrix_world@me.vertices[i*N+j].co
   wrap='Inner gown' in n
   for row,m,r0 in ((M-1,h.gilt,.00186),(M-4,h.sun,.00114)):
    f.rope([dotAt(row,j) for j in range(N)],H*r0,m,7,loop=wrap)
   if not wrap:
    for j in (0,4,N-1,N-5):
     f.rope([dotAt(i,j) for i in range(M)],H*(.00225 if j in (0,N-1) else .00137),h.gilt,8)
    # Inset linear sun rays and a twin geometric knot on the two hanging ends.
    if 'Wrap' in n and 'chase' in sc().get('Variant','').split('+'):
     for s in (1,-1):
      def relief(i,j):
       k=j if s>0 else N-1-j
       p=dotAt(i,k)
       d=p.copy();d.z=0;d.normalize()
       return p+.00053*H*d
      for j in [1,3]:
       f.rope([relief(i,j) for i in range(4,29)],H*.00049,h.sun,6)
      for j in [5,7]:
       f.rope([relief(i,j) for i in range(8,39)],H*.00067,h.gilt,6)
      for k in [31,37]:
       row=[]
       for i,j in ((-3,2),(-2,3),(0,4),(2,3),(3,2),(2,1),(0,0),(-2,1)):
        row.append(relief(k+i,j))
       f.rope(row,H*.00103,h.sun,7,loop=True)
       f.rod(relief(k-1,2),relief(k+1,2),H*.00165,h.wear,6,H*.00123)
    # Short dark pins lock the inlaid border over the hem.
    if 'Outer' in n:
     for j in range(2,N-3,3):
      z1,z2=dotAt(M-3,j),dotAt(M-4,j)
      f.rod(z1,z2,.0011*H,h.wear,6,.00141*H)
  for i,m in enumerate(me.materials):
   if m==p.band or m==p.gold or m==p.silver:ma=h.sun
   elif m==p.black or m==p.gem or m==p.strap:ma=h.stain
   elif m==p.trim:ma=h.gilt
   elif m==p.linen or m==p.mantle:ma=h.wear
   elif m==p.coat:ma=h.cast
   elif 'hair' in n.lower():ma=h.stain
   elif 'eyes' in n.lower():ma=h.cast
   elif 'Skin' in m.name:ma=h.flesh
   else:ma=h.cast
   me.materials[i]=ma
 for ob in list(cast.all_objects):db.objects.remove(ob,do_unlink=True)
 db.collections.remove(p.co);db.collections.remove(cast)
 with f.xf(r,u.to_track_quat('Z','Y'),H):
  top=[.496,.51,.489,.519][t]
  f.lathe((0,0,0),[(.015,-.646),(.017,-.576),(.012,-.515),(.011,-.266),(.015,-.252),(.012,-.238),(.011,.071),(.019,.078),(.017,.089),(.029,.094),(.027,.11),(.012,.114),(.011,top-.066),(.023,top-.058),(.018,top-.037),(.001,top)],[h.wear,h.gilt,h.cast,h.gilt,h.sun,h.cast,h.gilt,h.sun,h.gilt,h.sun,h.gilt,h.sun,h.gilt,h.sun,h.gilt],20)
  for i in range(12):f.hoop((0,0,.024-i*.019),.0115,.00132,h.gilt,20,5)
  for j in (-1,1):
   path=bez((j*.014,0,.113),(j*.053,0,.165),(j*.043,0,.181),(j*.012,0,.231),19)
   f.rope(path,[.004+.0047*sin(tau*i/37)**2 for i in range(19)],h.gilt,10)
 # Heavy back drapery falls from the raised shoulders to the base, covered on both sides by the niche.
 with f.xf(s=H):
  rows=[]
  for k in range(45):
   u=k/44;row=[]
   for j in range(71):
    t=j/70*pi
    fold=(.0125*sin(t*22+u*1.72)+.0051*sin(43*t-2*u)+.0032*sin(13*u+3*t))*u
    flare=.13*u*u
    x=(.124+.022*sin(u*pi)+flare+fold)*cos(t)
    y=.009+.082*sin(t)+fold-(.078*u**2+.015)*cos(t)**10
    z=.849*(1-u)+.0032-.017*sin(t)**2*(1-u)
    row.append((x,y,z))
   rows.append(row)
  f.rows(rows,h.wear,wrap=False,sm=True)
  for i in [0,1,5,11,60,65,69,70]:
   f.rope([row[i] for row in rows],.0038,h.gilt,8)
  for i in range(5):
   f.rope([V(v)+(V((0,0,.0036*i))) for v in rows[-1]],.0018,h.gilt,6)
  # An elliptical diadem passes behind each head.
  v0=p.j0('head')/H
  with f.xf((v0.x,v0.y+.074,.951),(pi/2,0,0)):
   for r,w,m in [(.116,.005,h.gilt),(.115,.002,h.sun),(.104,.0021,h.gilt)]:f.hoop((0,0,0),r,w,m,56,8)
   for i in range(15):
    with f.xf(r=(i-7)*.187):
     f.extrude([(-.004,.116),(.004,.116),(.006,.131),(0,.146 if i%2 else .161),(-.006,.131)],-.0024,.0066,h.gilt,'XY')
 f.finish()
 if 'burnished' in sc().get('Variant','').split('+'):
  from atelier.repousse import cast as chill, TITLES
  chill(co,TITLES.index(name))
 return co

def lantern(h):
 co=collection('Brass   /   votive beacon',False)
 g=Batch('Glass • petal cage and emitter',co,bv=.003)
 # Emits from an annular diffuser. One bollard is 1.49 m at normal scale.
 prof=[(.398,.0),(.406,.057),(.393,.079),(.319,.094),(.316,.129),(.287,.144),(.257,.295),(.211,.431),(.197,.715),(.205,.737),(.22,.793),(.292,.811),(.306,.878),(.328,.89),(.337,.951),(.288,.969),(.331,1.236),(.356,1.257),(.358,1.284),(.31,1.335),(.104,1.379),(.101,1.416),(.079,1.44),(.003,1.491)]
 g.lathe((0,0,0),prof,[h.basalt,h.brass,h.trim,h.bronze,h.ink,h.lime,h.lime,h.umber,h.lightgold,h.trim,h.bronze,h.umber,h.brass,h.bronze,h.trim,h.globe,h.lightgold,h.bronze,h.brass,h.trim,h.brass,h.brass,h.lightgold],36)
 for i in range(12):
  with g.xf(r=i*tau/12):
   g.rod((0,.303,.932),(0,.346,1.271),.018,h.bronze,8,.029)
   if i%3==0:g.rod((0,.26,.278),(0,.207,.737),.023,h.brass,8,.012)
 for z,r in [(.193,.289),(.409,.228),(.668,.204),(.696,.201),(.843,.318),(1.106,.321),(1.219,.344),(1.323,.335)]:
  g.hoop((0,0,z),r,.009,h.brass,42,8)
 g.finish();return co
