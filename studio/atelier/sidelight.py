"""A fine outer coat for the close two-shot. All lifts are in rest metres.
Take half-dry tufts from the actual combed guides, exposing a few filaments
along the crest of each bend. Keep the original hairline and the dye at its root.
"""
from cast.groom import *
def mottled(a):
 name='Waves / chestnut • sun-bleached ends'
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,a.part.dye,.34)
 f=g.node('HairInfo').outputs
 r=f['Random'];u=f['Intercept']
 c=g.mix(a.part.dye,'#75462e',g.map(u,.018,.631,.04,.86))
 tone=g.tint(c,g.madd(r,.948,.63))
 sh=g.node('BsdfHairPrincipled',parametrization='COLOR')
 for k,v in [('Color',tone),('Roughness',.268),('Radial Roughness',.314),('Coat',.106),('Random Roughness',.17),('IOR',1.516)]:g.set(sh,k,v)
 g.result(sh);return m
def fray(c,tag,pts,groups,hairs):
 if not tag.startswith(('Swell','Loose comb')):return
 crown=tag.startswith('Swell')
 a=c.a
 seed=19462+int(np.round(pts[0,-1,0]*100000))%10007+len(tag)*1931
 rng=np.random.default_rng(seed)
 p=pts.reshape(groups,hairs,-1,3)
 k=p.shape[2]
 t=np.linspace(0.,1.,k)[None,:,None]
 along=np.sin(t*np.pi)**1.48
 mid=np.mean(p,axis=1)
 tangent=unit(np.gradient(mid,axis=1))
 # Travel along a lock in a stable frame. The base at the throat of the
 # nape should stay close to its neighbour when the wave doubles back.
 outward=unit(mid-np.array(c.cm)[None,None,:])
 if not crown:
  outward[:,:,2]*=.222
  outward=unit(outward)
 wide=unit(np.cross(tangent,outward))
 thick=unit(np.cross(wide,tangent))
 proj=((p-mid[:,None])*thick[:,None]).sum(-1)
 test=(proj*along[:,:,0]).mean(-1)
 rank=np.argsort(test,axis=1)
 visible=np.arange(groups)[rng.random(groups)<(.67 if crown else .44)]
 ids=rank[visible,rng.integers(round(.875*hairs),hairs,len(visible))]
 exposed=p[visible,ids]
 rise=rng.uniform(.00138,.00597 if crown else .00464,(len(visible),1,1))
 lift=along*(.72+.39*np.sin(t*7.19+rng.random((len(visible),1,1))*tau))
 base=exposed+rise*lift*thick[visible]+.00068*wide[visible]*along*np.sin(9.262*t)
 central=12 if crown else 7
 origins=np.repeat(base,central,axis=0)
 m=origins.shape[0]
 axes=np.repeat(wide[visible],central,axis=0)
 shins=np.repeat(thick[visible],central,axis=0)
 local=rng.standard_normal((m,1,1))
 phase=rng.random((m,1,1))*tau
 slip=rng.uniform(.62,1.511,(m,1,1))
 x=(.00048+.0005*along)*local+np.sin(t*9.+phase)*t*.00054
 y=(.00042+.00033*along)*rng.standard_normal((m,1,1))+np.sin(t*7.-phase)*t*.00041
 rnd=rng.random((m,1,1))
 end=np.maximum(t-.638,0.)**2*rise.mean()*(1.+.61*np.sin(phase))
 tangent=np.repeat(tangent[visible],central,axis=0)
 q=origins+axes*x+shins*(y*rnd+end)+tangent*slip*t**2*.0013
 radius=rng.uniform(.000073,.00014,(m,1))*(1.-.87*t[0,:,0]**1.86)
 rooted(a,tag+' • broken edge',q,radius,mottled(a))

