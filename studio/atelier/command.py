"""Field dress. Articulated adaptations of Aaron Hughes' Kenobi (3025612)
and Skywalker (3025979) kits. Chest, arms and individual greaves keep local maps.
Source geometry credit in Parts/source.json and the asset catalogue.
"""
from atelier.cutter import *
from cast.gauntlet import glove,pattern
import json
def patina(pale,offset=0):
 name='Parade • '+('ivory' if pale else 'midnight')+' '+str(offset)
 if db.materials.get(name):return db.materials[name]
 base=(['#c9c6b7','#c1bcae','#d1cdbf','#b4b3ab'] if pale else ['#424a58','#353c46','#515c6a','#34383d'])[offset]
 m,g=startmat(name,base)
 uv=g.node('Attribute',attribute_name='cut').outputs['Vector']
 nick=g.node('Attribute',attribute_name='forging').outputs['Fac']
 face=g.node('Attribute',attribute_name='signal').outputs['Vector']
 stain=g.noise(uv,23,5.4,.647,.277)
 grain=g.noise(uv,587,2.4,.701,.269)
 pat=g.noise(uv,154,3.5,.652,.174)
 line=g.noise(g.vec('MULTIPLY',uv,(.726,1.,18.82)),81.,3.7,.59,.143)
 # The edge rubs clear in patches. Most of the lacquer is left intact.
 chip=g.mul(g.map(nick,.644,.984,0.,1.),g.map(g.madd(grain,.515,pat),.677,.829,0.,.847))
 scratch=g.mul(g.map(line,.624,.736,0.,1.),g.map(stain,.477,.738,0.,.942))
 pit=g.map(g.add(pat,g.mul(grain,.476),g.mul(stain,.522)),1.159,1.322,0.,.824)
 mark=g.tex(AS/'cast/Vermilion.png',face,'Non-Color');mark.extension='CLIP'
 red=g.mul(g.wire(g.node('RGBToBW'),mark.outputs[0]),g.map(grain,.235,.455,.331,1.))
 mix=g.mix(base,'#83252c' if pale else '#833136',red)
 tone=g.tint(mix,g.madd(stain,.573,.633))
 wear=g.add(chip,scratch,pit)
 tint=g.mix(tone,'#524c48' if pale else '#b7b6b2',wear)
 rough=g.add(g.madd(stain,.164,.251 if pale else .288),g.mul(grain,.046),g.mul(pat,.072),g.mul(red,.043),g.mul(wear,-.077))
 metal=.263 if pale else .747
 n=g.bump(grain,.000061,.381)
 n=g.bump(pat,.000151,.186,n)
 n=g.bump(g.add(g.mul(scratch,-.61),g.mul(red,.214),g.mul(chip,-.515),g.mul(pit,-.891)),.000409,.433,n)
 shader=g.bsdf(tint,rough,g.madd(red,-.163,metal),n,Coat_Weight=.226,Coat_Roughness=.262)
 g.result(shader);return m

