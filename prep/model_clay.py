"""Contour a signed field in model space into indexed quads with a shared edge map.
One vertex at each cell's averaged zero crossings. Outward normal by field sign.
Coordinates may be millimetres, centimetres etc. Only the caller selects units.
"""
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.sparse import coo_matrix
def ramp(x,a,b):
 t=np.clip((x-a)/(b-a),0.,1.)
 return t*t*(3.-2.*t)
def union(a,b,k):
 return np.minimum(a,b)-(.25/k)*np.maximum(0,k-np.abs(a-b))**2
def subtract(a,b,k):return -union(-a,b,k)
def rail(z,profile):
 data=np.asarray(profile)[::-1]
 u=np.clip(z,data[0,0],data[-1,0])
 return list(np.moveaxis(PchipInterpolator(data[:,0],data[:,1:])(u),-1,0).astype('f'))
def lobe(x,y,z,profile,rounding=1.):
 cx,cy,rx,ry=rail(z,profile)
 w=(x-cx)/rx;v=(y-cy)/ry
 distance=np.sqrt(w*w+v*v)-1
 dist=distance*np.sqrt(rx*ry)
 return np.maximum(dist,np.maximum(z-profile[0][0],profile[-1][0]-z))
def el(x,y,z,pt,r):
 return (np.sqrt(((x-pt[0])/r[0])**2+((y-pt[1])/r[1])**2+((z-pt[2])/r[2])**2)-1)*np.min(r)
def contour(fn,box,scale=4.,soften=2):
 grid=[np.arange(lo,hi,scale,dtype='f') for lo,hi in box]
 if box[0][0]<0<box[0][1] and abs(box[0][0]+box[0][1])<4:
  grid[0]=np.arange(-int(box[0][1]/scale),int(box[0][1]/scale)+1,dtype='f')*scale
 x=grid[0][:,None,None];y=grid[1][None,:,None];z=grid[2][None,None,:]
 V=np.empty((x.size,y.size,z.size),'f')
 for i in range(0,x.size,13):V[i:i+13]=fn(x[i:i+13],y,z)
 assert (V[[0,-1]]>=0).all() and (V[:,[0,-1]]>=0).all() and (V[:,:,[0,-1]]>=0).all()
 from scipy.ndimage import gaussian_filter
 V=gaussian_filter(V,.537)
 # Eliminate ambiguous saddle faces in the lattice before dual contouring.
 # In the <4 mm band, favour closing a notch rather than making an extra hole.
 for it in range(15):
  count=0
  for j in range(3):
   A=V.transpose(j,(j+1)%3,(j+2)%3)
   a,b,c,d=A[:,:-1,:-1],A[:,1:,:-1],A[:,1:,1:],A[:,:-1,1:]
   k=((a<0)==(c<0))&((b<0)==(d<0))&((a<0)!=(b<0))
   if not k.any():continue
   count+=int(k.sum())
   for u,w in ((a,c),(b,d)):
    active=k&(u>=0)
    kk=active&(u<=w)
    u[kk]=-.13*scale
    w[active&~kk]=-.13*scale
  if not count:break
 assert count==0
 faces=[];points=[]
 for axis in range(3):
  u=np.roll(V,-1,axis)
  edges=np.array(np.where((V<0)!=(u<0))).T
  f=V[tuple(edges.T)]
  d=f/(f-u[tuple(edges.T)])
  pos=edges+d[:,None]*np.eye(3)[axis]
  offsets=np.roll(np.array([[0,0,0],[0,-1,0],[0,-1,-1],[0,0,-1]]),axis,axis=1)
  ids=edges[:,None,:]+offsets
  ids[f>=0]=ids[f>=0,::-1,:]
  faces.append(np.ravel_multi_index(tuple(ids.reshape(-1,3).T),V.shape))
  points.append(pos)
 fc=np.concatenate(faces)
 code,inv=np.unique(fc,return_inverse=True)
 fs=inv.reshape(-1,4)
 pos=np.repeat(np.concatenate(points),4,axis=0)
 n=np.bincount(inv)
 v=np.array([np.bincount(inv,coord)/n for coord in pos.T]).T
 if soften:
  edges=fs.ravel()
  e=coo_matrix((np.ones(len(edges)),(edges,np.roll(fs,-1,axis=1).ravel())),shape=(len(n),len(n))).tocsr()
  e=e+e.T;w=e@np.ones((len(n),1))
  for i in range(soften):v+=.568*(e@v/w-v)
 v=np.array([g[0] for g in grid])+scale*v
 print('control',v.shape,fs.shape,'bounds',np.round([v.min(0),v.max(0)],1).tolist(),flush=True)
 return v.astype('f'),fs.astype('i')

