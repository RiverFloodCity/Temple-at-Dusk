"""Seven pairs of sensory tendrils. The upper shafts articulate with the skull,
then fan over the two shoulders. Transverse restraints and pigmentation are
swept on the same rest surface, and the extrema are baked into shape keys.
An interleaved pair of arcs behind the collar distributes the long strands
over the tailored recess in the eleventh seat. Dimensions in mm."""
from atelier.nautilus import origin,pattern
from atelier.cutter import *
from atelier.ease import sf,ease,skinning
roots=[
 [(22,49,78,14.),(26,79,49,26.),(27,103,6,26.3)],
 [(56,42,57,18.),(63,74,29,27.),(65,91,-7,28.)],
 [(92,15,23,16.),(95,48,9,27.1),(99,64,-26,29.2)],
 [(88,5,-10,17.),(92,28,-28,26.),(99,45,-57,27.)],
 [(75,-31,-45,17.),(87,-32,-67,27.),(96,-39,-89,29.)],
 [(45,22,-36,14.),(54,45,-50,24.),(59,66,-79,27.)],
 [(14,33,-12,14.),(18,47,-46,24.),(18,60,-87,25.)]]
def fen(j,s,chair):
 p=list(roots[j])
 # The two long frontal leads come out of the lower nape, cross the
 # collar horizontally, then roll inwards across the heavier lapels.
 if j==4:
  p.extend([(113,-72,-107,31.),(128,-126,-138,34.),(139,-184,-171,34.),
     (149,-252,-192,32.),(156,-298,-243,30.),(149,-308,-314,28.),
     (141,-295,-401,27.),(132,-272,-488,26.),(126,-258,-552,25.)])
  if chair:
   p.extend([(117,-264,-588,24.),(100,-297,-614,22.),(88,-359,-626,20.),
   (96+s*13,-421,-643,18.6),(102+s*19,-482,-644,14.3),(104+s*9,-535,-667,8.71),(103+s*11,-548,-678,1.31)])
  else:
   p.extend([(132,-264,-601,24.),(148,-291,-673,21.7),(162,-319,-768,19.),
      (177,-331,-843+17*s,15.),(193,-334,-945+19*s,11.1),(191,-329,-982+16*s,3.46),(191,-327,-986+16*s,.774)])
  return p
 k={0:0,1:1,2:2,3:2,5:1,6:0}[j]
 a=k*54.+27.
 # Behind the neck, the inner shafts reach the shoulder first.
 outer=j<=2
 lift=(48. if outer else 0.)
 dy=51. if outer else 0.
 e=.9+.08*sin(j*2+s*.6)
 if outer:
  p.extend([(a*.912,153.-11*k,-49.-6*k,26.),(a*.932,196.-12*k,-101.,25.)])
 else:
  p.extend([(a*.938,110.-8.*k,-102+6*k,25.)])
 p.extend([(a,168.+lift-16.*k,-142.,25.),
    (a*1.039,207.+dy-13.9*k,-188.,24.),(a*1.142,250.+dy-12.*k-13.*chair,-236.,23.4),
    (a*1.233,269.+dy-13.*k-22.*chair,-302.,22.1),(a*1.29,262.+dy-14.6*k-76.*chair,-364.,21.7),
    (a*1.317,246.+dy-18.4*k-83.*chair,-451.,21.1),
    (a*1.211,249.+dy-14.2*k-87.*chair,-516.,19.9)])
 if chair:
  p.extend([(a*1.067,228.+dy-15.*k-58.,-563.+6*k,16.),
    (a*.939,189.+dy-8.*k,-603.+15.*k+9.*s,9.2),(a*.909,202.+dy-7.*k,-616.+16.*k+8.*s,1.21)])
 else:
  p.extend([(a*1.271,261.+dy-9.*k,-597.+5.*k,18.1),
    (a*1.234,279.+dy-13.*k,-677.+5.*k,14.7),(a*1.3,300.+dy-11.*k,-768.*e+6.*s+44.*(not outer),11.2),
    (a*1.337,311.+dy-10.6*k,-824.*e+13.*s+44.*(not outer),2.821),(a*1.342,311.+dy-10.3*k,-829.*e+14.*s+44.*(not outer),.681)])
 return p