class Kit:
 def __init__(self,a):
  self.a=a;self.H=a.H;self.B=a.bodice;self.J=a.edition;self.pale=self.J==14
  self.meta=json.loads((AS/'cast/Parts/source.json').read_text())
  self.hull=[patina(self.pale,i) for i in range(4)]
 def place(self,name,transform,bone='Chest',shade=0,crest=False):
  tag='%02d_%s'%(self.J,name)
  p=AS/'cast/Parts'/(tag+'_camera.npz')
  spec=self.meta[tag]
  with np.load(p) as d:
   v,fs,nick,pins=[d[k] for k in ('v','f','nick','pins')]
  coords=transform(v.copy())
  if isinstance(coords,tuple):coords,wt=coords
  else:wt=None
  pts=np.ascontiguousarray(coords*self.H,dtype='f')
  a=self.a
  o=mesh(a.name+' • Kit / '+name.replace('_',' '),pts.tolist(),fs.tolist(),self.hull[shade],a.co,a.root,sm=True)
  o['Adapted from']=spec['file'];o['Attribution']=spec['author']+'  ·  '+spec['license']
  o['Original page']=spec['source']
  if crest:
   x,y,z=v.T
   # Lay the insignia onto the curved face between the two rolled lips.
   u=(z+.755)/4.01;w=(y-54.21)/4.351
   if not self.pale:u=(z+.77)/3.262;w=(y-55.186)/3.47
   attr(o,'signal','FLOAT_VECTOR','POINT',np.column_stack((.5+u,.5+w,0.*z)))
  attr(o,'cut','FLOAT_VECTOR','POINT',pts)
  attr(o,'forging','FLOAT','POINT',nick)
  data=o.data
  data.set_sharp_from_angle(angle=rad(29.))
  # Manufacturing mould has a sub-millimetre break along its edge.
  bevel(o,.000473 if self.pale else .000553,seg=3,ang=32,weighted=False)
  bind(o,a.armature,bone,wt)
  return o
 def cuirass(self):
  B=self.B;a=self.a
  def fit(v):
   x,h,d=v.T
   X=.01561*x
   Z=B.top+.014+.01581*(h-60.00)-.01683*(X/.114)**2
   Y=-.014-.01771*d-.00033*d*np.clip(58.-h,0,1)
   Y+=.0021*np.clip((X/.113)**2,0,1)
   return np.c_[X,Y,Z]
  for side in ('Left','Right'):
   for part,key in [('Chest_1',0),('Back_1',0),('Shoulder_1',2),('Shoulder_2',1)]:
    if side=='Right' and part in ('Chest_1','Back_1'):part=part[:-2]
    self.place(side+'_'+part,fit,shade=key)
  for side in ('Chest','Back'):self.place('Middle_'+side,fit,shade=0)
  # Remade throat flange shaped to the neck, with a recessed knitted gasket.
  rows=[];N=128
  for dz,rx,ry in [(-.042,.041,.043),(-.021,.044,.046),(-.012,.043,.047),(-.006,.043,.047),(-.002,.042,.048),(.0,.045,.051),(.001,.058,.054),(.002,.063,.057),(.004,.064,.057),(.009,.064,.057),(.011,.063,.055),(.0112,.058,.053),(.0112,.045,.043),(.011,.039,.038),(.008,.038,.038),(-.005,.038,.037)]:
   row=[]
   for t in np.arange(N)*tau/N:
    edge=step(rx,.043,.057)
    drop=.020*max(0,cos(t))**1.689+.0034+.0027*abs(sin(t))-.0049*edge+.00268*(1.-edge)
    row.append(self.H*V(((rx+.0046*edge)*sin(t),-.012-(ry+.0031*edge)*cos(t),B.top+dz-drop)))
   rows.append(row)
  surfaceloft(a,'Gorget / sprung flange',rows,[a.shadow,self.hull[3],self.hull[0],a.coat],bone='Chest',wrap=True,sections=lambda i,j:0 if i<5 else 1 if i in (5,9,11) else 3 if i>12 else 2,thick=.00185)
 def cap(self,S,si):
  a=self.a
  j=a.j0('upperarm01.'+S)/self.H
  def project(v):
   x,h,d=v.T
   f=1. if self.pale else 1.097
   X=j.x+.0091*si+(x-si*(7.935 if self.pale else 7.978))*.01597*f
   Y=j.y-(d+.808)*.01921*f
   height=j.z+.0564+(h-(57.51 if self.pale else 57.77))*.01436*f
   # A suspended shoulder cup rotates a fraction of the upper arm travel
   q=a.j0('upperarm01.'+S)
   d=a.j0('lowerarm01.'+S)-q
   w=.241
   T=Q().slerp((-Z).rotation_difference(d.normalized()),w)
   rot=np.array(T.to_matrix())
   pts=(np.c_[X,Y,height]-np.array(j))@rot.T+np.array(j)
   return pts,[linear_combo('Chest','Arm.'+S,w)]*len(pts)
  name='Left' if si>0 else 'Right'
  self.place(name+'_Shoulder_Cap' if self.pale else 'Shoulder_'+name,project,None,0,True)
 def sleeve(self,si,S,part):
  A=self.a.j0
  if part=='Bicep':
   c=(10.57*si,47.82,-.55);u=(.491*si,-.871,0.)
   start,end='upperarm01','lowerarm01'
   mn,mx=-2.279,2.316;from_,to=.478,.743
   width,depth=.01508,.01493
   bone='Arm'
  elif part=='Gauntlet':
   c=(12.1*si,44.55,-.75) if si>0 else (-12.22,44.32,-.67)
   u=(.42*si,-.883,.233)
   start,end='lowerarm01','wrist'
   mn,mx=-1.56,10.02;from_,to=.114,.938
   width,depth=(.0162,.0164) if 'ferrulefit' in sc().get('Variant','').split('+') else (.0171,.0171)
   bone='Sleeve'
  else:
   c=(5.18*si,16.,.36);u=(.018*si,-1.,0)
   start,end='lowerleg01','foot'
   mn,mx=-3.4836,13.45;from_,to=-.001,.923
   width,depth=.0172,.01547
   bone='Shin'
  q,w=[A(n+'.'+S)/self.H for n in (start,end)]
  T=(-Z).rotation_difference((w-q).normalized())
  ax=V(u).normalized()
  across=V((0.,0.,1.)).cross(ax).normalized()
  forward=ax.cross(across)
  def fit(v):
   pts=v-c
   pos=pts@np.array(ax);u=(pos-mn)/(mx-mn);t=from_+u*(to-from_)
   Xs=pts@np.array(across)
   if part=='Bicep':Xs+=.366*si
   if part=='Gauntlet':Xs-=np.maximum(pos,0.)*.0565*si
   if part=='Shin':Xs+=.184*si
   if part=='Bicep':
    t-=.068*np.clip((t-.618)/.11,0,1)*np.clip((pts@np.array(forward)-.021)/1.43,0,1)**1.38
   Ys=pts@np.array(forward)
   if part=='Gauntlet':t+=.059*np.clip((.247-t)/.137,0,1)*np.clip(Ys/1.32,0.,1.)
   return np.array(q)+np.outer(t,w-q)+np.outer(Xs*width,T@X)+np.outer(Ys*depth,T@(-Y))
  self.place(('Left' if si>0 else 'Right')+'_'+part,fit,bone+'.'+S)
 def suit(self):
  self.cuirass()
  support(self.a,self)
  for si,S in SIDES:
   self.cap(S,si)
   if self.pale:
    for part in ('Bicep','Gauntlet','Shin'):self.sleeve(si,S,part)


