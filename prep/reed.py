"""Prepare bilateral control surfaces from the supplied rig's undeformed pose.
The Mixamo end markers (coincident and far outside the mesh) are not joints.
Preserve the triangles of the fingers and ears and both sets of UV seams.
"""
import shutil
from players import *
def loops(f):
 a,c=np.unique(np.sort(np.vstack([f[:,[i,(i+1)%3]] for i in range(3)]),1),axis=0,return_counts=True)
 return np.unique(a[c==1])
def sf(x,a,b):
 q=np.clip((x-a)/(b-a),0.,1.)
 return q*q*(3-2*q)
def norm(x):return np.linalg.norm(x,axis=-1,keepdims=True)
def rot(t):
 s,c=np.sin(t),np.cos(t)
 return np.array([[c,-s,0],[s,c,0],[0,0,1.]])
def write():
 h=Surface(1,0)
 s=Surface(1,1)
 assert h.info['license']=='CC-BY-NC-4.0'
 z,_=recent(1)
 d={'credits':z['credits']}
 joints=h.info['joints']
 tint=h.info['materials']
 for k in ['Material.004','Material.006','Material.005']:
  n=tint[k][0][0]
  shutil.copyfile(SRC/'001'/n,PARTS/('Reed_'+n))
 # Head frame is fitted to both eyes. +X is anatomical left.
 R=rot(np.pi-np.arctan2(1.041,20.178))
 unit=.003174
 p=(h.p-np.array([-2.187,50.705,93.76]))@R.T*unit
 p[:,1]+=.0064*sf(abs(p[:,0]),.052,.132)
 p[:,2]+=.0073*sf(abs(p[:,0]),.075,.152)
 # Turn the inner brow down to break the arc; sit the brow
 # ridge in front of the upper eyelid with a shallow glabella.
 x,y,q=p.T
 a=np.abs(x)
 glab=np.exp(-((q-.019)/.016)**2)*sf(y,.019,-.007)
 p[:,2]-=glab*(.0053*np.exp(-((a-.014)/.0133)**2)+.0013*np.exp(-((a-.043)/.012)**2))
 p[:,1]-=glab*(.0047*np.exp(-((a-.025)/.024)**2)-.0026*np.exp(-((a-.004)/.0031)**2))
 x,y,q=p.T
 for j in range(3):
  path=.026+.0111*j+.0024*np.cos(121.*x-.36*j)+.0042*np.cos(x*54.2+.47*j)
  region=sf(y,.049,.0)*np.exp(-((q-path)/.0028)**2)*sf(abs(x),.052,.031)
  p[:,1]+=region*.0018
  p[:,2]-=region*.0022
 # horizontal nose crease, longer brow and a slight sag over each pupil.
 x,y,q=p.T
 centre=np.array([.03206,0.,0.])
 u=(abs(x)-centre[0])
 lid=np.exp(-(u/.0134)**2-(q/.0112)**2)*sf(y,.003,-.014)
 p[:,2]-=.0013*lid*sf(q,-.0003,.0031)
 # Preserve thickness at the eye rims after subdivision. Bring the eyelid
 # edge above the surface of the cornea; reproject closed lids separately.
 visor=loops(h.f)
 lids=visor[p[visor,2]>-.026]
 d['rim']=lids
 axis=np.where(x>0.,1.,-1.)
 radius=.01508
 C=np.c_[axis*centre[0],x*0,x*0]
 delta=p-C
 gap=norm(delta)[:,0]
 touched=sf(q,-.021,-.012)*sf(q,.024,.012)*sf(y,.003,-.005)
 correction=np.maximum(0.,radius+.00198-gap)*touched
 p-=np.array([0.,1.,0.])*correction[:,None]
 print('RIM',len(lids),p[lids].min(0),p[lids].max(0))
 d.update(p=p,f=h.f,u=h.u,centre=centre,r=radius)
 lidbase=p.copy()
 # Upper and lower edges converge on a bowed line. Smooth the weights
 # along geodesic rings to prevent the eye corners shrinking into a point.
 x,y,q=p.T
 seam=-.00284+.0017*(abs(x)-centre[0])**2/.0145**2
 dz=seam-q
 closing=sf(abs(u),.0174,.009)*sf(abs(q),.0177,.006)*sf(y,.0029,-.0057)
 closing[lids]=1.
 delta=closing*dz
 for _ in range(6):
  delta=smooth(delta,h.f,n=1,s=.646)
  delta[lids]=dz[lids]
 shut=p.copy()
 shut[:,2]+=delta
 # Ordered topology of the two eyelids. Rest final lid against itself.
 for side in (-1,1):
  loop=lids[axis[lids]==side]
  print('LOOP',side,loop)
  t=np.array([((x[j]*side-centre[0])*1000,q[j]*1000,j) for j in loop])
  print(np.round(t,2).tolist())
  # Additional inset points at the canthi give a continuous shadow.
  for j in loop:
   shut[j,2]+=(-.00041 if q[j]>-.0009 else .00052)*sf(abs(u[j]),.0149,.0095)
 length=norm(shut-C)[:,0]
 shut[:,1]-=np.maximum(0.,radius+.00207-length)*touched
 for j in lids:
  shut[j,1]=-np.sqrt(max(.000044,.01717**2-u[j]**2-shut[j,2]**2))-(.00113 if q[j]>-.0009 else .00022)
 d['shut']=shut
 d['alert']=np.c_[.00011*axis*lid,-.00042*lid,.0031*sf(q,-.001,.006)*np.exp(-((q-.012)/.012)**2-(u/.019)**2)*sf(y,.003,-.004)]
 d['brow']=np.c_[axis*.0014,-.00043*x*0,.0027+x*0]*np.exp(-((q-.021)/.0089)**2-(u/.019)**2)[:,None]*sf(y,.016,-.002)[:,None]
 d['speak']=np.c_[.0017*axis,.0013+x*0,-.0053+x*0]*sf(q,-.045,-.053)[:,None]*sf(y,.026,-.006)[:,None]*sf(abs(x),.029,.012)[:,None]
 d['smile']=np.c_[axis*.00177,-.00053+x*0,.00269+x*0]*np.exp(-((q+.045)/.014)**2-((abs(x)-.019)/.019)**2)[:,None]*sf(y,.026,-.007)[:,None]
 d['nape']=sf(p[:,2],-.071,-.116)*sf(p[:,1],-.001,.028)
 # Hands: disallow residual weighting of the long decorative end bones.
 # Reconstruct the right from the less foreshortened left palm.
 palm=s.block(5)
 origin=np.array(joints['mixamorig:LeftHand_010'][0])
 def hand(q):return (np.array(q)-origin)*np.array([-1.,-1.,1.])*.00332
 hp=hand(palm['p'])
 controls=np.array([[hand(joints[next(n for n in joints if n.startswith('mixamorig:LeftHand'+f+str(k)+'_'))][0]) for k in (1,2,3)] for f in ('Thumb','Index','Middle')])
 weights=np.zeros((len(hp),11))
 for j,name in enumerate(s.member['groups']):
  wt=s.w[palm['ids'],j].toarray().ravel()
  if wt.max()<1e-8:continue
  if 'Arm' in name:weights[:,0]+=wt
  elif 'Hand_' in name:weights[:,1]+=wt
  else:
   k=next(i for i in range(3) if ('Thumb','Index','Middle')[i] in name)
   h0=int(name.split('_')[0][-1])
   weights[:,1+3*k+h0]+=wt
 weights[:,1:]*=sf(hp[:,0],-.035,-.011)[:,None]
 weights[:,0]=1.-weights[:,1:].sum(1)
 d.update(hp=hp,hf=palm['f'],hu=palm['u'],hw=weights,digits=controls)
 foot=s.block(2)
 fp=(foot['p']-np.array(joints['mixamorig:LeftFoot_041'][0]))*np.array([-1.,-1.,1.])*.002984
 fp=fp@rot(.353).T
 fp[:,2]-=fp[:,2].min()
 fp[:,2]*=1.-.934*sf(fp[:,2],.018,.004)
 d.update(fp=fp,ff=foot['f'],fu=foot['u'])
 print('head, wrist, foot',[(p.min(0).round(4),p.max(0).round(4)) for p in [d['p'],hp,fp]])
 np.savez_compressed(PARTS/'Reed.npz',**d)
if __name__=='__main__':write()
