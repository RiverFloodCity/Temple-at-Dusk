"""One selected appearance per cast edition, in the original feature frame.
Run studio/qa/locate.py in Blender first. Use --publish on the final 4K cut.
No boxes, type, overlays or metadata are written into the video stream.
"""
import sys,json,csv,argparse,hashlib,os,subprocess as sp,shutil,tempfile
from pathlib import Path
from PIL import Image
import numpy as np
root=Path(__file__).resolve().parents[2]
D=root/'delivery'
W=root/'work'
L=D/'Documentation/Ledger'
R=W/'audit/locations'
# Measured on an auxiliary 960 x 540 object index pass in the principal
# camera. Each mark contains the visible figure, including costume, across
# the whole pose. For the practice drone only its own island was selected.
footprints={int(i):v for i,v in json.loads(Path(__file__).with_name('footprints.json').read_bytes()).items()}
notes={
 1:'石台略高于地面，尤达坐在烛光旁。',
 2:'轿厢的灯在身后亮着，他走在莎克·缇右边。',
 3:'沿栏杆看到第二道柱影，两人中靠右的是安纳金。',
 4:'高厅右侧的岔路从这里开始。三人中，学徒离它最近。',
 5:'靠近右手边的环窗，身后是淡蓝色的天空。',
 6:'从地纹中心向左上方看，座椅正好落在两根立柱之间。',
 7:'基特坐在环窗下方，头尾垂过椅背。',
 8:'老师站在圆形练习场的边线上，身后是西窗。',
 9:'升降厅的门刚打开，两道身影中靠左的是莎克·缇。',
 10:'循着发光的索引找到管理员。上层回廊也能俯看这张长桌。',
 11:'靠近画面上缘，梅斯背后的红椅朝向地纹中心。',
 12:'艾拉走过科迪身边，身后是停机坪外侧的灯。',
 13:'红发的孩子走在队伍中间，正经过古树下的石台。',
 14:'白甲映着窗光，右侧粗壮的柱脚已经露了出来。',
 15:'深色护甲的身影在三人左边，脚下是一条铜线。',
 16:'从门内向外看，左侧守卫已经退到路旁。',
 18:'一位浅衣武士经过画面左侧，踏上行廊的暗色石带。',
 20:'蓝色练习剑还亮着。幼徒站在窗影的边界上。',
 22:'树庭外沿，深色的兜帽映着晚霞。',
 23:'石台旁那一小片叶子停在了半空中。',
 25:'白衣技师面向舱门，机尾的光映在脚下。',
 26:'灰绿色制服的军官站在雷克斯左侧。',
 27:'蓝色肩甲和头盔上的竖线，正对着舷梯外侧的空地。',
 28:'橙色肩甲映着落日。艾拉正从队伍右侧走来。',
 29:'舱门里站着一名第 501 军团的士兵。',
 30:'紧挨着画面右缘，队尾的白甲刚刚进入视野。',
 31:'蓝白色的圆顶机器人正穿过停机坪上的一道光带。',
 32:'红白色的 R4 正向舷梯驶去。',
 33:'门廊边，金色的身影留在帕德梅身后。',
 34:'左边两名幼徒之间，银色的训练球悬在半空。',
 35:'廊灯给深色的兜帽镶了一圈暖边。'}
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def list_cast():
 source=json.loads((R/'points.json').read_text())
 actors=json.loads((L/'Players.json').read_text())
 assert set(r['id'] for r in source)==set(footprints)==set(notes)=={v['id'] for v in actors if v['stages']}
 tick=0;starts={}
 with (root/'studio/shots.csv').open(encoding='utf-8-sig') as fo:
  for r in csv.DictReader(fo):
   starts[r['id']]=tick
   tick+=int(r['seconds'])*24
 assert tick==3576
 rows=[]
 for a in source:
  k=a['id'];s=a['shot'];f=a['f'];x=a['u'];y=a['v'];size=a['size']
  tag=f'{s}_{f:04d}'
  assert a['file']==json.loads((W/'audit/atlas'/(s+'.json')).read_bytes())['sha256']
  assert s in actors[k-1]['stages']
  assert a['metres']>0 and 0<x<1 and 0<y<1,tag
  key,cx,cy,bw,bh=footprints[k]
  assert key==tag and 0<bw<.4 and 0<bh<.63
  assert abs(cx-x)<=bw*.56 and abs(cy-y)<=bh*.56
  rect=[cx,cy,bw,bh]
  # Keep the floor, adjacent figures and architectural context in view.
  crop=[cx,cy,max(.28,min(.59,max(bw*3.46,size*14,bh*.88)))]
  rows.append(dict(id=k,shot=s,f=f,zero=starts[s]+f-1,key=tag,focus=rect,crop=crop,note=notes[k]))
 return sorted(rows,key=lambda k:k['zero'])

