"""The six oblong exhausts of the Nu at rest.
The source port and starboard banks were fitted separately. Keep the
castings and nose-to-nozzle length. Move the six blue end plates inboard
to give the segmented exhaust liner real depth along +Y.
"""
from lib.finish import *

def pilot(dim=False):
 # Cool residual potential behind the closed drive louvres, with the
 # centre a little more iodised. No beams or flying exhaust on the pier.
 name='Hearth • residual charge'
 if db.materials.get(name):return db.materials[name]
 mat,g=startmat(name,'5ca8ce',sample=False)
 pt=g.node('TexCoord').outputs['Object']
 x,y,z=g.xyz(pt)
 t=g.noise(g.vec('MULTIPLY',pt,(1.97,2.386,.495)),6.295,3,.681,.304)
 field=g.mix('2056a1','91f9fa',g.map(t,.206,.839,.04,.934))
 rough=g.noise(pt,67.,4,.598,.117)
 glow=g.madd(t,1.73,g.madd(rough,.24,.177))
 g.result(g.em(field,g.mul(glow,.535) if dim else glow))
 return mat

def mouths(co,p,s):
 hot='smolder' in sc().get('Variant','').split('+')
 rolled='husk' in sc().get('Variant','').split('+')
 charge=pilot(rolled) if hot else p.glow
 # Frame axes across housing, down the face, along thrust. Both sets
 # measured in the user-supplied mesh. Millimetre variation is intentional.
 a,b=.904894,.425638
 turn=M(((a,-s*b,0.),(0.,0.,1.),(-s*b,-a,0.))).to_quaternion()
 port=[(-4.4764,4.2367),(-3.9282,4.4946),(-3.3675,4.7582)]
 star=[(3.104,4.7328),(3.6522,4.475),(4.2128,4.2113)]
 end=9.45 if s<0 else 9.42193
 shell=Batch('Hearth • 161 | Thermal liner '+str(int(s)),co,bv=.00165)
 ears=Batch('Hearth • 162 | Segmented ceramic '+str(int(s)),co,bv=.0021)
 trims=Batch('Hearth • 163 | Control stems '+str(int(s)),co,bv=.00065)
 for idx,(x,z) in enumerate(port if s<0 else star):
  with shell.xf((x,end,z),turn),ears.xf((x,end,z),turn),trims.xf((x,end,z),turn):
   # Nested ceramic, a graphite shadow line and the turned-back lip.
   # Last facets show the inner wall at a glancing angle.
   profile=[(.509,2.442,-.226,p.dark),(.512,2.443,-.046,p.black),
            (.541,2.496,-.034,p.graphite),(.562,2.508,-.011,p.steel),
            (.554,2.498,-.004,p.steel),(.489,2.431,-.004,p.graphite),
            (.471,2.389,-.013,p.black),(.458,2.363,-.045,p.grey),
            (.442,2.347,-.056,p.steel),(.411,2.307,-.067,p.graphite),
            (.405,2.301,-.103,p.sienna),(.378,2.271,-.112,p.dark),
            (.356,2.238,-.196,p.graphite),(.277,2.17,-.224,p.black),
            (.272,2.16,-.27,p.dark),(.461,2.36,-.27,p.dark)]
   paths=[[(i,j,t) for i,j in rounded(w,h,w*.421,9)] for w,h,t,m in profile]
   shell.rows(paths,[m for w,h,t,m in profile],loop=True)
   if rolled:
    # Pressed end of the red casting, covering the joint with the inner
    # cone. The grey bevel picks up a line of sunlight on the axial model.
    # In transverse section the stock is taller than a circular channel.
    lip=[(.601,2.723,-.085,p.sienna),(.603,2.733,-.022,p.red),
         (.602,2.73,.004,p.red),(.59,2.715,.012,p.grey),
         (.574,2.695,.015,p.sienna),(.562,2.663,.015,p.red),
         (.547,2.546,.014,p.red),(.532,2.512,.009,p.steel),
         (.522,2.488,.006,p.graphite),(.524,2.479,-.018,p.black),
         (.57,2.6,-.054,p.black)]
    segments=[[(i-.0027,j,t) for i,j in rounded(w,h,w*.44,14)] for w,h,t,m in lip]
    shell.rows(segments,[m for w,h,t,m in lip],loop=True)
    for end_sign in (-1,1):
     for k in (-1,1):
      trims.cyl((k*.125-.003,end_sign*1.268,.015),.0147,.007,p.sienna,19)
      trims.cyl((k*.125-.003,end_sign*1.268,.019),.01,.005,p.steel,6)
      trims.cyl((k*.125-.003,end_sign*1.268,.022),.0041,.002,p.black,6)
     for j in range(idx+1):
      t=(j-idx/2.)*.031
      trims.block((t,end_sign*1.299,.016),(.019,.032,.0029),p.ochre)
   # Recessed veil behind the guide vanes. The drive has been shut down.
   shell.rounded((0.,0.,-.253),(.342,2.235,.025),.133,p.dark,n=9)
   shell.rounded((0.,0.,-.225),(.299 if hot else .235,2.087,.026),.107,charge,n=9)
   for row in range(23):
    with ears.xf((0.,(row-11)*.086,-.183),r=(.163,0.,0.)):
     ears.block((0.,.011,-.006),(.352,.034 if hot else .042,.073),p.graphite if row%6 else p.steel)
     ears.block((0.,-.009,.025),(.351,.006,.012),p.steel if hot and row%6 else p.alloy)
     if not row%4:ears.block((0.,-.022,-.014),(.231,.013,.027),p.sienna)
   for side in (-1.,1.):
    # Articulated, staggered split shoes on the hot side of each duct.
    for j in range(11):
     y=(j-5)*.184
     with ears.xf((side*.236,y,-.039)),trims.xf((side*.236,y,-.039)):
      ears.block((0.,0.,.008),(.055,.178,.033),p.black)
      ears.block((side*.007,0.,.018),(.067,.162,.028),p.steel if j%4 else p.grey)
      ears.block((side*.005,.013,.035),(.021,.086,.005),p.graphite)
      trims.cyl((side*.015,-.061,.035),.0074,.006,p.alloy,7)
      if j in (1,9):
       ears.block((-side*.007,.041,.036),(.018,.021,.004),p.brass)
    for j in range(2):
     y=side*(1.103+.049*j)
     ears.rounded((.0,y,-.081),(.263-.04*j,.024,.045),.008,p.grey)
    trims.rod((.165*side,-.962,-.105),(.165*side,.962,-.105),.012,p.steel,12)
    trims.rod((.193*side,-.968,-.091),(.193*side,.968,-.091),.007,p.brass,10)
    if hot:
     # Four clips on the rollover corners, a thin copper-facing return.
     for up in (-1,1):
      for i in range(3):
       t=.336+i*.344
       with trims.xf((side*(.021+.245*cos(t)),up*(.97+.263*sin(t)),-.022),r=side*up*t):
        trims.cyl((0.,0.,.018 if not rolled else .041),.013,.006,p.black,18)
        trims.cyl((0.,0.,.022 if not rolled else .045),.0076,.005,p.steel,6)
        if i==1:
         trims.block((-.008,.037,.02),(.039,.011,.043 if rolled else .011),p.brass)
         trims.block((-.009,-.037,.02),(.041,.011,.043 if rolled else .011),p.grey)
   # A pair of split straps on the outside of the heat shield.
   for y in (-1.172,1.172):
    ears.rounded((.0,y,-.024),(.176,.052,.039),.015,p.steel,n=4)
    for u in (-.066,.066):
     trims.cyl((u,y,-.004),.0094,.005,p.graphite,7)
     trims.cyl((u,y,-.002),.0043,.003,p.alloy,7)
    ears.rounded((.0,y,-.004),(.07,.016,.003),.003,p.brass if idx==1 else p.dark,n=3)
 # Auxiliary round jets in the centre pressure plate.
 cx=-.8265 if s<0 else .8175
 for z in (4.2205,6.139):
  with ears.xf((cx,9.019,z),(-pi/2,0,0)),trims.xf((cx,9.019,z),(-pi/2,0,0)):
   ears.band((0.,0.,.047),.182,.233,.063,p.steel,48)
   ears.band((0.,0.,.034),.158,.186,.053,p.graphite,48)
   ears.cyl((0.,0.,.014),.144,.011,p.black,48)
   ears.band((0.,0.,.032),.084,.111,.028,p.alloy,42)
   ears.cyl((0.,0.,.023),.073,.013,p.dark,32)
   for j in range(9):
    with trims.xf(r=tau*j/9):
     trims.cyl((.207,.0,.08),.008,.008,p.black,7)
     trims.block((.13,.0,.02),(.045,.018,.018),p.grey)
 for g in (shell,ears,trims):g.finish()

