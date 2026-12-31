"""Two-faced pile woven with a counterchange motif. The velvet nap is
sampled in pattern space and its reflectance shifts with the grazing angle."""
from atelier.cutter import *
def velvet(a):
 olive='tamarind' not in sc().get('Variant','').split('+')
 n='The Senator • counterchange '+('olive' if olive else 'madder')
 if db.materials.get(n):return db.materials[n]
 lo,hi,tint,raised=('332319','68502b','ecbf74','9f7443') if olive else ('391b19','6e3a1f','eca855','a3623c')
 dense='gloaming' in sc().get('Variant','').split('+')
 if dense:lo,hi,tint,raised=('231911','48391b','e9ac48','76522d') if olive else ('1c120f','4f281a','ce742d','754733')
 m,g=startmat(n,lo,.52)
 c=g.node('Attribute',attribute_name='cut').outputs['Vector']
 u=g.node('Attribute',attribute_name='damask').outputs['Vector']
 x,y,z=g.xyz(c)
 nap=g.vec('MULTIPLY',c,(1.25,1.31,.372))
 rake=g.noise(nap,62,3,.691,.431)
 lane=g.noise(nap,11,2,.59,.08)
 goss=g.noise(c,1310,2,.58,.22)
 vel=g.noise(nap,471,3,.76,.16)
 warp=g.vec('MULTIPLY',c,(5.35,)*3)
 piq=g.wire(g.node('RGBToBW'),g.tex(findmap('rough_linen','disp'),warp,'Non-Color',box=True))
 relief=g.tex(AS/'cast'/'Damask35.png',u,'Non-Color',inter='Cubic')
 pull=g.map(relief,.013,.908,0.,1.)
 thread=g.mul(g.madd(piq,.36,.83),g.madd(goss,.391,.828),g.madd(vel,.412,.796))
 lay=g.add(g.mul(rake,.5),g.mul(lane,.33),g.mul(vel,.17))
 dye=g.mix(lo,hi,g.map(lay,.207,.709,0.,1.))
 mark=g.mix(dye,raised,g.mul(pull,.302 if dense else .572))
 color=g.tint(mark,thread)
 normal=g.bump(piq,.00032,.341)
 normal=g.bump(goss,.00016,.47,normal)
 normal=g.bump(vel,.00038,.389,normal)
 normal=g.bump(relief,.000922,.91,normal)
 rough=g.add(.533,g.madd(lay,-.117,.054),g.mul(pull,-.198))
 en=g.madd(lay,.724,.306)
 sheen=g.mix('a07537' if olive else '9e5640',tint,g.map(lay,.22,.688,0.,1.))
 g.result(g.bsdf(color,rough,g.madd(pull,.221 if dense else .41,.038),normal,Sheen_Weight=en,Sheen_Tint=sheen,Sheen_Roughness=.304 if dense else .369,Anisotropic=.419,Specular_IOR_Level=.186))
 return m
def satin(a):
 n='The Senator • crossing ribbons'
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n)
 c=g.node('Attribute',attribute_name='cut').outputs['Vector']
 x,y,z=g.xyz(c)
 v=g.vec('MULTIPLY',c,(.246,.246,1.226))
 noise=g.noise(v,83,3,.688,.031)
 fuzz=g.noise(v,1067,2,.531)
 warp=g.madd(g.val('SINE',g.add(g.mul(z,17385.5),g.mul(noise,7.),g.mul(x,72))),.5,.5)
 norm=g.bump(fuzz,.000198,.144)
 norm=g.bump(warp,.000118,.523,norm)
 c1=g.mix('291431','632d54',g.map(noise,.21,.74,0.,1.))
 tone=g.tint(c1,g.madd(fuzz,.47,.781))
 g.result(g.bsdf(tone,.328,.196,norm,Sheen_Weight=.325,Sheen_Tint='df96c3',Sheen_Roughness=.318,Anisotropic=.553,Specular_IOR_Level=.321))
 return m
def mount(a,n,rows,m,uv=None,**kw):
 ob=surfaceloft(a,n,rows,m,**kw)
 if uv is None:return ob
 h,w=np.shape(rows)[:2]
 if kw.get('wrap',False):
  # Additional loop only in the texture coordinates. The hem is a closed volume.
  C=np.array(uv)
  L=np.arange(h-1)[:,None]
  K=np.arange(w)[None,:]
  edges=[C[L,K],C[L,K+1],C[L+1,K+1],C[L+1,K]]
  if kw.get('rev',False):edges=edges[::-1]
  pts=np.stack(edges,2)
 else:
  pts=np.array(uv)
 z=np.zeros((*pts.shape[:-1],1))
 attr(ob,'damask','FLOAT_VECTOR','CORNER' if kw.get('wrap',False) else 'POINT',np.concatenate([pts,z],-1).reshape(-1,3))
 return ob

