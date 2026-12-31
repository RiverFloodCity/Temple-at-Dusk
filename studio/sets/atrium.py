"""Great Hall. Raised route over two sunken processional channels, three storeys, west clerestory.
Registered against the vestibule of sets.north, all dimensions in metres."""
from sets.north import *
from lib.statuary import plinth
START=8.225
SPAN=10.68
N=10
END=START+SPAN*N
TURN=START+SPAN*7.5
PX=10.488
QX=20.976
WX=27.716
H=22.306
def mats(h):
 h.rose=stone('rose column drums','#8f6651',.34,'marble_01',4.873,.171,.453,False,True)
 h.taupe=stone('aureole • veined','#aa8263',.379,'granite_tile_03',5.597,.127,.438)
 h.pear=stone('worn ochre • colonnade','#99523f',.36,'concrete_floor_worn_001',4.424,.162,.327,dark=True)
 h.fawn=stone('fawn • cloudy marble','#bda993',.361,'marble_01',5.563,.181,.325)
 h.dark=stone('Madrona • green stratum','#334345',.257,'marble_01',4.137,.19,.225,True,True)
 h.M=stone('Madrona • frost burnished','#b6987e',.237,'marble_01',5.79,.174,.228,True)
 h.cloud=stone('Madrona • silver burnished','#cfbea5',.221,'marble_01',4.26,.217,.253,True)
 h.coral=stone('Madrona • coral burnished','#874439',.254,'granite_tile_03',3.648,.182,.426,True,True)
 h.thick=stone('ceiling • claret','#663e34',.417,'grey_plaster_02',6.69,.168,.36,dark=True)
 h.lamp=emit('Arcade • molten metal','#ffbb62',4.14)
 h.aub=emit('Sun behind the veil','#fff1c8',15.42)
 h.pane=emit('Opal of the cloister','#c1d6ef',1.74)
 return h

def great_column(h,mode=0,inner=False):
 co=collection(('Axis   /   ' if not inner else 'Crossing   /   ')+['Shale and rose','Silver and gold','Dried madder'][mode],False)
 g=Batch('Drums',co,bv=.0094);d=Batch('Figure • gilt bands and nicks',co,bv=.0024)
 ox=h.stain;stone=[h.rose,h.taupe,h.pear][mode]
 # Square podium turns to eight facets and a shaft in true courses.
 spec=sc().get('Variant','').split('+')
 rich='ferrule' in spec and not inner
 lap=rich or 'lapidary' in spec or inner
 if lap:
  from atelier.inset import moulding,tablet
  moulding(h,co,mode,rich)
 else:
  cornice(g,(0,0,-.658),3.953,3.953,[(0,.31,h.blueshale),(.576,.31,h.stainstone),(.72,.298,h.stainstone),(.766,.25,h.cha),(.919,.242,h.cha),(.962,.236,h.acc),(.991,.222,h.wear),(1.092,.21,h.wear),(1.146,.166,h.cha),(1.206,.144,h.grey),(1.335,.092,h.fawn),(1.412,.088,h.patina)],.819,8)
 g.lathe((0,0,0),[(2.083,.746),(2.092,.788),(2.088,.842),(1.978,.871),(1.97,.894),(1.971,1.032),(1.857,1.071),(1.874,1.189),(1.802,1.237),(1.789,2.306),(1.903,2.427),(1.909,2.51),(1.874,2.54),(1.855,2.643),(1.734,2.727),(1.697,2.843),(1.696,2.936),(1.677,2.965),(1.642,3.146),(1.571,3.236)], [h.acc,h.cast,h.wear,h.umber,h.pale,h.trim,h.acc,h.trim,h.blueshale,h.acc,h.cast,h.trim,h.umber,h.pale,h.pale,h.gilt,h.acc,h.wear,h.patina],224 if lap else 64)
 for k in range(4):
  with g.xf(r=k*pi/2),d.xf(r=k*pi/2):
   g.rounded((0,-1.794,1.78),(1.282,.226,1.102),.083,h.acc,'XZ')
   g.rounded((0,-1.87,1.78),(1.147,.149,1.021),.071,h.patina,'XZ')
   nested(d,0,-1.931,1.78,1.112,.946,[(0,.012,h.gilt),(.041,.057,h.gilt),(.066,.073,h.stain),(.083,.017,h.wear),(.134,.022,h.bronze)],radius=.166)
   with d.xf((0,-1.981,1.795),(pi/2,0,0)):wing(d,(0,0,0),.361,.024,h.gilt,h.cast)
   for s in [-1,1]:
    for j in range(2):studs(d,(s*.581,-1.925,1.413+j*.744),3,(0,0,1),.069,.019,h.sun)
   # A flush housing and a thin plate of opal light.
   g.rounded((0,-1.576,5.039),(.639,.314,3.96),.278,h.stain,'XZ')
   nested(d,0,-1.714,5.039,.583,3.912,[(0,0,h.gilt),(.044,.06,h.acc),(.051,.102,h.stain),(.081,.06,h.cast),(.092,.016,h.umber)],radius=.261)
   d.rounded((0,-1.747,5.039),(.323,.081,3.594),.141,h.forge,'XZ')
   d.rounded((0,-1.796,5.039),(.139,.051,3.46),.067,h.quartz,'XZ')
   for z in [3.47,3.526,4.806,6.523,6.58]:
    d.block((0,-1.826,z),(.307,.053,.033),h.acc)
   for s in [-1,1]:
    g.taper(.359*s,-1.471,3.09,19.705,.113,.124,.051,.104,h.acc,.11*s,.25)
   with d.xf(r=pi/4):
    for k1 in (-2,-1,0,1,2):
     d.taper(k1*.107,-1.752,1.277,2.308,.081,.12,.056,.121,h.bronze)
    if rich:tablet(d,h,k,mode)
    else:
     d.block((0,-1.86,1.806),(.762,.136,.518),h.umber)
     inscription(d,(0,-1.936,1.827),.688,.193,.023,h.gilt,k+2,5)
 for z,r,w,m in [(.765,2.076,.027,h.gilt),(.945,1.971,.019,h.acc),(1.164,1.87,.032,h.acc),(2.467,1.924,.021,h.acc),(2.693,1.77,.03,h.cast),(3.144,1.656,.022,h.acc),(3.18,1.63,.021,h.acc),(3.233,1.578,.01,h.quartz)]:
  d.hoop((0,0,z),r,w,m,216 if lap else 80,10 if lap else 7)
 # Slight entasis and a true hairline joint between blocks.
 def R(z):
  u=sat((z-3.221)/16.201)
  return 1.562-.313*u+.056*sin(u*pi)
 for k in range(9):
  z0=3.211+1.78*k;z1=z0+1.769
  g.lathe((0,0,0),[(R(z0)-.008,z0),(R(z0),z0+.019),(R(z1),z1-.011),(R(z1)-.01,z1)],stone,148 if lap else 72)
  d.band((0,0,z1+.004),R(z1)-.121,R(z1)-.013,.032,h.stain,72)
  if k in (2,7):
   for dz in [-.113,-.042,.026,.11]:d.hoop((0,0,z1+dz),R(z1+dz),.023,h.cast if dz<0 else h.gilt,72,6)
 g.lathe((0,0,0),[(1.272,18.982),(1.356,19.072),(1.366,19.213),(1.313,19.363),(1.352,19.512),(1.449,19.661),(1.658,20.19),(1.954,20.546),(2.166,20.695),(2.246,20.761),(2.261,20.877),(2.19,20.924),(2.101,21.071),(2.239,21.256),(2.244,21.394),(2.125,21.481)],[h.acc,h.gilt,h.wear,h.cast,h.acc,h.taupe,h.taupe,h.cha,h.cast,h.gilt,h.wear,h.patina,h.acc,h.pale,h.trim],64)
 for k in range(24):
  with d.xf(r=tau*k/24):
   d.extrude([(-1.38,19.561),(-1.469,19.562),(-1.723,20.015),(-2.163,20.56),(-2.214,20.664),(-2.023,20.692),(-1.723,20.376)],-.071,.142,h.gilt if k%3==0 else h.wear,'YZ')
   if k%2==0:d.taper(0,-1.268,17.741,19.058,.027,.061,.254,.126,h.acc)
 for z,r in [(19.267,1.361),(20.976,2.175),(21.143,2.18)]:d.band((0,0,z),r-.044,r,.052,h.lamp,68)
 cornice(g,(0,0,21.343),4.122,4.122,[(0.,.057,h.stain),(.31,.057,h.bronze),(.409,.08,h.gilt),(.492,.162,h.fawn),(.917,.242,h.blueshale),(1.147,.25,h.cha)],.354,6)
 g.finish();d.finish()
 return co


