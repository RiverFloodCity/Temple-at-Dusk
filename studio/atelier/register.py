"""Costume registry. Source index follows the supplied directory numbering.
Role keys live with the choreography and do not identify skin, clothes or species.
"""
from dataclasses import replace
from cast.ensemble import CAST
from lib.craft import *
TITLES="""Yoda|Obi-Wan Kenobi|Anakin Skywalker|Ahsoka Tano|Ki-Adi-Mundi|Plo Koon|Kit Fisto|Luminara Unduli|Shaak Ti|Jocasta Nu|Mace Windu|Aayla Secura|Cal Kestis|Obi-Wan • Commander|Anakin • Commander|Temple Guard|Padawan|Knight|Consular|Youngling|Pilgrim|Barriss Offee|Grogu|Cin Drallig|Deck Engineer|Republic Officer|Rex|Cody|501st|Line Trooper|R2-D2|R4-P17|C-3PO|Marksman-H|Padmé Amidala""".split('|')
PITCH=[.66,1.82,1.88,1.68,1.98,1.88,1.96,1.76,1.87,1.69,1.92,1.7,1.45,1.82,1.88,1.83,1.61,1.808,1.707,1.314,1.862,1.66,.34,1.74,1.72,1.846,1.83,1.83,1.83,1.83,1.09,1.09,1.77,.234,1.65]
RISE=dict(enumerate(PITCH,1))
def label(idx):return '%02d   /   '%idx+TITLES[idx-1]
def title(idx):return '%02d_'%idx+TITLES[idx-1].replace(' • ','-').replace(' ','_')
# keyed by number, so the art can be revised in both editions independently
RUNWAY={
 9:('Suvi','ochre'),7:('Ilu','rest'),6:('Thenn','sable'),5:('Salme','rest'),11:('Ysol','rest'),24:('Cin','rest'),
 2:('Oren','rest'),14:('Oren','field'),3:('Eran','rest'),15:('Eran','knight'),4:('Issa','page'),
 8:('Sora','tutor'),22:('Issa','page'),13:('Milo','pupil2'),
 10:('Maela','archive'),16:('Bari','vigil'),18:('Nalo','rest'),19:('Una','rest'),20:('Kei','pupil'),35:('Vela','envoy')
}
for j,slot,base,costume in [(17,'Neris','Issa','pupil2'),(21,'Torr','Nalo','rest'),(12,'Rill','Vela','scout'),(25,'Anet','Issa','hangar'),(26,'Corren','Salme','navy')]:
 CAST[slot]=replace(CAST[base],name=slot)
 RUNWAY[j]=(slot,costume)
CAST['Cin']=replace(CAST['Nalo'],name='Cin')
for j,slot in enumerate(('Lark','Hawk','Azure','Ivory'),27):
 CAST[slot]=replace(CAST['Nalo'],name=slot)
 RUNWAY[j]=(slot,'Composite II')
def resolve(name,requested=None):
 if requested is not None:return int(requested)
 v=sc().get('Variant','').split('+')
 for i in v:
  if i.startswith('cast.') and len(i.split('.'))==3:
   _,role,idx=i.split('.')
   if name==role:return int(idx)
 return 0
