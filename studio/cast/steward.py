"""Short wind-combed beard for Ruen. Both poses share the same neutral groom.
Fit the beard to the wearer's jaw. Dimensions are local millimetres below the eye.
"""
import numpy as np
from lib.finish import *
from cast.groom import unit,rooted,polar

def fade(v,a,b):
 x=np.clip((v-a)/(b-a),0,1)
 return x*x*(3.-2.*x)
def salt(i):
 # Warm umber below the chin, predominantly grey streaks on the cheeks.
 name='Steward • '+('Graphite','Pewter','Silver')[i]
 if db.materials.get(name):return db.materials[name]
 dye=('#42322c','#827464','#bdb6ab')[i]
 m,g=startmat(name,dye,.431)
 f=g.node('HairInfo').outputs
 tone=g.tint(dye,g.mul(g.madd(f['Random'],.986,.552),g.madd(f['Intercept'],.493,.723)))
 sh=g.node('BsdfHairPrincipled',parametrization='COLOR')
 for k,v in [('Color',tone),('Roughness',.385),('Radial Roughness',.432),('Coat',.021),('Random Roughness',.191),('IOR',1.463)]:g.set(sh,k,v)
 g.result(sh)
 return m
def filaments(groom,tag,pts,zones,width=.967):
 n,k=pts.shape[:2];R=groom.R
 taper=1-.926*np.linspace(0,1,k)[None,:]**2.37
 r=(.000079 if not groom.small else .000108)*width*R.uniform(.646,1.34,(n,1))*taper
 for group in range(3):
  use=zones==group
  if np.any(use):
   rooted(groom.a,tag+' • '+str(group),pts[use],r[use],salt(group))

