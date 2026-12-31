from mapcut import *
import numpy as np
from scipy.spatial.transform import Rotation as R
def readpath(k):return json.loads(Path("study/"+k+".json").read_text())
def getr(x):return R.from_quat(x[:,[4,5,6,3]])
def split(x):
 q=getr(x);d=np.linalg.norm(np.diff(x[:,:3],axis=0),axis=1)
 turn=np.rad2deg((q[:-1].inv()*q[1:]).magnitude())
 field=np.abs(np.diff(np.log(x[:,7]))*100)
 return d,turn,field
def rateprofile(a):
 mean=a.mean()
 span=min(8,len(a)//5)
 return [mean*24,a[:span].mean()/max(1.e-10,mean),a[-span:].mean()/max(1.e-10,mean),a.min()/max(mean,1.e-10),a.max()/max(mean,1.e-10)]
def describe(k):
 a=readpath(k);x=np.asarray(a['path'])
 v=getr(x).apply([0.,0.,-1.])
 angles=np.array([np.rad2deg(np.unwrap(np.arctan2(v[:,0],v[:,1]))),np.rad2deg(np.arcsin(v[:,2]))]).T
 print(k,'p|pan|tilt|lens|focus',a['rate'],a['begin'],a['end'],set([(tuple(c['interp'].keys()),len(c['key'])) for d in ['obj','data'] for c in a[d]['fc']]),' '.join('/'.join('%g'%round(i,3) for i in rateprofile(z)[:3])for z in split(x)))
 print(np.round(np.c_[x[:,:3],angles,x[:,7:9]][np.linspace(0,len(x)-1,5).astype(int)],3))
if __name__=='__main__':
 for k in (sys.argv[1:] or order):
  if Path('study/'+k+'.json').is_file():describe(k)

