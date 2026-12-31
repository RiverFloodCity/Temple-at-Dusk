"""Sinews, short index, long dark ungual and smaller outer spur.
Bone indices use the same convention as the blocking armature."""
from atelier.bracken import tile
from atelier.cutter import *
def kerat(tip):
 name='Cornified • '+('obsidian' if tip else 'amber')
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,'251712')
 pos=g.node('Attribute',attribute_name='cut').outputs['Vector']
 q=g.noise(pos,157,4,.58,.311)
 f=g.noise(pos,421.,4,.63,.173)
 d=g.noise(pos,1093.,4,.74)
 col=g.mix('0f0f16' if tip else '542718','4a3027' if tip else 'd28946',g.map(q,.22,.68,0.,1.))
 col=g.mix(col,'4d4138' if tip else 'f0d7a2',g.map(f,.43,.786,.0,.58))
 norm=g.bump(d,.00012,.33)
 norm=g.bump(f,.000199,.434,norm)
 g.result(g.bsdf(col,g.madd(d,.31,.151),.131,norm,Coat_Weight=.167,Coat_Roughness=.223,Subsurface_Weight=.041,Subsurface_Scale=.0013))
 return m
def kel(a):
 with np.load(AS/'cast'/('Dor_palm%d.npz'%min(2,a.lod))) as d:
  v=d['v'];faces=d['f'];w=d['W'];tips=d['tips'];t=d['bend'];finger=d['digit']
 n=[1,2,3,5]
 amber=kerat(False);horn=kerat(True)
 for s,S in SIDES:
  names=['Sleeve','Palm']+['finger%d-%d'%(i,j) for i in n for j in range(1,4)]
  weights=[{names[j]+'.'+S:float(r[j]) for j in np.nonzero(r>.000014)[0]} for r in w]
  k=np.array([s,1.,1.])
  pts=v.copy()
  # Pinch the skin at the distal crease and roll a cuticle over the nail.
  furrow=np.zeros(len(v))
  for fi,(p0,dx,up) in enumerate(tips):
   m=finger==fi
   d=pts[m]-p0
   h=d@dx
   radial=d-np.outer(h,dx)
   rad=np.linalg.norm(radial,axis=1)
   y=radial@up
   a0=h+7.34+.43*y-.019*rad**2
   roll=np.exp(-((a0+.81)/2.35)**2)*np.clip((y+4.)*.121,0.,1.)
   r=t[m]+.011*np.cos(.211*d[:,0])-.013*np.sin(.413*d[:,2]+fi)
   f=.93*np.exp(-((r-1.039)/.047)**2)+.79*np.exp(-((r-1.953)/.056)**2)
   f+=.74*np.exp(-((r-1.196)/.036)**2)+.73*np.exp(-((r-2.076)/.035)**2)
   f+=.364*np.exp(-((r-.871)/.031)**2)+.45*np.exp(-((r-1.812)/.033)**2)
   A=.564*np.clip(1.5-y*.059,.52,1.93)*np.clip((14.-rad)*.32,0.,1.)
   furrow[m]=f*A+.51*np.exp(-((a0-1.43)/1.27)**2)*np.clip((y+2.)*.25,0.,1.)
   pts[m]+=radial*((1.097*roll-.863*furrow[m])/np.maximum(rad,1.3))[:,None]
  p=pts*.001*k
  o=a.mesh('Hand  /  '+S,p.tolist(),(faces if s==1 else faces[:,::-1]).tolist(),a.rind,weights=weights,subd=1 if a.lod<1 else 0)
  for m in o.modifiers:
   if m.type=='SUBSURF':m.use_limit_surface=False;m.quality=1
  bend=np.cos(t*tau-.371)
  relief=.311*bend+.116*np.sin(t*27.9-.53)
  tile(a,o,v*.001,np.c_[relief*.167-.853*furrow,.246+.17*bend-.41*furrow,np.maximum(0.,t-1.)*.363])
  for fi,(p0,dx,up) in enumerate(tips):
   g=a.group('Claw • %d'%(fi+1))
   axis=V(dx*k).normalized()
   y=V(up*k).normalized()
   x=y.cross(axis).normalized()
   y=axis.cross(x).normalized()
   T=M((x,y,axis)).transposed().to_quaternion()
   shade=horn if fi==2 else amber
   length=[24.,26.,39.,21.5][fi]
   with g.xf(V(p0*k)*.001,T,.001):
    rows=[]
    for h,rx,ry,q in [(-.52,4.6,2.7,6.2),(-.461,6.32,3.29,6.),(-.35,8.1,4.8,5.4),(-.31,8.42,4.9,5.33),(-.228,8.86,5.26,4.96),(-.16,8.9,5.55,4.44),(-.044,8.3,6.13,3.46),(.084,7.52,6.9,1.94),(.211,7.21,6.81,1.81),(.387,6.08,5.216,.811),(.61,4.8,4.15,-.441),(.811,2.676,2.53,-2.14),(.959,1.341,1.11,-4.996),(1.,.612,.46,-5.46)]:
     row=[]
     for b0 in np.linspace(0.,tau,28,endpoint=False):
      b1=1.+.029*sin(13*b0+.36*h)+.016*cos(5*b0+.43)
      rr=(1.096 if fi==2 else 1.01 if fi==0 else .93)
      root=1.-step(h,-.241,.316)
      row.append((rx*b1*rr*cos(b0)*(1.-.241*root),ry*b1*rr*(1.-.188*root)*sin(b0)+q-(2.481 if fi==2 else 1.312)*root,h*length))
     rows.append(row)
    g.rows(rows,shade,cap=True,sm=True)

   o=applied(a,g,'finger%d-3.%s'%(n[fi],S))
   o['Index']=fi
