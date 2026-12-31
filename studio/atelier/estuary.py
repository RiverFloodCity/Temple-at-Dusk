"""Aayla's travelling clothes. Bind the tailored panels to the same
weights as their underlying cut. Rests in metres with joint landmarks
set against the chosen MakeHuman performer."""
from atelier.cutter import *
from atelier.ease import sf

def upper(a,idx,verts):
 v=a.v
 mapped=[defaultdict(float) for _ in v]
 for bone,values in data.rigdata()[1].items():
  S=bone[-1:]
  group=None
  if bone.startswith('upperarm'):group='Arm.'+S
  elif bone.startswith('lowerarm'):group='Sleeve.'+S
  elif bone.startswith(('wrist','metacarpal')):group='Palm.'+S
  elif bone.startswith('finger'):group=bone
  elif bone.startswith('upperleg'):group='Thigh.'+S
  elif bone.startswith('lowerleg'):group='Shin.'+S
  elif bone.startswith('shoulder'):group='Cap.'+S
  if group:
   for k,w in values:
    if w>.00021:mapped[k][group]+=w
 H=a.H
 for i,(x,y,z) in enumerate(v):
  W=mapped[i]
  for S in 'LR':
   if 'Cap.'+S in W:W['Arm.'+S]+=.186*W.pop('Cap.'+S)
   if 'Thigh.'+S in W:W['Thigh.'+S]*=step(z/H,.558,.456)
  t=step(z/H,.561,.737)
  r=step(z/H,.839,.896)
  if abs(x)<.081:
   r=max(r,step(-y/H,.039,.067)*step(z/H,.833,.85))
  residual=max(0.,1.-sum(W.values()))
  W['Head']+=residual*r
  W['Chest']+=residual*(1.-r)*t
  W['Base']+=residual*(1.-r)*(1.-t)
  mapped[i]={k:w for k,w in W.items() if w>.00021}
 # Pin the turned-in ends inside the boots. A calf corrective belongs
 # to the shin and must not take the armature's hip displacement.
 for i,(x,y,z) in enumerate(v):
  if z/H>.277:continue
  mapped[i]=mix_weights(mapped[i],{'Shin.'+('L' if x>0 else 'R'):1.},step(z/H,.277,.244))
 a.skin_weights=mapped
 return [mapped[k] for k in idx]
def pattern(a,v):
 H=a.H;x,y,z=(v/H).T
 u=abs(x)
 # High armhole on the right. The leather sitting on top of the left
 # shoulder continues into a fitted sleeve with a two-piece cuff.
 front=sf(y,-.001,-.067)
 width=.051-.016*sf(y,-.013,.04)
 neck=.807-.041*front+.069*np.clip(u/width,0.,1.08)**2.43
 neck=np.minimum(neck+.003*sf(x,.0,.056),.851)
 bare=.087+.009*sf(z,.757,.838)-.022*sf(z,.778,.723)*sf(u,.057,.091)
 outer=(bare-u)*.918
 if 'curvebinding' in sc().get('Variant','').split('+'):
  # Ease the welt in an arc under the exposed arm. The original pattern
  # crossed a horizontal construction line and left a hard gusset.
  arc=np.minimum(.727-z,.097-u)
  outer=np.maximum(outer,arc)+.00525*(1.-np.minimum(abs(outer-arc)/.021,1.))**2
 else:outer=np.maximum(outer,np.minimum(.728-z,.098-u))
 arm=np.where(x<0,outer,.111-u)
 wrist=a.j0('wrist.L');elbow=a.j0('lowerarm01.L')
 d=(v-np.array(wrist))@np.array((elbow-wrist).normalized())/H
 sleeve=np.minimum(np.minimum(x-(.078+.059*sf(z,.76,.639)),d-.0066),z-.54)
 top=np.minimum(np.minimum(arm,neck-z),z-.678-.0031*np.cos(34*x))
 return np.maximum(top,sleeve)
def core(a,idx,head):
 # An opaque backing inside all main panels. The geometry outside the
 # neckline, armhole and waist carries the continuous blue complexion.
 a.lining=fabric('36232a','silk')
 head.data.materials.append(a.lining)
 cut=pattern(a,a.v[idx])
 f=np.array([q.vertices[:] for q in head.data.polygons])
 shade=np.min(cut[f],axis=1)>.0007
 lower=(np.max(a.v[idx,2][f],axis=1)/a.H<.548)&(np.max(abs(a.v[idx,0][f]),axis=1)/a.H<.174)
 head.data.polygons.foreach_set('material_index',np.ascontiguousarray(shade|lower,dtype='i'))
 attr(head,'cut','FLOAT_VECTOR','POINT',a.v[idx])
