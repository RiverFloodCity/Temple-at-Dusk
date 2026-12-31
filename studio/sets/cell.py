"""Lit for the afterimage, not the luminance of daylight. North side of the upper inhabited cornice."""
from lib.masonry import *
from lib.lookout import *
from cast.seated import *
# Bay 15 of the north clerestory, central mullion left at -1.347.
ORIGIN=(-156.15,354.48,425.83)
HALL=3.29
HANG=4.036
def surfacework(h,co):
 g=Batch('Quiet • lowered floor and shadow line',co,bv=.0042)
 g.block((0,-.57,-.17),(8.511,8.758,.165),h.basalt)
 for x in range(-4,4):
  for y in range(-4,3):
   floortile(g,(x+.5)*1.072,(y+.5)*1.123,0,1.072,1.123,h.basalt if (x+2*y)%7 else h.umber)
 for r,w,m in [(1.33,.026,h.brass),(1.425,.074,h.sand),(1.448,.017,h.trim),(1.657,.134,h.umber),(1.746,.016,h.copper),(1.762,.008,h.brass)]:
  g.band((0,-.156,-.002),r-w,r,.007,m,128)
 for i in range(24):
  with g.xf((0,-.156,.0024),i*tau/24):
   g.block((0,1.582,0),(.014,.124,.0013),h.sand)
 g.finish()
 # A woven roundel under the cushion. Dense radial channels catch the last grazing daylight.
 straw=surface('Reed mat','#806042',.71,.011,'rough_linen',.57,.341,.0012,scales=(1.43,.99,.82),Sheen_Weight=.134)
 g=Batch('Bound rush • braided circles',co)
 with g.xf((0,-.136,.01)):
  g.cyl((0,0,0),1.124,.019,straw,144)
  g.band((0,0,.011),1.066,1.125,.005,h.ebony,128)
  g.band((0,0,.012),.99,1.014,.003,h.umber,128)
  for i in range(72):
   r=.574+i*.00741
   g.hoop((0,0,.01),r,.0033,straw if i not in [50,51,52,65,66,67] else h.sand,156,7)
  for i in range(96):
   with g.xf(r=tau*i/96):
    g.block((0,1.087,.015),(.004,.026,.006),straw)
 g.finish()
 g=Batch('Dusky room • walls and chamfers',co,bv=.007)
 # Subtle warm clay and low timber dados. A dark bronze return guides the eye towards the niche.
 for p,r,w in [((4.08,-.554,0),-pi/2,7.96),((-4.08,-.554,0),pi/2,7.96),((0,-4.497,0),pi,8.72)]:
  with g.xf(p,r):
   g.block((0,.151,HANG*.5),(w,.336,HANG),h.sand)
   g.block((0,-.127,.278),(w,.188,.556),h.ebony)
   for j in range(8):
    x=(j-3.5)*w/8.
    g.block((x,-.237,.294),(w/8-.031,.052,.406),h.walnut)
    g.block((x,-.264,.291),(w/8-.069,.019,.331),h.umber)
   for z,d,b0,m in [(.043,.333,.086,h.ink),(.114,.313,.061,h.bronze),(.523,.321,.143,h.bronze),(.607,.362,.041,h.brass),(.659,.267,.077,h.lime),(3.154,.094,.027,h.copper),(3.232,.097,.066,h.umber),(3.44,.192,.271,h.red),(3.63,.253,.076,h.bronze),(3.81,.413,.313,h.sand)]:g.block((0,-d/2,z),(w,d,b0),m)
 for x in (-1,1):
  for y in (-1,1):
   with g.xf((3.716*x,(3.012 if y>0 else -4.112)*y if y>0 else -4.112,0),-atan2(x,y)):
    g.block((0,.153,HANG*.498),(1.33,.512,HANG),h.umber)
    g.block((0,-.132,2.062),(.931,.148,3.22),h.red)
    g.block((0,-.215,2.006),(.526,.043,2.738),h.umber)
    for s in (-1,1):g.rod((s*.312,-.246,.623),(s*.312,-.246,3.603),.026,h.bronze,12)
 g.block((0,-.55,4.143),(8.498,8.41,.414),h.lime)
 for x in range(-4,5):
  g.block((x*.877,-.55,3.871),(.128,8.14,.214),h.walnut)
  g.block((x*.877,-.55,3.754),(.071,8.14,.039),h.bronze)
 with g.xf((0,-4.139,0),pi):
  g.rounded((0,.01,1.28),(1.986,.251,2.821),.268,h.umber,'XZ')
  g.rounded((0,-.117,1.24),(1.696,.12,2.748),.168,h.brass,'XZ')
  for s in [-1,1]:
   g.block((s*.406,-.179,1.243),(.801,.063,2.632),h.forge)
   g.block((s*.413,-.216,1.244),(.713,.056,2.519),h.walnut)
   g.rod((s*.243,-.274,.724),(s*.243,-.274,1.523),.016,h.copper,10)
 g.finish()
