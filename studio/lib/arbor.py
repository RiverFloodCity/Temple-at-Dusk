"""A hand led crown. Branches carry arc-length bark coordinates; buds carry each fan of leaves."""
from lib.masonry import *
from mathutils.noise import noise as simplex
UP=V((0,0,1))
def unit(a):return a/np.maximum(1.e-8,np.linalg.norm(a,axis=-1,keepdims=True))
def radial(a,e=.0):return V((cos(a)*cos(e),sin(a)*cos(e),sin(e)))
def bark(pale=False):
 n='Old gold • '+('exposed grain' if pale else 'weathered wood')
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,'#715241')
 uv=g.node('TexCoord').outputs['UV']
 xyz=g.node('TexCoord').outputs['Object']
 tone=g.tex(findmap('bark_willow_02','diff'),uv).outputs[0]
 d=g.tex(findmap('bark_willow_02','disp'),uv,'Non-Color').outputs[0]
 large=g.noise(xyz,1.624,4,.64,.275)
 dust=g.noise(xyz,29,3,.637,.25)
 k=g.wire(g.node('RGBToBW'),tone)
 k=g.add(g.mul(k,1.604),g.mul(large,.372),g.mul(d,.26),-.17)
 v=g.ramp(k,[(.015,'#161323'),(.167,'#2b2b30'),(.319,'#47423f'),(.511,'#6b6662'),(.719,'#8a7970'),(.975,'#b99c83')] if not pale else [(.01,'#29201f'),(.178,'#544139'),(.435,'#987c5b'),(.846,'#ba9f74')])
 var=g.noise(xyz,8.43,3,.664,.46)
 mask=g.map(g.add(g.mul(var,.73),g.mul(large,.27)),.593,.699,.0,.64)
 v=g.mix(v,g.tint('#5d5c43',g.madd(dust,2,.17)),mask)
 grafted='graft' in sc().get('Variant','').split('+')
 if grafted:
  hollows=g.node('Attribute',attribute_name='Hollows').outputs['Fac']
  v=g.tint(v,g.map(hollows,.1,.983,1.,.308))
  v=g.mix(v,'#30232a',g.map(hollows,.313,.981,0.,.38))
 nrm=g.bump(d,(.036 if grafted else .052) if not pale else .031,.62)
 nrm=g.bump(dust,.0076,.41,nrm)
 nrm=g.bump(g.noise(xyz,358,3),.0011,.29,nrm)
 g.result(g.bsdf(v,g.madd(large,.25,.519),.017,nrm,Specular_IOR_Level=.285))
 return m
def graft(large,materials):
 d=np.load(AS/'derived'/'graft.npz')
 p,Q=d['P'],d['Q']
 me=db.meshes.new('One cambium')
 me.vertices.add(len(p))
 me.vertices.foreach_set('co',p.ravel())
 me.loops.add(Q.size);me.loops.foreach_set('vertex_index',Q.ravel())
 me.polygons.add(len(Q));me.polygons.foreach_set('loop_start',np.arange(len(Q),dtype='i')*4)
 me.polygons.foreach_set('use_smooth',np.ones(len(Q),np.bool_))
 for ma in materials:me.materials.append(ma)
 mi=d['M'].astype('i')
 if 'resin' in sc().get('Variant','').split('+'):mi[mi==2]=0
 me.polygons.foreach_set('material_index',mi)
 me.update(calc_edges=True)
 layer=me.uv_layers.new(name='Grain')
 layer.data.foreach_set('uv',d['UV'].ravel())
 ob=obj(large.name,me,large.co,large.root)
 attr(ob,'Hollows','FLOAT','POINT',d['A'].astype('f')/255)
 return ob

