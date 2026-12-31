"""Local paint relief and service equipment on the Nu. Baked positions
are in the hull frame, nose towards -Y. No change to the passenger lane.
"""
from lib.finish import *

def fired(g,p,c,m,r,wear,gloss,flags):
 # Three spatial scales of paint. Eroded enamel reveals primer, then metal.
 # Gravity streaks below joints differ from air erosion along the Y axis.
 x,y,z=g.xyz(p)
 ax=g.val('ABSOLUTE',x)
 def band(v,lo,hi,fade=.03):
  return g.mul(g.map(v,lo-fade,lo+fade,0.,1.),g.map(v,hi+fade,hi-fade,0.,1.))
 def noise(dims,s=1.,detail=4.,rough=.58,dist=0.):
  return g.noise(g.vec('MULTIPLY',p,dims),s,detail,rough,dist)
 def strength(noise,k):return g.madd(noise,k,1.-k*.5)
 hull=g.noise(p,.712,5.41,.64,.277)
 under=g.noise(p,2.31,5.,.612,.215)
 grain=g.noise(p,269.,2.73,.617)
 micro=g.noise(p,45.41,3.8,.692,.211)
 wash=noise((18.,13.71,1.481),detail=3.34,rough=.689,dist=.198)
 draft=noise((34.21,2.843,54.67),detail=4.1,rough=.584,dist=.243)
 stroke=noise((2.411,13.34,18.25),detail=3.31,rough=.669,dist=.162)
 runoff=noise((2.216,2.081,.427),detail=4.,rough=.671,dist=.34)
 mantle=band(ax,1.76,6.31,.21)
 drip=g.mul(mantle,band(y,-2.53,-1.264,.191),band(z,.92,5.81,.381))
 chute=g.mul(band(ax,1.23,1.86,.18),band(y,-9.31,-6.92,.29),band(z,2.,5.6,.29))
 root=g.mul(band(ax,8.21,8.748),band(z,3.56,6.861,.431))
 near=g.add(g.mul(drip,.918),g.mul(chute,.47),g.mul(root,.63))
 drainage=g.add(g.mul(runoff,.487),g.mul(wash,.681),g.mul(micro,.117))
 film=g.mul(g.map(drainage,.569,.32,.0,.56*wear),g.add(.08,near))
 leading=g.mul(band(y,-8.78,-1.426,.791),band(z,1.65,7.43,.65))
 flow=g.add(g.mul(hull,.363),g.mul(draft,.618),g.mul(micro,.117))
 shade=g.mul(g.map(flow,.494,.283,0.,.673),g.add(g.mul(leading,.462),.327))
 chalk=g.mul(g.map(under,.601,.777,0.,.21),band(z,2.,16.,.691))
 blend=g.mul(strength(hull,.764),strength(under,.496),strength(wash,.231*wear),strength(draft,.171),strength(micro,.351))
 pigment=g.tint(c,blend)
 pigment=g.mix(pigment,'231f21',g.add(film,shade))
 pigment=g.mix(pigment,'dac9a7',chalk)
 # The densest chips are near the sills and cylinder roots. Use short
 # broken dabs of primer, avoiding a full outline around every shade.
 chips=g.add(g.mul(micro,.41),g.mul(grain,.213),g.mul(stroke,.19),g.mul(under,.31),g.mul(draft,.151),
             g.mul(near,.058),g.mul(hull,-.231))
 target=.827 if 'scree' not in flags else .774
 primer=g.map(chips,target-.066,target-.012,0.,.69)
 worn=g.map(chips,target-.008,target+.037,0.,.96)
 pigment=g.mix(pigment,'786a58',primer)
 pigment=g.mix(pigment,'b3a891',worn)
 metal=g.madd(worn,.851-m,m,cl=True)
 rough=g.add(g.madd(micro,.318,r-.159),g.madd(hull,-.197,.097),g.madd(draft,.121,-.061),
             g.mul(.179,film),g.mul(.057,primer),g.mul(-.151,worn))
 # The soot field follows the profile and slope of each bank. Primer
 # survives along the two cold ribs. A second, finer leak runs down
 # from each extremity of the pressure box to the lowest inspection row.
 if 'ashfall' in flags and c in ('bcb6a6','959184','d4cdbc','666769','902b24','641f1b','787976'):
  port=g.map(x,-.6,.6,.143,-.121)
  dx=g.add(ax,-3.791,g.mul(port,-1.))
  dz=g.add(z,-4.492)
  hor=g.val('ABSOLUTE',g.add(g.mul(dx,.90489),g.mul(dz,-.42564)))
  vert=g.val('ABSOLUTE',g.add(g.mul(dx,.42564),g.mul(dz,.90489)))
  inner=g.val('MAXIMUM',g.add(hor,-.838),g.add(vert,-1.249))
  heat=g.map(inner,.846,.016,.0,1.)
  smoky=g.add(g.mul(wash,.52),g.mul(under,.337),g.mul(hull,.24),g.mul(micro,.139))
  soot=g.mul(g.map(smoky,.791,.35,.168,.884),heat)
  seep=g.mul(g.map(drainage,.744,.436,.0,.471),band(ax,.254,2.69,.17),band(z,1.189,6.476,.246))
  fallout=g.mul(g.add(soot,seep),g.map(y,7.32,8.924,.0,1.))
  pigment=g.mix(pigment,'201e22',fallout)
  rough=g.add(rough,g.mul(.203,fallout))
 orange=g.bump(grain,.000159,.634)
 longwave=g.bump(under,.00177,.46,orange)
 ridge=g.bump(micro,.000429,.554,longwave)
 normal=g.bump(g.add(g.mul(primer,-1.),g.mul(worn,-.397)),.00104,.414,ridge)
 g.result(g.bsdf(pigment,rough,metal,normal,Coat_Weight=gloss,Coat_Roughness=.261))