def command(a):
 pale=a.edition==14;H=a.H
 dress(a,'field' if pale else 'knight')
 salver(a,'General',('282329','282329','a89577','ad905f','cbb287') if pale else ('642e31','421e25','402630','794c36','323d54'),('linen','linen','linen','silk','linen'))
 a.strap=surface('Campaign • russet' if pale else 'Campaign • cordovan','#4c2b1d' if pale else '#321e1c',.456,.033,'brown_leather',.268,.39,.00039,variation=.241)
 a.shadow=fabric('1b181a')
 a.edge=fabric('ac916e' if pale else '263143')
 a.bodice=B=Bodice(a)
 B.sash()
 for si,S in SIDES:
  sleever(a,S,si)
  trousers(a,S,si)
  # Two halves folded together under the armour, then clamped by the belt.
  for way in (1,-1):
   rows=[];weights=[]
   for v in np.linspace(0.,1.,36):
    z=lerp(B.mid-.019,B.top-.075,v)
    row=[]
    for j in range(24):
     t=j/23
     ang=lerp(.006+.254*v,1.512+.041*v,t)+.056*sin(3.82*v+2.*si)*t
     ang=si*ang if way==1 else pi-si*ang
     folds=(.0065+.00572*cos(14.*v+(1.-t)*6.51+.831*si)*step(v,.39,.11)+
             .0023*sin(38.311*v+3.*t+2.5*sin(4*v+si))*step(v,.64,.083)+
             .00189*sin(47.641*t+sin(6.*v+2.61*si))*step(t,.634,.224)+.00357*sin(17.43*t+v*3.26)+.00146*cos(32*t+.31*v)+.0021*sin(22.*v+6*t)*(1-t))
     folds=max(.00491,folds+.0016*step(v,.421,.021))
     pt=B.point(ang,z,folds)
     row.append(pt);weights.append(B.weight(z))
    rows.append(row)
   surfaceloft(a,'Surcoat • returned seam '+S,rows,[a.mantle,a.edge],weights=weights,thick=.0035,rev=si*way<0,sections=lambda i,j:int(j in (1,21)))
 panels(a,B)
 K=Kit(a)
 K.suit()
 from atelier.fittings import boots,hanger
 for si,S in SIDES:boots(a,S,si,K.hull[2] if pale else None)
 hanger(a,B)
 reinforcements(a,B,K)
 if not pale:stud(a,K)
 if 'gird' in sc().get('Variant','').split('+'):gird(a,B)


