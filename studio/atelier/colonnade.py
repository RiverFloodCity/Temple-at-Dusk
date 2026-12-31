"""The north stairs. A winter garden (indentations in the stone, ventilated
band and bronze fins) below the original setback. A separate coach house
under the lower return. Dimensions in metres. Neither changes the optics.

In Blender, on a Procession or NorthLight assembled before the addition
of the northern walk, pass the old and new .blend after --. Keep the linked
stages and local textures together. The small command line version at the
bottom also prepares alternative studies of the window openings.
"""
import sys, argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from lib.masonry import *

class Stock:
 def __init__(self):
  local={m.name.split('Causeway • ')[1]:m for m in db.materials
         if 'Causeway • ' in m.name and not m.library}
  self.chalk=local['fossil bed']
  self.brown=local['Syrian stone']
  self.porphyry=local['iron streak']
  self.putty=local['flecked marble']
  self.basalt=local['weathered base']
  self.bronze=local['brass runners']
  self.iron=local['clips']
  self.gilt=local['gilding']
  self.gap=local['drainage']
  self.amber=local['light amber']
  self.zenith=local['light blue']
  self.air=mat('Northern winter garden • wire glass','#29404b',.261,.456,
               glow='#88aec5',power=.303,Coat_Weight=.327,Coat_Roughness=.132)
  self.halo=mat('Northern winter garden • opaline glass','#71402c',.331,.427,
               glow='#ffb169',power=.565,Coat_Weight=.321,Coat_Roughness=.166)
  self.black=mat('Northern winter garden • sleeping panes','#172026',.323,.385,
               glow='#546d84',power=.103,Coat_Weight=.242,Coat_Roughness=.203)
  self.enamel=mat('Northern winter garden • blue-green frit','#2d5055',.316,.416,
                  Coat_Weight=.418,Coat_Roughness=.226)
  self.mute=mat('Northern winter garden • hearthlight','#87543a',.49,.157,
                glow='#ffb772',power=1.884)
def piers(s,g,d,b,x,lo,front,high,main,outer):
 """Block, broad toe; the polished centre rib catches the raking sun.
 The stone and the foil return down different slopes."""
 y=front+2.623
 with g.xf((x,y,lo)),d.xf((x,y,lo)),b.xf((x,y,lo)):
  short=outer and not main
  w=5.19 if main else 3.647 if short else 3.998
  h=high-lo
  g.taper(0,.357,-10.3,.14,w+1.634,8.443,w+.894,7.62,s.basalt)
  cornice(g,(0,0,0),w+.413,6.54,[(.0,.642,s.basalt),(.76,.619,s.iron),(.866,.622,s.bronze),
       (1.003,.636,s.basalt),(1.113,.364,s.brown),(2.062,.179,s.brown),(2.271,.316,s.iron),
       (2.421,.287,s.bronze),(2.551,.178,s.basalt)],.368,2)
  g.taper(0.,0.,2.41,h-1.6,w,6.267,w-.359,5.174,s.brown if main else s.putty,0,.471)
  g.taper(0.,-2.94,2.481,h-1.523,w*.669,.698,w*.633,.573,s.basalt,0,.837)
  if outer and main:
   g.taper(0.,-3.314,2.534,h-1.887,w*.533,.311,w*.506,.316,s.porphyry,0,.836)
  for j in range(-2,3):
   if (short and abs(j)==1):continue
   q=j*w*.118
   d.taper(q,-3.32,2.642,h-1.666,.18,.434,.134,.293,s.bronze if j else s.iron,0,.824)
   if not outer or j==0:b.taper(q,-3.538,2.743+(2-abs(j))*.339,h-2.041-abs(j)*.581,.105 if j else .114,.076,.081,.061,s.gilt,0,.878)
  if main:
   for i in (-1,1):
    u=w*.42*i
    d.taper(u,-3.154,2.613,h-1.718,.448,.467,.286,.311,s.chalk,-.124*i,.976)
    d.block((u,-3.456,3.268),(.527,.427,1.52),s.bronze)
    b.block((u,-3.692,3.465),(.236,.116,.557),s.mute)
  g.taper(0,.424,h-2.37,h-.798,w-.228,5.582,w+1.194,7.267,s.basalt,0,-.298)
  cornice(d,(0,0,h-.981),w+.873,6.507,[(.0,.087,s.bronze),(.197,.203,s.iron),(.34,.204,s.putty),
       (.858,.64,s.gilt),(.942,.646,s.basalt),(1.09,.657,s.basalt)],.248,3)
  for j in range(-3,4):
   u=j*(w+.332)/8.
   d.taper(u,-2.549,h-2.466,h-.863,.191,.492,.273,.428,s.bronze,.043*j,-.931)
