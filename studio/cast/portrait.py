"""Dorsal tendons, joint folds, nails and facial colour zones in the actor's bind pose.
Store the fields on the original control cage. The armature never has to move a 3D
texture through the performer's hands. Dimensions in this module are in millimetres.
"""
from lib.finish import *
def ramp(x,a,b):
 v=np.clip((x-a)/(b-a),0.,1.)
 return v*v*(3.-2.*v)
def store(o,verts,flush,sheen,cool,line,power,nail):
 attr(o,'epidermis','FLOAT_VECTOR','POINT',verts)
 attr(o,'complexion','FLOAT_VECTOR','POINT',np.column_stack((flush,sheen,cool)))
 attr(o,'fold','FLOAT_VECTOR','POINT',np.column_stack((line,power,nail)))
def head(a,o,verts):
 e=a.j0('eye.L')
 x,y,z=((verts-np.array([0,e.y,e.z]))*1000).T
 u=abs(x)
 w=e.x*1000
 def spot(c,h,dx,dz):return np.exp(-((u-c)/dx)**2-((z-h)/dz)**2)
 bridge=ramp(y,6.,-7.)
 lips=.5e3*(a.j1('oris05').z+a.j1('oris01').z-2*e.z)
 lip=spot(0,lips,.651*w,.295*w)
 cheek=spot(1.26*w,-.896*w,.831*w,.68*w)
 nose=spot(0,-1.*w,.438*w,.65*w)
 eye=spot(w,-.318*w,.586*w,.329*w)
 tear=spot(.564*w,-.081*w,.189*w,.176*w)
 flush=bridge*(cheek*.756+nose*.517+.88*lip+.442*tear)
 # Glossier lips and brow, matte cheeks. Cool under the eyes, warm around the nose.
 sheen=bridge*(.533*spot(.0,0,.371*w,1.194*w)+.513*nose+.313*spot(.45*w,1.019*w,1.334*w,.731*w)+.776*lip)
 cool=bridge*(.614*eye+.413*spot(1.149*w,.287*w,.776*w,.327*w)+.314*spot(1.177*w,-1.817*w,1.174*w,.745*w))
 # Secondary age lines follow the eye muscles and fold towards the jaw.
 slope=abs(u-w)
 D=np.sqrt(slope**2+(z-.024*w)**2)
 line=(D-.556*w)/24.8
 power=bridge*eye*ramp(slope,18,12)*(.742 if a.part.age>.54 else .141)
 store(o,verts,flush,sheen,cool,line,power,np.zeros(len(verts)))
