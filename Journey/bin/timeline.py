"""Make an editable VSE cut with one handle per shot and the separate 48 kHz WAV.
Media links are anchored to this directory only. The pictures have already been graded."""
from pathlib import Path
import sys,os,bpy as b,runpy,math,json
home=Path.cwd()
assert home.name=='Journey'
sys.dont_write_bytecode=True
mode=sys.argv[sys.argv.index('--')+1]
assert mode in ['try','cut','check']
test=mode=='try'
path=home/('cut/Timing.mp4' if test else 'preview/Architectural_Journey_Preview.mp4')
wave=home/'sound/Atrium.wav'
dest=home/('cache/TestCut.blend' if test else 'Journey_Edit.blend')
rows=runpy.run_path('plans/slate.py')['rows']
total=sum(round(r['sec']*24)for r in rows)
assert path.is_file() and wave.is_file()
if mode!='check':
 b.ops.wm.read_factory_settings(use_empty=True)
 s=b.context.scene
 s.name='02  /  Architectural Journey'
 s.render.resolution_x=768;s.render.resolution_y=384;s.render.resolution_percentage=100;s.render.fps=24;s.render.fps_base=1.
 s.frame_start=1;s.frame_end=total;s.render.use_sequencer=True
 s.render.filepath='//cache/vse/';s.view_settings.view_transform='Standard';s.view_settings.look='None'
 strips=s.sequence_editor_create().strips
 st=1;ic=0;ch=''
 for i,r in enumerate(rows):
  if ch!=r['chapter']:
   ic+=1;ch=r['chapter'];s.timeline_markers.new(ch,frame=st)
  d=round(r['sec']*24);name=r['id']+'   '+r['label']
  # Use a unique temporary channel before setting the offset, to avoid ripple edits.
  m=strips.new_movie(name,filepath=str(path),channel=3,frame_start=1)
  assert abs(m.frame_duration-total)<2,(m.frame_duration,total)
  m.frame_offset_start=st-1;m.frame_offset_end=m.frame_duration-(st-1)-d
  m.channel=2;m.color_tag='COLOR_%02d'%[2,1,5,3,6][ic-1]
  assert (m.frame_final_start,m.frame_final_end,m.channel)==(st,st+d,2),(name,m.frame_final_start,m.frame_final_end,m.channel)
  m.select=False
  st+=d
 music=strips.new_sound('Atrium   /   stereo field',filepath=str(wave),channel=1,frame_start=1)
 music.show_waveform=True;music.select=False
 assert st==total+1
 s.sync_mode='AUDIO_SYNC'
 s.frame_set(74)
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
 music.sound.filepath='//'+os.path.relpath(wave,dest.parent)
 b.ops.wm.save_as_mainfile(filepath=str(dest),compress=True,relative_remap=False,check_existing=False)
b.ops.wm.open_mainfile(filepath=str(dest),load_ui=False,use_scripts=False)
s=b.context.scene
vid=sorted([m for m in s.sequence_editor.strips if m.type=='MOVIE'],key=lambda m:m.frame_final_start)
aud=[m for m in s.sequence_editor.strips if m.type=='SOUND']
assert len(vid)==len(rows) and len(aud)==1
assert all(Path(b.path.abspath(m.filepath)).samefile(path)for m in vid)
assert Path(b.path.abspath(aud[0].sound.filepath)).samefile(wave)
assert abs(aud[0].frame_final_end-total-1)<=1
st=1
for m,r in zip(vid,rows):
 d=round(r['sec']*24)
 assert m.name[:3]==r['id'] and abs(m.frame_final_start-st)<.001 and abs(m.frame_final_end-st-d)<.001,(r['id'],st,m.frame_final_start,m.frame_final_end,d)
 st+=d
print('EDL',len(vid),st-1,len(s.timeline_markers),flush=True)
os._exit(0)