def vaulted(h,co):
 # A small plastered apse in the officer's side of the room, partly in reflected light.
 clay=stone('Niche • clay','#b06f49',.662,'white_plaster_02',1.946,.067,.186)
 g=Batch('Blind arch • stratified plaster',co,bv=.0068)
 with g.xf((2.23,HALL,0)):
  g.block((0,.241,2.011),(3.867,.482,4.079),h.sand)
  for z,w,d,h0,m in [(.192,3.81,.587,.39,h.umber),(.424,3.676,.669,.076,h.bronze),(.49,3.652,.691,.051,h.brass),(.551,3.713,.694,.076,h.lime),(3.711,3.431,.587,.623,h.sand),(3.462,3.413,.573,.083,h.umber)]:g.block((0,-.123,z),(w,d,h0),m)
  z=2.004;r=.914
  for s in [-1,1]:
   g.block((s*1.494,-.239,1.95),(.884,.53,2.84),h.sand)
   g.block((s*1.289,-.287,2.012),(.218,.661,2.69),h.red)
   g.block((s*1.374,-.636,2.021),(.03,.072,2.583),h.brass)
  g.rounded((0,-.037,1.849),(1.977,.114,2.297),.871,clay,'XZ')
  for i,(a,b0,d,ma) in enumerate([(r-.069,r+.003,.184,h.umber),(r+.003,r+.026,.207,h.brass),(r+.026,r+.167,.318,h.sand),(r+.167,r+.189,.371,h.bronze),(r+.189,r+.251,.439,h.umber)]):
   archribs(g,(0,-d/2-.043,z),a,b0,d,ma,47)
   for s in (-1,1):g.block((s*(a+b0)/2,-d/2-.043,1.263),(b0-a,d,1.488),ma)
  # projecting sill and an old throwing vessel in the half light
  g.rounded((0,-.309,.62),(2.037,.892,.158),.062,h.umber)
  g.rounded((0,-.324,.707),(2.182,.934,.053),.072,h.bronze)
  for s in (-1,1):
   g.taper(s*.773,-.466,.713,1.061,.132,.158,.111,.137,h.umber)
   g.cyl((s*.773,-.466,1.07),.078,.033,h.copper,24)
 g.finish()
 celadon=surface('Green fired glaze','#335052',.252,.117,'granite_tile_03',.475,.281,.00024,Coat_Weight=.31,Coat_Roughness=.166)
 g=Batch('A single bowl in the recess',co)
 g.lathe((2.23,HALL-.443,.742),[(.125,0),(.126,.018),(.094,.04),(.103,.062),(.183,.078),(.275,.119),(.312,.171),(.335,.238),(.325,.241),(.31,.184),(.274,.141),(.197,.103),(.090,.082),(.002,.081)],celadon,78)
 g.hoop((2.23,HALL-.443,.978),.333,.0043,h.copper,76,7)
 g.finish()
 pool(co,'A glimmer from inside the arch',(2.201,HALL-.536,2.781),(2.21,HALL-.353,.78),41.81,'#ffbd7d',54,.915,.099)

