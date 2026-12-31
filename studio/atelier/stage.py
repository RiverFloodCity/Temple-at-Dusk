"""Wardrobe fittings and Blender Asset Browser editions. Run with Blender --factory-startup."""
import os,sys,time
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from atelier.register import *
from cast.motion import *
from lib.masonry import mat,world_fill,panel,pool
from film import setup,shelve
import argparse
HOME=ROOT/'delivery/Cast'
WORK=ROOT/'work/atelier'
CORE='portrait+root+plant+marshal+ease+iris+candle+vellum+cashmere+bristle+jaw+turn+nape+studious+gauntlet+oiled+sentinel+cadence+umbra+fade+downy+feather+sidepart'
PRESETS={17:'apricot+layover',18:'folio+repose',19:'repose',21:'repose+tuck+dart',10:'inlay+scholar',20:'apricot',13:'apricot'}
def prefix(j,tag,final=False):
 return (HOME/'Players'/title(j) if final else WORK/'edit'/('%02d%s'%(j,tag))).with_suffix('.blend')
def stand(a,j):
 # relaxed A in a well lit fitting room, a separate frame for a small gesture
 H=a.H
 ar=rest_arms(a)
 for s,S in SIDES:
  ar[S]['at']=H*V((s*.197,-.072+.028*s,.517+.008*s))
  ar[S]['fingers']=(s*.17,-.195,-1)
  ar[S]['curl']=(.19,.19,.24,.28,.32)
  ar[S]['pole']=(s*.52,.72,-1)
  if j==35:
   ar[S]['at']=H*V((s*(.188+.013*s),-.139+.018*s,.519+.018*s))
   ar[S]['fingers']=(s*-.21,-.418,-1)
   ar[S]['pole']=(s*.591,.536,-.513)
   ar[S]['thumb']=(-s*.18,-1.,.291)
   ar[S]['curl']=(.176,.116,.158,.191,.235)
  if j==35 and 'offering' in sc().get('Variant','').split('+'):
   if s>0:
    ar[S].update(at=H*V((.163,-.128,.486)),pole=(.385,.836,-.652),fingers=(.073,-.289,-.917),thumb=(-.292,-1,.128),curl=(.274,.113,.197,.246,.284),spread=.637,adduct=4.3)
   else:
    ar[S].update(at=H*V((-.089,-.1395,.658)),pole=(-.791,.419,-.651),fingers=(.966,-.036,-.171),thumb=(.273,-.143,.911),curl=(.193,.054,.087,.133,.188),spread=-.28,adduct=9.88,fan=(4.3,1.16,-1.74,-3.26))
  if j==26 and 'atEase' in sc().get('Variant','').split('+'):
   from atelier.sortie import ready
   ar[S]=ready(H,s)
  if j==11:
   ar[S]['at']=H*V((.214*s,-.146+.007*s,.542+.019*s))
   ar[S]['pole']=(s*.572,.497,-.611)
   ar[S]['fingers']=(-.276*s,-.418,-.741)
   ar[S]['thumb']=(-s*.237,-.94,.21)
   ar[S]['curl']=(.25,.189,.24,.27,.306)
  if j in (17,18,19,21):
   reach=.16 if j==17 else .189 if j==19 else .204
   ar[S].update(at=H*V((s*(reach+.003*s),-.115+.014*s,.522+.014*s)),pole=(.396*s,.666,-.686),fingers=(-.239*s,-.223,-.961),thumb=(-.253*s,-1.,.107),curl=(.266,.137,.198,.247,.312),spread=.65,adduct=5.7)
  if j==12:
   ar[S].update(at=H*V((s*(.186+.018*s),-.129+.003*s,.5+.017*s)),pole=(.469*s,.694,-.683),fingers=(-.173*s,-.211,-.966),thumb=(-.397*s,-1,.236),curl=(.362,.224,.316,.377,.417),spread=.21,adduct=13.6)
  if j==10:
   ar[S]['at']=H*V((s*(.182+.016*s),-.144+.006*s,.528+.014*s))
   ar[S]['fingers']=(s*-.264,-.526,-1)
   ar[S]['pole']=(s*.726,.42,-.57)
   ar[S]['thumb']=(-s*.26,-1.,.187)
   ar[S]['curl']=(.193,.143,.197,.222,.288)
 def shift(q,t,f):
  w=smooth((f-1)/70.)
  q['head']=(2.-6.8*w+.73*sin(5*t),-2.36*w,-14.5*w)
  q['chest']=(1.17*sin(t*4)+.66,-.76*w,-5.8*w)
  q['gaze']=(-1.76*w,-1.75*w)
  q['express']=facecue(f,[43],smile=.062+.18*w,brow=.161*w)
  if j in (17,18,19,21):
   q['arms']={S:dict(v) for S,v in ar.items()}
   q['head']={17:(3.4+2.63*w,3.34*w,17.4*w),18:(1.9+.67*w,-4.1*w,-15.3*w),19:(.74-2.37*w,-2.83*w,19.45*w),21:(1.76+1.66*w,-2.03*w,-11.61*w)}[j]
   look=1. if j in (17,19) else -1.
   q['gaze']=(look*3.47*step(f,24,51),-1.71*w)
   q['chest']=(.916*sin(t*4)+.661,.94*look*w,5.72*look*w)
   q['express']['smile']={17:.097,18:.188,19:.295,21:.17}[j]*w+.026
   for side,S in SIDES:
    h=step(f,21,75)
    arm=q['arms'][S]
    dy={17:-.056,18:-.036,19:-.058,21:-.022}[j] if side<0 else .009
    dz={17:.039,18:.036,19:.051,21:.014}[j] if side<0 else .0021
    arm['at']=ar[S]['at']+H*V((.0094*look,dy,dz))*h
    arm['curl']=tuple((1.+(.68 if side>0 else .24)*h)*u for u in ar[S]['curl'])
    if side<0:
     arm['fingers']=V(ar[S]['fingers']).lerp(V((.143,-.672,-.74)),h)
     arm['thumb']=V(ar[S]['thumb']).lerp(V((-.264,-.872,.421)),h)
  if j==12:
   # An opening right palm answers someone just out of frame.
   h=step(f,24.,76.)
   q['arms']={S:dict(v) for S,v in ar.items()}
   q['arms']['R'].update(at=H*V((-.168+.031*h,-.132-.097*h,.492+.176*h)),pole=(-.601,.633,-.924),fingers=(.17+.126*h,-.173-.668*h,-.91+1.244*h),thumb=(.297-.856*h,-.926+.771*h,.236+.457*h),fan=(4.8*h,1.3*h,-2.7*h,-5*h),curl=tuple(lerp(u,v,h) for u,v in zip(ar['R']['curl'],(.27,.082,.117,.165,.226))))
   q['arms']['L']['at']=ar['L']['at']+H*V((-.009*h,-.001*h,.003*h))
   q['head']=(1.-3.1*w+.734*sin(5*t),-2.83*w,-12.41*w)
   q['express']['smile']=.128+.497*w
  if j==25 and 'marshalDeck' in sc().get("Variant","").split("+"):
   from atelier.earpiece import signal
   signal(a,q,step(f,22,74))
 quiet(a,arms=ar,acting=shift,blinks=[43],ground=.007,relax=.591)
