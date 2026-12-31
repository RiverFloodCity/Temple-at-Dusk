"""Five-metre power tender for the apron. The twin bottles have a bleed
valve and a hard return line under a crash bar. Four short stops below the
repulsor bed put the parked crew cab on the deck, without a wheeled axle.
All dimensions are local, forward is X.
"""
from lib.finish import *

def tender(co,air,x,y,z,yaw,station):
 def coated(label,paint,metal=.397,r=.423):
  name='Slip • '+label
  if db.materials.get(name):return db.materials[name]
  m,a=startmat(name,paint)
  p=a.node('TexCoord').outputs['Object']
  cloth=a.noise(p,6.24,3,.558,.272)
  dust=a.noise(p,31.355,4,.612,.237)
  wash=a.noise(p,1.24,5,.709,.4)
  scuff=a.map(a.add(a.mul(wash,.523),a.mul(cloth,.275),a.mul(dust,.202)),.649,.71,.0,.782)
  q=a.tint(paint,a.madd(wash,.51,.648))
  q=a.mix(q,'786859',scuff)
  a.result(a.bsdf(q,a.add(a.madd(dust,.262,r-.152),a.mul(.191,scuff)),metal,a.bump(dust,.00087,.552),Coat_Weight=.17,Coat_Roughness=.311))
  return air.apply(m)
 soot=coated('flex joint','191c23',.21,.587)
 graphite=coated('composite','32343a',.37,.426)
 tin=coated('hammered stock','77736d',.631,.34)
 silver=coated('edge stock','a9a59a',.79,.247)
 ox=coated('pressure bottle','803328',.264,.409)
 cream=coated('refractory lining','d0c4a8',.233,.463)
 sepia=coated('copper line','906747',.727,.377)
 cream2=coated('neutral flange','827d70',.372,.487)
 yellow=coated('safety paint','c78935',.277,.396)
 body=[yellow,cream,ox,cream2,cream][station]
 h=air.apply(mat('Slip • solar film','152634',.14,.793,Coat_Weight=.697,Coat_Roughness=.114))
 headlamp=air.apply(emit('Slip • landing','bbddeb',2.337))
 signal=air.apply(emit('Slip • amber','ffc984',3.541))
 tail=air.apply(emit('Slip • ruby','ff4524',2.883))
 a=Batch('Slip 03 • tender cabin',co,bv=.017)
 d=Batch('Slip 04 • cold pump and feeds',co,bv=.006)
 k=Batch('Slip 05 • pressure test plates',co,bv=.0015)
 def cap(x,y,z,r=.029):
  k.cyl((x,y,z),r,.017,graphite,16)
  k.cyl((x,y,z+.01),r*.761,.018,silver,7)
  k.cyl((x,y,z+.018),r*.29,.004,soot,6)
 def tray(z0,q,m):
  a.rounded((0,0,z0),q,min(q[1]*.297,.463),m,n=9)
 with a.xf((x,y,z),yaw),d.xf((x,y,z),yaw),k.xf((x,y,z),yaw):
  tray(.337,(4.541,2.13,.351),soot)
  tray(.529,(5.172,2.565,.112),tin)
  tray(.619,(5.228,2.57,.139),graphite)
  tray(.847,(5.273,2.586,.347),body)
  tray(.995,(5.199,2.541,.086),tin)
  tray(1.041,(5.124,2.479,.091),soot)
  for i in (-1,1):
   for j in (-1,1):
    x0,y0=1.766*i,.872*j
    a.cyl((x0,y0,.263),.385,.394,graphite,28)
    d.band((x0,y0,.196),.326,.399,.071,tin,28)
    d.band((x0,y0,.32),.343,.401,.025,sepia,28)
    d.cyl((x0,y0,.089),.236,.176,soot,24)
    d.band((x0,y0,.118),.234,.311,.088,cream2,24)
   a.rounded((.416,i*1.067,1.167),(3.734,.302,.307),.121,body)
   d.rounded((.416,i*1.067,1.332),(3.703,.292,.062),.087,cream2)
   for j in range(6):
    d.block((-.158+j*.204,i*1.222,1.188),(.112,.024,.192),graphite,(.0,.236,0.))
   d.block((.145,i*1.303,.841),(2.38,.043,.235),graphite)
   for j in range(11):
    d.block((-.864+j*.197,i*1.337,.841),(.077,.044,.169),cream2,(0.,.38,0.))
   # Loading cradle and the outside of the bottle. Each dome is
   # constructed as machined sections around a vertical valve stem.
   cx,cy=-1.748,i*.599
   a.cyl((cx,cy,1.176),.531,.188,tin,38)
   d.band((cx,cy,1.273),.405,.539,.117,graphite,42)
   d.lathe((cx,cy,1.216),[(.449,0),(.478,.092),(.478,.466),(.462,.563),(.406,.643),(.299,.707),(.176,.735),(.142,.745),(.135,.77)],ox if i>0 or station else cream2,40)
   for level in (1.405,1.691):
    d.band((cx,cy,level),.461,.491,.067,tin,39)
    d.band((cx,cy,level+.006),.465,.495,.018,cream,39)
   d.cyl((cx,cy,1.994),.177,.104,graphite,36)
   d.band((cx,cy,2.031),.094,.159,.055,silver,32)
   k.cyl((cx,cy,2.045),.076,.093,sepia,10)
   k.band((cx,cy,2.092),.105,.135,.023,yellow,28)
   for j in range(3):
    t=tau*j/3
    k.rod((cx,cy,2.095),(cx+.114*cos(t),cy+.114*sin(t),2.096),.011,tin,8)
   d.rod((cx,cy,1.964),(cx+.317,cy,1.964),.061,tin,14)
   d.rope([(cx+.304,cy,1.964),(cx+.441,cy,1.964),(cx+.573,cy,1.882),(cx+.659,cy,1.585),(-.852,cy,1.471),(-.572,cy,1.47)],.046,graphite,10)
   d.rod((cx,cy,1.964),(cx+.302,cy,1.964),.046,graphite,10)
   for j in range(4):
    k.rod((cx+.131+j*.042,cy,1.964),(cx+.159+j*.042,cy,1.964),.068,sepia,14)
   d.rod((cx-.549,cy-.261,1.277),(cx-.549,cy+.261,1.277),.054,cream2,18)
   a.rounded((-1.731,1.179*i,1.292),(1.455,.144,.348),.063,body)
   d.rope([(-2.356,i*1.148,1.316),(-2.302,i*1.148,1.633),(-2.222,i*1.148,1.687),(-1.287,i*1.148,1.684),(-1.118,i*1.148,1.604),(-1.057,i*1.148,1.308)],.039,tin,12)
   for j in range(5):d.block((-2.213+j*.142,1.256*i,1.297),(.064,.007,.239),cream,(0.,.313,0.))
   # Tail bumpers, shielded lamps and tow eyes
   d.rounded((-2.527,i*.72,.973),(.267,.651,.469),.085,body,'YZ')
   d.rounded((-2.671,i*.72,1.073),(.078,.533,.147),.043,soot,'YZ')
   d.rounded((-2.713,i*.72,1.071),(.037,.422,.08),.027,tail,'YZ')
   for j in range(4):k.block((-2.733,i*.72+.142*j-.209,1.069),(.024,.021,.112),graphite)
   d.rod((-2.481,i*.376,.794),(-2.793,i*.376,.793),.086,tin,16)
   k.band((-2.864,i*.376,.791),.061,.118,.083,cream2,20)
   for j in range(5):
    cap(-2.36+.273*j,.013+i*1.175,1.465,.022)
   # Dipped nose. A continuous dark windscreen with two seam bars.
   d.rounded((2.638,i*.69,.86),(.086,.517,.179),.051,soot,'YZ')
   d.rounded((2.684,i*.69,.86),(.036,.421,.115),.046,headlamp,'YZ')
  a.rounded((-.561,.0,1.252),(1.232,1.741,.361),.141,cream2)
  a.rounded((-.565,.0,1.44),(.892,1.653,.137),.096,graphite)
  for j in range(9):
   d.block((-.902+j*.087,.0,1.511),(.039,1.47,.081),tin,(.0,.236,0.))
  # Shrink each cabin tier around the driver until the last two tiers
  # turn the sunshade towards the nose.
  def loft(profile,m):
   a.rows([[(u+cx,v,h0) for u,v in rounded(w,b,.28,n=7)] for h0,cx,w,b in profile],m,cap=True)
  loft([(1.056,1.202,2.61,1.928),(1.336,1.163,2.572,1.923),(1.484,1.109,2.31,1.828),(1.568,1.079,2.12,1.829)],[body,body,tin])
  loft([(1.513,1.094,2.188,1.816),(1.601,1.076,2.145,1.808),(2.17,.872,1.443,1.565),(2.192,.862,1.43,1.558)],[graphite,h,soot])
  a.rounded((.928,.0,2.199),(1.739,1.769,.116),.277,graphite,n=7)
  a.rounded((.844,.0,2.277),(1.476,1.596,.102),.237,body,n=7)
  for i in (-1.,1.):
   for u,v in ((.063,.194),(.548,.556),(1.876,1.184)):
    d.beam((u,i*.898,1.551),(v,i*.787,2.177),.071,.09,cream2)
   d.rod((.383,i*.593,2.323),(1.34,i*.593,2.323),.037,silver,16)
   d.rod((.373,i*.518,2.17),(.376,i*.538,2.391),.041,tin,12)
   k.cyl((.374,i*.538,2.415),.073,.081,signal,17)
   d.rod((.374,i*.539,2.467),(.396,i*.549,2.791+station*.049),.014,soot,9)
   a.rounded((-2.431,i*.297,1.314),(.115,.534,.474),.052,cream2,'YZ')
   d.rounded((-2.493,i*.29,1.416),(.036,.411,.087),.021,graphite,'YZ')
   for j in range(4):k.block((-2.514,i*.29+.082*j-.124,1.416),(.011,.041,.049),cream if j!=1 else signal)
   d.rod((-.259,i*.568,1.457),(.09,i*.531,1.71),.033,cream,13)
   # Uprights just behind the seat tie to the emergency shutoff rail.
   d.rod((-.156,i*.68,1.417),(-.139,i*.638,1.963),.044,tin,13)
   k.band((-.14,i*.638,1.946),.034,.061,.05,ox,20)
  d.rod((-.139,-.638,1.963),(-.139,.638,1.963),.044,graphite,13)
  k.rod((-.139,-.23,1.963),(-.139,.23,1.963),.049,yellow,13)
  for j in range(4):
   d.block((.639+j*.205,.0,2.33),(.103,.714,.028),cream2)
  d.rod((-2.646,0.,.604),(-2.325,0.,.608),.123,tin,16)
  d.beam((-2.503,0.,.539),(-2.878,0.,.541),.164,.16,graphite)
  k.cyl((-2.845,0.,.641),.078,.193,sepia,16)
 for q in (a,d,k):q.finish()