def lintel(s,g,d,b,x,y,w,h,outer,which):
 # A second frieze on the freight landing steps the cornice down a level.
 with g.xf((x,y,h)),d.xf((x,y,h)),b.xf((x,y,h)):
  g.block((0,4.918,.136),(w-.028,9.537,.71),s.iron)
  g.block((0,4.212,.932),(w-.044,9.162,1.064),s.basalt)
  if outer:
   g.block((0,6.566,2.847),(w-.018,12.736,2.765),s.brown)
   g.block((0,6.114,4.483),(w-.018,13.84,.631),s.basalt)
   g.block((0,6.409,5.235),(w-.032,13.946,.863),s.putty)
   d.block((0.,-.871,4.519),(w-.031,.358,.176),s.bronze)
   g.block((0,9.554,6.067),(w-.054,17.857,1.14),s.basalt)
  else:
   g.block((0.,4.823,1.785),(w-.037,10.816,.686),s.chalk)
  d.block((.0,-.421,.31),(w-.054,.661,.215),s.bronze)
  d.block((.0,-.487,1.327),(w-.061,.643,.237),s.bronze)
  b.block((.0,-.811,1.316),(w-.132,.107,.076),s.gilt)
  for i in range(9):
   u=(i-4)*w/9.
   d.block((u,-.439,.803),(w/9.-.103,.271,.681),s.brown)
   if outer and which%3==2:
    d.block((u,.155,2.857),(w/9.-.191,.376,1.831),s.gap)
    d.block((u,.027,2.657),(w/9.-.419,.257,1.192),s.halo if i in (2,3,4,7) else s.air)
  if not outer and which in (0,3,5):
   d.block((0.,-.613,.836),(7.839,.187,.779),s.iron)
   inscription(b,(0.,-.775,.834),6.908,.547,.14,s.gilt,647+which,10)
  for i in (-1,1):d.block((i*w*.367,3.887,-.231),(.657,7.64,.581),s.iron)
