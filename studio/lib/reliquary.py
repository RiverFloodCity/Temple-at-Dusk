"""Reading room furniture. Repeated carcase, individual personal effects.
Inset trays are a mixture of early leather book furniture and modern optics.
"""
from lib.masonry import *

def chair(h,g,x,y,t):
 with g.xf((x,y,0),t):
  g.lathe((0,0,0),[(.289,0),(.283,.044),(.187,.076),(.113,.11),(.072,.219),(.102,.317),(.241,.392),(.265,.416),(.249,.433),(.235,.497),(.206,.513),(.136,.521),(.055,.511)],[h.trim,h.bronze,h.walnut,h.bronze,h.bronze,h.walnut,h.brass,h.trim,h.padding,h.padding,h.padding,h.padding],44)
  for radius,z,r,m in ((.262,.417,.007,h.bronze),(.246,.466,.003,h.padding),(.249,.443,.004,h.lightgold),(.275,.046,.008,h.copper),(.087,.178,.011,h.trim)):
   g.hoop((0,0,z),radius,r,m,44,7)
  for i in range(28):
   with g.xf(r=i*tau/28):
    g.oval((0,.247,.454),(.005,.0047,.005),h.copper,9,5)

def lamp(h,g):
 # Seven vertical ribs, interrupted by smaller arches of punched metal.
 profile=[(.117,0),(.131,.014),(.141,.025),(.137,.036),(.093,.064),(.081,.087),(.073,.095),(.063,.105),(.051,.119),(.043,.224),(.051,.24),(.051,.263),(.071,.291),(.105,.326),(.135,.382),(.151,.399),(.142,.417),(.124,.436),(.089,.677),(.083,.719),(.061,.738),(.037,.747),(.037,.757),(.025,.77),(.023,.789),(.014,.803),(.004,.808)]
 materials=[h.trim,h.brass,h.bronze,h.umber,h.bronze,h.lightgold,h.trim,h.copper,h.walnut,h.copper,h.brass,h.bronze,h.walnut,h.umber,h.brass,h.bronze,h.trim,h.globe,h.globe,h.brass,h.walnut,h.lightgold,h.trim,h.copper,h.lightgold,h.brass]
 g.lathe((0,0,0),profile,materials,42)
 for r,z,w,m in ((.107,.056,.003,h.trim),(.062,.094,.008,h.brass),(.051,.138,.0036,h.brass),(.049,.192,.002,h.bronze),(.053,.232,.0048,h.trim),(.066,.279,.002,h.brass),(.089,.31,.005,h.copper),(.142,.385,.004,h.lightgold),(.144,.408,.004,h.lightgold),(.127,.436,.009,h.brass),(.122,.455,.0033,h.trim),(.089,.685,.003,h.trim),(.085,.714,.006,h.brass),(.064,.738,.004,h.lightgold)):
  g.hoop((0,0,z),r,w,m,42,7)
 for j in range(7):
  with g.xf(r=tau*j/7):
   g.rod((0,-.136,.413),(0,-.085,.728),.0072,h.bronze,9,.005)
   g.rod((0,-.14,.413),(0,-.09,.728),.002,h.lightgold,6)
   for s in (-1,1):
    g.rope(bez((0,-.095,.657),(.007*s,-.092,.681),(.02*s,-.086,.702),(.037*s,-.076,.712),9),.0034,h.bronze,7)
    g.rope(bez((0,-.117,.536),(.007*s,-.126,.477),(.037*s,-.121,.458),(.056*s,-.114,.436),12),.0038,h.trim,7)
    g.rope(bez((0,-.064,.276),(.013*s,-.113,.313),(.021*s,-.117,.356),(.021*s,-.137,.382),12),.0034,h.brass,7)
   g.oval((0,-.124,.5),(.008,.006,.013),h.copper,10,6)
   g.oval((0,-.143,.402),.0069,h.copper,12,7)
   g.rod((0,-.132,.039),(0,-.07,.086),.0036,h.brass,8,.006)
   g.oval((0,-.136,.031),.0068,h.trim,10,6)
   g.rod((0,-.051,.114),(0,-.046,.231),.0029,h.lightgold,6)
 