def sample(a):
 # A subdivided, neutral dressmaker's form including the weights. The form
 # is discarded after fitting; the result is a standard armature modifier.
 _,faces,_,_=data.base()
 n=max(map(max,faces))+1
 o=mesh('Atelier / form',a.v[:n],faces,a.lining,a.co,sm=True,subd=1)
 names=list(a.bones.keys())
 for k in names:o.vertex_groups.new(name=k)
 weightmatrix=np.zeros((n,len(names)),dtype='f')
 for j,bind in enumerate(a.skin_weights[:n]):
  for k,val in bind.items():
   if k in names:weightmatrix[j,names.index(k)]=val
 for i,k in enumerate(names):
  val=np.rint(weightmatrix[:,i]*1000).astype(int)
  for u in np.unique(val):
   if u>0:o.vertex_groups[i].add(np.where(val==u)[0].tolist(),u*.001,'REPLACE')
 dep=b.context.evaluated_depsgraph_get()
 geo=o.evaluated_get(dep).data
 v=np.array([p.co[:] for p in geo.vertices])
 normal=np.array([p.normal[:] for p in geo.vertices])
 f=np.array([p.vertices[:] for p in geo.polygons])
 wt=[]
 for p in geo.vertices:wt.append({names[t.group]:t.weight for t in p.groups if t.weight>.0005})
 raw=o.data
 db.objects.remove(o,do_unlink=True);db.meshes.remove(raw)
 return v,normal,f,wt

def mix_weights(w,t,alpha):
 return {k:lerp(w.get(k,0.),t.get(k,0.),alpha) for k in set(w)|set(t)}
def garment(a,n,form,layer,relief,fabric,c,stitch=None,s=1):
 v,norm,f,wt=form
 face=f[np.any(layer[f]>=0.,axis=1)]
 pos=v+norm*relief[:,None]
 pick={};points=[];weights=[];normal=[];polys=[];edges=[]
 def point(i,j=-1):
  if j>=0 and j<i:i,j=j,i
  key=(i,j)
  if key in pick:return pick[key]
  k=len(points);pick[key]=k
  if j<0:
   points.append(V(pos[i]));weights.append(wt[i]);normal.append(V(norm[i]))
  else:
   u=sat(layer[i]/(layer[i]-layer[j]))
   points.append(V(pos[i]).lerp(V(pos[j]),u))
   normal.append(V(norm[i]).lerp(V(norm[j]),u).normalized())
   weights.append(mix_weights(wt[i],wt[j],u))
  return k
 for loop in face:
  mark=[];poly=[]
  i=loop[-1]
  for j in loop:
   if (layer[i]>=0)!=(layer[j]>=0):
    q=point(i,j);poly.append(q);mark.append(q)
   if layer[j]>=0:poly.append(point(j))
   i=j
  if len(poly)>=3:polys.append(poly)
  if len(mark)==2:edges.append(mark)
 ob=a.mesh(n,points,polys,fabric,weights=weights,sm=True,subd=s if a.lod==0 else 0)
 attr(ob,'cut','FLOAT_VECTOR','POINT',points)
 thicken(ob,c)
 if not stitch:return ob
 # Trace the openings in the new cut. Sew one returned edge plus a
 # broken row of thread, retaining the exact skin weights at each pin.
 g=a.group(n+' • welt');links=[]
 for i,j in edges:
  p,q=points[i],points[j]
  r=(p-q).length
  if r<.0001:continue
  if stitch=='trousers' and p.z<.3*a.H:continue
  p=p+normal[i]*.00054;q=q+normal[j]*.00054
  l=len(g.v);g.rope([p,q],.00187,a.pipe,6)
  links.extend([weights[i]]*6+[weights[j]]*6)
  if a.lod==0:
   N=max(1,int(round(r/.005)))
   for b in range(N):
    t0=(b+.11)/N;t1=(b+.731)/N
    y=p+normal[i]*.00174;z=q+normal[j]*.00174
    g.rope([y.lerp(z,t0),y.lerp(z,t1)],.000459,a.braid,4)
    links.extend([mix_weights(weights[i],weights[j],t0)]*4+[mix_weights(weights[i],weights[j],t1)]*4)
 assert len(links)==len(g.v)
 applied(a,g,w=links)
 return ob