def inlay(major,collection,root,source,mat,motion):
 # Lines of sap are thinner than the tessellation of the bole.
 # Fit separate tubes to the finished, unanimated surface.
 from mathutils.bvhtree import BVHTree
 d=np.load(AS/'derived'/'graft.npz')
 tree=BVHTree.FromPolygons(d['P'].tolist(),d['Q'].tolist())
 g=Fibres(collection,root,'Honey • resin in the grain',[mat],random.Random(531))
 for branch in source:
  points=[]
  def end():
   if len(points)>5:
    for j in [0,1,-2,-1]:
     p,r=points[j];points[j]=(p,r*(.29 if j in (0,-1) else .723))
    g.stem(points,8,jitter=.121)
   points.clear()
  for i in range(1,len(branch)):
   p0,r0=branch[i-1];p1,r1=branch[i]
   steps=max(2,round((p1-p0).length/.016))
   for k in range(steps):
    p=p0.lerp(p1,k/steps)
    q,n,t,d0=tree.find_nearest(p)
    r=min(.0137,lerp(r0,r1,k/steps)*.864)
    if d0>r+.031 or (p-q).dot(n)<-.028:
     end();continue
    m=q-n*(r*.44)
    if points and (m-points[-1][0]).length>.029:end()
    if not points or (m-points[-1][0]).length>.006:points.append((m,r))
  end()
 o=g.build()
 if o and motion:gust(o)
def leafmat():
 n='Honey leaf • thin and translucent'
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,'#e9ad41')
 uv=g.node('TexCoord').outputs['UV'];x,y,z=g.xyz(uv)
 hue=g.node('Attribute',attribute_name='Season').outputs['Fac']
 seed=g.noise(uv,6.3,2,.59,.309)
 sat=g.add(g.mul(seed,.138),-.079,hue,g.mul(y,.107))
 v=g.ramp(sat,[(0,'#44261c'),(.15,'#65621b'),(.276,'#a89917'),(.411,'#ceb12c'),(.574,'#eace37'),(.716,'#fde352'),(.841,'#ffee97'),(1.,'#ffedb3')])
 mid=g.val('ABSOLUTE',g.add(x,-.5))
 vein=g.map(mid,.009,.029,.56,0)
 lateral=g.val('FRACT',g.madd(g.add(y,g.mul(mid,-.43)),8,.31))
 vein=g.add(vein,g.map(lateral,.038,.136,.26,0))
 v=g.mix(v,'#582807',vein)
 cut=g.mul(g.map(mid,.396,.528,0,1),g.map(seed,.29,.63,0,.36))
 v=g.mix(v,'#6f3a0b',cut)
 nrm=g.bump(vein,.00059,.57)
 base=g.bsdf(v,.399,.0,nrm,Sheen_Weight=.16,Sheen_Roughness=.628,Sheen_Tint='#ffe39f',Specular_IOR_Level=.341)
 soft=g.node('BsdfTranslucent');g.set(soft,0,g.tint(v,(1.92,1.3,1.049)))
 g.result(g.blend(.398,base,soft))
 return m
def draw(points,steps=4,rumple=0,seed=0):
 q=[(V(w[:3]),w[3]) for w in points]
 out=[]
 length=0.
 for i in range(len(q)-1):
  (p0,r0),(p1,r1),(p2,r2),(p3,r3)=[q[min(len(q)-1,max(0,j))] for j in (i-1,i,i+1,i+2)]
  t1=(p2-p0).normalized()*(p2-p1).length*.927
  t2=(p3-p1).normalized()*(p2-p1).length*.927
  for j in range(steps):
   u=j/steps
   p=p1.lerp(p2,smooth(u))+t1*u*(1-u)**2-t2*u*u*(1-u)
   r=lerp(r1,r2,.5*(smooth(u)+u))
   if rumple:
    p+=V((simplex(p*1.537+V((4,0,seed))),simplex(p*1.331+V((0,1.77,seed))),simplex(p*1.77+V((7,2,seed)))))*rumple
   out.append((p,r))
 out.append(q[-1])
 return out

