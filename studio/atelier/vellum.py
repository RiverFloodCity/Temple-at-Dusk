"""Personal details for the independent cloaked cast. In the travelling
unit the hood is turned over the face and the woolly surface is doubled."""
from cast.groom import *
from atelier.ease import sf

def stubble(c):
 a=c.a;R=c.R
 surf=a.skin_surface.data;surf.calc_loop_triangles()
 base=np.array([0.,0.,a.j0('eye.L').z])
 p=1000.*(np.array([q.co[:] for q in surf.vertices])-base)
 tri=p[np.array([t.vertices[:] for t in surf.loop_triangles])]
 x,y,z=tri.mean(axis=1).T
 tri=tri[(z>-148.)&(z<-1.)&(y<-62.)]
 n=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
 w=np.linalg.norm(n,axis=1)
 i=R.choice(len(tri),82100 if not c.small else 21400,p=w/w.sum())
 u=R.random((len(i),2));u=np.where(u.sum(axis=1,keepdims=True)>1.,1.-u,u)
 v=np.einsum('nki,nk->ni',tri[i],np.c_[u,1.-u.sum(axis=1)])
 N=unit(n[i])
 x,y,z=v.T
 r=abs(x)
 lip=500.*(a.j1('oris01').z+a.j1('oris05').z-2*base[2])
 jitter=1.19*R.normal(0.,1.,len(i))+.53*np.sin(.878*x+.293*z)
 top=lip-15.5+24.*sf(r,17.,28.)+8.*sf(r,21.,49.)+24.*sf(r,48.,67.)-3.*np.exp(-((r-9.)/7.)**2)
 jaw=sf(z,top+2.3+jitter,top-7.+jitter)*sf(z,-136.,-119.)*sf(y,-71.,-107.+.149*r)*sf(r,67.,54.)
 jaw*=sf(N[:,2],.612,.276)*sf(y,-105.+.394*r,-116.+.32*r)
 moust=sf(z,lip+5.42+jitter-.11*r,lip+8.83+jitter-.109*r)*sf(z,lip+18.63+jitter-.266*r,lip+14.31+jitter-.251*r)*sf(r,26.,16.)*sf(y,-128.,-139.)
 d=np.maximum(jaw,moust)
 mask=(d>R.random(len(i))*.928)&(N[:,1]<.331)
 v,N,x,y,r,z,moust=[q[mask] for q in (v,N,x,y,r,z,moust)]
 t=np.linspace(0.,1.,6)[None,:,None]
 L=R.uniform(.78,2.688,len(v))+.425*np.cos(.667*x+.722*z)+.86*sf(r,38.,.0)
 L*=1.-moust*.514
 out=unit(np.c_[.28*np.sin(x*.143)-.19*np.sign(x),-.164+np.zeros(len(v)),-np.ones(len(v))]+R.normal(0,.266,(len(v),3))+N*.611)
 pts=v[:,None,:]+(L[:,None,None]*t)*out[:,None,:]+N[:,None,:]*(.278+.491*np.sin(t*pi))
 pts[:,0,:]-=.579*N
 pts=base+.001*pts
 c.filaments('Jaw • day three',pts,.857,.754)
 print('BEARD',a.name,'lip',lip,'coverage',len(pts))
def bun(c):
 R=c.R
 # Split the burnished mass into a diagonal bank of much looser locks,
 # high at the temple, with short, broken ends over the ear.
 for side in (-1.,1.):
  n=2643 if not c.small else 821
  def spread(s):return R.normal(.0,s,(n,1))
  v=np.linspace(0.,1.,41)[None,:]
  div=R.uniform(0.,1.,(n,1))
  t0=div*1.446+.241+.136*side+spread(.099)
  q0=c.boundary(t0*side)-.065+spread(.052)
  t=t0+(3.1-t0)*v+.271*np.sin(2.*pi*v+side*.422)+spread(.009)*np.sin(pi*v)
  flow=.5-.5*np.cos(v*pi)
  q=q0*(1.-flow)+1.091*flow-.279*np.sin(5.41*v)+.106*div*np.sin(v*10.65)
  q+=.079*np.cos(t*2.14)*np.sin(v*5.)
  q+=.015*np.cos(v*9.19+t0*31.)*np.sin(3.266*v)+spread(.019)*np.sin(v*pi)
  height=.0083+.00418*np.cos(t0*19+5.59*v)+.0053*np.sin(v*7.)+spread(.00116)
  height=height*np.sin(v*2.78)**.619-.00112+.005*sf(v,.129,.33)
  c.filaments('Chignon • side wave',c.place(polar(side*t,q),height),.921,.648)
  n=275 if not c.small else 83
  t0=R.uniform(1.067,1.316,(n,1))
  q0=c.boundary(t0*side)+spread(.038)
  v=np.linspace(.0,1.,31)[None,:]
  u=t0+.111*v+.083*np.sin(v*6.229+.124*t0)+spread(.061)*v
  q=q0+.629*v+.13*v*np.sin(t0*21.376)+spread(.22)*v
  h=.00036+.0024*v+.0032*v**2+spread(.00178)*v
  c.filaments('Cheek • flyaway',c.place(polar(side*u,q),h),.734,.974)