def upper(co,p,H):
 # A split telemetry blade. The forward and rear bearings use the
 # physical step in the ridge of the user-supplied Nu.
 h=Batch('Hearth • 153 | Paired aerial and ridge plates',co,bv=.0051)
 a=Batch('Hearth • 154 | Pilot direction finder',co,bv=.0023)
 pt,code=H.hit(3,.021,4.785)
 assert pt and 8.36<pt.z<8.56,(pt,code)
 with h.xf(pt),a.xf(pt):
  h.rounded((0.,0.,.005),(.719,.711,.069),.111,p.sienna)
  h.rounded((0.,0.,.054),(.641,.642,.058),.092,p.red)
  for s in [-1,1]:
   for k in [-1,1]:a.cyl((s*.231,k*.233,.095),.042,.043,p.steel,7)
  h.cyl((0.,0.,.095),.239,.064,p.graphite,27)
  h.cyl((0.,0.,.184),.189,.145,p.steel,24,top=.116)
  h.cyl((0.,0.,.431),.119,.471,p.black,24,top=.089)
  h.cyl((0.,0.,.837),.081,.814,p.graphite,21,top=.058)
  h.cyl((0.,0.,1.368),.053,.671,p.steel,16,top=.036)
  for k in range(3):a.cyl((0.,0.,.412+.102*k),.131-.007*k,.031,p.alloy,22)
  h.cyl((0.,0.,1.703),.055,.074,p.black,16)
  a.cyl((0.,0.,1.752),.041,.039,p.ruby,18)
 for j in range(5):
  y=5.84+j*.588
  t,col=H.hit(3,.011,y)
  if not t or t.z<8.3:continue
  with h.xf(t),a.xf(t):
   h.rounded((0,.0,-.009),(.94,.551,.055),.051,p.fog if j!=3 else p.ivory)
   for k in range(3):
    a.rounded((.0,-.094+.106*k,.012),(.73,.058,.028),.016,p.black)
    a.block((.0,-.112+.106*k,.035),(.714,.021,.028),p.steel)
 for s in [-1.,1.]:
  # Recessed indexing on the crown. No repeated large painted letters.
  for j in range(6):
   y=.012+j*.592
   t,k=H.hit(3,.86*s,y)
   if t:
    with h.xf(t):
     h.rounded((0,0,-.008),(.324,.56,.063),.058,p.fog if j<4 else p.steel)
     h.block((0.,-.116,.021),(.142,.044,.018),p.black)
  for y0 in (4.33,5.81,7.496):
   if 'rivetcaps' in sc()['Variant'].split('+'):
    if y0==5.81:continue
    H.follow(h,3,[(k*s,y0) for k in np.linspace(.04,4.888,137)],.006,p.grey,['ivory'],.0012,8,.096)
   elif 'capstan' in sc()['Variant'].split('+'):
    H.follow(h,3,[(k*s,y0) for k in np.linspace(.04,6.13,171)],.0088,p.grey,['ivory'],.0015,8,.115)
   else:H.follow(h,3,[(k*s,y0) for k in np.linspace(.04,6.21,141)],.014,p.grey,['red','ivory'],.01,8,.21)
 for ob in (h,a):ob.finish()

