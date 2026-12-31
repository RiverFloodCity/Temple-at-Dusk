"""Make silent, unscaled six-second copies of the hall and garden.
For the final proof compare each decoded picture to the feature at the same instant.
The AB filmlets are earlier workshop material with a different crop or camera.
"""
from pathlib import Path
import argparse,hashlib,csv,json,shutil,subprocess
ROOT=Path(__file__).resolve().parents[2]
feature=ROOT/'delivery/Film/Temple_at_Dusk_HD.mp4'
motion=ROOT/'delivery/Review/Motion'
def digest(name):
 with name.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def probe(name):
 args=['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(name)]
 stream,=json.loads(subprocess.check_output(args))['streams']
 assert (stream['width'],stream['height'])==(1920,1080)
 assert stream['codec_name']=='h264' and stream['avg_frame_rate']=='24/1'
 assert int(stream['nb_read_frames'])==144
 assert float(stream['start_time'])==0 and float(stream['duration'])==6
def ff(name,begin,*opts):
 return subprocess.check_output(['ffmpeg','-v','error','-nostdin','-y','-filter_threads','1','-threads','2',
  '-ss',str(begin),'-i',str(name),'-map','0:v:0','-an','-dn','-sn',*map(str,opts)])
def images(name,begin):
 data=ff(name,begin,'-frames:v',144,'-threads','1','-pix_fmt','yuv420p','-f','framemd5','pipe:1')
 codes=[a.rsplit(',',1)[1].strip() for a in data.decode().splitlines() if not a.startswith('#')]
 assert len(codes)==144
 return codes
def passage(s,publish=False,verify=False):
 at=0
 with (ROOT/'studio/shots.csv').open() as f:
  for d in csv.DictReader(f):
   if d['id']==s:break
   at+=int(d['seconds'])
  else:raise KeyError(s)
 assert int(d['seconds'])==6
 out=motion/(s+'_Space.mp4')
 if publish:
  reel=ROOT/'work/cut/rgb16/HD'/f'{s}.mp4'
  # The motion player starts at frame 1. Make its initial view frame-accurate.
  tmp=out.with_suffix('.stage.mp4')
  if reel.exists():
   proof=ROOT/'work/cut/master'/reel.name
   if proof.is_file():assert proof.stat().st_mtime<reel.stat().st_mtime
   assert (ROOT/'delivery/Blender'/f'{s}.blend').stat().st_mtime<reel.stat().st_mtime
   shutil.copyfile(reel,tmp)
   assert digest(reel)==digest(tmp)
  else:ff(feature,at,'-frames:v',144,'-c:v','copy','-movflags','+faststart',tmp)
  probe(tmp)
  if out.exists():assert digest(out)==digest(tmp),'Existing excerpt belongs to a different cut'
  tmp.replace(out)
  ff(out,0,'-frames:v',1,'-vf','scale=1280:720:flags=lanczos','-threads','1','-q:v',2,out.with_suffix('.jpg'))
 probe(out)
 print(s,at,digest(out),flush=True)
 if verify:
  clip=images(out,0)
  source=images(feature,at)
  errors=[n for n,(a,b) in enumerate(zip(clip,source),1) if a!=b]
  assert not errors,(s,errors)
  print(s,len(clip),'matching frames')
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--publish',action='store_true')
 p.add_argument('--verify',action='store_true')
 p.add_argument('--only',choices=('S06','S13'))
 a=p.parse_args()
 for name in ([a.only] if a.only else ('S06','S13')):passage(name,a.publish,a.verify)

