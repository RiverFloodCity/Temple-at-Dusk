"""Faces, staged expressions and groom fitting."""
from cast.rig import *
from lib.finish import *
from cast.data import MH
from lib.ornament import *
def skin(actor):
 p=actor.part
 n='Skin • '+p.name+' · living scatter'
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,'#b87762',.49)
 f=next((MH/'skins'/p.derm).glob('*.png'))
 tex=g.tex(f)
 portrait='portrait' in sc().get('Variant','').split('+') and actor.lod<2
 geom=g.node('Attribute',attribute_name='epidermis').outputs['Vector'] if portrait else g.node('TexCoord').outputs['Object']
 cap=g.noise(geom,190,3,.62)
 diff=g.tint(tex.outputs[0],g.madd(cap,.21,.913))
 if 'african' in p.derm:diff=g.tint(diff,(1.25,1.14,1.04))
 elif 'asian' in p.derm:diff=g.tint(diff,(1.13,1.06,1.02))
 else:diff=g.tint(diff,(1.04,1.,.99))
 if actor.edition==26:diff=g.tint(diff,(.794,.702,.611))
 if actor.edition in (17,19,21) or (actor.edition==18 and actor.suit=='rest'):
  density={17:(.928,.989,1.107),18:(.829,.76,.729),19:(.477,.352,.288),21:(.579,.47,.413)}[actor.edition]
  if 'underglaze' in sc().get('Variant','').split('+'):density=tuple(c*.764 for c in density)
  diff=g.tint(diff,density)
  soft=g.noise(geom,357.,3.8,.63,.412)
  diff=g.tint(diff,g.map(soft,.16,.78,.779,1.147))
  diff=g.mix(diff,'#6c3728' if actor.edition in (17,19) else '#955239',g.map(soft,.691,.794,.0,.47))
 if actor.edition==25:diff=g.tint(diff,(.871,.817,.753))
 if actor.child:diff=g.mix(diff,'#c58262',.091)
 if p.name in ('Kei','Sora','Rani','Milo'):
  diff=g.tint(diff,(.861,.774,.738))
  fmask=g.noise(geom,447,3,.664,.46)
  diff=g.mix(diff,'#945439',g.map(fmask,.689,.795,0,.296))
 if actor.edition in (2,14,3,15):
  diff=g.tint(diff,(.831,.742,.663) if actor.edition in (2,14) else (.841,.785,.736))
  if 'fig' in sc().get('Variant','').split('+'):diff=g.tint(diff,(.797,.727,.683))
 elif p.name=='Oren' and actor.suit=='field':
  diff=g.tint(diff,(.677,.574,.503))
 if p.name=='Suvi' and actor.edition!=9 and actor.style.get('ceremonial'):
  diff=g.tint(diff,(.69,.64,.588))
 if p.name=='Oren' and not actor.edition and actor.suit=='rest':
  diff=g.tint(diff,(.736,.623,.551) if 'studious' in sc().get('Variant','').split('+') else (.856,.748,.697))
 if p.name=='Vela':
  diff=g.tint(diff,(.786,.656,.559))
  diff=g.mix(diff,'#954627',g.map(g.noise(geom,338,3,.636,.28),.668,.802,0,.366))
 if p.name in ('Thenn','Ilu'):
  from cast.fans import pigment
  diff=pigment(actor,g,tex,diff)
 elif p.crest:
  lum=g.wire(g.node('RGBToBW'),tex.outputs[0])
  shift=(.69,1.08,1.28) if p.crest=='pearl' else (1.08,.87,.71)
  tone=g.tint(shift,g.madd(lum,1.02,.045))
  diff=g.mix(diff,tone,.79)
  freck=g.noise(geom,92,3,.48)
  diff=g.mix(diff,'#925e32' if p.crest=='ivory' else '#575b90',g.map(freck,.664,.756,0,.53))
 if p.name=='Nalo' and 'umbra' in sc().get('Variant','').split('+'):
  haze=g.noise(geom,318.,3,.655,.389)
  diff=g.tint(diff,(.723,.649,.593))
  diff=g.mix(diff,'#9a5b41',g.map(haze,.702,.819,0.,.317))
 if (p.name=='Ruen' and 'steward' in sc().get('Variant','').split('+')) or (p.name=='Nalo' and 'root' in sc().get('Variant','').split('+')) or ('nape' in sc().get('Variant','').split('+') and p.name in ('Oren','Nalo','Eran','Salme')):
  density=g.node('Attribute',attribute_name='roots').outputs['Fac']
  diff=g.mix(diff,g.tint(times(p.dye,.57),g.madd(cap,.84,.64)),g.mul(density,.986))
 if actor.edition==24:
  diff=g.tint(diff,(.553,.433,.393))
  speck=g.noise(geom,321,4,.602,.411)
  diff=g.mix(diff,'#893b2a',g.map(speck,.641,.789,0.,.314))
 if actor.edition in (5,11):
  from atelier.proctor import even
  diff=even(g,actor,diff)
 rough=g.madd(cap,.19,.356)
 bump=None
 if actor.lod<2:
  pores=g.noise(geom,1326,2,.67)
  bump=g.bump(pores,.000116,.33)
  bump=g.bump(cap,.00027,.19,bump)
  detail=g.wire(g.node('RGBToBW'),tex.outputs[0])
  bump=g.bump(detail,.00072,.23,bump)
 if actor.edition in (8,22) and not portrait:diff=g.tint(diff,(.657,1.06,.231))
 if actor.edition==12 and not portrait:diff=g.tint(diff,(.061,.661,1.42))
 if actor.edition==4 and not portrait:diff=g.tint(diff,(1.12,.335,.168))
 if portrait:
  from cast.portrait import skin as paint_skin
  g.result(paint_skin(g,actor,geom,diff,rough,bump));return m
 sub= .072 if actor.lod<2 else .0
 bs=g.bsdf(diff,rough,0,bump,Subsurface_Weight=sub,Subsurface_Radius=(1,.401,.215),Subsurface_Scale=.0026,Specular_IOR_Level=.318,IOR=1.421,Sheen_Weight=.049,Sheen_Tint='#edb38f',Sheen_Roughness=.62)
 g.result(bs)
 return m
