"""Cold read of the continuous visitor's camera, locked sound and Blender mix.
Uses the project Blender in background mode. All data is read from disk and
the comparison uses the integer sample sequence, without normalising it.
"""
from pathlib import Path
import argparse,sys,os,json,hashlib,subprocess,time,csv
import bpy as b
import numpy as np
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'studio'))
from northline import *
from lib.optics import channels
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def run():
 p=argparse.ArgumentParser()
 p.add_argument('--scene',default='NorthLight.blend')
 p.add_argument('--publish',action='store_true')
 a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
 if a.publish:assert a.scene=='NorthLight.blend'
 blend=root/'delivery/Blender'/a.scene
 work=root/'work/audit/ear'
 work.mkdir(exist_ok=True,parents=True)
 wav=root/'delivery/Film/NorthLight.wav'
 b.ops.wm.open_mainfile(filepath=str(blend),load_ui=False,use_scripts=False)
 s=b.context.scene
 assert s.frame_start==1 and s.frame_end==FRAME_COUNT and s.render.fps==24 and s.render.fps_base==1.
 assert not s.render.use_sequencer and s.sync_mode=='AUDIO_SYNC'
 z,=s.sequence_editor.strips
 assert (z.type,z.frame_final_start,z.frame_final_end)==('SOUND',1,1+FRAME_COUNT)
 assert not z.mute and z.volume==1. and Path(b.path.abspath(z.sound.filepath)).resolve()==wav
 assert all(any(m.frame==f and m.name.endswith(n) for m in s.timeline_markers) for f,n in CHAPTERS)
 assert s['Stereo sha256']==digest(wav)
 assert s.camera.name==SHIFT and s.camera.data.sensor_fit=='HORIZONTAL'
 ref=s.objects[RAIL]
 other=s.camera
 assert ref.data.sensor_width==other.data.sensor_width
 assert abs(s.render.resolution_y/s.render.resolution_x-9/16)<.00001
 assert not any(k.is_missing for k in b.data.libraries)
 def get(obj,key,n=0):
  f=channels(obj).get((key,n))
  if f is not None:return np.array([f.evaluate(k) for k in range(1,FRAME_COUNT+1)])
  raw=getattr(obj,key)
  return np.full(FRAME_COUNT,raw[n] if hasattr(raw,'__len__') else raw,dtype=float)
 def pencil(o):
  r=get(o,'rotation_euler')-np.pi*.5
  d=o.data.sensor_width/get(o.data,'lens')
  y=get(o.data,'shift_y')
  return np.array([r+np.arctan(d*(y+a*9/32)) for a in (-1,1)])
 def pose(o):
  return np.array([*[get(o,'location',k) for k in range(3)],get(o,'rotation_euler',1),get(o,'rotation_euler',2)])
 old,new=pose(ref),pose(other)
 assert np.array_equal(old,new)
 length=np.linalg.norm(np.diff(new[:3],axis=1),axis=0).sum()
 err=np.rad2deg(np.max(np.abs(pencil(ref)-pencil(other))))
 assert err<.0001 and abs(length-390.15)<.1
 focus=get(other.data,'lens')
 scale=get(other.data,'shift_y')*other.data.sensor_width
 print('LENS PASS',length,err,focus.min(),focus.max(),scale.min(),scale.max(),flush=True)
 # Avoid the affected raw WAV writer in this Blender build. Mixing still
 # goes through the sequencer and Audaspace. Decode both in signed PCM.
 out=work/('playback-%d.flac'%time.time_ns())
 assert b.ops.sound.mixdown(filepath=str(out),check_existing=False,accuracy=1024,container='FLAC',codec='FLAC',format='S24',channels='STEREO',mixrate=48000)=={'FINISHED'}
 # In background mode the operator can return while encoding. Wait for the
 # muxer to publish the exact sample count in the first FLAC STREAMINFO.
 for _ in range(1200):
  if out.exists():
   with out.open('rb') as fp:info=fp.read(26)
   if info[:4]==b'fLaC' and (int.from_bytes(info[18:26],'big') & ((1<<36)-1))==FRAME_COUNT*2000:break
  time.sleep(.1)
 else:raise TimeoutError(out)
 def data(file):
  spec=json.loads(subprocess.check_output(['ffprobe','-v','error','-select_streams','a:0','-show_streams','-of','json',file]))['streams'][0]
  assert [int(spec[k]) for k in ('channels','sample_rate','bits_per_raw_sample')]==[2,48000,24]
  packet=subprocess.check_output(['ffmpeg','-nostdin','-v','error','-threads','1','-i',file,'-map','0:a:0','-filter_threads','1','-f','s32le','-'])
  return np.frombuffer(packet,dtype='<i4').reshape(-1,2)>>8
 orig=data(wav)
 strip=data(out)
 print('SAMPLES',orig.shape,strip.shape,abs(orig).max(),abs(strip).max(),flush=True)
 assert orig.shape==strip.shape==(FRAME_COUNT*2000,2)
 diff=abs(strip-orig)
 peak=int(diff.max())
 rms=float(np.mean(np.square(diff.astype(float)))**.5)
 print('PCM DIFFERENCE',peak,rms,flush=True)
 assert peak<=2
 report={'scene':blend.name,'scene_sha256':digest(blend),'wave_sha256':digest(wav),'cold_mix':'Blender Sequencer FLAC S24','fps':24,'frames':FRAME_COUNT,'channels':2,'hz':48000,'bits':24,'samples_per_channel':len(orig),'max_difference_lsb':peak,'rms_difference_lsb':rms,
  'track_m':float(length),'lens_min_mm':float(focus.min()),'lens_max_mm':float(focus.max()),'shift_min_mm':float(scale.min()),'shift_max_mm':float(scale.max()),'top_bottom_ray_max_delta_deg':float(err),'position_heading_roll_match':True}
 path=root/'delivery/Documentation/Ledger/Walk' if a.publish else work
 (path/'Playback.json').write_text(json.dumps(report,indent=2)+'\n')
 with (path/'Optics.csv').open('w',newline='') as fp:
  w=csv.writer(fp)
  w.writerow(['frame','lens_mm','rise_mm','surveyed_pitch_deg','unshifted_pitch_deg','lower_ray_deg','upper_ray_deg'])
  for j,row in enumerate(zip(focus,scale,np.rad2deg(get(other,'rotation_euler'))-90.,np.rad2deg(get(ref,'rotation_euler'))-90.,*np.rad2deg(pencil(other))),1):
   w.writerow([j,*map(lambda n:round(n,6),row)])
if __name__=='__main__':
 run()
 sys.stdout.flush()
 os._exit(0)