def pavement(h,co):
 # The top platform remains at zero including all crossing routes. Between them are sunken beds.
 B=Batch('Load bearing slabs and joints',co,bv=.0031);d=Batch('Polished brass and porphyry',co,bv=.0019)
 F=Batch('The sunken walk',co,bv=.0137)
 rng=random.Random(271)
 half=SPAN*.5
 z=-.546
 B.block((0,END*.5+3,-1.288),(63,END+8,1.24),h.stainstone)
 dx=PX/6
 for k in range(-1,N+1):
  # Four steps per bay. Final run opens into a plinth.
  start=START+k*SPAN;dd=SPAN/6 if k!=-1 else START/5
  for jj in range(6 if k!=-1 else 5):
   y=(start if k!=-1 else 0)+dd*(jj+.5)
   central=k<0 or k>=N or (k%2==1 and jj in (1,2,3,4))
   for i in range(-16,16):
    u=-i-1 if i<0 else i
    ma= rng.choice([h.M,h.M,h.M,h.ochre]) if u in (1,2) else h.coral if u in (3,7,11) else h.dark if u in (10,4) else h.M
    if u in (0,9):ma=h.cloud
    if u>=13:ma=h.fawn
    if not central and 4<=u<=7:
     floortile(B,(i+.5)*dx,y,z,dx,dd,h.dark if u!=6 else h.ochre,.194,.005)
    else:
     if 4<=u<=7:ma=h.dark if u in (4,7) else h.coral if u==5 else h.M
     floortile(B,(i+.5)*dx,y,0,dx,dd,ma,.615,.0063)
  if 0<=k<N:
   for s in (-1,1):
    with F.xf((s*PX,start,0)),d.xf((s*PX,start,0)):
     F.block((0,0,-.271),(5.86,5.668,.54),h.blueshale)
     if k%2==0:
      F.block((0,half,z+.222),(4.597,SPAN-5.391,.43),h.umber)
      F.block((0,half,z+.427),(4.003,SPAN-5.73,.09),h.dark)
      # Lower passage is accessible via short broad stairs at each open bay.
      for j in range(3):
       for r in (-1,1):
        F.block((r*(3.364-j*.242),half,z+.154-.068*j),(.273,SPAN-.028,.506-.1365*j),h.fawn)
        d.block((r*(3.451-j*.242),half,-.136*(j+1)),(.046,SPAN-.061,.008),h.brass)
     else:
      for i in [-1,1]:
       for j in range(3):
        F.block((0,half+i*(3.651+j*.234),z+.142-.068*j),(6.944,.2341,.51-.1365*j),h.grey)
      cY=half
      d.cyl((0,cY,.001),2.738,.004,h.dark,96)
      ringfloor(d,(0,cY,.004),[(1.381,h.gilt),(1.479,h.stain),(1.592,h.coral),(1.726,h.acc),(1.811,h.M),(2.338,h.brass),(2.452,h.ochre),(2.592,h.acc),(2.651,h.umber)],96)
      wheel(d,(0,cY,.004),1.37,.004,h.acc,h.jasper,12)
      fantrim(d,(0,cY,0),1.886,2.244,-.016,32,[h.dark,h.dark,h.acc,h.coral])
 # Long brass lines guide the eye. Very shallow wear bands live in the floor materials.
 for s in [-1,1]:
  for x,w,m in [(.045,.021,h.acc),(1.655,.063,h.lightgold),(1.769,.034,h.umber),(3.456,.086,h.gilt),(3.322,.041,h.gilt),(5.124,.056,h.lightgold),(5.188,.093,h.umber),(5.264,.047,h.lightgold),(6.808,.076,h.gilt),(6.917,.061,h.ink),(14.126,.157,h.gilt),(15.579,.019,h.dark),(15.721,.052,h.acc),(17.579,.063,h.acc),(19.102,.164,h.gilt),(22.631,.042,h.gilt),(24.476,.142,h.acc)]:
   d.block((s*x,END*.5,-.005),(w,END,.013),m)
  for k in range(N):
   y=START+SPAN*(k+.5)
   for j in range(12):
    f=(j+.5)/12;y0=y+(f-.5)*SPAN
    for xx in [6.105,19.644]:
     d.block((s*xx,y0,-.004),(.516,.516,.014),h.ochre if j%2 else h.fawn,pi*.25)
     d.block((s*xx,y0,.002),(.413,.413,.004),h.dark if j%3 else h.coral,pi*.25)
     d.block((s*xx,y0,.003),(.136,.136,.004),h.lightgold,pi*.25)
   if k%2:
    for side in [-1,1]:
     for dy,w,m in [(2.657,.053,h.lightgold),(2.819,.061,h.coral),(2.912,.058,h.acc),(3.058,.172,h.dark),(3.288,.018,h.lightgold)]:
      d.block((s*14.,y+dy*side,.00017),(28.,w,.004),m)
 for k in (1,5,9):
  y=START+(k+.5)*SPAN
  d.cyl((0,y,.002),5.111,.005,h.dark,156)
  ringfloor(d,(0,y,.006),[(2.13,h.acc),(2.248,h.coral),(2.393,h.cloud),(2.482,h.stain),(2.681,h.M),(3.217,h.coral),(3.341,h.dark),(4.156,h.acc),(4.21,h.umber),(4.39,h.M),(4.849,h.gilt),(4.993,h.umber)],156)
  fantrim(d,(0,y,0),2.753,3.136,-.015,44,[h.coral,h.dark,h.coral,h.ochre])
  fantrim(d,(0,y,0),3.406,4.058,-.015,48,[h.M,h.M,h.M,h.cloud,h.acc,h.acc])
  wheel(d,(0,y,.005),2.105,.004,h.acc,h.coral,16)
  for i in range(32):
   with d.xf((0,y,.008),i*tau/32):d.extrude([(0,4.73),(-.213,4.56),(0,4.47),(.213,4.56)],0,.002,h.umber,'XY')
 B.finish();d.finish();F.finish()