def eyes(actor,f):
 p=actor.part;n=p.name+' • sclera and iris'
 if db.materials.get(n):return db.materials[n]
 if 'iris' in sc().get('Variant','').split('+'):
  from cast.eye import optics
  return optics(actor,f)
 m,g=startmat(n,p.iris)
 tex=g.tex(f)
 rgb=tex.outputs[0]
 lum=g.wire(g.node('RGBToBW'),rgb)
 iris=g.map(lum,.023,.119,1.,0.)
 rings=g.tint(p.iris,g.madd(lum,10,.08))
 pigment=g.mix(rgb,rings,iris)
 if p.name=='Vela' or p.name=='Eran' and actor.suit=='rest':
  pigment=g.tint(pigment,(.635,.568,.521))
 base=g.bsdf(pigment,.245,IOR=1.367,Specular_IOR_Level=.21)
 corona=g.blend(.042,g.node('BsdfTransparent'),g.bsdf((.85,.95,1.),.08,1.))
 g.result(g.blend(tex.outputs[1],corona,base));return m
def fibres(p,color,f,kind,lod=0,edition=0):
 n=p.name+' • '+kind
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,color)
 tex=g.tex(f)
 dbl=g.wire(g.node('RGBToBW'),tex.outputs['Color'])
 hair=kind=='hair'
 if hair:
  shade=g.map(dbl,.0,.15,.35,2.7)
  rgb=g.tint(color,shade)
  rough=g.madd(dbl,.45,.35)
  spec=.224
  alpha=g.mul(1.53,tex.outputs[1],cl=True)
  bump=g.bump(dbl,.00035,.86)
 else:
  rgb=g.tint(color,.28 if kind=='eyelashes' else .53)
  rough=.55;spec=.18
  strength=1.06 if kind=='eyebrows' else 1.3
  if lod<2 and 'bristle' in sc().get('Variant','').split('+') and (edition in (13,22) or p.name in ('Kei','Sora','Vela','Eran','Ysol','Suvi','Salme') or (p.name=='Nalo' and 'folio' in sc().get('Variant','').split('+')) or (p.name=='Oren' and 'studious' in sc().get('Variant','').split('+'))):
   strength=.34 if kind=='eyebrows' else .91
   if p.name=='Vela' and 'serein' in sc().get('Variant','').split('+'):
    strength=.094 if kind=='eyebrows' else 1.28
  if edition in (4,9):strength=.657
  if edition in (2,3,5,11,14,15,24,26):strength=.132 if kind=='eyebrows' else .453
  alpha=g.mul(strength,tex.outputs[1],cl=True)
  bump=None
 sh=g.bsdf(rgb,rough,0,bump,Alpha=alpha,Specular_IOR_Level=spec,Anisotropic=.44,Sheen_Weight=.16 if hair else .08,Sheen_Tint=mix(color,'#ede2c2',.136),Sheen_Roughness=.5)
 g.result(sh);return m
