"""Synchronized toe detail. Two 1.5 second tests in parallel at native rate.
Inputs are qa/toeplates.py renders and the contact CSV equivalents produced
by qa/stance.py. Frames are never retimed. No clean-plate compositing.
"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,subprocess as sp,argparse
from functools import lru_cache
from wings import ROOT,out,tmp,play
directory=ROOT/'work/preview/mezzanine'
labels=['normal','lift']
marks={20:'level3',21:'railC',26:'level3'}
plates=ROOT/'work/audit/stance'
@lru_cache(None)
def ground(k,i):
 path=plates/('S%d%s.json'%(i,marks[i] if k=='normal' else 'shuffle'))
 records=json.loads(path.read_text())['details']
 data=records['Vela.L' if i==26 else 'Eran.L']
 return [max(0.,v[1]) for v in data]

@lru_cache(None)
def f(size,serif=False):
 return ImageFont.truetype('/usr/share/fonts/opentype/noto/Noto'+('Serif' if serif else 'Sans')+'CJK-Regular.ttc',size,index=2)
W,H=1696,1008
cream='#f5efdf';fawn='#deae6d';pale='#b5c7cb';ocean='#91c3ce'
def image(t):
 p=Image.new('RGB',(W,H),'#101419')
 d=ImageDraw.Draw(p)
 def mark(x,y,s,size=24,fill=cream,align='lm',serif=False):d.text((x,y),s,font=f(size,serif),anchor=align,fill=fill)
 mark(32,44,'起步',39,serif=True)
 mark(146,44,'左脚离地高度',24,pale)
 mark(831,44,'原动作',27,fawn,'rm')
 mark(865,44,'调整后',27,ocean)
 mark(W-32,44,'地面刻线相隔 5 厘米     /     24 帧每秒',22,pale,'rm')
 for row in (0,1):
  y0=83+row*455
  tag=21 if row==0 else 26
  if not row:i,u,role=(20,156+t,'安纳金') if t<=12 else (21,t-12,'安纳金')
  else:i,u,role=26,10+t,'帕德梅'
  for col,k in enumerate(labels):
   x=32+832*col
   a=Image.open(directory/k/('S%d_%04d.png'%(tag,t))).convert('RGB')
   assert a.size==(800,384)
   p.paste(a,(x,y0))
   value=ground(k,i)[u-1]
   y=y0+414
   hue=ocean if col else fawn
   mark(x,y,role,23)
   mark(x+111,y,'S%d   /   %03d'%(i,u),20,pale)
   a,b=x+312,x+627
   d.line((a,y,b,y),fill='#343d47',width=3)
   d.line((a,y,min(b,a+value*(b-a)/20.),y),fill=hue,width=6)
   mark(x+800,y,'%5.2f  mm'%value,24,hue,'rm')
 return p
def make(dest):
 temp=dest.with_suffix('.new.mp4')
 cmd=['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pixel_format','rgb24','-framerate','24',
      '-s',f'{W}x{H}','-i','pipe:0','-filter_threads','1','-vf','scale=out_color_matrix=bt709,format=yuv420p',
      '-an','-c:v','libx264','-preset','fast','-crf','11','-threads','3','-colorspace','bt709','-color_trc','bt709',
      '-color_primaries','bt709','-movflags','+faststart',str(temp)]
 with sp.Popen(cmd,stdin=sp.PIPE) as mux:
  for t in range(1,37):
   p=image(t)
   if t==15:p.save(tmp/'heel15.png')
   mux.stdin.write(p.tobytes())
  mux.stdin.close()
 assert not mux.returncode
 temp.replace(dest)
 play(dest)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--publish',action='store_true')
 p.add_argument('--still',type=int)
 a=p.parse_args()
 if a.still:image(a.still).save(tmp/'heel15.png')
 else:make((out if a.publish else tmp)/'Starts_AB.mp4')