def brace(a,S,s):
 # A ridged mechanical gauntlet on the right, stitched vegetable-tanned calf on the left.
 A=a.j0;H=a.H;metal=s<0
 e=A('lowerarm01.'+S);w=A('wrist.'+S)
 z=(w-e).normalized()
 y=z.cross(V((0.,-1.,0.))).normalized()
 x=y.cross(z).normalized()
 facing=M((x,y,z)).transposed().to_quaternion()
 cup=a.group('Right • ridged vambrace' if metal else 'Left • stitched vambrace',.00092)
 leather=surface('Calf • waxed','#5c332b',.423,.04,'brown_leather',.216,.463,.000479)
 russet=surface('Calf • stitching','#925844',.47,repeat=.341,bump=.00019)
 carbon=patina(False,1)
 brass=surface('Bronze • smoked','#977053',.361,.583,repeat=.079,bump=.000051)
 fit_sleeve='ferrulefit' in sc().get('Variant','').split('+')
 with cup.xf(e,facing,(H*.889,H*.866,H) if fit_sleeve else H):
  Z=(w-e).length/H
  def radius(t):return .0288+.0136*(1-step(t,.361,.936))-.0031*step(t,.911,.967)
  profile=[(.291,.0031),(.302,.0041),(.327,0),(.388,0),(.492,0),(.587,0),(.752,.0009),(.891,.0011),(.923,.0031),(.951,.0016),(.974,.0015)]
  cup.lathe((0,0,0),[(radius(t)+f,t*Z) for t,f in profile],([a.strap]+[carbon]*6+[a.strap]*3) if metal else ([a.strap]+[leather]*7+[a.strap]*2),54)
  if metal:
   for i,t in enumerate((.367,.537,.731,.864)):
    cup.lathe((0,0,0),[(radius(t+v)+h,(t+v)*Z) for v,h in ((-.033,.0003),(-.03,.0021),(-.021,.0043),(.023,.0043),(.029,.0021),(.032,.0007))],[a.black,a.black,a.strap,a.black,a.black],64)
    with cup.xf((radius(t)+.004,0,t*Z)):
     cup.rounded((0.,0.,0.),(.0039,.018,.011),.00173,a.black,'YZ')
     cup.block((.00211,0,0),(.00051,.011,.00276),brass)
   with cup.xf((0,.0412,.611*Z),r=(.151,0,0)):
    cup.rounded((0,0,0),(.032,.009,.071),.00643,carbon,'XZ')
    cup.rounded((0,.0046,0),(.026,.00174,.057),.00451,a.black,'XZ')
    for j in range(6):cup.rounded((0.,.0057,(j-2.5)*.0083),(.021,.00134,.0045),.001,brass if j==5 else carbon,'XZ')
  else:
   for t in [.32,.887,.91]:cup.hoop((0,0,Z*t),radius(t)+.0019,.00139,a.strap,56,7)
   for line in (-.163,.202):
    for i in range(30):
     path=[]
     for f in [0.,.37,.56]:
      t=lerp(.336,.918,(i+f)/30)
      r=radius(t)+.00138+.00071*sin(5.611*f)
      ang=line+.157*t
      path.append((r*cos(ang),r*sin(ang),t*Z))
     cup.rope(path,.000463,russet,5)
 applied(a,cup,'Sleeve.'+S)