def landing(s,g,d,b,x,y,w,z,which,outer,light):
 # A shallow gallery runs through the piers on the inside. The lower
 # storey sits out of the sun behind the paving and the great stringer.
 with g.xf((x,y,z)),d.xf((x,y,z)),b.xf((x,y,z)):
  g.block((.0,9.81,-10.1),(w-.01,16.118,18.96),s.basalt)
  g.block((.0,5.457,-.682),(w-.032,12.395,1.247),s.basalt)
  g.block((.0,5.338,-.094),(w-.026,12.857,.216),s.putty)
  d.block((.0,-.78,-.368),(w-.054,.347,.17),s.bronze)
  g.block((0.,1.482,-4.303),(w-.009,1.187,4.968),s.iron)
  for k in range(-3,4):
   u=k*1.352
   d.rounded((u,.832,-4.215),(1.192,.333,4.589),.317,s.gap,'XZ',3)
   matl=s.halo if (which+k)%7 in (3,4) else s.black
   if outer and light:matl=s.air
   d.rounded((u,.695,-4.321),(.95,.389,3.904),.214,matl,'XZ',3)
   for j in (-1,1):b.block((u,.466,-4.353+.948*j),(.951,.14,.127),s.iron)
  g.block((.0,.13,-7.449),(w-.073,5.091,.871),s.basalt)
  d.block((.0,-2.38,-7.303),(w-.181,.416,.161),s.bronze)
  for i in (-1.,1.):
   u=i*(w*.5-2.402)
   g.taper(u,.784,-17.32,-1.087,1.321,6.611,1.121,3.497,s.basalt,0.,-.183)
   d.block((u,-2.019,-10.823),(.537,.441,9.461),s.bronze)
  # Narrow upper ledge, split glazing at the landings and a handrail for scale.
  d.block((0.,.738,.177),(w-.103,.449,.359),s.iron)
  d.block((0.,.841,1.24),(w-.048,.233,.195),s.bronze)
  for j in range(-4,5):
   u=j*(w-.883)/10.
   d.block((u,.817,.647),(.174,.271,1.182),s.iron)
   if not outer and j in (-3,3):b.block((u,.711,1.267),(.227,.473,.354),s.mute)
  for i in range(-2,3):
   u=i*1.798
   d.block((u,1.11,.728),(1.749,.176,.641),s.enamel if i else s.bronze)
   if not i and light:b.block((u,.961,.693),(.949,.162,.162),s.zenith if outer else s.amber)

