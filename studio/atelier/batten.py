"""Storage for the short practice batons in the sunward classroom.

The dock has an open front. A baton sits in the shallow lower cup and
leans against two lining strips. The throat of each U clears the wrap.
The original numbering and four empty bays remain.
"""
from lib.masonry import *
from lib.ornament import inscription

def cradle(g,metal,h,z,upper,full,ii,dim):
 # Two open arms of the lined clip. A narrower rebate at shoulder height.
 t=.026 if upper else .0418
 a=.0655 if upper else .079
 g.rounded((0,-.462,z),(.202,.043,.076),.014,h.trim,'XZ',8)
 g.rounded((0,-.489,z),(.174,.013,.057),.009,h.bronze,'XZ')
 with g.xf((0,-.554,z)),metal.xf((0,-.554,z)):
  g.block((0,a-.011,0),(.159,.019,.049),h.forge)
  metal.band((0,0,0),t+.004,a,.054,h.forge,48,True,0,pi)
  metal.band((0,0,0),t,t+.0042,.05,h.padding,44,True,0,pi)
  for off in (-.021,.02):
   metal.band((0,0,off),a-.001,a+.001,.002,h.brass,34,True,0,pi)
  for side in (-1,1):
   # Bronze shoe slides into the slot, narrow leather packing on the inside.
   dx=(a+t)*.5+.002
   g.rounded((dx*side,-.02,0),(a-t-.004,.042,.054),.004,h.forge)
   g.block((side*(t+.0021),-.0194,0),(.0042,.039,.049),h.padding)
   g.rounded((side*dx,-.0419,0),(a-t-.003,.007,.055),.0045,h.bronze,'XZ')
   for off in (-.016,.016):
    g.rod((side*(a-.009),-.0401,off),(side*(a-.009),-.0466,off),.00315,h.lightgold,16)
   g.block((side*(a+.0005),-.016,-.002),(.0025,.028,.015),h.brass)
   if side==(-1 if upper else 1):
    glow=(h.amber if ii in (1,8) else h.jade) if full else h.forge
    dx=side*(a+t)*.5
    g.rounded((dx,-.046,0),(.019,.004,.011),.003,h.gap,'XZ')
    g.rounded((dx,-.048,0),(.014,.0035,.0065 if not dim else .0035),.0017,glow,'XZ')
   else:
    g.block((side*(t+.013),-.0455,0),(.006,.002,.017),h.trim)
   g.rod((side*.091,-.472+.554,0),(side*.091,-.491+.554,0),.006,h.brass,16,.004)
  if not full:
   for side in (-1,1):
    g.block((side*t*.509,.92*t,0),(.002,.008,.028),h.brass)

