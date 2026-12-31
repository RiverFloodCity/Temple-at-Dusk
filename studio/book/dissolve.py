"""Find a natural pair of views of the temple without a planar registration.
All points are world-space metres on the axes in Section I. The small
parallax of the viaduct and skyline should remain visible to the viewer.
"""
from pathlib import Path
import numpy as np,csv
root=Path(__file__).resolve().parents[2]
refs=np.array([[-147,-147,660],[-147,147,660],[0,0,826.5],[147,-147,660],[147,147,660],[0,0,441.7]])
def samples(id):
 with np.load(root/'studio/sound/motion'/(id+'.npz')) as track:
  c=track['cam']
  assert c.shape==(192,4,4)
  world=refs[None,:,:]-c[:,None,:3,3]
  eye=np.einsum('jik,jpi->jpk',c[:,:3,:3],world)
  assert np.max(eye[:,:,2])<0
  xy=-track['focal'][:,None,None]*eye[:,:,:2]/eye[:,:,2:]-track['shift'][:,None,:]
  return xy*[3840,-3840]+[1920,1080]
def frames():
 original=samples('S01')
 night=samples('S22')
 delta=original[:,None]-night[None,:]
 err=np.sqrt(np.mean(np.sum(delta**2,axis=-1),axis=-1))
 # Leave out the entry and exit fades.
 a,b=np.unravel_index(err[24:174,17:154].argmin(),(150,137))
 a,b=a+24,b+17
 return [('S01',int(a)+1,original[a]),('S22',int(b)+1,night[b])]
def comparison(publish=False):
 rows=frames()
 differences=np.linalg.norm(rows[0][-1]-rows[1][-1],axis=1)
 if publish:
  with (root/'delivery/Documentation/Ledger/Skyline.csv').open('w',encoding='utf-8-sig',newline='') as h:
   w=csv.writer(h)
   w.writerow(['shot','frame','point','x_m','y_m','z_m','u_3840','v_2160','x_percent','y_percent','intershot_distance_px'])
   for s,f,screen in rows:
    for i,((x,y,z),(u,v),diff) in enumerate(zip(refs,screen,differences)):
     w.writerow([s,f,['SW','NW','Crown','SE','NE','Plinth'][i],x,y,z,round(u,3),round(v,3),round(u/38.4,3),round(v/21.6,3),round(diff,3)])
 return [dict(id=s,frame=f,uv=np.round(a/[38.4,21.6],3).tolist()) for s,f,a in rows]
if __name__=='__main__':
 import sys
 print(comparison('--publish' in sys.argv))

