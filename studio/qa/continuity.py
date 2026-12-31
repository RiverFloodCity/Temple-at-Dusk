"""Whole-film color and light test. One measured vertical sample per film frame.
This is a companion print. It never changes a movie or the grade.
Use --edition for a copy with only the distributed files and no work prints.
"""
from pathlib import Path
import csv,subprocess as sp,argparse,os,sys
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
from PIL import Image,ImageFont,ImageDraw
import numpy as np,cv2 as cv
cv.setNumThreads(1)
root=Path(__file__).resolve().parents[2]
work=root/'work';D=root/'delivery';dst=D/'Review'
fpath=D/'Film'/'Temple_at_Dusk_UHD.mp4'
new=work/'audit'/'balance'
with (root/'studio/shots.csv').open(encoding='utf-8-sig') as f:
 shots=list(csv.DictReader(f))
sequence=[[('S01',96),('S02',40),('S24',7),('S03',69),('S04',55),('S05',92),('S06',105)],
          [('S07',128),('S08',76),('S09',66),('S10',78),('S11',70),('S12',74),('S13',110)],
          [('S25',81),('S14',66),('S23',67),('S15',62),('S16',124),('S17',70),('S18',114)],
          [('S26',65),('S19',101),('S20',50),('S21',77),('S22',112)]]
numbers=dict(sum(sequence,[]))
assert list(numbers)==[r['id'] for r in shots]
parts=['归  来','最后一课','塔  上','片  刻']
names=['RETURN','THE LAST LESSON','THE HIGH TOWER','PASSAGE']
titles=dict(zip(numbers,['五塔','斜墙','北坪','主阶','门廊','中央高厅','侧廊',
                         '藏卷','查询台','封存','训练厅','西窗','门槛','树庭',
                         '悬叶','静室','议事塔','升降厅','十二席','日轮','环窗',
                         '接待廊','柱间','天际线','航灯','薄暮']))
t=0;marks={}
for r in shots:
 marks[r['id']]=t
 t+=int(r['seconds'])*24
assert t==3576
cjk='/usr/share/fonts/opentype/noto/'
face={'song':(cjk+'NotoSerifCJK-Regular.ttc',2),'black':(cjk+'NotoSansCJK-Regular.ttc',2),
      'mono':('/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf',0)}
def font(k,s):
 try:return ImageFont.truetype(face[k][0],s,index=face[k][1])
 except OSError:
  f=sp.check_output(['fc-match','-f','%{file}',{'song':'serif:lang=zh-cn','mono':'monospace','black':'sans:lang=zh-cn'}[k]],text=True)
  return ImageFont.truetype(f,s)