def suntrap(s,g,d,b,x,y,w,z,h,lit,outer,idle,flavour):
 """An open hall, a frosted winter garden or a still band of stone.
 Keep three distances between glazing, solar knife and front column."""
 with g.xf((x,y,z)),d.xf((x,y,z)),b.xf((x,y,z)):
  # At the original foundation ribs there is 10.97 m of clear depth.
  g.block((0.,10.917,h*.5),(w-.015,.539,h+.13),s.iron if idle else s.basalt)
  g.block((0.,10.441,h*.49),(w-2.45,.748,h*1.006),s.gap)
  # A narrow clerestory above a door into the upper gallery
  h0=4.87
  m=s.halo if lit else s.black
  d.rounded((0,9.873,h0*.485),(5.462,.733,h0+.21),.728,m,'XZ',4)
  nested(d,0,9.611,h0*.465,5.565,h0+.32,[(0.,0.,s.iron),(.12,.523,s.bronze),(.357,.667,s.iron),(.519,.311,s.iron)],radius=.742)
  for a in (-1,1):
   d.block((a*1.117,9.322,1.91),(2.138,.343,3.76),s.iron if idle else s.enamel)
   d.block((a*2.569,8.937,2.176),(.28,.381,1.584),s.mute if lit else s.gilt)
   for k in range(3):
    d.block((a*(2.994+.57*k),9.221,h0*.475),(.451,.36,h0*.92),s.bronze if k else m)
   b.block((a*.165,9.068,1.882),(.12,.167,2.9),s.bronze)
  d.block((0.,8.782,h0-.11),(9.119,3.021,.581),s.putty if lit else s.basalt)
  d.block((0.,7.413,h0-.217),(8.847,.631,.276),s.bronze)
  if lit:b.block((0.,7.656,h0-.421),(3.766,.477,.141),s.amber)
  if idle and not outer:
   d.taper(0,8.962,h0+.138,h-.632,8.85,2.32,9.139,1.714,s.brown,0.,.173)
   d.block((0.,7.932,(h+h0)*.5),(6.413,.627,h-h0-1.315),s.porphyry)
   nested(b,0,7.663,(h+h0)*.5,6.843,h-h0-1.637,
         [(0.,.16,s.iron),(.132,.38,s.bronze),(.233,.521,s.gilt),(.344,.16,s.iron)],radius=1.781)
   for a in range(-2,3):
    k=.62*abs(a)
    d.taper(a*1.038,7.546,h0+2.118+k,h-2.168-k,.281,.633,.75,.713,s.bronze)
   return
  bright=flavour=='sunroom'
  cool=flavour=='cloister'
  r=h-h0-.943
  ymid=(h+h0)*.5-.117
  # Each vertical light has a separate bottom return and a chamfered head.
  w0=8.712 if not outer else 8.433
  each=w0/5.
  d.block((0.,9.65,ymid),(w0+.931,1.17,r+.303),s.gap)
  nested(d,0,9.216,ymid,w0+1.102,r+.996,
     [(0,0,s.basalt),(.15,.73,s.bronze),(.399,1.026,s.gilt),(.626,.546,s.iron)],radius=1.916)
  for i in range(-2,3):
   h1=r-(.588 if abs(i)==2 else 0.)
   u=i*each
   if bright:
    matl=s.air if not lit else (s.mute if i in (-1,0,1) else s.halo)
   elif cool:
    matl=(s.black if not lit else s.halo) if i%2==0 else s.gap
   else:
    matl=(s.halo if lit and abs(i)<2 else s.air) if not idle else s.black
   d.rounded((u,8.922,ymid-.09),(each-.391,.526,h1),.518,matl,'XZ',4)
   if lit and i==0 and not outer:
    b.block((u,8.569,ymid-.042),(.18,.22,h1-.835),s.amber if not cool else s.mute)
   for j in (-1.,1.):
    d.block((u,8.501,ymid+r*.235*j),(each-.171,.47,.225),s.bronze)
    if bright:b.block((u,8.229,ymid+r*.24*j),(each-.178,.429,.127),s.gilt)
   if i!=2:
    u+=each*.5
    depth=.747 if bright else 2.08 if cool else 1.17
    d.taper(u,8.623-depth*.5,h0+.339,h-.647,.351,depth+.267,.447,depth+.711,s.bronze if not cool else s.iron,.0,-.26)
    b.block((u,8.204-depth,ymid-.24),(.143,.392,h1-.774),s.gilt if bright or abs(i)==1 else s.bronze)
   # Raked fins between the glazing and the outer order
   if cool or (not bright and outer):
    q=(i*each)*.846
    g.taper(q,4.331,h0+.69,h-1.19,.446,.969,.314,.779,s.basalt,0.,.624)
    d.taper(q,3.871,h0+1.688,h-1.282,.237,.293,.191,.218,s.bronze,0.,.673)
    d.beam((q,4.399,h-1.453),(q,6.346,h-.272),.39,.951,s.iron)
    d.beam((q,4.262,h0+.722),(q,7.591,h0+.193),.38,.621,s.iron)
  for a in (-1,1):
   u=4.17*a
   d.taper(u,7.344,h0+.296,h-.942,.561,.864,.431,.761,s.brown,0.,.531)
   d.block((u,6.579,h0+1.211),(.258,.891,1.323),s.bronze)
