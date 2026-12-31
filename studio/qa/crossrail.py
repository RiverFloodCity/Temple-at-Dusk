"""Check the shared track, shutter handles and continuity of the two distant staff
on the terrace. The move is stored as two separate production scenes."""
import bpy as b
from pathlib import Path
import numpy as np
import sys,hashlib,json,os,math
root=Path(__file__).resolve().parents[2]
work=root/'work/audit'
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def trace(n):
 path=root/'delivery/Blender'/('S%d.blend'%n)
 b.ops.wm.open_mainfile(filepath=str(path),use_scripts=False,load_ui=False)
 s=b.context.scene
 print('GATE',n,flush=True)
 cast=('Dari','Kesen','Vela','Eran')
 people={k:s.objects[k+'  •  performance'] for k in cast}
 for o in s.objects:
  if o.type not in {'EMPTY','ARMATURE','CAMERA'}:o.hide_viewport=True
 def read(t):
  i=math.floor(t);s.frame_set(i,subframe=t-i)
  o=s.camera
  key=np.r_[np.array(o.matrix_world).flatten(),o.data.lens,o.data.dof.focus_distance,o.data.dof.aperture_fstop,s.render.motion_blur_shutter]
  bones={k:{j.name:np.array(v.matrix_world@j.matrix) for j in v.pose.bones} for k,v in people.items()}
  return key,bones
 pages={}
 if n==19:times=[119,120]
 elif n==20:times=[0,1,167,167.79,168,168.21,168.5,168.79,169,169.21]
 else:times=[-1,-.21,0,.21,.5,.79,1,1.21,2]
 for t in times:pages[round(t,2)]=read(t)
 return pages,sha(path)
def compare(p,q,n):
 aa=p[1][n];bb=q[1][n]
 keys=sorted(set(aa)&set(bb))
 assert 'Head' in keys and len(keys)>24
 delta=np.array([bb[k]-aa[k] for k in keys])
 displacement=np.linalg.norm(delta[:,:3,3],axis=1)*1000.
 head=displacement[keys.index('Head')]
 return dict(bones=len(keys),peak_mm=round(float(displacement.max()),6),joint=keys[int(displacement.argmax())],
             head_mm=round(float(head),6),peak_matrix=round(float(np.abs(delta).max()),8))
def main():
 a,h=trace(19);u,k=trace(20);v,j=trace(21)
 shifts=[]
 for f in [-1,-.21,0,.21,.5,.79,1,1.21]:
  d=np.abs(u[round(f+168,2)][0]-v[f][0])
  shifts.append(dict(local=f,peak=float(d.max()),position_mm=1000.*float(d[3:12:4].max()),optics=float(d[-4:].max())))
 staff={}
 for n in ('Dari','Kesen'):
  staff[n]={'start':compare(a[120],u[0],n),'handoff':compare(u[168],v[0],n)}
 move={n:[compare(x,y,n) for x,y in ((u[167],u[168]),(u[168],v[1]),(v[1],v[2]))] for n in ('Dari','Kesen','Vela','Eran')}
 report=dict(scenes={'S19':h,'S20':k,'S21':j},track_delta=shifts,watch=staff,boundary=move)
 (work/'Crossrail.json').write_text(json.dumps(report,indent=1,ensure_ascii=False)+'\n')
 print('MAX GATE DELTA',max(z['peak'] for z in shifts),'WATCH',staff)
 for n,q in move.items():print('STEP MM',n,[(x['head_mm'],x['peak_mm']) for x in q])
 assert max(z['peak'] for z in shifts)<1.e-4
 for watch in staff.values():
  for cut in watch.values():
   assert cut['peak_mm']<.025 and cut['peak_matrix']<.001,cut
 if '--publish' in sys.argv:
  output=root/'delivery/Documentation/Ledger/Crossrail.json'
  output.write_bytes((work/'Crossrail.json').read_bytes())
 sys.stdout.flush();os._exit(0)
if __name__=='__main__':main()

