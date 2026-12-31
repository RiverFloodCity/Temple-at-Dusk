"""Continuous pieces. The relief coordinates follow the cut, not the pose."""
from cast.costume import *
from cast.regalia import applied
def decorated(n,light,dark,name,metal=.195):
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,light,.491)
 c=g.node('Attribute',attribute_name='cut').outputs['Vector']
 pos=g.node('Attribute',attribute_name='loom').outputs['Vector']
 fold=g.tex(AS/'cast'/name,pos,'Non-Color')
 scale=g.vec('MULTIPLY',c,(4.53,)*3)
 grit=g.noise(c,846,2,.682)
 pic=g.tex(findmap('rough_linen','disp'),scale,'Non-Color',box=True)
 rep=g.wire(g.node('RGBToBW'),pic)
 w=g.mul(g.madd(grit,.41,.773),g.map(fold,.07,.822,0.,1.))
 dye=g.mix(light,dark,w)
 sheen=g.madd(g.noise(c,58,4,.69),.22,.853)
 mid=g.mul(g.madd(rep,.786,.64),g.madd(grit,.27,.845),sheen)
 marled=g.tint(dye,mid)
 norm=g.bump(rep,.00071,.46)
 norm=g.bump(grit,.00024,.339,norm)
 norm=g.bump(fold,.00096,.845,norm)
 g.result(g.bsdf(marled,g.madd(w,-.148,.519),g.madd(w,metal,.046),norm,Sheen_Weight=.228,Sheen_Tint=mix(light,'f8e7d3',.733),Sheen_Roughness=.518,Specular_IOR_Level=.219,Anisotropic=.434))
 return m
def lay(a,n,rows,ma,weights=None,bone=None,wrap=False,rev=False,gauge=.0028,sections=None,s=1,width=1,period=.496,delta=0,sideways=False):
 ob=surfaceloft(a,n,rows,ma,bone=bone,weights=weights,wrap=wrap,subd=s,thick=gauge,rev=rev,sections=sections)
 w=np.array(rows)
 if sideways:
  # roll around the horizontal axis of the cummerbund
  cy=np.linalg.norm(w[0,1:]-w[0,:-1],axis=-1)
  u=np.linspace(.02,.98,len(rows))
  v=np.r_[0.,cy.cumsum()]/period+delta
  uv=np.stack((np.broadcast_to(u[:,None],w.shape[:2]),np.broadcast_to(v,w.shape[:2]),np.zeros(w.shape[:2])),axis=2)
  if wrap:
   total=(cy.sum()+np.linalg.norm(w[0,0]-w[0,-1]))/period
   uv[...,1]=(uv[...,1]-delta)*(round(total)/total)+delta
   # duplicate seam in per-corner material space
   flat=uv.reshape(-1,3)
   cs=np.array([flat[list(p.vertices)] for p in ob.data.polygons])
   last=cs[wrap*len(v)-1::len(v)]
   last[last[...,1]<delta+.25,1]+=round(total)
   attr(ob,'loom','FLOAT_VECTOR','CORNER',cs)
   return ob
 else:
  cy=np.linalg.norm(w[1:]-w[:-1],axis=-1).mean(axis=1)
  X=np.linspace(0.,width,len(w[0]));Y=np.r_[0.,cy.cumsum()]/period+delta
  uv=np.stack((*np.meshgrid(X,Y),np.zeros(w.shape[:2])),axis=2)
 attr(ob,'loom','FLOAT_VECTOR','POINT',uv)
 return ob
def salver(a,n,color,glaze):
 a.coat,a.linen,a.trim,a.band,a.mantle=[fabric(c,s) for c,s in zip(color,glaze)]
def blade(a,pitch,centre,scale=.888):
 from cast.props import hilt
 g=a.group('Weapon • keeper')
 with g.xf(centre,pitch):
  hilt(g,a,(0,0,0),scale)
 return applied(a,g,'Base')
def foldweight(z,d,theta):
 k=step(d-z,.026,.345)
 f=step(cos(theta),-.834,.971)
 s=step(sin(theta),-.514,.514)
 return {'Base':1.-k,'Hem':k*(1.-f),'Fold.L':k*f*s,'Fold.R':k*f*(1.-s)}

