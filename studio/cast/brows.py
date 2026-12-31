"""Brows stitched to the underlying expression, with the per-performer
width and arch sampled from the fitted brow shape.
"""
from cast.rig import *
from lib.finish import *
from mathutils.bvhtree import BVHTree
from mathutils.interpolate import poly_3d_calc

def samples(a,pts,faces,uv,uf,img):
 image=db.images.load(str(img),check_existing=True)
 w,h=image.size
 P=np.empty(w*h*4,dtype='f');image.pixels.foreach_get(P)
 mask=P.reshape(h,w,4)[:,:,3]
 tris=[];tex=[]
 for f,t in zip(faces,uf):
  for i in range(2,len(f)):
   tris.append([f[0],f[i-1],f[i]])
   tex.append([t[0],t[i-1],t[i]])
 v=pts[tris]
 facet=np.linalg.norm(np.cross(v[:,0]-v[:,2],v[:,1]-v[:,2]),axis=-1)
 rng=np.random.default_rng(51248)
 n=35000
 i=rng.choice(len(facet),n,p=facet/facet.sum())
 x,y=rng.random((2,n));off=(x+y)>1
 x[off]=1-x[off];y[off]=1-y[off]
 weights=np.stack([1.-x-y,x,y],axis=1)
 p=np.einsum('nki,nk->ni',v[i],weights)
 d=np.einsum('nki,nk->ni',uv[tex][i],weights)
 alpha=mask[np.clip((d[:,1]*h).astype(int),0,h-1),np.clip((d[:,0]*w).astype(int),0,w-1)]
 use=(rng.random(n)<alpha)
 return p[use]