def player(j,lod):
 if j==23:
  from atelier.cobnut import figure
  return figure(lod)
 if j==1:
  from atelier.reed import figure
  return figure(lod)
 if j in (31,32,33,34):
  from atelier.machines import figure
  return figure(j,lod)
 n,suit=RUNWAY[j]
 if j==16:
  from cast.arrival import vigilance
  a=Actor(n,suit=suit,lod=lod,edition=j,prop='pike',grasp=True,parade=True)
  vigilance(a,1,False)
  return a
 a=Actor(n,suit=suit,lod=lod,edition=j)
 if j in (27,28,29,30):
  from atelier.legion import standby
  return standby(a)
 if j==20:
  from atelier.helmet import schoolcap
  schoolcap(a)
 stand(a,j)
 return a
def booth():
 # Floor and cyclorama at one physical exposure. No blur.
 co=collection('Stage   /   granite seamless')
 m=mat('Neutral • slate','#464956',.621)
 g=Batch('Infinity cove',co)
 outline=[(-19,0),(2,0)]+[(2+2*sin(u),2-2*cos(u)) for u in np.linspace(0.,pi*.5,37)[1:]]+[(4.,15)]
 g.rows([[(-24,y,z),(24,y,z)] for y,z in outline],m,wrap=False,sm=True)
 g.finish()
 world_fill('#9eafc6',.338)
 def soft(n,p,to,w,h,power,c,spread=134):
  return panel(co,n,p,to,w,h,power,c,spread)
 sc().view_settings.exposure=-.76
 soft('Softbox   /   porcelain',(-1.67,-2.38,2.862),(0,0,1.),1.89,2.05,167,'#ffe5cb',118)
 soft('Bounce   /   stage right',(2.05,-1.473,1.84),(.12,0,1.),1.98,2.1,71,'#d3e2fa')
 soft('Strip   /   crown',(.922,1.28,2.92),(0,0,1.08),.756,2.28,153,'#ffe2bf',116)
 soft('Strip   /   edge',(-1.33,1.27,1.47),(0.,0,1.06),.639,2.1,88,'#b2d8ff',110)
 pool(co,'Cyc   /   graduated light',(0,.48,3.23),(0,3.96,.6),412,'#a9cce8',68,.84,.577)
 pivot=obj('Seamless • turn',None,co)
 for o in tuple(co.objects):
  if o!=pivot:o.parent=pivot
 return co
