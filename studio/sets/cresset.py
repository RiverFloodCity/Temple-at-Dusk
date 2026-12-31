"""Weather skin of the high rooms.

The great circle rests at +24.230 m from the break in the shaft. Its 11 bays
and the vestibule fall *between* the external arches. 24 narrow lights on the
clerestory below it turn into twelve large feet and 48 copper valleys above.
Dimensions are local metres. The top of the light remains at +38.78.
"""
from lib.finish import *

def panel(g,z0,z1,r0,r1,angle,width,depth,m,n=8):
 # Radial tapered tile, closed ends for the open joints.
 a=np.linspace(angle-.5*width,angle+.5*width,n+1)
 c,s=np.cos(a),np.sin(a)
 rows=[list(zip(s*r,-c*r,[z]*len(a))) for r,z in [(r0,z0),(r1,z1),(r1-depth,z1),(r0-depth,z0)]]
 start=len(g.v)
 g.rows(rows,m,wrap=False,loop=True)
 g.face(tuple(range(start,start+4*(n+1),n+1)),m)
 g.face(tuple(range(start+n,start+4*(n+1),n+1))[::-1],m)

class Lantern:
 def __init__(self,t,num,co,at):
  self.t=t;self.i=num;self.co=co;self.at=at
  self.g=Batch('Cupola   /   the thirty-eight metre chamber',co)
  self.p=Batch('Cupola   /   limestone, joints, voussoirs',co,bv=.018,seg=2)
  self.h=Batch('Cupola   /   folds of the ribs',co,bv=.037,seg=2)
  self.d=Batch('Cupola   /   copper rain screens and hatch pulls',co)
  self.u=random.Random(1360+num)
  self.guest=t.watch and num==2 if hasattr(t,'watch') else False
  def glow(n,c,e):return t.air.apply(emit('Cupola • '+n,c,e if t.late else e*.21),.82)
  self.ivory=glow('High window','#ffc189',1.86)
  self.rose=glow('Pilots','#ff883e',3.12)
  self.blue=glow('Gallery','#97c5df',.868)
  self.smoke=glow('Shelves','#728a9a',.283)
  self.ruby=glow('Warning lens','#ff4218',9.6)
  self.lower();self.shroud();self.platform();self.ceiling();self.ribs();self.finial()
  for g in [self.g,self.h,self.p,self.d]:
   g.finish(at)
  if 'retainer' in sc().get('Variant','').split('+'):
   from sets.gilt import finish
   finish(self)
 def lower(self):
  g,h,p,d,t=self.g,self.h,self.p,self.d,self.t
  g.lathe((0,0,0),[(13.79,-1.69),(14.48,-.711),(14.7,-.61),(15.13,.109),(15.133,.382),(14.884,.454),(14.923,1.134),(14.739,1.319),(13.422,1.998),(13.111,2.397),(12.878,10.993),(13.41,11.498),(13.327,12.015)],
          [t.ash,t.copper,t.trava,t.bronze,t.slit,t.ash,t.rail,t.copper,t.trava,t.slit,t.bronze,t.ash],144,False)
  for z,r,w,m in [(-.479,14.927,.17,t.bronze),(.444,15.152,.113,t.copper),(.662,14.993,.031,t.rail),(1.113,15.029,.153,t.bronze),(1.314,14.818,.048,t.copper),(2.295,13.854,.39,t.copper),(2.54,13.953,.086,t.bronze),(2.877,13.576,.211,t.ash),(10.428,13.468,.281,t.bronze),(10.611,13.529,.071,t.rail),(10.984,13.482,.61,t.ash),(11.398,13.654,.17,t.copper),(11.559,13.753,.138,t.rail)]:
   g.band((0,0,z),12.652,r,w,m,144,False)
  for i in range(24):
   a=tau*i/24
   panel(p,.521,1.019,15.074,15.057,a,rad(14.88),.21,t.plates[(i+self.i)%6],5)
   # Alternating vacant and inhabited archivolt, three lights per bay
   with d.xf(r=a),p.xf(r=a):
    p.block((0,-13.31,6.595),(3.29,.426,7.429),t.copper)
    d.block((0,-13.541,6.412),(3.114,.069,6.268),t.slit)
    d.block((0,-13.635,5.517),(2.964,.148,3.511),t.glass)
    d.block((0,-13.634,8.621),(2.981,.154,1.425),t.glass)
    for j,z in enumerate((3.621,4.944,5.484,6.861,7.315,7.937,8.791,9.493)):
     d.block((0,-13.716,z),(3.091,.132,.031 if j not in (0,6) else .102),t.bronze if j in (1,4) else t.copper)
    room=self.u.choices([self.ivory,self.blue,self.smoke,t.glass],[21,37,27,15])[0]
    for k in range(3):
     xx=(k-1)*.881
     if (i+2*self.i)%7!=4:
      glow=room if self.u.random()>.17 else self.smoke
      d.block((xx,-13.725,6.163),(.817,.075,1.274),glow)
      if glow==self.ivory:
       for q in range(3):
        d.block((xx-.251+.251*q,-13.779,6.652),(.052,.06,.281),t.copper)
      if (i*3+k+self.i)%9==0:
       d.block((xx,-13.757,6.119),(.826,.104,.229),t.copper)
     else:
      for q in range(5):d.block((xx,-13.706,5.513+q*.312),(.795,.256,.144),t.ash)
     d.block((xx,-13.576,9.878),(.735,.186,.374),t.slit)
     for q in range(5):d.block((xx+(q-2)*.137,-13.687,9.897),(.056,.099,.347),t.rail)
    for x in [-1.334,-.44,.44,1.334]:
     d.block((x,-13.798,6.483),(.064,.149,5.931),t.copper)
    p.block((0,-13.79,5.304),(3.012,.437,.291),t.ash)
    p.block((0,-13.843,5.492),(2.873,.45,.116),t.bronze)
    p.block((0,-13.779,7.048),(3.153,.471,.297),t.copper)
    p.block((0,-13.819,7.164),(3.063,.49,.064),t.rail)
   with h.xf(r=a+tau/48),d.xf(r=a+tau/48):
    h.taper(0,-13.762,1.249,11.256,.596,1.349,.523,1.082,t.plates[(2*i+3)%6],dy=.211)
    d.taper(0,-14.405,1.493,11.222,.234,.254,.168,.211,t.bronze,dy=.362)
    for z,r,w,mat0 in [(2.61,14.379,.384,t.ash),(2.86,14.39,.121,t.rail),(10.72,14.126,.132,t.bronze),(10.959,14.197,.202,t.copper)]:
     d.block((0,-r+.291,z),(.717,.964,w),mat0)
   if i%2==1:
    with h.xf(r=a),p.xf(r=a):
     h.taper(0,-13.947,1.391,3.851,1.154,2.196,.527,.799,t.ash,dy=.26)
     h.taper(0,-14.354,9.049,11.198,.299,.263,1.129,.839,t.trava,dy=.293)
     p.block((0,-14.761,1.792),(.661,1.114,.284),t.bronze)


 def shroud(self):
  g,h,p,d,t=self.g,self.h,self.p,self.d,self.t
  g.lathe((0,0,0),[(13.243,11.609),(13.682,11.923),(13.692,12.319),(13.451,12.631),(12.363,18.405),(12.627,18.732),(12.74,19.264),(12.737,20.317),(12.367,20.436),(12.136,20.807),(11.964,21.137)],
          [t.ash,t.copper,t.bronze,t.copper,t.ash,t.copper,t.slit,t.ash,t.bronze,t.trava],144,False)
  for z,r,dz,m in [(11.846,13.776,.082,t.rail),(12.175,13.838,.107,t.bronze),(12.478,13.672,.114,t.rail),(12.647,13.672,.069,t.copper),(13.078,13.663,.105,t.ash),(18.616,12.688,.183,t.bronze),(18.889,12.913,.215,t.trava),(19.119,12.986,.142,t.bronze),(19.312,12.927,.087,t.rail),(20.158,12.941,.205,t.copper),(20.366,12.884,.073,t.rail),(20.559,12.887,.263,t.ash),(20.882,12.508,.107,t.bronze)]:
   g.band((0,0,z),12.028,r,dz,m,144,False)
  # Staggered joints stepped around the drum. A few full height reveals are left in shadow.
  def radius(z):return 13.682-.1928*(z-12.62)
  for bay in range(12):
   a=tau*bay/12
   for row,marks in enumerate(([0,1.39,2.61,4.],[0,1,2,3,4],[0,1,3,4],[0,1.67,2.33,4])):
    z,z1=[(12.997,14.129),(14.151,15.974),(15.994,17.684),(17.716,18.533)][row]
    for j,(v,w) in enumerate(zip(marks,marks[1:])):
     mat=t.plates[(self.i*7+bay*2+j*3+row*2)%6]
     panel(p,z,z1,radius(z),radius(z1),a+rad((v+w-4)*3.75),rad((w-v)*7.5-.094),.372,mat,max(5,round((w-v)*6)))
   for k in range(4):
    ang=a+rad((k-1.5)*7.5)
    panel(d,19.337,20.093,12.794,12.789,ang,rad(7.409),.189,t.slit,4)
    with d.xf(r=ang):
     d.block((0,-12.785,19.751),(1.481,.201,.53),t.copper)
     for l in range(3):
      d.block((0,-12.913,19.514+l*.189),(1.466,.163,.067),t.ash)
     if (bay+k+self.i)%4==1:
      d.block((0,-12.901,19.983),(.896,.133,.063),self.ivory)
   with h.xf(r=a+pi/12),p.xf(r=a+pi/12),d.xf(r=a+pi/12):
    # A narrow chase precedes the projecting sprung foot.
    p.taper(0,-13.551,12.542,17.881,.918,.738,1.371,1.667,t.ash,dy=.982)
    p.taper(0,-13.889,12.733,17.389,.471,.138,.519,.223,t.copper,dy=.434)
    for s in (-1,1):
     p.taper(s*.31,-13.914,12.941,17.601,.096,.108,.102,.138,t.bronze,s*.093,.416)
    for j in range(5):
     d.block((0,-13.934+.052*j,13.512+.368*j),(.416,.083,.106),t.rail)
    h.taper(0,-12.83,16.034,21.413,1.409,1.431,1.899,1.517,t.trava,dy=-.016)
    h.taper(0,-13.536,16.049,21.346,.811,.261,1.369,.696,t.bronze,dy=-.094)
    p.taper(0,-13.633,16.518,21.587,.396,.156,.858,.337,t.copper,dy=-.226)
    h.block((0,-12.701,21.031),(1.975,2.068,.344),t.ash)
    p.block((0,-12.947,21.204),(1.714,1.917,.094),t.rail)
   # Bronze apron: controlled broad limestone remains visible below the windows.
   with d.xf(r=a):
    d.taper(0,-12.809,17.593,18.615,1.269,.178,1.622,.227,t.copper,dy=.185)
    d.block((0,-12.88,17.608),(1.437,.259,.062),t.bronze)
    for j in range(-5,6):
     u=j*.112
     d.taper(u,-12.865,17.617,18.502,.044,.102,.066,.088,t.bronze,dx=u*.196,dy=.186)
 def platform(self):
  g,h,p,d,t=self.g,self.h,self.p,self.d,self.t
  # Sump, open working space behind the ridge and a second sill against the interior.
  g.lathe((0,0,0),[(12.059,20.729),(11.843,21.299),(10.733,21.366),(10.617,21.647),(10.43,21.882),(10.433,23.3),(10.783,23.494),(10.801,23.622),(10.588,23.764),(9.667,23.87),(9.483,24.107)],
      [t.copper,t.ash,t.bronze,t.copper,t.slit,t.ash,t.rail,t.bronze,t.trava,t.copper],144,False)
  for z,r,w,m in [(21.119,12.275,.177,t.ash),(21.247,12.131,.163,t.bronze),(21.424,10.977,.121,t.rail),(21.627,10.796,.177,t.copper),(21.791,10.791,.037,t.bronze),(23.337,10.672,.093,t.bronze)]:
   g.band((0,0,z),9.899,r,w,m,144,False)
  for k in range(12):
   a=tau*k/12
   for j in range(-2,3):
    b=a+j*rad(5.372)
    panel(p,21.321,21.406,11.859,11.842,b,rad(5.283),1.487,t.plates[(j+2*k)%6],6)
    with d.xf(r=b):
     d.block((0,-10.471,22.531),(.972,.216,1.347),t.ash)
     d.block((0,-10.578,22.554),(.678,.136,1.261),t.slit)
     for l in range(4):
      d.block((.152*(l-1.5),-10.666,22.528),(.044,.125,1.113),t.copper)
     for z in (22.168,22.889):
      d.block((0,-10.731,z),(.728,.084,.059),t.bronze)
     if j==0 or (k+self.i)%5==0:
      d.block((0,-10.675,22.819),(.521,.139,.058),self.ivory if j==0 else self.smoke)
   # Balustrade follows the folded drain. This ledge is some 0.95 m deep.
   for j in range(-3,4):
    ang=a+rad(3.619*j)
    with p.xf(r=ang),d.xf(r=ang):
     p.block((0,-11.737,21.477),(.18,.209,.166),t.bronze)
     d.rod((0,-11.724,21.397),(0,-11.633,22.469),.034,t.copper,10,.028)
     d.block((0,-11.627,22.474),(.089,.091,.08),t.rail)
   for z,r,w,m in [(21.571,11.711,.056,t.copper),(21.855,11.685,.019,t.bronze),(22.221,11.651,.015,t.bronze),(22.489,11.631,.038,t.bronze)]:
    d.hoop((0,0,z),r,w,m,18,6,a-pi/2-rad(12.064),rad(24.128))
  if not self.guest:
   # In the three companion towers dark shutters and glowing upper lights,
   # below solid sills. Their scale is that of the chamber in tower 2.
   g.cyl((0,0,24.205),9.502,.76,t.trava,96,False)
   g.cyl((0,0,24.683),9.244,.216,t.bronze,96,False)
   g.cyl((0,0,27.106),8.478,4.991,t.slit,96,False,6.953)
   for k in range(12):
    v=rad(30*k)
    with p.xf(r=v),d.xf(r=v):
     m=self.u.choice([self.smoke,self.blue,self.blue,self.ivory,self.ivory,t.glass])
     for j in (-1,0,1):
      d.taper(j*1.434,-8.587,24.736,28.975,1.444,.177,1.206,.209,m,dx=-j*.232,dy=1.21)
     for j in range(4):
      p.taper((j-1.5)*1.428,-8.712,24.652,29.213,.14,.288,.141,.231,t.bronze,dx=-(j-1.5)*.235,dy=1.293)
     for z in (24.86,25.369,28.411,28.87):
      d.block((0,-8.89+.283*(z-24.65),z),(4.788-.15*(z-24.65),.354,.111),t.copper)
     d.block((0,-7.716,29.368),(4.476,1.051,.794),t.ash)


 def ceiling(self):
  g,h,p,d,t=self.g,self.h,self.p,self.d,self.t
  # Above the cap of the room the copper is folded over a much smaller core.
  g.lathe((0,0,0),[(9.086,30.108),(9.169,30.241),(9.147,30.352),(9.228,30.393),(9.212,30.544),(9.111,30.582),(8.791,31.118),(7.893,32.972),(7.009,34.661),(5.596,35.749),(4.881,36.736),(3.298,37.117),(2.167,37.577),(.823,38.119)],
    [t.slit,t.bronze,t.trava,t.rail,t.copper,t.ash,t.slit,t.slit,t.copper,t.ash,t.bronze,t.copper,t.bronze],144,False)
  for z,r,w,m in [(29.842,9.188,.11,t.ash),(30.073,9.263,.093,t.copper),(30.241,9.277,.069,t.bronze),(30.389,9.355,.113,t.copper),(30.528,9.269,.084,t.rail),(31.137,9.067,.156,t.bronze),(31.339,8.947,.109,t.ash),(33.851,7.821,.194,t.copper),(34.111,7.772,.242,t.bronze),(34.269,7.698,.058,t.rail),(34.449,7.557,.181,t.copper),(36.671,5.481,.119,t.rail),(36.887,5.316,.227,t.bronze)]:
   g.band((0,0,z),4.887,r,w,m,144,False)
  for k in range(12):
   a=k*pi/6
   panel(p,30.651,31.053,9.204,9.064,a,rad(29.83),.354,t.plates[k%6],13)
   panel(p,34.582,35.711,7.359,6.41,a,rad(29.84),1.231,t.plates[(k+2)%6],13)
   panel(p,35.741,36.717,6.385,5.214,a,rad(29.84),1.061,t.ash,13)
   for j in range(-2,3):
    angle=a+rad(j*4.617)
    panel(d,31.43,33.899,8.854,7.669,angle,rad(4.464),.23,t.glass if (k+j+self.i)%5 else t.copper,6)
    with d.xf(r=angle):
     d.taper(0,-8.872,31.441,33.848,.055,.126,.039,.156,t.bronze,dy=1.171)
     d.taper(.248,-8.919,31.44,31.831,.054,.134,.043,.097,t.copper,dy=.185)
   with d.xf(r=a),p.xf(r=a):
    for z,r,w,m in [(31.688,8.797,.072,t.copper),(32.224,8.551,.064,t.bronze),(33.699,7.856,.044,t.copper)]:
     panel(d,z-w*.5,z+w*.5,r+.017,r-.013,0,rad(22.96),.146,m,12)
    p.taper(0,-7.304,34.491,35.836,.43,.321,.22,.236,t.bronze,dy=1.023)
    p.block((0,-7.296,34.529),(.588,.571,.101),t.bronze)
    for j in (-1,1):
     for i in range(5):
      u=j*(.498+.162*i)
      d.taper(u,-6.213,35.806,36.462,.091,.305,.057,.211,t.copper,dx=-u*.134,dy=.753)
   for j in range(4):
    angle=a+(j-1.5)*pi/24
    panel(d,37.006,37.493,4.913,2.824,angle,rad(7.26),.631,[t.bronze,t.ash,t.ash,t.copper][(k+3*j+self.i)%4],4)
    with d.xf(r=angle):
     d.rod((0,-4.998,37.033),(0,-2.648,37.529),.049,t.bronze,7,.042)
 def ribs(self):
  g,h,p,d,t=self.g,self.h,self.p,self.d,self.t
  # Heights, outer reach, inside face, width. Face creases carry the lower
  # lights skywards around the pitch change, in line with the internal piers.
  path=[(20.931,13.411,10.872,1.873),(21.716,13.042,10.481,1.733),(23.504,12.584,10.131,1.588),(24.236,12.219,9.273,1.498),(25.001,11.867,9.069,1.469),(28.494,10.473,8.066,1.182),(30.464,9.979,7.921,1.163),(31.376,9.527,7.679,1.159),(34.466,7.984,6.526,1.034),(35.968,6.612,5.069,.931),(36.808,5.336,4.131,.792)]
  for k in range(12):
   a=k*pi/6+pi/12
   with h.xf(r=a),p.xf(r=a),d.xf(r=a):
    for j,((z,r,b,w),(z1,r1,b1,w1)) in enumerate(zip(path,path[1:])):
     center,center1=-.5*(r+b),-.5*(r1+b1)
     base=t.plates[(k+1)%6] if j<7 else t.bronze
     h.taper(0,center,z-.026,z1+.03,w,r-b,w1,r1-b1,base,dy=center1-center)
     p.taper(0,-r,z,z1,.61*w,.233,.61*w1,.217,t.ash if j<7 else t.copper,dy=r-r1)
     d.taper(0,-r-.122,z,z1,.314*w,.057,.314*w1,.057,t.copper,dy=r-r1)
     for s in (-1,1):
      x0=w*s;x1=w1*s
      p.taper(.236*x0,-r-.121,z,z1,.078*w,.129,.078*w1,.103,t.bronze,dx=.236*(x1-x0),dy=r-r1)
      d.taper(.431*x0,-r-.025,z,z1,.055,.081,.045,.073,t.rail,dx=.431*(x1-x0),dy=r-r1)
      if j in (2,3,4,5):
       d.rod((.504*x0,-r+.393,z),(.504*x1,-r1+.393,z1),.054,t.bronze,8,.044)
       d.taper(.503*x0,-b-.373,z,z1,.082,.268,.067,.198,t.copper,.503*(x1-x0),b-b1)
     if j in (1,2,5,7,9):
      p.block((0,-r+.218,z),(w+.07,1.099,.163),t.bronze)
      d.block((0,-r-.286,z+.048),(w+.082,.112,.048),t.rail)
      for s in (-1,1):d.rod((w*.383*s,-r-.181,z-.023),(w*.383*s,-r-.374,z-.023),.042,t.copper,10)
    # The vertical trim shadows a faint strip of opal glass in the crown.
    if (k+self.i)%3!=0:
     for q in (0,1):
      d.taper(0,-11.817+q*.594,25.581+q*1.49,26.913+q*1.49,.067,.048,.055,.042,self.ivory,dy=.534)
    for s in (-1,1):
     p.block((s*.587,-11.049,23.063),(.531,1.199,.286),t.copper)
     p.taper(s*.617,-11.213,23.129,25.388,.613,1.327,.242,.823,t.trava,dx=s*.023,dy=1.114)
     d.rod((s*.636,-11.647,23.452),(s*.622,-10.561,25.094),.063,t.bronze,8,.044)
     for j in range(4):d.block((s*.119,-13.141+.079*j,22.212+j*.307),(.088,.179,.161),t.bronze)
 def finial(self):
  g,p,d,t=self.g,self.p,self.d,self.t
  for z,rad0,rad1,w,m in [(37.55,2.893,2.293,.194,t.copper),(37.746,2.271,1.423,.236,t.bronze),(37.905,1.686,1.682,.121,t.ash),(38.013,1.597,1.379,.086,t.rail),(38.089,1.255,1.21,.141,t.copper),(38.185,1.071,.995,.114,t.bronze),(38.411,.848,.786,.441,self.ruby if t.late else t.glass),(38.671,.902,.792,.096,t.bronze),(38.756,.536,.362,.037,t.rail)]:
   g.cyl((0,0,z),rad0,w,m,48,False,rad1)
  for j in range(16):
   with d.xf(r=j*pi/8):
    d.rod((0,-.898,38.186),(0,-.819,38.643),.036,t.copper,7)
    if j%2==1:
     d.block((0,-1.405,37.993),(.173,.472,.167),t.bronze)
     d.cyl((0,-1.381,38.119),.048,.139,t.rail,8)
  for z,r in [(38.303,.854),(38.547,.821)]:d.hoop((0,0,z),r,.019,t.bronze,48,6)

