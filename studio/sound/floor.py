"""Find actual decelerations of the heel and the screen position of the foot."""
from pathlib import Path
import numpy as np
from scipy.signal import find_peaks
HERE=Path(__file__).resolve().parent
def shots(n):
 return np.load(HERE/'motion'/('S%02d.npz'%n))
def project(q,xyz):
 view=np.asarray(xyz)-q['cam'][:,:3,3]
 ep=np.einsum('ij,ijk->ik',view,q['cam'][:,:3,:3]);dep=-ep[:,2]
 uv=ep[:,:2]*q['focal'][:,None]*2/np.maximum(.01,dep)[:,None]
 if 'shift' in q:uv-=2.*q['shift']
 vis=(dep>.1)&(np.abs(uv[:,0])<1.02)&(np.abs(uv[:,1])<.576)
 dist=np.linalg.norm(ep,axis=1)
 pan=np.clip(ep[:,0]/np.maximum(dist,1e-6)*.7+uv[:,0].clip(-1.,1.)*.57,-.83,.83)
 return vis,dep,uv,dist,pan
def steps(q):
 N=len(q['cam'])
 for i,name in enumerate(q['names']):
  hh=q['heights'][i]
  for j,side in enumerate(['L','R']):
   foot=q['xyz'][i,:,9+j*2:11+j*2].mean(axis=1)
   h=q['xyz'][i,:,9+j*2]
   vis,dep,uv,dr,pa=project(q,h)
   sp=np.linalg.norm(np.diff(foot,axis=0),axis=1)
   peaks=find_peaks(np.r_[0,np.convolve(sp,[.16,.68,.16],'same'),0],height=.018*hh,distance=13,prominence=.016*hh)[0]-1
   for k in peaks:
    # first stable heel following the swing
    a0=max(0,k-1);a1=min(N,k+11)
    if k+2>=N or sp[k]<.022*hh:continue
    v=sp[k:a1]
    choices=np.where(v<min(.018*hh,.231*max(v)))[0]
    if not len(choices):continue
    f=k+int(choices[0])
    if f+1>=N:continue
    moving=np.linalg.norm(h[max(0,f-9)]-h[f])
    if moving<hh*.058:continue
    dt=.39 if f>0 and sp[f-1]>.026 else -.08
    # Ignore gliding and actions that complete off stage.
    if f<2:continue
    if f+4<N and h[f,2]-np.min(h[f:f+5,2])>.012*hh:f+=1
    # At small travel speeds the penultimate (descending) sample can
    # already be below the velocity threshold. Locate first support.
    while f+3<N and f<k+11 and np.linalg.norm(h[f+1]-h[f])>.002 and np.linalg.norm(h[f+2]-h[f+1])<.0015:f+=1
    dt=-.19 if np.linalg.norm(h[f]-h[f-1])>.011 else -.51
    ss=h[f:min(f+5,N)]
    error=np.linalg.norm(ss[1:-1]-.5*(ss[2:]+ss[:-2]),axis=1)
    mm=np.max(error)*1000 if len(error) else 0.
    yield dict(name=str(name),side=side,i=i,height=float(hh),frame=f+1+dt,pan=float(pa[f]),distance=float(dr[f]),
               on=bool(vis[f]),stroke=float(moving/hh),residual_mm=float(mm),residual_px=float(mm*3.84*q['focal'][f]/max(dep[f],.1)))
if __name__=='__main__':
 for n in range(3,22):
  q=shots(n)
  rows=sorted(steps(q),key=lambda u:u['frame'])
  vis=[u for u in rows if u['on']]
  raw=np.array([r['residual_px'] for r in vis] or [0.])
  print('%02d %d hits %d visible, px 50/90/100'%(n,len(rows),len(vis)), np.percentile(raw,[50,90,100]).round(2), ' '.join(r['name'][:2]+str(int(round(r['frame']))) for r in rows[:8]))