def cameras(co,j,a):
 H=RISE[j];C=H*1.046 if j in (4,16,20) else H*1.03
 eye=a.j0('eye.L')
 target=V((0.,eye.y+.029,eye.z-.0131))
 meta={}
 def take(name,angle,el,cp,span,ratio,frame,lens=89,ortho=False):
  p=V(cp)
  d=V((sin(rad(angle))*cos(rad(el)),-cos(rad(angle))*cos(rad(el)),sin(rad(el))))
  o=cam('Still  /  '+name,p+d*(lens/36*span),p,lens,co,clip=(.008,120.))
  if ortho:o.data.type='ORTHO';o.data.ortho_scale=span
  o['angle']=rad(angle)
  o['aspect']=ratio;o['keyframe']=frame
  o['take']=name
  meta[name]=o
 if j==23:
  for name,ang in [('A',0),('B',55),('C',100),('D',155),('R',-95),('Z',180)]:
   take(name,ang,3.5 if ang else .15,(0.,-.019,.171),.406,.995,1,117,True)
  take('V',7,6.,(0.,-.028,.174),.431,1.013,73,84)
  for name,ang,fr in [('E',0,1),('F',42,1),('G',-106,1),('N',-11,43),('T',11,41),('W',13,46),('M',143,1)]:
   take(name,ang,4.,(0.,-.038,.287),.309,1.471,fr,93)
  take('P',-36,5.,(0.,-.045,.259),.351,1.335,73,93)
  take('Q',26,6.,(0.,-.031,.175),.418,1.015,1,109)
  take('J',31,-2.76,(.0,-.032,.043),.232,1.491,1,98)
  take('K',-29,6.,(-.095,-.118,.192),.128,1.317,73,108)
  take('U',4,-3.7,(.0,-.048,.28),.18,1.782,43,121)
  take('H',55,2.,(.119,-.054,.121),.144,.928,1)
  return meta
 if j in (27,28,29,30):
  for name,ang in [('A',0),('B',53),('C',97),('D',155),('Z',180),('R',-91)]:
   take(name,ang,2.7 if ang else .26,(0.,0.,.982),1.525,.708,1,125,True)
  take('V',38.5 if j==28 else -31.,3.6,(0.,-.02,1.016 if j==27 else .98),1.632 if j==27 else 1.596,.736,42 if j==28 else 73,90)
  take('P',-38.5 if j!=28 else 26.,6.,(0.,-.068,1.677 if j==27 else 1.625),.723 if j==27 else .648 if j==28 else .594,.86,63 if j==28 else 72,106)
  take('p',19.,2.,(.0,-.05,1.616),.639,.868,1,101)
  take('f',24.,6.,(.0,-.05,1.616),.638,.868,51,101)
  take('b',-48.,7.,(.0,-.062,1.467),.859,.919,15,101)
  take('x',142.,11.,(-.016,.054,.813),.81,1.278,62,106)
  for name,ang,fr in [('E',0,1),('F',39,1),('G',-92,1),('N',-21,43),('T',-41,1),('W',-116,73),('M',164,1)]:
   take(name,ang,3.63,(0.,-.041,1.754 if j==27 else 1.716),.531 if j==27 else .418,.925,fr,100)
  take('U',11.,-2.,(.0,-.122,1.677),.326,1.165,1,114)
  take('H',-11,11.,(.0,-.072,1.272),.847,1.153,1,112)
  take('J',26,6.,(.0,-.061,.524),.737,1.083,1,112)
  take('K',147,7.,(.0,-.0,1.246),.836,1.15,1,98)
  take('Q',-36,7.,(.0,.0,1.391),1.037,1.041,73,96)
  take('I',-69,9.,(-.23,-.17,1.147),.664,1.18,44,93)
  take('L',-24,6.,(-.012,-.051,1.252),1.113,.872,1,94)
  take('S',-111,3.,(-.126,-.028,.148),.454,1.394,1,101)
  take('X',-73,16.,(-.252,-.154,.886),.498,1.043,1,101)
  take('Y',36,13.,(.26,-.127,1.032),.597,1.147,67,109)
  take('O',128.,7.,(.084,-.24,.106),.247,1.478,26,109)
  take('o',92.,-1.,(.092,-.231,.11),.309,1.482,27,114)
  take('q',41.,24.,(.19,-.06,1.524),.221,1.216,74,114)
  return meta
 if j==33:
  for name,ang in [('A',0),('B',55),('C',100),('D',155),('Z',180),('R',-90)]:
   take(name,ang,2.1 if ang else .3,(0.,0.,.89),1.433,.731,1,112,True)
  take('V',19.,3.3,(0.,-.021,.898),1.438,.729,74,97)
  take('P',-39.,4.11,(.0,-.061,1.531),.489,.857,71,89)
  for name,ang,fr in [('E',0,1),('F',43,1),('G',-87.,1),('N',-23,43),('T',17,56),('W',-21,68),('M',153,1)]:
   take(name,ang,3.5,(.0,-.012,1.612),.321,.862,fr,98)
  take('U',-15.,-2.,(.0,-.099,1.618),.21,1.151,1,111)
  take('H',-21,11.,(.0,-.039,1.173),.692,.959,1,106)
  take('J',26,6.,(.0,-.061,.561),.671,.971,1,112)
  take('K',120,12.,(.051,-.0,1.225),.716,1.116,1,98)
  take('Q',-36,7.,(.0,.0,1.407),.873,1.041,73,96)
  take('I',-108,9.,(-.322,-.113,1.146),.689,1.18,44,93)
  take('L',-24,6.,(-.016,-.089,1.2),1.076,.972,44,94)
  take('S',-111,3.,(-.123,-.025,.104),.37,1.484,1,101)
  take('X',-61,24.,(-.282,-.388,1.061),.41,1.043,44,101)
  take('Y',36,13.,(.253,-.191,.946),.382,1.147,66,109)
  return meta
 if j in (31,32):
  for name,ang in [('A',0),('B',55),('C',100),('D',155),('Z',180),('R',-90)]:
   take(name,ang,3.6 if ang else .16,(0.,.0,.55),1.04,.852,1,112,True)
  take('V',32.1 if j==31 else -29.7,6.6,(.0,-.03,.537),1.178,.953,88 if 'oxblood' in sc().get('Variant','').split('+') else 73,91)
  take('P',-42.1 if j==31 else 42.,15.,(.0,-.051,.823),.836,1.21,73,93)
  for name,ang,fr in [('E',0,1),('F',42,1),('G',-106,1),('N',-11,43),('T',11,41),('W',13,46),('M',143,1)]:
   take(name,ang,8.,(.0,-.046,.908),.62,1.408,fr,93)
  take('H',-21,9.,(-.242,-.047,.159),.567,1.519,1,106)
  take('J',14,8.,(-.021,-.181,.54),.498,.907,1,112)
  take('K',12,27.,(-.012,-.151,.941),.322,1.382,1,98)
  take('L',86,22.,(.287,.0,.51),.568,.812,1,103)
  take('Q',90,1.,(.0,.0,.533),1.156,.945,73,104,True)
  take('X',-107,-12.,(.0,.0,.263),.94,1.637,73,93)
  return meta
 if j==35:
  for name,ang in [('A',0),('B',55),('C',100),('D',155),('L',-39),('R',-101),('Z',180)]:
   take(name,ang,3.5 if ang else 1.,(0.,.058,.85),1.499,.758,1,123,True)
  take('V',29,3.9,(.011,.064,.846),1.473,.744,73,89)
  for name,ang in [('E',-18),('F',34),('G',-71)]:
   take(name,ang,2.6,target,.399,.876,1,99)
  take('P',-41,4.81,target-V((0,0,.061)),.481,.88,71,94)
  take('Q',11,3.,(0,-.081,.677*H),.957,.931,1,109)
  return meta
 if j==1:
  for name,ang in [('A',0),('B',55),('C',100),('D',155),('L',-39),('R',-101),('Z',180)]:
   take(name,ang,2.9 if ang else 1.25,(0.,-.042,.335),.623,.781,1,124,True)
  take('V',15,5.68,(.004,-.076,.337),.675,.824,73,85)
  take('X',-7,6.,(.003,-.082,.341),.681,.852,73,98)
  take('W2',34,11.,(-.031,-.107,.354),.718,.873,73,109)
  take('R2',-43,12.,(.016,-.093,.357),.71,.87,73,91)
  for name,ang,frame in [('E',0,1),('F',39,1),('G',-93,1),('T',141,1),('N',-24,43),('W',13,47)]:
   take(name,ang,3.4,(0.,-.062,.571),.362,1.126,frame,101)
  take('P',-38,4.8,(0.,-.036,.528),.421,.975,1,97)
  take('Q',-8,6.,(0.,-.056,.381),.611,1.058,4,94)
  take('H',-57,3.,(-.194,-.166,.332),.225,1.162,1,116)
  take('J',18,-18.,(-.194,-.173,.332),.177,1.113,71,93)
  take('I',11,-2.,(.206,-.121,.248),.204,1.11,1,121)
  return meta
 if j==34:
  for name,ang in [('A',0),('B',55),('C',100),('D',155),('L',-39),('R',-101),('Z',180)]:
   take(name,ang,3 if ang else 0,(0.,0.,eye.z),.323,.886,1,103,True)
  take('V',29,19.,(0.,0.,eye.z+.031),.322,.903,73,86)
  for name,ang,tilt in [('P',-41,35.),('E',11,0.),('G',99,-5.),('F',126,9.),('Q',15.,77.)]:
   take(name,ang,tilt,(0.,0.,eye.z+.042),.266,.911,77,117)
  return meta
 for name,ang in [('A',0),('B',55),('C',100),('D',155),('L',-39),('R',-101),('Z',180)]:
  take(name,ang,3.5 if ang else 1.25,(0,0,C*.501),C*1.147*.648,.648,1,123,True)
 if j==16 and 'guardseam' in sc().get('Variant','').split('+'):
  # In the revised grip the emitter is higher. Leave a strip of sky
  # between it and the hood at the three-quarter position.
  take('V',-34.8,3.61,(.09,-.043,C*.498),C*1.129*.656,.656,73,87)
  take('Y',12.66,1.78,(.046,-.025,C*.498),C*1.129*.656,.656,73,87)
 else:take('V',-22.6 if j==12 else -28.5 if j in (17,19) else -32 if j==26 else -24 if j==25 else 29,4.19 if j in (25,26) else 1.9,(0,0,C*.498),C*1.129*.656,.656,73,87)
 take('E',-18,3.8,target,.379 if j==10 else .341,.838,1,98)
 take('F',34,1.6,target,.378 if j==10 else .359,.896,1,101)
 take('G',-71,.6,target,.367,.924,1,96)
 take('Q',11,3.,(0,-.081,.699*H),.877,.877,1,109)
 if j in (25,26):
  if j==25:take('P',-37.4,4.2,target-V((0,.0,.052)),.474,.921,18,94)
  else:take('P',-37,5.6,target-V((0,.0,.093)),.546,.899,73,91)
  take('J',-19,11.,(.0,-.031,.496*H),.763,1.183,1,99)
  take('K',126,16.,(.0,.0,.716*H),.943,1.27,73,83)
  take('T',-37,5.4,(.0,-.044,.697*H),.877,.987,73,114)
  take('U',-1.3,11.2,(.0,.0,.887*H),.599,.93,21,120)
  if j==25:
   take('Y',-47.,4.,(-.144,-.173,1.319),.81,1.127,47,91)
   take('O',-23.,5.,(-.12,-.237,1.489),.846,1.166,73,98)
  take('W',171,18.3,(.0,.164,.557*H),.488,1.21,73,93)
  return meta
 if j in (17,18,19,21):
  take('P',-31.2 if j!=21 else -18.,4.1,target-V((.0,-.059,.055)),.521,.879,68,102)
  take('K',22.,4.2,(.0,-.071,H*.743),.79,.826,73,94)
  take('M',155,13.,(.0,.031,H*.81),.796,.904,62,99)
  take('J',-21.,8.,(.021,-.131,H*.521),.743,1.152,38,107)
  take('T',-1.,-.6,target-V((0.,0.,.012)),.493,.947,9,109)
  take('U',43.,24.,target+Z*.038,.459,1.063,73,99)
  return meta
 if j==12:
  take('P',-38.,5.93,target-V((.0,-.038,.069)),.537,.854,64,103)
  take('U',.4,8.,target+V((.0,.077,.006)),.41,.953,1,101)
  take('N',-8.,2.3,target+V((.0,.053,.025)),.386,.884,43,98)
  take('M',147,15.,(.0,.029,1.5),.529,1.103,74,97)
  take('K',-41.,3.,(.0,-.044,1.16),.791,.86,65,99)
  take('J',-19.,6.4,(-.036,-.081,.862),.597,1.213,72,110)
  take('H',35.,11.,(.184,.014,.883),.596,.971,33,83)
  take('S',-137.,4.,(.0,.023,.644),.809,1.057,1,116)
  take('W',29.,6.,(.0,-.018,.456),.591,1.12,1,105)
  take('I',87.,9.,(.233,-.131,.863),.543,.948,1,98)
  return meta
 if j==7:
  take('H',-61.,-15.,(-.339,-.213,.965),.239,.902,1,101)
  take('I',77.,-8.,(.356,-.117,.935),.244,.902,1,101)
  take('J',-123.,8.,(-.339,-.223,.958),.246,.902,1,96)
  for name,ang,f in [('M',.1,43),('N',29,42),('T',76,1),('X',-163.,1)]:
   take(name,ang,4.1,target,.441,.914,f,101)
 if j==6:
  take('H',-49.,-4.7,(-.378,-.176,.89),.342,.929,1,95)
  take('J',-133.,9.,(-.378,-.176,.89),.342,.929,1,96)
  take('I',59.,2.3,(.378,-.139,.893),.392,.921,1,92)
  take('P',-41,3.6,target-V((0,0,.039)),.513,.906,71,99)
  return meta
 if j==9:
  for name,ang,f in [('E',-.6,1),('F',37.,1),('G',-82.,1),('T',112.,1),('N',18.,43),('P',-28.,71)]:
   take(name,ang,3.,target+V((0.,.026,.042)),.484 if name=='P' else .397,.814,f,108)
  take('K',41.,1.,(.0,.0,.911),1.266,1.0,1,98)
  return meta
 if j==5:
  target=target+V((0.,.031,.076))
  take('P',-41,3.2,target,.484,.822,71,102)
  for name,ang in [('E',-.6),('F',34),('G',-81)]:
   take(name,ang,2.6,target,.444,.812,1,101)
 else:take('P',-41,4.81,target-V((0,0,.061)),.481,.88,71,94)
 return meta