class Fibres:
 def __init__(self,co,root,name,mats,R):
  self.co=co;self.root=root;self.mats=mats;self.name=name
  self.v=[];self.f=[];self.uv=[];self.mi=[]
  self.r=R
 def stem(self,profile,n=14,jitter=.137,id=0,twist=.262,spiral=0,mult=1.,cap=True):
  U=self.r.uniform;phi=U(0,tau)
  old=None;u0=U(0,1);v0=U(0,1);oldr=0
  first=len(self.v);base=profile[0][1]
  delta=max(.33,min(2.3,base*4.71))
  th=0.
  for j,(p,r) in enumerate(profile):
   d=(profile[min(j+1,len(profile)-1)][0]-profile[max(j-1,0)][0]).normalized()
   r*=mult
   if not j:X=d.orthogonal().normalized()
   else:X=D.rotation_difference(d)@X
   D=d.copy()
   Y=d.cross(X).normalized()
   ds=(p-old).length if j else 0.
   v=v0+ds/delta
   rr=lerp(base,r,.713)
   th+=ds*(twist+spiral*cos(v*2.29+phi))
   mk=len(self.v)
   for i in range(n):
    k=tau*i/n
    t=k+th+.129*sin(v*4.11+phi)
    u=t+.204*sin(3*t+phi+v*2.16)+.106*sin(5*t-.77*v)
    shape=.39*sin(2*t+phi)+.54*cos(3*t+v*.72)+.363*cos(5*u+.7*phi)+.226*sin(7*t-1.)+.244*sin(11*u+2.66*v)+.09*sin(17*t)+.076*cos(31*t+v*2.15)
    a=r*(1.+jitter*shape)
    pt=p+(X*cos(k)+Y*sin(k))*a
    if n>=19:
     pt+=d*(a*.0293*sin(4*t+phi+17*v))
     pt+=(X*cos(k)+Y*sin(k))*min(.057,r*.212)*(simplex(pt*7.32)*.701+simplex(pt*16.31)*.41)

    self.v.append(tuple(pt))
    if j:
     i0=mk+i;i1=mk+(i+1)%n
     self.f.append((i0-n,i1-n,i1,i0))
     self.mi.append(id)
     # Constant U per branch at every joint prevents grain direction from fanning outward.
     a0=u0+i/n*tau*base/delta;a1=u0+(i+1)/n*tau*base/delta
     self.uv.extend([(a0+oldr,v0),(a1+oldr,v0),(a1+.274*th,v),(a0+.274*th,v)])
   oldr=.274*th;v0=v;old=p
  if cap:
   self.f.append(tuple(range(first+n-1,first-1,-1)));self.f.append(tuple(range(mk,mk+n)));self.mi.extend((id,id));self.uv.extend([(.2,.3)]*(n*2))
 def build(self,subd=0):
  if not self.f:return
  return mesh(self.name,self.v,self.f,self.mats,self.co,self.root,sm=True,idx=self.mi,uvs=self.uv,subd=subd)