def nap(a):
 # Narrow twill and larger tufts are defined on the cloth in its
 # rest configuration. Neither moves through the garment as it turns.
 name='Mantle • rain wool '+str(a.edition)
 if db.materials.get(name):return db.materials[name]
 low,high,accent={18:('2b1b19','623626','b5764b'),19:('2e181d','50251c','995839'),21:('21161a','452620','6f412a')}[a.edition]
 m,g=startmat(name,low)
 cut=g.node('Attribute',attribute_name='cut').outputs['Vector']
 u=g.vec('MULTIPLY',cut,(3.57,3.57,3.57))
 linen=g.wire(g.node('RGBToBW'),g.tex(findmap('rough_linen','disp'),u,'Non-Color',box=True))
 dx,dy,dz=g.xyz(cut)
 down=g.noise(g.vec('MULTIPLY',cut,(1.21,1.27,.439)),11.76,4.,.731,.41)
 ruffle=g.noise(cut,127.,3.,.637,.214)
 fuzz=g.noise(cut,1276.,3.,.614)
 twill=g.val('SINE',g.add(g.mul(dx,1519.),g.mul(dz,980.),g.mul(dy,812.),g.mul(ruffle,5.2)))
 lea=g.noise(g.vec('MULTIPLY',cut,(1.,1.,.15)),192.,4.,.743)
 warp=g.add(g.mul(down,.972),g.mul(lea,.317),g.mul(ruffle,.163))
 dyed=g.mix(low,high,g.map(warp,.419,.994,.0,1.))
 dyed=g.tint(dyed,g.mul(g.madd(linen,.846,.692),g.madd(fuzz,.76,.639),g.madd(twill,.047,1.)))
 lint=g.map(g.add(lea,g.mul(fuzz,.85),g.mul(ruffle,.351)),1.364,1.688,.0,.845)
 dyed=g.mix(dyed,accent,lint)
 normal=g.bump(fuzz,.000268,.641)
 normal=g.bump(linen,.00198,.686,normal)
 normal=g.bump(twill,.000153,.313,normal)
 normal=g.bump(g.madd(ruffle,.863,.131),.00167,.446,normal)
 rough=g.madd(lea,.218,.549)
 g.result(g.bsdf(dyed,rough,.021,normal,Sheen_Weight=.095,Sheen_Tint=accent,Sheen_Roughness=.69,Specular_IOR_Level=.112))
 return m

def fittings(a,B):
 from cast.regalia import applied
 # Individual hardware, set into, rather than floating above, the same
 # broad leather and oxidised metal. Nothing printed over the costume.
 g=a.group('Road • hand chased buckle and tongue',.000307)
 H=a.H
 brass=surface('Mantle • hammered hardware','#a17741',.333,.743,repeat=.069,bump=.000059,locked=True)
 foil=surface('Mantle • satin black','#3e3231',.376,.519,repeat=.041,bump=.000043,locked=True)
 accent=surface('Mantle • blue smoke','#1d3938',.367,.316,repeat=.036,bump=.000046,locked=True)
 with g.xf((0.,(-.013-.096*B.b)*H,(B.mid-.006)*H),s=H):
  if a.edition==19:
   g.extrude([(-.022,-.006),(-.014,-.011),(.014,-.011),(.022,-.006),(.022,.006),(.014,.011),(-.014,.011),(-.022,.006)],-.0108,.0022,brass)
   with g.xf((0,-.0117,0),r=(pi*.5,.0,.0)):
    g.cyl((.0,.0,.0),.0107,.0038,foil,24)
    g.hoop((.0,.0,.0021),.00987,.00062,brass,32,7)
    g.cyl((.0,.0,.0023),.00731,.0031,accent,8)
    g.hoop((.0,.0,.0038),.00733,.00038,brass,24,6)
    g.oval((.0,.0,.0039),(.00517,.0067,.0017),a.gem,24,12)
  if a.edition==21:
   g.rounded((0.,-.0099,0.),(.0531,.0038,.0278),.0057,foil,'XZ')
   for s in [-1.,1.]:
    g.rounded((s*.01761,-.012,0.),(.009,.0032,.0256),.0027,brass,'XZ')
    for k in [-1.,1.]:g.oval((s*.0176,-.014,.007*k),(.0014,.0008,.00137),a.black,14,7)
   g.rounded((0.,-.012,0.),(.021,.0031,.018),.0027,a.strap,'XZ')
   g.rounded((0.,-.0133,0.),(.021,.0022,.0023),.00084,brass,'XZ')
  if a.edition==18:
   g.rounded((0.,-.0101,0.),(.047,.0039,.0237),.0035,brass,'XZ')
   g.rounded((0.,-.0121,0.),(.0417,.0027,.0167),.0029,a.strap,'XZ')
   with g.xf((0.,-.01451,0.),r=(pi*.5,.0,.0)):
    for k in (-1,1):
     g.hoop((.014*k,.0,.0),.00312,.00065,foil,26,7)
     g.cyl((.014*k,.0,.0003),.0019,.0012,a.black,18)
   g.rounded((-.009,-.0153,0.),(.033,.0027,.0031),.0014,a.silver,'XZ')
 D=.096*B.b;R=.115*B.b
 for side in (-1.,1.):
  for j in range(11):
   t=side*(.226+.0264*j)
   x=(R+.00038)*sin(t);y=-.013-(D+.00044)*cos(t)
   centre=B.mid+.004*sin(t-.3)-.003*cos(2*t)
   for i in (-1.,1.):
    g.rod((x*H,y*H,(centre+.0114*i-.0018)*H),((x+.00166*side*cos(t))*H,(y+.001412*side*sin(t))*H,(centre+.0114*i-.0018)*H),.000464,a.thread,5)
 applied(a,g,'Base')