def hand(a,o,pts,side):
 q=a.palms[side].inverted()
 c=np.array(a.j0('wrist.'+side));M=np.array(q.to_matrix())*1000.
 if side=='L':M[2]*=-1
 local=(pts-c)@M.T
 ratio=((a.j0('finger3-1.'+side)-a.j0('wrist.'+side)).length/.0975)
 p=local/ratio
 lamella='mica' in sc().get('Variant','').split('+') and a.name in ('Thenn','Ilu')
 linework='linework' in sc().get('Variant','').split('+') and a.name in ('Vela','Eran')
 lacquer=linework and 'pads' in sc().get('Variant','').split('+')
 if lacquer:bed=np.full_like(p,-13.)
 if linework:
  surface=ramp(p[:,2],-6.,7.)
  attr(o,'contact surface','FLOAT','POINT',np.ones(len(p)))
 if lamella:
  phalanx=np.full_like(p,-9.)
  attr(o,'rill','FLOAT_VECTOR','POINT',p)
  attr(o,'palm','FLOAT','POINT',np.ones(len(p)))
 x,y,z=p.T
 # The back of the wrist, fanning out into the four metacarpals.
 dorsum=ramp(z,7.,-6.)*ramp(y,-33.,5.)*ramp(y,106.,72.)
 fold=np.zeros(len(p));power=fold.copy();nail=fold.copy()
 flush=dorsum*.048;cool=dorsum*.19;shine=dorsum*.267
 dist=np.full(len(p),1e6)
 elder=a.part.age>.6
 for finger in [2,3,4,5,1]:
  k=lambda n:'finger%d-%d.%s'%(finger,n,side)
  anchors=[a.j0(k(j)) for j in (1,2,3)]+[a.j1(k(3))]
  A=(np.array(anchors)-c)@M.T/ratio
  for i in range(3):
   ax=A[i+1]-A[i];ll=np.linalg.norm(ax);ax/=ll
   u=(p-A[i])@ax/ll
   d=np.linalg.norm(p-(A[i]+np.clip(u,0,1)[:,None]*ax*ll),axis=1)
   use=d<dist
   dist[use]=d[use]
   normal=np.array([0.,0.,-1.]) if finger!=1 else np.array([1.,0.,-.36])
   normal-=ax*(ax@normal);normal/=np.linalg.norm(normal)
   side0=np.cross(normal,ax)
   vx=(p-A[i])@side0;vz=(p-A[i])@normal
   phase=i+u
   lateral=ramp(vz,.91,7.15)
   if linework:
    strength=ramp(phase,-.64,.226)
    front=ramp(vz,1.313,-4.8)
    if lacquer and finger==1:front*=.14+.86*ramp(phase,1.437,2.338)
    surface[use]=((1.-strength)*surface+strength*front)[use]
   # Reduce contrast on sidewalls and the thumb web. Use no seams at the finger ends.
   q0=ramp(phase,-.533,.167)*ramp(phase,2.376,2.056)*ramp(abs(vx),11.,4.)
   fold[use]=(phase+.0315*(vx/7.132)**2)[use]
   power[use]=(q0*(.215+.772*lateral)*(.496 if finger==1 else 1.))[use]
   if i==2:
    # Paint the dome of the distal plate, softened by its cuticle.
    half=(4.723 if finger in (2,3,4) else 3.586 if finger==5 else 5.233)
    N=((vx/half)**4+((u-.684)/.277)**4)
    keratin=ramp(N,2.04,.428)*ramp(vz,.463,3.25)
    nail=np.maximum(nail,keratin*ramp(d,10.,8.))
    if lacquer:
     ex=(0.,-.846,-.541,.432,.12,-.642)[finger]
     width=(0.,5.957,4.982,5.234,4.672,3.958)[finger]
     mid=(0.,.748,.716,.674,.756,.734)[finger]
     h=(0.,.271,.261,.24,.242,.264)[finger]
     bed[use]=np.stack(((vx-ex)/width,(u-mid)/h,vz),axis=1)[use]
    if lamella:
     ex=(0.,-1.684,-1.168,.217,-.39,-.23)[finger]
     width=(0.,5.67,4.682,4.977,4.672,3.692)[finger]
     mid=(0.,.704,.692,.644,.719,.708)[finger]
     h=(0.,.294,.257,.244,.251,.289)[finger]
     phalanx[use]=np.stack(((vx-ex)/width,(u-mid)/h,vz),axis=1)[use]
  if finger==1:continue
  # Extensor lines. The relief should catch sidelight without altering the silhouette.
  root=A[0]
  blend=np.clip((y+17.)/(root[1]+17.),0,1)
  xx=root[0]*(.496+.504*blend)+1.447*np.sin(y*.037+finger*1.39)
  shine+=dorsum*np.exp(-((x-xx)/4.112)**2)*.442
  groove=dorsum*np.exp(-((x-xx+7.221)/3.73)**2)
  cool+=groove*.483
  flush+=np.exp(-((x-root[0])/9.774)**2-((y-root[1])/11.424)**2)*ramp(z,18.,1.)*.751
 joint=np.exp(-(np.sin(fold*pi)*1.948)**2)
 flush+=joint*power*.972+ramp(fold,2.13,2.682)*ramp(dist,10.,7.)*.376
 if elder:
  for i,(start,spread,size) in enumerate([(-16.,-12.,3.81),(13.,6.53,2.721),(-15.,21.,2.39)]):
   mid=start+spread*y*.0112+np.sin(y*.141+i*.63)*1.37
   vein=np.exp(-((x-mid)/size)**2)*dorsum*ramp(y,89.-i*10,43.-i*10)
   cool+=vein*.986
   shine+=vein*.542
 if lamella:attr(o,'cuticle','FLOAT_VECTOR','POINT',phalanx)
 if lacquer:attr(o,'nail plate','FLOAT_VECTOR','POINT',bed)
 if linework:attr(o,'flexure','FLOAT_VECTOR','POINT',np.c_[(x+80)*.00625,(y+40)/224.,surface])
 store(o,pts,flush,shine,cool,fold,power,nail)