def gust(ob,scale0=1.,leaves=False):
 if ob is None:return
 # Four independent low order deformation modes plus a brief gust. Rest data stays editable.
 points=ob.data.vertices
 raw=np.empty(len(points)*3,dtype='f');points.foreach_get('co',raw)
 xyz=raw.reshape(-1,3)
 x,y,z=xyz.T
 f=np.clip(np.sqrt((.978*x)**2+y**2)/7.4,.112,1.14)**1.44*np.clip((z-1.42)/2.35,0,1)
 w=(np.sin(x*.73+y*.462+z*.54)-.411*y)*.774
 ob.shape_key_add(name='Calm')
 modes=[('Dominant',np.cos(w),[.079,-.056,-.014],5.41,.422),('Swell',np.sin(w),[.079,-.056,-.014],5.41,1.993),('Tip • curl',np.sin(.78*x+.85*y-.381*z),[.033,.024,.041],2.13,4.1),('Breath',1.+np.cos(x*.65-y*.46)*.42,[.033,-.017,-.012],3.14,1.18)]
 if leaves:
  modes.extend([('Rustle',np.sin(3.642*x+y*1.93+4.21*z),[.015,-.012,.016],1.49,2.21),('Flutter',np.sin(12.62*y+1.681*x-6.39*z),[.007,-.008,.013],.691,1.51)])
 for name,shape,amp,period,phase in modes:
  k=ob.shape_key_add(name=name)
  k.slider_min=-1.;k.slider_max=1.1
  if name in ('Rustle','Flutter') and len(xyz)%11==0:
   shape=shape*np.tile(np.array([0,.125,.125,.125,.479,.479,.479,.811,.811,.811,1.],dtype='f'),len(xyz)//11)
  coord=xyz+(f*shape*scale0)[:,None]*np.array(amp,dtype='f')[None,:]
  k.data.foreach_set('co',np.ascontiguousarray(coord,dtype='f').ravel())
  for frame in range(-4,sc().frame_end+9,4):
   u=(frame-1+(144 if "followwind" in sc().get("Variant","").split("+") else 0))/24
   val=sin(tau*u/period+phase+.31*sin(u*1.248))*(.433+.559*math.exp(-((u-3.47)/1.325)**2))
   if name=='Breath':val=math.exp(-((u-3.77)/1.2)**2)
   key(k,'value',frame,val)
def spray(co,root,where,directions,sides,lengths,colors,ground=False,motion=True,nm='Boughs • autumn'):
 if not where:return
 q=np.array(where);a0=unit(np.array(directions));b0=unit(np.array(sides))
 z=unit(np.cross(a0,b0))
 b0=unit(np.cross(z,a0))
 L=np.array(lengths)[:,None];col=np.array(colors)
 v0=[(0.,0.,0.)];rings=[(.214,.17),(.543,.299),(.807,.226)]
 for y,r in rings:
  for s in [-1,0,1]:v0.append((y,r*s,(.082 if not s else .16)*sin(pi*y)-.126*y*y))
 v0.append((1.,-.043,-.283))
 v0=np.array(v0)
 A=a0*L;B=b0*L;C=z*L
 if ground:C*=.37;A[:,2]*=.29
 loc=q[:,None,:]+A[:,None,:]*v0[None,:,0:1]+B[:,None,:]*v0[None,:,1:2]+C[:,None,:]*v0[None,:,2:3]
 if ground:loc[:,:,2]-=np.min(loc[:,:,2],axis=1)[:,None]-q[:,None,2]
 f=np.array([(0,2,1,0),(0,3,2,0),(1,2,5,4),(2,3,6,5),(4,5,8,7),(5,6,9,8),(7,8,10,7),(8,9,10,8)])
 # normal points through the coloured face
 f=f[:,::-1]
 uv0=np.array([(.5,.0),(.0,.214),(.5,.214),(1,.214),(0,.543),(.5,.543),(1,.543),(0,.807),(.5,.807),(1,.807),(.5,1.)])
 # explicit triangles at tips
 tris=f[[0,1,6,7]][:,:3]
 quads=f[[2,3,4,5]]
 l=len(loc);vs=loc.reshape((-1,3))
 fs=[];uv=[]
 me=db.meshes.new(nm);me.vertices.add(len(vs));me.vertices.foreach_set('co',np.ascontiguousarray(vs,'f').ravel())
 polys=((np.arange(l)[:,None]*11+np.r_[tris.ravel(),quads.ravel()][None,:]).astype('i'))
 st=(np.arange(l)[:,None]*28+np.array([0,3,6,9,12,16,20,24])).astype('i')
 me.loops.add(l*28);me.loops.foreach_set('vertex_index',polys.ravel())
 me.polygons.add(l*8);me.polygons.foreach_set('loop_start',st.ravel())
 me.polygons.foreach_set('use_smooth',np.ones(l*8,dtype=np.bool_))
 me.update(calc_edges=True)
 uv=me.uv_layers.new(name='Ribs');uv.data.foreach_set('uv',np.tile(uv0[np.r_[tris.ravel(),quads.ravel()]].astype('f'),(l,1)).ravel())
 me.materials.append(leafmat())
 ob=obj(nm,me,co,root)
 attr(ob,'Season','FLOAT','POINT',np.repeat(col,11))
 if motion:gust(ob,1.,True)
 return ob


class OldTree:
 def __init__(self,co,root,key0=827,winter=False,still=False,light=False,rich=False):
  self.co=co;self.root=root;self.R=R=random.Random(key0);self.U=U=R.uniform
  self.light=light
  self.winter=winter
  self.sun=mat('Sap • gold in the fissures','#ca9334',.44,.23,glow='#ffbd4b',power=.244)
  mats=[bark(),bark(True),self.sun]
  self.main=Fibres(co,root,'Age • bole & fluted grain',mats,R)
  self.branch=Fibres(co,root,'Cambium • lateral branchwork',mats,R)
  self.micron=Fibres(co,root,'Branches • spurs and twigs',mats,R)
  self.where=[];self.directions=[];self.sides=[];self.lengths=[];self.colors=[]
  self.shorts=[];self.sprigs=0;self.resin=[]
  self.bole()
  self.crown()
  if rich and not winter:self.canopy()
  major=graft(self.main,mats) if 'graft' in sc().get('Variant','').split('+') else self.main.build()
  if 'resin' in sc().get('Variant','').split('+'):
   inlay(major,co,root,self.resin,self.sun,not still)
  wood=self.branch.build()
  stem=self.micron.build()
  if not still:
   gust(major)
   gust(wood)
   gust(stem)
  self.foliage=spray(co,root,self.where,self.directions,self.sides,self.lengths,self.colors,motion=not still)
  print('ANCIENT TREE • sprays',self.sprigs,'leaves',len(self.lengths),'branch faces',len(self.branch.f)+len(self.micron.f)+len(self.main.f),flush=True)
 def spine(self,profile,twist=1.,veins=8,root=False):
  U=self.U
  rough=7 if root else 12
  path=draw(profile,rough,.027 if root else .039,U(1,8))
  self.main.stem(path,31 if root else 96,.187,twist=.42*twist,spiral=.143)
  # The flutes follow the curvature of the trunk. Some begin below grade and break into narrower seams.
  normals=[]
  z=0.
  for j,(p,r) in enumerate(path):
   d=(path[min(j+1,len(path)-1)][0]-path[max(j-1,0)][0]).normalized()
   if not j:X=d.orthogonal().normalized()
   else:
    X=D.rotation_difference(d)@X;z+=(p-path[j-1][0]).length
   D=d.copy()
   normals.append((X,d.cross(X).normalized(),z))
  for idx in range(veins):
   phase=idx*tau/veins+U(-.16,.16)
   weight=U(.125,.344)
   height=U(.784,1.012)
   width=U(.13,.36)
   phi=U(-pi,pi)
   idx0=int(U(0,len(path)*.32));idx1=int(U(len(path)*.58,len(path)))
   if idx%2==0:idx0=0;idx1=len(path)
   if idx1-idx0<3:continue
   flute=[];seam=[]
   for j in range(idx0,idx1):
    p,r=path[j];X,Y,z=normals[j]
    twist0=.58 if root else .923
    t=phase+twist*twist0*z+.34*sin(1.68*z+.2*phase)+.259*cos(z+phi)
    n=X*cos(t)+Y*sin(t)
    w=step(j,idx0,idx0+4)*step(j,idx1,idx1-6)
    m=p+n*(r*(height+.045*cos(phi+z*4.131))*(.726+.274*w))
    b=weight*r*(.797+.249*cos(phi+4.25*z))*(.223+.777*w)
    flute.append((m,b))
    seam.append((m+n*b*(.859+.228*sin(3.514*z+phi)+.142*cos(13.*z+phi))+d*.021*sin(19*z),b*.078*(.749+.45*sin(phi+6.18*z))+.0015))
   self.main.stem(flute,10 if root else 19,.19,1 if idx%6==2 or idx%12==5 else 0,twist=.397)
   if idx%4 in [1,2,3] and not root:
    self.resin.append(seam)
    self.main.stem(seam,6,jitter=.236,id=2)
  return path
 def bole(self):
  A=self.spine([(0,0,-.39,1.22),(-.07,.093,.095,1.144),(.081,.005,.578,1.03),(.313,-.121,1.4,.771),(.189,-.451,2.03,.586),(-.115,-.133,2.54,.61),(-.149,.326,3.206,.536),(.074,.395,3.9,.651),(.247,.104,4.46,.773),(.134,-.215,4.77,.657),(.034,-.16,5.291,.591),(.027,.216,5.927,.378),(-.083,.569,6.483,.264),(-.356,.731,7.019,.127)],-.876,17)
  self.spine([(-.611,-.481,.084,.526),(-.738,-.591,.923,.369),(-.87,-.842,1.475,.349),(-.838,-.834,1.977,.357),(-.541,-.627,2.473,.353),(-.211,-.172,2.748,.334),(-.456,.172,3.141,.317),(-.818,.441,3.6,.346),(-.506,.39,4.153,.287),(-.232,.051,4.26,.276),(.224,-.326,4.52,.373),(.354,-.632,5.06,.267),(.248,-.623,5.449,.306),(-.119,-.5,5.881,.258),(-.193,.075,6.037,.137)],.967,7)
  self.spine([(-.238,.825,.096,.583),(-.456,.978,.434,.493),(-.587,.941,1.142,.321),(-.738,.739,1.423,.32),(-.711,.156,1.731,.277),(-.681,-.641,2.291,.259),(-.552,-.819,2.643,.236),(.261,-.558,3.077,.196),(.493,.267,3.291,.172),(.126,.511,4.062,.154)],-.76,6)
  # Dedicated roots run under and through the rest of the flare instead of meeting the ground at a cylinder.
  U=self.U;R=self.R
  for j in range(15):
   a=j*tau/15+U(-.13,.13)
   w=U(.157,.424)
   if j in [0,5,9,13]:w=U(.428,.53)
   t=U(-.52,.61);r=U(2.11,2.79)
   pts=[]
   for m,g,h,k in [(.25,-.63,U(1.462,2.088),.267),(.817,-.512,U(.691,1.276),.78),(1.172,-.181,.524,1.),(1.458,-.092,.188,.76),(r*.804,.107,.035,.47),(r,.026,-.012,.318),(r+.213,.08,-.081,.043)]:
    p=radial(a+g*t+U(-.118,.118))*m
    if k>.76:p.x+=.062
    pts.append((*p[:2],h+U(-.036,.027),w*k))
   self.spine(pts,U(-1.,1.),R.randint(2,4),True)
   for k in range(3):
    t=R.choice([3,4,4,5]);q=V(pts[t][:3])
    dir0=(q-V(pts[t-1][:3])).normalized()
    v=radial(a+(-1 if k==0 else 1)*U(.48,1.067))
    ls=[]
    for u in np.linspace(0.,1.,9):
     p=q.lerp(q+v*.836,u)+dir0*(sin(pi*u)*.212)+V((0,.066*sin(9*u),0))
     p.z=lerp(q.z,-.073,u)+.051*sin(u*9.5)
     ls.append((p,pts[t][3]*(.618-.579*u)))
    self.main.stem(ls,9,.19)
  # Healing over old cuts, a handful of visible whorls and split burls
  for p,n,r in [((-.721,-.255,2.131),(-.967,-.45,.284),.198),((-.64,.667,3.445),(-1.,.32,.1),.237),((-.427,-.538,4.802),(-1.,-.44,.211),.258),((.712,.36,1.127),(1.,.4,.715),.231),((.739,.582,4.323),(.8,.741,.28),.191)]:
   axis=V(n).normalized();pos=V(p)
   X=axis.orthogonal().normalized();Y=axis.cross(X)
   for j in range(3):
    ring=[]
    for k in np.linspace(0,tau,39):
     t=r*(1.04-.318*j+.076*cos(5*k))
     a=pos+X*(cos(k)*t)+Y*(sin(k)*t*1.39)+axis*r*(.15-.106*j+.24*sin(3*k))
     ring.append((a,(.192+.047*sin(2*k))*r))
    self.main.stem(ring,13,.143,id=int(j==1))
 def crown(self):
  # Pressure and age: the two lowest limbs have sagged. The uppermost is the youngest.
  beams=[
   [(.03,.18,3.927,.493),(-.102,.83,4.403,.483),(-.083,1.643,4.648,.334),(-.34,2.36,4.161,.276),(-.67,3.279,3.92,.218),(-.314,4.34,4.579,.167),(-.493,5.32,4.981,.119),(-.718,6.505,4.831,.079),(-.764,7.531,5.079,.038)],
   [(-.21,-.02,3.243,.351),(-.04,-.762,3.401,.322),(.346,-1.311,3.808,.298),(.622,-1.941,3.631,.222),(.82,-2.76,3.382,.195),(1.39,-3.571,3.702,.163),(1.7,-4.41,3.682,.132),(2.62,-5.477,3.421,.047)],
   [(0,.06,4.458,.481),(-.54,-.891,4.908,.407),(-.713,-1.63,5.353,.362),(-.379,-2.294,5.218,.247),(-.429,-3.244,5.427,.198),(-1.039,-4.361,5.912,.158),(-1.63,-5.481,5.677,.11),(-1.48,-6.525,6.051,.073),(-1.72,-7.59,6.067,.038)],
   [(.165,-.216,5.02,.411),(.61,-.641,5.791,.337),(.55,-.817,6.401,.229),(.257,-1.331,6.916,.172),(.588,-2.45,6.918,.138),(.64,-3.64,7.184,.11),(1.521,-4.366,7.899,.08),(1.896,-5.011,7.855,.04)],
   [(.163,-.25,5.104,.411),(.272,.438,5.637,.309),(.531,1.156,5.763,.27),(.144,1.931,6.401,.226),(.014,2.732,6.476,.143),(-.413,3.481,6.47,.123),(-.502,4.398,6.901,.089),(-.714,5.708,7.49,.063),(-1.103,6.689,7.311,.029)],
   [(-.07,.393,6.032,.282),(-.302,.723,6.981,.226),(-.588,.539,7.276,.169),(-.936,.807,7.859,.135),(-.818,1.761,8.143,.09),(-.867,2.56,8.531,.041)],
   [(.138,-.114,5.367,.281),(-.41,-.38,5.901,.239),(-1.341,-.714,6.296,.209),(-1.942,-1.172,6.1,.157),(-2.846,-2.149,6.435,.119),(-3.327,-3.166,6.99,.061)],
   [(.074,.218,4.7,.292),(.95,.542,5.044,.274),(1.674,1.237,4.967,.204),(2.449,1.848,5.379,.186),(3.22,1.574,5.93,.172),(4.025,1.795,6.625,.124),(4.787,2.517,6.817,.05)],
   [(.007,-.237,4.27,.246),(.732,-.643,4.494,.267),(1.647,-1.084,4.66,.212),(2.66,-1.108,4.359,.194),(3.662,-1.897,4.171,.132),(4.116,-2.476,4.571,.09),(4.91,-2.641,5.13,.034)],
   [(-.072,.122,4.361,.293),(-.797,.689,4.493,.268),(-1.51,1.009,4.97,.226),(-2.081,1.61,5.34,.175),(-3.177,2.348,5.494,.14),(-3.72,2.861,5.081,.085),(-4.374,3.699,5.374,.035)]]
  R=self.R;U=self.U
  for ii,p in enumerate(beams):
   self.spine(p,U(-1.5,1.4),5 if ii<6 else 3)
   path=draw(p,5,.035,U(1,7))
   for j in range(7 if ii<5 else 5):
    a=(.255+.742*(j+.51)/ (7 if ii<5 else 5))+U(-.034,.037)
    k=min(len(path)-2,int(a*len(path)))
    start,w=path[k]
    d=path[k+1][0]-path[k-1][0]
    t=atan2(d.y,d.x)+(-1 if j%2==0 else 1)*U(.545,1.641)
    l=U(1.48,2.418)*(1.029-.338*a)
    pitch=U(-.397,.737)+.11
    if start.z<4.32:pitch=max(.06,pitch)
    if start.z>7.62:pitch=min(.378,pitch)
    self.twig(start,t,pitch,l,w*U(.392,.672),2,ii,j)
   q=V(p[-1][:3]);d=q-V(p[-2][:3])
   self.twig(q,atan2(d.y,d.x),U(.171,.684),U(1.,1.64),p[-1][3],1,ii,0)
 def canopy(self):
  # A second age of growth. Leaves on short side shoots never coincide with
  # the heavier rosettes at the end of last year's wood.
  R=random.Random(12945);U=R.uniform
  self.lengths=[l*U(.742,1.114) for l in self.lengths]
  def budlet(p,t,e,length,gold):
   n=R.randrange(3,7);r=U(.05,.19)
   for m in range(n):
    a=t+m*tau/n+U(-.232,.262)
    direction=radial(a,U(-.616,.573)+.203*e)
    v=radial(a+pi/2)
    b=Q(direction,U(-.63,.73))@v
    self.where.append(tuple(p));self.directions.append(tuple(direction));self.sides.append(tuple(b))
    self.lengths.append(length*U(.69,1.21))
    self.colors.append(gold+U(-.105,.091))
  for ls,t0,depth in self.shorts:
   length=U(.614,1.366)*(1.39 if depth==2 else .638)
   radiant=U(.86,1.83)
   angle=U(-pi,pi)
   count=R.randrange(2,6) if depth==2 else R.randrange(1,4)
   for j in range(count):
    idx=R.randrange(1,len(ls))
    p0,r=ls[idx];D=p0-ls[idx-1][0]
    t=atan2(D.y,D.x)+radiant*(-1 if j%2 else 1)
    e=U(-.76,.94)+.11
    L=length*U(.57,1.18)
    if p0.z<4.08:e=max(-.37,e)
    gold=U(.187,.672)+.031*(p0.z-4.)
    wood=[(p0,min(.027,max(.008,r*.392)))]
    bare=R.random()<.148
    p=p0
    for m in range(1,9):
     t+=U(-.38,.333)
     e+=U(-.115,.183)+.016*m
     v=radial(t,e)*(.124*L*U(.75,1.27))
     p=p+v
     wood.append((p,.0017+(.0163 if depth==2 else .009)*(1-m/8.)**1.68))
     if m<3 or R.random()>.833:continue
     a=t+(-1 if m%2 else 1)*U(.814,1.672)
     h=U(-.39,.84)
     stem=radial(a,h)*U(.076,.394)*L
     A=p+stem*.583;B=p+stem+UP*U(.014,.182)*L
     self.micron.stem([(p,.0058),(A,.0037),(B,.0014)],4,.082,cap=False)
     if not bare:
      size=U(.073,.162)
      for w in (A,B):
       budlet(w,a,h,size,gold)
      if R.random()<.84:budlet(p,t,e,size*.839,gold)
    self.micron.stem(wood,6 if depth==2 else 5,.172,cap=False)

 def twig(self,p,t,pitch,L,r,depth,ii,k):
  U=self.U;R=self.R
  theta=t;adv=pitch
  n=[4,5,7][depth];ls=[(p,r)]
  for j in range(n):
   t=theta*.293+.707*t+U(-.61,.617)
   pitch=pitch*.553+adv*.437+U(-.38,.47)+.031*j
   w=p+radial(t,pitch)*(L/n*U(.85,1.147))
   if w.z<2.736:w.z=p.z+.07
   r0=r*(1.-.852*(j+1)/n)
   ls.append((w,r0))
   p=w
  if depth>0:self.shorts.append((ls,theta,depth))
  full=draw([(*w,r0) for w,r0 in ls],3 if depth>1 else 2)
  (self.branch if depth else self.micron).stem(full,[5,8,12][depth],jitter=.179,id=int(R.random()<.136))
  if depth:
   for j in range(3 if depth>1 else 2):
    loc=min(n-1,int(n*(j+1.37)/(2.36+depth)))
    u,b=ls[loc];vi=u-ls[loc-1][0]
    th=atan2(vi.y,vi.x)+(-1 if j%2 else 1)*U(.226,1.37)
    if R.random()<.06:continue
    self.twig(u,th,U(-.184,.982),L*U(.386,.711),max(.011,b*U(.5,.83)),depth-1,ii,k)
  if not self.winter and (depth<2 or R.random()<.467):
   if R.random()<.872:
    self.bud(p,t,pitch,r,depth)
   if depth==0 and R.random()<.39:self.bud(ls[n-2][0],t+U(1.12,2.239),pitch,r*.8,depth)
 def bud(self,p,t,pitch,r,depth):
  U=self.U;R=self.R
  self.sprigs+=1
  strength=U(.671,1.546)*(1.03 if depth else .883)
  hue=.366+U(-.115,.24)+.021*(p.z-3)
  phi=U(-pi,pi)
  for i in range(R.randint(4,7) if not self.light else R.randint(3,4)):
   phi+=2.399963
   u=.446*t+.554*phi
   l=U(.091,.301)*strength
   d=radial(u,U(-.087,1.287))*l
   normal=d.normalized()
   a=normal.orthogonal().normalized();b=normal.cross(a).normalized()
   A=p+d*.53+UP*l*.103;B=p+d
   self.micron.stem([(p,.0067*strength),(A,.0035*strength),(B,.0014*strength)],4,.138,id=1,cap=False)
   z=U(-pi,pi)
   for j in range(R.randint(6,11)):
    z+=2.399963
    s=U(.255,.95)
    v=cos(z)*a+sin(z)*b
    source=p.lerp(A,2*s) if s<.5 else A.lerp(B,2*s-1)
    a0=(normal*.712+v*U(.462,1.297)+UP*U(.1,.62)).normalized()
    b0=a0.cross(V((.016,.106,-1))).normalized()
    b0=Q(a0,U(-1.106,1.17))@b0
    self.where.append(tuple(source));self.directions.append(tuple(a0));self.sides.append(tuple(b0))
    self.lengths.append(U(.091,.19)*strength*(1.08 if self.light else 1.))
    self.colors.append(hue+U(-.156,.191))