def lateral(h):
 co=collection('Bay   /   return at the first gallery',False)
 g=Batch('Balcony • shafts, incised key and spandrel',co,bv=.019)
 d=Batch('Gallery • consoles',co,bv=.0049)
 # Inner edge of the gallery at x=20.976, opening towards the axis (local -Y).
 for x in [SPAN/2]:
  with g.xf((x,0,0)),d.xf((x,0,0)):
   cornice(g,(0,.382,0),1.811,2.216,[(0,.411,h.ink),(.282,.41,h.ink),(.36,.387,h.acc),(.424,.373,h.cha),(.657,.312,h.cha),(.681,.228,h.umber),(.789,.221,h.taupe),(1.944,.166,h.rose),(2.003,.254,h.acc),(2.172,.18,h.patina),(2.296,.136,h.pale),(7.016,.024,h.fawn),(7.348,.084,h.rose),(7.489,.158,h.wear),(7.621,.219,h.gilt),(7.838,.351,h.cha),(8.361,.52,h.pale),(8.665,.553,h.umber),(8.751,.601,h.acc),(8.91,.586,h.cha)],.318,4)
   g.block((0,-.812,4.614),(.691,.328,4.666),h.umber)
   d.rounded((0,-1.004,4.65),(.341,.136,4.441),.159,h.patina,'XZ')
   d.rounded((0,-1.079,4.65),(.092,.057,3.991),.044,h.quartz,'XZ')
   for u in [-1,1]:d.rod((.266*u,-1.021,2.372),(.266*u,-1.021,6.922),.029,h.acc,14)
 g.block((0,2.786,8.948),(SPAN-.011,8.49,1.176),h.umber)
 for z,dz,dep,m in [(8.372,.141,.361,h.cha),(8.542,.291,.356,h.pale),(8.731,.061,.421,h.acc),(8.916,.152,.482,h.stainstone),(9.103,.176,.564,h.acc),(9.392,.413,.813,h.cha),(9.563,.112,.872,h.pale)]:
  g.block((0,-1.428,z),(SPAN-.009,dep,dz),m)
 # Radiused shoulder to each opening. Splayed upper grille.
 for s in [-1,1]:
  p=bez((s*4.327,5.298),(s*4.326,7.728),(s*3.033,8.161),(s*1.861,8.161),25)
  g.extrude([tuple(v) for v in p]+[(4.733*s,8.799),(4.733*s,5.304)],-.721,2.135,h.cha,'XZ')
  d.rope([(v.x,-.751,v.y) for v in p],.131,h.bronze,12)
  d.rope([(v.x,-.757,v.y-.089) for v in p],.053,h.gilt,10)
 for z in [9.693,10.676,10.797]:g.block((0,-1.16,z),(SPAN,.391,.118),h.patina if z!=10.797 else h.acc)
 for i in range(-11,12):
  x=i*SPAN/23
  d.block((x,-1.152,10.157),(.097,.146,1.006),h.bronze)
  for m in [-1,1]:d.beam((x,-1.149,9.826),(x+.221*m,-1.15,10.266),.049,.053,h.acc)
 for x in (-4.321,4.321):
  g.rounded((x,-1.21,10.199),(.394,.49,1.415),.168,h.cha)
  d.cyl((x,-1.217,10.962),.25,.086,h.acc,32)
  d.oval((x,-1.217,11.128),.188,h.globe,18,9)
 g.finish();d.finish();return co