def subset(v,f,uv,uf,keep):
 use=np.nonzero(np.asarray(keep)[np.asarray(f)].all(axis=1))[0]
 fs=np.asarray(f)[use]
 idx,back=np.unique(fs,return_inverse=True)
 return idx,v[idx],back.reshape(fs.shape).tolist(),uv[np.asarray(uf)[use]].reshape(-1,2)
def broadcast(which,kind='face'):
 if kind=='face':return which
 if kind=='eyelashes':return [k for k in which if k in ['blink','squint']]
 if kind=='eyebrows':return [k for k in which if k in ['brow']]
 return []
def units(mix):
 expressions={}
 def expr(*exprs):return sum(data.facer(e,mix) for e in exprs)
 expressions['blink']=expr('eye-left-closure','eye-right-closure')
 expressions['squint']=expr('eye-left-slit','eye-right-slit')
 expressions['smile']=expr('mouth-corner-puller')
 expressions['brow']=expr('eyebrows-left-inner-up','eyebrows-right-inner-up')*.7+expr('eyebrows-left-up','eyebrows-right-up')*.3
 expressions['part']=expr('mouth-part-later')*.82+expr('mouth-open')*.28
 expressions['lip']=expr('mouth-compression')
 return expressions
def rebase(block,expr,indices,scale):
 # The neutral render mesh already includes the permanent sculpt, age
 # and collar adjustments. Unit targets carry displacements in the
 # actor's local axes. Never subtract that sculpt during a blink.
 out=np.empty(len(block.data)*3,'f')
 block.data.foreach_get('co',out)
 return np.float32(out.reshape(-1,3)+data.interp(expr[indices])*scale)
def morphs(act,ob,indices,expressions,kind='face',name=None):
 if act.lod>=2:return
 slots=broadcast(expressions.keys(),kind)
 if len(slots)==0:return
 ob.shape_key_add(name='Basis',from_mix=False)
 for fx in slots:
  raw=act.raw+expressions[fx]
  if kind!='face':raw=data.proxy(raw,kind,name)[0]
  else:raw=raw[indices]
  xyz=(data.interp(raw)-act.center)*act.scale
  if kind=='face':
   if act.edition in (5,11,24):
    xyz=rebase(ob.data.shape_keys.key_blocks[0],expressions[fx],indices,act.scale)
   else:xyz+=act.neckfit
  k=ob.shape_key_add(name=fx,from_mix=False)
  k.data.foreach_set('co',np.float32(xyz).ravel())
  k.slider_min=-.28;k.slider_max=1.42
  k.value=0.
  act.add_expr(k,fx)
def dental_arc(act,ob,pts,fs):
 # Static upper arch. The cranium and jaw have separate pivots.
 # Topology of CC0 teeth_shape01: gingiva, 16 lower teeth, 16 upper.
 assert len(pts)==3868
 wall=mat('Palate • cavity','#5e2626',.573,Specular_IOR_Level=.209)
 ob.data.materials.append(wall)
 ob.data.polygons.foreach_set('material_index',np.int32([int(row[0]<1852) for row in fs]))
 ob.shape_key_add(name='Basis',from_mix=False)
 delta=pts.copy()
 y0,z0=np.array(act.j0('jaw'))[1:]
 h=np.median(pts[2041:2104,2])+act.H*.0014
 # Occlusal plane rises gradually towards the ears.
 height=h+.142*(pts[:,1]-pts[2041:2104,1].mean())
 w=np.clip(.5+(height-pts[:,2])/(act.H*.0094),0.,1.)
 w[1852:2860]=1.;w[2860:]=0.
 ang=.1984
 Y,Z=pts[:,1]-y0,pts[:,2]-z0
 delta[:,1]+=w*(Y*(cos(ang)-1)-Z*sin(ang)-act.H*.00172)
 delta[:,2]+=w*(Y*sin(ang)+Z*(cos(ang)-1))
 k=ob.shape_key_add(name='part',from_mix=False)
 k.data.foreach_set('co',np.float32(delta).ravel())
 k.slider_max=1.42
 k.value=0.
 act.add_expr(k,'part')