def outfit(a):
 dress(a,'iris')
 a.strap=surface('Estuary • black tea','#3b2421',.391,.027,'brown_leather',.21,.374,.00046,variation=.27,locked=True)
 a.coat=surface('Estuary • tawny leather','#472e29',.513,.051,'brown_leather',.269,.67,.00071,variation=.34,locked=True)
 a.pants=surface('Estuary • wine patina','#50262b',.524,.042,'brown_leather',.241,.427,.00041,variation=.24,locked=True)
 a.trim=surface('Estuary • waxed umber','#714032',.372,.071,'brown_leather',.127,.374,.00043,variation=.19,locked=True)
 a.pipe=fabric('362028','silk')
 a.braid=fabric('b78663')
 a.copper=surface('Estuary • copper wire','bd8755',.343,.766,repeat=.147,bump=.000053,locked=True)
 form=sample(a)
 v,norm,f,w=form
 x,y,z=(v/a.H).T;u=abs(x)
 dx=pattern(a,v)
 ripple=.00135*np.sin(z*243+x*23+np.sin(37*x)*2.15)+.00076*np.sin(99*y+x*87-71*z)
 elbow=sf(u,.123,.192)
 relief=.00493+.00121*np.cos(y*73+z*37)+ripple*(.547+1.17*elbow)
 relief+=.0028*sf(-y,.061,.101)*sf(u,.0,.036)
 relief+=.0034*sf(-y,.064,.097)*sf(u,.031,.0)
 # The front is a sewn lamination held against the sternum. Bridge the
 # fabric across the rib cage, independent of the body contours below it.
 front=sf(-y,.023,.061)*sf(u,.085,.071)*sf(z,.673,.679)*sf(z,.796,.743)
 radius=np.sqrt(np.maximum(0.,1.-(u/.099)**2))
 formline=-.023-.089*radius+.016*sf(z,.729,.779)+.012*sf(z,.709,.673)
 formline+=np.sin(z*285+x*38)*.00061+.00086*np.cos(y*74+x*31-z*73)
 dup=v.copy()
 dup[:,1]=lerp(v[:,1],formline*a.H,front)
 a.chest_fair=dup
 from atelier.interlace import cover
 a.embossed=cover(a)
 rawform=form
 flatter=np.column_stack((x*9.,-radius,.082*np.cos(z*143.)))
 norm=norm+(flatter-norm)*front[:,None]*.985
 norm/=np.maximum(.0001,np.linalg.norm(norm,axis=1,keepdims=True))
 form=(dup,norm,f,w)
 shirt=garment(a,'Asymmetric tunic',form,dx,relief,a.embossed,.00321,'vest')
 # Trousers are patterned down to the top of the calf. The cuffs tuck
 # under articulated field boots.
 waist=.561+.0093*(1.-np.cos(x*23))+.002*np.sin(34*y)
 dy=np.minimum(waist-z,z-.218)
 dy=np.minimum(dy,.187-u)
 leg=np.abs(x)
 forming=.00632+.00104*np.sin(z*193+np.sin(x*55+y*68)*2.)+.00051*np.sin(y*44.-x*37+z*145.)
 forming+=.00142*np.sin(z*383+y*47+x*76)*np.exp(-((z-.285)/.047)**2)
 # A returned trouser cuff inside each boot flares into the upper
 # fabric slightly above the top edge. Keep it centred on the shin.
 raw_v,raw_n,rf,rw=rawform
 lower=raw_v.copy()
 for side,S in SIDES:
  k=np.array(a.j0('lowerleg01.'+S));toe=np.array(a.j0('foot.'+S))
  axis=k+(toe-k)*(raw_v[:,2:3]-k[2])/(toe[2]-k[2])
  rad=raw_v[:,:2]-axis[:,:2]
  nr=np.linalg.norm(rad/np.array([.909,1.069]),axis=1)
  tuck=sf(z,.277,.238)*(x*side>0.)
  cut=.048+.0062*sf(z,.217,.249)
  scale=np.maximum(.59,np.minimum(1.,cut/np.maximum(.001,nr)))
  lower[:,:2]+=rad*((scale-1.)*tuck)[:,None]
  lower[:,0]-=.0042*side*tuck
  lower[:,1]-=.0038*tuck
 trousers_shell=garment(a,'Breeches',(lower,raw_n,rf,rw),dy,forming,a.pants,.00321,'trousers')
 from atelier.fittings import boots
 for s,S in SIDES:
  trousers(a,S,s)
  boots(a,S,s)
 from atelier.tributary import dressing
 dressing(a)
 from atelier.interlace import belt,pattens
 belt(a,trousers_shell)
 pattens(a,trousers_shell,shirt)


def lining(a,vertices):
 # Bring the hidden envelope inside the tailored panels and reduce the
 # prominence of the original ears under the cone mounting. The same
 # fit is added to every facial corrective in cast.features.
 v=vertices.copy()
 x,y,z=(v/a.H).T;u=abs(x)
 chest=sf(-y,.041,.071)*sf(u,.081,.061)*sf(z,.678,.703)*sf(z,.774,.737)
 v[:,1]=lerp(v[:,1],-.0661*a.H,chest*.95)
 arms=sf(x,.072,.131)*sf(x,.268,.231)
 scale=sf(z,.783,.743)*sf(z,.629,.686)
 ear=sf(u,.039,.048)*sf(z,.878,.9)*sf(z,.953,.925)*sf(y,-.02,-.008)
 v[:,0]*=1.-ear*.206
 return v