def skin(g,a,geom,diff,rough,bump):
 flush,sheen,cool=g.xyz(g.node('Attribute',attribute_name='complexion').outputs['Vector'])
 line,fold,nail=g.xyz(g.node('Attribute',attribute_name='fold').outputs['Vector'])
 p=a.part
 # Rest-space colour and specular breakup occupy different frequency bands.
 age=float(p.age>.54)
 warm=g.noise(geom,116,3.8,.652,.271)
 soft=g.noise(geom,36,5.4,.594,.181)
 frac=g.noise(geom,526,2.74,.644,.137)
 pore=g.noise(geom,971,3.1,.647,.191)
 shift=g.map(soft,.212,.831,0.,1.)
 speck=g.map(g.madd(frac,.724,g.mul(warm,.418)),.715,.851,0.,.221+.218*age)
 if p.name not in ('Thenn','Ilu'):
  red=g.mul(flush,.64+.177*age,g.map(warm,.314,.634,.529,1.261),cl=True)
  diff=g.tint(diff,g.mix((1.016,1.013,.948),(1.074,.715,.637),red))
  diff=g.tint(diff,g.mix((1.,1.,1.),(.659,.824,.893),g.mul(cool,.777,cl=True)))
  diff=g.tint(diff,g.mix((.86,.819,.816),(1.103,1.09,1.046),shift))
  diff=g.tint(diff,g.mix((1,1,1),(.579,.308,.202),speck))
  if age:
   patches=g.map(g.madd(warm,.856,g.mul(soft,.327)),.723,.846,0.,.674)
   diff=g.tint(diff,g.mix((1.,1.,1.),(.612,.456,.27),patches))
  if p.name=='Maela':diff=g.tint(diff,(.834,.771,.742))
 # Fold structure is strongest on the dorsal joints. Two interrupted scores
 # curve around a central crease. No projecting a grunge image in screen space.
 phase=g.add(line,g.madd(frac,.0241,-.01205),g.madd(warm,.073,-.0365))
 d=g.val('ABSOLUTE',g.val('SINE',g.mul(phase,pi)))
 core=g.map(d,.138,.027,0.,1.)
 flank=g.map(g.val('ABSOLUTE',g.add(d,-.262)),.124,.023,0.,.662)
 shape=g.mul(g.add(core,flank),fold,g.map(warm,.216,.714,.217,1.),cl=True)
 diff=g.tint(diff,g.madd(shape,-.276-.19*age,1.))
 rough=g.add(rough,g.madd(pore,.148,-.056),g.madd(soft,.176,-.096),g.mul(sheen,-.071),g.mul(shape,.073))
 shine=g.map(nail,.417,.823,0.,1.)
 rough=g.add(rough,g.mul(shine,-.163))
 diff=g.tint(diff,g.mix((1.,1.,1.),(1.057,.863,.825),shine))
 bump=g.bump(shape,.000247+.000156*age,.548,bump,True)
 bump=g.bump(sheen,.000249+.00062*age,.631,bump)
 bump=g.bump(shine,.000156,.395,bump)
 if a.edition in (17,19):rough=g.add(rough,.049)
 if a.edition==11:rough=g.add(rough,.081)
 if a.lod==0 and (a.edition in (5,11,24,26) or (p.name=='Maela' and 'vellum' in sc().get('Variant','').split('+')) or (p.name=='Ruen' and 'steward' in sc().get('Variant','').split('+'))):
  from cast.palimpsest import patina
  diff,bump=patina(g,diff,bump,warm,frac)
 if 'mica' in sc().get('Variant','').split('+') and p.name in ('Thenn','Ilu'):
  from cast.nacre import stipple
  diff,rough,bump,shine=stipple(g,a,diff,rough,bump,shine,flush,sheen,cool,warm,soft,frac)
 if 'accent' in sc().get('Variant','').split('+') and p.name in ('Ysol','Thenn'):
  lip,corner,lower=g.xyz(g.node('Attribute',attribute_name='vermilion').outputs['Vector'])
  tint=(.861,.533,.467) if p.name=='Thenn' else (1.134,.839,.856)
  diff=g.tint(diff,g.mix((1.,1.,1.),tint,g.mul(lip,g.map(warm,.23,.74,.723,1.),cl=True)))
  diff=g.tint(diff,g.madd(corner,-.221,1.))
  rough=g.add(rough,g.mul(lip,-.055),g.mul(lower,-.031))
  bump=g.bump(g.mul(lower,frac),.000186,.372,bump)
 if 'linework' in sc().get('Variant','').split('+') and p.name in ('Vela','Eran'):
  q=g.node('Attribute',attribute_name='flexure').outputs['Vector']
  u,v,side=g.xyz(q)
  hand=g.node('Attribute',attribute_name='contact surface').outputs['Fac']
  palm=g.mul(hand,side,g.map(v,.049,.208,0.,1.),g.map(v,1.,.974,0.,1.))
  ink,blush,level=g.xyz(g.tex(AS/'derived'/('engrave_'+p.name+'.png'),q,'Non-Color').outputs['Color'])
  shade=g.mul(palm,ink,g.map(soft,.273,.733,.847,1.124))
  diff=g.tint(diff,g.mix((1.,1.,1.),(.682,.421,.374),shade))
  diff=g.tint(diff,g.mix((1.,1.,1.),(1.194,.753,.687),g.mul(palm,g.madd(blush,1.43,-.657))))
  rough=g.add(rough,g.mul(.056,shade),g.mul(palm,g.madd(level,-.194,.109)))
  bump=g.bump(g.mul(palm,g.add(level,-.532)),.000857,.686,bump)
  bump=g.bump(g.mul(hand,frac),.000077,.482,bump)
  if 'pads' in sc().get('Variant','').split('+'):
   from cast.cuticle import nail
   diff,rough,bump,shine=nail(g,a,diff,rough,bump,shine,frac,warm,hand)
 if 'umber' in sc().get('Variant','').split('+') and p.name in ('Eran','Oren','Issa'):
  rough=g.add(rough,.051)
 if a.edition in (8,22):
  from atelier.mirial import dye
  diff,rough,bump=dye(a,g,geom,diff,rough,bump,soft,warm,frac)
 if a.edition==12:
  from atelier.tributary import indigo
  diff,rough,bump=indigo(a,g,geom,diff,rough,bump,soft,warm,frac)
 if a.edition in (4,9):
  from atelier.tide import earth
  diff,rough,bump=earth(a,g,geom,diff,rough,bump,soft,warm,frac)
 if a.edition in (3,15):
  from atelier.paint import etched
  diff,rough,bump=etched(a,g,geom,diff,rough,bump,soft,warm,frac)
 sub=.168 if not a.child else .194
 return g.bsdf(diff,rough,0,bump,Subsurface_Weight=sub,Subsurface_Radius=(1.,.437,.226),
  Subsurface_Scale=.00257 if not a.child else .00219,Specular_IOR_Level=.329,IOR=1.422,
  Sheen_Weight=.041,Sheen_Tint='#edb38f',Sheen_Roughness=.59,
  Coat_Weight=g.mul(shine,.296),Coat_Roughness=.186)

