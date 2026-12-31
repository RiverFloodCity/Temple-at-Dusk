"""Supplementary plates on the 390 m tour. All views are real cameras.
These stills describe the architecture and are not in the film edit."""
from cut import *
from pathlib import Path
NAME='Walk • from the steps into the archive'
SPINE=[
 ('start',NAME,1,.13,'从穿梭机内望向沐在夕照中的北广场'),
 ('across',NAME,43,-.14,'舱门开启处的栏杆与踏步'),
 ('deck','Deck • turn',49,-.18,'从停机坪进入主桥'),
 ('up','Deck • full front',41,.11,'门扇、壁龛和北面扶壁的三层日轮'),
 ('lamp','Deck • ledge',41,-.033,'桥边的灯座和守护者'),
 ('tile','Deck • gold',41,-.12,'雨水槽之间的铜菱形'),
 ('entry',NAME,1215,.11,'三段台阶与青铜门扇'),
 ('inside',NAME,1518,.31,'穿过门槛进入中央高厅'),
 ('main',NAME,1845,.497,'前行，沿金线穿过柱列'),
 ('left',NAME,2325,.478,'越过中线，转向地理西侧的档案馆'),
 ('step',NAME,2565,.694,'沿壁灯下的刻字走向门洞'),
 ('cross',NAME,2655,.631,'门的另一侧，第一面藏卷墙'),
 ('reader',NAME,2836,.442,'两排手稿藏架与长台'),
 ('end',NAME,3120,.321,'八边形内廊与星象仪'),
 ('back','Deck • from inside',41,.19,'站在铜门内侧回望北泊位和夕阳')
]
def run(w,k,tags,rerun=False,gradeonly=False):
 out=ROOT/'work/preview/route';out.mkdir(parents=True,exist_ok=True)
 for tag,cam,f,trim,title in SPINE:
  if tags not in ('','all') and tag not in tags.split(','):continue
  p=out/f'S03_{tag}_{f:04d}.exr'
  if (not p.exists() or rerun) and not gradeonly:
   cmd=['bash',str(ROOT/'studio/render'),'S03','--load','--blend','delivery/Blender/Procession.blend','--cpu','-w',str(w),'-s',str(k),'--tag',tag,'--camera',cam,'--format','exr','-o',str(out),'-f',str(f)]
   print('PLATE',tag,title,flush=True)
   subprocess.run(cmd,cwd=ROOT,check=True)
  if not p.exists():continue
  y=process(linear(p),'S03',min(120,f),2,trim=trim-expose('S03'),fade=False,grain=.0017,principal=False)
  cvsave(p.with_suffix('.png'),np.rint(y[:,:,::-1]*255).astype('uint8'))
if __name__=='__main__':
 q=argparse.ArgumentParser(description=__doc__)
 q.add_argument('--tags',default='all');q.add_argument('--rerun',action='store_true');q.add_argument('--grade',action='store_true')
 q.add_argument('-w',default=2240,type=int);q.add_argument('-s',default=36,type=int)
 a=q.parse_args()
 run(a.w,a.s,a.tags,a.rerun,a.grade)