def shades(h,co,v):
 g=Batch('West return • ventilation',co,bv=.0047)
 g.block((-1.837,HALL+.063,.235),(4.671,.612,.47),h.lime)
 g.block((-1.837,HALL-.129,.189),(4.721,.512,.375),h.umber)
 g.block((-1.837,HALL-.154,.394),(4.773,.701,.034),h.bronze)
 g.block((-1.837,HALL+.168,3.698),(4.722,.713,.706),h.umber)
 g.block((-1.837,HALL-.114,3.369),(4.809,.634,.173),h.bronze)
 for x,w in [(-3.739,.49),(-1.353,.469),(.437,.397)]:
  g.taper(x,HALL,.222,3.348,w,.467,w-.12,.328,h.umber)
  g.taper(x,HALL-.21,.393,3.311,w*.441,.109,w*.495,.117,h.bronze)
  for s in [-1,1]:
   g.rod((x+s*.325*w,HALL-.226,.457),(x+s*.319*w,HALL-.226,3.402),.022,h.brass,10)
  for z in [.493,.566,3.157,3.261]:g.block((x,HALL-.145,z),(w+.083,.396,.044),h.copper)
 for x in [-3.06,-1.111,.147]:
  g.rod((x,HALL+.059,.391),(x,HALL+.059,3.55),.024,h.forge,11)
 g.finish()
 # The slat linkage closes towards the end of the day. A narrow vertical shadow crosses the floor.
 for idx in range(15):
  z0=.514+idx*.199
  g=Batch('Cedar • louvre %02d'%idx,co,bv=.003)
  g.block((0,0,0),(4.031,.217,.04),h.walnut)
  g.block((0,-.109,.004),(4.022,.016,.021),h.bronze)
  for x in (-1.523,.148,1.284):
   g.block((x,.01,-.023),(.046,.157,.03),h.forge)
  o=g.finish((-1.632,HALL+.241,z0))
  for f,angle in [(1,-16.2),(34,-21.83),(77,-37.192),(110,-51.79),(132,-69.59),(144,-71.17)]:
   key(o,'rotation_euler',f,(rad(angle-.267*sin(.87*idx)),0,0))
 # Closing shade carried down its guides. A real occluder moves behind the slats.
 if 'slat' not in v:
  g=Batch('Solar curtain • bottom rail',co,bv=.003)
  g.block((0,0,2.247),(4.712,.118,4.518),h.sand)
  g.block((0,-.018,0.),(4.711,.146,.063),h.bronze)
  o=g.finish()
  for f,z in [(1,2.251),(33,1.743),(66,1.329),(105,.986),(131,.542),(144,.507)]:
   key(o,'location',f,(-1.532,HALL+.652,z))


def waxlight(h,co,p,height,seed,w):
 # The flame, light and hot shell follow the same irregular modulation.
 x,y,z=p
 R=random.Random(seed);U=R.uniform
 n=37
 wax=surface('Unbleached beeswax','#e8bd79',.396,0,None,.098,.11,.00019,Subsurface_Weight=.3,Subsurface_Radius=(1.,.68,.39),Subsurface_Scale=.013)
 wick=mat('Scorch','#251818',.671,0)
 lightwax=mat('Molten gold','#fedc97',.3,0,glow='#ff9644',power=1.46)
 g=Batch('Votive • wax',co)
 r=w/2.
 with g.xf(p):
  g.lathe((0,0,0),[(r*1.01,.0),(r*1.43,.006),(r*1.493,.014),(r*1.094,.019),(r*1.1,.025),(r*1.31,.033),(r*1.29,.042),(r*.99,.042)],h.bronze,40)
  g.hoop((0,0,.032),r*1.271,.002,h.brass,48,6)
  rows=[]
  for k,(rr,level) in enumerate([(1.,.03),(1.016,.056),(1.,height*.751),(1.,height-.031),(.99,height),(.923,height+.001),(.739,height-.006),(.494,height-.014),(.045,height-.014)]):
   row=[]
   for j in range(n):
    t=j*tau/n
    rib=sin(3*t+.41*seed)+.417*cos(t*7+.596*seed)+.28*sin(11*t+2.1)+.135*sin(16*t)
    l=level+rib*(.0058*exp2((k-4.55)/1.537))
    v=r*rr*(1.+rib*.009)
    row.append((v*sin(t),-v*cos(t),l))
   rows.append(row)
  g.rows(rows,[wax,wax,wax,wax,lightwax,lightwax,lightwax,lightwax],cap=True,sm=True)
  for i in range(5):
   t=U(0,tau);L=U(.034,.097);w0=U(.0013,.00357)
   q=V((sin(t),-cos(t),0))*(r-.0008)
   g.rope([q+Z*(height-.001),q+Z*(height-.037),q+Z*(height-L)],w0,wax,7)
   g.oval(q+Z*(height-L),w0*1.157,wax,9,6)
  g.rod((0,0,height-.018),(.002,0,height+.0014),.00128,wick,9,.0008)
 g.finish()
 hot=emit('Wick • hearth','#ffcc6d',19.41)
 cold=emit('Wick • rim','#ff731c',9.72)
 f=Batch('Flame • taper',co)
 rows=[]
 for k,(zz,r) in enumerate([(0,.0005),(.004,.0043),(.009,.0069),(.015,.0062),(.025,.0048),(.032,.0027),(.039,.0008),(.042,.0002)]):
  rows.append([(.00416*sin(zz*48)*zz*24+r*sin(t),r*cos(t),zz) for t in np.arange(0,tau,tau/13)])
 f.rows(rows,[cold,cold,hot,hot,hot,hot,cold],sm=True,cap=True)
 ob=f.finish((x,y,z+height-.002))
 l=light('Candle • reflected flame',(x,y,z+height+.033),'POINT',.564,'#ff963f',co,size=.024)
 base_lamp=U(.491,.867)
 for frame in range(-6,sc().frame_end+6,3):
  phi=frame*.218
  energy=.94+.064*sin(1.261*phi+seed)+.026*sin(phi*3.917)+.021*cos(.737*phi-.731*seed)+U(-.022,.015)
  bend=.076*sin(.291*phi+seed)+.027*cos(2.473*phi)+.064*sin(.115*phi)
  key(ob,'rotation_euler',frame,(bend*.52,bend*1.4,sin(.063*phi+seed)))
  key(ob,'scale',frame,(1.026,1.026,1.17*energy))
  key(l.data,'energy',frame,energy*base_lamp)
 return l