def glazing(h):
 co=collection('West   /   clear axial slot',False)
 g=Batch('Twenty-two upper lights • curved returns',co,bv=.022)
 d=Batch('Annealed bronze and side channels',co,bv=.006)
 g.block((0,0,1.278),(SPAN,1.62,2.571),h.stainstone)
 for z,w,m in [(1.16,.27,h.taupe),(1.92,.12,h.umber),(2.36,.199,h.gilt),(2.524,.145,h.cha)]:
  g.block((0,-.855,z),(SPAN,1.364,w),m)
 for s in [-1,1]:
  g.block((s*4.489,0,11.92),(1.688,2.561,23.847),h.fawn)
  for x,y,w,ma in [(4.961,-1.233,.398,h.rose),(4.232,-1.314,.37,h.umber),(3.926,-1.212,.155,h.gilt),(3.582,-.55,.16,h.bronze),(3.452,.489,.171,h.acc),(3.611,1.038,.246,h.umber)]:
   g.block((s*x,y,11.617),(w,.572,22.391),ma)
  for up in [True,False]:
   z=22.272 if up else 2.476;si=-1 if up else 1
   path=bez((s*3.641,z+si*3.43),(s*3.654,z+si*.953),(s*2.514,z),(s*.836,z),19)
   g.extrude([tuple(v) for v in path]+[(3.997*s,z),(3.997*s,z+si*3.43)],-.966,1.918,h.cha)
   d.rope([(v.x,-1.016,v.y) for v in path],.148,h.gilt,14)
   d.rope([(v.x,-1.182,v.y+.147*si) for v in path],.042,h.trim,11)
  for k in range(2):
   x=s*(1.841+k*1.167)
   d.block((x,.961,12.46),(.117,.354,19.879),h.cast)
   d.block((x,.791,12.46),(.048,.187,19.879),h.gilt)
 for z in [4.561,7.641,10.933,18.871,20.19]:
  d.block((0,.985,z),(7.127,.229,.081),h.bronze)
 for z,dh,ma in [(22.529,.516,h.umber),(22.98,.371,h.acc),(23.68,1.118,h.fawn),(24.337,.207,h.umber)]:
  g.block((0,.0,z),(SPAN,2.946,dh),ma)
 g.finish();d.finish();return co

def sill(h,co):
 stonework=glazing(h)
 ledge=lateral(h)
 for s in [-1,1]:
  for k in range(N+2):
   y=START+(k-.5)*SPAN;angle=-s*pi*.5
   instance(ledge,'Upper walk %s.%d'%(s,k),(s*QX,y,0),co,r=angle)
   if k!=8:
    instance(stonework,'Clerestory %s.%d'%(s,k),(s*WX,y,0),co,r=angle)
   else:branch(h,co,(s*WX,y,0),angle,s)


def branch(h,co,p,r,s):
 g=Batch('Junction • lateral route',co,bv=.014)
 d=Batch('Lift jaw and archive link',co,bv=.003)
 with g.xf(p,r),d.xf(p,r):
  for i in (-1,1):
   cornice(g,(4.427*i,-.31,0),1.682,1.91,[(0.,.319,h.dark),(.277,.32,h.acc),(.326,.272,h.pale),(.493,.269,h.rose),(1.271,.227,h.wear),(1.417,.225,h.gilt),(1.553,.211,h.fawn),(1.684,.148,h.grey),(6.389,.049,h.pale),(6.68,.119,h.patina),(6.749,.146,h.gilt),(7.082,.178,h.pale),(8.43,.216,h.umber)],.227,5)
   for x,z,w,m in [(4.31,4.175,.095,h.acc),(4.46,4.173,.073,h.bronze),(3.51,3.774,.147,h.cast),(3.33,3.748,.098,h.quartz)]:
    g.block((x*i,-1.41,z),(w,.28,4.653 if x>4 else 7.488),m)
   g.block((i*3.139,-.384,3.44),(.777,1.013,6.897),h.patina)
   d.block((i*2.857,-.906,3.379),(.054,.179,6.615),h.gilt)
   d.block((i*3.062,-.892,3.391),(.019,.093,6.671),h.acc)
   for j in range(5):
    x=4.22*i;y=2.301+j*4.28
    g.block((x,y,4.393),(.787,4.277,8.829),h.fawn)
    g.block((x-.347*i,y,4.116),(.454,1.241,8.344),h.taupe)
    for q in [-1,1]:d.block((x-.673*i,y+q*.443,3.867),(.21,.064,6.579),h.reflect if s>0 else h.quartz)
    g.block((0,y,8.166),(8.18,.867,.75),h.patina)
    g.block((0,y,7.878),(5.787,.34,.331),h.reflect if s>0 else h.alabaster)
   # The sightline is stopped by the return beyond the dogleg, on the archive side.
   for j in range(5):
    d.block((i*(1.967+.123*j),10.684,.0),(.033,21.361,.01),h.gilt if j%2 else h.stain)
   if s<0:
    g.block((i*2.311,12.916,4.446),(4.591,.471,8.941),h.patina)
    d.block((i*.166,12.641,3.779),(.097,.173,7.543),h.acc)
   else:
    g.block((i*2.85,20.666,4.515),(3.41,.64,9.081),h.wear)
    for k in range(3):g.block((i*(1.437+.708*k),20.319,4.09),(.183,.103,7.376),h.reflect)
  g.block((0,10.947,8.837),(8.397,22.361,.848),h.umber)
  for j in range(16):
   for i in range(-2,2):
    floortile(g,(i+.5)*1.966,.286+(j+.5)*1.447,0,1.966,1.447,h.M if abs(i+.5)<1 else h.slate,.111,.006)
  for j in range(3):g.block((0,-.137,6.96+.32*j),(7.454+j*.451,1.848+.412*j,.293),[h.forge,h.gilt,h.rose][j])
  g.block((0,-.059,15.839),(SPAN,2.153,16.17),h.pale)
  nested(g,0,-1.124,15.792,8.644,15.109,[(0,.01,h.umber),(.24,.137,h.patina),(.486,.376,h.acc),(.568,.356,h.gilt),(.653,.19,h.taupe)],radius=1.883)
  with d.xf((0,-1.346,16.309),(pi/2,0,0)):
   wing(d,(0,0,.01),3.683,.264,h.cast,h.acc)
  d.block((0,-1.026,6.923),(6.49,.11,.089),h.reflect if s>0 else h.globe)
  g.block((0,-1.331,7.516),(6.617,.268,.478),h.patina)
  inscription(d,(0,-1.511,7.526),5.371,.285,.088,h.gilt,32+s,17)
  g.finish();d.finish()
  for j in range(4):
   x=s*(WX+2.48+4.28*j)
   panel(co,'Vestibule',(x,TURN,7.519),(x,TURN,1),3,2.014,531,'#72bffe' if s>0 else '#ffb772',116)

