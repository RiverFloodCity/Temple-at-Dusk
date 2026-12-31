"""Phase II service dress.
The metric human rig carries independent moulded shells. The four suits share
a common cut, with adjustable panels, strapping and separate paint masks.
Studies: supplied 27..30, cross-section & proportion studies of 070/092/093.
"""
from atelier.company import *
from atelier.protocol import Die,strip,chain,meridian,flag,mm,polar,disk
from cast.motion import quiet,rest_arms,pulse
from math import exp
slots={27:'Captain',28:'Commander',29:'501',30:'Line'}
inks={27:'234985',28:'c5660c',29:'285895',30:'d5d4cd'}
def porcelain(j,zone,mask=None):
 # A partly contaminated primer, a pale composite, optional overpaint
 # from a distance field. Colour damage and clear coat damage are separate.
 name='Alloy • '+(slots[j]+' / ' if j!=30 else '')+zone
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name)
 cut=g.node('Attribute',attribute_name='cut').outputs['Vector']
 x,y,z=g.xyz(cut)
 edge=g.node('NewGeometry').outputs['Pointiness']
 objid=g.node('ObjectInfo').outputs['Random']
 w=g.combine(g.mul(.173,objid),g.mul(.641,objid),0.)
 p=g.vec('ADD',cut,w)
 dust=g.noise(p,8.96,4,.65,.176)
 sand=g.noise(p,38.97,6,.738,.317)
 nicks=g.noise(p,167.31,4.51,.723,.184)
 fine=g.noise(p,821.74,3,.737,.146)
 chip=g.noise(p,439.71,3.27,.571,.481)
 # Hairline abrasion trails run in two directions at different scales.
 def score(vec,d):
  uv=g.vec('MULTIPLY',p,vec)
  return g.map(g.noise(uv,d,3.36,.58,.116),.674,.768,0.,1.)
 scars=g.add(g.mul(score((.21,.167,4.6),121),g.map(sand,.432,.611,0.,1.)),g.mul(score((4.57,.883,.241),169),g.map(nicks,.488,.611,0.,1.)))
 peaks=g.add(g.mul(.515,dust),g.mul(.782,sand),g.mul(.682,nicks),g.mul(.43,chip),g.mul(.29,fine))
 exposed=g.map(edge,.477,.547,0.,1.)
 cranny=g.map(edge,.482,.283,0.,1.)
 crush=g.add(peaks,g.mul(exposed,.25),g.mul(.225,scars))
 dent=g.map(crush,1.71,1.824,0.,.95)
 grime=g.mul(g.map(g.add(g.mul(sand,.483),g.mul(nicks,.542),g.mul(dust,.735),g.mul(cranny,.59),g.mul(fine,.328),g.mul(g.map(z,.339,.01,0.,1.),.29)),.987,1.776,0.,.858),.811 if j==30 else 1.)
 plate=g.mix('c4c3c0','f4f2e9',g.madd(dust,1.16,-.116))
 primer=g.mix('939696','61615f',sand)
 if mask is None:paint=0.
 elif mask is True:paint=1.
 else:paint=mask(g,x,y,z)
 if j==30:paint=0.
 weather=g.map(crush,(1.588 if flag('salt') else 1.504) if j in (27,29) else 1.566,(1.683 if not flag('salt') else 1.728) if j in (27,29) else 1.724,1.,0.)
 if zone=='brim':weather=g.map(peaks,1.568,1.753,1.,0.)
 if zone=='aged field plates':weather=g.mul(weather,.673)
 paint=g.mul(paint,weather)
 a=g.mix(plate,inks[j],paint)
 dirt=g.mix('5a5248','a39582',g.madd(nicks,1.76,-.31))
 a=g.mix(a,primer,dent)
 a=g.mix(a,'787a7b',g.mul(scars,.387))
 if flag('salt'):
  ao=g.node('AmbientOcclusion',samples=3)
  g.set(ao,'Distance',.0096)
  bed=g.map(ao.outputs['AO'],.791,.144,0.,.88)
  band=g.noise(g.vec('MULTIPLY',p,(2.411,2.071,.179)),94.,5.,.71,.292)
  patch=g.mul(g.map(g.add(g.mul(sand,.621),g.mul(dust,.629),g.mul(band,.691),g.mul(nicks,.381)),1.301,1.61,0.,.846),g.madd(chip,1.23,-.234))
  light=g.map(crush,1.473,1.681,0.,1.)
  a=g.mix(a,'393336',g.mul(g.map(g.add(scars,light),.27,.843,0.,1.),g.madd(sand,.721,.093)))
  a=g.mix(a,'524840',g.mul(bed,g.map(band,.134,.58,.291,.776)))
  a=g.mix(a,'654b3c',g.mul(patch,.683))
  a=g.tint(a,g.add(.473,g.mul(.216,dust),g.mul(.264,sand),g.mul(.364,band),g.mul(.151,chip)))
  grime=g.add(grime,g.mul(bed,.121),g.mul(patch,.46))
 a=g.mix(a,dirt,grime)
 a=g.tint(a,g.add(.862,g.mul(.197,dust),g.mul(.176,fine)))
 rough=g.add(.116,g.mul(dust,.184),g.mul(sand,.214),g.mul(nicks,.147),g.mul(grime,.317),g.mul(dent,-.106),g.mul(.134,paint))
 normal=g.bump(fine,.000037,.216)
 normal=g.bump(chip,.000029,.219,normal)
 relief=g.add(g.mul(-.74,dent),g.mul(.251,paint),g.mul(scars,-.249))
 normal=g.bump(relief,.000362,.432,normal)
 normal=g.bump(sand,.000059,.224,normal)
 g.result(g.bsdf(a,rough,g.madd(dent,.394,.132),normal,Coat_Weight=g.madd(grime,-.194,.235),Coat_Roughness=.219))
 return m
