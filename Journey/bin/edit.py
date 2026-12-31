"""The exhibition print. Small contact negatives stay linear until this pass.
Usage: python bin/edit.py book roll filename [--stride 8] [--mix sound/file.wav]"""
import sys,os,math,subprocess,runpy,csv,json,argparse,hashlib
from pathlib import Path
from functools import lru_cache
import numpy as np,cv2 as cv
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from show import picture,rowset
def envelope(t,edge):
 k=max(0.,min(1.,t/edge))
 return k*k*(3-2*k)

@lru_cache(4)
def lettering(w):
 S=5
 W,H=w*S,w*S//2
 layout=Image.new('L',(W,H))
 out=ImageDraw.Draw(layout)
 def typeface(file,size):
  return ImageFont.truetype(str(file),round(size*W/768))
 def line(x,y,label,face,space):
  for l in label:
   out.text((round(W*x/768),round(W*y/768)),l,anchor='ls',font=face,fill=255)
   x+=face.getlength(l)*768/W+space
 serif=typeface('/usr/share/fonts/opentype/urw-base35/P052-Roman.otf',26.5)
 sans=typeface('/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf',10.3)
 line(51.48,262.,'THE JEDI TEMPLE',serif,3.45)
 line(53,289,'AN ARCHITECTURAL JOURNEY',sans,2.66)
 layout=layout.resize((w,w//2),Image.Resampling.LANCZOS)
 soft=layout.filter(ImageFilter.GaussianBlur(.0033*w))
 return [np.array(q,dtype='float32')[:,:,None]/255 for q in (layout,soft)]
def decorate(im,f,total,head=True):
 # Gates at the extreme ends only, leaving the edit points clean.
 f0=envelope(f,30)*envelope(total-f-1,54)
 a=envelope(f-21,23)*envelope(131-f,26) if head else 0
 if a>0:
  title,shadow=lettering(im.shape[1])
  im=im.astype('float32')*(1-shadow*a*.54)
  im+=title*a*(np.array([213.,239.,255.],dtype='float32')-im)
 if a>0 or f0<1:im=np.rint(im*f0).clip(0,255).astype('uint8')
 return im
def stamp(frame):
 s=frame//24
 return f'{s//60:02}:{s%60:02}.{round(frame%24/24*1000):03}'
def metadata(book,rows,path):
 name="The Jedi Temple — An Architectural Journey"
 lines=[';FFMETADATA1','title='+name,'comment=Architectural preview | Coruscant']
 tc=0
 for ch in dict.fromkeys(r['chapter']for r in rows):
  dur=sum(round(r['sec']*24)for r in rows if r['chapter']==ch)
  lines.extend(['[CHAPTER]','TIMEBASE=1/24','START='+str(tc),'END='+str(tc+dur),'title='+ch])
  tc+=dur
 path.write_text('\n'.join(lines)+'\n')
 with open('cut/'+book+'.csv','w',encoding='utf-8-sig') as f:
  cs=csv.writer(f);cs.writerow('编号 入点 出点 秒 建筑信息 景别 运镜 人物安排 焦距mm 起始标高m 终点标高m 场景 站点'.split())
  tc=0
  for r in rows:
   d=round(r['sec']*24)
   cs.writerow([r['id'],stamp(tc),stamp(tc+d),r['sec'],r['label'],r['scale'],r['move'],r['role'],r['mm'],r['p'][2],r.get('b',r['p'])[2],r['scene'],r['sketch']])
   tc+=d
 return tc
def cut():
 p=argparse.ArgumentParser()
 p.add_argument('book');p.add_argument('roll');p.add_argument('dest')
 p.add_argument('--stride',type=int,default=1);p.add_argument('--width',type=int,default=768)
 p.add_argument('--mix');p.add_argument('--clean',action='store_true')
 p.add_argument('--follow',action='store_true');p.add_argument('--check',action='store_true');p.add_argument('--cache',action='store_true')
 p.add_argument('--noise',default=0.,type=float);p.add_argument('--rate',default=16,type=int)
 a=p.parse_args()
 rows=list(rowset(a.book).values())
 meta=Path('cut/'+a.book+'.ffmetadata')
 total=metadata(a.book,rows,meta)
 clock=[]
 print(a.book,len(rows),total,format(total/24,'.2f'),flush=True)
 for r in rows:
  N=round(24*r['sec'])
  for j in range(0,N,a.stride):
   name=r['id']+'_%04d.exr'%j
   for roll in a.roll.split(','):
    src=Path('exposures',roll,name)
    if src.is_file():break
   if not src.is_file() and not a.follow:raise FileNotFoundError(name)
   clock.append((r,j,src,min(N-j,a.stride)))
 if a.check:return
 path=Path(a.dest); assert path.parent in [Path('cut'),Path('preview')]
 tmp=path.with_name('.pending-'+path.name)
 options=['ffmpeg','-hide_banner','-nostdin','-v','error','-y','-threads','2','-filter_threads','3','-f','rawvideo','-pix_fmt','bgr24','-s',f'{a.width}x{a.width//2}','-r','24','-i','pipe:0','-f','ffmetadata','-i',str(meta)]
 if a.mix:options+=['-i',str(a.mix),'-map','0:v','-map','2:a','-c:a','aac','-ar','48000','-b:a','256k']
 else:options+=['-map','0:v','-an']
 options+=['-map_metadata','1','-map_chapters','1','-vf','scale=out_color_matrix=bt709:in_range=full:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf',str(a.rate),'-threads','4','-g','48','-movflags','+faststart',str(tmp)]
 proc=subprocess.Popen(options,stdin=subprocess.PIPE)
 n=0
 try:
  for r,j,src,repeats in clock:
   if not j:print(stamp(n),r['id'],r['label'],flush=True)
   if a.follow:
    import time
    timer=time.monotonic()
    while not src.is_file():
     if time.monotonic()-timer>200:raise FileNotFoundError(src)
     time.sleep(.55)
   im=picture(src,r,j)
   if im.shape[1]!=a.width:
    assert im.shape[1]>a.width
    im=cv.resize(im,(a.width,a.width//2),interpolation=cv.INTER_AREA)
   if n>=150 and n+repeats<total-55:
    buf=im.tobytes()
    for _ in range(repeats):proc.stdin.write(buf)
   else:
    for d in range(repeats):proc.stdin.write(decorate(im,n+d,total,not a.clean).tobytes())
   n+=repeats
 finally:proc.stdin.close();rc=proc.wait()
 assert rc==0 and n==total
 tmp.replace(path)
 print('CUT',total,flush=True)
if __name__=='__main__':cut()
