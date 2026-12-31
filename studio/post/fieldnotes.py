"""Hand and Wing. A 54-second comparison reel made from the finished shots,
the saved 24 fps trials, and the two original environmental mixes.
From the root of the portable edition run
    .venv/bin/python studio/post/fieldnotes.py
The result goes into work/preview/FieldNotes. No project files are changed.
"""
from pathlib import Path
from functools import lru_cache
import argparse,csv,json,subprocess as sp,os,hashlib,sys,math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import soundfile as sf
ROOT=Path(__file__).resolve().parents[2]
FILM=ROOT/'delivery/Film'
R=ROOT/'delivery/Review'
M=R/'Motion'
G=R/'Architecture/Survey'
D=ROOT/'delivery/Documentation/Ledger'
U=ROOT/'work/preview/FieldNotes'
U.mkdir(parents=True,exist_ok=True)
L=U/'layout'
SIZE=(1920,1080)
PAPER='#F5EBDD';PALE='#CBC7C3';HONEY='#F1C588';AMBER='#CF9A58'
SLATE='#93B6CD';LEAD='#91A0A6';HAIR='#504940';INK='#10151D'
FACE=int(os.getenv('TEMPLE_CJK_FACE','2'))
base=Path('/usr/share/fonts')
FONTS={
 'title':(os.getenv('TEMPLE_SERIF',base/'opentype/noto/NotoSerifCJK-SemiBold.ttc'),FACE),
 'heavy':(os.getenv('TEMPLE_BOLD',base/'truetype/dejavu/DejaVuSansMono-Bold.ttf'),0),
 'time':(os.getenv('TEMPLE_MONO',base/'truetype/dejavu/DejaVuSansMono.ttf'),0),
 'text':(os.getenv('TEMPLE_CJK',base/'opentype/noto/NotoSansCJK-Medium.ttc'),FACE)}
@lru_cache(None)
def font(name,size):
 path,idx=FONTS[name]
 return ImageFont.truetype(str(path),int(size),index=idx)
def word(d,x,y,s,size,c=PAPER,style='text',anchor='lm'):
 d.text((x,y),s,font=font(style,size),fill=c,anchor=anchor)
def rule(d,x,y,x2,c=HAIR,w=1):
 d.line((x,y,x2,y),fill=c,width=w)
def temple(d,x,y,k=1.,c=HONEY):
 # Same five-tower silhouette used on the screening page.
 def line(seq,w=2):
  d.line([(round(x+a*k),round(y+b*k)) for a,b in seq],fill=c,width=w,joint='curve')
 line([(1,36),(9,25),(45,25),(53,36),(1,36)])
 for a,h in zip((13,20,27,34,41),(10,8,2,8,10)):line([(a,22),(a,h)])
 line([(23,7),(27,0),(31,7),(27,13),(23,7)])
def curve(z):
 z=np.clip(z,0.,1.)
 return z*z*(3.-2.*z)
def scale(im,w,h):
 if im.size==(w,h):return im
 return im.resize((w,h),Image.Resampling.LANCZOS)
def filetag(f):
 with f.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
STEPS=[
 ('highway',70),('S06',144),('turn',60),('Eran',72),('yield',60),('Oren',72),
 ('S13',144),('Sora',72),('Kei',72),('Ivory',60),('S24',72),('Kite',62),
 ('courier',72),('aerie',72),('deck',192)]
SIDES={
 'Eran':('S06','安纳金','护腕绕过腰带，接着向后摆。',73),
 'Oren':('S06','欧比旺','左手抬起时，右臂继续随脚步摆动。',73),
 'Sora':('S13','卢米娜拉','顺着袖口找手腕，留意它和髋部的距离。',73),
 'Kei':('S13','浅衣幼徒','手臂更短，落脚也更快。',73),
 'Ivory':('S24','白甲士兵','收短腋下的甲片，给肘部留出空间。',122),
 'Kite':('S24','登上舷梯','试拍时移开了扶手，便于看清靴底。',1)}