def tc(n):return '%02d:%02d'%(n//1440,(n//24)%60)
def narrate(path):
 proc=sp.Popen(['ffmpeg','-v','error','-xerror','-nostdin','-threads','4','-filter_threads','2','-i',path,'-map','0:v:0','-an','-sn','-vf','scale=640:360:flags=area+accurate_rnd:in_color_matrix=bt709:out_range=pc,format=rgb24','-fps_mode','passthrough','-f','rawvideo','pipe:1'],stdout=sp.PIPE)
 try:
  for i in range(t):
   frame=proc.stdout.read(640*360*3)
   yield np.frombuffer(frame,np.uint8).reshape(360,640,3)
  if proc.stdout.read(1):raise IOError('Unexpected extra frame')
  if proc.wait():raise IOError('Truncated movie')
 finally:
  if proc.poll() is None:proc.terminate();proc.wait()
def analyze(edition,proxy=False):
 strip=np.zeros((128,t,3),np.uint8)
 frames={};index=0;entries=[];borders={};source=None
 if edition:source=narrate(fpath)
 for shot in shots:
  s=shot['id'];n=int(shot['seconds'])*24
  if proxy:
   p=work/'preview'/'balance'/(s+'.png')
   if not p.is_file():p=work/'preview'/'contact'/(s+'_%04d.jpg'%numbers[s])
   if not p.is_file():p=work/'preview'/'screen'/(s+'_%04d.png'%numbers[s])
   if not p.is_file():raise FileNotFoundError(str(p))
   frames[s]=np.ascontiguousarray(cv.imread(str(p))[:,:,::-1])
   continue
  for f in range(1,n+1):
   if edition:a=next(source)
   else:
    p=work/'preview/contact'/(s+'_%04d.jpg'%f)
    if not p.is_file():raise FileNotFoundError(str(p))
    a=np.ascontiguousarray(cv.imread(str(p))[:,:,::-1])
   if f==numbers[s]:frames[s]=a
   if f in [1,n]:borders[s,f]=cv.resize(a,(320,180),interpolation=cv.INTER_AREA)
   strip[:,index]=cv.resize(a,(1,128),interpolation=cv.INTER_AREA)[:,0,:]
   little=cv.resize(a,(160,90),interpolation=cv.INTER_AREA).astype('float32')
   lum=.2126*little[:,:,0]+.7152*little[:,:,1]+.0722*little[:,:,2]
   u,v,w=np.percentile(lum,[5,50,95])
   entries.append((s,f,index,*[round(float(h),2) for h in [lum.mean(),u,v,w,*little.mean((0,1))]]))
   index+=1
  print(s,index,flush=True)
 if not proxy:
  assert index==t
  if edition:assert next(source,None) is None
  with (new/'values.csv').open('w',encoding='utf-8-sig') as f:
   w=csv.writer(f);w.writerow(['shot','frame','offset','Y','p05','p50','p95','R','G','B']);w.writerows(entries)
  montage=np.zeros((5*206,5*670,3),np.uint8)
  for k,(shot,after) in enumerate(zip(shots,shots[1:])):
   a,z=shot['id'],after['id'];f=24*int(shot['seconds'])
   y,x=k//5*206,k%5*670
   montage[y:y+180,x:x+320]=borders[a,f]
   montage[y:y+180,x+322:x+642]=borders[z,1]
   cv.putText(montage,a+'    /    '+z,(x,y+198),cv.FONT_HERSHEY_PLAIN,1.,(192,163,135),1,cv.LINE_AA)
  cv.imwrite(str(new/'cuts.png'),montage[:,:,::-1])
 return strip,frames
def draw(chart,proxy):
 strip,frames=chart
 f=Image.new('RGB',(3840,2160),'#101319')
 pen=ImageDraw.Draw(f)
 gold='#f2bc7a';white='#f8f2e4';ash='#b3bdc5';rule='#5b5756'
 def text(x,y,v,sz=25,col=white,ty='black',anchor='lm'):
  pen.text((x,y),v,fill=col,font=font(ty,sz),anchor=anchor)
 def line(x,y,x1,y1,col=rule,w=2):pen.line((x,y,x1,y1),col,w)
 text(132,95,'塔影将暮',67,white,'song')
 line(461,59,461,126,gold,3)
 text(507,103,'全片光色谱',39,white,'song')
 text(3708,105,'TEMPLE AT DUSK     /     COLOR STUDY      •      02:29      /      24 FPS',30,gold,'mono','rm')
 for i,seq in enumerate(sequence):
  y=204+i*397
  x=132
  text(x,y-6,'0'+str(i+1),28,gold,'mono');text(x+65,y-9,parts[i],33,white,'song')
  text(x+268,y-6,names[i],23,ash,'mono')
  line(x+558,y-5,3708,y-5)
  for j,(tag,n) in enumerate(seq):
   x=132+j*514
   a=frames[tag]
   # All distribution frames are 16:9. Preserve the full camera composition.
   tile=Image.fromarray(a).resize((492,277),Image.Resampling.LANCZOS)
   f.paste(tile,(x,y+33))
   text(x,y+340,tag,26,gold,'mono')
   text(x+80,y+338,titles[tag],26)
   text(x+492,y+340,tc(marks[tag])+'   /   F'+str(n).zfill(3),23,ash,'mono','rm')
 x=132+5*514;y=204+3*397
 text(x,y+126,'西面的光越过高窗。',40,white,'song')
 text(x,y+199,'在最后一柱阳光退去之前，',40,white,'song')
 text(x,y+272,'他们还来得及见一面。',40,white,'song')
 yb=1886
 line(132,yb-93,3708,yb-93)
 text(132,yb-48,'从第一帧到最后一帧',32,white,'song')
 text(3708,yb-48,'每格一帧，沿水平方向取平均色。上方时码为镜头起点，F 为取样帧。',25,ash,'black','rm')
 if proxy:
  text(132,yb+55,'排印检查　 /　工作片',37,gold,'song')
 else:
  f.paste(Image.fromarray(strip),(132,yb))
  for tag,k in marks.items():
   x=132+k;line(x,yb+132,x,yb+147,gold)
   text(x,yb+178,tag,22,ash,'mono')
  text(3708,yb+178,'02:29',20,white,'mono','rm')
 return f
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--edition',action='store_true')
 p.add_argument('--proof',action='store_true')
 p.add_argument('--publish',action='store_true')
 a=p.parse_args()
 if a.proof and (a.edition or a.publish):p.error('An incomplete proof cannot be published')
 new.mkdir(exist_ok=True,parents=True)
 img=draw(analyze(a.edition,a.proof),a.proof)
 img.save((dst if a.publish else new)/'Light.jpg',quality=97,subsampling=0,optimize=True)

