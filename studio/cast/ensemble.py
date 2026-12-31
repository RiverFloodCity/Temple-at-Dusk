"""Named solely for continuity. These are original performers."""
from dataclasses import dataclass
import random
@dataclass
class Part:
 name:str; sex:str; H:float; age:float; mix:tuple; derm:str; hair:str; dye:str
 brow:int; iris:str; cloth:str; changes:str=''; crest:str=''; bulk:float=1.
 @property
 def edits(self):
  d={}
  for part in self.changes.split():
   n,v=part.split(':')
   if n.startswith('cheek'):
    for s in ['l-','r-']:d[s+n]=float(v)
   else:d[n]=float(v)
  return d
acting=[
 Part('Maela','female',1.64,.81,(.38,.07,.55),'old_asian_female','braid01','#b5aca6',6,'#533820','archive','chin-width-decr:.22 nose-curve-convex:.39 cheek-bones-incr:.37 head-oval:.24 mouth-angles-up:.21 eyebrows-trans-up:.14 nose-point-down:.21'),
 Part('Eran','male',1.825,.13,(.27,.45,.28),'young_african_male','short01','#18151c',9,'#705538','knight','chin-width-incr:.22 nose-flaring-incr:.22 cheek-bones-incr:.13 head-rectangular:.34 mouth-angles-up:.12 chin-height-incr:.14',bulk=1.06),
 Part('Vela','female',1.706,.11,(.48,.1,.42),'young_caucasian_female2','braid01','#351d18',7,'#486555','envoy','head-invertedtriangular:.38 cheek-bones-incr:.22 eyebrows-angle-up:.22 eyebrows-trans-up:.16 nose-scale-depth-incr:.16 mouth-angles-up:.21 nose-point-up:.09'),
 Part('Oren','male',1.877,.48,(.21,.16,.63),'middleage_asian_male','short03','#42392d',10,'#352b24','field','head-square:.26 nose-scale-depth-incr:.33 nose-hump-incr:.12 chin-width-incr:.3 cheek-bones-incr:.29 chin-prominent-incr:.24',bulk=1.12),
 Part('Issa','female',1.694,-.09,(.26,.57,.17),'young_african_female','ponytail01','#1d1513',3,'#ac7134','page','mouth-angles-up:.27 head-oval:.31 eyebrows-trans-up:.17 nose-curve-concave:.2 cheek-volume-incr:.12'),
 Part('Sora','female',1.766,.28,(.63,.08,.29),'young_asian_female','bob01','#221917',7,'#855326','tutor','chin-height-incr:.12 cheek-bones-incr:.37 head-oval:.17 nose-curve-convex:.13 nose-hump-incr:.28'),
 Part('Ruen','male',1.717,.98,(.31,.12,.57),'old_asian_male','short04','#928b7f',10,'#52553d','elder','nose-scale-depth-incr:.39 cheek-bones-incr:.47 nose-curve-convex:.23 eyebrows-angle-up:.27 head-rectangular:.31 mouth-laugh-lines-in:.32'),
 Part('Ysol','female',1.787,.54,(.24,.71,.05),'middleage_african_female','afro01','#403136',2,'#59382e','chair','nose-base-up:.15 chin-width-incr:.22 nose-curve-convex:.22 cheek-inner-decr:.18 head-oval:.42 eyebrows-angle-up:.31'),
 Part('Thenn','male',1.961,.52,(.42,.14,.44),'middleage_caucasian_male','','#212126',11,'#d08c4b','sable','head-scale-horiz-incr:.39 nose-width1-incr:.68 chin-triangle:.38 head-invertedtriangular:.32 cheek-bones-incr:.36','ivory',1.08),
 Part('Ilu','female',1.663,.18,(.29,.21,.50),'young_asian_female','','#1d1724',1,'#c99256','iris','head-oval:.23 nose-curve-concave:.43 cheek-bones-incr:.48 eyebrows-trans-up:.26','pearl'),
 Part('Kei','female',1.314,-.965,(.18,.08,.74),'young_asian_female','bob02','#281b15',8,'#603e29','pupil','chin-width-decr:.21 cheek-volume-incr:.26 nose-scale-depth-decr:.15 mouth-angles-up:.08 head-scale-horiz-incr:.12'),
 Part('Milo','male',1.362,-.93,(.77,.05,.18),'young_caucasian_male2','short02','#684023',4,'#677f7e','pupil2','head-square:.18 mouth-angles-up:.22 nose-base-up:.19'),
 Part('Rani','female',1.28,-.99,(.11,.74,.15),'young_african_female','afro01','#1e1412',3,'#6d3d20','pupil3','head-oval:.18 cheek-volume-incr:.15'),
 Part('Pell','male',1.219,-1,(.5,.27,.23),'young_asian_male','','#3a221d',6,'#887545','pupil2','head-invertedtriangular:.26 cheek-volume-incr:.23','ivory'),
 Part('Nima','female',1.389,-.9,(.6,.16,.24),'young_caucasian_female','ponytail01','#472617',2,'#63422a','pupil2','cheek-bones-incr:.21 mouth-angles-up:.26'),
 Part('Tero','male',1.3,-.98,(.5,.41,.09),'young_african_male','short03','#281c1a',4,'#3b4845','pupil','nose-width1-incr:.13'),
 Part('Bari','male',1.837,.39,(.4,.31,.29),'middleage_caucasian_male','','#221414',2,'#816525','vigil',bulk=1.14),
 Part('Kesen','female',1.766,.28,(.2,.6,.2),'young_african_female','','#241812',7,'#635a48','vigil',bulk=1.11),
 Part('Suvi','female',1.738,.52,(.69,.07,.24),'middleage_caucasian_female','long01','#9f6846',1,'#5e3a29','ochre','head-oval:.31 nose-curve-convex:.31 eyebrows-trans-up:.29'),
 Part('Nalo','male',1.808,.19,(.57,.24,.19),'young_caucasian_male','short02','#5b3c2e',5,'#4e503a','sable','head-rectangular:.31 chin-prominent-incr:.27 cheek-inner-decr:.17 nose-hump-incr:.31'),
 Part('Una','female',1.622,.43,(.02,.17,.81),'middleage_asian_female','short01','#342620',9,'#6e593e','iris','head-oval:.15 nose-curve-concave:.24'),
 Part('Voll','male',1.93,.67,(.09,.74,.17),'middleage_african_male','','#362425',12,'#574239','sand','nose-scale-depth-incr:.12 mouth-scale-horiz-incr:.14',bulk=1.19),
 Part('Tisse','female',1.623,.88,(.81,.14,.05),'old_caucasian_female','bob02','#a99784',1,'#515a63','sand','cheek-bones-incr:.34 nose-curve-convex:.26'),
 Part('Salme','male',1.811,.72,(.61,.08,.31),'old_caucasian_male','short01','#b7b0b1',5,'#817446','ochre','chin-height-incr:.22 nose-hump-incr:.18 eyebrows-trans-up:.14'),
 Part('Dari','female',1.743,.11,(.31,.32,.37),'young_asian_female','','#45312f',5,'#677449','page','head-oval:.21 nose-scale-depth-decr:.22','pearl')]