def canopy(h,co):
 # Transverse coffers bridge the capitals. The upper stone grilles and slab vents are real voids.
 g=Batch('Load bearing stone beams',co,bv=.026)
 d=Batch('Cove • stepped scrollwork',co,bv=.008)
 j=Batch('Pierced metalwork',co,bv=.003)
 aisle=END+5.31
 for s in [-1,1]:
  for x,z,w,dz,m in [(PX,22.916,3.639,1.11,h.cha),(PX,23.434,3.999,.146,h.umber),(PX,23.573,4.317,.127,h.acc),(PX,23.787,4.521,.178,h.rose),(PX,24.239,4.818,.833,h.stainstone),(PX,24.852,5.317,.384,h.pale),(PX,25.104,5.441,.128,h.acc)]:
   g.block((x*s,aisle/2,z),(w,aisle,dz),m)
  for i in (-1,1):d.block((PX*s+1.77*i,aisle/2,22.461),(.19,aisle,.116),h.lamp)
  for k in range(N+1):
   y=START+k*SPAN
   for z,hz,l,w,m in [(22.742,1.012,16.417,2.213,h.fawn),(23.381,.252,16.402,2.472,h.umber),(23.671,.302,16.4,2.78,h.gilt),(24.109,.542,16.378,3.127,h.rose)]:
    g.block((s*19.984,y,z),(l,w,hz),m)
   for m in (-1,1):
    d.block((s*19.211,y+m*.882,22.19),(13.441,.16,.154),h.brass)
   # Bronze droplet at the tip of the gallery opening.
   x=s*20.997
   g.cyl((x,y,19.27),.263,6.238,h.patina,16)
   g.lathe((x,y,15.47),[(.11,-.771),(.263,-.686),(.636,-.41),(.721,-.221),(.74,.678),(.602,.819),(.277,1.139)],[h.gilt,h.gilt,h.cast,h.globe,h.gilt,h.wear],24)
   for r in range(8):
    with d.xf((x,y,15.412),r*pi*.25):d.block((0,.728,.342),(.08,.166,1.126),h.wear)
  g.block((s*20.146,aisle/2,24.733),(16.215,aisle,.746),h.thick)
  for x in (13.861,21.713,25.991):g.block((s*x,aisle/2,24.161),(.915,aisle,.798),h.patina)
  # A light well runs the length of the nave above the aisles.
  for k in range(N+1):
   y=START+k*SPAN
   g.block((s*10.774,y,26.531),(1.842,3.827,5.389),h.cha)
   if k==N:continue
   for k0 in range(9):
    d.block((s*10.372,y+2.403+.735*k0,26.729),(.778,.223,3.626),h.pale)
   d.block((s*10.65,y+SPAN*.5,26.606),(.917,7.794,.102),h.acc)
  g.block((s*10.373,aisle/2,28.344),(1.824,aisle,.793),h.pale)
  d.block((s*9.45,aisle/2,28.126),(.196,aisle,.172),h.gilt)
 for k in range(N+1):
  y=START+k*SPAN
  for z,w,dy,dz,m in [(24.903,17.791,1.064,.214,h.brass),(25.379,18.49,1.253,.774,h.thick),(25.916,18.816,1.597,.302,h.acc),(26.466,19.728,1.841,.793,h.rose),(27.199,20.51,2.329,.51,h.taupe),(27.676,20.553,2.871,.438,h.umber),(28.156,19.19,3.248,.491,h.gilt)]:
   g.block((0,y,z),(w,dy,dz),m)
  for s in [-1,1]:
   path=bez((s*8.59,y,21.771),(s*7.917,y,24.018),(s*6.469,y,24.692),(s*4.645,y,24.812),22)
   g.extrude([(v.x,v.z) for v in path]+[(s*8.76,25.024)],y-.773,1.546,h.taupe)
   d.rope(path,.194,h.acc,13)
   for m in [-1,1]:d.block((s*4.86,y+m*.439,24.773),(6.983,.077,.137),h.lamp)
  if k==N:continue
  dy=y+SPAN*.5
  # Elliptical ceiling inlays reflect the way-finding rosettes in the floor.
  for z,width,dep,m in [(28.409,19.427,8.563,h.taupe),(28.691,18.032,7.997,h.thick),(28.959,17.776,7.49,h.gilt),(29.31,16.656,6.319,h.umber)]:
   d.border([(px,py+dy) for px,py in rounded(width,dep,1.168,11)],z,.431,.764,m,'XY')
  g.block((0,dy,29.944),(20.9,SPAN-.06,.744),h.thick)
  with d.xf((0,dy,29.41),(pi,0,0),s=(2.489,1.,1.)):
   d.cyl((0,0,.087),2.811,.366,h.wear,72)
   d.band((0,0,.31),2.466,2.744,.149,h.brass,72)
   d.band((0,0,.33),2.226,2.344,.226,h.globe,72)
   wheel(d,(0,0,.39),2.12,.154,h.gilt,h.patina,14)
 # Cope at entry and exit
 for y in (3.368,118.83):
  g.block((0,y,27.312),(21.9,10.168,4.983),h.thick)
  for i in range(-6,7):d.block((i*1.371,y,24.838),(.061,9.87,.136),h.acc)
 g.finish();d.finish();j.finish()

