"""Aft thermal cover, pressure equalisation grille, folded wing hinges.
All active clearances lie on the other side of the ship. The servicing
areas are keyed to the aft lips of the supplied Nu casting.
"""
from lib.finish import *

def pressure(co,p,H,run,hardware):
 a=Batch('Hearth • 170 | Ram cover and relief shutters',co,bv=.0057)
 b=Batch('Hearth • 171 | Bearing caps',co,bv=.0034)
 g=Batch('Hearth • 172 | Latches and pins',co,bv=.001)
 embossed='capstan' in sc().get('Variant','').split('+')
 strip=Batch('Hearth • 173 | Access and cautions',co,bv=.0007)
 cold=emit('Hearth • standby photocells','55accb',.637)
 def screw(d,x,y,h,r):
  d.cyl((x,y,h),r,.009,p.black,12)
  d.cyl((x,y,h+.005),r*.722,.006,p.alloy,7)
  d.cyl((x,y,h+.008),r*.326,.003,p.graphite,6)
 def seam(path,r,mat,relief):
  for u,v in zip(path,path[1:]):run(2,u,v,mat,r,relief,('ivory','steel','grey','black'))
 def grille(x,y,z,width,height,n=7,o=None):
  # Sawtooth vent. Four real surfaces show from the oblique angle.
  h=height/n
  with a.xf((x,y,z),(-pi/2,0,0)),b.xf((x,y,z),(-pi/2,0,0)),g.xf((x,y,z),(-pi/2,0,0)):
   a.rounded((0,0,-.024),(width+.135,height+.137,.069),.034,p.graphite)
   a.rounded((0,0,.006),(width+.122,height+.127,.024),.027,p.grey if o is None else o)
   a.rounded((0,0,.021),(width+.019,height+.021,.025),.024,p.dark)
   for j in range(n):
    k=(j-(n-1)*.5)*h
    b.block((0.,k,.051),(width,h*.39,.057),p.graphite,(.315,0,0))
    b.block((0.,k-.012,.075),(width-.039,h*.174,.019),p.steel if j else p.grey)
   for s in (-1,1):
    for t in (-1,1):
     screw(g,s*(width*.5+.041),t*(height*.5+.021),.018,.011)
    b.block((s*width*.5,0.,.05),(.024,height+.045,.054),p.graphite)
 for i in (-1,1):
  # The four auxiliary ports on the stern. A narrow ring of cool
  # light survives beneath each cap. Keep the core dark when parked.
  u=-.8265 if i<0 else .8175
  for z in (4.2205,6.139):
   with b.xf((u,9.019,z),(-pi/2,0,0)),g.xf((u,9.019,z),(-pi/2,0,0)):
    b.band((0.,0.,.003),.224,.293,.029,p.graphite,54)
    b.band((0.,0.,.013),.238,.29,.019,p.grey,54)
    b.band((0.,0.,.031),.049,.079,.005,cold,36)
    b.cyl((0.,0.,.032),.043,.01,p.black,24)
    for j in range(6):
     t=tau*(j+.5)/6.
     screw(g,.266*cos(t),.266*sin(t),.024,.013)
  # Radial wedges on the pivot housing. Running joints end at solid
  # bulkheads. Keep the broad flat panels free of surface noise.
  if 'drydock' in sc().get('Variant','').split('+'):
   # Avoid open seams ending in the middle of the service face.
   paths=[
    [(1.354,6.271),(1.336,6.51),(1.063,6.623),(.883,6.623)],
    [(1.223,4.078),(1.223,4.463),(1.372,4.643),(1.372,5.804),(1.163,6.034),(1.163,6.271),(1.354,6.271)],
    [(.578,4.433),(.487,4.532),(.487,5.766),(.639,5.95)],
    [(1.37,4.787),(1.837,4.787),(2.148,4.52),(2.148,3.628),(1.908,3.432),(.506,3.432),(.506,4.039),(.621,4.093)],
    [(1.37,5.742),(1.845,5.742),(2.144,5.534),(2.147,4.52)],
    [(.926,3.3),(1.864,3.3),(1.864,2.31),(.948,2.31),(.806,2.418),(.806,3.186),(.926,3.3)],
    [(1.864,3.3),(2.441,3.3),(2.641,3.175),(3.291,3.175),(3.291,2.411),(3.126,2.31),(1.864,2.31)],
    [(.806,2.31),(1.985,2.31),(1.985,1.659),(1.779,1.443),(.795,1.443)],
   ]
   for j,path in enumerate(paths):
    seam([(i*x,y) for x,y in path],.008 if j<5 else .0095,p.graphite,.004)
   # Quarter-turn fasteners at the four outer corners of each access strip.
   for x,z in [(.993,5.741),(.993,4.731),(1.57,4.815),(1.57,5.637),
               (.897,3.116),(.902,2.526),(1.777,3.155),(1.783,2.455),(2.544,3.131),(2.576,2.465)]:
    q,_=H.hit(2,i*x,z,.0)
    if q:
     with g.xf(q,(-pi/2,0,0)):screw(g,.0,.0,.002,.0175)
   for z in (4.955,5.483):
    b.rounded((i*.924,9.005,z),(.143,.041,.287),.026,p.fog,'XZ')
    b.rounded((i*.927,9.023,z),(.079,.026,.199),.017,p.graphite,'XZ')
    for t in (-.065,.065):g.block((i*.922,9.034,z+t),(.048,.012,.032),p.steel)
  else:
   for z in (4.84,5.587,6.681):
    seam([(i*.984,z),(i*1.932,z),(i*2.172,z-.183),(i*3.102,z-.183)],.0076,p.graphite,.0028)
   seam([(i*.457,6.85),(i*.46,6.032),(i*.614,5.856),(i*.614,4.541),
         (i*.472,4.339),(i*.47,3.577)],.0113,p.graphite,.005)
   seam([(i*1.24,4.08),(i*1.24,4.518),(i*1.414,4.712),(i*1.414,6.724)],.0085,p.grey,.0023)
   seam([(i*2.317,6.155),(i*2.317,4.865),(i*1.928,4.556),(i*1.933,3.502)],.0102,p.black,.0045)
   for z in (3.746,3.508,3.286,2.225,1.32):seam([(i*1.071,z),(i*3.357,z)],.008,p.graphite,.003)
   for tx in [.897,1.863,2.377,3.672]:
    seam([(i*tx,3.491),(i*tx,2.33),(i*(tx-.153),2.197),(i*(tx-.153),1.29)],.011,p.graphite,.0056)
  hardware(2,(i*1.866,3.24),(i*1.866,2.3),6)
  for x in [1.145,2.77]:
   at=i*(x+.111)
   a.rounded((at,8.93,2.931),(.426,.049,.23),.039,p.grey,'XZ')
   b.rounded((at,8.961,2.931),(.342,.042,.14),.029,p.graphite,'XZ')
   for k in (-.101,.101):
    g.block((at+k,8.984,2.931),(.058,.019,.086),p.steel)
   g.block((at,8.996,2.931),(.211,.02,.021),p.alloy)
  for z in (6.393,5.074,3.148):
   q,_=H.hit(2,i*1.57,z,.029)
   if not q:continue
   with b.xf(q,(-pi/2,0,0)),g.xf(q,(-pi/2,0,0)):
    b.rounded((0.,0.,-.011),(.229,.167,.047),.02,p.fog)
    b.rounded((0.,0.,.012),(.111,.108,.019),.015,p.graphite)
    b.block((0.,0.,.024),(.055,.098,.039),p.grey)
    for t in (-1,1):screw(g,.083*t,-.034,.013,.0125)
  # Small sets of wear strips lie outside the hot section. Keep the
  # folding wing's rear spar free except for the access plate and pin.
  x=5.666 if i>0 else -5.774
  for z in (2.811,3.612):
   q,ty=H.hit(2,x,z)
   if not q:continue
   with a.xf(q,(-pi/2,0.,0.)),b.xf(q,(-pi/2,0.,0.)),g.xf(q,(-pi/2,0.,0.)):
    a.band((0.,0.,.001),.151,.218,.041,p.graphite,36)
    a.cyl((0.,0.,.025),.182,.037,p.grey,40)
    b.cyl((0.,0.,.041),.119,.039,p.steel,12)
    b.band((0.,0.,.064),.043,.091,.012,p.black,22)
    for k in range(6):
     t=tau*k/6
     screw(g,.195*cos(t),.195*sin(t),.019,.012)
  seam([(i*5.239,4.367),(i*5.239,2.771),(i*5.031,2.565),(i*5.031,2.065)],.014,p.graphite,.005)
  seam([(i*6.012,4.292),(i*6.012,2.35)],.013,p.graphite,.005)
  for z in (3.37,4.11,2.511):seam([(i*4.89,z),(i*6.571,z)],.01,p.sienna,.002)
  # End bearing on each long pin.
  with b.xf((8.354*i,8.906,3.834),(-pi/2,0.,0.)),g.xf((8.354*i,8.906,3.834),(-pi/2,0.,0.)):
   b.band((0.,0.,-.024),.181,.319,.178,p.graphite,32)
   b.band((0.,0.,.069),.248,.32,.023,p.steel,32)
   b.band((0.,0.,.058),.16,.231,.04,p.black,32)
   b.band((0.,0.,.062),.066,.145,.036,p.alloy,24)
   b.cyl((0.,0.,.04),.083,.089,p.black,12)
   for j in range(8):
    t=tau*j/8.
    screw(g,.284*cos(t),.284*sin(t),.079,.021)
  for z in (3.597,3.032,2.671):seam([(i*6.424,z),(i*8.351,z)],.008,p.graphite,.006)
  # Break the uninterrupted top surface one rib at a time.
  for x in (2.126,3.419,4.888,6.115):
   if 'rivetcaps' in sc().get('Variant','').split('+'):
    # Cast panel at the wing root has a radial split under the clips.
    run(3,(i*x,4.57),(i*x,9.203),p.graphite,.0079,.0016,('ivory','steel'))
   elif embossed:run(3,(i*x,3.304),(i*x,9.045),p.graphite,.0081,.0017,('ivory','steel'))
   else:run(3,(i*x,3.304),(i*x,8.761),p.steel,.012,.007,('ivory','steel'))
  for ty in [4.573,5.679,8.052]:
   if embossed:run(3,(.96*i,ty),(6.94*i,ty),p.graphite,.0079,.0011,('ivory','steel'))
   else:run(3,(1.12*i,ty),(6.713*i,ty),p.graphite,.009,.006,('ivory','steel'))
  if embossed:
   # Service rail narrow enough to let the crown tessellation show
   # through. Thin rows of rivets stop short of the bronze hot surface.
   for tx in (5.051,5.962):
    for y in (6.114,6.366,6.646,6.991,7.288,7.57,7.872,8.205,8.484,8.683):
     hit,ma=H.hit(3,i*tx,y,-.003)
     if hit and ma in ('ivory','steel') and hit.z<5.826:
      with g.xf(hit):screw(g,0.,0.,.002,.021)
   for tx in (5.291,5.736):
    H.grid(strip,3,i*np.linspace(tx,tx+.099,8),np.linspace(8.211,8.784,28),p.sienna,.088,.0027)
  # A pair of clamshells, with a short fastener housing between them.
  grille(i*1.335,9.011,3.814,.544,.198,4,p.fog)
  grille(i*1.394,8.951,2.563,.664,.211,3,p.grey)
  grille(i*5.661,8.88,3.204,.427,.179,3,p.grey)
 # The centre is a second pressure layer. An outer cross-brace makes a
 # diagonal reflection in the cold, counter-lit seats of the four ports.
 a.rounded((0.,8.942,5.091),(.951,.079,1.971),.143,p.black,'XZ')
 a.rounded((0.,8.989,5.091),(.891,.042,1.872),.124,p.fog,'XZ')
 a.rounded((0.,9.008,5.264),(.716,.021,1.368),.091,p.ivory,'XZ')
 b.rounded((-.015,9.033,5.274),(.517,.034,.726),.073,p.grey,'XZ')
 b.rounded((-.015,9.057,5.274),(.476,.022,.684),.061,p.graphite,'XZ')
 for i in (-1.,1.):
  a.beam((.313*i,9.026,4.734),(-.326*i,9.026,5.728),.046,.033,p.steel)
  for k in (-1.,1.):b.rod((.334*i,9.,5.26+.482*k),(.334*i,9.072,5.26+.482*k),.044,p.steel,12)
 for z in (5.114,5.278,5.441):
  b.block((-.015,9.078,z),(.336,.021,.068),p.dark)
  strip.block((-.084,9.094,z),(.132,.008,.026),p.ochre if z>5.33 else p.steel)
  strip.block((.116,9.094,z),(.039,.009,.023),p.ruby if z>5.26 else cold)
 grille(0.,9.037,4.374,.492,.223,3,p.grey)
 grille(0.,9.027,6.464,.612,.361,5,p.grey)
 # A positive latch and heat sink aft of the belly. The bottom edge is
 # kept inside the original night clearance.
 grille(0.,8.95,2.712,1.187,.574,7,p.fog)
 for i in range(-3,4):
  a.rounded((i*.269,8.941,1.84),(.187,.106,.612),.054,p.grey,'XZ')
  a.rounded((i*.269,8.999,1.87),(.131,.031,.468),.033,p.graphite,'XZ')
  for j in range(6):b.block((i*.269,9.021,1.72+.059*j),(.099,.026,.026),p.steel)
 if 'ashfall' in sc().get('Variant','').split('+'):
  # Old oxide enamel across the raised crown and the lower service
  # beam. Keep a clean break at the two removable casing edges.
  for start,end,z0,z1,ma in [(-1.026,1.026,7.736,7.936,p.red),
       (-1.026,1.026,7.675,7.709,p.sienna),(-.496,.488,7.386,7.421,p.grey),
       (-.941,-.745,7.283,7.628,p.red),(.745,.941,7.283,7.628,p.red)]:
   H.grid(strip,2,np.linspace(start,end,2+int((end-start)*16)),np.linspace(z0,z1,9),ma,.107,.0051)
  for sign in (-1.,1.):
   for k in range(3):
    u=sign*((2.073+k*.194) if embossed else (2.217+k*.267))
    H.grid(strip,2,np.linspace(u,u+(.115 if embossed else .159)*sign,7),np.linspace(2.571,2.926,13),
           p.sienna if k<2 or sign<0 else p.ochre,.112,.009)
   for x,z1,z2 in [(1.122,3.627,3.691),(1.223,3.541,3.566),(1.112,6.785,6.948),(1.104,6.699,6.737)]:
    H.grid(strip,2,sign*np.linspace(x,1.789 if embossed else 1.943,19),np.linspace(z1,z2,5),
           p.sienna if z1>4 else p.ochre,.108,.007)
  for k in range(5):
   H.grid(strip,2,np.linspace(-.433+.187*k,-.297+.187*k,6),np.linspace(7.491,7.628,7),
          p.red if k!=1 else p.ochre,.112,.009)
 for d in (a,b,g,strip):d.finish()

