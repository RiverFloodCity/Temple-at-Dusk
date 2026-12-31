"""Two astromechs. Turner's radii, punched skins and bored castings in mm.
References 31/01–03, 32/01–03. #094 used as a dimensional study only.
No baked normals or moving shadows. All joints are at the physical pivots.
"""
from atelier.machines import Mechanism
from lib.finish import *
from math import degrees

def flag(k):return k in sc().get('Variant','').split('+')
def baked(name,col,rough,metal,wear=1.,brush=False,hue=0):
 """Enamel, oxidation beneath broken paint, greasy seams, milled alloy.
 All sampling is local to the moving part; sliding it cannot move a scratch."""
 name='Berth  •  '+name
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,col,rough,metal)
 t=g.node('TexCoord').outputs['Object']
 x,y,z=g.xyz(t)
 origin=g.node('NewGeometry')
 d=origin.outputs['Pointiness']
 edge=g.map(d,.519,.615,.0,1.)
 crease=g.map(d,.491,.381,.0,1.)
 coarse=g.noise(t,11.67,4,.682,.327)
 water=g.noise(g.vec('MULTIPLY',t,(1.21,1.21,.253)),67.4,4.6,.691,.247)
 scuff=g.noise(t,157.,3.16,.674,.267)
 pin=g.noise(t,983.,2.34,.751)
 direction=g.vec('MULTIPLY',t,(.137,.243,1.00) if brush else (.231,.733,1.))
 grain=g.noise(direction,2143.,2,.639,.164)
 coat=g.add(g.mul(coarse,.342),g.mul(water,.244),g.mul(scuff,.411),g.mul(pin,.143),g.mul(crease,.15))
 dirt=g.mul(g.map(coat,.557,.818,.0,.833),wear)
 # Accretions in the bottom few cm of the tread and on the undersides.
 falloff=g.node('Attribute',attribute_name='Brake dust').outputs['Fac']
 grit=g.map(g.add(coarse,g.mul(pin,.373),g.mul(scuff,.35)),.659,1.06,.061,.731)
 dust=g.add(g.mul(falloff,grit),g.mul(crease,.426))
 salt=g.add(g.mul(scuff,.441),g.mul(pin,.326),g.mul(water,.19),g.mul(edge,.283))
 break0=g.mul(g.map(salt,.791,.847,.0,.918),wear)
 scrape=g.noise(g.vec('MULTIPLY',t,(.086,.083,1.)),1286.,2.2,.547,.086)
 hair=g.map(g.add(scrape,g.mul(pin,.176),g.mul(edge,.173),g.mul(coarse,.147)),.913,.997,0.,.833)
 chip=g.val('MAXIMUM',break0,g.mul(hair,wear))
 source=g.tint(col,g.add(.973,g.madd(grain,.328,-.144),g.madd(coarse,.194,-.082)))
 source=g.mix(source,'926f46' if not brush else '695747',g.mul(dirt,.542))
 primer=g.mix('795a39','303039',g.map(coarse,.281,.734,.19,.88))
 c=g.mix(source,primer,g.map(chip,.039,.621,0.,.685))
 c=g.mix(c,'a6a199',g.map(chip,.598,.851,.0,.946))
 c=g.mix(c,g.tint('584635',g.madd(scuff,1.869,.026)),g.map(g.add(dust,g.mul(dirt,.323)),.023,1.25,0.,.868))
 if flag('scoring'):
  # Sharp losses in enamel sit over more subtle variation. The glass,
  # chrome, elastomer and lighted parts have independent shaders.
  if hue:
   c=g.mix(c,source,.852 if flag('oxblood') else .743)
   c=g.mix(c,'55463c',g.map(dust,.19,.991,.0,.387))
   if flag('oxblood'):
    c=g.mix(c,'35211b',g.map(coat,.511,.786,0.,.241))
  cavity=g.map(g.add(coat,g.mul(falloff,.101)),.702,.832,0.,.75)
  notch=g.add(g.mul(grain,.284),g.mul(pin,.292),g.mul(coarse,.43),g.mul(edge,.199),g.mul(falloff,.216),g.mul(water,.163))
  broken=g.map(notch,.886,.916,.0,.87)
  pale=g.map(notch,.919,.973,0.,1.)
  c=g.mix(c,'583f31',g.mul(cavity,.217 if hue else .421))
  c=g.mix(c,'41362a',g.mul(broken,.414 if brush else .812))
  c=g.mix(c,'b7b7a9',g.mul(pale,.789))
  c=g.mix(c,'443932',g.mul(g.map(scrape,.72,.826,.0,.623),g.map(water,.442,.637,.0,.729),g.madd(falloff,.53,.34)))
  chip=g.val('MAXIMUM',chip,broken)
  if not brush:
   grime=g.node('AmbientOcclusion',samples=3)
   g.set(grime,'Distance',.0114)
   ao=grime.outputs['AO']
   c=g.mix(c,'462618',g.mul(g.map(ao,.626,.14,0.,.49),g.map(water,.179,.642,.168,.667)))
 if flag('landing'):
  # A second band of directional streaks runs down from service points.
  run=g.noise(g.vec('MULTIPLY',t,(1.51,1.785,.183)),113.,4.7,.611,.117)
  seat=g.add(g.mul(water,.414),g.mul(run,.315),g.mul(coarse,.375),g.mul(pin,.189),g.mul(edge,.116),g.mul(crease,.156),g.mul(falloff,.094))
  wash=g.add(g.mul(g.map(seat,.566,.896,0.,.421),g.map(water,.291,.633,.492,.976)),g.map(seat,.746,.879,0.,.46))
  c=g.mix(c,'48392b',g.mul(wash,.552 if brush else .815 if not hue else .298))
  pitted=g.mul(g.map(seat,.757,.822,0.,1.),g.map(pin,.521,.639,.0,.61))
  c=g.mix(c,'34271e',pitted)
  if hue:
   scoured=g.mul(g.map(d,.515,.584,0.,1.),g.map(g.add(pin,g.mul(grain,.336),g.mul(water,.176)),.819,.911,0.,.596))
   c=g.mix(c,'c3ab93',scoured)
 gloss=g.add(rough,g.madd(coarse,.221,-.116),g.madd(scuff,.157,-.078),g.madd(grain,.187,-.086),g.mul(dust,.219),g.mul(dirt,.221),g.mul(chip,.071))
 mt=g.add(metal,g.mul(chip,.949-metal),g.mul(dirt,-.19),g.mul(dust,-.337))
 b=g.bump(chip,.000118,.737,invert=True)
 b=g.bump(grain,.000038 if brush else .000029,.314,b)
 b=g.bump(pin,.000054,.237,b)
 b=g.bump(coat,.000189,.303,b)
 if flag('landing'):
  gloss=g.add(gloss,g.mul(wash,.178))
  b=g.bump(pitted,.000097,.756,b,invert=True)
 g.result(g.bsdf(c,gloss,mt,b,Coat_Weight=(.112 if brush else .231),Coat_Roughness=.249 if not brush else .354,Specular_IOR_Level=.412))
 return m

