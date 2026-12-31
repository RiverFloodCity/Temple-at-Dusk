"""Recover the ten centres on each of the supplied GLB's two skin appendages.
Different armature bind and scene spaces mean the eye meshes cannot be used
as reference for this measurement. Use the body's own eyelid vertices.
"""
from players import *
def study():
 clay=Surface(14,16); boots=Surface(14,8)
 def field(prefix):
  use=[i for i,name in enumerate(clay.member['groups']) if name.startswith(prefix)]
  return np.asarray(clay.w[:,use].sum(axis=1)).ravel()
 h=clay.p[:,1].max()-boots.p[:,1].min()
 level=field('lid.')
 lid=np.average(clay.p,axis=0,weights=level)
 # transform the eyelids to the eye centre with an offset at the cornea
 mid=[0,lid[1],lid[2]-1.297]
 p=(clay.p-np.array(mid))[:,[0,2,1]]*[1.,-1.,1.]*1700./h
 controls={}
 for side in 'LR':
  knots=[]
  for j in range(1,11):
   w=field('head.tail.'+side+'.%03d'%j)
   pts=p[w>.172]
   knots.append(np.average(pts,axis=0,weights=w[w>.172]))
  controls[side]=np.round(knots,3).tolist()
  print(side, np.round(knots,1).tolist())
 wrap=Surface(14,5)
 trim=[]
 for j in [4,6,9,10]:
  y=(wrap.p[wrap.components==j]-mid)[:,[0,2,1]]*[1.,-1.,1.]*1700./h
  trim.append(np.round([*y.mean(0),*np.ptp(y,0)],2).tolist())
 data={'by':clay.info.get('author'),'url':clay.info.get('origin'),'license':clay.info.get('license'),'index':14,'basis':'Eyelids in bind space. Millimetres. Z up, -Y forward','controls':controls,'wraps':trim}
 (ROOT/'assets/cast/Estuary.json').write_text(json.dumps(data,indent=1))
if __name__=='__main__':study()

def saber():
 """Find light axis first. Project onto a new local basis about the
 emitter rather than letting the eccentric button tilt the shaft."""
 import shutil
 h=Surface(14,1); blade=Surface(14,0)
 pivot=blade.p.mean(0)
 ax=np.linalg.svd(blade.p-pivot,full_matrices=False)[2][0]
 if (pivot-h.p.mean(0))@ax<0:ax=-ax
 u=np.cross([0.,1.,0.],ax);u/=np.linalg.norm(u)
 v=np.cross(ax,u)
 coord=(h.p-pivot)@np.array([u,v,ax]).T
 coord[:,2]-=coord[:,2].min()
 scale=.282/np.ptp(coord[:,2])
 p=coord*scale
 d=np.linalg.norm(p[:,:2],axis=1)
 print('scale',scale,'length',p[:,2].max(),'radial',np.quantile(d,[.01,.1,.5,.95,1.]),'tips',p[np.argmax(d)])
 parts=h.components
 for i in range(len(h.freq)):
  c=p[parts==i]
  print(i,np.round(c.mean(0),4),np.round(np.ptp(c,0),4))
 np.savez_compressed(PARTS/'12_Saber.npz',p=p.astype('f'),f=h.f.astype('i'),u=h.u.astype('f'),url=h.info.get('origin'),author=h.info.get('author'),license=h.info.get('license'))
 for i,title in enumerate(('Silicate','Pack','Normal')):
  shutil.copyfile(SRC/'014'/('texture%02d.png'%i),PARTS/('12_'+title+'.png'))
if __name__=='__main__':saber()