PLATES={
 'courier':('S24_courier_0176.png','Nu 级穿梭机','北坪','机翼向上折起，舷梯从机头放下。'),
 'aerie':('S02_aerie_0088.png','T-6 穿梭机','上层泊位','翼面转到水平，座舱仍然朝上。')}
AB={'S06':(2944,828),'S13':(1200,1080),'S24':(896,1008)}
FMT={**AB,'Eran':(1792,896),'Oren':(1792,896),'Sora':(1792,896),'Kei':(1792,896),
     'Kite':(744,372),'Ivory':(1248,624)}
N=sum(n for k,n in STEPS)
assert N==54*24 and len(dict(STEPS))==len(STEPS)
with (D/'Shots.csv').open(encoding='utf-8-sig') as f:
 starts={r['镜号']:int(r['首帧含'])-1 for r in csv.DictReader(f)}
with (M/'Tracks.csv').open(encoding='utf-8-sig') as f:
 TRACKS=list(csv.DictReader(f))
def measure(key,actor,arm):
 out=[]
 for label in ('before','print'):
  g=sorted((int(a['frame']),float(a['humerus_deg'])) for a in TRACKS if
     (a['shot'],a['performer'],a['side'],a['edition'])==(key,actor,arm,label))
  assert [n for n,v in g]==list(range(1,145))
  out.append([v for n,v in g])
 return np.array(out)
def picture(k,args):
 if args.layout and k in AB:return L/(k+'_AB.mp4')
 if k in FMT:return M/(k+'_AB.mp4')
 if k in PLATES:return G/PLATES[k][0]
 if k in ('turn','yield'):return picture('S06',args)
 shot='S01' if k=='highway' else 'S24'
 if args.layout and k=='deck':return L/'S24.mp4'
 if args.reels or args.layout:return ROOT/'work/cut/master'/(shot+'.mp4')
 return FILM/'Temple_at_Dusk_UHD.mp4'
def source(k,args,count,skip=0):
 # All cuts use integer offsets. Seek only in the requested original, never
 # in an encoded side-by-side copy. Avoid any resampling of the frame clock.
 p=picture(k,args)
 ink=FMT.get(k,SIZE)
 ff=['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-threads','2','-filter_threads','2']
 if k in ('deck','highway'):
  whole=p.name=='Temple_at_Dusk_UHD.mp4'
  tag='S01' if k=='highway' else 'S24'
  f0=(starts[tag] if whole else 0)+(45 if k=='highway' else 0)+skip
  ff+=['-ss',f'{f0/24:.10f}']
 elif skip:ff+=['-ss',f'{skip/24:.10f}']
 ff+=['-i',str(p),'-map','0:v:0','-an','-sn','-vf',f'scale={ink[0]}:{ink[1]}:flags=lanczos+accurate_rnd+full_chroma_int:in_color_matrix=bt709:out_range=full,format=rgb24','-frames:v',str(count),'-f','rawvideo','pipe:1']
 with sp.Popen(ff,stdout=sp.PIPE,bufsize=1024*1024) as proc:
  for i in range(count):
   block=proc.stdout.read(ink[0]*ink[1]*3)
   if len(block)!=ink[0]*ink[1]*3:raise IOError(f'Short frame in {k} {i} {p}')
   yield Image.frombytes('RGB',ink,block)
  if proc.stdout.read(1) or proc.wait():raise IOError(p)