def frame(g,w,d,r,z,dz,m):
 a=rounded(w,d,r,7)
 g.rope([(x,y,z) for x,y in a],dz,m,7,loop=True)

def folio(h,g,seal=True):
 # Clasped hide around a separate dark cartridge, with a hinged thumb catch.
 for s in (0,.072):
  g.rounded((0,0,s+.007),(.493,.344,.014),.021,h.padding)
  frame(g,.488,.34,.02,s+.011,.0021,h.trim)
 g.rounded((0,0,.041),(.482,.321,.058),.015,h.ebony)
 g.rounded((-.235,0,.042),(.044,.341,.077),.021,h.padding)
 for j in (-.139,-.106,.106,.139):
  g.rounded((-.235,j,.043),(.047,.014,.082),.014,h.copper,'XZ')
 for i in range(4):
  g.rounded((0,0,.026+i*.0117),(.481,.328,.005),.018,h.bronze if i in (0,3) else h.trim)
 for s in (-1,1):
  for w in (-1,1):
   with g.xf((s*.216,w*.148,.088)):
    g.rounded((0,0,0),(.054,.036,.008),.008,h.brass)
    g.oval((0,0,.004),(.007,.007,.003),h.trim,10,6)
 frame(g,.422,.284,.027,.0861,.0017,h.lightgold)
 frame(g,.404,.269,.021,.0861,.0013,h.bronze)
 if seal:wheel(g,(0,0,.086),.099,.004,h.brass,h.trim,8,True,.14)
 for y in (-.089,.089):
  g.rounded((.198,y,.088),(.095,.035,.009),.008,h.trim)
  g.rounded((.247,y,.05),(.016,.034,.086),.008,h.copper,'YZ')
  g.rounded((.247,y,.049),(.022,.042,.029),.006,h.brass,'YZ')
  g.rod((.177,y-.021,.096),(.177,y+.021,.096),.0067,h.lightgold,8)

def optic(h,g,dim,open_left):
 g.rounded((0,0,.022),(.536,.367,.044),.029,h.ebony)
 g.rounded((0,0,.047),(.542,.369,.015),.031,h.copper)
 g.rounded((0,0,.056),(.525,.354,.009),.028,h.screen)
 frame(g,.504,.336,.023,.06,.0027,h.brass)
 for s in (-1,1):
  g.rounded((s*.226,0,.032),(.052,.381,.044),.009,h.trim)
  g.rod((s*.235,-.195,.035),(s*.235,-.184,.035),.0124,h.brass,18,.013)
 for j in range(5):
  g.block((-.157+j*.036,-.186,.023),(.016,.007,.008),dim if j else h.amber)
 rng=random.Random(3741)
 for j in range(11):
  x=-.176;y=.116-j*.023
  for i in range(rng.randint(2,4)):
   w=rng.uniform(.011,.044)
   g.block((x+w*.5,y,.0618),(w,.0042,.0018),dim if rng.random()>.14 else h.blue)
   x+=w+.008
 x=.104 if open_left else .12
 for i in range(4):
  g.band((x,.012,.0614),.033+i*.018,.036+i*.018,.0017,dim if i!=1 else h.blue,42,arc=5.628,a0=1.34*i)
 g.cyl((x,.012,.0618),.017,.002,h.amber,24)

