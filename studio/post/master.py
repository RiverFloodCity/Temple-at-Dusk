"""Assemble the verified reels. There are no graphics on the film itself.
Review type, the footage counter and the shot progress rule are in a separate gutter.
"""
from cut import *
import markers
from PIL import Image,ImageDraw,ImageFont

DST=ROOT/'delivery'
master=DST/'Film/Temple_at_Dusk_UHD.mp4'
hd=DST/'Film/Temple_at_Dusk_HD.mp4'
review=DST/'Review/Temple_at_Dusk_TC.mp4'
audio=DST/'Film/Temple_at_Dusk_Soundscape.wav'
dailies=ROOT/'work/cut/Dailies.mp4'
title='塔影将暮  •  Temple at Dusk'
BASE=['ffmpeg','-y','-nostdin','-hide_banner','-loglevel','error','-threads','3','-filter_threads','2','-filter_complex_threads','2']
TAG=['-movflags','+faststart','-video_track_timescale','24000','-metadata','title='+title]
REC709='-color_range tv -color_primaries bt709 -color_trc bt709 -colorspace bt709 -chroma_sample_location left'.split()
def finish(tmp,out,N,w,h,vcodec,pix,aud):
 info=check(tmp,N,w,h,vcodec,pix)
 if aud:
  a=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','a:0','-show_streams','-of','json',str(tmp)]))['streams'][0]
  if a['codec_name']!='aac' or a['channels']!=2 or a['sample_rate']!='48000' or abs(float(a['duration'])-N/24)>.022:raise ValueError(str(a)[:1200])
  info['audio']={k:a.get(k) for k in ('codec_name','sample_rate','channels','bit_rate','duration','start_time')}
 if N==frames and out in (master,hd,review):
  info['navigation']=markers.probe(tmp,chapters=out==review,extra=out!=master)
 tmp.replace(out)
 print('VERIFIED',out,info,flush=True)
 return info
def check_config(p):
 t=subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=extradata_hash','-show_data_hash','sha256','-of','csv=p=0',str(p)],text=True)
 return t.strip()
def concat(low=False,silent=False,selection=None,folder=None):
 full=not low
 out=master if full else dailies
 reel=folder or ROOT/'work/cut'/('master' if full else 'daily')
 if selection or folder:
  out=reel/'playoff.mp4'
  if selection:silent=True
 ids=selection or list(shots)
 n=sum(shots[s] for s in ids)
 w,h,vc,pix=(3840,2160,'hevc','yuv420p10le') if full else (896,504,'h264','yuv420p')
 spec=reel/'edit.ffconcat'
 configs=set()
 lines=['ffconcat version 1.0']
 for s in ids:
  p=reel/(s+'.mp4')
  stats=check(p,shots[s],w,h,vc,pix,decode=False)
  if stats['color_space']!='bt709':raise RuntimeError(stats)
  configs.add(check_config(p));lines.append('file '+p.name)
  lines.append('duration %.9f'%(shots[s]/24.))
 if len(configs)>1:raise ValueError('Incompatible parameter sets '+str(configs))
 spec.write_text('\n'.join(lines)+'\n',encoding='ascii')
 out.parent.mkdir(exist_ok=True,parents=True)
 tmp=out.with_name('.tmp_'+out.name)
 cmd=BASE+['-f','concat','-safe','1','-i',str(spec)]
 if not silent:cmd+=['-i',str(audio)]
 cmd+=['-map','0:v:0','-c:v','copy','-tag:v','hvc1' if full else 'avc1']
 if not silent:cmd+=['-map','1:a:0','-c:a','aac','-b:a','320k','-ar','48000','-ac','2','-metadata:s:a:0','language=und','-metadata:s:a:0','title=Environment • Stereo']
 cmd+=['-map_chapters','-1','-sn','-dn']+TAG+[str(tmp)]
 subprocess.run(cmd,check=True)
 return finish(tmp,out,n,w,h,vc,pix,not silent)