def flex():
 name='Laminate • elastic knit'
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name)
 p=g.node('Attribute',attribute_name='cut').outputs['Vector']
 q=g.noise(p,34.,4.,.683,.214)
 n=g.noise(p,881.,3.,.648,.2)
 x,y,z=g.xyz(p)
 weave=g.val('SINE',g.madd(z,2176.,g.mul(q,12.)))
 a=g.mix('0e0e14','353338',q)
 a=g.tint(a,g.add(.932,g.mul(.137,weave),g.mul(n,.174)))
 b=g.bump(n,.000041,.38)
 b=g.bump(weave,.000276,.832,b)
 g.result(g.bsdf(a,.63,.016,b,Sheen_Weight=.161,Sheen_Tint='#393844'))
 return m
class Store:
 def __init__(self,a):
  self.a=a;self.j=j=a.edition
  self.pearl=porcelain(30,'porcelain')
  self.enamel=porcelain(j,'division',True) if j!=30 else self.pearl
  self.flex=flex()
  self.joint=mat('Laminate • gasket','252525',.511,.11)
  self.lip=mat('Laminate • shadow','0a0a0d',.629,.05)
  self.steel=mat('Laminate • seam','737676',.358,.637)
  self.chalk=mat('Laminate • returned edges','b8b7b1',.417,.208)
  self.jet=mat('Laminate • metallised glass','0d1320',.151,.421,Coat_Weight=.711,Coat_Roughness=.094)
  self.glass=mat('Laminate • smoked lens','120d1a',.082,.18,Coat_Weight=.593)
  self.lime=mat('Laminate • dust seal','373334',.361,.253)
  self.plug=mat('Laminate • hose','68656a',.573,.304)
  self.gun=mat('Laminate • collar','353239',.412,.33)
  self.hot=mat('Laminate • locater','dc6834',.316,.211,glow='ef683a',power=1.681)
  self.wind=mat('Laminate • telemetry','384552',.182,.426,glow='4b93d3',power=.831)
  self.core=mat('Laminate • bore','111017',.613,.141)
