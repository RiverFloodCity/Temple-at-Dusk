"""Side by side time-matched proof for an intervening performance change.
Input is the old UHD press and either a same-camera test or new press.
Do not use interpolated frames. Retain the aperture of both versions.
"""
from wings import ROOT, new, out, tmp, play
from pathlib import Path
import argparse, subprocess as sp, json

def movie(path):
 video,=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_streams','-of','json',path]))['streams']
 assert video['avg_frame_rate']=='24/1' and 9*video['width']==16*video['height']
 return int(video['nb_frames']),video['width']

def print_roll(source, compare, dest, first, last, width):
 total=last-first+1
 assert first>=1 and total>0 and width%32==0
 h=9*width//16
 filters=[]
 for i,path in enumerate([source,compare]):
  count,w=movie(path)
  offset=0 if count==total else first-1
  assert offset+total<=count and width<=w
  filters.append(f'[{i}:v]trim=start_frame={offset}:end_frame={offset+total},setpts=PTS-STARTPTS,scale={width}:{h}:flags=lanczos:out_color_matrix=bt709,setsar=1[v{i}]')
 filters.append('[v0][v1]vstack=inputs=2[out]')
 partial=dest.with_suffix('.partial.mp4')
 sp.run(['ffmpeg','-nostdin','-v','error','-y','-filter_complex_threads','2','-threads','2','-i',source,'-threads','2','-i',compare,'-filter_complex',';'.join(filters),'-map','[out]','-an','-c:v','libx264','-crf','13','-preset','fast','-threads','2','-pix_fmt','yuv420p','-color_primaries','bt709','-colorspace','bt709','-color_trc','bt709','-movflags','+faststart',partial],check=True)
 n=int(sp.check_output(['ffprobe','-v','error','-select_streams','v','-count_frames','-show_entries','stream=nb_read_frames','-of','csv=p=0',partial]))
 assert n==total
 partial.replace(dest)
 play(dest)

if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--daily',help='trial directory, from work/takes, ending at shot frame 120')
 p.add_argument('--first',type=int,default=57)
 p.add_argument('--label',default='point')
 a=p.parse_args()
 rev=ROOT/'work/versions/bays/return/media/S08.mp4'
 ref=rev if rev.exists() else new/'S08.mp4'
 if a.daily:
  alt=ROOT/'work/takes'/a.daily/'take.mp4'
  date=tmp/(a.label+'.mp4')
  play(alt)
  print_roll(ref,alt,date,a.first,120,896)
 else:
  assert rev.exists()
  print_roll(ref,new/'S08.mp4',out/'Index_AB.mp4',57,120,1408)