def recode(burn=False,inpath=None,output=None,excerpt=0):
 src=inpath or master
 dst=output or (review if burn else hd)
 if excerpt and not output:raise ValueError('Sample needs an output path')
 dst.parent.mkdir(exist_ok=True,parents=True)
 tmp=dst.with_name('.tmp_'+dst.name)
 cmd=BASE+['-i',str(src)]
 count=excerpt or frames
 if burn:
  # Fit the complete, exact 16:9 image in a 16:9 review raster. Neither mask
  # nor burn-in touches any source pixel.
  cmd+='-f rawvideo -pix_fmt rgb24 -s:v 1920x72 -r 24 -i pipe:0'.split()
  if not excerpt:
   cmd+=['-f','ffmetadata','-i',str(markers.metadata()),'-map_chapters','2']
  filt=('[0:v]zscale=w=1792:h=1008:f=spline36:d=error_diffusion:r=limited,format=yuv420p,pad=1920:1008:64:0:color=0x0a1016,setsar=1[image];'
        '[1:v]format=gbrp,zscale=min=gbr:rin=full:m=709:r=limited:f=spline36:c=left,format=yuv420p,setsar=1[strip];'
        '[image][strip]vstack=inputs=2:shortest=1[out]')
  cmd+=['-filter_complex',filt,'-map','[out]']
 else:
  cmd+=['-vf','zscale=w=1920:h=1080:f=spline36:d=error_diffusion:r=limited,format=yuv420p,setsar=1','-map','0:v:0']
 cmd+=['-map','0:a:0?','-c:a','copy','-c:v','libx264','-preset','medium' if burn else 'slow','-crf','16.4' if burn else '14.2','-profile:v','high','-g','96','-bf','3','-threads','4','-pix_fmt','yuv420p','-x264-params','aq-mode=3:aq-strength=0.89:rc-lookahead=30:deblock=-1,-1','-sn','-dn']+REC709
 if not excerpt:cmd+=['-force_key_frames',markers.keys()]
 if not burn or excerpt:cmd+=['-map_chapters','-1']
 if excerpt:cmd+=['-t','%.9f'%(excerpt/24.)]
 cmd+=TAG+[str(tmp)]
 if burn:
  with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
   try:
    for i,bar in enumerate(gutter(count)):
     proc.stdin.write(bar.tobytes())
     if i%120==0:print('Timecode',tc(i),flush=True)
    proc.stdin.close()
   except BaseException:
    proc.terminate();raise
   if proc.wait():raise OSError('review encoding failed')
 else:subprocess.run(cmd,check=True)
 return finish(tmp,dst,count,1920,1080,'h264','yuv420p',not excerpt)
@lru_cache(1)
def fonts():
 root=Path('/usr/share/fonts')
 asian=os.getenv('TEMPLE_CJK',root/'opentype/noto/NotoSansCJK-Medium.ttc')
 roman=os.getenv('TEMPLE_MONO',root/'truetype/dejavu/DejaVuSansMono.ttf')
 bold=os.getenv('TEMPLE_BOLD',root/'truetype/dejavu/DejaVuSansMono-Bold.ttf')
 cjk=ImageFont.truetype(str(asian),26,index=int(os.getenv('TEMPLE_CJK_FACE','2')))
 return (cjk,ImageFont.truetype(str(roman),23),ImageFont.truetype(str(bold),31),ImageFont.truetype(str(roman),31))
def gutter(N=frames,only=None):
 cjk,small,strong,timefont=fonts()
 lit='#cfa970';pearl='#ede6d6';ice='#acbcc5'
 for item in rows:
  s=item['id'];n=shots[s]
  if only is not None and s!=only:continue
  bar=Image.new('RGB',(1920,72),'#0a1016')
  d=ImageDraw.Draw(bar)
  d.text((66,36),s,font=strong,fill=lit,anchor='lm')
  d.line((151,21,151,51),fill='#615144',width=2)
  d.text((181,34),item['space'],font=cjk,fill=pearl,anchor='lm')
  d.line((532,37,1250,37),fill='#37444d',width=3)
  for q in range(0,n+1,24):
   p=round(532+718*q/n);d.line((p,28,p,45),fill='#718088',width=2)
  d.text((1395,36),'/ %03d'%n,font=small,fill=ice,anchor='lm')
  d.line((1550,20,1550,52),fill='#455158',width=2)
  d.text((1608,36),'TC',font=small,fill=lit,anchor='rm')
  for f in range(1,n+1):
   g=starts[s]+f-1
   if g>=N:return
   image=bar.copy()
   d=ImageDraw.Draw(image)
   p=round(532+718*f/n)
   d.line((532,37,p,37),fill=lit,width=3)
   d.line((p,26,p,47),fill=pearl,width=3)
   d.text((1375,36),'%03d'%f,font=small,fill=pearl,anchor='rm')
   d.text((1856,36),tc(g),font=timefont,fill=pearl,anchor='rm')
   yield image
def deliver():
 concat()
 recode()
 recode(True)
if __name__=='__main__':
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument('command',choices=('daily','master','hd','review','all','sample'))
 a.add_argument('--silent',action='store_true')
 a.add_argument('--subset')
 k=a.parse_args()
 if k.command in ('daily','master'):concat(k.command=='daily',k.silent,shotlist(k.subset) if k.subset else None)
 elif k.command=='sample':
  recode(True,inpath=ROOT/'work/cut/master/S07.mp4',output=ROOT/'work/cut/timecode.mp4',excerpt=16)
 elif k.command=='all':deliver()
 else:recode(k.command=='review')