def pair(im,k):
 w,h=im.size
 if k in ('S13','S24'):return im.crop((0,0,w,h//2)),im.crop((0,h//2,w,h))
 return im.crop((0,0,w//2,h)),im.crop((w//2,0,w,h))
def rag():
 return Image.new('RGB',SIZE,INK)
def head(im,shot,title,hint):
 d=ImageDraw.Draw(im)
 word(d,50,53,shot,29,HONEY,'heavy')
 rule(d,49,87,108,AMBER,3)
 word(d,141,65,title,54,PAPER,'title')
 word(d,1870,64,hint,34,PALE,'text','rm')
 return d
def legends(d,y,txt=('前版','修订'),xs=(487,1433),sz=34):
 for x,s,c in zip(xs,txt,(SLATE,HONEY)):
  word(d,x,y,s,sz,c,'text','mm')
def tick(m,n):
 return f'{m:03d} / {n:03d}'
def twin(im,k):
 return tuple(scale(x,910,512) for x in pair(im,k))
def paste_two(back,imgs,top):
 for a,b in zip((492,1428),imgs):back.paste(b,(a-b.width//2,top))
def main_plate(k):
 im=rag()
 garden=k=='S13'
 d=head(im,k,'树庭' if garden else '高厅侧廊','沿着宽袖看手腕的去向' if garden else '先看安纳金的护腕，再看欧比旺的左手')
 legends(d,154,xs=(492,1428))
 actor,caption=('Sora','卢米娜拉') if garden else ('Eran','安纳金')
 numbers=measure(k,actor,'R')
 word(d,56,810,caption,46,PAPER,'title')
 word(d,58,874,'右上臂外展角',32,PALE)
 word(d,58,948,'镜内帧号',25,LEAD)
 x=np.linspace(550,1859,144)
 low=min(0,math.floor(numbers.min()/10)*10)
 high=max(40,math.ceil(numbers.max()/10)*10)
 def y(a):return 927-(a-low)/(high-low)*175
 for h in (low,(low+high)/2,high):
  word(d,526,int(y(h)),f'{int(h)}°',23,LEAD,'time','rm')
  rule(d,550,int(y(h)),1859,'#33404A')
 for i in (1,25,49,73,97,121,144):
  word(d,round(x[i-1]),965,str(i),23,LEAD,'time','mm')
 for v,c in zip(numbers,(SLATE,HONEY)):
  points=list(zip(x,y(v)))
  d.line(points,fill=c,width=3,joint='curve')
 return im,x,y(numbers),numbers
def tracking(k,i,pages,a):
 back,x,y,angles=a
 im=back.copy();d=ImageDraw.Draw(im)
 if k=='S06':chips=tuple(scale(j,920,518) for j in pages)
 else:chips=tuple(scale(j,920,414) for j in pages)
 paste_two(im,chips,440-chips[0].height//2)
 x0=int(x[i])
 d.line((x0,739,x0,938),fill=PALE,width=2)
 for idx,c in enumerate((SLATE,HONEY)):
  y0=int(y[idx,i])
  d.ellipse((x0-9,y0-9,x0+9,y0+9),outline=c,fill=INK,width=4)
 word(d,196,948,f'{i+1:03d}',30,PAPER,'time')
 word(d,56,1023,'前版',26,SLATE)
 word(d,144,1023,'修订',26,HONEY)
 word(d,1870,1023,'动作试拍   /   同机位   /   24 帧',26,LEAD,'text','rm')
 return im

def point(k,args):
 first=k=='turn'
 frame=103 if first else 132
 label='安纳金' if first else '欧比旺'
 name,arm=('Eran','R') if first else ('Oren','L')
 v=measure('S06',name,arm)[:,frame-1]
 p,=list(source('S06',args,1,frame-1))
 images=pair(p,'S06')
 left=0 if first else 46
 out=rag()
 d=head(out,'S06',label+('的右上臂' if first else '的左上臂'),f'定格   /   第 {frame} 帧     {(frame-1)/24:.2f} 秒')
 # Both stills use the same pixels and camera framing for comparison.
 for j,(a,b) in enumerate(zip(images,(31,972))):
  out.paste(a.crop((left,0,left+917,828)),(b,135))
  col=(SLATE,HONEY)[j]
  word(d,b+458,1014,('前版' if not j else '修订')+f'　　外展  {v[j]:.1f}°',39,col,'text','mm')
 return out
def side_plate(k):
 s,title,line,f=SIDES[k]
 out=rag()
 d=head(out,s,title,line)
 size={'Kite':620,'Ivory':786}.get(k,836)
 space=36 if size>800 else 40
 start=(1920-size*2-space)//2
 y=142 if size>800 else (153 if size>710 else 178)
 centers=(start+size//2,start+size*3//2+space)
 if k=='Ivory':prior='初次收肘'
 elif k=='Kite':prior='登梯初试'
 else:prior='前版'
 legends(d,y+size+51,(prior,'修订'),centers,34)
 if k=='Kite':
  rule(d,327,938,1593)
  with (M/'Boarding.csv').open(encoding='utf-8-sig') as f:
   for mark in csv.DictReader(f):
    num=int(mark['first_sample_supported'])
    if num>62:continue
    x=327+round((num-1)/61*1266)
    d.line((x,923,x,952),fill=LEAD,width=2)
    word(d,x,992,('左脚' if mark['boot']=='L' else '右脚')+'   '+mark['riser']+' 级',30,PALE,'text','mm')
 return out,start,y,space,size
def side(k,p,setup,local):
 card,x,y,space,w=setup
 out=card.copy()
 for i,chip in enumerate(pair(p,k)):
  out.paste(scale(chip,w,w),(x+(w+space)*i,y))
 if k=='Kite':
  d=ImageDraw.Draw(out)
  t=327+round(local/61*1266)
  rule(d,327,938,t,HONEY,3)
  d.ellipse((t-10,928,t+10,948),fill=HONEY)
  word(d,1794,938,f'{local+1:02d}',31,HONEY,'time','rm')
 return out
def ship_card():
 im=rag()
 d=head(im,'S24','返航平台','改装试拍　 /　 机位后退，露出折翼和舷梯')
 legends(d,182,('早期机位','改装试拍'),(492,1428))
 for j,(a,caption) in enumerate((('早期模型','侧舱门与外露风扇'),('Nu 级穿梭机','从机头登船'))):
  x=(492,1428)[j]
  word(d,x,849,a,48,(SLATE,HONEY)[j],'title','mm')
  word(d,x,937,caption,34,PALE,'text','mm')
 return im
def fleet(p,card):
 out=card.copy()
 paste_two(out,twin(p,'S24'),235)
 return out
def shade(direction):
 def row(length,begin,end,amount):return np.uint8(np.round(255*amount*curve((np.arange(length)-begin)/(end-begin))))
 if direction=='back':return Image.fromarray(row(1080,395,1080,.805)[:,None]).resize(SIZE)
 return Image.fromarray(row(1920,1100,25,.828)[None,:]).resize(SIZE)
def ship_photo(k):
 f,tag,seat,line=PLATES[k]
 with Image.open(G/f) as photo:
  out=scale(photo.convert('RGB'),*SIZE).copy()
 out.paste(Image.new('RGB',SIZE,'#070d16'),mask=shade('back'))
 d=ImageDraw.Draw(out)
 word(d,86,816,seat,33,HONEY)
 word(d,81,925,tag,82,PAPER,'title')
 # Set captions at the baseline of the model name.
 word(d,1832,945,line,36,PAPER,'text','rm')
 return out
def titleplate():
 dark=Image.new('RGBA',SIZE,'#08111B')
 dark.putalpha(shade('back'))
 d=ImageDraw.Draw(dark)
 temple(d,101,702,1.38)
 word(d,205,727,'塔 影 将 暮     /     动 作 试 拍',32,HONEY)
 rule(d,100,787,727,HONEY,2)
 word(d,91,906,'摆臂与登船',101,PAPER,'title')
 return dark
def title(v,i,card):
 out=Image.alpha_composite(v.convert('RGBA'),card).convert('RGB')
 return Image.blend(rag(),out,float(curve((i+1)/11.))) if i<11 else out
def scene(k,args,j=None):
 n=dict(STEPS)[k]
 if k in ('turn','yield',*PLATES.keys()):
  im=point(k,args) if k not in PLATES else ship_photo(k)
  for _ in range(n if j is None else 1):yield im
  return
 if k in ('S06','S13'):card=main_plate(k)
 if k in SIDES:card=side_plate(k)
 if k=='S24':card=ship_card()
 if k=='highway':card=titleplate()
 for i,p in enumerate(source(k,args,n if j is None else 1,j or 0),j or 0):
  if k=='highway':out=title(p,i,card)
  elif k in ('S06','S13'):out=tracking(k,i,pair(p,k),card)
  elif k in SIDES:out=side(k,p,card,i)
  elif k=='S24':out=fleet(p,card)
  elif k=='deck':out=p if i<n-18 else Image.blend(p,rag(),float(curve((i-(n-18))/17.)))
  else:raise KeyError(k)
  yield out
def proof(args):
 for k,n in STEPS:
  index=109 if k in ('S06','S13') else (12 if k=='S24' else n//2)
  out,=list(scene(k,args,index))
  out.save(U/((('layout_' if args.layout else 'card_')+k)+'.jpg'),quality=94,subsampling=0)
  print('Plate',k,index+1,flush=True)

def marks():
 start=0
 for k,n in STEPS:
  yield k,start,n
  start+=n
def soundtrack(dest):
 # Two of our room beds under the stills and side takes, no score.
 # Cut the display shots on the same samples as the film. Adjacent takes
 # contribute their room tone at each edit while the central event stays put.
 main=FILM/'Temple_at_Dusk_Soundscape.wav'
 walk=FILM/'NorthLight.wav'
 table={k:a for k,a,_ in marks()}
 cues=[
 ('highway',main,starts['S01']+45,0.),
 ('S06',main,starts['S06'],0.),
 ('turn',walk,1958-1,-1.75),
 ('S13',main,starts['S13'],0.),
 ('Sora',main,starts['S12']+12,-3.65),
 ('Ivory',walk,22-1,-1.91),
 ('deck',main,starts['S24'],0.)]
 out=np.zeros((N*2000,2),'f')
 for j,(key,file,origin,volume) in enumerate(cues):
  a=table[key]*2000
  z=table[cues[j+1][0]]*2000 if j<len(cues)-1 else N*2000
  pad=6200
  lo=max(0,a-pad)
  hi=min(z+pad,len(out))
  samples,sr=sf.read(file,dtype='float32',start=origin*2000+lo-a,frames=hi-lo)
  assert sr==48000 and samples.shape==(hi-lo,2)
  t=np.arange(lo,hi)
  left=curve((t-lo)/(2*pad if a else 22400))
  right=curve((hi-1-t)/(2*pad if z!=len(out) else 42800))
  gain=10**(volume/20.)*np.sqrt(left*right)
  out[lo:hi]+=samples*gain[:,None]
 realpeak=float(np.max(abs(out)))
 if realpeak>.747:out*=.747/realpeak
 assert np.isfinite(out).all()
 sf.write(dest,out,48000,'PCM_24')
 print('Samples',len(out),'max',abs(out).max(),flush=True)
def book(title,filename):
 lines=[';FFMETADATA1','title='+title]
 sections={'highway':'塔影将暮','S06':'高厅侧廊','turn':'安纳金的右臂','yield':'欧比旺的左臂','S13':'树庭',
  'Sora':'宽袖与短步','Ivory':'白甲士兵','S24':'返航平台','Kite':'登船','courier':'两种翼位','deck':'正片节选'}
 pos=[(a,k) for k,a,_ in marks() if k in sections]
 for j,(a,k) in enumerate(pos):
  b=pos[j+1][0] if j<len(pos)-1 else N
  lines+=['[CHAPTER]','TIMEBASE=1/24',f'START={a}',f'END={b}','title='+sections[k]]
 filename.write_text('\n'.join(lines)+'\n',encoding='utf-8')
 return pos
def check(file,chapters):
 raw=sp.check_output(['ffprobe','-v','error','-threads','2','-count_frames','-of','json','-show_streams','-show_chapters',file])
 item=json.loads(raw)
 v,=[s for s in item['streams'] if s['codec_type']=='video']
 a,=[s for s in item['streams'] if s['codec_type']=='audio']
 assert [v[k] for k in ['codec_name','pix_fmt','width','height','nb_read_frames','avg_frame_rate','color_space','color_primaries','color_transfer']]==['h264','yuv420p',*SIZE,str(N),'24/1','bt709','bt709','bt709']
 assert int(a['sample_rate'])==48000 and a['channels']==2 and a['codec_name']=='aac'
 assert all(abs(float(s['duration'])-N/24)<.01 and float(s['start_time'])==0. for s in (a,v))
 assert [round(float(x['start_time'])*24) for x in item['chapters']]==[i for i,k in chapters]
 return dict(fps=24,frames=N,channels=a['channels'],duration=N/24,sha256=filetag(file))
def evidence(args):
 # Check timing, especially the two held views and the phase of the soldiers on the stairs.
 manifest={}
 for name,count in STEPS:
  if name in FMT:
   file=picture(name,args)
   v=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-of','json','-show_streams',file]))['streams'][0]
   assert [v[k] for k in ('width','height','avg_frame_rate','nb_frames')]==[*FMT[name],'24/1',str(count)],(name,v)
  if name in PLATES:file=G/PLATES[name][0]
  if name in FMT or name in PLATES:manifest[str(file.relative_to(ROOT))]=filetag(file)
 for p in [M/'Tracks.csv',M/'Boarding.csv',FILM/'Temple_at_Dusk_Soundscape.wav',FILM/'NorthLight.wav']:
  manifest[str(p.relative_to(ROOT))]=filetag(p)
 return manifest
def print_show(args):
 if args.publish:assert not args.layout
 series=evidence(args)
 prefix='Layout' if args.layout else 'FieldNotes'
 audio=U/(prefix+'.wav');soundtrack(audio)
 cuts=book('塔影将暮  /  摆臂与登船',U/(prefix+'.ffmeta'))
 target=R/'Temple_at_Dusk_FieldNotes.mp4' if args.publish else U/(prefix+'.mp4')
 tmp=U/(prefix+'_new.mp4')
 flags=['ffmpeg','-y','-nostdin','-nostats','-loglevel','error','-filter_threads','2','-threads','2',
  '-f','rawvideo','-video_size','1920x1080','-pixel_format','rgb24','-framerate','24','-i','pipe:0',
  '-i',audio,'-f','ffmetadata','-i',U/(prefix+'.ffmeta'),'-map','0:v','-map','1:a','-map_metadata','2','-map_chapters','2',
  '-vf','scale=out_color_matrix=bt709:in_range=full:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p',
  '-c:v','libx264','-threads','3','-preset','fast' if args.layout else 'slow','-crf','15.8' if args.layout else '13.5',
  '-pix_fmt','yuv420p','-x264-params','aq-mode=3:aq-strength=0.83:deblock=-1,-1','-g','72',
  '-force_key_frames',','.join(f'{s/24.:.8f}' for k,s,_ in marks()),
  '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-color_range','tv',
  '-c:a','aac','-b:a','320k','-ar','48000','-ac','2','-video_track_timescale','24000','-movflags','+faststart',tmp]
 with sp.Popen(flags,stdin=sp.PIPE,bufsize=4*1024**2) as proc:
  had=0
  for k,pos,n in marks():
   print(k,pos+1,'to',pos+n,flush=True)
   assert pos==had
   for im in scene(k,args):
    assert im.mode=='RGB' and im.size==SIZE
    if proc.stdin.write(im.tobytes())!=1920*1080*3:raise IOError(k)
    had+=1
   assert had==pos+n
  proc.stdin.close()
  if proc.wait()!=0:raise RuntimeError('Encoding failed')
 info=check(tmp,cuts)
 print(tmp,info,flush=True)
 record=dict(video=info,reference=series,shots=[dict(view=k,first=s+1,last=s+n) for k,s,n in marks()])
 out=D/'FieldNotes.json' if args.publish else U/(prefix+'.json')
 tmp.replace(target)
 out.write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 mode=parser.add_mutually_exclusive_group()
 mode.add_argument('--layout',action='store_true',help='Internal format checks with workshop proxies')
 mode.add_argument('--reels',action='store_true',help='Use the UHD reels before the final conform')
 parser.add_argument('--proof',action='store_true',help='One unencoded frame of each setup')
 parser.add_argument('--publish',action='store_true',help='Update the screening copy')
 opt=parser.parse_args()
 if opt.proof:proof(opt)
 else:print_show(opt)