def comb(a,ob,pts,fs,uv,uf,img):
 rng=random.Random(86691)
 e=a.j0('eye.L')
 field=samples(a,pts,fs,uv,uf,img)
 if len(field)<150:return
 vert=[v.co.copy() for v in ob.data.vertices]
 polys=[list(p.vertices) for p in ob.data.polygons]
 tree=BVHTree.FromPolygons(vert,polys)
 carmine=a.edition==35 or (a.name=='Vela' and 'serein' in sc().get('Variant','').split('+'))
 dye='#553328' if carmine else a.part.dye
 label=a.name+' • brow '
 shades=[mat(label+str(i),times(dye,f),.556,Specular_IOR_Level=.226) for i,f in enumerate((.42,.63,1.23,1.95))]
 batch=a.group('Soft bristles')
 lift=ob.data.shape_keys.key_blocks['brow'].data
 shifts=[]
 H=a.H;scale=max(.82,H/1.763)
 for side in [-1.,1.]:
  cloud=field[(field[:,0]*side)>0]
  x0=cloud[:,0]*side
  lo,hi=np.quantile(x0,[.01,.99])
  trace=np.linspace(lo,hi,23)
  zc=[];sigma=[]
  for t in trace:
   v=cloud[np.abs(x0-t)<.00179,2]
   if len(v)<2:v=cloud[np.argsort(abs(x0-t))[:24],2]
   zc.append(v.mean());sigma.append(v.std())
  zc=np.convolve(np.pad(zc,(1,1),mode='edge'),[.2,.6,.2],mode='valid')
  print('ARCH',a.name,side,round(lo*1e3,1),round(hi*1e3,1),round(1e3*(np.mean(zc)-e.z),2),round(1e3*np.median(sigma),2),flush=True)
  mentor=a.name=='Sora' and 'tutor' in sc().get('Variant','').split('+')
  fine=carmine and 'silversmith' in sc().get('Variant','').split('+')
  if carmine:
   lo-=.0015;hi+=.0056
  if a.edition in (24,25,26):lo-=.002;hi+=.0044
  if a.edition in (17,19,21):
   lo-=.0022;hi+=.005
   zc=np.convolve(np.pad(zc,(4,4),mode='edge'),np.hanning(9)/4.,mode='valid')
  if a.edition==12:
   zc=np.convolve(np.pad(zc,(5,5),mode='edge'),np.hanning(11)/5.,mode='valid')
   hi-=.00245
  if mentor:
   # Broken ends taper downwards at the outside of the eye.
   lo-=.00121;hi+=.00429
  for i in range((656 if a.edition==21 else 431 if a.edition in (17,19) else 443 if a.edition==12 else 576 if a.edition==26 else 338 if a.edition==25 else 511 if a.edition==24 else 294 if carmine else 317 if mentor else 261) if not a.child else 223):
   u=rng.random()**1.21
   root=lo+(hi-lo-.00245)*u+rng.gauss(0,.00069)
   length=rng.uniform(.0027,.0063)*scale*(1.-.134*u)
   dx=length*(.49+.51*step(u,.03,.191))
   lean=rng.uniform(.21,.81)
   slope=(.87+1.16*(1-u)**4)*rng.uniform(.49,1.29)
   dy=rng.gauss(-.558,.818)
   if fine:dy*=.722;dx*=1.3;slope*=.803
   path=[];along=[]
   for j in range(6):
    t=j*.2;x=root+t*dx
    m=np.interp(x,trace,zc);sd=np.interp(x,trace,sigma)
    z=m+dy*sd*(1.-.427*t)+scale*.001*(lean*sin(t*pi)+slope*(t-.393))
    if carmine:
     # The inside is brushed up. The arch is soft, neither inked
     # nor symmetric. Scatter the roots as they approach the temples.
     z+=.00124*dy*(1.054-.592*t)*(.99-.41*u)
     z+=.00046*sin(261*x+.42*side)-.00078*step(u,.071,.427)
     z-=.0035*step(u,.59,1.01)
     z+=.0018*(1.-step(u,.0,.313))+.00076*t
    if mentor:
     z+=.00061*dy*(1.-.621*t)+.00049*sin(276.*x+side*1.51)
     z-=.0041*step(u,.62,1.03)
     z+=.00135*(1.-step(u,.02,.345))
    if a.edition in (25,26):
     z+=dy*(.00121 if a.edition==26 else .000627)*(1.-t*.413)+.00046*cos(199*x+.213*side)
     z-=.00161*step(u,.21,.0)+.00293*step(u,.621,1.)
     if a.edition==26:z+=.00121-.00124*step(u,.04,.481)
    if a.edition in (17,19,21):
     z+=dy*(.00133 if a.edition==21 else .00078)*(1.-.389*t)*(1.-.2*u)
     z-=.001432*step(u,.213,.021)+.0041*step(u,.571,.993)
     z+=.00068*sin(2.47+139*x+side*.273)
     if a.edition==21:z+=.00173*step(u,.188,.692)+.00033*t
    if a.edition==12:
     z+=.00078*dy*(1.02-.448*t)+.00274*(1.-step(u,.03,.538))-.00273*step(u,.667,1.)
     z+=.000333*sin(239*x+.85*side)
    if a.edition==24:
     z+=.00086*dy*(.996-.414*t)+.00116*sin(x*147.+side*.63)
     z-=.0017*step(u,.209,.012)+.0034*step(u,.724,1.)
    if a.edition==35:
     z+=.00057*dy*(1.04-.59*u)-.00045*step(u,.63,.96)
    if a.edition in (3,15):
     z+=-.00253*(1.-step(u,.11,.687))+.00174*step(u,.233,.829)
     if side<0. and abs(-x+.0363-.191*(z-e.z))<.00116:break
    src=V((side*x,e.y-.108,z))
    pos,norm,which,_=tree.ray_cast(src,Y)
    if pos is None:break
    pv=polys[which]
    weights=poly_3d_calc([vert[k] for k in pv],pos)
    along.append(sum(((lift[k].co-vert[k])*w for k,w in zip(pv,weights)),V()))
    path.append(pos+norm*(.000179+.000511*sin(t*2.61)+.000241*t))
   if len(path)!=6:continue
   r=rng.uniform(.000067,.00013)*scale
   r*=.773+.217*step(u,.04,.208)-.353*step(u,.72,.991)
   if carmine:r*=.673 if fine else .781
   if mentor:r*=.918
   if a.edition in (21,24):r*=1.196
   batch.rope(path,[r*(1-.856*(j*.2)**2) for j in range(6)],rng.choice(shades),4)
   shifts.extend([d for d in along for _ in range(4)])
 hair=batch.finish()
 a.bind(hair,'Head')
 hair.shape_key_add(name='Basis',from_mix=False)
 k=hair.shape_key_add(name='brow',from_mix=False)
 assert len(k.data)==len(shifts)
 for p,d in zip(k.data,shifts):p.co+=d
 k.slider_min=-.28;k.slider_max=1.42
 a.add_expr(k,'brow')