class Paint:
 def __init__(self,j):
  red=j==32
  self.eggshell=baked('Flight white','dfddd1',.384,.057,.754)
  self.spare=baked('Old ivory','d3cfc0',.429,.086,.841)
  self.edge=baked('Scuffed return','b7b1a2',.442,.163,1.12)
  self.alloy=baked('Duralumin','c4c5c5',.312,.891,.624,True)
  self.jet=baked('Oil black','222434',.418,.39,.439)
  self.pewter=baked('Drawing die','858988',.413,.788,.781,True)
  self.worn=baked('Annealed edge','968273',.356,.821,1.16,True)
  self.steel=baked('Barrel','494645',.374,.827,.639,True)
  self.id=baked('Pomegranate','811111' if flag('oxblood') else '9e1115',.351,.312,.586,hue=1) if red else baked('Anodized blue','163699',.258,.576,.756,hue=1)
  self.dome=self.id if red else self.alloy
  self.pie=self.alloy if red else self.id
  self.trim=self.id if red else self.eggshell
  self.chalk=baked('New panel','eeeee4',.37,.166,.536)
  self.gum=mat('Berth • rubber','1c1820',.632,.035)
  self.gap=mat('Berth • gasket','171621',.481,.13)
  self.dark=mat('Berth • deep recess','07070b',.608,.053)
  self.brass=baked('Oiled brass','bc8744',.341,.794,.891)
  self.copper=baked('Braided copper','a0603e',.357,.813,.884)
  self.neck=mat('Berth • camera body','1d1f27',.248,.812)
  self.black=mat('Berth • optical barrel','0a0e18',.178,.66)
  self.cr=mat('Berth • hard chrome','dbdeda',.186,.968,Coat_Weight=.217)
  self.iris=mat('Berth • arctic glass','13203a',.137,.592,Coat_Weight=.936,Coat_Roughness=.067,Coat_IOR=1.618)
  self.lens=mat('Berth • helios','090918',.094,.262,Coat_Weight=.946,Coat_Roughness=.073,Coat_IOR=1.76,Transmission_Weight=.761,IOR=1.423)
  self.eye=mat('Berth • smoke','251925',.118,.268,Coat_Weight=.537,Coat_Roughness=.129)
  self.fire=mat('Berth • indicator coral','ba161b',.261,.294,glow='ff2738',power=4.41,Coat_Weight=.624)
  self.ice=mat('Berth • indicator pearl','92cefd',.288,.291,glow='7cd9ff',power=2.66,Coat_Weight=.559)
  self.led=mat('Berth • indicator amber','cd7414',.301,.13,glow='ffbe56',power=2.872)
  self.frost=mat('Berth • cell','3664a9',.338,.236,glow='3273ff',power=.957)
  self.violet=mat('Berth • indicator violet','8c99db',.21,.334,glow='8064ff',power=3.881)
  self.status=self.ice if red else self.fire
  self.signal=self.led if red else self.ice
  self.rub=mat('Berth • hose jacket','5b3927',.489,.094)
  self.engraved=mat('Berth • index mark','4e4946',.523,.382)

# Radial stock. theta zero is the nose and positive angles turn to +X.
def disk(d):return (rad(90),0,d)
def polar(d,r,z):return (r*sin(d),-r*cos(d),z)
def front(x,z):return (x,z)
class Shop(Batch):
 def __init__(self,man,part,label,edge=.54,profile=2,dust=0,unique=False):
  self.owner=man;self.dust=dust
  self.part=part;self.label=label
  self.hub=man.controls[part]
  self.group=man.key+' • '+label
  self.alias=('31-32' if not unique else man.key)+'   //   '+part+'  /  '+label+(' • L' if man.lod else '')
  super().__init__(self.group,man.co,self.hub,edge*.001,profile)
  self.mx=M.Diagonal((.001,.001,.001,1.))
 def commit(self):
  if not self.v:return
  # Share stock between painted editions, including bevel settings.
  # Only material overrides change. Slot names encode their function.
  mats=list(self.m)
  tag=self.alias
  def compatible(me):
   if not me or len(me.vertices)!=len(self.v) or len(me.polygons)!=len(self.f) or len(me.materials)!=len(mats):return False
   a=np.empty(len(self.f),'i');me.polygons.foreach_get('material_index',a)
   if not np.array_equal(self.mi,a):return False
   points=np.empty((len(self.v),3),'f');me.vertices.foreach_get('co',points.ravel())
   return np.array_equal(points,np.asarray(self.v,'f'))
  if compatible(me:=db.meshes.get(tag)):
   o=obj(self.group,me,self.co,self.hub)
   if self.bv:bevel(o,self.bv,self.seg)
   for sl,m in zip(o.material_slots,mats):
    if sl.material!=m:sl.link='OBJECT';sl.material=m
  else:
   o=self.finish()
   o.data.name=tag
   if self.dust:
    h=np.array(self.v)[:,2]+(.163 if self.part=='Nose wheel' else .183)
    k=np.clip(1.-h/.27,0.,1.)**1.27*self.dust
    attr(o,'Brake dust','FLOAT','POINT',k)
  o['Module']=self.part
  if self.bv:
   for m in o.modifiers:
    if m.type=='BEVEL':
     m.use_clamp_overlap=False
     m.miter_outer='MITER_ARC'
     m.angle_limit=rad(32)
    if m.type=='WEIGHTED_NORMAL':m.name='Stock • face weights'
  return o
 def count(self,n):return max(8,round(n*(.539 if self.owner.lod else 1.)))
 def along(self,deg,r=0,z=0):
  a=rad(deg)
  return self.xf(polar(a,r,z),a)
 def faceon(self,deg,r,z):
  a=rad(deg)
  return self.xf(polar(a,r,z),disk(a))
 def arc(self,deg,span,z0,z1,r0,r1,ma,detail=2.13,slant=0.):
  n=max(2,self.count(round(span/detail)))
  a=rad(deg-span*.5);q=rad(span)/n
  rows=[]
  for h in range(n+1):
   u=a+q*h
   rows.append([polar(u,r0,z0),polar(u,r0,z1),polar(u,r1+slant,z1),polar(u,r1,z0)])
  # In the XZ plane the order first climbs the inside radius, then
  # descends the outside. The -Y face points outwards at theta=0.
  k=len(self.smooth)
  self.rows(rows,ma,wrap=True,cap=True,sm=False,rev=False)
  for f in range(k+2,len(self.smooth),2):self.smooth[f]=True
 def sector(self,deg,w,r,z,h,depth,ma):
  self.arc(deg,degrees(w/r),z-h/2,z+h/2,r-depth,r,ma)
 def washer(self,p,r,z,ma):
  self.band(p,r*.78,r,z,ma,self.count(32))
 def screw(self,p,r,ma,slot,ang=0):
  x,y,z=p
  self.cyl(p,r,.41,ma,self.count(14))
  self.block((x,y,z+.202),(r*1.454,r*.281,.119),slot,ang)
 def clip(self,p,w,h,d,col):
  self.rounded(p,(w,d,h),min(w,h)*.12,col,'XZ',4)