def votives(h,co,p):
 g=Batch('A small dresser • inlay and offerings',co,bv=.002)
 astral='fillet' in sc().get('Variant','').split('+')
 with g.xf(p,rad(15.87) if astral else 0.):
  carved='stillpoint' in sc().get('Variant','').split('+')
  narrow='offertory' in sc().get('Variant','').split('+')
  cornice(g,(0,0,0),.221 if narrow else .251 if carved else .274,.242 if narrow else .291 if carved else .341,[(-.019,.169,h.umber),(0,.179,h.umber),(.033,.166,h.bronze),(.056,.131,h.sand),(.106,.069,h.brass),(.123,.037,h.walnut),(.331,.008,h.walnut),(.356,.062,h.bronze),(.418,.152,h.umber),(.447,.186,h.copper),(.46,.19,h.walnut),(.501,.19,h.walnut)],.027)
  if astral:
   # Flush metal set into the edge. Turn the table, not the tray.
   for gap,w,metal in [(.022,.0036,h.brass),(.039,.002,h.copper),(.048,.00125,h.brass)]:
    panel=[rounded(.601-u,.622-u,.072-u*.5,11) for u in (gap,gap+w)]
    g.surround(panel[0],panel[1],.5002,.00116,metal,'XY')
   for z,w,metal in [(.489,.0024,h.brass),(.478,.0048,h.bronze)]:
    g.surround(rounded(.603,.624,.0715,3),rounded(.599,.620,.0695,3),z,w,metal,'XY')
   for si in (-1,1):
    for sj in (-1,1):
     with g.xf((si*.221,sj*.232,.5013),-si*sj*pi*.25):
      g.band((0,0,0),.012,.016,.00096,h.bronze,29)
      for a in range(4):
       with g.xf((0,0,.00004),a*pi/2):
        g.oval((0,.022,0),(.0032,.0119,.0007),h.brass,10,5)
      g.cyl((0,0,.0008),.0044,.0014,h.copper,12)
  g.cyl((0,0,.513),.252,.026,h.bronze,54)
  g.band((0,0,.528),.241,.261,.02,h.brass,64)
  g.band((0,0,.534),.237,.241,.007,h.trim,64)
 g.finish()
 for j,(x,y,w,k) in enumerate([(-.123,.061,.104,.217),(.061,.104,.083,.329),(.061,-.081,.118,.154)]):
  if carved:
   x,y=[(-.154,.022),(.016,.127),(.125,-.044)][j]
  waxlight(h,co,(p[0]+x,p[1]+y,p[2]+.528),k,975+j*411,w)
