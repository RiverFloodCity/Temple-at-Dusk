"""Print motion comparisons for the reader from the workshop's matched takes."""
import argparse, json, shutil, subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
src=ROOT/'work/preview/motion'
book=ROOT/'delivery/Documentation'
final=ROOT/'delivery/Review/Motion'
# All frame numbers refer to the actual shot clock. No dissolve or interpolation.
features=[
 ('Eran','moraineEran','安纳金','S06',73,144,132,
  '左为前版，右为修订版','从安纳金的右侧看护腕越过腰带。留意肩甲下缘和袍身之间的空隙，以及小臂在身体前后往返的弧线。'),
 ('Oren','moraineOren','欧比旺','S06',73,144,103,
  '左为前版，右为修订版','第 103 帧，他的左手仍抬在胸前。留意手势收回时肘关节的高度，以及另一只手怎样继续随脚步摆动。'),
 ('Issa','moraineIssa','阿索卡','S06',50,121,99,
  '左为前版，右为修订版','她先抬眼，再把右手收向胸前。看指尖怎样松开，转头时头尾和高领之间怎样留出空隙。'),
 ('Sora','moraineSora','卢米娜拉','S13',73,144,117,
  '左为前版，右为修订版','宽袖的外缘会跟着布料移动。以袖子露出的手和躯干的距离为准，观察回复自然行走时的摆幅。'),
 ('Kei','moraineKei','浅衣幼徒','S13',73,144,109,
  '左为前版，右为修订版','较短的手臂和较快的脚步。比较手掌经过大腿时的方向和身体上下移动的节奏。'),
 ('Rani','moraineRani','褐衣幼徒','S13',73,144,129,
  '左为前版，右为修订版','看抱着训练剑的右腕如何绕过衣摆。左手随脚步摆动，两手的摆幅和方向略有不同。'),
 ('Steps',None,'走上主阶','S03',1,120,81,
  '左为前版，右为修订版','先看右侧的武士落哪只脚，再看阿索卡。领队的节拍没有改变。两边截取同一画幅位置，右图同时调整了镜头移轴。'),
 ('Signal',None,'教员发令','S10',1,144,79,
  '左为前版，右为修订版','后排在等一声号令。留意教员抬起右掌，肘部留出弧度，发令后另一只手接着脚步摆动。'),
 ('Threshold',None,'交班','S04',1,120,9,
  '上为前版，下为修订版','先看守卫颔首让路，随后留意两边执柄的手和护臂。另一侧手臂放松落回身侧，宽袖随之落定。'),
 ('Starts',None,'起步','S20、21、26',1,36,15,
  '左为前版，右为修订版','上排是安纳金离开廊柱的转身，下排是帕德梅动身。将靴跟同刻度对齐，看重心移走时后脚跟何时抬起。'),
 ('Rill','clothRill','艾拉','S24',82,123,98,
  '左为收肘后，右侧重做落脚','两版都已收小肩部的外展。观察靴底如何从后跟滚到前掌，以及腿部经过腰侧编带时的间距。'),
 ('Ivory','proofIvory1','白甲直行','S24',122,181,143,
  '左为初次收肘，右为修订版','同样的步幅。看肘弯越过胸甲侧缘的方向，再看手背和腰带之间的空隙。右侧的臂甲在靠近身体的一面收短，手腕仍沿着前后的弧线摆动。'),
 ('Kite','keelE','登船','S24',1,62,18,
  '左为登梯初试，右为修订版','让士兵在承重时伸膝，回头看向左下方的机器人。侧拍移除了遮挡双脚的扶手。片中保留扶手。'),
 ('Hesitation',None,'库门前','S09',37,96,86,
  '左为前版，右为修订版','访客先看向指示灯。右手才抬起来就停住了，另一只手还在随最后一步轻轻晃动。对照左边的袖子，看它怎样擦过腰封。'),
 ('Officers',None,'北坪致意','S24',100,192,159,
  '上为前版，下为修订版试拍','先看两位军官在等待时如何放手，再看他们同返航者交换目光和点头的先后。'),
 ('S02',None,'掠过斜墙','S02',1,120,12,
  '上为前版，下为修订版','前段看飞机掠过斜墙的轮廓和翼梢的红色。镜头抬起后，看左侧停机环里处于平翼停放姿态的另一艘 T-6。'),
 ('S22',None,'暮色航道','S22',53,126,78,
  '左为喷口初试，右为修订试拍','两边都是同一架 T-6。从晚霞飞过塔身时，观察弧翼的反光和三个引擎的轮廓。右侧的亮芯藏在喷管内，尾焰沿飞行方向收尖。'),
 ('S24',None,'返航平台','S24',1,72,18,
  '上为旧机型，下为修订版','从同一镜头的前三秒比较机型、舱门与登船路线。留意折翼和两侧起落架的轮廓。机位也从侧门的近景退到能看清折翼和舷梯的地方。')]
def present(key,tag,label,shot,start,stop,sample,caption,watch):
 name=key+'_AB.mp4';dest=final/name
 if tag:
  file=src/tag/name
  if not file.exists() and tag.startswith('moraine'):
   if arg.final:raise FileNotFoundError(file)
   if not dest.is_file():return
   withOld={'Eran','Oren','Kei','Sora'}
   if key not in withOld:return
   start,stop=97,138
   label='幼徒' if key=='Kei' else label
  if file.exists() and (not dest.exists() or dest.stat().st_mtime<file.stat().st_mtime):
   shutil.copy2(file,dest)
 if not dest.exists():return
 data=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(dest)]))
 assert len(data['streams'])==1
 track=data['streams'][0]
 w,h=track['width'],track['height']
 assert track['codec_name']=='h264' and track['avg_frame_rate']=='24/1'
 assert int(track['nb_read_frames'])==stop-start+1,(name,track['nb_read_frames'],stop-start+1)
 if key=='S22':assert (w,h)==(640,208)
 elif key=='Starts':assert (w,h)==(1696,1008)
 elif key in ('Signal','Steps','Hesitation'):assert (w,h)==(2160,1080)
 else:assert (w==2*h if tag else h*8==9*w)
 still=final/(key+'_AB.jpg')
 if not still.exists() or still.stat().st_mtime<dest.stat().st_mtime:
  subprocess.run(['ffmpeg','-y','-loglevel','error','-nostdin','-threads','2','-filter_threads','1','-ss',str((sample-start)/24.),'-i',str(dest),'-frames:v','1','-q:v','2','-threads','1',str(still)],check=True)
 return dict(key=key,name=label,shot=shot,first=start,last=stop,sample=sample,layout=caption,text=watch,w=w,h=h)
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--final',action='store_true')
 arg=parser.parse_args()
 final.mkdir(parents=True,exist_ok=True)
 comp=[r for x in features if (r:=present(*x))]
 print('Studies',[(r['key'],r['w'],r['h']) for r in comp])
 if arg.final:assert len(comp)==len(features)
 (book/'witness.js').write_text('window.TESTS='+json.dumps(comp,ensure_ascii=False)+';\n')