def housings(co,p):
 # Two large housings below the folding hinge. The sight tubes on the
 # supplied asset have slightly different offsets on the two sides.
 a=Batch('Hearth • 152 | Split housings',co,bv=.0044)
 h=Batch('Hearth • 151 | Throat seals',co,bv=.0024)
 for X in [-5.4537,5.4887]:
  s=-1 if X<0. else 1.
  with a.xf((X,-2.699,3.1722),(pi/2,0.,0.)),h.xf((X,-2.699,3.1722),(pi/2,0.,0.)):
   # A removable mounting ring, a narrow dark seal and two intersecting
   # arcs of red paint. Never repeat the stripes of the wing at this scale.
   for z,r,d,ma in [(-.237,.802,.067,p.sienna),(-.11,.716,.071,p.steel),(.012,.571,.092,p.graphite),(.053,.492,.034,p.black)]:
    a.band((0.,0.,z),r-.061,r,d,ma,52)
   for i in range(10):
    with a.xf(r=tau*i/10),h.xf(r=tau*i/10):
     a.block((.533,.0,.061),(.084,.128,.041),p.grey)
     h.cyl((.52,0.,.081),.026,.024,p.alloy,7)
     a.block((.611,0.,-.026),(.047,.238,.092),p.red if i not in (3,4,5) else p.steel)
   # Preserve the original long tube and smaller pickup beneath. 
   with a.xf((0.,.1503,.0)),h.xf((0.,.1503,.0)):
    a.band((.0,.0,.464),.201,.261,.089,p.graphite,30)
    a.band((.0,.0,.549),.191,.243,.048,p.alloy,28)
    for k in range(5):
     a.band((0.,0.,.682+k*.091),.176,.231-.001*k,.043,p.sienna if k<2 else p.grey,34)
    a.band((0.,0.,1.162),.161,.224,.091,p.steel,29)
    a.lathe((0.,0.,0.),[(.205,1.196),(.221,1.266),(.18,1.351),(.153,1.418),(.134,1.626),(.14,1.647),(.137,1.734),(.108,1.755),(.091,1.748),(.09,1.713)],[p.graphite,p.steel,p.graphite,p.black,p.graphite,p.grey,p.steel,p.black,p.dark],38)
    for k in range(11):
     with h.xf(r=tau*k/11):
      h.block((.182,.0,1.338),(.039,.033,.158),p.black)
    h.cyl((0.,0.,1.731),.09,.008,p.dark,28)
    h.band((0.,0.,1.738),.058,.066,.005,p.fog,27)
   a.band((.0,-.252,.779),.048,.089,.067,p.grey,24)
   a.cyl((.0,-.252,.961),.058,.157,p.black,21)
   h.cyl((.0,-.252,1.04),.049,.025,p.alloy,19)
   h.cyl((.0,-.252,1.052),.039,.013,p.glow,16)
 a.finish();h.finish()


