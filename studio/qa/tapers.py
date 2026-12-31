"""Read the three animated flames and compare the camera with the sound print.
Use the same, one-based frame count as the Blender file. Re-exporting
--motion is intended for changes of the props in the full-size stage.
"""
from pathlib import Path
import argparse,sys,json,hashlib
import numpy as np
import bpy as b
from bpy_extras.object_utils import world_to_camera_view
root=Path(__file__).resolve().parents[2]
def sha(p):
 with p.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def main():
 p=argparse.ArgumentParser()
 p.add_argument('--motion',action='store_true')
 a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
 k=root/'delivery/Blender/S14.blend'
 data=root/'studio/sound/motion'
 motion=data/'S14.npz'
 q=np.load(motion,allow_pickle=False)
 b.ops.wm.open_mainfile(filepath=str(k),load_ui=False,use_scripts=False)
 s=b.context.scene
 lamps=sorted([o for o in s.objects if o.type=='LIGHT' and o.name.startswith('Candle • reflected flame')],key=lambda o:o.name)
 wicks=sorted([o for o in s.objects if o.type=='MESH' and o.name.startswith('Flame • taper')],key=lambda o:o.name)
 print('Found',[x.name for x in lamps+wicks],flush=True)
 assert len(lamps)==len(wicks)==3 and s.frame_end==144
 C=s.camera
 body=np.array([o.matrix_world.translation[:] for o in lamps])
 origin=np.array([o.matrix_world.translation[:] for o in wicks])
 assert np.max(np.abs(body-origin-[0.,0.,.035]))<.0002
 center=origin+[0.,0.,.021]
 E=[];uv=[]
 for i in range(144):
  s.frame_set(i+1)
  assert np.max(np.abs(np.array(C.matrix_world)-q['cam'][i]))<.0002
  assert np.max(np.abs(body-np.array([o.matrix_world.translation[:] for o in lamps])))<1e-5
  E.append([round(o.data.energy,8) for o in lamps])
  uv.append([list(world_to_camera_view(s,C,o.matrix_world.translation)) for o in wicks])
 uv=np.array(uv)
 assert np.all(uv[:,:,2]>.05) and (uv[:,:,:2]>.08).all() and (uv[:,:,:2]<.92).all()
 peaks=np.argmax(np.array(E),axis=0)
 for j in range(3):
  print(j+1,center[j].round(3),uv[:,j,:2].min(0).round(4),uv[:,j,:2].max(0).round(4),peaks[j]+1)
 save=dict(shot='S14',sha256=sha(k),tracking=sha(motion),listener=C.name,flames=[o.name for o in wicks],
  position_m=center.round(7).tolist(),unit='point output at the corresponding picture frame in W, from frame one',luminous_power=E)
 out=data/'Tapers.json' if a.motion else root/'work/audit/Tapers.json'
 out.parent.mkdir(parents=True,exist_ok=True)
 out.write_text(json.dumps(save,indent=1,ensure_ascii=False)+'\n','utf8')
if __name__=='__main__':main()