def whiskers(groom):
 a=groom.a;R=groom.R
 head=a.skin_surface.data;head.calc_loop_triangles()
 eye=a.j0('eye.L').z
 m=np.array([0.,0.,eye])
 v=(np.array([tuple(v.co) for v in head.vertices])-m)*1000.
 f=np.array([list(q.vertices) for q in head.loop_triangles])
 tri=v[f];cx,cy,cz=tri.mean(1).T
 tri=tri[(cy< -59.)&(cz>-109.)&(cz<-3.)]
 normals=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
 w=np.linalg.norm(normals,axis=1)
 i=R.choice(len(w),71000 if not groom.small else 19224,p=w/w.sum())
 u=R.random((len(i),2));u=np.where((u.sum(1)>1.)[:,None],1.-u,u)
 p=np.einsum('nki,nk->ni',tri[i],np.c_[u,1-u.sum(1)])
 N=unit(normals[i])
 x,y,z=p.T;r=abs(x)
 # A rounded transition out of the moustache into the smile lines.
 jitter=R.normal(0.,1.143,r.shape)+.67*np.sin(x*.62)
 lip=-62.2+1.65*np.cos(.104*x)+.36*jitter
 moust=(r<21.71+jitter)&(z< -53.1-.104*r+.566*jitter)&(z>lip)&(y< -131.5)&(y> -151.)
 border=-79.9-3.11*np.exp(-((r-12.6)/5.51)**2)
 border+=25.16*fade(r,15.7,25.92)+10.47*fade(r,20.,41.8)+24.97*fade(r,43.7,69.8)
 edge=-102.6+.00624*r*r+.122*jitter
 cover=(z<border+jitter)&(z>edge)&(y<-92.4+19.*fade(r,42.,64.3)+.55*jitter)&(N[:,2]<.493)
 cover&=(r<67.+jitter)&(y< -104.+.5*r)
 mask=(cover|moust)&(N[:,1]<.196)&(z< -18.)
 p=p[mask];N=N[mask];moust=moust[mask]
 n=len(p);k=14 if not groom.small else 10
 x,y,z=p.T
 r=abs(x);sign=np.sign(x)
 # Three scales of waviness. Tiny groups hug individual comb marks.
 def ran():return R.random(n)
 def dev():return R.normal(0,1.,n)
 s=np.linspace(0,1,k)[None,:]
 bunch=2.73*np.sin(.361*x+z*.127)+2.61*np.sin(x*.673-.096*y)+.664*np.cos(x*1.188+.147*z)
 length=(128.9-.01279*x*x+.066*x+bunch+z)
 length=np.minimum(length,(47.1-.00626*x*x)+9.11*ran())
 length=np.maximum(length,4.1)
 length*=.686+.361*ran()
 length=np.where(moust,5.51+1.2*ran()+.67*dev(),length)
 fall=length[:,None]*s
 high=fade(r,27.,63.)
 wave=s*np.sin(7.63*s+.192*x[:,None]+.037*z[:,None])
 loose=ran()**23.
 wild=R.uniform(0.,tau,(n,1))
 lift=(1.11+1.73*ran()+.72*loose)[:,None]
 scale=np.where(moust,.451,.941+.104*dev())[:,None]
 off=-.38+lift*np.sin(1.914*s)+scale*(.711*s*wave+.41*s*np.cos(15.22*s+wild))
 pts=p[:,None,:]+off[...,None]*N[:,None,:]
 dirx=np.where(moust,sign*.915,(-.28+.095*high)*sign+.153*np.cos(x*.32+z*.027)+.08*dev())
 diry=np.where(moust,-.331,-.167+.376*high+.067*dev())
 pts[:,:,0]+=fall*dirx[:,None]+scale*(.957*wave+.382*s*np.sin(12.2*s+wild)+.701*s*dev()[:,None])
 pts[:,:,1]+=fall*diry[:,None]+scale*(.712*wave+.741*s*np.sin(9.46*s+wild)+.866*s*dev()[:,None])
 pts[:,:,2]-=fall-.542*s*np.sin(8.8*s+wild)
 pts+=s[:,:,None]*loose[:,None,None]*R.normal(0.,2.38,(n,1,3))
 saltiness=.545+.177*np.sin(x*.38+.019*y)+.177*np.cos(x*.149-.437)+.139*high+.333*dev()
 if 'charcoal' in sc().get('Variant','').split('+'):
  # The silver migrates toward the temple, without a hard part on the cheek.
  haze=fade(r,19.,42.)
  saltiness=.56+.052*np.cos(.272*x+.13*y)+.064*np.sin(.17*x+.054*z)+.135*high+.268*dev()
  pts[:,:,0]+=(1.36*np.sin(.517*x+z*.463)*haze)[:,None]*s
  pts[:,:,1]+=(.137*ran()-.125)[:,None]*fall
  pts[:,:,2]+=(1.87*np.cos(x*.461+y*.183))[:,None]*s
 zones=np.digitize(saltiness,[.233,.613])
 print('SILVER',len(p),'upper lip',moust.sum(),'tip line',np.round(pts[:,-1,2].min(),2),flush=True)
 filaments(groom,'Beard • trimmed',(pts*.001+m),zones,.883)

def temples(groom):
 R=groom.R;H=groom.H
 n=7856 if not groom.small else 1751
 t=R.uniform(-1.84,1.84,(n,1))
 q=groom.boundary(t)+R.normal(0,.056,t.shape)-.01+.038*np.cos(4.1+13.7*t)
 s=np.linspace(0.,1.,12)[None,:]
 grain=R.normal(0.,1.,t.shape)
 T=t+s*(.256*np.sin(t)-.028+.046*grain)+.014*np.sin(7.96*s+t*8.1)*s
 Q=q-(.021+R.uniform(.065,.262,t.shape))*s
 height=H*(-.00047+.00284*np.sin(2.287*s)*(.84+.28*grain)+s*.00192*R.random(t.shape))
 pts=groom.place(polar(T,Q),height)
 saltiness=R.normal(.573,.31,n)+.114*np.sin(11.48*t[:,0]+.021)
 filaments(groom,'Temple • broken silver',pts,np.digitize(saltiness,[.36,.659]),.73)