def record(p,num):
 if not num:return p
 q=replace(p,H=RISE[num])
 if num==17:
  return replace(q,age=-.375,mix=(.183,.585,.232),derm='young_african_female',dye='#2b1510',iris='#624029',hair='ponytail01',brow=7,bulk=.939,cloth='pupil2',crest='',
   changes='head-scale-horiz-incr:.145 head-oval:.376 chin-height-incr:-.138 chin-width-decr:.184 cheek-volume-incr:.327 nose-scale-vert-incr:-.115 nose-point-up:.133 eyebrows-trans-up:.083 mouth-lowerlip-volume-incr:.194 mouth-upperlip-volume-incr:.186 mouth-angles-up:.214')
 if num==19:
  return replace(q,age=.137,mix=(.215,.19,.595),derm='young_asian_female',dye='#311c16',iris='#4e361e',hair='bob02',brow=2,bulk=.972,cloth='rest',crest='',
   changes='head-oval:.433 head-invertedtriangular:.174 chin-width-decr:.183 chin-prominent-incr:.177 cheek-bones-incr:.284 cheek-inner-decr:.164 nose-width1-incr:-.079 nose-hump-incr:.149 eyebrows-angle-up:.107 mouth-scale-horiz-incr:.128 mouth-upperlip-volume-incr:.193 mouth-angles-up:.148')
 if num==21:
  return replace(q,age=.341,mix=(.671,.137,.192),derm='middleage_caucasian_male',dye='#2a1812',iris='#365150',hair='short02',brow=11,bulk=.982,cloth='rest',crest='',
   changes='head-invertedtriangular:.442 head-rectangular:.263 chin-height-incr:.19 chin-prominent-incr:.238 cheek-inner-decr:.331 cheek-bones-incr:.427 nose-hump-incr:.236 nose-scale-depth-incr:.255 nose-point-down:.237 mouth-lowerlip-volume-incr:.118 eyebrows-angle-up:-.076 mouth-angles-up:.119 eyebrows-trans-up:.074')
 if num==12:
  return replace(q,sex='female',age=.106,mix=(.527,.145,.328),derm='young_caucasian_female2',dye='#171525',iris='#513522',hair='',brow=3,bulk=.957,cloth='iris',crest='',
   changes='head-invertedtriangular:.478 head-oval:.322 head-scale-horiz-incr:.081 chin-width-decr:.241 chin-height-incr:-.127 chin-prominent-incr:.085 nose-point-up:.167 nose-curve-concave:.191 nose-scale-horiz-decr:.281 cheek-bones-incr:.214 cheek-volume-incr:.161 eyebrows-angle-up:.371 eyebrows-trans-up:.192 mouth-scale-horiz-incr:.143 mouth-upperlip-volume-incr:.212 mouth-lowerlip-volume-incr:.279 mouth-angles-up:.083')
 if num==25:
  return replace(q,age=.143,mix=(.167,.463,.37),derm='young_african_female',dye='#1d1314',iris='#653e27',hair='short01',brow=6,bulk=1.014,cloth='page',crest='',
   changes='head-oval:.362 head-square:.183 nose-scale-horiz-decr:-.179 nose-point-up:.123 nose-width1-incr:.214 nose-flaring-incr:.073 cheek-bones-incr:.32 cheek-volume-incr:.241 mouth-scale-horiz-incr:.154 mouth-upperlip-volume-incr:.198 mouth-lowerlip-volume-incr:.168 mouth-angles-up:.063 eyebrows-trans-up:.223 eyebrows-angle-up:.116 chin-height-incr:-.173')
 if num==26:
  return replace(q,age=.718,mix=(.63,.136,.234),derm='middleage_caucasian_male',dye='#322925',iris='#413931',hair='short03',brow=11,bulk=1.054,cloth='field',crest='',
   changes='head-rectangular:.542 head-square:.151 head-scale-horiz-incr:-.187 chin-width-incr:.268 chin-height-incr:.175 chin-prominent-incr:.258 nose-scale-depth-incr:.392 nose-hump-incr:.338 nose-point-down:.165 nose-curve-convex:.147 cheek-bones-incr:.418 cheek-inner-decr:.258 mouth-scale-horiz-incr:.175 mouth-angles-up:-.221 eyebrows-angle-up:-.221 eyebrows-trans-up:-.143 mouth-laugh-lines-in:.211')
 if num in (2,14):
  return replace(q,age=.313,mix=(.903,.035,.062),derm='middleage_caucasian_male',dye='#412315',iris='#384b50',brow=9,bulk=1.052,
   changes='head-rectangular:.374 head-square:.241 nose-hump-incr:.171 nose-curve-convex:.283 nose-scale-horiz-decr:.149 nose-scale-depth-incr:.223 nose-scale-vert-incr:.082 cheek-bones-incr:.413 cheek-inner-decr:.26 chin-prominent-incr:.233 chin-width-incr:.248 mouth-laugh-lines-in:.231 mouth-angles-up:.149 eyebrows-angle-up:.12')
 if num in (3,15):
  return replace(q,age=.009,mix=(.826,.107,.067),derm='young_caucasian_male2',dye='#482918',iris='#435262',brow=9,bulk=1.055,
   changes='head-rectangular:.392 head-square:.194 chin-width-incr:.348 chin-height-incr:.124 chin-cleft-incr:.271 nose-curve-concave:.208 nose-point-up:.167 nose-scale-horiz-decr:.338 nose-scale-depth-incr:.139 cheek-bones-incr:.496 cheek-inner-decr:.309 eyebrows-angle-up:.375 mouth-lowerlip-volume-incr:.046 mouth-scale-horiz-incr:.244')
 if num==9:
  return replace(q,sex='female',age=.329,mix=(.381,.267,.352),derm='middleage_caucasian_female',hair='',dye='#37242a',iris='#25171a',brow=7,bulk=.958,cloth='ochre',crest='',
   changes='head-oval:.322 head-invertedtriangular:.262 chin-height-incr:.217 chin-width-decr:.25 cheek-bones-incr:.244 cheek-inner-decr:.34 nose-scale-depth-decr:.211 nose-scale-horiz-decr:.324 nose-point-up:.111 eyebrows-angle-up:.237 eyebrows-trans-up:.283 mouth-scale-horiz-incr:.19 mouth-upperlip-volume-incr:.311 mouth-lowerlip-volume-incr:.21 mouth-angles-up:.074')
 if num==7:
  return replace(q,sex='male',age=.428,mix=(.241,.423,.336),derm='middleage_asian_male',hair='',dye='#69763a',iris='#1e1713',brow=7,bulk=1.081,cloth='rest',crest='',
   changes='head-oval:.276 nose-scale-depth-decr:.219 nose-flaring-incr:.14 cheek-bones-incr:.411 chin-width-incr:.141 chin-prominent-incr:.113 mouth-scale-horiz-incr:.147 mouth-lowerlip-volume-incr:.176')
 if num==11:
  return replace(q,sex='male',age=.531,mix=(.097,.867,.036),derm='middleage_african_male',hair='',dye='#2b1a1a',iris='#36241e',brow=11,bulk=1.054,cloth='rest',
   changes='head-rectangular:.163 head-scale-horiz-incr:.176 head-oval:.183 nose-base-up:.143 nose-flaring-incr:.186 nose-width1-incr:.287 nose-scale-depth-incr:.092 cheek-bones-incr:.33 cheek-inner-decr:.218 chin-height-incr:.142 chin-width-incr:.287 chin-prominent-incr:.267 mouth-scale-horiz-incr:.119 mouth-angles-up:-.142 mouth-upperlip-volume-incr:.075 eyebrows-angle-up:.23 eyebrows-trans-up:-.157')
 if num==5:
  return replace(q,age=.836,mix=(.711,.038,.251),derm='old_caucasian_male',hair='',dye='#cab898',iris='#947148',brow=5,bulk=.991,cloth='rest',
   changes='head-rectangular:.314 head-scale-horiz-incr:.319 head-invertedtriangular:.25 nose-curve-convex:.387 nose-scale-depth-incr:.196 nose-point-down:.276 cheek-bones-incr:.481 cheek-inner-decr:.383 chin-height-incr:.421 chin-width-decr:.256 chin-prominent-incr:.233 mouth-angles-up:-.324 mouth-upperlip-volume-incr:-.129 eyebrows-angle-up:.454 eyebrows-trans-up:-.172')
 if num==24:
  return replace(q,sex='male',age=.765,mix=(.876,.055,.069),derm='middleage_caucasian_male',hair='',dye='#562e17',iris='#4d3827',brow=4,bulk=1.019,cloth='rest',
   changes='head-rectangular:.411 head-scale-horiz-incr:.031 nose-curve-convex:.253 nose-hump-incr:.279 cheek-bones-incr:.34 cheek-inner-decr:.378 chin-height-incr:.41 chin-width-incr:.237 chin-prominent-incr:.166 mouth-angles-up:-.143 eyebrows-angle-up:.301 eyebrows-trans-up:-.117')
 if num==4:
  return replace(q,age=-.293,mix=(.347,.335,.318),derm='young_asian_female',hair='',dye='#291313',iris='#295979',brow=3,bulk=.923,
   changes='head-invertedtriangular:.358 head-scale-horiz-incr:.218 head-oval:.151 nose-point-up:.274 nose-scale-horiz-decr:.153 nose-curve-concave:.233 cheek-bones-incr:.292 cheek-inner-decr:.183 chin-triangle:.481 chin-width-decr:.433 mouth-upperlip-volume-incr:.232 mouth-lowerlip-volume-incr:.267 mouth-scale-horiz-decr:.17 mouth-angles-up:.134')
 if num==8:
  return replace(q,age=.466,mix=(.38,.244,.376),derm='middleage_asian_female',dye='#201617',iris='#244556',hair='',brow=7,bulk=.939,
  changes='head-oval:.281 head-invertedtriangular:.198 chin-height-incr:.271 chin-width-decr:.202 chin-prominent-incr:.22 nose-hump-incr:.25 nose-scale-vert-incr:.159 nose-scale-depth-incr:.217 nose-scale-horiz-decr:.351 cheek-bones-incr:.527 cheek-inner-decr:.366 mouth-upperlip-volume-incr:.191 mouth-lowerlip-volume-incr:.224 mouth-angles-up:.132 eyebrows-angle-up:.34')
 if num==22:
  return replace(q,age=-.191,mix=(.382,.279,.339),derm='young_asian_female',dye='#150f12',iris='#32507b',hair='',brow=3,bulk=.951,
  changes='head-oval:.252 head-scale-horiz-incr:.133 chin-triangle:.366 chin-height-incr:.12 chin-width-decr:.394 cheek-volume-incr:.267 cheek-bones-incr:.243 mouth-scale-horiz-decr:.192 mouth-upperlip-volume-incr:.249 mouth-lowerlip-volume-incr:.327 nose-scale-horiz-decr:.28 nose-point-up:.142 eyebrows-angle-up:.207')
 if num==35:
  return replace(q,age=.035,mix=(.66,.111,.229),derm='young_caucasian_female2',dye='#321c18',iris='#593320',brow=7,bulk=.968,
   changes='head-invertedtriangular:.258 head-oval:.272 head-scale-horiz-incr:.097 eyebrows-angle-up:.229 eyebrows-trans-up:.205 cheek-bones-incr:.328 cheek-inner-decr:.112 cheek-volume-incr:.071 chin-triangle:.244 chin-width-decr:.29 chin-prominent-incr:.131 mouth-scale-horiz-incr:.033 mouth-upperlip-volume-incr:.17 mouth-lowerlip-volume-incr:.164 mouth-angles-up:.093 nose-hump-incr:.082 nose-point-up:.134 nose-scale-depth-incr:.083 nose-scale-horiz-decr:.38')
 if num==20 and 'apricot' in sc().get('Variant','').split('+'):
  return replace(q,age=-.999,brow=8,
   changes='head-scale-horiz-incr:.341 head-square:.086 chin-height-incr:-.249 chin-width-decr:.171 nose-scale-depth-decr:.339 nose-point-up:.176 cheek-volume-incr:.538 mouth-scale-horiz-decr:.142 mouth-angles-up:.11 eyebrows-trans-up:.233')
 if num==13:
  return replace(q,age=-.889,mix=(.879,.082,.039),derm='young_caucasian_male2',dye='#66321e',iris='#384f50',brow=9,bulk=.936,
   changes='head-oval:.252 head-square:.184 head-scale-horiz-incr:.147 chin-height-incr:.03 chin-prominent-incr:-.214 chin-width-decr:.131 chin-cleft-incr:.174 nose-point-up:.161 nose-scale-depth-decr:.127 nose-scale-horiz-decr:.234 cheek-bones-incr:.391 cheek-volume-incr:.168 mouth-angles-up:.041 eyebrows-angle-up:.212')
 if num==10:
  return replace(q,age=.996,mix=(.79,.039,.171),derm='old_caucasian_female',dye='#bdbcb9',iris='#594031',bulk=.944,
  changes='head-invertedtriangular:.263 nose-curve-convex:.52 nose-point-down:.294 nose-curve-concave:.08 nose-hump-incr:.248 nose-scale-depth-incr:.281 nose-scale-horiz-decr:.204 cheek-inner-decr:.44 cheek-bones-incr:.524 mouth-laugh-lines-in:.463 mouth-angles-up:.139 eyebrows-angle-up:.212 eyebrows-trans-up:.216 chin-width-decr:.231 chin-prominent-incr:.258 chin-height-incr:.191')
 return q
