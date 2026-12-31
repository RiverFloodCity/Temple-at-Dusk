"""Weld duplicate seam vertices while retaining loop UVs. Component numbers
are local to a surface from atelier/recover.py and sorted by point count."""
from pathlib import Path
from functools import cached_property
from scipy.spatial import cKDTree
from scipy import sparse
import numpy as np,json
ROOT=Path(__file__).resolve().parents[1]
PARTS=ROOT/'assets/cast/Parts'
SRC=ROOT/'work/atelier/recovered'
def recent(i):
 data=np.load(SRC/('%03d'%i)/'skin.npz')
 meta=json.loads(str(data['credits']))
 return data,meta
def smooth(x,f,n=1,s=.5,lock=None):
 g=graph(len(x),f)
 g=g.multiply(1./np.maximum(np.array(g.sum(1)),1.)).tocsr()
 for it in range(n):
  y=x*(1.-s)+s*(g@x)
  if lock is not None:y[lock]=x[lock]
  x=y
 return x
def graph(m,f):
 edge=np.vstack((f[:,[0,1]],f[:,[1,2]],f[:,[0,2]]))
 g=sparse.coo_matrix((np.ones(len(edge)),tuple(edge.T)),(m,m)).tocsr()
 g=g+g.T;g.data[:]=1.
 return g
def keys(x,e=1e-5):
 # union-find by proximity, merging only duplicated GLB vertices
 p=cKDTree(x).query_pairs(e,output_type='ndarray')
 cnt,ids=sparse.csgraph.connected_components(sparse.coo_matrix((np.ones(len(p)),tuple(p.T)),shape=(len(x),len(x))),directed=False)
 _,a,c=np.unique(ids,return_index=True,return_inverse=True)
 return a,c
class Surface:
 def __init__(self,i,k=0,eps=None,faces=None):
  z,info=recent(i);self.idx=i;self.info=info;self.member=info['members'][k]
  t='%02d'%k
  self.part=k
  x=z[t+'p'].astype(float)
  self.eps=eps or np.ptp(x,0).max()*1.1e-6
  p,c=keys(x,self.eps)
  self.f=c[z[t+'f']]
  self.m=z[t+'m']
  self.u=z[t+'u'] if t+'u' in z else np.zeros((*self.f.shape,2))
  self.p=x[p];self.n=len(p)
  if t+'w' in z:
   w=z[t+'w']
   if w.size:self.w=sparse.coo_matrix((w[:,2],(w[:,0].astype(int),w[:,1].astype(int))),shape=(len(x),len(self.member['groups']))).tocsr()[p].tocsc()
 @cached_property
 def components(self):
  n,cl=sparse.csgraph.connected_components(graph(self.n,self.f))
  self.order=np.argsort(-np.bincount(cl),kind='stable')
  self.freq=np.bincount(cl)[self.order]
  return np.argsort(self.order)[cl]
 def props(self,parts=None):
  p=self.p[self.components==parts] if parts is not None else self.p
  return np.stack([p.min(0),p.max(0)])
 def subset(self,mask,offset=None):
  face=self.f[mask]
  ids,rev=np.unique(face.ravel(),return_inverse=True)
  f=rev.reshape(-1,3)
  ok=(f[:,0]!=f[:,1])&(f[:,1]!=f[:,2])&(f[:,0]!=f[:,2])
  return dict(p=self.p[ids],f=f[ok],u=self.u[mask][ok],m=self.m[mask][ok],ids=ids)
 def block(self,j):
  return self.subset(np.isin(self.components[self.f[:,0]],np.atleast_1d(j)))
 def describe(self,n=10):
  components=self.components
  print('#',self.idx,'%02d'%self.part,self.member['obj'][:25],self.n,'islands',len(self.freq),self.member['mats'][:2])
  for i,count in enumerate(self.freq[:n]):
   print(i,count,' '.join('%.4g'%v for v in self.props(i).ravel()))
if __name__=='__main__':
 import sys
 for tag in sys.argv[1:]:
  args=tag.split(',')
  i=int(args[0])
  z,info=recent(i)
  ks=list(range(len(info['members']))) if len(args)==1 or args[1]=='*' else [int(args[1])]
  for k in ks:Surface(i,k).describe(int(args[2]) if len(args)>2 else 8)