def handle(g,c,h,i):
 # A leather wrap crosses the aluminium spine on a fine helical bias.
 metal=(h.steel,h.copper,h.bronze,h.steel)[i%4]
 stem=(h.copper,h.sand,h.umber,h.walnut,h.copper)[i%5]
 wrap=(h.padding,h.ebony,h.trim,h.padding)[i%4]
 g.lathe((0,0,0),[
  (.043,0),(.048,.004),(.048,.017),(.05,.022),(.05,.026),(.046,.03),
  (.046,.085),(.045,.088),(.044,.092),(.044,.096),(.048,.102),(.048,.115),
  (.036,.134),(.03,.15),(.029,.156),(.029,.239),(.034,.253),
  (.038,.263),(.038,.27),(.035,.276),(.035,.477),(.038,.484),(.038,.493),
  (.028,.509),(.027,.522),(.026,.53),(.0208,1.217),(.0214,1.232),(.025,1.236),
  (.026,1.244),(.039,1.253),(.042,1.266),(.042,1.399),(.041,1.409),(.036,1.426),
  (.027,1.437),(.015,1.443),(.004,1.446)],
  [h.forge,metal,h.brass,h.brass,metal,h.forge,h.forge,h.forge,h.trim,h.trim,metal,
  metal,h.brass,h.trim,h.umber,h.bronze,h.brass,h.bronze,h.trim,wrap,h.trim,
  h.brass,h.bronze,h.steel,metal,stem,metal,h.brass,h.trim,h.brass,metal,
  h.padding,h.padding,h.sand,h.sand,h.sand,h.sand],48)
 # Small differences in wear and hand winding. Keep the radius inside
 # both open jaws and skive the end of the band under the retaining ring.
 off=i*1.19
 N=13+(i%3)
 path=[(.0352*cos(u*tau*N+off),.0352*sin(u*tau*N+off),.279+.196*u) for u in np.linspace(0.,1.,N*30)]
 c.rope(path,.00142,h.walnut if i%2 else h.umber,6)
 for sign in (-1,1):
  for z in (.278,.477):
   c.hoop((0,0,z+sign*.0021),.03575,.00121,h.steel,40,6)
 for k in range(12):
  with c.xf(r=k*tau/12+off):
   c.rounded((0,-.0462,.058),(.014,.003,.052),.003,metal if k%3==0 else h.trim,'XZ',4)
 for z in (.115,.153,.239,.258,.491,.528,.585,1.235,1.271,1.389):
  r=.047 if z==.115 else .029 if z in (.153,.239) else .036 if z==.258 else .0377 if z==.491 else .0261 if z==.528 else .0256 if z==.585 else .0241 if z==1.235 else .0417
  c.hoop((0,0,z),r,.00193,h.brass if z in (.153,.239,1.235) else metal,36,7)
 with c.xf(r=(i%3-1)*.47):
  c.block((0,-.0291,.188),(.014,.006,.056),h.bronze)
  c.rod((0,-.028,.210),(0,-.036,.210),.0082,h.trim,20)
  c.rod((0,-.034,.210),(0,-.037,.210),.0046,h.brass,20)
 for k in range(1+i%3):
  c.hoop((0,0,.56+.006*k),.0258,.00093,h.trim,36,6)
 for k in range(10):
  with c.xf(r=k*tau/10+off):
   c.rounded((0,-.042,1.33),(.01,.002,.087),.003,h.umber,'XZ',4)
 g.lathe((0,0,0),[(.0408,1.406),(.043,1.415),(.042,1.44),(.038,1.461),(.031,1.474),(.023,1.479),(.014,1.482),(.003,1.484)],h.sand,40)
 c.hoop((0,0,1.42),.0427,.00123,h.bronze,40,6)

def slots(g,co,h,plain=False):
 c=Batch('Training   /   tension rings, braid and thumb switches',co,bv=.00048,seg=2)
 m=Batch('Training   /   turned supports and wood',co)
 for i in range(11):
  x=(i-5)*.26
  full=i%4!=0 and i!=7
  with g.xf((x,0,0)),c.xf((x,0,0)),m.xf((x,0,0)):
   # Enamel index tablet, position rail and set-back panel.
   if not plain:
    c.rounded((0,-.363,1.47),(.249,.021,2.116),.03,h.trim,'XZ')
    c.rounded((0,-.375,1.477),(.222,.011,2.084),.02,h.walnut if i%3 else h.ebony,'XZ')
    c.rounded((0,-.385,2.369),(.145,.014,.087),.01,h.bronze,'XZ')
    c.rounded((0,-.392,2.369),(.135,.009,.077),.009,h.trim,'XZ')
    inscription(c,(0,-.399,2.369),.091,.043,.007,h.brass,i+27,3)
    for side in (-1,1):
     c.block((side*.109,-.3812,1.431),(.0021,.002,1.419),h.bronze)
     for z in (1.145,1.867,2.176):
      c.block((side*.112,-.45,z),(.007,.008,.04),h.trim)
   # Bottom of the shaft rests on the cup at +.794 m.
   m.lathe((0,-.554,0),[(.071,.757),(.071,.765),(.067,.77),(.067,.794),(.059,.803),
           (.053,.803),(.053,.794),(.002,.794)],
           [h.brass,h.bronze,h.trim,h.bronze,h.brass,h.padding,h.padding],44)
   for z in (1.145,1.867):cradle(c,m,h,z,z>1.5,full,i,plain)
   if full:
    with m.xf((0,-.554,.794)),c.xf((0,-.554,.794)):handle(m,c,h,i)
 c.finish();m.finish()

def refit():
 from sets.practice import cellier
 prev=db.collections['Practice • equipment press']
 posts=[o for o in sc().objects if o.instance_collection==prev]
 assert len(posts)==2,len(posts)
 sc()['Variant']+='+batten'
 newer=cellier(House())
 for o in posts:o.instance_collection=newer