def daylight(co,v):
 # The window looks out of the inhabited cornice. The baffles stop the light, including specular rays.
 skyday(co,-35.6,2.63,11.09,'copper','#ffb975',.221,1.32,ambient=('#718ec3',.446),soft=.873,drama=.84)
 if 'test' not in v:
  district(ORIGIN,14,hour='peach',lanes=(-15,[(766,21,113,98,.033),(1383,-41,156,-94,.04)]))
 sky=panel(co,'Clerestory return',(-2.684,2.957,1.421),(.048,-.146,.841),1.356,2.271,53,'#9dcfff',126,.7)
 for f,t in [(1,1.),(42,.966),(93,.708),(127,.348),(144,.257)]:key(sky.data,'energy',f,44.12*t)
 panel(co,'Clay reflection',(-2.961,-.992,1.441),(.341,-.446,.89),1.663,1.438,12.76,'#ccddff',139,.592)
 panel(co,'Wall return / dusk',(.477,-3.192,1.99),(.03,-.021,.833),1.647,1.036,8.81,'#c8d6f9',118,.406)
 if 'rem' not in v:
  g=panel(co,'Low west • reflected lace',(-1.884,-.484,1.439),(.051,.175,.841),1.141,2.324,18.44,'#adbfff',111,.645)
  for f,t in [(1,1.),(56,.76),(102,.48),(130,.354),(144,.333)]:key(g.data,'energy',f,22.6*t)
  panel(co,'The far wall • straw',(1.046,-2.612,2.334),(-.281,.178,.743),1.734,1.21,9.361,'#ffd6af',119,.42)
 if 'dry' not in v:
  haze(co,(0,-.663,2.062),(8.212,8.481,4.301),.021,.552,'#d0cbc4',0)
  motes(co,(-3.06,-1.658,.187),(1.538,2.786,2.487),163,491,.486)
def camera(a,v):
 co=collection('00   /   One breath')
 cam('Cell • across the rug',(2.917,1.746,1.965),(-.376,-1.11,.912),26,co)
 cam('Cell • fabric',(-.736,-1.251,.746),(-.191,-.103,.416),62,co)
 cam('Cell • crease',(1.129,-2.819,1.059),(.0,-.111,.868),54,co)
 cam('Cell • stillness',(-2.776,-3.097,1.28),(-.05,.155,.966),38,co)
 o=cam('XIV   /   the last stripe',(-.55,-3.595,1.08),(.02,-.074,.847),53,co,5.,3.47)
 if 'decrescendo' in v:
  travel(o,[(0,(1.592,-2.542,.904),(-.353,-.142,.602),2.403,55.37),(.308,(1.517,-2.273,.867),(-.236,-.106,.601),2.652,59.22),(.637,(1.366,-2.003,.812),(-.119,-.058,.607),2.365,65.8),(1,(1.241,-1.789,.753),(-.035,-.031,.619),2.102,72.13)])
  # The rack is completed once. From there interpolate the optical
  # depth of the eyes so the focus does not run behind them.
  s=sc()
  for f in range(38,s.frame_end+2,4):
   s.frame_set(f)
   q=o.matrix_world.inverted()@V((.016,-.097,.701))
   key(o.data.dof,'focus_distance',f,-q.z-.002)
  s.frame_set(1)
  o.data.dof.aperture_fstop=4.13
 elif 'sundown' in v:
  travel(o,[(0,(1.563,-2.613,1.048),(-.293,-.169,.601),2.421,56.39),(.31,(1.464,-2.323,.93),(-.189,-.089,.601),2.692,60.34),(.694,(1.238,-2.014,.794),(-.087,-.057,.605),2.266,65.76),(1,(1.098,-1.853,.739),(-.037,-.016,.618),2.037,70.92)])
  o.data.dof.aperture_fstop=4.37
 elif 'lakelight' in v:
  travel(o,[(0,(1.34,-2.622,.987),(-.299,-.177,.605),2.197,55.8),(.342,(1.201,-2.31,.914),(-.204,-.116,.61),2.511,59.56),(.673,(1.013,-2.036,.849),(-.104,-.093,.607),2.184,63.95),(1,(.852,-1.779,.816),(-.047,-.061,.603),1.898,68.36)])
  o.data.dof.aperture_fstop=4.04
 elif 'cypress' in v:
  travel(o,[(0,(1.132,-2.673,1.065),(-.286,-.176,.618),2.066,57.8),(.34,(1.081,-2.493,.955),(-.219,-.128,.603),2.629,58.94),(.667,(1.024,-2.281,.856),(-.134,-.091,.591),2.387,61.05),(1,(.935,-2.127,.799),(-.075,-.061,.603),2.233,64.36)])
  o.data.dof.aperture_fstop=4.92
 elif 'mantis' in v:
  travel(o,[(0,(1.879,-2.618,1.161),(-.354,-.132,.604),2.411,57.36),(.36,(1.724,-2.441,1.049),(-.245,-.106,.584),2.829,57.08),(.67,(1.522,-2.227,.943),(-.172,-.084,.564),2.638,58.11),(1,(1.341,-2.034,.836),(-.118,-.037,.572),2.317,59.17)])
  o.data.dof.aperture_fstop=3.64
 elif 'stillpoint' in v:
  dx=.113 if 'fillet' in v else .061 if 'offertory' in v else 0.
  travel(o,[(0,(2.321,-3.895,1.441),(-.418-dx,-.177,.768),3.49,52.9),(.34,(2.28,-3.709,1.396),(-.351-dx,-.177,.742),4.014,51.6),(.68,(2.167,-3.55,1.318),(-.269-dx,-.165,.739),4.029,52.6),(1,(2.061,-3.387,1.284),(-.189-dx,-.157,.76),3.815,53.45)])
  o.data.dof.aperture_fstop=3.47
 elif 'oblique' in v:
  travel(o,[(0,(2.134,-3.882,1.403),(-.36,-.172,.786),3.31,53),(.34,(2.119,-3.693,1.397),(-.283,-.165,.757),3.889,51.5),(.68,(2.006,-3.501,1.286),(-.177,-.155,.756),3.85,52.1),(1,(1.925,-3.306,1.213),(-.092,-.171,.77),3.603,54)])
  o.data.dof.aperture_fstop=3.25
 elif 'ember' in v:
  travel(o,[(0,(2.023,-3.728,1.512),(-.327,-.153,.779),3.161,52),(.328,(1.846,-3.565,1.497),(-.264,-.166,.739),3.802,49),(.689,(1.537,-3.419,1.277),(-.178,-.178,.729),3.601,49.9),(1,(1.248,-3.279,1.205),(-.077,-.175,.758),3.328,51.2)])
  o.data.dof.aperture_fstop=2.88
 elif 'east' in v:
  travel(o,[(0,(1.097,-3.59,1.071),(-.111,-.111,.77),3.667,48),(.57,(.82,-3.464,1.163),(.021,-.148,.761),3.472,51),(1,(.584,-3.397,1.211),(.067,-.176,.799),3.366,53)])
 else:
  travel(o,[(0,(-1.891,-3.672,1.173),(.138,-.067,.735),4.031,48),(.45,(-1.481,-3.548,1.081),(.111,-.123,.716),3.723,48),(1,(-1.04,-3.414,1.031),(.091,-.128,.729),3.457,49)])
