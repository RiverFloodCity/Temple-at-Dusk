"""Matched crops from the two UHD takes. The numbers come from the saved rigs.
The production archive is required only for printing the original frames.
"""
from cut import *
import csv,sys,hashlib
from PIL import Image,ImageFont,ImageDraw
m=ROOT/'delivery'/'Review'/'Motion'
cjk='/usr/share/fonts/opentype/noto/'
def font(ch,size):
 if ch=='mono':return ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf',size)
 return ImageFont.truetype(cjk+'Noto'+('Serif' if ch=='serif' else 'Sans')+'CJK-Regular.ttc',size,index=2)
def layout(shot,f):
 # Framing is identical on both sides. Crop to read the wrists.
 if shot=='S06':
  title='高厅侧廊'
  focus=(0,364,2144,1630) if f==103 else (217,268,2436,1750)
  roles=[('Eran','R'),('Oren','L')]
  copy='手势还在胸前。安纳金的护腕已贴近腰包，欧比旺右臂继续随步摆动。' if f==103 else '手势落向身侧。看肘尖的位置，留意光剑前方给手掌留出的空隙。'
 else:
  title='树庭';focus=(0,1152,2016,864)
  roles=[('Sora','R'),('Kei','R')]
  copy='同一步里的两种摆幅。看长袖下露出的手，再看最右侧浅衣幼徒握住剑柄的右手。'
 table=list(csv.DictReader((m/'Tracks.csv').open(encoding='utf-8-sig')))
 box=focus
 wide=1440;high=round(wide*focus[3]/focus[2]);w=2*wide+168;h=high+347
 page=Image.new('RGB',(w,h),'#0f131a')
 draw=ImageDraw.Draw(page)
 bone='#efebe0';amber='#ebb570';fade='#9aaabc';blue='#8ec5e3'
 def label(x,y,t,e='sans',size=32,color=bone,anchor='lm'):
  draw.text((x,y),t,font=font(e,size),fill=color,anchor=anchor)
 label(72,68,title,'serif',54)
 label(348,69,'手势与步行',size=32,color=fade)
 idx=starts[shot]+f-1
 tc='%02d:%02d:%02d:%02d'%(idx//86400,idx//1440%60,idx//24%60,idx%24)
 label(w-73,71,f'{shot}   /   F{f:03d}    ·    {(f-1)/24:.2f} s    ·    {tc}','mono',34,amber,'rm')
 draw.line((72,122,w-72,122),fill='#354455',width=2)
 for j,(version,title0,accent) in enumerate([('before','前版',fade),('print','修订版',amber)]):
  entries=[next(t for t in table if t['shot']==shot and t['performer']==role and t['side']==side and t['edition']==version and int(t['frame'])==f) for role,side in roles]
  stage=ROOT/('delivery/Blender' if j else 'delivery/Before')/(shot+'.blend')
  assert all(v['blend_sha256']==hashlib.sha256(stage.read_bytes()).hexdigest() for v in entries),stage
  t='　   '.join(v['character']+('右臂' if v['side']=='R' else '左臂')+f"  {float(v['humerus_deg']):.2f}°" for v in entries)
  left=72+j*(wide+24)
  if j==1:draw.line((w//2,151,w//2,201),fill='#586068',width=2)
  label(left+(26 if j else 0),178,title0,size=35,color=accent)
  label(left+wide-(0 if j else 26),178,t,size=34,color=bone,anchor='rm')
  path=ROOT/('work/render' if j else 'work/versions/spring/plates')/shot/f'{shot}_{f:04d}.exr'
  lin=grade(shot,f,negative=path)
  x0,y0,d,l=box
  tile=cv.resize(lin[y0:y0+l,x0:x0+d],(wide,high),interpolation=cv.INTER_AREA)
  page.paste(Image.fromarray(np.rint(tile*255).clip(0,255).astype('uint8')),(left,225))
  del lin,tile
 label(72,high+281,copy,size=31,color=bone)
 label(w-72,high+281,'同机位局部　·　相对胸廓的上臂外展角',size=29,color=blue,anchor='rm')
 path=m/f'{shot}_{f:04d}.jpg'
 page.save(path,quality=96,subsampling=0,optimize=True,progressive=True)
 print(path)
for name in sys.argv[1:]:
 key,i=name.split('-')
 layout(key,int(i))