CAST={i.name:i for i in acting}
# jacket, undertunic, binding, boots & belt, decorative piping, mantle
palettes={
'archive':('997750','eddbc1','524134','52372c','e5b45b','564034'),
'knight':('454448','b1a695','49454a','44352c','b78856','292332'),
'rest':('685548','b9a892','594939','392b28','a9855d','423134'),
'envoy':('334858','ced7ca','284253','272530','e3b965','274253'),
'field':('796655','d7c7a8','665b4b','53382c','ac865a','433531'),
'page':('b3997e','877569','d7c2a1','53331c','b99868','6b5146'),
'tutor':('b9aa90','ede1cf','795743','5c3629','d4ad66','634334'),
'elder':('ad9065','e8d3aa','78513b','593d31','b08b5d','5d4431'),
'chair':('684442','e0c091','402834','282129','daac5b','481e27'),
'sable':('746963','d5c39f','302d37','342329','dba475','302d32'),
'iris':('525767','dad6ba','304550','433338','dad0aa','343b47'),
'pupil':('d4bb90','f5e2c4','977956','573421','bd8950','896645'),
'pupil2':('ac8d6f','f4dcbc','d7c5aa','693921','c2905b','a07550'),
'pupil3':('95715d','efe1c9','c6a88b','422a21','dcba72','6b503d'),
'vigil':('bbac90','806d56','eee1c5','402d24','cf9a46','e3d8be'),
'ochre':('a26d42','dfc7a5','65412c','64422c','ba8e4a','553a2c'),
'sand':('b3a994','d4c9b7','745b49','4a3523','c5a065','735644')}

