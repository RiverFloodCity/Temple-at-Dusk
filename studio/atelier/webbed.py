"""Nautolan nail beds. Geometric plates have a root fold and a free edge.
Their longitudinal section follows the phalanx rather than the wrist.
A second mask follows the existing skinned creases of the palm."""
from atelier.cutter import *
from atelier.ease import sf
from mathutils.bvhtree import BVHTree
def horn():
 name='Nautolan • river pearl'
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,'c9b671')
 attr0=g.node('Attribute',attribute_name='Lunula').outputs['Vector']
 x,t,layer=g.xyz(attr0)
 x2=g.mul(x,x)
 p=g.combine(g.mul(21.7,x),g.mul(t,.191),layer)
 grain=g.noise(p,2.21,3,.674,.074)
 z=g.add(t,g.mul(.117,x2),g.mul(grain,.041))
 edge=g.map(z,.922,.987,.0,.74)
 root=g.map(z,.306,.233,.0,.405)
 col=g.mix('807132','cbaf63',g.madd(grain,.381,.317))
 col=g.mix(col,'e8d198',root)
 col=g.mix(col,'f0da9e',edge)
 rim=g.val('MAXIMUM',g.map(t,.258,.03,.0,.641),g.map(x2,.598,1.,.0,.779))
 col=g.mix(col,'665127',rim)
 norm=g.bump(grain,.000075,.458)
 g.result(g.bsdf(col,g.madd(grain,.224,.228),.038,norm,Coat_Weight=.211,Coat_Roughness=.159,Subsurface_Weight=.327,Subsurface_Scale=.00129,Subsurface_Radius=(1.,.86,.506),Specular_IOR_Level=.36))
 return m

def fringe(g,vol,norm,rough,frac):
 line,power,plate=g.xyz(g.node('Attribute',attribute_name='fold').outputs['Vector'])
 side,sheen,cool=g.xyz(g.node('Attribute',attribute_name='complexion').outputs['Vector'])
 # The skin changes temperature near the terminal knuckle. Pair the
 # shorter, weaker cutaneous fold with the long transverse one.
 x=g.madd(line,pi,g.madd(frac,.198,-.093))
 fold=g.mul(power,g.map(g.val('ABSOLUTE',g.val('SINE',x)),.33,.081,.0,.89))
 y=g.add(x,g.madd(frac,.177,.242))
 fold=g.add(fold,g.mul(power,g.map(g.val('ABSOLUTE',g.val('SINE',y)),.133,.04,.0,.429)))
 vol=g.mix(vol,g.tint(vol,(1.192,.913,.879)),side)
 vol=g.mix(vol,'716026',g.mul(plate,.77))
 vol=g.tint(vol,g.madd(fold,-.576,1.))
 norm=g.bump(fold,.000511,.603,norm,True)
 norm=g.bump(sheen,.0011,.586,norm)
 rough=g.add(rough,g.mul(fold,.074))
 return vol,norm,rough

def digit(a,o,s,S):
 me=o.data
 surface=BVHTree.FromPolygons([v.co*1000. for v in me.vertices],[list(t.vertices) for t in me.loop_triangles],all_triangles=True)
 R=a.palms[S]
 for i,(ex,hw,lo,hi) in enumerate([(-2.88,5.914,.438,.987),(-.88,4.88,.404,.968),(1.03,5.032,.377,.921),(-.796,4.747,.457,.991),(-.228,3.921,.381,.981)],1):
  bone=f'finger{i}-3.'+S
  A=a.j0(bone)*1000.;B=a.j1(bone)*1000.;d=B-A
  y=d.normalized();N=R@(V((1.,.0,.36*s)) if i==1 else V((0.,0.,s)))
  N=(N-y*N.dot(y)).normalized()
  axis=N.cross(y)*-s
  w=15;h=21
  root=[];z=[]
  uv=[]
  for t in np.linspace(0.,1.,h):
   for k in np.linspace(-1.,1.,w):
    # Round both corners of the free margin, cup the slightly recessed root.
    x=k*hw*(.863+.137*sin(pi*t)-.154*k**6*((2.*t-1.)**8))
    f=(lo+(hi-lo)*t)+(.075-.18*t)*k**2
    v=A+d*f+axis*(ex+x)
    *_,l=surface.ray_cast(v+N*11.,-N,14.)
    height=11.-l if l else 1.3
    root.append(v);z.append(height)
    uv.append((k,t,0.))
  z=np.asarray(z).reshape(h,w)
  for _ in range(7):
   z[1:-1,1:-1]+=.183*(z[2:,1:-1]+z[:-2,1:-1]+z[1:-1,:-2]+z[1:-1,2:]-4.*z[1:-1,1:-1])
   z[0,1:-1]=.59*z[0,1:-1]+.41*z[1,1:-1]
   z[-1,1:-1]=.57*z[-1,1:-1]+.43*z[-2,1:-1]
  z=z.ravel()
  x,t,_=np.array(uv).T
  z+=.944-.76*x**4-.871*sf(t,.181,.021)+.271*sf(t,.72,.933)
  v=(np.array(root)+np.array(N)*z[:,None])*.001
  bottom=v-np.array(N)*(.001817-.000537*t[:,None])
  pts=np.r_[v,bottom]
  n=w*h
  faces=[]
  for r in range(h-1):
   for c in range(w-1):
    j=r*w+c
    q=[j,j+w,j+w+1,j+1][::int(-s)]
    faces.append(q);faces.append([n+k for k in q[::-1]])
  loop=list(range(0,n-w,w))+list(range(n-w,n-1))+list(range(n-1,w-1,-w))+list(range(w-1,0,-1))
  loop=loop[::int(-s)]
  for u,t in zip(loop,loop[1:]+loop[:1]):faces.append((u,u+n,t+n,t))
  plate=a.mesh('Nautolan • pearl '+str(i)+' / '+S,pts,faces,horn(),bone=bone,subd=1)
  attr(plate,'Lunula','FLOAT_VECTOR','POINT',np.r_[uv,np.array(uv)+[0,0,1.]])
def pads(a):
 for o in list(a.co.objects):
  if 'Hand  /  ' not in o.name:continue
  S=o.name[-1]
  digit(a,o,-1 if S=='R' else 1,S)
