"""The Nautolan. Mineral green marbling with a blue-green mottled pattern.
A mobile eye, dark prismatic pigment, eyelid with its own wrap corrective.
All coordinates of the cast are metres. The head is drawn in millimetres."""
from atelier.cutter import *
from atelier.ease import sf
from atelier.bracken import crease
from math import exp
def moss():
 name='Nautolan • speckled olive'
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,'867c3b')
 at=g.node('Attribute',attribute_name='Wet skin').outputs['Vector']
 shape=g.node('Attribute',attribute_name='Folds').outputs['Vector']
 u,v,w=g.xyz(shape)
 p=g.vec('MULTIPLY',at,(1.,.918,.816))
 oxide=g.noise(p,35.,5,.713,.26)
 q=g.noise(p,119.,4,.623,.577)
 glint=g.noise(p,327,4,.646,.177)
 grain=g.noise(p,1084,3,.562)
 patch=g.map(oxide,.237,.704,.0,1.)
 shade=g.mix('3b5128','9c8b44',patch)
 shade=g.mix(shade,'546041',g.map(q,.551,.822,.0,.611))
 t=g.map(g.add(g.mul(oxide,.619),g.mul(q,.381)),.329,.233,0.,1.)
 spots=g.map(q,.318,.267,.0,.67)
 vol=g.mix(shade,'354842',g.mul(g.add(t,spots),g.map(glint,.268,.593,.174,1.)))
 vol=g.mix(vol,'b69b46',g.map(q,.666,.79,.0,.46))
 vol=g.mix(vol,'bc984e',g.map(glint,.623,.781,.0,.37))
 h=g.map(g.add(g.mul(u,.734),g.mul(v,.266)),-.317,.213,.0,1.)
 vol=g.mix('402a21',vol,g.madd(h,.662,.339))
 vol=g.mix(vol,'693b2e',g.mul(w,.671))
 speck=g.val('MINIMUM',1.,g.mul(g.map(q,.444,.326,0.,1.),g.map(glint,.277,.446,1.,0.),g.map(oxide,.573,.217,.323,1.621)))
 vol=g.mix(vol,'233b41',g.mul(speck,.783))
 if 'lagoon' in sc().get('Variant','').split('+'):
  # Chromatophore groups have a broken rim. A more continuous dark
  # tone gathers on the terminal third of each sensory strand.
  z=g.noise(g.vec('MULTIPLY',at,(1.33,.731,.68)),48.,3.7,.63,.415)
  pore=g.noise(at,251.,4.1,.712,.323)
  field=g.add(g.mul(z,.79),g.mul(glint,.109),g.mul(q,.101))
  band=g.map(field,.347,.243,0.,.82)
  fleck=g.map(field,.39,.317,.0,.53)
  edge=g.mul(fleck,g.map(field,.302,.331,.0,1.))
  spatter=g.mul(g.map(pore,.35,.182,.0,.687),g.map(z,.568,.247,.0,.923))
  vol=g.tint(vol,(.729,.92,.763))
  vol=g.mix(vol,'a89658',g.mul(edge,.88))
  vol=g.mix(vol,'293c3c',g.val('MINIMUM',g.add(band,spatter),.979))
  tip=g.node('Attribute',attribute_name='Waterline').outputs['Fac']
  vol=g.mix(vol,g.tint('223433',g.madd(pore,.81,.392)),g.mul(tip,.874))
  vol=g.mix(vol,g.tint('cbba74',g.madd(oxide,.957,.432)),g.map(glint,.691,.821,.0,.476))
 d=g.node('TexVoronoi',feature='DISTANCE_TO_EDGE')
 if 'silt' in sc().get('Variant','').split('+'):
  granule=g.node('TexNoise');g.set(granule,'Scale',162.);g.set(granule,'Detail',3.);g.set(granule,'Vector',at)
  uv=g.vec('ADD',at,g.vec('MULTIPLY',granule.outputs['Color'],(.00257,.00287,.00226)))
  g.set(d,'Vector',uv);g.set(d,'Scale',349.)
  shade=g.map(z,.224,.639,.1,.87)
  vol=g.mix(vol,g.tint('223233',g.madd(q,.436,.498)),g.mul(g.map(z,.362,.212,0.,.59),g.map(grain,.372,.649,.159,.882)))
  vol=g.tint(vol,(.835,.928,.97))
 else:g.set(d,'Vector',at);g.set(d,'Scale',253.)
 pores=g.map(d.outputs['Distance'],.017,.127,.0,1.)
 vol=g.tint(vol,g.mul(g.madd(pores,.112,.839),g.madd(grain,.231,.863),g.madd(q,.418,.742)))
 norm=g.bump(grain,.000136,.237)
 if 'silt' in sc().get('Variant','').split('+'):
  pores=g.add(1.,g.mul(g.madd(pores,1.,-1.),shade))
  norm=g.bump(pores,.000219,.392,norm)
 else:norm=g.bump(pores,.000317,.46,norm)
 norm=g.bump(glint,.00036,.58,norm)
 norm=g.bump(q,.00081,.516,norm)
 norm=g.bump(oxide,.00106,.35,norm)
 rough=g.add(g.madd(glint,.24,.314),g.mul(w,-.119))
 if 'wax' in sc().get('Variant','').split('+'):
  from atelier.webbed import fringe
  vol,norm,rough=fringe(g,vol,norm,rough,grain)
 g.result(g.bsdf(vol,rough,0.,norm,Coat_Weight=.125,Coat_Roughness=.199,Subsurface_Weight=.17,Subsurface_Scale=.00264,Subsurface_Radius=(1.,.689,.443),Specular_IOR_Level=.344,Sheen_Weight=.021))
 return m