def support(a,K):
 H=a.H;B=a.bodice;pale=a.edition==14
 hide=surface('Strapping • under harness','#3c312c' if pale else '#2e292e',.574,.082,'brown_leather',.188,.26,.00037,variation=.27)
 brass=surface('Brass • returned clasp','#ae9063',.379,.768,'grey_plaster_02',.16,.263,.000089,variation=.232)
 for s,S in SIDES:
  g=a.group('Shoulder • under harness '+S,.00041)
  q=a.j0('upperarm01.'+S)
  with g.xf(q,0,H):
   g.oval((s*.005,-.0034,-.0048),(.0412,.0497,.049),hide,54,31)
   # upper edges of the articulated bands and their common hinge
   for i in range(4):
    h=-.006-.0049*i
    r=.042-.001*i
    path=[(.009*s+s*r*cos(t),-.0017+.0499*sin(t),h+.00218*cos(t*2)) for t in np.linspace(-1.81,1.85,43)]
    g.rope(path,.0023,hide if i!=1 else a.black,7)
   with g.xf((s*.0018,-.0015,.044),r=(pi/2.,.184*s,0.)):
    g.rounded((0.,0.,0.),(.027,.013,.017),.005,hide)
    g.cyl((0,0,0),.00611,.023,a.black,24)
    for end in [-1,1]:g.cyl((0,0,end*.0127),.00383,.0032,brass,24)
  applied(a,g,'Chest')
 # A recessed band under the cuirass. It turns the gaps between plates into
 # dark, leather-lined channels and distributes the load against the chest.
 rows=[]
 for z,R,D in [(.733,.109,.099),(.736,.11,.099),(.756,.117,.096),(.801,.131,.082),(.826,.125,.067),(.843,.107,.058),(.855,.072,.048),(.861,.051,.042),(.862,.044,.041)]:
  row=[]
  for k in range(128):
   t=tau*k/128
   rx=R-.0088*step(z,.738,.81)
   ht=z+B.d-.0121*step(z,.821,.859)+.018*abs(sin(t))**4*step(z,.821,.738)
   row.append(H*V((rx*sin(t),-.014-(D-.0075*step(-cos(t),-.61,.94))*cos(t),ht)))
  rows.append(row)
 surfaceloft(a,'Doublet • below the cuirass',rows,[hide,a.strap],bone='Chest',wrap=True,thick=.0031,sections=lambda i,j:int(i==1))


def reinforcements(a,B,K):
 H=a.H;pale=a.edition==14
 hinge=surface('Hinge • blackened steel','#363234',.341,.759,repeat=.072,bump=.000034)
 brass=surface('Hinge • bronze','#a4885f',.319,.712,repeat=.102,bump=.000047)
 slate=surface('Hinge • slate','#716456',.482,.336,repeat=.083,bump=.000023)
 dark=surface('Collar • hide','#412922',.48,.046,'brown_leather',.18,.496,.000335)
 g=a.group('Belt • link and cords',.000356)
 z=B.mid-.006;D=.096*B.b
 # A narrow metal link stands above the broad stitched belt.
 with g.xf((0,(-.013-D)*H,z*H),0,H):
  g.rounded((0,-.0089,.001),(.055,.004,.028),.0062,dark,'XZ')
  for sign in (-1,1):
   with g.xf((sign*.012,-.012,.0),r=(0.,0.,sign*.103)):
    g.extrude([(sign*x,z0) for x,z0 in [(-.012,.0),(-.004,-.006),(.008,-.00635),(.0183,-.002),(.019,.0),(.017,.004),(.006,.0065),(-.006,.0055)]],-.0013,.0032,slate,'XZ')
    g.rounded((.0063*sign,-.0017,.0003),(.016,.0015,.0046),.001,a.silver,'XZ')
    g.rod((.0127*sign,-.0033,0.),(.0127*sign,-.001,0.),.00267,brass,17)
  with g.xf((.0,-.0034,0.0),(pi/2,0,0)):
   g.cyl((0,.0,.011),.00642,.0028,hinge,32)
   g.cyl((0,.0,.0126),.00573,.0014,a.silver,32)
   g.cyl((0,.0,.01356),.00411,.00055,slate,32)
   g.cyl((0,.0,.01397),.00167,.00063,brass,18)
 R=.115*B.b
 for side in (-1,1):
  for seam in (-.015,.0135,-.008,.008):
   path=[]
   for t in np.linspace(.196,2.85,97):
    ang=side*t;h=B.mid+.004*sin(ang-.3)-.003*cos(2*ang)
    path.append(H*V(((R+.001)*sin(ang),-.013-(D+.001)*cos(ang),h+seam)))
   g.rope(path,(.00069 if abs(seam)>.009 else .00164)*H,slate if abs(seam)>.009 else dark,6)
  t=side*.536
  with g.xf(H*V((R*sin(t),-.013-D*cos(t),B.mid-.003)),t,H):
   for d in (-.006,.001,.008):
    g.cyl((d,-.004,.0),.00333,.025,slate,16)
    g.cyl((d,-.004,.012),.00348,.0036,brass if pale else a.gold,16)
    g.cyl((d,-.004,-.011),.0035,.00243,a.silver,16)
   for dz in [-.005,.005]:g.rounded((.001,-.0076,dz),(.022,.003,.004),.00196,dark,'XZ')
 applied(a,g,'Base')
 # Mild wear around the socket and the hinge. Spacer pads between elbow and shell.
 for s,S in SIDES:
  if pale:infantry(a,S,s,K)
  q=a.j0('upperarm01.'+S);e=a.j0('lowerarm01.'+S);w=a.j0('wrist.'+S)
  g=a.group('Elbow • gaskets '+S,.000351)
  u=(e-q).normalized()
  v=(w-e).normalized()
  tangent=u if pale else v
  x=V((0,-1,0));y=tangent.cross(x).normalized();x=y.cross(tangent)
  T=M((x,y,tangent)).transposed().to_quaternion()
  if pale:
   with g.xf(e,T,H):
    for j in range(6):
     h=-.034+j*.006
     r=.0274+.00283*cos(j*.62)
     g.lathe((0,0,h),[(r-.004,-.0033),(r,-.0014),(r+.00193,.0),(r,.0014),(r-.004,.0031)],[a.coat,hinge,dark,a.coat],43)
    with g.xf((-.0042,-s*.0241,-.00451),(pi/2.*s,0,0)):
     g.cyl((0,0,0),.018,.008,hinge,32)
     g.cyl((0,0,.004),.015,.007,K.hull[2],32)
     g.cyl((0,0,.0071),.005,.001,slate,21)
   applied(a,g,'Arm.'+S)
  g=a.group('Tassets • binding '+S,.000315)
  with g.xf(H*V((.0771*s,-.082,B.top-.091)),r=(1.084,-s*.148,s*.161),s=H):
   g.cyl((0,0,0),.00368,.00283,hinge,19)
   g.cyl((0,0,.0017),.00257,.00181,slate,19)
  applied(a,g,'Chest')


