"""Add a second, rise-compensated viewing camera and a synchronous
production track to the uncut North Light set. A new destination is
required. Use the same directory to keep the links relative.
"""
import sys,os,argparse,hashlib,wave
from pathlib import Path
import bpy as b
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'studio'))
from northline import *
from lib.optics import swing
stage=ROOT/'delivery/Blender'
wav=ROOT/'delivery/Film/NorthLight.wav'
def copy_camera(ref,scene,factor):
 cam=ref.copy()
 cam.data=ref.data.copy()
 scene.collection.objects.link(cam)
 for block in (cam,cam.data):
  ad=block.animation_data
  if ad and ad.action:
   ad.action=ad.action.copy()
  block.name=SHIFT
 swing(cam,factor,FRAME_COUNT)
 # This lens is useful to inspect a changing perspective from exactly
 # the same eye point and along the same heading as the moving camera.
 cam['Compensation']=factor
 return cam
def flooring(s,take):
 o=next(o for o in s.objects if o.name=='Bridge • paving, risers and nosings')
 print('Original flags',o.name,o.library,o.data.library, 'dimensions',list(o.dimensions))
 if not take:return
 if o.library:
  if not any(m.name.startswith('Nave steps •') for m in o.data.materials):
   raise AssertionError('Regenerate the shared steps in the hall set first')
  return
 C='Bridge • paving, risers and nosings'
 shot=stage/'S03.blend'
 with b.data.libraries.load(str(shot),link=True,relative=False) as (a,c):
  assert C in a.meshes
  c.meshes=[C]
 other=c.meshes[0]
 other.library.filepath='//S03.blend'
 assert any(m.name.startswith('Nave steps •') for m in other.materials)
 def extent(mesh):
  a=np.empty((len(mesh.vertices),3),'f');mesh.vertices.foreach_get('co',a.ravel())
  return np.r_[a.min(0),a.max(0)].astype(float)
 old,new=extent(o.data),extent(other)
 print('Paving extent',np.round(old,3),np.round(new,3))
 assert np.max(abs(old-new))<.02
 o.data=other
def add_sound(s):
 with wave.open(str(wav)) as w:
  assert w.getnchannels()==2 and w.getsampwidth()==3 and w.getframerate()==48000
  assert w.getnframes()==FRAME_COUNT*2000
 s.sync_mode='AUDIO_SYNC'
 s.render.fps=24
 s.render.fps_base=1.
 s.render.use_sequencer=False
 seq=s.sequence_editor_create()
 if len(seq.strips):raise ValueError('Use a clean dolly take.')
 strip=seq.strips.new_sound('North Light  /  48 kHz',str(wav),1,1)
 strip.sound.filepath='//../Film/NorthLight.wav'
 strip.show_waveform=True
 s['Stereo production track']=strip.sound.filepath
 s['Stereo sha256']=hashlib.sha256(wav.read_bytes()).hexdigest()
 print('New sound strip',strip.name,strip.frame_final_start,strip.frame_final_end)
 assert (strip.frame_final_start,strip.frame_final_end)==(1,FRAME_COUNT+1)
 for i,(f,title) in enumerate(CHAPTERS,1):
  s.timeline_markers.new(f'{i:02}   /   '+title,frame=f)
def main():
 p=argparse.ArgumentParser()
 p.add_argument('dest',type=str)
 p.add_argument('--source',default='NorthLight.blend')
 p.add_argument('--lift',type=float,default=.46)
 p.add_argument('--stone',action='store_true')
 p.add_argument('--retime-sound',action='store_true',help='Keep the two calibrated cameras and renew the audio receipt.')
 args=p.parse_args(sys.argv[sys.argv.index('--')+1:])
 dest=(stage/args.dest).resolve()
 source=(stage/args.source).resolve()
 assert source.parent==dest.parent==stage and dest.suffix==source.suffix=='.blend'
 if dest.exists():raise FileExistsError(dest)
 b.ops.wm.open_mainfile(filepath=str(source),load_ui=False,use_scripts=False)
 b.context.preferences.filepaths.save_version=0
 s=b.context.scene
 assert s.frame_end==FRAME_COUNT and s.frame_start==1
 if args.retime_sound:
  assert s.camera.name==SHIFT and s.sequence_editor
  strip,=s.sequence_editor.strips
  assert strip.type=='SOUND' and strip.sound.filepath=='//../Film/NorthLight.wav'
  assert not strip.sound.packed_file
  with wave.open(str(wav)) as w:
   assert (w.getframerate(),w.getnchannels(),w.getnframes(),w.getsampwidth())==(48000,2,FRAME_COUNT*2000,3)
  s['Stereo sha256']=hashlib.sha256(wav.read_bytes()).hexdigest()
  b.ops.wm.save_as_mainfile(filepath=str(dest),compress=True,relative_remap=False)
  print('North light • renewed sound',s['Stereo sha256'],flush=True)
  return
 if b.data.objects.get(SHIFT):raise ValueError('Use an original dolly stage.')
 original=b.data.objects[RAIL]
 shifted=copy_camera(original,s,args.lift)
 flooring(s,args.stone)
 add_sound(s)
 s.frame_set(1)
 s.camera=shifted
 s['View through']=SHIFT
 s['Original optics']=RAIL
 s.render.filepath='//../../Frames/NorthLight_'
 b.ops.wm.save_as_mainfile(filepath=str(dest),compress=True,relative_remap=False)
 print('North walk ready',dest,flush=True)
if __name__=='__main__':
 main()
 sys.stdout.flush();os._exit(0)