def pattern(o,v,relief=None):
 attr(o,'Wet skin','FLOAT_VECTOR','POINT',v)
 if relief is not None:attr(o,'Folds','FLOAT_VECTOR','POINT',relief)
def centre(a):
 for s,S in SIDES:
  c=V((s*.0434,-.1253,a.j0('eye.L').z-.01307))
  a.j['eye.'+S+'____head']=c
  a.j['eye.'+S+'____tail']=c+V((s*.003,-.0391,0.))
def origin(a):return V((.0,.0,a.j0('eye.L').z))
def body(a):
 tier='hero' if a.lod==0 and 'shoal' not in sc().get('Variant','') else 'player' if a.lod<2 else 'long'
 with np.load(AS/'cast'/('Fenn_'+tier+'.npz')) as d:
  v=d['v'];fs=d['f'];u,t=d['cv'].T
 x,y,z=v.T
 # Recess the two wet globes. The superciliary fold overhangs the margin.
 dis=np.hypot(abs(x)-43.4,z)
 orbit=sf(dis,56.,31.)*sf(y,-66.,-106.)
 y+=7.5*orbit
 browmass=np.exp(-((z-.362*(abs(x)-46.)-29.7)/13.)**2)*sf(y,-83.,-132.)*sf(dis,70.,31.)
 y-=10.731*browmass
 z-=3.41*browmass
 # Increase the width of the oral commissures and lower their outer ends.
 smile=sf(y,-112.,-144.)*np.exp(-((z+64.)/17.2)**2)*sf(abs(x),51.,24.)
 z-=5.3*smile*sf(abs(x),.0,30.)
 x+=x*.197*smile
 y-=(3.38*np.exp(-((z+42.)/11.)**2)*sf(y,-119.,-148.)*sf(abs(x),41.,24.))
 c=abs(x)
 pos=v*.001+np.array(origin(a))
 ob=a.mesh('Nautolan • dome and throat',pos,fs.tolist(),a.rind,'Head',subd=1 if tier=='player' else 0)
 for m in ob.modifiers:
  if m.type=='SUBSURF':m.use_limit_surface=False;m.quality=1
 a.skin_surface=ob
 lipline=z+65.36+.00122*x*x+.91*np.exp(-((c-9.)/5.442)**2)
 front=sf(y,-117.,-149.)
 lips=np.exp(-((lipline/9.81)**4))*sf(c,32.,21.)*front
 brow=np.exp(-((np.hypot(c-43.4,z)-26.6)/10.)**2)*sf(y,-78.,-128.)
 nose=sf(c,28.,14.)*np.exp(-((z+39.)/13.)**2)*front
 blood=.986*lips+.483*brow+.291*nose+.221*sf(y,-79.,-131.)*np.exp(-((z+37.)/19.)**2)
 amt=1. if tier=='hero' else .49 if tier=='player' else .206
 pattern(ob,v*.001,np.c_[u*amt*2.64,t*amt*.439,blood])
 # The middle of the mouth parting follows the mandible, the corners
 # can extend obliquely without dragging the entire cheek.
 if a.lod<2:
  b=sf(y,-75.,-125.)*np.exp(-((z-35.)/22.)**2)*np.exp(-((c-38.)/34.)**2)
  crease(a,ob,pos,np.c_[np.sign(x)*(-.0021*b),.0016*b,.0066*b],'brow')
  curl=sf(y,-55.,-142.)*np.exp(-((lipline+2.)/33.)**2)*np.exp(-((c-34.)/18.)**2)
  crease(a,ob,pos,np.c_[np.sign(x)*.0079*curl,-.00358*curl,.0126*curl],'smile')
  jaw=sf(z,-52.,-93.)*sf(y,-47.,-132.)
  lower=sf(lipline,2.1,-1.7)*sf(c,36.,15.)*np.exp(-(lipline/15.)**2)*front
  gape=jaw*.622+lower*.425
  crease(a,ob,pos,np.c_[x*.000047*gape,-.00149*gape,-.012*gape],'part')
 # A dark inner mouth allows for a slight parting of the lips.
 g=a.group('Nautolan • oral chamber')
 with g.xf(origin(a),0,.001):g.oval((0,-147.,-67.),(31.,9.9,13.),a.breath,44,23)
 applied(a,g,'Head')
 # The mobile junction extends below the neckline. Set two tendon groups down to the collar.
 W=[];rows=[]
 for z0,x0,y0,cy in [(-246.,81.,78.,-9.),(-195.,78.,74.,-9.),(-171.,63.,60.,-19.),(-139.,52.,53.,-31.),(-111.,47.,52.,-43.),(-91.,48.,56.,-44.),(-69.,54.,63.,-41.),(-44.,59.,67.,-39.),(-11.,66.,68.,-35.)]:
  row=[]
  for t in np.linspace(0.,tau,72,endpoint=False):
   u=t-pi if t>pi else t
   m=min(t,tau-t)
   fold=5.4*exp(-((m-.913-(z0+92.)*.0031)/.21)**2)+1.33*sin(8.317*t+.0261*z0)+.613*sin(11*t+.021*z0)
   r=V(((x0+fold)*sin(t),cy-(y0+fold)*cos(t),z0))
   row.append(origin(a)+r*.001)
   W.append(linear_combo('Chest','Head',step(z0,-181.,-71.)))
  rows.append(row)
 o=surfaceloft(a,'Nautolan • tendons',rows,a.rind,weights=W,wrap=True)
 pattern(o,np.asarray(rows).reshape(-1,3)-np.asarray(origin(a)))
