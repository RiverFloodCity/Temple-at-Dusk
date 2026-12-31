"""Flight deck of the Plover. Frames are attached to the actual tapered glass.
All units in metres in the courier's local axes. The vehicle is parked & cold."""
from lib.lookout import *
from lib.ornament import inscription

def launch(co,c,root):
 hull=Batch('Plover • pressure crown',co,root,bv=.0129,seg=3)
 framing=Batch('Plover • windscreen web',co,root,bv=.0061)
 glazing=Batch('Plover • polarised windscreen',co,root,bv=.0053)
 lining=Batch('Plover • sealant and receivers',co,root,bv=.00228)
 pipe=Batch('Plover • vent loom',co,root)
 def corners(bow,stern,beam,z,chamfer=.23):
  p=chamfer
  A=[(bow,0.),(bow-.063,beam*.574),(bow-p,beam-p*.738),
     (bow-p*1.67,beam),(bow-(bow-stern)*.596,beam+.053),
     (stern+p,beam-.003),(stern,beam-p)]
  return [V((x,y,z)) for x,y in A]+[V((x,-y,z)) for x,y in reversed(A[1:])]
 # The cabin seats two. The broad lower part meets the curve of the vessel on both chines.
 foot=corners(4.47,-1.542,1.961,1.04,.422)
 land=corners(4.077,-1.184,1.682,1.728,.332)
 rail=corners(3.973,-1.169,1.664,1.812,.328)
 sill=corners(3.841,-1.121,1.613,1.88,.331)
 start=corners(3.819,-1.114,1.603,1.902,.339)
 end=corners(2.916,-.897,1.201,2.564,.223)
 eave=corners(2.996,-1.018,1.316,2.565,.245)
 seam=corners(2.979,-1.044,1.318,2.609,.238)
 high=corners(2.791,-.971,1.219,2.715,.208)
 crown=corners(2.63,-.911,1.151,2.736,.211)
 hull.rows([foot,land,rail,sill], [c.base,c.salt,c.moon],cap=True)
 framing.rows([sill,start,end], [c.iron,c.rubber],cap=True)
 hull.rows([eave,seam,high,crown],[c.base,c.moon,c.salt],cap=True)
 # Each windscreen gets two shoulder panes and four laminated quarter lights.
 # The thin inset is an actual seal. Retaining screws on the opaque margins.
 for i in range(len(start)):
  j=(i+1)%len(start)
  face=[start[i],start[j],end[j],end[i]]
  n=(face[1]-face[0]).cross(face[3]-face[0]).normalized()
  def point(u,v,d):return face[0].lerp(face[1],u).lerp(face[3].lerp(face[2],u),v)+n*d
  narrow=min((face[1]-face[0]).length,(face[2]-face[3]).length)
  count=3 if i==6 else (2 if i in (3,4,8,9) and narrow>1.318 else 1)
  if i in (5,7):
   framing.rows([face,[p+.037*n for p in face]],c.salt,cap=True)
   for k in range(5):
    framing.beam(point(.161,.21+k*.135,.041),point(.8,.21+k*.135,.041),.045,.028,c.base)
   continue
  for k in range(count):
   def window(d,delta=.0):
    a=(delta+.0375)/narrow
    w=k/count+a;v=(k+1)/count-a;low=.061+delta;top=.924-delta
    return [point(w,low,d),point(v,low,d),point(v,top,d),point(w,top,d)]
   if i==6:
    glazing.rows([window(-.03,-.024),window(.027,-.022)],c.salt,cap=True)
    for z in range(4):
     framing.beam(point((k+.297)/count,.271+z*.119,.036),point((k+.738)/count,.271+z*.119,.036),.055,.058,c.iron)
    continue
   glazing.rows([window(-.021,-.026),window(.024,-.025)],c.iron,cap=True)
   glazing.rows([window(.023,-.012),window(.031,-.008)],c.rubber,cap=True)
   glazing.rows([window(.029),window(.04,.011)],c.glass,cap=True)
   framing.beam(point(k/count,.002,.023),point(k/count,.999,.024),.057,.044,c.moon if i not in (0,12) else c.base)
   for q in (.136,.549,.871):
    t=point(k/count,q,.039)
    pipe.rod(t,t+.018*n,.0105,c.steel,12)
  if i!=6:
   framing.beam(point(.003,.007,.024),point(.997,.007,.024),.067,.049,c.base)
   lining.beam(point(.096,.045,.051),point(.968,.045,.051),.012,.014,c.brass)
   framing.beam(point(.005,.991,.016),point(.999,.991,.023),.056,.069,c.iron)
 # Access panel and manual release on the roof. Two recessed glass lookouts,
 # a circular sun shade, and a pair of compound receivers above the centre rail.
 def trim(p,d,r,m,z=.012):
  x,y=p;w,h=d
  lining.rounded((x,y,2.733+.5*z),(w,h,z),r,m,'XY',7)
 for s in (-1.,1.):
  trim((1.913,s*.488),(1.125,.802),.17,c.iron,.046)
  trim((1.913,s*.488),(1.062,.748),.142,c.rubber,.058)
  trim((1.913,s*.488),(1.008,.686),.119,c.glass,.064)
  trim((1.882,s*.942),(1.374,.034),.016,c.steel,.021)
  for i in range(6):
   trim((-.408+i*.244,s*.903),(.142,.277),.035,c.salt,.024)
   trim((-.434+i*.244,s*.899),(.036,.219),.013,c.iron,.034)
  with lining.xf((-.31,s*.554,2.753),(0.,0.,pi*.5)):
   inscription(lining,(0.,0.,0.),.234,.164,.016,c.wine,364,5,'XY')
  lining.beam((-.66,s*.722,2.724),(-1.301,s*.788,2.47),.112,.088,c.iron)
 for dz,r,h,m in [(0.,.557,.063,c.base),(.051,.512,.051,c.moon),(.081,.457,.023,c.iron),(.102,.428,.041,c.salt)]:
  framing.cyl((.458,0.,2.734+dz),r,h,m,60)
 for k in range(12):
  with lining.xf((.458,0.,2.851),k*pi/6):
   lining.cyl((0.,.391,0.),.019,.014,c.iron,8,False)
   if k%3==0:lining.rounded((0,.271,.014),(.152,.073,.042),.017,c.base)
 trim((-.51,0.),(.491,.527),.097,c.iron,.06)
 for s in (-1.,1.):
  lining.extrude([(-.673,2.775),(-.528,2.775),(-.639,2.968),(-.734,2.971)],s*.177,s*.047,c.moon)
  pipe.rod((-.609,s*.2,2.916),(-1.681,s*.271,3.039),.021,c.steel,15)
  pipe.rod((-1.682,s*.271,3.037),(-1.763,s*.279,3.046),.026,c.wine,13)
 for g in (hull,framing,glazing,lining,pipe):g.finish()