class Navigator(Mechanism):
 """Parent control / shoulder axis / casings / rotary table and optics.
 Rear tyres stay tangent to the deck during the complete deployment."""
 def __init__(self,j,co=None,p=(0.,0.,0.),yaw=0.,lod=0):
  super().__init__(j,co)
  self.key='R2' if j==31 else 'R4'
  self.root.location=p;self.root.rotation_euler.z=rad(yaw)
  self.root.empty_display_size=.237
  self.root['Tripod']='Shoulder −18°, both struts +12.9°, pads level. Keep ankle points at 183 mm.'
  self.co['Proportions']='Template 31/#094, IgorLethe • CC BY 4.0 • 31/02 and 32/02 orthographic sheets'
  self.co['Geometry']='Rebuilt at 1.090 m, no source textures or geometry'
  self.co['Pivot frame']='All dimensions in scene metres. Front is -Y. Shoulder axes are X. Zero : parked.'
  self.lod=lod
  self.controls={'Park':self.root}
  self.red=j==32
  self.c=Paint(j)
  self.e=V((-.005,-.21,.99))
  self.parts()
  self.shell()
  self.cap()
  self.services()
  self.outriggers()
  self.treads()
  self.stinger()
  self.lights()
 def ctl(self,n,par,loc=(0,0,0),size=31):
  self.controls[n]=o=obj(self.key+' / '+n,None,self.co,self.controls[par],V(loc)*.001)
  o.empty_display_size=size*.001
  o['Axis']=n
  return o
 def parts(self):
  self.ctl('Axle','Park',(0,0,696),93)
  self.ctl('Drum','Axle',size=106)
  self.ctl('Turret','Drum',(0,0,149),112)
  self.ctl('Jack','Drum',(0,0,-274),77)
  self.ctl('Nose wheel','Jack',size=59)
  for s,k in self.sides():
   self.ctl('Spar.'+k,'Axle',(s*278,0,0),64)
   self.ctl('Ankle.'+k,'Spar.'+k,(0,0,-513),42)
   self.ctl('Truck.'+k,'Ankle.'+k,size=59)
 def sides(self):return [(1,'L'),(-1,'R')]
 def cue(self,f,deploy=0.,scan=0.,rock=0.,steer=0.,bump=0.,wink=0.,pitch=None):
  # Two outriggers are pendulums. Rotate about the common centre;
  # the bogies compensate at the ankle. The middle tread emerges from
  # a hollow counterbore as the body inclines. millimetres / degrees.
  def place(i,x,y,z):key(self.controls[i],'location',f,V((x,y,z))*.001)
  def angle(i,x=0,y=0,z=0):key(self.controls[i],'rotation_euler',f,tuple(map(rad,(x,y,z))))
  beta=12.88*step(deploy,.16,1.)
  H=183.+513.*cos(rad(beta))
  place('Axle',0,0,H)
  alpha=(17.82*step(deploy,.112,.97)+rock if pitch is None else pitch)
  angle('Drum',-alpha,0.,0.)
  angle('Turret',0.,0.,scan)
  for s,k in self.sides():
   angle('Spar.'+k,beta)
   angle('Truck.'+k,-beta)
  # nose shoe rises into the well when parked, stays absolutely flat
  # once on deck. Travel is greater than the exposed length of the ram.
  u=step(deploy,.0,.912)
  z=163.+(1.-u)*253.
  place('Jack',0,0,-(H-z)/cos(rad(alpha)))
  key(self.controls['Nose wheel'],'rotation_euler',f,(Q((1,0,0),rad(alpha)) @ Q((0,0,1),rad(steer))).to_euler())
  self.indicate(f,wink)
 def example(self):
  def hump(f,a,b,c):return step(f,a,b)*step(f,c,b)
  for f in range(1,97):
   d=step(f,11.,56.)
   scan=-24.*step(f,3.,17.)+56.*step(f,21.,41.)-62.*step(f,46.,64.)+12.*step(f,61.,74.)+44.*step(f,77.,94.)
   if self.red:scan=-scan
   self.cue(f,d,scan,.574*hump(f,44.,53.,60.)-.277*hump(f,56.,62.,71.),-3.76*step(f,47.,62.),wink=hump(f,23.,31.,42.)+hump(f,60.,67.,78.))
  for o in self.controls.values():linear_keys(o)
 def shop(self,part,n,*args,**kw):return Shop(self,part,n,*args,**kw)
 def shell(self):
  c=self.c
  # Jacket is empty below the bearing. The folded centre leg fits inside.
  g=self.shop('Drum','Bored casing',0)
  N=g.count(192)
  g.lathe((0,0,0),[(229.2,-384.),(230.,-381.5),(230.,101.),(229.92,105.),(228.,106.),(209.,106.),(209.,-381.),(210.,-384.)],
          [c.edge,c.eggshell,c.spare,c.spare,c.gap,c.jet,c.pewter,c.edge],N,True,False,True)
  g.cyl((0,0,48.),216.,93.,c.steel,N)
  # A machined throat, with the gasket just proud of the socket.
  for r,z,h,m in [(231,106.,2.,c.spare),(229.4,108,4.5,c.gap),(225,110.4,4.5,c.pewter),(222.,113.45,1.96,c.jet),(232.,-383.,4.,c.edge)]:
   g.band((0,0,z),r-9.,r,h,m,N,sm=False)
  g.lathe((0,0,0),[(171,-444.),(177,-443.),(228.,-386.),(228.,-382.),(201.,-382.),(165.,-425.),(165.,-444.)],c.spare,N,True,False,True)
  for r,z,m in [(178.,-442,c.edge),(182.,-437,c.pewter),(228.,-385,c.pewter)]:
   g.hoop((0.,0.,z),r,1.43,m,N,7)
  g.commit()
  g=self.shop('Drum','Skirt casting  /  16 flutes',.719,3)
  for j in range(16):
   a=11.25+22.5*j
   g.arc(a,2.34,-442,-385,174,183,c.eggshell,slant=51)
   g.arc(a+1.91,.63,-440,-387,173,180.1,c.edge,slant=48.9)
  g.commit()
  g=self.shop('Turret','Ball race and encoder',0)
  for z,r,h,m in [(-32.99,229.7,2.56,c.worn),(-32.6,231.,3.,c.alloy),(-28.7,230.9,4.8,c.alloy),(-20.,231.48,15.9,c.pie),(-8.4,231.01,9.2,c.dome),(-3.,231.,4.,c.dome)]:
   g.cyl((0,0,z),r,h,m,N,sm=True)
  g.hoop((0,0,-12.3),231.27,.64,c.gap,N,6)
  g.hoop((0,0,-1.78),230.94,.68,c.dome,N,7)
  g.commit()

 def cap(self):
  c=self.c
  g=self.shop('Turret','Spun dome',0)
  n=g.count(208)
  r=231.
  g.lathe((0,0,0),[(r,-2.)]+[(r*cos(t),r*sin(t)) for t in np.linspace(0.,pi*.49997,g.count(61))],c.dome,n,True)
  # Double perimeter rings run under a set of individually pressed segments.
  for z,t,m in [(5.7,.51,c.worn),(81.,.472,c.pewter),(160.3,.52,c.pewter),(225.,.55,c.worn)]:
   d=asin(z/231.)
   g.hoop((0,0,z),r*cos(d),t,m,n,6)
  g.commit()
  def shell(g,deg,w,zlo,zhi,m,R=232.72):
   # stamping follows longitude and latitude. A cut of 0.67 mm shows
   # unpainted aluminium along the flanks of the pressed steel.
   lo=asin(zlo/231.);hi=asin(zhi/231.)
   nx=max(3,int(w/(3.71 if self.lod else 1.89)))
   ny=max(3,int(degrees(hi-lo)/(3.6 if self.lod else 1.96)))
   h=np.linspace(lo,hi,ny+1)
   a=np.linspace(rad(deg-.5*w),rad(deg+.5*w),nx+1)
   def strip(r,v):
    return [polar(k,r*cos(v),r*sin(v)) for k in a]
   rows=[strip(229.,lo)]+[strip(R,v) for v in h]+[strip(229.,hi)]
   g.rows(rows,[c.pewter]+[m]*ny+[c.pewter],False,sm=True)
   for i in (0,-1):g.rows([[strip(229.,v)[i],strip(R,v)[i]] for v in h],c.pewter,False,rev=i==-1)
  g=self.shop('Turret','Storm shutters',0)
  # Four long access plates and two shorter bays, separated with visible metal.
  for a,w in [(0,51),(55,49),(116,60),(180,55),(244,59),(305,47)]:
   shell(g,a,w,163.1,225.5,c.pie)
  for z0,r0,h,m in [(229.1,42.,2.11,c.steel),(230.1,39.4,2.86,c.alloy),(231.74,36.9,1.38,c.pewter)]:
   g.cyl((0.,0.,z0),r0,h,m,g.count(77))
  # The two models have different stencils and panel arrangements.
  bands=[(-177,26),(-151,18),(-117.5,42),(-85,19),(-65,16),(-47,14),(-35.3,5.83),(-24,13.2),(-14.34,3.56),(-1.1,20.),(35.3,8.4),(47.8,12.67),(64.7,16.26),(86.1,23.),(110.7,18.),(130.,16.)]
  for a,w in bands:shell(g,a,w,11.,80.,c.pie)
  g.commit()
  g=self.shop('Turret','Trim and receivers',.249,2,unique=True)
  for deg in (-178.,-185.):
   with g.faceon(deg,203.51,107.):
    g.cyl((0.,0.,0.),8.,12.,c.jet,24)
    g.band((0.,0.,6.),6.,8.42,2.,c.cr,28)
    g.oval((0.,0.,6.),(5.7,5.7,1.876),c.eye,22,8)
  # front and rear logic stacks and their engraved surrounds
  for a,rows,cols,sx,sy in [(-24.,2,5,5.1,5.7),(-114.,1,24,5.29,3.8)]:
   for i in range(rows):
    z=28.+34.1*i if rows==2 else 56.
    w=(cols+1)*sx+3.91
    with g.faceon(a,sqrt(231.**2-z*z)-.5,z):
     g.rounded((0.,0.,3.2),(w+6.7,31.8,8.9),2.14,c.pewter,'XY',4)
     g.rounded((0.,0.,7.1),(w+2.79,27.9,4.1),1.96,c.alloy,'XY',5)
     g.block((0.,0.,9.),(w,24.9,2.3),c.gap)
     g.block((0.,0.,10.1),(w-2.6,22.3,1.27),c.neck)
     if not self.lod:
      for side in [-1,1]:g.screw((side*(w*.5+1.89),side*12.94,9.14),1.,c.alloy,c.gap,i*.716)
  with g.xf(r=(rad(79.67),0.,rad(181.))):
   g.rounded((0.,0.,230.5),(83.,53.,7.6),2.3,c.spare,'XY',5)
  g.commit()
  self.cluster()
  self.projector(23.,11.3,'Primary')
  self.projector(149.,11.86,'Return')
  self.projector(180.,66.17493,'Overhead')
 def cluster(self):
  c=self.c
  g=self.shop('Turret','Radar eye • stepped housing',.57,3)
  # Broad trapezoidal hood, front tangent to the 33° meridian.
  with g.xf((0,0,0),(rad(56.67),0.,0.)):
   path=[(-67.,-52.),(67.,-52.),(68.,-49.),(52.6,51.),(49.6,54.8),(-49.6,54.8),(-52.,52.),(-68.,-49.)]
   g.extrude(path,201.,40.1,c.gap,'XY')
   g.extrude([(x+.33,y) for x,y in path],209.,33.19,c.pie,'XY')
   g.extrude([(x*.967,y*.958) for x,y in path],241.,3.,c.pie,'XY')
   g.block((0,-51.97,232.),(136.,9.,31.),c.pie)
   g.block((0,-54.,235.),(126.,4.98,22.),c.gap)
   g.block((0,-56.63,235.),(92.,2.61,20.),c.steel)
   for y in [-27.,-.43,27.31]:
    g.block((58.-y*.137,y,229.3),(11.29,21.721,30.),c.pie,-.13)
    g.block((58.-y*.137,y,246.08),(9.,20.18,4.),c.pie,.13)
   for y in (-43.,41.63):
    for s in [-1,1]:g.screw((s*(47.-y*.12),y,244.24),2.06,c.jet,c.gap,s*y)
  g.commit()
  g=self.shop('Turret','Radar eye • objective and iris',0)
  with g.xf((0,0,0),(rad(56.67),0.,0.)):
   for r,ri,z,h,m in [(42.,39.,244.,3.,c.jet),(39.4,34.8,246.6,4.9,c.black),(37.2,34.4,249.,3.2,c.neck),
                       (34.91,33.37,249.3,2.8,c.gap),(34.7,33.31,250.9,1.,c.jet)]:
    g.band((0.,0.,z),ri,r,h,m,g.count(92))
   g.cyl((0.,0.,245.),34.,2.,c.iris,94)
   g.cyl((0.,0.,247.),24.1,2.,c.black,91)
   g.hoop((0.,0.,246.19),28.1,.796,c.eye,84,8)
   g.oval((0.,0.,247.),(33.8,33.8,11.1),c.lens,g.count(92),g.count(39))
   g.oval((0.,0.,245.),(17.31,17.31,8.2),c.black,g.count(72),g.count(28))
   g.hoop((0.,0.,247.19),32.77,.243,c.pewter,91,7)
   for i in range(37 if not self.lod else 0):
    with g.xf(r=tau*i/37):
     g.block((0.,38.17,249.21),(.813,1.17,.26),c.steel)
  g.commit()
 def projector(self,deg,el,name):
  c=self.c
  g=self.shop('Turret',name+' • holo projector',0)
  with g.xf(r=(rad(90.-el),0.,rad(deg))):
   n=g.count(64)
   g.cyl((0,0,228.),29.,11.,c.jet,n)
   g.hoop((0,0,232.8),27.4,1.26,c.pewter,n,9)
   g.lathe((0,0,0),[(26.3,227.),(26.,233.),(24.4,239.),(22.23,242.),(22.11,246.)],c.steel,n)
   for z,r,d,h,m in [(239.,24.,18.,1.7,c.worn),(241.,23.83,17.,2.45,c.pewter),(247.,23.,18.,12.,c.alloy),(253.6,23.79,19.91,1.81,c.cr),
                     (254.6,24.4,18.,2.42,c.alloy),(256.6,22.31,17.,1.97,c.steel),(257.4,21.,18.66,2.3,c.gap),(258.,19.9,17.,2.,c.cr)]:
    g.band((0.,0.,z),d,r,h,m,n)
   g.cyl((0,0,251.1),17.73,1.86,c.neck,n)
   g.hoop((0.,0.,252.2),14.86,.84,c.jet,n,7)
   g.hoop((0.,0.,253.),11.32,.62,c.cr,n,6)
   g.oval((0.,0.,254.1),(15.3,15.3,5.),c.lens,n,17)
   g.oval((0.,0.,252.36),(9.8,9.8,1.91),c.iris,n,13)
   if not self.lod:
    for i in range(9):
     u=tau*i/9.
     g.rod(polar(u,24.,245.4),polar(u,23.55,251.5),.344,c.pewter,7)
  g.commit()

 def lights(self):
  c=self.c
  g=self.shop('Turret','Status bezel',0)
  for i,a in enumerate([1.08,181.]):
   with g.xf(r=(rad(79.67),0,rad(a))):
    n=g.count(56)
    g.cyl((0,0,232.),22.1,8.,c.neck,n)
    for r,z,h,m in [(20.47,236.,1.,c.pewter),(19.91,236.3,1.86,c.gap),(20.9,237.,.541,c.jet)]:
     g.band((0.,0.,z),r-1.,r,h,m,n)
    g.oval((0.,0.,236.5),(18.63,18.63,2.13),c.ice if i else c.status,n,g.count(16))
    g.hoop((0,0,236.),18.67,.71,c.cr,n,7)
  g.commit()
  # All the cells in a bank move 0.92 mm past their individual diffuser.
  # A different sequence is used for the overhauled navigator.
  for n in range(4):
   g=self.shop('Turret','Logic display %d'%n,0,unique=True)
   R=random.Random(5259+self.edition*5)
   self.ctl('Logic.%d'%n,'Turret',(-.01,0,0),13)
   g.hub=self.controls['Logic.%d'%n]
   for a,rows,cols,sx,sy in [(-24.,2,5,5.1,5.341),(-114.,1,24,5.29,3.8)]:
    for i in range(rows):
     z=28.+34.1*i if rows==2 else 56.
     with g.faceon(a,sqrt(231.**2-z*z)-.5,z):
      for j in range(cols):
       for k in range(4):
        u=R.randrange(4);t=R.random()
        if n==u:
         m=(c.ice if t<.494 else c.violet if t<.749 else c.frost) if rows>1 else (c.led if t<.31 else c.ice if t<.64 else c.fire)
         g.block(((j-(cols-1)*.5)*sx,(k-1.5)*sy,11.034),(3.87,3.13,1.),m)
   g.commit()
 def indicate(self,f,w):
  k=1 if self.red else 0
  # Compress inwards in the plane of the bearing, never in height.
  for j in range(4):
   u=sin(j*3.79+f*.328+k*1.94)+.768*cos(f*.188+j*2.69+k)
   r=1. if u+w*.667>.11 else .9945
   key(self.controls['Logic.%d'%j],'scale',f,(r,r,1.))
 def services(self):
  c=self.c
  # Lift doors along the drum follow a common circular seam.
  g=self.shop('Drum','Panel saw',.283,2)
  def door(d,x,z,w,h,m,lip=2.,add=0.):
   if w<=0 or h<=0:return
   a=d+degrees(x/232.)
   g.sector(a,w,231.91+add,z,h,3.1,c.edge)
   g.sector(a,w-lip*1.41,232.32+add,z,h-lip*1.41,3.4,c.steel)
   g.sector(a,w-lip*2.39,233.1+add,z,h-lip*2.39,3.06,m)
  for a in (0,180):
   for s in [-1,1]:
    x=s*207.91
    door(a,x,-71.,65.3,304.6,c.spare)
    door(a,x,-69.,48.,271.,c.eggshell,1.406,1.69)
    door(a,x,-252.,65.,32.,c.spare,1.427)
    if a==0 and s==1:
     door(a,s*114.83,-146.,106.,168.,c.eggshell)
     for k in range(3):door(a,s*(80.+k*32.8),-325.,27.,80.46,c.spare if k==1 else c.eggshell,1.38)
    if a==180 or (a==0 and s>0):
     door(a,s*111.,-252.,106.,30.,c.eggshell,1.683)
   door(a,0.,-251.,102.,32.,c.eggshell)
   if a==0:
    door(0,-114.75,-85.,106.,52.,c.eggshell,1.8)
    door(0,-85.,-174.,48.,104.,c.spare)
    door(0,-115.,-252.,103.5,32.,c.eggshell)
   else:
    door(a,0.,28.,329.,109.,c.spare)
    door(a,0.,28.,304.,89.,c.eggshell,1.371,1.81)
    for k in range(3):door(a,(k-1)*111.,-133.,102.,194.,c.eggshell)
    for s in (-1,1):
     door(a,s*112.,-325.,104.,82.,c.spare)
     door(a,s*112.,-325.,79.,63.,c.eggshell,1.764,1.87)
  for a in (-90.,90.):
   for s in (-1,1):
    g.sector(a+21.*s,9.,230.76,-68.,309.,1.9,c.edge)
    g.sector(a+21.*s,3.,231.48,-68.,308.,2.11,c.steel)
   g.sector(a,150.,231.4,-58.,293.,2.,c.edge)
   g.sector(a,143.,232.13,-58.,287.,2.,c.spare)
  g.commit()
  # Twin blue articulated utility arms. The channel backing curves,
  # yet the hinge covers are flat over the tool pivots.
  g=self.shop('Drum','Tiered utility arms',.627,3)
  g.sector(0.,333.,232.2,28.,150.,4.3,c.edge)
  g.sector(0.,327.,234.,28.,143.,4.7,c.eggshell)
  g.sector(0.,301.,234.6,87.,21.46,2.69,c.gap)
  g.sector(0.,296.3,236.,81.,9.41,3.44,c.id)
  for s,z in [(-1,41.),(1,-14.7)]:
   g.sector(0.,292.,235.,z,31.,3.1,c.gap)
   g.sector(0.,280.,236.,z,21.4,2.67,c.pewter)
   g.sector(-s*130./232.*180./pi,21.,238.,z,26.,4.,c.id)
   g.sector(s*119./232.*180./pi,37.,237.,z,24.,3.,c.id)
   g.sector(-s*71./232.*180./pi,63.,239.2,z,29.7,8.13,c.id)
   g.sector(s*32./232.*180./pi,106.,238.8,z,18.31,8.,c.id)
   g.sector(s*89./232.*180./pi,36.,240.6,z,26.,11.,c.id)
   with g.xf((0,0,z)):
    # Rolled edge of the casting. The free end tapers into the notch.
    def blade(sections,R):
     rows=[]
     for x,h in sections:
      a=s*x/234.
      rows.append([polar(a,233.,-h),polar(a,233.,h),polar(a,R,h),polar(a,R,-h)])
     k=len(g.smooth)
     g.rows(rows,c.id,wrap=True,cap=True,rev=s<0)
     for i in range(k+4,len(g.smooth),4):g.smooth[i]=True
    blade([(-123.,9.8),(-118.,10.3),(-109.,12.),(-99.,15.1),(-92.,16.946),(-76.,17.1),(-51.,17.1),(-31.,17.1),(-19.,17.1),(-12.,17.1),(0.,17.4),(19.,17.7),(25.,17.3),(26.5,16.7)],244.1)
    blade([(19.,8.31),(34.,8.73),(48.,8.93),(60.,10.),(68.,12.1),(80.,14.1),(85.,14.71),(94.,14.),(114.,12.),(123.,10.)],241.3)
    with g.faceon(s*27.7,238.,0):
     g.cyl((0,0,-1.76),10.72,5.,c.id,g.count(38))
     g.cyl((0,0,.447),5.1,1.,c.id,24)
  g.commit()
  self.vents()
  self.pipes()
 def pipes(self):
  c=self.c
  g=self.shop('Drum','Access panels • lower skirt',.306,2)
  # A shallow access recess clears the swing of the lower spar.
  for side in [-1,1]:
   a=side*70.
   g.sector(a,32.,230.67,-326.,82.,2.64,c.steel)
   g.sector(a,29.1,231.87,-326.,78.6,3.2,c.spare)
   with g.faceon(a,232.,-326.):
    for h in [-31.1,31.1]:g.screw((0.,h,.0),2.77,c.pewter,c.jet,side*.88)
    for k in range(4):g.block((0.,-13.+8.*k,.0),(21.,4.1,2.04),c.gap)
  for deg in (0,180):
   size=1.
   with g.along(deg,230.,-325.36):
    with g.xf(s=size):
     g.block((0.,5.6,0.),(84.,16.,81.4),c.spare)
     g.block((0.,-1.96,0.),(78.91,5.,78.),c.id if not deg%180 else c.engraved)
     with g.xf((0.,-4.,0.),disk(0)):
      n=g.count(68)
      g.cyl((0.,0.,1.),38.,3.1,c.jet,n)
      g.cyl((0.,0.,2.9),29.,2.,c.dark,n)
      for r,z,h,m in [(38.,3.3,4.2,c.pewter),(34.71,5.21,1.6,c.worn),(30.,4.,3.,c.steel),(18.36,6.44,5.87,c.pewter)]:
       g.band((0.,0.,z),r-2.3,r,h,m,n)
      for i in range(6):
       a=i*tau/6.+.524
       g.block(polar(a,24.76,6.06),(3.46,17.37,4.9),c.alloy if i%2 else c.pewter,a)
      g.cyl((0,0,5.411),16.,6.21,c.gap,n)
      g.cyl((0.,0.,8.28),10.66,4.4,c.id,n)
      g.cyl((0.,0.,10.4),7.1,1.881,c.alloy,n)
      for x in (-34.,34.):
       for y in (-34.,34.):g.screw((x,y,.71),2.2,c.alloy,c.gap,(x+y)*.016)
  with g.along(-28.,230.,-325.):
   g.block((0.,4.,0.),(84.,17.,79.),c.edge)
   g.block((0.,-4.,0.),(77.,5.,71.),c.jet)
   g.taper(0.,-11.,-33.,33.,68.,36.,37.,13.,c.spare,dy=-6.)
   g.block((0.,-21.,0.),(27.,12.,68.),c.eggshell)
   for s in (-1,1):g.block((s*9.84,-27.,21.),(1.2,.785,17.),c.edge)
  g.commit()

 def vents(self):
  c=self.c
  # The openings are recessed in a substantial casting. Horizontal
  # louvres tumble into the well; two light baffles sit deeper still.
  g=self.shop('Drum','Thermal outlets • casting',.263,2)
  def contour(w,h,r,n=9):
   return rounded(w,h,r,g.count(n))
  g.sector(0.,95.,233.,-141.,178.,4.8,c.worn)
  g.sector(0.,92.,234.36,-141.,175.,5.22,c.id)
  for idx,z in enumerate((-98.,-183.)):
   with g.xf((0.,-235.,z)):
    g.rounded((0.,1.92,0.),(78.,8.,82.83),28.,c.jet,'XZ',10)
    g.rounded((0.,-2.,0.),(68.,2.51,76.84),23.,c.dark,'XZ',12)
    for x in [-20.,0.,20.]:g.block((x,-4.,0.),(2.071,4.,67.4),c.jet)
    g.surround(contour(78.,81.,27.),contour(65.,72.,24.),-7.,8.,c.steel)
    g.surround(contour(76.,82.,28.),contour(64.,71.,24.),-11.64,6.36,c.alloy)
    g.surround(contour(71.7,76.65,27.),contour(68.,73.,24.),-12.4,1.11,c.worn)
    if idx:inner=8
    else:inner=5
    for j in range(inner):
     t=(j-(inner-1)*.5)*68/inner
     w=63.9-19.*(t/34.)**4
     g.block((0.,-7.,t),(w,7.46,2.86),c.pewter,(rad(15.),0.,0.))
     g.block((0.,-10.32,t-.61),(w-.7,1.817,1.97),c.alloy)
  with g.along(-35.46,0.,-174.9):
   for i in range(6):
    z=(i-2.5)*18.228
    g.clip((0.,-229.6,z),39.,13.7,6.75,c.edge)
    g.clip((0.,-232.,z),38.,12.,7.,c.pewter)
    g.block((0.,-235.1,z),(31.4,3.11,6.),c.jet)
    g.block((0.,-236.7,z+2.98),(32.3,3.31,1.18),c.alloy)
    g.block((0.,-236.23,z-2.26),(31.,1.,1.),c.steel)
  g.commit()
  g=self.shop('Drum','Heat sinks and ventilator housings',.48,2)
  for deg in [-54.,-126.,54.,126.]:
   with g.along(deg,230.,-317.9):
    g.block((0.,6.,0.),(99.,23.,96.),c.edge)
    g.block((0.,-4.,0.),(94.7,3.3,88.4),c.steel)
    g.block((0.,-6.,4.),(91.,4.,78.),c.gap)
    for i in range(5):
     g.block(((i-2)*18.51,-8.,5.),(4.871,8.,76.),c.pewter)
    for i in range(4):
     x=(i-1.5)*18.51
     for j in range(6):
      g.block((x,-7.,(j-2.5)*11.8+5.),(18.,1.4,2.),c.jet)
    g.block((0.,-7.,-39.),(92.,9.,7.1),c.alloy)
  g.commit()
 def outriggers(self):
  c=self.c
  for s,k in self.sides():
   part='Spar.'+k
   # Sideways work in (horizontal fore/aft, height). The front
   # face of the two spats forms the fork for the shoulder swivel.
   g=self.shop(part,'Trunnion and shoulder arch',1.12,3)
   with g.xf((0,0,0),r=pi if s<0 else 0):
    def slab(path,x,d,m):g.extrude(path,x,d,m,'YZ')
    def arch(r,bottom,return0=0.):
     return [(-r,bottom),(r,bottom)]+[(r*cos(t),r*sin(t)) for t in np.linspace(0.,pi,g.count(44))]
    g.rod((-57.,0.,0.),(22.,0.,0.),75.,c.pewter,g.count(86))
    for x,r,w,m in [(-48.,77.,4.73,c.alloy),(-44.,78.,3.,c.jet),(-41.,78.,4.,c.worn),(-37.,76.,4.,c.pewter)]:
     g.rod((x,0.,0.),(x+w,0.,0.),r,m,g.count(86))
    slab(arch(88.,-115.),-33.,38.,c.eggshell)
    slab([(-86.1,-91.),(86.1,-91.),(86.1,-119.),(47.1,-157.),(47.1,-336.),(-47.1,-336.),(-47.1,-157.),(-86.1,-119.)],-32.,49.,c.spare)
    slab(arch(90.,-108.),-7.,10.31,c.edge)
    slab(arch(89.6,-106.),1.,25.,c.eggshell)
    slab([(-88.,-107.),(-55.,-141.),(-55.,-59.),(55.,-59.),(55.,-141.),(88.,-107.)]+[(88.*cos(t),88.*sin(t)) for t in np.linspace(0.,pi,g.count(42))],24.,12.,c.eggshell)
    # Raised rim, convex outer edge, return at inner radius
    path=[(-88.,-96.)]+[(88.*cos(t),88.*sin(t)) for t in np.linspace(pi,0.,g.count(51))]+[(88.,-96.),(78.,-105.)]+[(78.*cos(t),78.*sin(t)) for t in np.linspace(0.,pi,g.count(51))]+[(-78.,-105.)]
    slab(path,32.,7.,c.chalk)
    slab(arch(72.,-82.),34.,3.12,c.spare)
    for v in (-1,1):
     g.block((-8.612,88.61*v,-110.3),(42.,4.7,12.37),c.spare)
     g.block((-8.533,91.21*v,-110.61),(37.,2.,7.2),c.pewter)
    g.block((-13.,0.,-221.),(42.,86.,145.),c.eggshell)
    g.block((8.,0.,-237.),(24.,66.,161.),c.spare)
    g.block((1.,0.,-244.),(61.,71.,165.),c.eggshell)
    # Sculpted lower spat with a narrow return leading to the axle
    slab([(-90.,-320.),(90.,-320.),(89.,-381.),(46.,-454.),(32.,-495.),(-32.,-495.),(-46.,-454.),(-89.,-381.)],-36.,76.,c.eggshell)
    slab([(-84.,-332.),(84.,-332.),(81.,-377.),(40.,-453.),(-39.,-453.),(-83.,-379.)],38.,6.,c.spare)
    g.block((-2.,0.,-331.),(86.,186.,19.),c.spare)
    g.block((-2.,0.,-319.),(82.,190.,3.64),c.pewter)
    g.block((-2.,0.,-322.),(89.,193.,6.),c.eggshell)
    g.block((-12.,0.,-459.5),(37.,84.,103.),c.spare)
    g.rod((-36.,0.,-513.),(19.,0.,-513.),39.6,c.spare,g.count(63))
    g.rod((19.,0.,-513.),(40.,0.,-513.),34.51,c.edge,g.count(49))
    g.rod((32.,0.,-513.),(44.,0.,-513.),30.14,c.steel,g.count(41))
    g.rounded((12.,0.,-475.),(53.,56.,75.),12.,c.spare,'YZ',7)
    g.rod((-54.,0.,-513.),(51.,0.,-513.),25.6,c.pewter,g.count(54))
   g.commit()
   self.spark(s,k)
 def spark(self,s,k):
  c=self.c
  part='Spar.'+k
  g=self.shop(part,'Counterbalance • spindle',.418,2)
  with g.xf(r=pi if s<0 else 0):
   n=g.count(64)
   def hub(y,z,r,m,x=32.,h=6.):
    g.rod((x,y,z),(x+h,y,z),r,m,n)
   for x,r,h,m in [(34.,44.,5.,c.edge),(36.,42.,8.,c.jet),(39.,38.,6.,c.pewter),(43.,29.,2.99,c.gap),(45.,23.,2.17,c.alloy),(47.,17.,3.1,c.steel),(50.,11.7,3.,c.engraved)]:
    hub(0.,0.,r,m,x,h)
   for y in (-59.,59.):
    for z in [-1.,-42.]:
     hub(y,z,8.81,c.steel,34.,7.1)
     hub(y,z,6.81,c.pewter,41.,3.)
     hub(y,z,4.,c.jet,43.9,1.6)
    g.block((40.,y,-99.),(12.,19.,24.),c.edge)
    g.rod((47.,y,-99.),(42.,y,-99.),6.4,c.pewter,16)
   for x,y,z,l,w,h,m in [(29.,0.,-169.,27.,58.,251.,c.jet),(43.,0.,-146.,12.,48.,181.,c.id),
                         (43.,0.,-64.,26.,64.,51.,c.id),(49.,0.,-77.,13.,45.,13.,c.id),
                         (44.,0.,-238.,17.,36.,161.,c.id),(43.,0.,-298.,17.,51.,33.,c.id),
                         (36.,0.,-277.,18.,41.,16.,c.worn),(38.,0.,-165.,19.,41.,7.,c.pewter),
                         (37.,0.,-316.,41.,65.,14.,c.steel),(38.,0.,-338.,37.,59.,42.,c.id),
                         (45.,0.,-367.,18.,47.,12.,c.id),(47.,0.,-399.,8.,34.,49.,c.spare),
                         (47.,0.,-383.,12.,29.,14.,c.id),(51.,0.,-418.,9.,27.,37.,c.id)]:
    g.block((x,y,z),(l,w,h),m)
   # Long piston with end stops and actual polished rod in the centre
   for x,r,z0,z1,m in [(48.,13.,-150.,-103.,c.id),(48.,11.,-294.,-137.,c.alloy),(48.,14.,-282.,-250.,c.pewter),
                        (48.,14.,-177.,-146.,c.pewter),(48.,9.,-258.,-152.,c.cr)]:
    g.cyl((x,0.,(z0+z1)/2),r,z1-z0,m,g.count(36))
   for z in [-289.,-281.,-262.,-257.,-248.,-180.,-173.,-152.,-137.,-118.]:
    g.cyl((48.,0.,z),14.55,3.21,c.alloy,g.count(32))
   for v in (-1,1):
    g.block((42.,v*19.,-218.),(11.,9.,128.),c.id)
    g.block((39.,v*39.,-298.),(12.,7.,46.),c.pewter)
    g.block((-5.,v*62.,-125.),(38.,24.,23.),c.pewter)
    g.block((-5.,v*68.,-121.),(31.,18.,29.),c.edge)
    for t in [-1,1]:
     g.block((-5.+9*t,v*79.,-123.),(11.,18.,9.),c.alloy)
    with g.xf((0.,v*88.,-367.),disk(0. if v<0 else pi)):
     g.block((0.,8.,1.),(25.,25.,8.),c.edge)
     g.block((0.,8.,4.7),(20.,20.,4.1),c.id)
     g.block((0.,-10.,1.1),(21.,5.,5.),c.id)
   for z,m in [(-452.,c.spare),(-481.,c.steel)]:
    g.cyl((45.,0.,z),17.,28.,m,g.count(27))
  g.commit()

 def shoes(self,part,front=False):
  z=-163. if front else -183.
  c=self.c
  g=self.shop(part,'Running boards',.812,3,1.05)
  l,w,H=(255.,146.,89.) if front else (416.,164.,122.)
  # Wedge section and two full width soles. Keep enough clearance
  # for a visible dark strip of rubber in front and rear elevation.
  for h,a,b,r,t,m in [(8,l-20,w-6,7.,6.,c.gum),(16,l-5,w+1,7.,13.,c.spare),(23,l,w+5,6.,6.,c.edge),
                     (27,l+3,w+6,6.,4.,c.eggshell),(31,l-11,w-2,5.,5.,c.pewter)]:
   g.rounded((0.,0.,z+h),(b,a,t),r,m,'XY',4)
  k=37. if front else 61.
  tip=l*.5-7.
  top=tip-k;ht=H
  shape=[(-tip,z+32.),(tip,z+32.),(top,z+ht),(top-13.,z+ht+2.4),(-top+13.,z+ht+2.4),(-top,z+ht)]
  g.extrude(shape,-w*.5,w,c.eggshell,'YZ')
  for s in (-1,1):
   y=s*(tip-.5*k)
   pt0=V((0,s*(tip+.3),z+33.));pt1=V((0,s*top,z+ht))
   mid=(pt0+pt1)*.5
   dx=(pt1-pt0)
   # Reinforced centre spine, groove and two stamped shoulders.
   with g.xf(mid,(atan2(-s*dx.z,abs(dx.y)),0,0)):
    g.block((0,0,1.11),(41.,dx.length-2.,3.),c.edge)
    g.block((0,0,2.41),(32.,dx.length-4.1,3.4),c.spare)
    for v in [-1,1]:g.block((v*(w/2-11),0,1.09),(19.31,dx.length-1.,2.89),c.spare)
   with g.xf(r=pi if s<0 else 0):
    for j in range(5 if not front else 3):
     if j==0:g.block((0.,l/2-1.6,z+16.),(w-12.,3.6,7.71),c.pewter)
     g.block(((j-(2 if not front else 1))*28.,l/2+.31,z+16.),(22.,2.,4.93),c.steel)
    for j in range(10 if not front else 6):
     g.block((w/2+1.,(j-(4.5 if not front else 2.5))*39.,z+16.),(2.71,33.4,8.27),c.pewter)
     g.block((w/2+1.8,(j-(4.5 if not front else 2.5))*39.,z+16.),(2.62,26.18,4.41),c.steel)
  g.commit()
  g=self.shop(part,'Tread and wheel',0,2,.81)
  for sign in [-1.,1.]:
   y=sign*(l*.5-53.)
   for j in [-1.,1.]:
    for k in range(3):
     x=j*35.+k*9.
     g.rod((x-7.,y,z+32.),(x+1.,y,z+32.),32.,c.gum,g.count(48))
   g.rod((-49.,y,z+32.),(51.,y,z+32.),25.,c.jet,g.count(48))
   # Silver shadow line at the bottom edges of each tread
   for v in [-1.,1.]:
    for j in range(3):
     x=51.*v
     g.rod((x,y,z+32.),(x+4*v,y,z+32.),23.-j*3.,c.steel,g.count(40))
  g.commit()
  g=self.shop(part,'Axle clevis',.956,3,.69)
  radius=45. if front else 49.
  for sign in [-1.,1.]:
   width=102. if front else 152.
   a=(59. if front else 62.3)*sign
   path=[(-width*.5,z+ht-3.),(width*.5,z+ht-3.),(.5*width,z+ht+9.)]+[(radius*cos(t),radius*sin(t)) for t in np.linspace(0.,pi,g.count(39))]+[(-width*.5,z+ht+9.)]
   g.extrude(path,a-9.1,18.2,c.eggshell,'YZ')
   g.rod((a-11.,0.,0.),(a+11.,0.,0.),38.,c.spare,g.count(43))
   g.rod((a-11.31,0.,0.),(a+11.31,0.,0.),26.,c.edge,g.count(36))
   with g.xf((a+sign*11.3,0.,0.),(0,rad(90.)*sign,0)):
    g.cyl((0.,0.,1.),19.,4.,c.pewter,g.count(32))
    g.cyl((0.,0.,3.3),14.9,3.,c.worn,12)
    g.cyl((0.,0.,5.11),11.7,3.76,c.edge,6)
    g.cyl((0.,0.,7.13),6.4,2.1,c.pewter,6)
   if not front:
    a*=1.313
    g.extrude([(v*width,d+z) for v,d in [(-.775,37.),(.775,37.),(.477,109.),(-.45,109.)]],a-2.2,4.33,c.spare,'YZ')
    g.extrude([(v*width,d+z) for v,d in [(-.712,42.),(.712,42.),(.442,105.),(-.421,105.)]],a+sign*2.,sign*1.76,c.edge,'YZ')
    g.extrude([(v*width,d+z) for v,d in [(-.653,44.),(.653,44.),(.423,100.),(-.414,100.)]],a+sign*3.,sign*3.,c.eggshell,'YZ')
    g.rounded((a+sign*5.,0,z+68.),(9.,73.,64.),8.,c.edge,'YZ')
    g.rounded((a+sign*8.,0,z+65.),(8.,65.,59.),6.,c.spare,'YZ')
    g.block((a+sign*13.1,0.,z+77.),(4.11,62.,5.14),c.pewter)
  g.commit()
 def treads(self):
  c=self.c
  for s,k in self.sides():
   part='Truck.'+k
   self.shoes(part)
   g=self.shop(part,'Accumulator and disconnect',.747,3,.73)
   with g.xf((-s*111.,0.,0.)):
    # The rounded top is separate from the hinge and its contacts.
    g.rounded((0.,-12.,-106.),(55.,224.,124.),13.,c.spare,'XY',7)
    g.rounded((s*12.,-11.,-111.),(53.,213.,119.),14.,c.spare,'XZ',7)
    g.rod((0.,-119.,-59.),(0.,97.,-59.),29.,c.eggshell,g.count(48))
    for y in (-116.,83.):
     g.block((0.,y,-67.),(57.,9.,57.),c.eggshell)
     g.rod((0.,y-7.,-59.),(0.,y+1.,-59.),30.61,c.spare,g.count(52))
    for v in [-1,1]:
     g.rounded((16.*v,-9.,-50.),(16.,206.,29.),6.,c.eggshell,'XZ',4)
     g.rounded((15.*v,-122.,-65.),(14.,16.,45.),4.88,c.eggshell,'XZ',4)
     g.block((15.*v,-130.,-66.),(10.,5.,23.),c.id)
     g.rod((15.*v,-123.,-46.),(15.*v,-132.,-46.),5.,c.steel,16)
    g.block((0.,-132.,-59.),(4.,3.,43.),c.pewter)
   g.commit()
   self.braid(s,k)
 def braid(self,s,k):
  c=self.c;part='Truck.'+k
  g=self.shop(part,'Jumper sockets',.424,2,.23)
  paths=[]
  for i in [0,1]:
   a=V((-s*(122.-i*25.),-126.,-126.-i*14.))
   z=-87.-i*34.
   b0=V((s*41.,-149.-i*21.,z))
   for p,axis in [(a,V((0,-1,0))),(b0,V((0,-.77,.64)).normalized())]:
    with g.xf(p,axis.to_track_quat('Z','Y')):
     for j,(z0,h,r,m) in enumerate([(-9.,27.,12.,c.edge),(4.,3.,12.72,c.steel),(8.,7.,10.76,c.pewter),(13.,5.41,9.47,c.worn),(18.,7.51,8.8,c.brass)]):
      g.cyl((0.,0.,z0),r,h,m,8 if j==2 else g.count(33))
   p0=a+V((0.,-13.,0.));p1=a+V((s*4.,-129.-i*6.,-4.))
   p2=b0+V((-s*(35.+i*21.),-109.+i*9.,35.+11.*i))
   p3=b0+V((0.,-14.,10.))
   pts=[p0*(1.-t)**3+p1*(3*t*(1.-t)**2)+p2*(3*t*t*(1.-t))+p3*t**3 for t in np.linspace(0.,1.,49)]
   g.rope(pts,6.94,c.copper,14)
   paths.append(pts)
  g.commit()
  if not self.lod:
   g=self.shop(part,'Twisted copper and fibre',0)
   for pts in paths:
    # Resample the sheath; the twist follows along a sliding frame.
    h=[]
    for j in range(48*4+1):
     k=min(int(j/4),47);u=j*.25-k
     h.append(pts[k].lerp(pts[k+1],u))
    basis0=[];a=V((1.,0.,0.));s0=0.
    for j,p in enumerate(h):
     t=(h[min(j+1,len(h)-1)]-h[max(j-1,0)]).normalized()
     b=t.cross(a).normalized();a=b.cross(t).normalized()
     if j:s0+=(h[j]-h[j-1]).length
     basis0.append((a,b,s0*.21))
    for j in range(9):
     t=j*tau/9.
     g.rope([p+(a*cos(t+d)+b*sin(t+d))*6.69 for p,(a,b,d) in zip(h,basis0)],1.24,c.copper if j%3 else c.worn,6)
   g.commit()

 def stinger(self):
  c=self.c
  self.shoes('Nose wheel',front=True)
  g=self.shop('Jack','Pilot leg • oleo strut',.721,3)
  g.rounded((0.,0.,133.),(76.,82.,211.),14.,c.eggshell,'XY',7)
  g.rounded((0.,0.,75.),(85.,87.,69.),16.,c.spare,'XY',7)
  g.rounded((0.,0.,104.),(88.,90.,6.),14.,c.pewter,'XY',7)
  g.rod((-37.,0,0),(37.,0.,0.),36.,c.edge,g.count(42))
  g.rod((-55.,0,0),(55.,0.,0.),24.,c.pewter,g.count(43))
  g.block((0,0,31.),(53.,64.,72.),c.eggshell)
  for x in [-26.,26.]:
   g.cyl((x,-39.,151.),7.118,86.,c.cr,24)
   g.cyl((x,-39.,122.),9.4,12.,c.worn,24)
   g.cyl((x,-39.,116.),8.6,2.,c.id,24)
  g.block((0.,-44.,61.),(29.,4.,52.),c.edge)
  g.block((0.,-46.8,66.),(22.,2.89,31.),c.spare)
  g.block((0.,-49.31,71.),(19.6,3.,8.),c.pewter)
  g.commit()

def figure(j,lod):
 a=Navigator(j,lod=lod)
 a.example()
 return a
