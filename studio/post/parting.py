"""Matched camera studies in the half-metre slate cove. All times are local
to their respective shots, at the production cadence. No retiming or patch render.
   
    python3 studio/post/parting.py render Eran --frames 103,132
    python3 studio/post/parting.py render Eran
    python3 studio/post/parting.py pair Eran --play
"""
from wings import ROOT,play
from pathlib import Path
import subprocess as sp
import argparse, os, hashlib, json, shutil, struct

VIEWS={
 "Eran": [
  "right",
  "0 -.027 .93",
  "2.72 -3.81 .33",
  2.3,
  73,
  144,
  132
 ],
 "Oren": [
  "left",
  "0 -.024 .903",
  "2.64 -3.867 .382",
  2.245,
  73,
  144,
  103
 ],
 "Issa": [
  "right",
  "0 -.018 .837",
  "1.883 -3.79 .32",
  2.115,
  50,
  121,
  99
 ],
 "Sora": [
  "left",
  "0 -.049 .892",
  "3.065 -3.247 .36",
  2.11,
  73,
  144,
  117
 ],
 "Kei": [
  "left",
  "0 -.022 .679",
  "2.127 -2.897 .321",
  1.638,
  73,
  144,
  109
 ],
 "Rani": [
  "left",
  "0 -.034 .625",
  ".805 -3.171 .207",
  1.603,
  73,
  144,
  129
 ]
}
def shot(role):return 'S13' if role in ('Sora','Kei','Rani') else 'S06'
SIZE=896
SAMPLES=25
FRAMES=ROOT/'work/preview/motion'
def directory(role,before):
 return FRAMES/(('patina' if before else 'moraine')+role)
def source(role,before):
 return ROOT/'delivery'/('Before' if before else 'Blender')/(shot(role)+'.blend')
def stamp(path):
 with path.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def receipt(role,model):
 info=dict(width=SIZE,samples=SAMPLES,role=role,view=VIEWS[role],sha256=stamp(model))
 if role=='Kei':info['exposure']=-.23
 return info
def render(role,before,args):
 side,at,view,field,first,last,sample=VIEWS[role]
 model=source(role,before)
 folder=directory(role,before)
 folder.mkdir(exist_ok=True,parents=True)
 note=folder/'camera.json'
 info=receipt(role,model)
 if note.is_file() and json.loads(note.read_text())!=info:
  raise RuntimeError('Existing test uses a different camera or model. Move '+str(folder)+' aside.')
 if not note.exists():note.write_text(json.dumps(info,indent=2)+'\n')
 cmd=[args.blender,'-b','--factory-startup','--disable-autoexec','-noaudio','-t',str(args.threads),
  '--python-exit-code','1','-P','studio/qa/drape.py','--',shot(role),role,side,args.frames or f'{first}-{last}',
  '--stage',str(model.parent),'--salon','--tag',folder.name,'-w',str(SIZE),'-s',str(SAMPLES),
  '--at',*at.split(),'--view',*view.split(),'--field',str(field)]
 if 'exposure' in info:cmd+=['--exposure',str(info['exposure'])]
 sp.run(cmd,cwd=ROOT,env={**os.environ,'OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1','PULSE_SERVER':'unix:/dev/null'},check=True)

def pair(role,watch):
 side,_,_,_,first,last,sample=VIEWS[role]
 basename=shot(role)+'_'+role+'_'+side+'_%04d.png'
 n=last-first+1
 command=['ffmpeg','-v','error','-nostdin','-y','-filter_complex_threads','1']
 for before in (True,False):
  src=directory(role,before)
  info=json.loads((src/'camera.json').read_bytes())
  assert info==receipt(role,source(role,before)),src
  for number in range(first,last+1):
   page=src/(basename%number)
   with page.open('rb') as f:header=f.read(24)
   assert header[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>II',header[16:24])==(SIZE,SIZE),page
  command+=['-threads','1','-framerate','24','-start_number',str(first),'-i',str(src/basename)]
 dest=directory(role,False)/(role+'_AB.mp4')
 trial=dest.with_suffix('.pending.mp4')
 command+=['-filter_complex','[0:v][1:v]hstack=inputs=2,scale=out_color_matrix=bt709,setsar=1[out]',
  '-map','[out]','-an','-frames:v',str(n),'-c:v','libx264','-preset','medium','-threads','3',
  '-crf','13','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
  '-movflags','+faststart',str(trial)]
 sp.run(command,check=True)
 result=json.loads(sp.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',trial]))
 track,=result['streams']
 assert (int(track['nb_read_frames']),track['avg_frame_rate'],track['width'],track['height'])==(n,'24/1',2*SIZE,SIZE)
 trial.replace(dest)
 if watch:play(dest)
 print('Matched prints',role,first,last,dest,flush=True)
 return dest

if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('job',choices=['plan','render','pair'])
 parser.add_argument('roles',nargs='+',choices=VIEWS)
 parser.add_argument('--play',action='store_true')
 parser.add_argument('--frames',help='Single frames or hyphenated spans, separated by commas')
 parser.add_argument('--edition',choices=['first','print','both'],default='both')
 parser.add_argument('--threads',type=int,default=4)
 custom=Path.home()/'blender-5.2.1/blender'
 parser.add_argument('--blender',default=os.environ.get('BLENDER') or shutil.which('blender') or str(custom))
 args=parser.parse_args()
 for role in args.roles:
  if args.job=='pair':pair(role,args.play)
  else:
   for before in ([True] if args.edition=='first' else [False] if args.edition=='print' else [True,False]):
    if args.job=='plan':print(role,source(role,before),VIEWS[role])
    else:render(role,before,args)