def build(a):
 h=House();v=a.variant.split('+');co=collection('13   /   A cell in the north gallery')
 surfacework(h,co);vaulted(h,co);shades(h,co,v)
 spot=(.391,-1.021,0) if 'east' not in v else (-.468,-1.133,0)
 if 'ember' in v:spot=(-.198,-1.437,.018)
 if 'offertory' in v:spot=(-.257,-1.468,.018)
 if 'mantis' in v:spot=(-.191,-1.085,.018)
 if 'cypress' in v:spot=(-.264,-.871,.018)
 if 'lakelight' in v:spot=(-.223,-.839,.018)
 if 'sundown' in v:spot=(-.26,-.948,.018)
 if 'decrescendo' in v:spot=(-.272,-.872,.018)
 votives(h,co,spot)
 if 'nocandle' not in v:
  o=panel(co,'Warm stone / haptic',(spot[0],spot[1]+.251,.798),(-.086,-.03,.801),.319,.261,2.474,'#ff9943',163,.742)
  for f in range(-3,154,3):key(o.data,'energy',f,3.227+.142*sin(.2841*f)+.056*cos(f*.871))
 z=-27.9 if 'ember' in v else -14.29 if 'east' not in v else 6.8
 if 'cast.Ruen.1' in v:
  from atelier.reedseat import cell
  if 'lakelight' in v:
   panel(co,'Reflected parchment',(-1.039,-1.112,.903),(.1,0,.574),.711,.654,3.29,'#ffecdc',121,.777)
   panel(co,'Blue return',(.817,-.351,1.374),(.016,.031,.61),.768,.911,3.182,'#92bcf4',143,.514)
  cell(co,h,7.29 if 'decrescendo' in v else 4.23 if 'sundown' in v else -3.39 if 'lakelight' in v else 1.72 if 'cypress' in v else z)
  daylight(collection('01  /  The moving light'),v)
  camera(a,v)
  if 'beeswax' in v:
   from atelier.candlewick import dress
   dress(sc())
  return
 cushion(co,'Hand sewn bolster',qq(Z,z)@V((0,-.163,.023)),fabric('584135','jacquard'),fabric('c29555','braid'),occupied='blank' not in v,rz=rad(z))
 if 'blank' not in v:

  r=Actor('Ruen',collection('40   /   The steward'),(0,0,.024),z,form='lotus',lod=0)
  meditation(r)
 daylight(collection('01  /  The moving light'),v)
 camera(a,v)