def cassettes(co,p,s):
 # Full-depth cassettes on the measured steps of Nu_Shuttle 55.
 # Unlike an imprint projected on the hull, these bridge the fold without
 # carrying a panel seam across any of the open louvres.
 from lib.ornament import inscription
 h=Batch('Hearth • 156 | Porcelain collars '+str(int(s)),co,bv=.0054)
 a=Batch('Hearth • 157 | Epigraph and fasteners '+str(int(s)),co,bv=.0011)
 panels=[
  # X, Z, depth of shoulder, width, height, cover, louvres
  (2.153,4.082,1.446,.677,1.522,p.grey,13),
  (3.497,3.232,1.934,1.111,.554,p.fog,4),
  (3.479,3.914,1.445,1.12,.444,p.ivory,3),
  (3.559,4.488,1.694,1.382,.456,p.steel,0),
  (4.556,4.479,1.694,.445,.379,p.red,-1),
  (2.634,5.312,1.522,.886,.333,p.bone,0),
  (3.48,5.302,1.522,.611,.361,p.grey,0),
  (4.429,3.914,1.445,.446,.382,p.sienna,-1)]
 for i,(x,z,y,w,q,ma,n) in enumerate(panels):
  with h.xf((s*x,-y,z)),a.xf((s*x,-y,z)):
   h.rounded((0.,.004,0.),(w,.029,q),.047,p.dark,'XZ')
   h.rounded((0.,-.026,0.),(w-.032,.05,q-.031),.043,p.black,'XZ')
   h.rounded((0.,-.052,0.),(w-.043,.034,q-.047),.034,ma,'XZ')
   for j in [-1.,1.]:
    for k in [-1.,1.]:
     xx=j*(w*.5-.068)
     zz=k*(q*.5-.071)
     a.rod((xx,-.062,zz),(xx,-.076,zz),.021,p.graphite,11)
     a.rod((xx,-.073,zz),(xx,-.082,zz),.012,p.steel,7)
   if n>0:
    u=w-.199 if i==0 else w-.302
    v=q-.218 if i==0 else q-.167
    h.rounded((0.,-.077,.0),(u+.011,.031,v+.013),.029,p.black,'XZ')
    h.rounded((0.,-.094,.0),(u-.023,.016,v-.011),.013,p.dark,'XZ')
    for k in range(n):
     with h.xf((0.,-.122,v*((k+.511)/n-.5)),r=(.513,0.,0.)):
      h.block((0,0,0.),(u-.061,.081,.019),p.graphite)
      h.block((0.,-.036,.011),(u-.078,.014,.014),p.steel)
    if n==13:
     for k in (1,-1):h.block((k*.212,-.127,0),(.027,.114,1.249),p.grey)
    else:
     a.rounded((s*.471,-.069,.0),(.037,.012,.158),.013,p.sienna,'XZ')
   if n==0:
    h.rounded((0,-.068,0),(w-.238,.039,.144),.027,p.grey if i==5 else p.graphite,'XZ')
    h.rounded((0,-.085,0),(w-.267,.021,.083),.021,p.black,'XZ')
    h.rod((-.187*w,-.126,.019),(.187*w,-.126,.019),.025,p.steel,15)
    for k in [-1.,1.]:
     h.block((k*.166*w,-.108,.014),(.046,.085,.058),p.grey)
    if i==3:
     a.block((-.404,-.074,-.143),(.264,.018,.081),p.red)
     inscription(a,(-.404,-.083,-.143),.236,.059,.006,p.bone,32 if s>0 else 71,5)
   if n<0:
    a.block((0.,-.071,.052),(.188,.005,.017),p.ivory)
    inscription(a,(0.,-.072,-.028),.216,.069,.005,p.ivory,13+i,4)
 # Insulated routing on the exposed section inboard of the large cylinder.
 for j in range(2):
  x=s*(2.681+.081*j)
  pts=[(x,-1.463,3.918),(x,-1.519,3.828),(x,-1.511,3.01),
       (x+.108*s,-1.492,2.889),(x+.728*s,-1.482,2.793)]
  h.rope(pts,.024,p.black if j else p.grey,9)
 for z in (3.62,3.385,3.092):h.block((s*2.713,-1.501,z),(.196,.107,.044),p.steel)
 for g in (h,a):g.finish()


def beacon(co,p):
 # Closed up for the night, observed from the balcony across the wharf.
 # Retain the ridge silhouette in the distant, air-attenuated version.
 h=Batch('Hearth • Closed | Aerial',co)
 with h.xf((.021,4.785,8.452)):
  h.block((0.,0.,.004),(.718,.704,.15),p.sienna)
  h.cyl((0.,0.,.137),.228,.167,p.steel,14,top=.132)
  h.cyl((0.,0.,.444),.122,.485,p.black,12,top=.084)
  h.cyl((0.,0.,1.169),.082,1.121,p.graphite,12,top=.043)
  h.cyl((0.,0.,1.737),.055,.067,p.ruby,10)
 h.finish()