def drift(p,b):
 # Nonuniform cubic, slope from both incident chords. The crossing at
 # the shoulders is rigid. Lower down, sparse sections permit a long bend.
 i=np.clip(np.searchsorted(b[0],b[1])-1,0,len(p)-2)
 f=b[0];h=f[i+1]-f[i];u=((b[1]-f[i])/h)[:,None]
 j=np.maximum(0,i-1);k=np.minimum(len(p)-1,i+2)
 d0=(p[i+1]-p[j])*(h/(f[i+1]-f[j]))[:,None]
 d1=(p[k]-p[i])*(h/(f[k]-f[i]))[:,None]
 return (1.+2.*u)*(1.-u)**2*p[i]+(3.-2.*u)*u*u*p[i+1]+u*(1.-u)*((1.-u)*d0-u*d1)
def unit(u):return u/np.maximum(1.e-9,np.linalg.norm(u,axis=-1,keepdims=True))
class Cord(ease):
 def __init__(self,a,s,S,j,materials):
  self.s=s;self.j=j;self.chair=a.form=='chair';self.a=a
  self.N=(32 if not a.lod else 24) if j in (2,4) else 22 if a.lod<2 else 16
  self.base=np.asarray(origin(a))
  p=np.asarray(fen(j,s,self.chair))
  p[:,0]*=s
  # The first section is buried in the lobe. At the ferrules the
  # diameter increases sharply and steps down across three metal bands.
  u=np.r_[0.,np.linalg.norm(p[1:,:3]-p[:-1,:3],axis=1).cumsum()]
  f=np.linspace(0.,u[-1],83 if j==4 else 63)
  block=[];self.rho=np.zeros(len(f))
  if j==4 or j in (2,3,1):
   for d in [u[-1]*(.691 if j==4 else .81),139. if j!=4 else 0.]:
    if not d:continue
    for i in range(3 if d>200 else 1):
     t=d+i*21.-(20.5 if d>200 else .0)
     block.append((t-5.61,t+5.61))
     f=f[np.abs(f-t)>8.6]
     f=np.r_[f,t+np.array([-7.43,-6.04,-5.61,-4.64,-3.76,0.,3.76,4.64,5.61,6.04,7.43])]
  f=np.sort(f);self.L=len(f);self.b=(u,f)
  self.scale=f/u[-1]
  self.row=p
  self.peaks=np.zeros_like(f)
  t=.5*(f[:-1]+f[1:])
  mi=np.zeros(len(t),'i')
  for l,r in block:
   h=(l+r)*.5
   mi[np.abs(t-h)<6.01]=2
   mi[np.abs(t-h)<4.16]=1
   mi[(np.abs(t-h)>5.81)&(np.abs(t-h)<7.31)]=3
   self.peaks+=2.683*sf(abs(f-h),6.17,4.61)+.644*sf(abs(f-h),4.8,3.64)
  self.zeta=np.linspace(0.,tau,self.N,endpoint=False)[None]
  xyz=drift(p,self.b);self.xyz=xyz
  self.blend=sf(f,(260. if j==4 else 300.),(94. if j==4 else 73.))
  rest=self.form(xyz)
  W=[linear_combo('Chest','Head',z) for z in self.blend for i in range(self.N)]
  ob=surfaceloft(a,'Head tails • '+('Lobe %02d'%(j+1))+'  /  '+S,list(rest),materials,weights=W,wrap=True,subd=1 if j==4 and a.lod==0 else 0,sections=lambda i,k:int(mi[i]))
  q=rest.reshape(-1,3)-self.base
  wash=np.sin(self.zeta*5.+f[:,None]*.019)*.143+np.cos(self.zeta*13.-f[:,None]*.033)*.091
  dark=sf(self.scale,.68,.991)[:,None]
  relief=wash-.219*dark
  if 'lagoon' in sc().get('Variant','').split('+'):
   t=sf(self.scale,.666 if j==4 else .784,.873 if j==4 else .984)
   attr(ob,'Waterline','FLOAT','POINT',np.repeat(t,self.N))
  pattern(ob,q,np.c_[relief.ravel(),(relief-.216*dark).ravel(),wash.ravel()*.047])
  super().__init__(a,ob,s,None,None)
  if not hasattr(a,'patterns'):a.patterns=[]
  a.patterns.append(self)
 def form(self,xyz):
  S=self.s;j=self.j
  line=xyz[:,:3]
  dx=unit(np.gradient(line,self.b[1],axis=0))
  # A running frame on a sloping, rounded strand. Width is invariant under pose.
  axis=unit(np.cross(dx,np.array([1.,0.,0.])))
  side=np.cross(dx,axis)
  t=self.scale[:,None];a=self.zeta
  radius=xyz[:,3:4]+self.peaks[:,None]
  ribs=.018*np.sin(a*6.+t*4.37)+.021*np.sin(a*8.-t*5.17+S*1.17)
  ribs+=.013*np.sin(17.9*t+.783*np.sin(a*3)+j)+.016*np.cos(t*64.2+1.363*np.cos(a*3.14))
  r=radius*(1.+ribs)
  p=line[:,None,:]+axis[:,None,:]*(np.cos(a)*r)[:,:,None]+side[:,None,:]*(np.sin(a)*r)[:,:,None]
  return self.base+p*.001
 def capture(self,f,D):
  cx=D['Chest'].inverted();T=cx@D['Head']
  H=self.a.H;sig=self.s;j=self.j
  forward={k:cx@D[k] for k in self.n}
  x,r=skinning(self.n,self.weights,forward,self.v)
  p=self.row.copy()
  # Inertia of the long weighted ends. Use the inclination of the chest
  # and axial acceleration, with progressively more lag in the hanging tips.
  dist=self.b[0]
  weight=sf(dist,316. if j==4 else 298.,86.)
  mat=np.array(T.to_3x3());delta=(np.array(T@V(self.base))-self.base)*1000.
  upper=p[:,:3]@mat.T+delta
  angle=atan2(mat[1,0],mat[0,0])
  fraction=sf(dist,76.,283.)*sf(dist,496.,216.)
  p[:,:3]+=(upper-p[:,:3])*weight[:,None]
  # Open the throat as a shoulder recedes under the cheek. The strands
  # follow the changing plane before sliding down onto the garment.
  if j==4:
   p[:,0]+=sig*(49.*abs(angle)*fraction)
   p[:,1]-=(46.+17.*sig*angle)*abs(angle)*fraction
  else:
   p[:,1]+=abs(angle)*(77.+24.*sig*angle)*fraction
  progress=sf(dist,243.,dist[-1])
  g=np.array(cx.to_3x3())@np.array((0.,0.,-1.))
  p[:,0]+=progress*((58. if self.chair else 178.)*g[0]+angle*(16. if j==4 else -9.7))
  p[:,1]+=progress*((51. if self.chair else 96.)*g[1]+angle*sig*4.9)
  xyz=drift(p,self.b)
  for _ in range(3):xyz[1:-1,:3]+=.229*(xyz[2:,:3]+xyz[:-2,:3]-2.*xyz[1:-1,:3])
  ideal=self.form(xyz).reshape(-1,3)
  dv=(r.transpose((0,2,1))@(ideal-x)[...,None])[:,:,0]
  self.frames[f]=dv
def crown(a):
 patina=surface('Nautolan • tin','523623',.311,.65,'brown_leather',.09,.314,.000088,locked=True)
 old=surface('Nautolan • old brass','a3894e',.285,.799,'grey_plaster_02',.114,.664,.000073,locked=True)
 dark=mat('Nautolan • braid','352725',.394,.043)
 for s,S in SIDES:
  for i in range(7):Cord(a,s,S,i,[a.rind,old,patina,dark])