def check(co):
 s=sc();s.frame_set(1)
 dep=b.context.evaluated_depsgraph_get()
 limits=[]
 for m in co.all_objects:
  if m.type!='MESH' or m.hide_render:continue
  o=m.evaluated_get(dep)
  v=np.empty((len(o.data.vertices),3),'f')
  o.data.vertices.foreach_get('co',v.ravel())
  v=v@np.asarray(o.matrix_world.to_3x3(),'f').T+np.asarray(o.matrix_world.translation,'f')
  assert np.isfinite(v).all()
  if len(v):
   upper=v.max(axis=0);lower=v.min(axis=0)
   limits.append((o.name,lower,upper))
 mi=min(limits,key=lambda k:k[1][2]);ma=max(limits,key=lambda k:k[2][2])
 print('LEVEL from',mi[0],mi[1].round(5),'to',ma[0],ma[2].round(5),flush=True)
def init(j,args):
 b.ops.wm.read_factory_settings(use_empty=True)
 b.context.preferences.filepaths.save_version=0
 s=sc();s.name='TOWER LIGHT  /  '+label(j);setup(s)
 s['Variant']='+'.join(k for k in (CORE,PRESETS.get(j),args.flags) if k)
 s.render.use_motion_blur=False
 s.frame_end=96
 s['Wardrobe number']=j
 s.render.fps=24
 a=player(j,args.lod)
 if args.final:
  a.co.asset_mark();a.co.asset_data.author='Tower Light • fan study'
  a.co.asset_data.description=TITLES[j-1]+'  /  +Z up, -Y front. Metres. Source and adaptation notes in Cast.'
  for tag in ('Temple','Cast',TITLES[j-1]):a.co.asset_data.tags.new(tag)
 co=booth();cams=cameras(co,j,a)
 db.objects['Seamless • turn'].rotation_euler.z=cams['V']['angle']
 s.camera=cams['V'];s.render.resolution_x=1180;s.render.resolution_y=1800
 s.render.filepath='//../../Frames/'+title(j)+'_'
 check(a.co)
 s.frame_set(s.camera['keyframe'])
 path=prefix(j,args.tag,args.final)
 if args.final:
  for im in db.images:
   if im.filepath and im.source=='FILE' and not im.packed_file:
    if os.path.isfile(b.path.abspath(im.filepath)):im.pack()
 shelve(s,path)
 return cams