def axis_end(h,co):
 # A copper sun disc between elongated granite blades. A second flight rises behind its base.
 g=Batch('Council route • dais',co,bv=.025)
 d=Batch('The return • ways of seeing',co,bv=.009)
 y=END+5.171
 for k in range(15):
  z=(k+1)*.149
  g.block((0,y-9.964+k*.475,z-1.227),(32.86,.469,2.454),h.cha)
  d.block((0,y-10.157+k*.475,z-.082),(31.89,.153,.026),h.acc)
 g.block((0,y-1.221,1.044),(59,3.652,2.332),h.pale)
 g.block((0,y+.18,14.41),(61.,1.884,30.97),h.stainstone)
 for s in [-1,1]:
  for k in range(7):
   x=s*(.984+1.754*k)
   g.block((x,y-1.14,14.342),(1.691,.993,27.689),h.patina)
   d.block((x,y-1.793,15.962),(.434,.443,21.568),h.pale)
   d.block((x,y-2.031,15.946),(.206,.081,21.26),h.aub if k in (0,1,5) else h.quartz)
  for x in (13.49,22.485,27.378):
   g.block((s*x,y-1.527,14.74),(3.672,2.77,25.583),h.taupe)
  g.block((s*18.435,y-1.46,10.24),(6.01,.354,18.771),h.umber)
  for j in [-1,1]:
   x=s*18.09+1.236*j
   g.block((x,y-2.33,8.612),(2.455,.497,13.828),h.patina)
   d.block((x-.923*j,y-2.626,9.177),(.136,.099,12.334),h.acc)
 with d.xf((0,y-2.673,13.97),(pi/2,0,0)):
  d.cyl((0,0,.021),8.556,.597,h.umber,128)
  d.cyl((0,0,.338),8.411,.144,h.wear,128)
  for r,w,m in [(8.264,.182,h.gilt),(7.991,.098,h.stain),(7.69,.093,h.gilt),(7.473,.083,h.alabaster),(7.26,.066,h.gilt)]:
   d.hoop((0,0,.436),r,w,m,96,10)
  d.cyl((0,0,.438),6.334,.079,h.patina,96)
  wing(d,(0,0,.499),6.998,.369,h.gilt,h.cast)
  for i in range(48):
   with d.xf(r=tau*i/48):
    d.block((0,7.927,.535),(.089,.343,.104),h.cast)
    d.oval((0,6.739,.583),.067,h.sun,8,4)
 g.finish();d.finish()


def retune(h):
 # Broad falloff under filled slots. The ceiling flame is itself dimmer than the return.
 for ma,f in [(h.lamp,.484),(h.aub,.287),(h.globe,.661),(h.quartz,.624),(h.alabaster,.33)]:
  for n in ma.node_tree.nodes:
   if n.type=='EMISSION':n.inputs[1].default_value*=f

def baffles(h,co):
 # The sun shades are pitched away from the city. Only isolated bays are open.
 g=Batch('Exterior • adjustable stone screens',co,bv=.019)
 for i in range(N+2):
  if i==8:continue
  y=START+(i-.5)*SPAN
  for s in [-1,1]:
   if s>0 and i in (1,2,3,4,7,9,10):continue
   angle=.24 if s<0 else -.41
   for k in range(12):
    g.block((s*(WX+2.41),y,1.711+k*1.875),(.293,SPAN-.006,2.156),h.blueshale if s>0 else h.fawn,(0,angle,0))
   g.block((s*(WX+2.144),y+4.81,12.96),(1.477,1.381,26.14),h.blueshale)
 g.finish()
def sun(h,a,co,outside=False):
 direct='low' in a.variant;silver='silver' in a.variant
 if not outside:
  retune(h)
  skyday(co,AZ,4.12,1.717 if not direct else 3.7,'copper','#ffc385',strength=.097,vis=.786,ambient=('#82aef4',.75),soft=.938)
  if 'open' not in a.variant:baffles(h,co)
 # West slots. A pale amber beam reflected by the inclining upper fins is steeper than direct sunlight.
 if not direct:
  if not outside:light('West reflectors',sunvec(96.071 if not silver else 101.17,28.893)*5934,'SUN',(13.98 if not silver else 17.33) if not outside else 1.39,'#ffb779' if not silver else '#ffce94',co,(0,0,0),.794)
 for k in range(N):
  y=START+(k+.5)*SPAN
  for s in (-1,1):
   panel(co,'Gallery • borrowed light',(s*28.82,y,13.551),(s*9.678,y+.517,3.072),6.018,14.819,1433 if s<0 else 722,'#97c5f9' if s<0 else '#d4e4ff',131)
   panel(co,'Light well • grid',(s*12.11,y,26.773),(-s*1.366,y,14.315),5.384,2.714,794,'#bfe9ff' if s<0 else '#ffdeb2',117)
   if outside:continue
   pool(co,'Gallery lamps',(s*20.441,y-5.34,14.437),(s*16.142,y-5.34,2.43),1434,'#ffbb68',44,.725,.561)
   if k%2==0:panel(co,'Light at column base',(s*8.506,y-5.339,5.344),(s*6.61,y-5.39,2.796),.161,2.763,47,'#ffcb97',127)
  panel(co,'Canopy • cove',(0,y,28.435),(0,y,12.811),7.15,2.95,648,'#ffe4b9',106)
 for x in (-8.671,8.671):
  panel(co,'Upper cornice',(x,END-6.822,11.81),(0,END+.36,14.44),2.67,17.89,3141,'#ffb968',99)
 for o in co.objects:
  if o.type=='LIGHT' and o.data.type=='AREA':
   o.visible_glossy=False;o.data.specular_factor=0.
 if outside:return
 # Costume movement uses the separate 'clearpath' switch.
 if 'clear' not in a.variant.split('+'):
  haze(co,(0,60,14.01),(56,124,31.),.00212 if not silver else .0028,.314,'#c9d7ff',0)