class Mould(Die):
 def __init__(self,a,bone,name,bev=0,seg=3):
  super().__init__(a,bone,name,bev,seg if not a.lod else 2)
  self.n=a.name+' • '+name
  self.ref='Phase II • '+bone+' / '+name+(' • L' if a.lod else '')
 def commit(self,bone=None,weights=None,subd=0):
  # Reuse the same data block only when the actual pattern, topology,
  # binding and faces match. Slot overrides belong to individual objects.
  import hashlib
  if self.bone=='Head' and self.a.edition==27:
   self.v=[(x,y,z+.0138) for x,y,z in self.v]
  if self.bone=='Head' and self.a.edition==28 and flag('highseal'):
   # On the command helmet the jaw filters clear the outer bell of
   # the breastplate even as the wearer inclines his head, visor first.
   self.v=[(x,y,z+.01563) for x,y,z in self.v]
  if weights is not None or subd or bone:return super().commit(bone,weights,subd)
  if not self.v:return
  tag=hashlib.blake2s(digest_size=7)
  tag.update(np.asarray(self.v,dtype='f').tobytes())
  tag.update(np.asarray(self.mi,dtype='i').tobytes())
  tag.update(bytes(self.smooth))
  tag.update(np.asarray([len(q) for q in self.f],dtype='i').tobytes())
  tag.update(np.fromiter((i for f in self.f for i in f),dtype='i').tobytes())
  alias=self.ref[:42]+' / '+tag.hexdigest()
  me=db.meshes.get(alias)
  if me is not None:
   o=obj(self.n,me,self.co,self.parent)
   for sl,k in zip(o.material_slots,self.m):
    if sl.material!=k:sl.link='OBJECT';sl.material=k
   if self.bv:bevel(o,self.bv,self.seg,clamp=False)
   bind(o,self.a.armature,self.bone)
  else:
   o=super().commit()
   o.data.name=alias
  o['Section']=self.bone
  return o
 def arc(self,n=36,a=0.,d=1.):return np.linspace(a,d,self.n0(n)+1)
 def wheel(self,n=102):return np.linspace(-pi,pi,self.n0(n),endpoint=False)
 def pin(self,p,v,r,ma=None):
  c=self.c
  with self.axis(p,v):
   n=self.n0(24)
   self.cyl((0,0,-.5*r),r,1.33*r,c.lime,n)
   self.cyl((0,0,.117*r),.83*r,.432*r,ma or c.steel,n)
   self.block((0,0,.307*r),(1.23*r,.151*r,.111*r),c.lip,.211)
 def track(self,pts,r,m=None,loop=False):
  self.rope(chain(pts,self.n0(6),loop),r,m or self.c.lip,self.n0(10),loop=loop)
def uniform(a):
 a.c=Store(a)
 a.co['Pattern']='27–30. Common articulated human skeleton. New hard surfaces, studies of #070, #092, #093.'
 from atelier.rebreather import casque
 casque(a)
 if flag('linecoat'):
  from atelier.laminate import coat
  coat(a)
def standby(a):
 if flag('drill'):
  from cast.motion import walk
  def belt(q,t,f):q['root']=a.p
  return walk(a,every=1,speed=1.093,stepframes=13.4,phase=.0,acting=belt)
 def call(q,t,f):
  u=step(f,11.,44.);w=step(f,51.,76.)
  q['head']=(3.72*pulse(f,47.,18.)-2.41*w,-3.57*w,36.41*u-53.13*w)
  q['chest']=(.71*u,.84*u,8.03*u-14.37*w)
  q['pelvis']=V((.008*u-.023*w,-.002,.0225-.0033*w))
  for s,k in SIDES:
   q['arms'][k]=dict(at=V((s*(.343-.025*w),-.136+.04*s,.969+.043*w)),pole=(s*.51,.61,-1.),thumb=(-s*.17,-1.,.271),fingers=(-s*.151,-.213,-1.),curl=(.218,.186,.221,.277,.319))
 quiet(a,arms=rest_arms(a),blinks=[],phase=.0,acting=call,ground=.012,relax=.37,every=3)
 return a