def infantry(a,S,s,K):
 H=a.H;A=a.j0
 hide=a.shadow;old=K.hull[3]
 patina0=K.hull[0];pale=K.hull[2]
 dark=surface('Enamel • umber','#514944',.432,.49,repeat=.16,bump=.000091)
 hinge=surface('Pin • oiled','#625240',.478,.661,repeat=.143,bump=.000059)
 e=A('lowerarm01.'+S);w=A('wrist.'+S)
 q=A('lowerleg01.'+S);d=A('foot.'+S)-q
 g=a.group('Greaves • articulated knee '+S,.00045)
 T=Z.rotation_difference(-d.normalized())
 with g.xf(q,T,H):
  # Chamfered floating guard over a ribbed padded liner.
  lo=[]
  for h,rx,ry,angle in ((-.067,.024,.043,.899),(-.061,.032,.05,1.169),(-.038,.042,.055,1.377),(-.027,.045,.055,1.542),(-.012,.047,.057,1.621),(.016,.046,.056,1.559),(.028,.041,.055,1.412),(.033,.034,.051,1.214),(.034,.033,.049,1.158)):
   lo.append([((rx+.0048)*sin(t),-.0075-(ry+.0037)*cos(t)-.0023*(1-abs(sin(t)))**4,h+.022*step(h,-.031,-.071)*(1.-cos(t))+.006*sin(t)**2) for t in np.linspace(-angle,angle,25)])
  g.rows(lo,[old,patina0,patina0,patina0,pale,patina0,patina0,old],wrap=False,sm=True)
  g.rope(lo[-1],.00221,old,8)
  g.rope(lo[3],.00099,old,8)
  for side in (-1,1):
   g.rope([row[0 if side<0 else -1] for row in lo],.00215,old,9)
   with g.xf((side*.044,-.0085,.0),(0,side*pi/2,0)):
    g.cyl((0,0,0),.017,.009,old,28)
    g.cyl((0,0,.005),.013,.0022,dark,28)
    g.cyl((0,0,.0068),.0068,.0027,patina0,26)
    g.cyl((0,0,.0081),.0026,.00091,hinge,16)
  for i,h in enumerate((-.018,.004)):
   g.lathe((0,0,h),[(.026,-.008),(.041,-.007),(.045,-.006),(.045,.006),(.041,.007),(.026,.008)],[hide,hide,dark,hide,hide],40)
  for side in (-1,1):
   with g.xf((side*.0344,.0162,-.124),(0,side*pi*.5,0.)):
    g.rounded((0,0,0),(.104,.013,.008),.0048,old,'XY')
    for j in (-.048,0,.048):
     g.cyl((j,0.,.0051),.0039,.0029,dark,19)
     g.cyl((j,0.,.0065),.0024,.0011,hinge,17)
 applied(a,g,'Shin.'+S)
 g=a.group('Forearm • field comms '+S,.000432)
 F=Z.rotation_difference((e-w).normalized())
 with g.xf(e,F,H):
  # Service panel, keyed transceiver and grille on opposite arms
  with g.xf((.0308*s,-.015,-.071),r=(0.,.162*s,s*1.124)):
   # outward surface is negative Y
   g.rounded((0,.0,0),(.036,.013,.077),.0078,old,'XZ')
   g.rounded((0,-.0063,0),(.032,.006,.074),.0053,patina0,'XZ')
   for z in (-.029,.029):
    for x in (-.011,.011):
     g.rod((x,-.009,z),(x,-.010,z),.0014,hinge,13)
   if s>0:
    g.rounded((0,-.009,.008),(.023,.003,.032),.00215,dark,'XZ')
    for i in range(4):
     g.rounded((0,-.0101,-.002+i*.0062),(.018,.0024,.0034),.00072,pale,'XZ')
    for i in range(3):
     x=.008*(i-1)
     g.rod((x,-.009,-.02),(x,-.0124,-.02),.00333,dark,16)
     g.rod((x,-.0124,-.02),(x,-.013,-.02),.00237,hinge if i else a.gem,16)
   else:
    for i in range(6):
     g.rounded((0,-.0098,-.017+i*.0064),(.014,.00143,.0031),.00095,old,'XZ')
 applied(a,g,'Sleeve.'+S)