def dressing(h,a,co):
 from lib.standards import standard,shrine
 if 'bare' not in a.variant:
  for i,k in enumerate([2,5,8]):
   flag=standard(h,i);y=START+k*SPAN
   for s in [-1,1]:
    banner=instance(flag,'The three teachings • %d'%i, (6.644*s,y,18.697 if i==0 else 19.378),co,s=(s,1,1))
    for f in range(-11,sc().frame_end+16,10):
     key(banner,'rotation_euler',f,(.00583*sin(f*.0373+1.437*s+i*3.37),0,0))
    o=panel(co,'Overhead • museum glass',(s*6.298,y-2.136,15.875),(s*6.519,y,14.859),2.74,5.21,117,'#adcdf4',105)
    o.visible_glossy=False
 for s in [-1,1]:
  for j,k in enumerate([2,4,6,8]):
   y=START+(k+.5)*SPAN
   shrine(h,co,(s*PX,y,-.066),-.5*pi*s,j*2+int(s>0))
   pool(co,'Atelier',(s*(PX-1.842),y,8.788),(s*PX,y,3.164),481,'#ffbc73',36,.661,.241)
  # The aisles have wall seating with a continuous shoe recess.
  bench=Batch('Nave • resting places',co,bv=.012)
  for k in range(N):
   if k in (0,7):continue
   y=START+(k+.5)*SPAN
   with bench.xf((s*(QX-.822),y,0),-s*pi*.5):
    for i in [-1,0,1]:
     x=1.736*i
     for z,w,dz,de,m in [(.061,1.715,.122,.794,h.trim),(.14,1.718,.037,.741,h.gilt),(.276,1.704,.251,.647,h.rose),(.39,1.728,.091,.846,h.umber),(.474,1.724,.097,.857,h.pale)]:bench.rounded((x,0,z),(w,de,dz),.066,m)
     for j in [-1,1]:bench.block((x+.345*j,-.42,.371),(.031,.036,.149),h.brass)
  bench.finish()
def hall(a,h,outside=False):
 mats(h)
 co=collection('18   /   Great Hall, centre and crossings')
 pavement(h,co)
 piers=[great_column(h,i) for i in range(3)]
 # The relief of the four arts continues through the four pairs nearest
 # the gate. Keep the simpler plaque seen at the S06 library crossing.
 interior=[great_column(h,i,True) for i in range(3)] if 'ferrule' in sc().get('Variant','').split('+') else piers
 for i in range(N+1):
  bays=interior if i>=4 else piers
  for s in [-1,1]:
   instance(bays[[1,0,0,2,0,0][i%6]],'Column '+str(i),(s*PX,START+i*SPAN,0),co)
 other=collection('19   /   Gallery, openings, coffers')
 sill(h,other);canopy(h,other);axis_end(h,other)
 dressing(h,a,other)
 sun(h,a,collection('21   /   Reflected sunlight'),outside)