def fittings(co,c,root):
 # Tie the ribbed cooling rings back into the stator. Their burnt copper edges
 # become visible when entering the berth from the north.
 a=Batch('Plover • rear bearing',co,root,bv=.0051)
 b=Batch('Plover • rear ventilators',co,root,bv=.0124,seg=3)
 d=Batch('Plover • auxiliary sensors',co,root,bv=.0033,seg=2)
 g=Batch('Plover • wire and lens',co,root)
 for s in [-1.,1.]:
  with a.xf((-8.034,s*3.642,.026),(0.,pi/2,0.)):
   for i,(r0,r1) in enumerate([(.015,.315),(.256,.541),(.514,.739),(.724,.807)]):
    a.band((0.,0.,.037),r0,r1,.094 if i!=2 else .074,[c.dark,c.base,c.rubber,c.steel][i],94)
   a.cyl((0.,0.,-.014),.172,.17,c.iron,38)
   a.cyl((0.,0.,-.042),.123,.151,c.dark,34)
   for k in range(23):
    with a.xf(r=k*tau/23):
     a.block((.0,.42,-.014),(.037,.184,.026),c.iron,.264)
     a.block((.0,.604,-.003),(.096,.091,.027),c.base,.141)
 # A stern service hatch framed by two conditioning packs.
 with a.xf((-7.343,0.,.126),pi/2),b.xf((-7.343,0.,.126),pi/2),d.xf((-7.343,0.,.126),pi/2),g.xf((-7.343,0.,.126),pi/2):
  def pane(G,x,z,w,h,p,deep,rad,material):
   G.rounded((x,p,z),(w,deep,h),rad,material,'XZ',9)
  pane(b,0.,.048,3.968,2.029,-.07,.208,.814,c.base)
  pane(b,0.,.038,3.833,1.883,.058,.109,.746,c.salt)
  pane(b,0.,.051,2.052,1.762,.116,.151,.377,c.iron)
  pane(b,0.,.047,1.929,1.628,.168,.104,.303,c.rubber)
  pane(a,0.,.047,1.792,1.493,.204,.091,.261,c.moon)
  pane(a,0.,.027,1.681,1.361,.249,.054,.218,c.salt)
  pane(d,0.,.426,1.281,.194,.277,.018,.027,c.wine)
  inscription(d,(.194,.301,.426),.683,.113,.023,c.white,473,6)
  for s in [-1.,1.]:
   pane(b,1.37*s,.033,.639,1.251,.086,.172,.14,c.base)
   pane(b,1.37*s,.011,.523,.989,.158,.092,.118,c.dark)
   for i in range(10):
    a.block((1.37*s,.212,-.381+i*.088),(.45,.096,.041),c.iron,(.31,0.,0.))
   d.rounded((1.376*s,.177,.58),(.379,.032,.077),.031,c.nav,'XZ')
   pane(d,.73*s,-.169,.092,.6,.271,.062,.027,c.iron)
   pane(d,.59*s,-.161,.131,.518,.277,.022,.039,c.base)
   g.rod((.584*s,.289,-.351),(.584*s,.289,.011),.029,c.steel,19)
   for z in (-.514,.197):
    pane(a,.954*s,z,.213,.088,.183,.104,.025,c.iron)
    pane(d,.956*s,z,.113,.074,.232,.047,.017,c.brass)
   a.beam((.826*s,.112,-.763),(.825*s,.372,-.762),.094,.083,c.base)
   d.cyl((.823*s,.369,-.773),.061,.101,c.steel,15)
  pane(a,0.,-.774,1.819,.114,.322,.218,.04,c.iron)
  g.rod((-.391,.351,-.764),(.39,.351,-.764),.019,c.brass,12)
  pane(d,.0,-.369,.786,.189,.279,.041,.047,c.iron)
  for k in range(4):pane(d,.151*(k-1.5),-.368,.112,.045,.303,.021,.017,c.honey if k==1 else c.steel)
 # Forward range finder, lenses seated behind a low protective rim. The
 # copper guard is inset into the edge of the narrow elliptical nose.
 with a.xf((9.382,0.,.853),-pi/2),d.xf((9.382,0.,.853),-pi/2),g.xf((9.382,0.,.853),-pi/2):
  def face(g,w,h,p,l,m):
   path=[(w*.5*cos(t),h*.5*sin(t)) for t in np.linspace(0,tau,88,endpoint=False)]
   g.extrude(path,p,l,m)
  face(a,1.48,.536,-.05,.097,c.base)
  face(d,1.391,.476,.038,.034,c.brass)
  face(d,1.321,.411,.067,.018,c.dark)
  for i in (-1,0,1):
   p=.38*i
   with g.xf((p,.088,0.),(pi/2,0.,0.)):
    r=.107 if i else .165
    g.cyl((0.,0.,-.004),r,.061,c.iron,30)
    g.band((0.,0.,-.033),r-.036,r-.011,.037,c.steel,31)
    g.cyl((0.,0.,-.041),r-.033,.063,c.glass,35)
    g.oval((0.,0.,-.069),(r-.047,r-.047,.029),c.glass,26,13)
    if i==1:g.cyl((.017,.016,-.097),.0123,.009,c.port,18)
  for s in [-1,1]:
   for k in range(3):d.block(((.527+.033*k)*s,.087,.0),(.012,.037,.129-.031*k),c.salt)
 for batch in (a,b,d,g):batch.finish()