def pupil():
 n='Nautolan • jet'
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,'151318')
 xyz=g.node('Attribute',attribute_name='Orbit').outputs['Vector']
 u,v,w=g.xyz(xyz)
 r=g.val('SQRT',g.add(g.mul(u,u),g.mul(w,w)))
 uv=g.vec('NORMALIZE',g.combine(u,.0,w))
 ray=g.noise(g.vec('ADD',uv,g.combine(.0,g.mul(r,2.37),.0)),29.,4.5,.667,.414)
 rings=g.noise(g.combine(g.mul(r,1.57),0.,0.),32.,3,.561)
 pigment=g.mix('0a0c10','322119',g.mul(g.map(ray,.24,.73,.1,.9),g.madd(rings,.694,.394)))
 limbus=g.mul(g.map(r,.531,.568,.0,1.),g.map(r,.683,.764,1.,.0))
 hue=g.mix((.0012,.00144,.002),pigment,limbus)
 hue=g.mix(hue,'150f16',g.map(r,.718,.91,0.,.577))
 g.result(g.bsdf(hue,.266,.012,Coat_Weight=.384,Coat_Roughness=.074,Coat_IOR=1.387,Specular_IOR_Level=.151,IOR=1.367))
 return m
def mirror(a,s,S):
 e=a.j0('eye.'+S)
 md=pupil()
 g=a.group('Nautolan • eye '+S)
 R=.0299
 g.oval(e,(R,R,R),md,80 if not a.lod else 52,52 if not a.lod else 33)
 o=applied(a,g,'Gaze.'+S)
 p=(np.array(g.v)-np.array(e))/R
 ang=.163*s
 p=p@np.array([[cos(ang),sin(ang),0],[sin(ang),-cos(ang),0],[0,0,1.]])
 attr(o,'Orbit','FLOAT_VECTOR','POINT',p)