def develop(rows,dest,feature):
 # Export each shared picture once. Use the stream's display order (n)
 # and convert the tagged Rec.709 colours explicitly to full range for JPEG.
 unique={r['zero']:r['key'] for r in rows}
 assert len(set(unique.values()))==len(unique)
 select='+'.join('eq(n,%d)'%i for i in unique)
 dest.mkdir(exist_ok=True,parents=True)
 with tempfile.TemporaryDirectory(dir=W) as tmp:
  src=Path(tmp)
  cmd=['ffmpeg','-hide_banner','-v','error','-xerror','-nostdin','-threads','2','-filter_threads','1',
      '-i',feature,'-an','-sn','-vf',"select='"+select+"',scale=iw:ih:in_color_matrix=bt709:in_range=tv:out_range=pc:out_color_matrix=bt601:flags=lanczos+accurate_rnd+full_chroma_int,format=yuvj444p",
      '-fps_mode','passthrough','-c:v','mjpeg','-q:v','2','-threads','1',str(src/'%04d.jpg')]
  sp.run(cmd,check=True)
  plates=sorted(src.glob('*.jpg'))
  assert len(plates)==len(unique)
  witnesses={}
  for p,(i,tag) in zip(plates,unique.items()):
   with Image.open(p) as im:
    assert im.size==(3840,2160)
    im.load()
    b=np.asarray(im.resize((192,108),Image.Resampling.BOX),float)
    with Image.open(W/'preview/contact'/(tag+'.jpg')) as ref:
     a=np.asarray(ref.resize((192,108),Image.Resampling.BOX),float)
   err=float(np.abs(a-b).mean())
   if err>=3.8:raise ValueError((tag,err))
   witnesses[tag]=dict(frame=i+1,sha256=sha(p),mean_abs_192px=round(err,6))
   print('STILL',tag,i+1,round(err,4),flush=True)
  for p,tag in zip(plates,unique.values()):
   out=dest/(tag+'.jpg')
   if out.exists() and sha(out)!=sha(p):raise FileExistsError(out)
  for p,tag in zip(plates,unique.values()):
   p.replace(dest/(tag+'.jpg'))
 with (L/'InFrame.json').open('w') as fp:
  json.dump(dict(source=feature.name,sha256=sha(feature),index='Camera projection at the exposure centre, in film coordinates, top left origin. Reference size is 230 mm projected at the focus point. The interactive marks surround the visible silhouettes. JPEGs from the theatrical cut in display order.',projected=json.loads((R/'points.json').read_text()),frames=witnesses),fp,indent=1,ensure_ascii=False)
  fp.write('\n')

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--publish',action='store_true')
 p.add_argument('--album',action='store_true',help='Reuse the pictures and refresh the placement data')
 a=p.parse_args()
 rows=list_cast()
 if a.publish:
  book=D/'Documentation'
  folder=book/'Images/InFrame'
  file=D/'Film/Temple_at_Dusk_UHD.mp4'
  if a.album:
   review=json.loads((L/'InFrame.json').read_bytes())
   assert sha(file)==review['sha256']
   assert all(review['frames'][r['key']]['sha256']==sha(folder/(r['key']+'.jpg')) for r in rows)
  else:develop(rows,folder,file)
  for r in rows:r['src']='Documentation/Images/InFrame/'+r['key']+'.jpg'
 else:
  book=W/'preview'
  for r in rows:r['src']='../work/preview/testing/'+r['key']+'.jpg'
 (book/'inframe.js').write_text('window.INFRAME='+json.dumps(rows,ensure_ascii=False,separators=(',',':'))+';\n')
 print(len(rows),'roles in',len({r['key'] for r in rows}),'stills')