def announce(a):
 k=a.edition
 a.root['Edition']=k
 if not k:return
 a.root['Reference']=TITLES[k-1];a.root['Standing metres']=RISE[k]
 a.co.name='Cast   /   '+label(k)
 a.co['Staging']=a.name
 a.co['Source number']=k
 a.co['Front']='-Y'
 a.co['Outfit']=a.suit
 a.armature['Cast member']=TITLES[k-1]
def dresscode(a):
 if a.edition in (18,19,21) and a.suit=='rest':
  from atelier.voyage import habit
  habit(a);return True
 if a.edition==17:
  from atelier.pupils import train
  train(a);return True
 if a.edition==12:
  from atelier.estuary import outfit
  outfit(a);return True
 if a.edition in (25,26):
  from atelier.sortie import costume
  costume(a);return True
 if a.edition in (27,28,29,30):
  from atelier.legion import uniform
  uniform(a);return True
 if a.edition==9:
  from atelier.selvedge import habit
  habit(a);return True
 if a.edition==6:
  from atelier.abbot import vest
  vest(a);return True
 if a.edition in (2,3,7,11):
  from atelier.voyage import habit
  habit(a);return True
 if a.edition in (5,24):
  from atelier.proctor import layers
  layers(a);return True
 if a.edition==35:
  from atelier.senate import court
  court(a);return True
 if a.edition in (13,20) and 'apricot' in sc().get('Variant','').split('+'):
  from atelier.pupils import train
  train(a);return True
 if a.edition==4:
  from atelier.saffron import vest
  vest(a);return True
 if a.edition in (14,15):
  from atelier.command import command
  command(a);return True
 if a.edition in (8,22):
  from atelier.mirial import habit
  habit(a);return True
 if a.edition==10:
  from atelier.nu import habit
  habit(a);return True
 return False
def flags(idx):
 return '+'.join('cast.%s.%s'%pair for pair in idx.items())