def round_vowel(act,head,verts):
 # Forward roll and contraction local to the lower philtrum and lips.
 p=np.array(act.j0('oris05'))
 x,y,z=(verts-p).T/act.H
 q=np.exp(-.5*((x/.0152)**2+((z+.0064)/.0082)**2+(y/.0114)**2))
 v=verts.copy()
 v[:,0]-=q*.434*x*act.H
 v[:,1]-=q*.00277*act.H
 v[:,2]+=q*.088*(z+.0064)*act.H
 k=head.shape_key_add(name='round',from_mix=False)
 k.data.foreach_set('co',np.float32(v).ravel())
 k.value=0.
 act.add_expr(k,'round')
def handweight(index,w,side):
 out=defaultdict(float)
 for bone,v in w.get(index,[]):
  if bone.startswith('finger'):out[bone]+=v
  elif bone.startswith('lowerarm'):out['Sleeve.'+side]+=v
  else:out['Palm.'+side]+=v
 if not out:out['Palm.'+side]=1
 return out
def face(a):
 if a.edition==7:
  from atelier.nautilus import face as nautical
  return nautical(a)
 if a.edition==6:
  from atelier.bracken import face as kel
  return kel(a)
 p=a.part;H=a.H
 matt=skin(a)
 _,f,uv,uf=data.base()
 v=a.v;z=a.neck.z
 # Only head, throat and wrists are built. Clothes replace the rest.
 keep=(v[:,2]>z-.025*H)&(abs(v[:,0])<.070*H)
 if a.edition in (2,3,11,5,24,25,26,19,21) or (a.edition==18 and a.suit=='rest'):
  keep|=(v[:,2]>z-.054*H)&(abs(v[:,0])<.060*H)
 if a.edition==35:
  keep|=(v[:,2]>.748*H)&(v[:,2]<.842*H)&(abs(v[:,0])<.071*H)
 if a.edition==12:keep=(v[:,2]>.507*H)|((v[:,2]>.39*H)&(abs(v[:,0])>.178*H))
 idx,verts,fs,uvs=subset(v,f,uv,uf,keep)
 # Dress neckline. Leave the tip of the chin and the jaw free to move.
 raw=verts.copy();cy=a.neck.y-.004*H
 q=(verts[:,2]-z)/H
 w=np.minimum(1,(np.maximum(0,(.015-q)/.012)))
 w*=np.clip(((verts[:,1]-cy)/H+.067)*65,0,1)
 r=np.sqrt(verts[:,0]**2+(verts[:,1]-cy)**2)/H
 radius=.03 if a.edition not in (2,3,11,5,24,25,26,19,21) and not (a.edition==18 and a.suit=='rest') else .032+.012*np.clip((.006-q)/.034,0.,1.)
 f=1-w*np.clip(1-radius/np.maximum(1e-4,r),0,1)
 verts[:,0]*=f
 verts[:,1]=cy+(verts[:,1]-cy)*f
 if a.edition==35:
  # The V at the throat leaves the collarbones exposed. Fit the neckline
  # to the performer and keep the entire collar attached to the actual neck.
  verts[:]=raw
  tuck=np.clip((.795-verts[:,2]/H)/.063,0.,1.)*np.clip((np.abs(verts[:,0])/.044/H-.63)*1.47,0.,1.)
  verts[:,1]=verts[:,1]*(1.-.203*tuck)
 weather=(a.edition in (5,11,24,26) or (p.name=='Maela' and 'vellum' in sc().get('Variant','').split('+')) or (p.name=='Ruen' and 'steward' in sc().get('Variant','').split('+'))) and a.lod==0
 if weather:
  from cast.palimpsest import anatomy,brows
  anatomy(a,verts)
 if a.edition==12:
  from atelier.estuary import lining
  verts[:]=lining(a,raw)
 a.neckfit=verts-raw
 weights=[linear_combo('Chest','Head',step(z0,z+.005*H,a.j0('head').z-.023*H)) for x,y,z0 in verts]
 style=sc().get('Variant','').split('+')
 if (p.name in ('Oren','Eran','Vela','Issa','Suvi','Ilu','Thenn','Ysol') or (p.name in ('Nalo','Maela','Kei','Sora','Ruen') and 'jaw' in style)):
  # The mandible turns with the skull. Soften this constraint behind the jaw.
  for i,(x0,y0,z0) in enumerate(verts):
   edge=step((cy-y0)/H,.032,.056)
   under=step((z0-z)/H,-.002,.008)
   w0=weights[i].get('Head',0)
   weights[i]=linear_combo('Chest','Head',max(w0,edge*under))
 if p.name in ('Nalo','Maela','Kei','Sora','Ruen','Anet','Corren','Torr','Una') and 'turn' in style:
  # Preserve facial vertices through a large turn of the head. The original
  # topology already differentiates the mandible and the three neck joints.
  mix=np.ones(len(v))
  for bone,values in data.rigdata()[1].items():
   if bone.startswith(('neck','spine','clavicle','shoulder','breast','upperarm')):
    for j,weight in values:
     mix[j]-=weight * {'neck03':.883, 'neck02':.785,'neck01':.646}.get(bone,1.)
  for i,j in enumerate(idx):
   xx,yy,zz=raw[i]
   rear=step((yy-cy)/H,-.051,-.022)
   y0=step((zz-z)/H,-.018,-.002)
   k0=step((zz-z)/H,-.006,.013)
   q=(1.-rear)*y0+rear*k0
   influence=max(weights[i].get('Head',0),q*min(1.,mix[j]*1.036))
   weights[i]=linear_combo('Chest','Head',influence)
 if (a.edition in (2,9) and 'nodding' in style) or (a.edition==11 and 'sable' in style):
  # A gradual pivot through the full length of the cervical spine.
  # Keep the jawline rigid under the beard, including the hinged corner.
  for i,(x0,y0,z0) in enumerate(raw):
   n=(z0-z)/H
   edge=step((cy-y0)/H,.016,.043)
   throat=step(n,-.025,.034)
   bone=step(n,-.003,.008)
   t=throat+(1.-throat)*edge*bone
   weights[i]=linear_combo('Chest','Head',t)
 if a.edition==21:
  # Give the chin, jaw and the stubble a common rigid head placement,
  # easing into the neck behind the mandible just above the collar.
  for i,(x0,y0,z0) in enumerate(verts):
   mandible=step(y0,-.075,-.108)*step(z0-a.j0('eye.L').z,-.156,-.127)
   weights[i]=linear_combo('Chest','Head',max(mandible,weights[i].get('Head',0.)))
 if a.edition==12:
  from atelier.estuary import upper
  weights=upper(a,idx,verts)
 head=a.mesh('Head / '+p.name,verts,fs,matt,weights=weights,uvs=uvs,subd=2 if a.lod==0 else 1 if a.lod==1 else 0)
 if p.name in ('Thenn','Ilu'):attr(head,'dermis','FLOAT_VECTOR','POINT',(verts-np.array(a.j0('head')))/a.H)
 if 'portrait' in style and a.lod<2:
  from cast.portrait import head as head_zones
  head_zones(a,head,verts)
 a.skin_surface=head
 if a.edition==12:
  from atelier.estuary import core
  core(a,idx,head)
 expressions={}
 if a.lod<2:
  expressions=units(p.mix)
  morphs(a,head,idx,expressions)
  if a.edition==12 and 'recognition' in style or a.edition==4 and 'farewell' in style:
   from cast.watch import answer
   answer(a,head,verts)
  if 'speech' in style and p.name in ('Thenn','Ysol'):
   round_vowel(a,head,verts)
   if 'accent' in style:
    from cast.consonants import cheek
    cheek(a,head,verts)
 if weather:
  anatomy(a,verts,head)
  if a.edition not in (5,11,24,26):brows(a,head)
 if a.edition in (5,11):
  attr(head,'Cranial relief','FLOAT_VECTOR','POINT',verts-np.asarray((0.,a.j0('eye.L').y,a.j0('eye.L').z)))
 if a.edition!=12:hands(a,matt)
 proxies=[('eyes','high-poly'),('eyebrows','eyebrow%03d'%p.brow)]
 if a.edition in (4,9):proxies.pop()
 if p.hair:
  if a.lod<2:
   from cast.groom import groom
   groom(a)
  else:proxies.append(('hair',p.hair))
 if a.lod<2:proxies.append(('eyelashes','eyelashes01'))
 if a.lod==0:proxies.append(('teeth','teeth_shape01'))
 for kind,nm in proxies:
  v0,fs,uv,uf,tex=data.proxy(a.raw,kind,nm)
  pts=(data.interp(v0)-a.center)*a.scale
  if weather and kind=='eyebrows' and a.edition not in (5,11,24,26):continue
  if a.lod<2 and kind=='eyebrows' and 'bristle' in style and (a.edition in (12,13,17,19,21,22,24,25,26) or p.name in ('Kei','Sora','Vela','Eran','Ysol','Suvi','Salme') or (p.name=='Nalo' and 'folio' in sc().get('Variant','').split('+')) or (p.name=='Oren' and 'studious' in sc().get('Variant','').split('+'))):
   from cast.brows import comb
   comb(a,head,pts,fs,uv,uf,tex)
   if a.edition in (12,17,19,21,24,25,26):continue
  if kind=='eyes':material=eyes(a,tex)
  elif kind=='teeth':material=mat('Enamel • in shade','#927f6d',.424,Specular_IOR_Level=.282) if 'speech' in style else mat('Enamel','#b7a68e',.3)
  elif kind in ('eyelashes','eyebrows','hair'):material=fibres(p,p.dye,tex,kind,a.lod,a.edition)
  UVs=uv[[k for loop in uf for k in loop]]
  if kind=='eyes':
   weights=[{'Gaze.L' if x[0]>0 else 'Gaze.R':1.} for x in pts]
  elif kind=='hair':
   weights=[linear_combo('Chest','Head',step(t[2],a.neck.z-.03*H,a.neck.z+.022*H)) for t in pts]
  else:weights=None
  sm=int((kind in ('hair','eyes','eyebrows','eyelashes') and a.lod==0) or (kind=='hair' and a.lod==1))
  if kind=='hair' and p.hair=='bob02':
   pts[:,2]+=np.clip((pts[:,2]/H-.82)*30,0,1)*.0007
  ob=a.mesh(kind+' / '+nm,pts,fs,material,None if weights else 'Head',weights,subd=sm,uvs=UVs)
  morphs(a,ob,None,expressions,kind,nm)
  if kind=='teeth' and 'speech' in style:
   dental_arc(a,ob,pts,fs)
   if 'accent' in style and p.name in ('Thenn','Ysol'):
    from cast.consonants import tongue
    tongue(a,pts)
 if a.edition in (5,24):
  from atelier.proctor import tonsure
  tonsure(a,head)
 if a.edition in (8,22):
  from atelier.mirial import veil
  veil(a)
 elif p.name in ('Thenn','Ilu'):
  from cast.fans import fan
  fan(a,head)
 elif p.crest:crest(a)
 if a.edition in (4,9):
  from atelier.tide import crown
  crown(a)
 if a.edition not in (4,9,10,22,8,35,5,11,24) and a.suit in ('envoy','chair','archive','page','iris'):jewels(a)
