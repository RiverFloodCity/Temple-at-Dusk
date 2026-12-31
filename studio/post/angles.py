"""Supplemental architectural studies through survey cameras in the actual .blend files.
These still images have no part in the edit."""
from cut import *
from pathlib import Path
VIEWS=[
 ('S02','opposite','Study / Northwest colonnade',74,1.46,True,'从西北上空回看北门和西门'),
 ('S02','finish','Study / Stone overlap',74,.39,True,'斜墙、压缝和包铜扶壁'),
 ('S02','crown','Study / Council lantern',74,.11,True,'从东南塔的窗外辨认议事厅'),
 ('S02','sill','Study / Curved sill',74,-.06,True,'塔冠的斜撑下透出一圈座席'),
 ('S02','school','Study / Training roof',74,.27,True,'中央塔西侧的屋顶与训练厅'),
 ('S02','edge','Study / West ebb',74,.47,True,'西侧压顶的沟槽和检修走道'),
 ('S02','aerie','Study / Aerie',88,.48,True,'西北泊位的水平翼 T-6 和两辆牵引车'),
 ('S02','door','Study / Lintel',74,1.35,True,'北门门楣与守护者群像'),
 ('S02','axis','Study / North axis',74,1.22,True,'从北侧主阶看见高厅尽头的日轮'),
 ('S02','threshold','Study / Behind the bronze',74,1.12,True,'穿过铜门，沿柱列看向远端'),
 ('S24','opposite','Apron • receiving',161,.031,True,'Nu 级「暖炉号」与北侧泊位的引导圈'),
 ('S24','finish','Apron • step and latch',67,.027,True,'十一级登机梯、握杆与双层气闸'),
 ('S24','glass','Apron • painted trim',155,-.173,True,'座舱风挡、外部锁扣与彩绘遮板'),
 ('S24','courier','Apron • courier',176,-.025,True,'右翼与远处的城市天际线'),
 ('S24','stern','Apron • stern',176,.062,True,'尾部机组与折翼构架'),
 ('S24','nose','Apron • snout',176,-.027,True,'前炮座、应急灯与登机口'),
 ('S24','engine','Apron • engine',176,.034,True,'散热槽、耐火包层与尾喷口'),
 ('S03','opposite','Gate • inner return',68,.28,True,'沿门扇向外看回主阶'),
 ('S03', 'finish', 'Detail / bay', 51, 0.111, True, '台座下方的双灯与铜字'),
 ('S03', 'locking', 'Detail / hinged', 83, 0.254, True, '退入墙中的铜门和层叠的锁舌'),
 ('S03', 'guardian', 'Detail / vigil', 51, 0.092, True, '守护者胸前的长刃与背后的日轮'),
 ('S03', 'risers', 'Detail / mark', 51, 0.182, True, '跨过最后一段石阶，就能看到高厅尽头的日轮'),
 ('S05','opposite','Nave • looking back',79,.46,True,'高厅回看入口'),
 ('S05', 'finish', 'Detail / compass', 94, 0.63, True, '镶在柱脚的铜板与石地上的罗盘'),
 ('S05','perch','Nave • gallery',114,.37,True,'从夹层走廊眺望'),
 ('S05', 'zenith', 'Detail / above', 94, 0.695, True, '两列幡旗之间的天花'),
 ('S05', 'symbol', 'Detail / nave', 94, 0.271, True, '从悬幡下一直望到高厅尽头的日轮'),
 ('S07','opposite','Archivum • reverse',96,.21,True,'从穹顶下回望档案馆通道'),
 ('S07','finish','Archivum • rack',63,-.31,True,'封装藏卷与立柱'),
 ('S07','plinth','Archivum • bronze',28,.09,True,'胸像的锈色与底座'),
 ('S07','drum','Archivum • nexus',128,-.09,True,'交叉翼廊与天光'),
 ('S07', 'zenith', 'Detail / azimuth', 63, -0.153, True, '两列藏卷之间，星象仪与天窗在中轴上相遇'),
 ('S07', 'alignment', 'Detail / sightline', 63, -0.478, True, '铜环掠过天窗，星象仪里亮着另一盏灯'),
 ('S10','opposite','Sala • rear',5,-.18,True,'从练习室内角回望'),
 ('S10', 'finish', 'Detail / shelf', 1, 0.412, True, '训练厅一侧的练习棍壁架'),
 ('S10', 'holder', 'Detail / hands', 1, 0.081, True, '空出的夹座、皮革缠柄与指示灯'),
 ('S12','hinge','Sala • threshold',86,.12,True,'从室外回望训练厅'),
 ('S13','opposite','Court • reverse',50,-.16,True,'沿树冠下方向西望'),
 ('S13','finish','Court • wood',90,-.28,True,'树皮与合拢的气根'),
 ('S13','leaf','Detail / autumn',63,.07,True,'树台背风处。叶片沿着排水槽弯下去'),
 ('S14','opposite','Cell • across the rug',29,.27,True,'从墙角的壁龛回望'),
 ('S14', 'finish', 'Detail / votive', 71, 0.221, True, '融蜡、铜盘和坐垫边的一圈织带'),
 ('S16','opposite','Reverse',94,.09,True,'塔顶环窗与门廊的相对位置'),
 ('S16', 'finish', 'Detail / edge', 78, 0.18, True, '胡桃木扶手。红皮托垫外圈的针脚落在一道细槽里'),
 ('S16', 'zenith', 'Detail / sky', 78, 0.12, True, '从十二席中央仰望穹顶'),
 ('S26','inward','Protocol • across the street',42,.053,True,'从访客入口回望傍晚的接待廊'),
 ('S19','opposite','Loggia • inward',14,.12,True,'从栏板回望门廊'),
 ('S19', 'finish', 'Detail / flower', 24, 0.294, True, '栏杆的影子滑过地上的星芒'),
 ('S19', 'fillet', 'Detail / throat', 24, 0.238, True, '压在扶栏下的夹灯和窗外的车流'),
 ('S19','lobby','Welcoming committee',56,.06,True,'接待台的内侧'),
 ('S08','opposite','Index • reverse',37,.08,True,'从侧后方看查询台'),
 ('S08','finish','Index • detail',30,-.23,True,'分度圈、拨键和牌面')
]
out=ROOT/'work/preview/exhibits'
def process_set(views=VIEWS,w=1280,spp=18,cpu=True,rerun=False,only_grade=False):
 out.mkdir(exist_ok=True,parents=True)
 for i,(s,tag,cam,f,trim,empty,label) in enumerate(views):
  exrpath=out/(s+'_'+tag+'_%04d.exr'%f)
  if not only_grade and (not exrpath.exists() or rerun):
   cmd=['bash',str(ROOT/'studio/render'),s,'--load','-w',str(w),'-s',str(spp),'--tag',tag,'--camera',cam,'--format','exr','-o',str(out),'-f',str(f)]
   if cpu:cmd+=['--cpu']
   if empty:cmd+=['--vacant']
   print('RENDER',s,tag,label,flush=True)
   subprocess.run(cmd,cwd=ROOT,check=True)
  if exrpath.is_file():
   x=linear(exrpath)
   y=process(x,s,f,2,trim=trim-expose(s),fade=False,grain=.0018,principal=False)
   cvsave(exrpath.with_suffix('.png'),np.rint(y[:,:,::-1]*255).astype('uint8'))
if __name__=='__main__':
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument('--shots',default='all')
 a.add_argument('--tags',default='all')
 a.add_argument('-w',type=int,default=1280)
 a.add_argument('-s',type=int,default=18)
 a.add_argument('--gpu',action='store_true')
 a.add_argument('--publication',action='store_true',help='High-resolution stills for the location book')
 a.add_argument('--rerun',action='store_true')
 a.add_argument('--grade',action='store_true')
 k=a.parse_args()
 if k.publication:
  out=ROOT/'work/preview/survey'
  k.w=2560 if k.w==1280 else k.w
  k.s=38 if k.s==18 else k.s
 process_set([q for q in VIEWS if q[0] in shotlist(k.shots) and (k.tags=='all' or q[1] in k.tags.split(','))],k.w,k.s,not k.gpu,k.rerun,k.grade)