def scribe(h,g):
 # Sleeve is made just long enough to let two canisters sit snugly in the jaws.
 g.rounded((0,0,.009),(.149,.323,.018),.016,h.walnut)
 g.rounded((0,0,.02),(.14,.302,.009),.015,h.padding)
 for y in (-.11,.11):
  for x in (-.042,0,.042):
   g.rounded((x,y,.031),(.011,.025,.03),.002,h.brass)
 for i,x in enumerate((-.021,.021)):
  with g.xf((x,.124,.04),(pi/2,0,0)):
   p=[(.005,0),(.009,.006),(.012,.009),(.012,.043),(.011,.045),(.012,.147),(.014,.151),(.014,.173),(.011,.178),(.011,.228),(.003,.253)]
   g.lathe((0,0,0),p,[h.brass,h.copper,h.trim,h.brass,h.walnut if i else h.ink,h.trim,h.blue if i else h.amber,h.brass,h.trim,h.brass],16)
   for k in range(4):g.hoop((0,0,.193+k*.008),.011,.0011,h.lightgold,16,5)
   g.rod((0,.011,.011),(0,.011,.09),.0029,h.copper,7)

def desk(h,index):
 n=collection('Lectern • '+str(index+1),False)
 g=Batch('Joinery • brass footings',n,bv=.0036)
 d=Batch('Sanctuary • inlay',n,bv=.00084)
 j=Batch('Bound optics',n)
 dim=emit('Archive • luminous index','#64b9ee',1.17)
 for si in (-1,1):
  cornice(g,(.753*si,0,0),.29,.537,[(0.,.054,h.slate),(.063,.041,h.brass),(.089,.026,h.umber),(.188,-.041,h.bronze),(.267,-.042,h.lime),(.609,-.018,h.umber),(.763,.07,h.walnut)],.052)
  for x in (-1,1):
   d.block((.753*si+x*.083,0,.451),(.032,.53,.392),h.trim)
   d.block((.753*si+x*.083,0,.451),(.011,.54,.392),h.brass)
 g.rounded((0,0,.775),(2.266,.838,.144),.082,h.ebony)
 g.rounded((0,0,.853),(2.248,.828,.036),.081,h.brass)
 g.rounded((0,0,.877),(2.236,.815,.044),.078,h.walnut)
 for r,z,m in ((.004,.72,h.brass),(.003,.813,h.copper),(.0019,.887,h.lightgold)):
  frame(j,2.269 if z<.85 else 2.237,.838 if z<.85 else .814,.08,z,r,m)
 frame(j,2.146,.735,.09,.899,.002,h.brass)
 for side in [0,1]:
  with d.xf(r=pi*side):
   for s in (-1,1):
    d.rounded((s*.517,-.42,.772),(.744,.013,.049),.019,h.forge,'XZ')
    d.rounded((s*.517,-.428,.772),(.721,.012,.028),.013,h.brass,'XZ')
    d.rounded((s*.517,-.435,.772),(.70,.005,.013),.006,dim,'XZ')
    for k in (0,1,2):
     d.block((s*(.241+.333*k),-.437,.771),(.018,.016,.041),h.bronze)
    for k in (0,1):
     d.rounded((s*(.956+.055*k),-.423,.779),(.028,.018,.106),.007,h.brass,'XZ')
     for z in (.748,.807):d.rod((s*(.956+.055*k),-.44,z),(s*(.956+.055*k),-.423,z),.006,h.trim,9)
   with d.xf((0,-.429,.774),(pi/2,0,0)):
    d.cyl((0,0,0),.083,.021,h.trim,32)
    wheel(d,(0,0,.011),.066,.01,h.lightgold,h.copper,8,False)
 with j.xf((.844,0,.891)):lamp(h,j)
 if index==0:
  with j.xf((-.592,-.054,.899),.136):optic(h,j,dim,True)
  with j.xf((.231,.046,.899),-.141):folio(h,j)
 elif index==1:
  with j.xf((-.634,-.003,.899),-.052):folio(h,j)
  with j.xf((.081,-.092,.899),.074):optic(h,j,dim,False)
  with j.xf((.535,-.026,.899),-.171):scribe(h,j)
 else:
  with j.xf((-.038,.053,.899),pi):optic(h,j,dim,False)
  with j.xf((-.636,-.028,.899),.162):scribe(h,j)
 for s in [-1,1]:
  chair(h,j,s*(.444+.061*(index==0)),s*(.923 if index==1 and s<0 else .827),s*.478)
 g.finish();d.finish();j.finish()
 return n

