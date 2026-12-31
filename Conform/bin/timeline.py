"""Create a real-time cut in Blender's sequencer, with 27 independent picture
strips referencing the graded preview and one continuous 48 kHz / 24 bit stem.
The actual camera takes are stored separately in shots/.
"""
from pathlib import Path
import bpy as b
import sys,os
sys.dont_write_bytecode=True
home=Path.cwd()
sys.path.insert(0,str(home/'bin'))
from mapcut import *
mode=sys.argv[sys.argv.index('--')+1]
assert mode in ('try','build','check')
trial=mode=='try'
keys=order[:2] if trial else order
path=home/('cache/demo.mp4' if trial else 'media/Temple_III_Preview.mp4')
wav=home/'sound/Temple_III_Ambience.wav'
dest=home/('cache/Test.blend' if trial else 'Temple_III_Edit.blend')
tot=sum(shots[k]['frames']for k in keys)
assert path.is_file() and wav.is_file()
if mode!='check':
 b.ops.wm.read_factory_settings(use_empty=True)
 s=b.context.scene
 s.name='塔影将暮   /   III'
 r=s.render;r.resolution_x=768;r.resolution_y=432;r.resolution_percentage=100;r.fps=24;r.fps_base=1.
 s.frame_start=1;s.frame_end=tot;r.use_sequencer=True
 r.filepath='//cache/vse/';s.view_settings.view_transform='Standard';s.view_settings.look='None'
 strips=s.sequence_editor_create().strips
 at=1
 for k in keys:
  info=shots[k];d=info['frames']
  label='   '.join([info['num'],k,info['label']])
  s.timeline_markers.new(label,frame=at)
  m=strips.new_movie(label,filepath=str(path),channel=3,frame_start=1)
  assert m.frame_duration==tot,(m.frame_duration,tot)
  m.frame_offset_start=at-1;m.frame_offset_end=tot-(at-1)-d
  m.channel=2;m.color_tag='COLOR_02' if k[0]=='S' else 'COLOR_05'
  assert (m.frame_final_start,m.frame_final_end,m.channel)==(at,at+d,2)
  m['Camera']='shots/'+name(k)+'_'+k+'.blend'
  m['Origin']=tc(info['off'])
  m.select=False
  at+=d
 ambience=strips.new_sound('环境声   /   48 kHz',filepath=str(wav),channel=1,frame_start=1)
 ambience.frame_offset_end=ambience.frame_duration-tot
 ambience.show_waveform=True;ambience.select=False
 assert at==tot+1
 s.sync_mode='AUDIO_SYNC'
 s.frame_set(1)
 for a in b.context.screen.areas:
  if a.type=='VIEW_3D':
   a.type='SEQUENCE_EDITOR'
   a.spaces.active.view_type='SEQUENCER_PREVIEW'
   a.spaces.active.show_region_ui=False
   try:
    with b.context.temp_override(area=a,region=next(reg for reg in a.regions if reg.type=='WINDOW')):b.ops.sequencer.view_all()
   except Exception:pass
 b.context.preferences.filepaths.save_version=0
 for m in strips:
  if m.type=='MOVIE':m.filepath='//'+os.path.relpath(path,dest.parent)
 ambience.sound.filepath='//'+os.path.relpath(wav,dest.parent)
 notes=b.data.texts.new('00  /  工程说明')
 notes.write('整合预演 · 24 fps\n第 1 帧对应时码 00:00:00:00。每个视频条都引用已调色的无标注预演。\n分镜摄影机和场景在 shots 目录中，镜内帧号及来源见 cut/Shots.csv。\n')
 b.ops.wm.save_as_mainfile(filepath=str(dest),compress=True,relative_remap=False,check_existing=False)
b.ops.wm.open_mainfile(filepath=str(dest),load_ui=False,use_scripts=False)
s=b.context.scene
vid=sorted([m for m in s.sequence_editor.strips if m.type=='MOVIE'],key=lambda m:m.frame_final_start)
aud,=[m for m in s.sequence_editor.strips if m.type=='SOUND']
assert len(vid)==len(keys)==len(s.timeline_markers)
assert all(Path(b.path.abspath(m.filepath)).samefile(path)for m in vid)
assert Path(b.path.abspath(aud.sound.filepath)).samefile(wav)
assert aud.frame_final_end==tot+1
at=1
for m,k in zip(vid,keys):
 d=shots[k]['frames']
 assert m.name[:3]==name(k) and m.frame_final_start==at and m.frame_final_end==at+d
 assert m.frame_duration==tot and m.frame_start==1 and abs(m.fps-24)<.0001
 assert Path(m['Camera']).exists()
 at+=d
print('EDIT',len(vid),at-1,len(s.timeline_markers),aud.frame_final_end-1,flush=True)
os._exit(0)