def hands(a,matt=None):
 if matt is None:matt=skin(a)
 _,f,uv,uf=data.base()
 w=data.rigdata()[1];mapping=defaultdict(list)
 for k,ls in w.items():
  if k.split('.')[0].startswith(('metacarpal','finger','wrist','lowerarm')):
   for i,v in ls:mapping[i].append((k,v))
 for si,S in SIDES:
  j=a.j0('wrist.'+S);r=a.j0('lowerarm01.'+S)
  a0=np.array(j);axis=(a0-np.array(r));axis/=np.linalg.norm(axis)
  select=((a.v-a0)@axis>-.082*a.H)&(np.linalg.norm(a.v-a0,axis=1)<.158*a.H)
  if a.child and a.edition in (0,13,20) and 'waistband' in sc().get('Variant','').split('+'):
   # Wrapped sleeves reach the carpal joint. Keep the skin overlap
   # under the two last bands, clear of the seam at the elbow.
   select&=((a.v-a0)@axis>-.039*a.H)
  if a.edition==35:
   select=((a.v-a0)@axis>-.130*a.H)&(np.linalg.norm(a.v-a0,axis=1)<.158*a.H)&(si*a.v[:,0]>.11*a.H)
  idx,pts,fs,uvs=subset(a.v,f,uv,uf,select)
  weights=[handweight(i,mapping,S) for i in idx]
  if (('carpal' in sc().get('Variant','').split('+') and a.name in ('Maela','Dari','Vela','Una'))
      or ('carpalLeft' in sc().get('Variant','').split('+') and a.name=='Eran' and S=='L')):
   # Share the twist around the wrist with the distal forearm, over the
   # width of the carpal bones. Leave the long metacarpals and fingers intact.
   fore='Sleeve.'+S;pal='Palm.'+S
   along=(np.asarray(pts)-a0)@axis/a.H
   for loc,group in zip(along,weights):
    if not -.052<loc<.033:continue
    old=group.get(fore,0.)+group.get(pal,0.)
    if old<=.00001:continue
    k=max(0.,min(1.,(float(loc)+.033)/.056))
    k=k*k*(3-2.*k)
    group[fore]=old*(1.-k);group[pal]=old*k
  insert='linework' in sc().get('Variant','').split('+') and a.name in ('Vela','Eran')
  if insert and 'pads' in sc().get('Variant','').split('+'):
   from cast.cuticle import soften
   pts=soften(a,pts,S)
  if a.edition==7 and 'wax' in sc().get('Variant','').split('+'):insert=True
  hands=a.mesh('Hand  /  '+S,pts,fs,matt,weights=weights,subd=2 if insert else 1 if a.lod<=1 else 0,uvs=uvs)
  if 'portrait' in sc().get('Variant','').split('+') and a.lod<2:
   from cast.portrait import hand as hand_zones
   hand_zones(a,hands,pts,S)
  if a.edition in (14,15) or (a.edition==3 and S=='R'):
   from cast.gauntlet import pattern,glove
   pattern(a,hands,pts,S)
   hands.data.materials[0]=glove(True)
  if a.suit=='vigil' and 'gauntlet' in sc().get('Variant','').split('+'):
   from cast.gauntlet import pattern,glove
   pattern(a,hands,pts,S)
   hands.data.materials[0]=glove()
  if a.name in ('Thenn','Ilu'):attr(hands,'dermis','FLOAT_VECTOR','POINT',(pts-np.array(j))/a.H+np.array([.122,0,.132]))