def chine(co,p,H,s):
 # Pressed access skins between the cockpit and the transverse door frame.
 # Use the slant of the windscreen as the upper cutoff. Rubber seals, metal
 # returns, inset fasteners and latch slots stay on the removable plates.
 from lib.ornament import inscription
 s=int(s)
 g=Batch('Hearth • 158 | Door cheeks '+str(s),co)
 a=Batch('Hearth • 159 | Countersunk and stop '+str(s),co,bv=.0016)
 def surf(y,z,h):
  q,k=H.hit(s,y,z,h)
  assert q and 1.247<abs(q.x)<1.76,(y,z,k,q)
  return q
 def seam(points,depth=.006,metal=None):
  v=[]
  for i,(y,z) in enumerate(points):
   y0,z0=points[i-1]
   for q in np.linspace(0.,1.,max(2,math.ceil(math.hypot(y-y0,z-z0)/.046)),endpoint=False):
    v.append(surf(y0+(y-y0)*q,z0+(z-z0)*q,depth*.62))
  g.rope(v,depth,metal or p.grey,8,loop=True)
 def head(y,z,extra=0.,r=.018):
  pt=surf(y,z,.008+extra)
  v=V((s*.01,0,0))
  g.rod(pt-v,pt,r,p.graphite,12)
  g.rod(pt,pt+.33*v,r*.82,p.steel,10)
  g.rod(pt+.33*v,pt+.41*v,r*.37,p.black,6,sm=False)
 def leaf(y,z,w,h,c,ma):
  # Machined lip with two bevels on each of the canted sides.
  def shape(delta,height):
   u=w*.5+delta;k=h*.5+delta
   poly=[(-u+c,-k),(u-c,-k),(u,-k+c),(u,k-c),(u-c,k),(-u+c,k),(-u,k-c),(-u,-k+c)]
   pts=[]
   for i,(r,t) in enumerate(poly):
    v,l=poly[i-1]
    for q in np.linspace(.0,1.,6 if i%2 else 1,endpoint=False):
     pts.append(surf(y+v+q*(r-v),z+l+q*(t-l),height))
   return pts
  rings=[shape(.011,-.009),shape(.011,.016),shape(.004,.021),shape(-.005,.02),shape(-.011,.029),shape(-.021,.034)]
  g.rows(rings,[p.graphite,p.grey,p.black,p.steel,ma],rev=s<0)
  mid=surf(y,z,.034)
  pts=rings[-1]
  g.add([mid]+pts,[(0,j+1,1+(j+1)%len(pts))[::s] for j in range(len(pts))],ma,True)
  for i in [-1.,1.]:
   for k in [-1.,1.]:head(y+i*(w*.5-.061),z+k*(h*.5-.063),.033,.0145)
 def tab(y,z,m):
  # A pull handle and inset release square.
  zero=surf(y,z,.035)
  with a.xf(zero,r=s*pi*.5):
   a.rounded((.0,-.001,.0),(.231,.041,.062),.016,p.grey,'XZ')
   a.rounded((.0,-.022,.0),(.177,.017,.039),.014,p.black,'XZ')
   a.rod((-.063,-.024,.009),(.063,-.024,.009),.014,m,16)
   for i in [-1.,1.]:a.block((.069*i,-.024,.009),(.018,.031,.042),m)
 # A single shadow line closes against the diagonal of the canopy.
 seam([(-9.159,4.374),(-9.159,4.59),(-8.435,5.298),(-7.818,5.298),(-7.78,5.248),
       (-7.78,4.401),(-7.867,4.314),(-9.099,4.314)],.008,p.graphite)
 for y,z in [(-9.076,4.422),(-8.781,4.883),(-8.398,5.235),(-7.847,5.235),(-7.86,4.403),(-8.452,4.383)]:
  head(y,z,r=.015)
 leaf(-7.311,4.944,.673,.756,.063,p.sienna)
 tab(-7.311,4.693,p.ochre)
 seam([(-9.07,4.234),(-8.987,4.269),(-7.637,4.269),(-7.589,4.208),(-7.589,4.16),
       (-7.943,3.878),(-8.98,3.878),(-9.07,3.976)],.007,p.grey)
 for y in [-8.992,-8.691,-8.392,-8.09,-7.762]:
  head(y,4.197,r=.013)
 for i in range(3):
  y=-8.38+.223*i
  H.grid(g,s,np.linspace(y,y+.167,7),np.linspace(4.013,4.145,6),p.red if i<2 else p.ochre,eps=.008)
 leaf(-8.667,3.516,.583,.527,.049,p.fog)
 tab(-8.667,3.648,p.steel)
 at=surf(-8.642,3.396,.038)
 with a.xf(at,r=s*pi*.5):
  a.block((-.07,-.006,.0),(.227,.021,.065),p.sienna)
  inscription(a,(-.07,-.017,.0),.189,.044,.005,p.ivory,37,6)
 for z in (3.743,3.376,3.008,2.639,2.273,1.907):
  head(-9.041,z,r=.0154)
 # Parallel applied markings with tiny gaps between the colours.
 for i in range(2):
  H.grid(g,s,np.linspace(-9.107,-8.073,16),np.linspace(2.162+i*.097,2.19+i*.097,2),p.red if not i else p.sienna,eps=.007)
 seam([(-8.91,1.701),(-8.44,1.701),(-8.416,1.726),(-8.416,1.996),(-8.453,2.033),
       (-8.939,2.033),(-8.947,1.734)],.006)
 for y in [-8.891,-8.469]:
  head(y,1.764,r=.016)
 g.finish();a.finish()