def stud(a,K):
 # Finger catch on the lower rim of the armour; brass lip on a steel spring
 H=a.H
 g=a.group('Toggle',.000591)
 with g.xf((-.059,-.2342,1.419),(.278,-.051,-.025)):
  g.rounded((0,0,0),(.053,.007,.033),.0098,K.hull[1],'XZ')
  g.rounded((0,-.0044,0),(.048,.004,.024),.0058,a.black,'XZ')
  g.rounded((0,-.007,0),(.041,.004,.022),.0031,K.hull[2],'XZ')
  for j in (-1,1):
   g.rod((j*.021,-.004,.0),(j*.021,-.0089,.0),.00241,a.silver,21)
   g.rod((j*.016,-.003,-.013),(j*.016,-.003,.013),.0038,K.hull[3],21)
  g.rounded((0,-.0104,-.002),(.027,.0076,.0124),.00321,K.hull[1],'XZ')
  g.rounded((0,-.0144,-.0017),(.0223,.0018,.0071),.00163,a.gold,'XZ')
  for j in range(4):
   g.block((-.0057+j*.0038,-.0155,-.0017),(.0019,.001,.008),K.hull[2])
 applied(a,g,'Chest')

def gird(a,B):
 # Take the extra material out of the side folds and tie the broad belt
 # at the natural waist. Ease to the plastron and the thigh. Recut the
 # keeper and pouch at the new belt radius without crushing the grip.
 from atelier.ease import sf
 H=a.H
 for ob in sc().objects:
  if ob.type!='MESH' or not ob.name.startswith(a.name+' • '):continue
  name=ob.name.split(' • ',1)[1]
  if not name.startswith(('Wound sash','Waist leather','Fastenings','Belt','Surcoat','Undertunic','Doublet','Eight gore','Split tabard','Tassets','Weapon','Suspension')):continue
  m=ob.data
  v=np.empty((len(m.vertices),3),'f');m.vertices.foreach_get('co',v.ravel())
  x,y,z=v.T
  base=B.mid
  ease=sf(z/H,base-.248,base-.052)*sf(z/H,base+.139,base+.027)
  r=.113 if a.edition==15 else .096
  dt=r*x*ease
  if name.startswith(('Weapon','Suspension')):
   dt=r*.115*B.b*H*sin(.585 if 'ferrulefit' in sc().get('Variant','').split('+') else .701)
  x-=dt
  m.vertices.foreach_set('co',v.ravel())
  if 'cut' in m.attributes and m.attributes['cut'].data_type=='FLOAT_VECTOR':
   m.attributes['cut'].data.foreach_set('vector',v.ravel())
  m.update()
  for piece in getattr(a,'patterns',[]):
   if getattr(piece,'o',None)==ob:piece.v=v.astype(float)
   if name.startswith('Weapon') and hasattr(piece,'p'):piece.p.x-=dt
