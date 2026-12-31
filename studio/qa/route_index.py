"""Extract the movement clock from the actual viewing camera only.
No rendered passes, plates or other scene data are needed for this table.
"""
from pathlib import Path
import bpy as b
from mathutils import Euler
import sys, os, csv, math
import numpy as np

root=Path(__file__).resolve().parents[2]
file=root/'delivery/Blender/NorthLight.blend'
out=root/'delivery/Documentation/Ledger/NorthLight.csv'
name='North light • rising to the vault'
with b.data.libraries.load(str(file)) as (src,dst):
 assert name in src.objects
 dst.objects=[name]
camera,=dst.objects
ref=camera.animation_data
bag=ref.action.layers[0].strips[0].channelbag(ref.action_slot)
curves={(k.data_path,k.array_index):k for k in bag.fcurves}
def series(key,n=1):
 return np.array([[curves[key,j].evaluate(i) for j in range(n)] for i in range(1,3697)])
clock=series('["survey_frame"]')[:,0]
loc=series('location',3)
rot=series('rotation_euler',3)
length=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(loc,axis=0),axis=1))]
assert clock[0]==1 and clock[-1]==3144 and np.min(np.diff(clock))>=-.0005 and 390.<length[-1]<390.32
ver=np.rad2deg(rot[:,0])-90.
bearing=-np.rad2deg(np.unwrap(rot[:,2]))
assert np.abs(rot[:,1]).max()<.0003
print('TRACK',round(length[-1],3),'metres',len(clock),'samples',camera.data.lens,'mm')
with out.open('w',encoding='utf-8-sig',newline='') as stream:
 w=csv.writer(stream)
 w.writerow('frame survey_frame s_metres x y z azimuth_deg pitch_deg'.split())
 for i,rows in enumerate(zip(clock,length,*loc.T,bearing,ver),1):
  w.writerow([i]+[round(e,6) for e in rows])
for d in [0,4,8,14,27,50,110,170,190,212,250,282,304,334,344,358,375,389.9]:
 i=np.searchsorted(length,d)
 print('%6.1f m   %04d [%04d]   '%(d,i+1,round(clock[i])),loc[i].round(3),round(bearing[i],1))
sys.stdout.flush();os._exit(0)
