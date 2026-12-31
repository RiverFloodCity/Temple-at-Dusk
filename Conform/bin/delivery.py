"""Two synchronised 24 fps preview prints. The original full-height image
is fed to both encoders in a single pass. A review band goes below the gate."""
from print import *
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
import argparse,subprocess as sp,time
OUT=Path('media')
sound=Path('sound/Temple_III_Ambience.wav')
clean=OUT/'Temple_III_Preview.mp4';marked=OUT/'Temple_III_Review.mp4'
@lru_cache(maxsize=1)
def typefaces():
 return (ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf',21),
         ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Medium.ttc',18,index=2),
         ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',17),
         ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf',21))
@lru_cache(maxsize=27)
def slug(k):
 bold,han,mono,clock=typefaces()
 r=shots[k]
 im=Image.new('RGB',(768,64),(14,18,23));draw=ImageDraw.Draw(im)
 draw.line((0,0,768,0),fill=(70,67,60))
 draw.text((17,32),r['num'],font=bold,anchor='lm',fill=(241,196,130))
 draw.text((77,32),k,font=mono,anchor='lm',fill=(158,179,193))
 draw.text((132,32),r['label'],font=han,anchor='lm',fill=(229,231,229))
 draw.text((357,32),'F',font=mono,anchor='lm',fill=(162,181,193))
 draw.text((488,32),' / %03d'%r['frames'],font=mono,anchor='rm',fill=(162,181,193))
 draw.text((558,32),'TC',font=mono,anchor='lm',fill=(194,169,125))
 for x in [324,527]:draw.line((x,21,x,43),fill=(57,64,73))
 return im
def band(k,j,f):
 bold,han,mono,clock=typefaces()
 im=slug(k).copy();draw=ImageDraw.Draw(im)
 draw.text((378,32),'%03d'%(j+1),font=mono,anchor='lm',fill=(239,237,231))
 draw.text((749,32),tc(f),font=clock,anchor='rm',fill=(240,233,219))
 return cv.cvtColor(np.asarray(im),cv.COLOR_RGB2BGR)
def chapters(keys):
 out=Path('cut/Index.ffmeta')
 lines=[';FFMETADATA1','title=塔影将暮  /  III','comment=Camera review · 24 fps']
 frames=[];a=0
 for k in keys:
  frames.append(a)
  r=shots[k];e=a+r['frames']
  lines.extend(['[CHAPTER]','TIMEBASE=1/24','START='+str(a),'END='+str(e),'title='+r['num']+'   '+k+'   '+r['label']]);a=e
 out.write_text('\n'.join(lines)+'\n')
 return out,frames,a
def encoder(dest,review,marks,ins,total,wav):
 cmd=['ffmpeg','-nostdin','-v','error','-hide_banner','-y','-threads','2','-filter_threads','2',
      '-f','rawvideo','-pix_fmt','bgr24','-s','768x'+str(432+64*review),'-r','24','-i','pipe:0',
      '-i',str(wav),'-f','ffmetadata','-i',str(marks),
      '-map','0:v','-map','1:a','-map_metadata','2','-map_chapters','2' if review else '-1',
      '-metadata','title=塔影将暮  /  III · '+('审片' if review else '预演'),'-metadata','comment=Coruscant · 24 fps',
      '-t',str(total/24),'-vf','scale=out_color_matrix=bt709:in_range=full:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p',
      '-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-preset','fast','-crf','14','-threads','3','-g','48',
      '-force_key_frames',','.join(str(f/24.)for f in ins),'-c:a','aac','-ar','48000','-b:a','256k','-movflags','+faststart',str(dest)]
 return sp.Popen(cmd,stdin=sp.PIPE)
def edit(trial=False,follow=False):
 keys=order[:2] if trial else order
 dst=[Path('cache/demo.mp4'),Path('cache/timer.mp4')] if trial else [clean,marked]
 temp=[p.with_name('.work-'+p.name) for p in dst]
 marks,ins,total=chapters(keys);n=0
 enc=[encoder(p,bool(i),marks,ins,total,sound)for i,p in enumerate(temp)]
 try:
  for k in keys:
   ident=name(k)
   print(tc(n),ident,k,shots[k]['label'],flush=True)
   for j in range(shots[k]['frames']):
    dest=Path('frames')/(ident+'_%04d.exr'%j)
    if follow:
     t=time.monotonic()
     while not dest.exists():
      if time.monotonic()-t>140:raise RuntimeError(dest)
      time.sleep(.7)
    buf=pic(k,j).tobytes()
    enc[0].stdin.write(buf)
    enc[1].stdin.write(buf);enc[1].stdin.write(band(k,j,n).tobytes())
    n+=1
 finally:
  for p in enc:p.stdin.close()
  codes=[p.wait()for p in enc]
 assert n==total and not any(codes),(n,total,codes)
 for i,p in enumerate(temp):p.replace(dst[i])
 print('COMPLETE',n,n/24.,flush=True)
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('--follow',action='store_true');parser.add_argument('--trial',action='store_true')
 a=parser.parse_args()
 edit(a.trial,a.follow)

