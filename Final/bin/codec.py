import subprocess,json
def meta(path,decode=True):
 cmd=['ffprobe','-v','error','-select_streams','v:0','-show_streams','-show_format','-of','json']
 if decode:cmd.extend(['-threads','2','-count_frames'])
 t=subprocess.run(cmd+[str(path)],capture_output=True,text=True,check=True)
 if t.stderr.strip():raise RuntimeError(t.stderr[:2000])
 return json.loads(t.stdout)
def check(path,N,w,h,codec=None,pix=None,decode=True):
 data=meta(path,decode);s=data['streams'][0]
 assert (s['width'],s['height'])==(w,h),s
 assert s['avg_frame_rate']=='24/1',s['avg_frame_rate']
 assert int(s['nb_frames'])==N
 if decode:assert int(s['nb_read_frames'])==N
 if codec:assert s['codec_name']==codec
 if pix:assert s['pix_fmt']==pix
 assert abs(float(s['duration'])-N/24)<.0006
 return {k:s[k] for k in ('codec_name','codec_tag_string','pix_fmt','color_space','color_transfer','color_range','color_primaries','width','height','duration','time_base','nb_frames','avg_frame_rate','bit_rate') if k in s}
def opts(w,h):
 assert (w,h)==(1920,1080)
 colors='-color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -chroma_sample_location left'.split()
 cmd=['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-y','-threads','2','-filter_threads','2','-f','rawvideo','-pix_fmt','gbrp16le','-s:v',f'{w}x{h}','-r','24','-i','pipe:0','-map','0:v:0','-an','-sn','-dn']
 vf='zscale=min=gbr:rin=full:m=709:r=limited:filter=spline36:c=left:d=error_diffusion,format=yuv420p,setsar=1'
 return cmd+['-vf',vf]+colors+['-c:v','libx264','-threads','4','-preset','slow','-crf','13','-profile:v','high','-g','96','-keyint_min','12','-sc_threshold','0','-bf','3','-x264-params','open-gop=0:aq-mode=3:aq-strength=0.89:rc-lookahead=40:deblock=-1,-1','-video_track_timescale','24000','-movflags','+faststart']