def galleries(co,style):
 assert style in ('sunroom','cloister','fin')
 s=Stock()
 g=Batch('Lower walk • piers, springers, vaults',co,bv=.048,seg=2)
 d=Batch('Lower walk • handrail, frit and casements',co,bv=.016)
 b=Batch('Lower walk • gilt fillets on the light side',co)
 for sign in (-1,1):
  for outer,x0,w,ct,y,z,h in ((False,52.172,13.176,7,4.782,-4.59,22.394),(True,144.404,14.968,9,6.537,-6.562,20.146)):
   for i in range(ct+1):
    x=sign*(x0+i*w)
    if not (outer and i==0):
     piers(s,g,d,b,x,z,y,h,i in (0,ct,2,5) if not outer else i%3==0,outer)
    if i==ct:continue
    u=x+sign*w/2.
    on=(i in (0,3,4,7,8)) if sign>0 else (i in (0,1,4,6,7))
    idle=i==2 or (outer and i%3==0)
    landing(s,g,d,b,u,y,w,z,i,outer,on)
    lintel(s,g,d,b,u,y,w,h,outer,i)
    suntrap(s,g,d,b,u,0.,w,z,h-z,on,outer,idle,style)
   if outer:
    g.block((sign*144.37,8.34,22.611),(5.634,10.84,4.174),s.brown)
    g.block((sign*144.37,8.34,24.724),(5.787,11.419,.76),s.bronze)
 # A stone shoulder with a recessed, split brass leaf. The return
 # stops at the edge of the original grey pier instead of entering it.
 for sign in (-1.,1.):
  x=sign*47.525
  with g.xf((x,0,0)),d.xf((x,0,0)),b.xf((x,0,0)):
   for i in range(7):
    g.block((.0,-1.447,2.134+4.27*i),(7.927,1.683,4.213),s.putty if i in (1,4,5) else s.brown)
   for v in (-1.,1.):
    g.taper(v*3.624,-1.959,.0,28.812,.682,2.153,.654,1.918,s.basalt)
    d.block((v*3.581,-3.076,14.353),(.205,.32,27.653),s.bronze)
   for z,w,h,m in [(1.006,8.118,2.049,s.basalt),(2.201,7.841,.491,s.iron),
                    (2.433,7.873,.171,s.gilt),(2.973,7.91,.935,s.putty),(3.567,7.88,.342,s.bronze),
                    (26.706,7.896,.318,s.bronze),(27.346,7.972,1.113,s.putty),
                    (28.001,7.691,.239,s.gilt),(28.658,7.974,1.052,s.basalt)]:
    g.block((0.,-2.351,z),(w,2.071,h),m)
   g.rounded((.0,-2.406,15.104),(5.619,.61,20.603),1.746,s.basalt,'XZ')
   nested(d,0,-2.561,15.104,5.749,20.772,[(0.,.0,s.bronze),(.162,.37,s.iron),
        (.304,.521,s.gilt),(.417,.527,s.iron),(.588,.312,s.bronze),(.726,.146,s.basalt)],radius=1.83)
   for j in range(-2,3):
    u=.719*j
    z0=6.834+.477*abs(j)
    z1=23.191-1.327*abs(j)
    d.extrude([(u,z0),(u+.233,z0+1.266),(u+.231,z1-2.331),(u,z1),(u-.191,z1-2.499),(u-.208,z0+1.437)],-3.024,.359,s.bronze)
    d.taper(u,-3.038,z0+1.761,z1-2.241,.138,.163,.086,.131,s.gilt)
   with b.xf((0.,-3.079,11.952),(pi/2,0,0)):
    b.cyl((0.,0.,.0),1.699,.172,s.iron)
    wheel(b,(0.,0.,.051),1.638,.193,s.bronze,s.gilt,12)

 for block in (g,d,b):
  print(block.n, len(block.v),len(block.f),'faces',flush=True)
  block.finish()
def instal(s,style='fin',staff=True):
 assert 'Below the north walk' not in s
 co=collection('24   /   Lower walk and upper landing')
 galleries(co,style)
 if staff:
  from atelier.posts import remount
  remount(co)
 s['Below the north walk']=style
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('source',type=Path)
 p.add_argument('dest',type=Path)
 p.add_argument('--style',default='fin',choices=('sunroom','cloister','fin'))
 p.add_argument('--stone-only',action='store_true')
 p.add_argument('--linked-copy',action='store_true')
 a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
 src,dst=a.source.resolve(),a.dest.resolve()
 assert src.is_file() and src.suffix==dst.suffix=='.blend'
 if dst.exists():raise FileExistsError(dst)
 b.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
 b.context.preferences.filepaths.save_version=0
 s=b.context.scene
 keep=(s.frame_start,s.frame_end,s.camera.name)
 instal(s,a.style,not a.stone_only)
 s.frame_set(s.frame_current)
 assert keep==(s.frame_start,s.frame_end,s.camera.name)
 dst.parent.mkdir(exist_ok=True,parents=True)
 b.ops.wm.save_as_mainfile(filepath=str(dst),compress=True,relative_remap=not a.linked_copy)
 print('Fit',src.name,'to',dst.name,'with',s['Below the north walk'])

