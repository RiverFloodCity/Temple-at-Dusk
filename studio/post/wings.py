"""Native cadence and matching crop for movement studies. No time remapping."""
from pathlib import Path
import os,time,json,subprocess as sp,sys,re
ROOT=Path(__file__).resolve().parents[2]
old=ROOT/'work/versions/spring/media'
new=ROOT/'work/cut/master'
out=ROOT/'delivery/Review/Motion'
tmp=ROOT/'work/preview/run'
for p in (tmp,out):p.mkdir(exist_ok=True,parents=True)
def fx(path,flt,out):
 sp.run(['ffmpeg','-nostdin','-loglevel','error','-y','-threads','3','-i',path,'-filter_threads','2','-vf',flt,'-an','-c:v','libx264','-crf','14','-pix_fmt','yuv420p','-threads','3','-preset','veryfast','-movflags','+faststart','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',out],check=True)
def play(path):
 # Local clock-driven playback without taking over the desktop.
 r=time.monotonic()
 t=sp.run(['ffplay','-loglevel','info','-hide_banner','-threads','3','-filter_threads','2','-autoexit','-an','-sync','video','-noframedrop','-nostats','-vf','showinfo',path],env={**os.environ,'SDL_AUDIODRIVER':'dummy','SDL_VIDEODRIVER':'dummy','SDL_RENDER_DRIVER':'software'},capture_output=True,text=True)
 if t.returncode:raise RuntimeError(t.stderr[-400:])
 used=time.monotonic()-r
 seen=re.findall(r' n:\s*(\d+)\s+pts:\s*\d+\s+pts_time:([\d.]+)',t.stderr)
 if not seen:raise RuntimeError(t.stderr[-400:])
 assert [int(x[0]) for x in seen]==list(range(len(seen)))
 print(path.stem,'playback',round(used,3),'s',len(seen),'images',seen[-1],'end',flush=True)
 (tmp/(path.stem+'_clock.txt')).write_text(f'{used:.4f} s\n'+'\n'.join(f'{int(k)+1}  {t}' for k,t in seen)+'\n')
def pair(s,d):
 p=out/(s+'_AB.mp4')
 extra=',crop=1920:864:0:1152,scale=1200:540:flags=lanczos' if s=='S13' else ',scale=1600:900:flags=lanczos'
 args=['ffmpeg','-nostdin','-loglevel','error','-y','-filter_complex_threads','3']
 for y in [old,d]:args+=['-threads','2','-i',y/(s+'.mp4')]
 if s=='S13':x='crop=1920:864:0:1152,scale=1200:540:flags=lanczos'
 else:x='scale=1472:828:flags=lanczos'
 y='vstack=inputs=2' if s=='S13' else 'hstack=inputs=2'
 ff='[0:v]'+x+'[a];[1:v]'+x+'[b];[a][b]'+y+',setsar=1[v]'
 sp.run(args+['-filter_complex',ff,'-map','[v]','-an','-c:v','libx264','-crf','13','-preset','fast','-threads','4','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-pix_fmt','yuv420p','-movflags','+faststart',p],check=True)
 play(p)
if __name__=='__main__':
 for tag in sys.argv[1:]:
  if tag.endswith('.mp4'):play(Path(tag))
  elif tag.startswith('base'):
   s=tag[4:]
   p=tmp/(s+'_old.mp4')
   fx(old/(s+'.mp4'),('crop=1920:864:0:1152,scale=1200:540:flags=lanczos' if s=='S13' else 'scale=1536:864:flags=lanczos'),p)
   play(p)
  else:pair(tag,new)