def crest(a):
 # Fluted nacre plates grow out of the skull. The asymmetric profile is species-specific.
 p=a.part;H=a.H
 kind=p.crest=='pearl'
 tone=surface('Crest / celadon' if kind else 'Crest / amber','#406476' if kind else '#a87a55',.405,.08,repeat=.085,bump=.0002,grain=.25)
 ivory=mat('Crest / ivory','#d2b58a',.35,.14)
 line=mat('Crest / lapis','#214453',.24,.38)
 g=a.group('Cranial flutes')
 y=a.j0('head').y; z=a.j0('head').z
 for side in [-1,1]:
  for i in range(4 if kind else 3):
   s=side;u=i/4;h=.093+(.044 if kind else .025)-.026*i
   path=bez((.029*s,-.006,.023),(.052*s,.036,.078-.018*i),(.068*s,.09,h*.85),(.069*s,.115+.018*i,h),22)
   q=[V((0,y,z))+p*H for p in path]
   radius=[(.021+u*.005)*H*(.72+.35*sin(t*pi))*(1-t**2.1)+.0008 for t in np.linspace(0,1,len(path))]
   g.rope(q,radius,tone,16)
   for t0 in ([12+i] if not kind else [8,16]):
    R=radius[t0]*1.035
    g.rod(q[t0],q[t0+1],R,line if i%2 else ivory,16,radius[t0+1]*1.039)
 g.oval((0,y+.032*H,z+.036*H),(.049*H,.052*H,.053*H),tone,36,20)
 a.bind(g.finish(),'Head')
def jewels(a):
 if a.name=='Vela' and 'swing' in sc().get('Variant','').split('+'):
  from cast.jeweller import drops
  return drops(a)
 H=a.H;p=a.part
 g=a.group('Ear drops • chased metal',bv=.00023)
 brass=mat('Cast • patinated gold','#d6a650',.21,.79)
 gem=mat('Cast • tourmaline','#295365',.17,.42,Coat_Weight=.63)
 for si,S in SIDES:
  pos=V(a.v[12340 if si==1 else 5743])+V((.0004*si,-.00065,.0031))*H
  g.oval(pos,.0037*H,brass,14,9)
  if a.suit in ('envoy','chair'):
   with g.xf(pos,(0,pi/2,0)):
    g.hoop((.012*H,0,0),.0112*H,.00087*H,brass,28,7)
    g.oval((.0216*H,0,0),(.0065*H,.0027*H,.0027*H),gem,14,10)
 a.bind(g.finish(),'Head')

