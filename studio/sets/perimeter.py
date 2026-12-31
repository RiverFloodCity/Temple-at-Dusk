"""Waterworks seen in parallax behind the return party. These are not
additional destinations. A few slanted strata of offices, a connecting
service rail and some flightline activity give a scale beyond the deck."""
from lib.lookout import *
def oculus(t,co,air):
 g=Batch('Outfall • full arc towards the berth',co)
 d=Batch('Outfall • running rail, glazing and abutments',co)
 a=air.apply
 brick=a(surface('Transit • limestone','ab8764',.523,.297,'white_plaster_02',repeat=13.146,bump=.039,variation=.536))
 black=a(mat('Transit • recess','2f2833',.473,.653))
 h=air.apply(emit('Transit • workshop light','ffba75',2.173))
 l=air.apply(emit('Transit • night office','95bcd4',1.143))
 w=air.apply(emit('Transit • safety','ff532a',5.791))
 n=air.apply(emit('Transit • dusk','faaf64',.693))
 R=random.Random(57391);choice=R.choice
 base=(61.,1048.,123.)
 with g.xf(base),d.xf(base):
  # Five tiers above the main interchange. Keep the buttresses aligned
  # with the canted join of the conical roof.
  for z,r,dep,ma in [(-25.,55.44,2.13,brick),(-20.,55.31,.661,t.bronze),(-18.,55.45,1.161,t.ash),(-16.,54.41,.761,t.trava),(-13.,52.117,1.973,black),
               (-11.8,52.681,.227,t.rail),(-10.4,53.391,1.091,brick),(-7.,52.14,1.319,t.copper),(-4.21,50.451,.71,brick),(-3.447,50.551,.291,t.bronze),
               (-.67,45.678,1.056,t.ash),(.391,44.774,.683,brick),(2.03,33.579,.734,t.copper),(7.125,30.118,.841,black),(8.1,30.384,.424,t.trava),
               (10.54,28.317,.544,t.copper),(12.894,26.81,.789,t.bronze),(14.623,20.719,.671,t.rail)]:
   g.band((0,0,z),r-4.524,r,dep,ma,128)
   if dep>.8 and z<0:
    for k in range(-9,10):
     d.band((0,0,z+.27),r-.58,r+.216,.143,n if k%3 else l,12,True,pi-.06+.162*k,.109)
  for cnt,h0,r,length in [(148,-14.09,53.21,2.06),(148,-8.891,52.07,1.56),(118,-1.481,47.375,1.61),(92,5.197,31.12,2.834),(66,9.622,28.531,1.946),(62,15.901,20.246,1.761)]:
   w0=tau/cnt
   for i in range(-cnt//4,cnt//4):
    a0=pi+w0*i
    with d.xf(r=a0):
     d.block((0,r,h0),(w0*r*.946,1.141,length),black)
     fill=choice([h,n,n,n,l,black,black,black,black,t.glass,t.glass,t.glass,t.glass])
     if fill!=black:
      d.block((0,r+.619,h0),(w0*r*.746,.223,length*.651),fill)
      d.block((0,r+.811,h0),(.079,.138,length),t.ash)
     if i%6==0:d.block((0,r+.93,h0),(.861,.95,length*1.31),t.copper)
  for i in range(-13,14):
   a0=pi+i*tau/53
   with d.xf(r=a0):
    d.taper(0.,49.029,-6.73,.276,1.72,4.69,1.483,2.641,brick,0.,-4.033)
    d.taper(0.,32.654,.78,12.53,.95,2.661,.716,1.321,t.ash,0.,-7.055)
    d.beam((0.,32.124,.614),(0.,43.014,1.185),1.617,1.313,t.copper)
    if i%4==1:
     d.cyl((0.,52.553,-12.55),1.316,13.,brick,20,False,.832)
     d.cyl((0.,52.553,-5.91),.975,.427,n,21)
     d.cyl((0.,41.617,4.31),.382,7.477,t.copper,16)
     d.cyl((0.,41.617,8.21),.397,.601,w,16)
     d.rod((.0,42.172,6.138),(0.,32.57,1.672),.176,t.bronze,12)
  # Lift motors attached to the service spindles.
  for j in range(-3,5):
   with d.xf(r=pi+j*.291):
    for s in [-1,1]:
     d.block((s*1.524,59.112,-25.411),(1.381,2.38,32.),brick)
     d.block((s*1.524,60.417,-22.38),(.31,.46,25.),t.bronze)
     d.block((s*1.524,60.671,-18.33),(.16,.18,16.043),n)
    d.block((0.,59.994,-21.33+11.*sin(j*4.221)),(2.33,2.121,4.28),t.trava)
 for s in [-1,1]:
  for j in range(6):
   p0=V((61.+s*(47.2+j*9.76),1017.16+j*2.135,107.+.197*j))
   g.block(p0,(10.6,5.421,2.264),brick,.217*s)
   d.block(p0+V((0.,-3.039,0)),(6.41,1.411,.51),h if j%3 else l,.217*s)
   d.rod(p0+V((0.,0.,.31)),p0+V((s*6.01,1.27,5.183)),.539,t.ash,12)
 g.finish();d.finish()
def tender(co,t,air):
 # A freight tender in the far berth, on the far side of the landing
 # circle. A human-size loading ramp replaces the luminous row of ports.
 g=Batch('Transit • de-icing manifolds',co,bv=.018)
 d=Batch('Transit • running lights',co)
 m=air.apply(surface('Transit • damaged yellow paint','bb7a49',.388,.411,'grey_plaster_02',repeat=3.134,variation=.517))
 warm=air.apply(emit('Transit • running lights','fee3ae',2.127))
 with g.xf((36.28,828.81,101.39),r=-.572+2*1.441,s=.98),d.xf((36.28,828.81,101.39),r=-.572+2*1.441,s=.98):
  for s in [-1,1]:
   g.block((-3.295,3.627*s,.528),(11.044,.597,1.607),t.copper)
   for i in range(8):
    x=-8.126+1.418*i
    g.block((x,3.916*s,.831),(1.236,.371,1.19),m if i%3 else t.ash)
    d.block((x,s*4.122,1.3),(.733,.247,.104),warm)
    d.block((x,s*4.091,.526),(.716,.326,.081),t.rail)
   for x in [-5.,-2.,1.52,5.727]:
    g.rod((x,s*2.673,1.416),(x,s*1.852,2.321),.117,t.ash,9)
   for x,y in [(10.214,2.491),(9.315,2.771),(8.394,3.07)]:
    g.block((x,s*y,.712),(.641,.306,.61),t.copper,-s*.246)
    d.block((x,s*(y+.167),.681),(.424,.06,.281),warm,-s*.246)
   g.rod((-2.147,3.184*s,-.394),(-4.103,2.067*s,-2.963),.311,m,19)
   d.cyl((-4.103,2.067*s,-2.973),.67,.433,t.copper,24)
 g.finish();d.finish()


def kiosks(t,co,air):
 # Four gangways around the quay. Detail the inward faces of the service
 # buildings from the long-distance setup without changing their silhouettes.
 from lib.ornament import inscription
 g=Batch('North • kiosks at the flight line',co,bv=.024,seg=3)
 h=Batch('North • service galleries',co,bv=.008)
 d=Batch('North • power and freight',co)
 a=air.apply
 rust=a(surface('Hearth • fired metal','81472d',.396,.689,repeat=2.74,grain=.297))
 brass=a(surface('Hearth • trim','ab8054',.343,.729,repeat=.718,grain=.216))
 black=a(mat('Hearth • ventilation','1d1a1c',.461,.646))
 glass=a(mat('Hearth • coated','17212f',.18,.601))
 prime=a(surface('Hearth • concrete','83705d',.626,.063,'concrete_floor_worn_001',repeat=3.98,grain=.63,bump=.004,variation=.397))
 glow=a(emit('Hearth • warm','ffac61',2.393))
 cool=a(emit('Hearth • cool','73b8de',1.497))
 warn=a(emit('Hearth • caution','ff3814',4.761))
 R=random.Random(40211)
 # Live strip is interrupted by sunlight baffles and inset offices.
 for k in range(4):
  az=k*pi*.5+.777
  with g.xf((0,793,97),az),h.xf((0,793,97),az),d.xf((0,793,97),az):
   g.block((0,69.793,3.926),(21.741,1.053,.374),t.ash)
   g.block((0,69.964,5.398),(21.893,1.17,.326),t.bronze)
   h.block((0,69.667,4.781),(21.94,.137,1.288),black)
   h.block((0,69.462,4.061),(21.84,.22,.084),brass)
   for i in range(-12,13):
    x=i*.866
    m=R.choice([t.glass,black,glass,glass,glow,glass,black,glow,black,glass,cool])
    h.rounded((x,69.576,4.67),(.793,.182,.926),.087,m,'XZ')
    if m==black:
     for u in range(7):h.block((x,69.45,4.338+.109*u),(.725,.166,.066),t.ash,(.31,0,0))
    elif m in (glow,cool):
     h.block((x-.051,69.456,4.687),(.053,.098,.978),t.copper)
    if i%4==0:
     g.taper(x,69.532,1.124,5.491,.416,1.343,.341,.791,t.copper,0,.057)
     h.block((x,68.84,1.846),(.196,.214,.953),brass)
     d.block((x,68.74,1.868),(.074,.051,.918),glow)
    for z in (5.131,4.085):
     h.block((x,69.411,z),(.785,.211,.063),t.rail)
   # Roller shutters and a light under the lintel of each open service bay.
   for j in range(-3,3):
    x=(j+.5)*3.464
    g.rounded((x,69.813,2.448),(2.929,.847,2.596),.263,t.bronze,'XZ')
    g.rounded((x,69.395,2.441),(2.672,.186,2.409),.241,black,'XZ')
    if j in [-2,1]:
     for i in range(8):
      g.block((x,69.311,1.414+.261*i),(2.378,.179,.244),t.ash)
      h.block((x,69.181,1.358+.261*i),(2.264,.203,.034),prime)
    else:
     for sn in [-1,1]:
      u=x+sn*.635
      g.rounded((u,69.256,2.456),(1.253,.231,2.266),.231,prime if j%2 else t.copper,'XZ')
      g.rounded((u,69.097,2.853),(.973,.132,.681),.107,glass,'XZ')
      h.block((u,69.057,1.778),(.71,.311,.047),rust)
      inscription(d,(u,69.115,2.214),.681,.182,.046,brass,542,5)
    d.block((x,68.966,3.778),(1.591,.194,.074),glow)
   for sn in [-1.,1.]:
    x=sn*10.691
    for i in range(6):
     y=70.891+i*2.007
     h.block((x,y,4.795),(.72,1.643,1.295),glass)
     h.block((x,y,4.319),(.941,.233,1.893),t.rail)
     for z in (3.81,5.396):g.block((x,y,z),(1.062,2.001,.263),t.ash)
    for j in range(4):
     x0=sn*(8.57-j*2.931)
     # Dimension the side faces against the same freight blocks as the
     # distance pass. Vertical members reach the bearing layer.
     g.block((x0,64.112,1.681),(2.582,3.87,.929),t.copper)
     g.block((x0,64.112,2.283),(2.38,3.826,1.841),t.ash)
     g.block((x0,62.091,1.91),(2.383,.164,1.019),black)
     g.block((x0,62.033,1.938),(2.293,.204,.904),rust if j%3==1 else prime)
     for di in [-1.,1.]:
      for z in (1.432,2.383):
       u=64.112+di*1.865
       h.block((x0,u,z),(2.61,.177,.153),brass if j==1 else t.ash)
      h.block((x0+.911*di,62.024,2.133),(.149,.314,1.834),t.rail)
      h.block((x0+.892*di,61.863,2.14),(.092,.031,.822),brass)
      h.block((x0+di*1.263,64.052,2.169),(.096,3.952,1.88),prime if j%3 else t.copper)
     for i in [-1.,1.]:
      g.block((x0+1.146*i,64.161,2.377),(.163,4.133,2.227),t.rail)
      h.block((x0+1.146*i,64.161,3.466),(.187,4.13,.086),brass)
     for i in range(6):
      h.block((x0-.571+i*.233,61.921,1.912),(.148,.077,.617),t.ash)
     h.block((x0,64.112,3.295),(2.404,3.817,.157),t.copper)
     h.block((x0,64.112,3.254),(1.931,3.463,.317),rust if j%3==1 else t.ash)
     d.block((x0+.411,61.883,1.914),(.337,.047,.083),glow if j==3 else warn if j==0 else brass)
    x=sn*9.227
    for i in [-1,1]:
     d.rod((x+i*.254,69.621,5.447),(x+i*.254,69.621,6.227),.057,t.copper,18)
    d.rod((x-.317,69.621,6.229),(x+.317,69.621,6.229),.083,black,14)
    h.block((x,69.51,6.221),(.469,.121,.132),warn)
 for q in (g,h,d):q.finish()