def palpebra(a,s,S):
 # Contour through the lacrimal angle, crest of the upper plate, lateral
 # canthus and back along the lower lash line. The corrective at half
 # closure keeps the pigmented rim on the sphere during a blink.
 c=a.j0('eye.'+S)
 t=.311
 X=np.array([cos(t)*s,sin(t),0.])
 Z=np.array([0.,0.,1.])
 Y=np.array([sin(t)*s,-cos(t),0.])
 n=(117,77,47)[min(a.lod,2)]
 h=np.linspace(0.,tau,n,endpoint=False)
 C=np.cos(h);L=np.sin(h)
 profile=[(-.026,28.91),(-.011,29.84),(0.,30.91),(.018,31.56),(.041,31.91),(.074,32.68),(.122,33.11),(.165,33.27),(.181,32.47),(.217,32.61),(.229,33.46),(.246,34.11),(.287,34.03),(.347,32.82),(.406,33.03),(.446,33.51),(.501,33.97),(.572,34.31),(.688,34.76),(.774,35.81),(.936,36.61),(1.077,36.14),(1.21,34.67),(1.458,33.76),(1.782,32.68)]
 def surface(blink):
  rows=[];color=[]
  for h0,r0 in profile:
   h1=max(0.,h0)
   q=blink*(1.-step(h1,.03,.66))
   width=.847-.046*C-.016*L
   height=.586-.073*L-.066*C-.236*C*C
   dx=C*np.sin(width+h0)
   dz=L*np.sin(height+h0)
   # Match longitudinal points on both lids at closure.
   dz=dz*(1.-q)-(.097*L*L+.045*L*step(blink,.884,1.))*q
   dx=dx*(1.-q)+C*np.sin(.847-.046*C+h0)*q
   z=.532
   u=dx*cos(z)-dz*sin(z)
   v=dx*sin(z)+dz*cos(z)
   w=np.sqrt(np.maximum(0.,1.-(u*u+v*v)))
   flip=(h0+height*L*L+width*C*C)>pi*.5
   w=np.where(flip,-w,w)
   d=(u[:,None]*X+w[:,None]*Y+v[:,None]*Z)
   d/=np.maximum(.0001,np.linalg.norm(d,axis=-1,keepdims=True))
   r=r0+.388*step(h1,.082,.31)*np.cos(4*h+1.741*h0)+4.38*exp(-((h0-.564)/.158)**2)*L**2+2.3*exp(-((h0-.474)/.132)**2)*C*C
   rows.append(d*r[:,None])
   col=1.061-.914*step(h1,.046,.169)
   relief=(r-r0)*.062-.48*exp(-((h0-.193)/.02)**2)
   color.extend(np.c_[relief,np.full(n,.11),col+L*.056])
  return np.asarray(rows)*.001+np.array(c),np.asarray(color)
 full,shade=surface(0.)
 o=surfaceloft(a,'Nautolan • copper lids '+S,list(full),[a.rind,a.tear],bone='Head',wrap=True,thick=0.,rev=s>0,sections=lambda i,j:int(i in (0,1,2)))
 base=full.reshape(-1,3)
 pattern(o,base-np.array(origin(a)),shade)
 if a.lod<2:
  shut=surface(1.)[0].reshape(-1,3)
  move=surface(.5)[0].reshape(-1,3)
  crease(a,o,base,shut-base,'blink')
  crease(a,o,base,move-.5*(shut+base),'blink_wrap')
def face(a):
 a.rind=moss()
 a.breath=mat('Wet recess','280e11',.386,.031)
 a.tear=mat('Nautolan • lid margin','391c17',.177,.046,Coat_Weight=.43,Coat_Roughness=.113)
 body(a)
 from cast.features import hands
 hands(a,a.rind)
 if 'wax' in sc().get('Variant','').split('+'):
  from atelier.webbed import pads
  pads(a)
 for o in a.co.objects:
  if 'Hand  /  ' in o.name:
   p=np.empty((len(o.data.vertices),3),'f')
   o.data.vertices.foreach_get('co',p.ravel());pattern(o,p)
 for si,S in SIDES:
  mirror(a,si,S)
  palpebra(a,si,S)
 if 'kelp' in sc().get('Variant','').split('+'):
  from atelier.kelp import crown
  crown(a)
