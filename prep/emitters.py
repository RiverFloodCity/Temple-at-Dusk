"""Align & measure the four emitter components and the small knurled wheel.
Inputs are Blender measurement exports from studio/atelier/outline.py.
Brad Harris (CaseStudyno8) • CC-BY-NC-4.0 • thing:1757286"""
import json
from pathlib import Path
import numpy as np
base=Path(__file__).resolve().parents[1]
path=base/'work/atelier/source'
out=base/'assets/cast/Emitters'
out.mkdir(exist_ok=True)
bk=[]
for i in [53,54,56,57,55]:
 v=np.load(path/('%03d_0.npz'%i))
 p=v['v'].copy()
 f=v['tri'].copy()
 center=(p.max(0)+p.min(0))/2
 center[0]=center[0] if i==55 else 0.
 center[2]=p[:,2].min()
 p-=center
 pts=p[f]
 # Crease edges retained on the sloping rim. Darker gold in narrow channels.
 r=np.linalg.norm(pts[:,:,:2],axis=-1)
 inner=np.zeros(len(f),'i')
 if i in (54,57):
  inner[r.min(axis=1)<16.18]=1
  inner[r.mean(axis=1)<14.31]=2
  inner[np.logical_and(pts[:,:,2].mean(1)<119.,r.mean(1)>17.91)]=0
 np.savez_compressed(out/('%03d.npz'%i),v=p,f=f,m=inner)
 src=json.loads((path/('16_%03d.json'%i)).read_text())
 bk.append({**{x:src[x] for x in ('idx','id','rel','rights','author','origin')},'adjustment_mm':list(map(float,-center))})
 print(i,len(f),p.max(0),np.unique(inner,return_counts=True))
(out/'source.json').write_text(json.dumps(bk,indent=2,ensure_ascii=False))