def shoot(a,co):
 cam('Nave • west crossing',(-14.591,TURN,1.612),(25.,TURN,4.),28,co)
 cam('Nave • looking back',(4.639,37.76,3.244),(-1.936,0,8.24),23,co)
 cam('Nave • lateral channel',(9.976,24.159,1.27),(9.476,29.91,2.426),29.5,co)
 cam('Nave • record room',(32.649,TURN,1.54),(17.461,TURN,2.88),33.,co)
 cam('Nave • stone and gold',(-8.649,23.062,1.611),(-9.604,20.381,1.493),54,co)
 cam('Nave • roof',(2.153,27.26,10.36),(-4.23,46.04,24.87),23,co)
 cam('Nave • long',(0,8.846,1.856),(0,88.382,13.28),22,co,sy=.055)
 cam('Nave • walk',(3.495,22.888,1.524),(3.151,44.101,2.961),48,co)
 cam('Nave • gallery',(17.221,78.781,1.52),(16.58,55.01,3.438),34,co)
 if a.shot=='S05':
  o=cam('V    /    From one stone to the next',(-8.55,14.54,1.465),(.87,58.876,9.467),22.4,co,5.48,21.,sy=.013)
  if 'dolly' in a.variant:
   travel(o,[(0,(-9.202,15.237,1.805),(5.22,46.353,6.124),10.,29.),(.36,(-6.227,16.661,1.671),(3.382,53.647,7.28),16.12,25.),(.8,(-1.379,18.401,1.738),(.771,63.544,9.734),19.45,22.),(1,(-.094,18.77,1.941),(.04,64.425,9.967),22.,21.7)])
  else:
   travel(o,[(0,(-9.461,15.626,1.764),(-.414,62.47,7.781),14.6,25.),(.27,(-7.443,16.116,1.663),(.88,60.32,8.012),15.6,23.),(.762,(-1.676,16.314,1.632),(.127,62.921,9.084),18.4,21.2),(1,(-.311,16.417,1.696),(.095,64.881,9.71),21.2,21.1)])
 else:
  o=cam('VI   /   The parting',(14.76,87.11,1.441),(15.44,81.764,1.273),48,co,4.98,5.886)
  if 'yoke' in a.variant:
   from sets.crossing import arc
   arc(o,a)
  elif 'cross' in a.variant:
   travel(o,[(0,(15.102,85.023,1.429),(16.31,80.014,1.38),(16.536,80.25,1.62),60),(.256,(15.469,86.519,1.506),(16.249,82.059,1.491),(16.117,82.027,1.619),59),(.418,(15.806,87.627,1.518),(15.861,83.201,1.433),(15.74,82.889,1.614),47),(.644,(15.919,89.696,1.484),(15.517,84.817,1.328),(14.618,85.432,1.589),43),(.764,(15.903,90.55,1.376),(15.315,85.773,1.339),(14.531,86.48,1.581),44),(.885,(15.623,91.472,1.367),(15.769,86.334,1.337),(15.687,85.768,1.681),45),(1,(15.219,92.088,1.471),(16.613,86.751,1.338),(16.89,86.822,1.57),51)])
  elif 'back' in a.variant:
   travel(o,[(0,(17.888,86.337,1.579),(15.906,80.242,1.269),(16.66,80.186,1.634),53),(.331,(17.946,88.194,1.347),(15.896,82.748,1.368),(15.63,82.207,1.639),54),(.651,(17.369,89.816,1.514),(15.321,84.983,1.386),(14.507,85.66,1.546),49),(.808,(17.365,90.614,1.507),(15.133,86.02,1.353),(14.328,86.954,1.62),41),(1,(17.211,92.155,1.348),(15.678,86.911,1.279),(16.336,86.882,1.461),35.)])
  else:travel(o,[(0,(14.639,85.517,1.31),(15.645,79.71,1.394),(16.124,79.6,1.45),51),(.368,(14.147,87.581,1.457),(15.144,81.486,1.416),(15.48,81.411,1.61),54),(.765,(13.831,90.008,1.445),(15.412,84.778,1.361),(16.177,84.432,1.519),46.),(1,(13.681,91.391,1.438),(16.816,86.529,1.326),(17.039,86.425,1.529),41)])
  if 'reciprocal' in a.variant and 'yoke' not in a.variant:
   # Shift the eye plane with the changed spacing and hold through the nod.
   for u,d in [(0,4.851),(.107,4.632),(.256,4.697),(.418,4.704),(.531,4.922),(.644,5.201),(.764,5.238),(.885,5.393),(1,5.438)]:
    key(o.data.dof,'focus_distance',framepct(u),d)
 return o
def welcome(a):
 co=collection('21b   /   Threshold return')
 pan=[
 ('Opening to west stacks',(20.058,87.768,2.496),(15.313,84.35,1.382),2.87,3.268,548,'#83b4ef',115),
 ('Rim from the crossing',(13.472,81.016,3.114),(16.176,83.447,1.391),1.69,2.662,369,'#ffc589',131),
 ('Pilaster bounce',(12.113,87.521,3.491),(15.721,84.827,1.436),1.773,3.344,495,'#ffbf86',103),
 ('Occluded sky',(16.583,87.397,3.999),(16.14,81.647,1.415),3.765,1.684,414,'#b2d5fb',109),
 ('Exchange',(14.156,90.187,2.747),(15.095,86.389,1.527),1.565,2.184,379,'#ffdaa3',109),
 ('Cloister',(18.631,83.694,3.144),(16.455,80.716,1.441),1.434,2.783,196,'#ffc99c',108),
 ('Door to the left',(11.983,84.466,2.937),(14.163,81.621,1.417),1.648,2.921,301,'#c9e2ff',111),
 ('Recess',(19.711,89.23,4.41),(16.881,86.799,1.431),3.018,1.763,248,'#90bcff',125)]
 for n,p,q,w,l,r,m,b in pan:
  scale={'Opening to west stacks':.094,'Rim from the crossing':.203,'Pilaster bounce':.068,'Occluded sky':.09,'Exchange':.068,'Cloister':.117,'Door to the left':.099,'Recess':.151}
  o=panel(co,n,p,q,w,l,r*scale[n],m,b)
  o.visible_glossy=False
  o.data.specular_factor=0
 if 'latitudes' in a.variant:
  # Narrow blue back edges and a warm secondary return from the side of the opening.
  # Apron and stone receive the same bounce as the faces crossing in front of them.
  spec=[
   ('Warm stone behind the camera',(15.064,86.741,2.617),(16.797,82.52,1.664),1.78,3.114,72.,'#ffd8ba',81),
   ('Pale gap over the channel',(17.651,88.951,3.144),(14.503,84.568,1.503),2.237,2.13,123.,'#ffd3a6',79),
   ('Long edge on the cornice',(18.044,80.412,3.366),(16.591,84.081,1.401),.49,3.76,132.,'#9ec3fd',84),
   ('Bounce from the reading floor',(15.681,90.986,2.815),(16.971,86.077,1.577),1.583,2.66,79.,'#f1dbc7',70)]
  for n,p,q,w,l,r,m,b in spec:
   if 'muslin' in a.variant:
    r*=.248 if n.startswith('Warm') else .409 if n.startswith('Long') else .211
   o=panel(co,n,p,q,w,l,r,m,b,.536)
   o.visible_glossy=False
   o.visible_volume_scatter=False
def build(a):
 h=equip_gate(House());hall(a,h)
 co=collection('15   /   Four arts • from inside')
 if 'test' not in a.variant:
  gate(a,h,co,True)
  district(ORIGIN,int(a.shot[1:]),hour='gold',lanes=None,orient=NORTH,approach=True)
 else:portal(h,co)
 if 'empty' not in a.variant:
  from cast.aisles import act
  act(a,h)
 if a.shot=='S06':
  welcome(a)
  if 'clove' in a.variant:
   from sets.crossing import narrow
   narrow(a)
 shoot(a,collection('00   /   Interior moves'))

