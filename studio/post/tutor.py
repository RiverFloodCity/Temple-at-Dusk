"""Same-time comparison for the steps, door, signal and parry. Both sides
use the same-sized region of the frame. S03 includes the lens rise change.
The two classroom takes keep their lenses. Pass the earlier press root with
--before to override the default search inside work/versions.
"""
from returns import *

views={
 'S03':('Steps',1,120,1372,800,1360),
 'S09':('Hesitation',37,96,1902,576,1584),
 'S10':('Signal',1,144,1280,796,1080),
 'S11':('Parry',17,88,820,0,2160),
}
def chalk(key,previous):
 label,start,stop,x,y,field=views[key]
 count=stop-start+1
 target=out/(label+'_AB.mp4')
 half=tmp/(label+'_trial.mp4')
 cmd=['ffmpeg','-nostdin','-v','error','-y','-filter_complex_threads','2']
 fx=[]
 for i,filename in enumerate((previous/(key+'.mp4'),new/(key+'.mp4'))):
  frames,width=movie(filename)
  assert width==3840 and frames>=stop
  cmd+=['-threads','2','-i',str(filename)]
  fx.append(f'[{i}:v]trim=start_frame={start-1}:end_frame={stop},setpts=PTS-STARTPTS,crop={field}:{field}:{x}:{y},scale=1080:1080:flags=lanczos:out_color_matrix=bt709,format=yuv420p,setsar=1[p{i}]')
 fx.append('[p0][p1]hstack=inputs=2[out]')
 sp.run([*cmd,'-filter_complex',';'.join(fx),'-map','[out]','-an','-c:v','libx264','-threads','2','-crf','13','-preset','fast','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-pix_fmt','yuv420p','-movflags','+faststart',half],check=True)
 dec=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-count_frames','-show_entries','stream=avg_frame_rate,width,height,nb_read_frames','-of','json',half]))['streams'][0]
 assert int(dec['nb_read_frames'])==count and dec['avg_frame_rate']=='24/1' and (dec['width'],dec['height'])==(2160,1080)
 half.replace(target)
 play(target)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('shots',nargs='+',choices=list(views))
 p.add_argument('--before',type=Path)
 args=p.parse_args()
 for key in args.shots:
  prior=ROOT/'work/versions/bays'/{'S03':'procession','S09':'overlook'}.get(key,'tailoring')/'media'
  chalk(key,args.before or prior)