def render_views(j,args,cams):
 s=sc();s.cycles.samples=args.samples;s.cycles.use_adaptive_sampling=args.samples>15
 s.cycles.device='CPU';s.cycles.denoising_use_gpu=False
 s.cycles.max_bounces=5;s.cycles.volume_bounces=0
 s.render.image_settings.color_depth='16' if args.final else '8'
 for k in args.views:
  o=cams[k]
  db.objects['Seamless • turn'].rotation_euler.z=o['angle']
  s.camera=o;s.frame_set(int(o['keyframe']))
  s.render.resolution_x=round(args.height*o['aspect'])
  s.render.resolution_y=args.height
  out=HOME/'Plates'/('%02d_%s.png'%(j,k)) if args.final else WORK/'looks'/('%02d%s_%s.png'%(j,args.tag,k))
  s.render.filepath=str(out);b.ops.render.render(write_still=True)
  print('PROOF',out.name,flush=True)
def run():
 ap=argparse.ArgumentParser()
 ap.add_argument('indices');ap.add_argument('tag');ap.add_argument('views',nargs='?',default='ACDF')
 ap.add_argument('height',type=int,nargs='?',default=672)
 ap.add_argument('samples',type=int,nargs='?',default=11)
 ap.add_argument('--flags',default='');ap.add_argument('--lod',type=int,default=0)
 ap.add_argument('--final',action='store_true');ap.add_argument('--load',action='store_true')
 ap.add_argument('--review',type=Path,help='Build a final-size player and plates under work before committing them to Cast')
 args=ap.parse_args(sys.argv[sys.argv.index('--')+1:])
 if args.review:
  global HOME
  HOME=args.review.resolve()
  if not HOME.is_relative_to(ROOT/'work'):raise ValueError('Review directory must be in work')
  args.final=True
  for folder in ('Players','Plates'):(HOME/folder).mkdir(parents=True,exist_ok=True)
 for j in map(int,args.indices.split(',')):
  if args.load:
   b.ops.wm.open_mainfile(filepath=str(prefix(j,args.tag,args.final)),load_ui=False,use_scripts=False)
   cams={o['take']:o for o in sc().objects if o.get('take')}
  else:cams=init(j,args)
  if args.views!='-':render_views(j,args,cams)
 sys.stdout.flush();os._exit(0)
if __name__=='__main__':run()
