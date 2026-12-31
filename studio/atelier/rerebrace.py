"""Composite arm harness. Short overlap at the soft pressure rings.
A single captive shoulder shell leaves the axilla free to rotate."""
from atelier.legion import *
from atelier.tassets import loop
def sleeves(a):
 c=a.c
 for s,k in SIDES:
  sleeve(a,s,k)
  shoulder(a,s,k)
  defence(a,s,k)
 hands(a)
def elbow(a,k):
 return [a.j0(n+'.'+k)*1000. for n in ['upperarm01','lowerarm01','wrist']]
def sleeve(a,s,k):
 c=a.c;p,q,r=elbow(a,k)
 g=Mould(a,'Arm.'+k,'Compression sleeve '+k)
 T=g.wheel(79)
 L=(q-p).length
 with g.xf(p,(-Z).rotation_difference((q-p).normalized())):
  g.oval((0.,0.,5.),(84.,85.,79.),c.flex,g.n0(44),g.n0(21))
  g.rows([[loop(z,t,w,d,b,y) for t in T] for z,w,d,b,y in [(5.,80.,85.,86.,0.),(42.,79.,81.,82.,1.),(76.,74.,74.,72.,3.),(91.,63.,63.,64.,3.),(136.,54.,59.,55.,3.),(181.,48.,56.,53.,1.),(233.,41.,46.,41.,.0),(L,38.,37.,44.,0.)]],c.flex,rev=True,cap=True,sm=True)
  g.oval((0.,0.,-L),(39.,41.,43.),c.flex,g.n0(37),g.n0(22))
  for i in range(12):
   z=30.+5.63*i;u=step(z,49.,98.)
   strip(g,[loop(z,t,79.-16.*u,82.-19.*u,82.-14.*u,2.,.11) for t in T],1.63,c.joint,True)
  for i in range(7):
   z=227.+4.11*i
   strip(g,[loop(z,t,42.,44.,42.) for t in T],1.78,c.lip,True)
 g.commit()
 g=Mould(a,'Arm.'+k,'Bicep • tapered lames '+k)
 cut=a.edition in (29,30) and flag('fulcrum')
 T=g.wheel(81)
 with g.xf(p,(-Z).rotation_difference((q-p).normalized())):
  def at(t,i,e=.0):
   d=exp(-(abs(sin(t))-.1)**2/.771)
   turn=step(cos(t),.0,.94)
   edge=223.-18.*turn+6.*cos(t)
   z,w,f,h=[(121.,61.,64.,64.),(115.,65.,69.,69.),(113.,68.,72.,72.),(116.,71.,75.,76.),
     (124.,71.,75.,76.),(157.,66.,71.,71.),(194.,59.,66.,68.),
     (edge-6.,58.,62.,65.),(edge-1.,58.,62.,65.),(edge,54.,60.,61.),(edge-2.,51.,57.,59.),(edge-8.,49.,53.,56.)][i]
   softer=step(z,161.,116.)
   pt=loop(z-9.*softer,t,w-2.*softer,f-3.*softer,h-2.6*softer,1.33,e)
   if cut:
    # Compress the inner arc at the armhole. The exposed edge keeps
    # its thickness and the paint on the outside holds its silhouette.
    pt.x+=4.35*s*step(-s*pt.x,14.,57.)*step(z,224.,165.)
   return pt
  rows=[[at(t,i) for t in T] for i in range(12)]
  g.rows(rows,[c.steel,c.chalk,c.pearl]+[c.pearl]*6+[c.chalk,c.chalk],sm=True,rev=True)
  for i in (3,8):strip(g,rows[i],1.24,c.chalk,True)
  for t in (2.634,-2.591):
   strip(g,chain([at(t,i,.144) for i in range(4,9)],5),1.14,c.steel)
  if a.edition==27:
   rows=[[at(s*t,i,.574) for t in g.arc(29,1.056,2.04)] for i in range(3,9)]
   g.rows(rows,c.enamel,wrap=False,sm=True,rev=s>0)
 g.commit()
def shoulder(a,s,k):
 c=a.c;p,q,r=elbow(a,k)
 g=Mould(a,'Arm.'+k,'Shoulder • vaulted deltoid '+k)
 P=(-Z).rotation_difference((q-p).normalized())
 with g.xf(p,P):
  T=g.arc(72,-.247,pi+.247)
  paint=c.enamel if a.edition in (28,29) else c.pearl
  def pos(t,j,v=0.):
   # The forward return rolls around the shoulder as it descends.
   low=step(j,2.,7.)
   t=t+low*(-.341*step(t,.613,-.247)+.136*step(t,pi-.42,pi+.247))
   rise=step(sin(t),-.61,.981)
   reach=sin(t)
   height=33.21+83.4*rise
   # The inner sling rises toward the neck while the hem runs well down
   # the outside of the upper arm. Only the lower lip returns inward.
   z,w,d,dx=[
   (-86.,2.,33.,-7.),(-89.,6.,40.,-.5),(-90.,12.,48.,6.),
   (-84.,37.,62.,12.),(-72.,64.,76.,9.),(-55.,78.,84.,10.),
   (-34.,86.,91.,12.),(-8.,91.,93.,13.),(11.,92.,93.,14.),
   (lerp(11.,height,.512),94.,92.,14.),(height-5.,95.,89.,13.),
   (height-1.,94.,89.,13.),(height,92.,88.,13.),(height,86.,83.,12.),
   (height-3.,84.,81.,12.),(height-6.,83.,79.,12.)][j]
   return V((s*(dx+reach*(w+v)),-(d+v)*cos(t)-11.16*low*step(t,.481,-.326),-z))
  R=[[pos(t,j) for t in T] for j in range(16)]
  g.rows(R,[c.joint,c.chalk]+[paint]*10+[c.chalk,c.chalk,c.joint],sm=True,wrap=False,rev=s>0)
  # Curved side termination where the shell enters the padded cradle.
  for i in (0,-1):
   edge=[r[i] for r in R]
   g.rows([edge,[p0+V((s*17.3,8.1 if not i else -8.1,-4.11)) for p0 in edge]],paint,sm=True,wrap=False,rev=(s>0)==(i==0))
   strip(g,edge,1.4,c.chalk)
  # Underside and padding fold back into the shoulder.
  rim=[R[j][0] for j in (2,1)]+R[0]+[R[j][-1] for j in (1,2)]
  lining=[V((s*(-9.-7.37*cos(t)),v.y*1.021,v.z-2.11)) for v,t in zip(rim,np.linspace(-1.43,1.43,len(rim)))]
  g.rows([rim,lining,[q-Z*26.+X*s*5. for q in lining]],c.joint,wrap=False,sm=True,rev=s<0)
  strip(g,rim,1.22,c.chalk)
  for i in [-1,0]:
   line=[r[i] for r in R]
   inner=[v0.lerp(V((s*19.,0.,v0.z-.3)),.314) for v0 in line]
   g.rows([line,inner],c.joint,sm=True,wrap=False)
  for h in (0,-1):
   lip=[r[h] for r in R]
   inside=[v0+V((s*13.,-v0.y*.194,-8.71)) for v0 in lip]
   backing=[v0.lerp(V((s*17.1,0.,v0.z-2.3)),.422) for v0 in inside]
   g.rows([lip,inside,backing],c.joint,sm=True,wrap=False,rev=(s<0)==(h==0))
  g.oval((s*24.,0.,31.),(52.,66.,47.),c.joint,g.n0(44),g.n0(27))
  strip(g,R[12],1.163,c.chalk)
  strip(g,R[10],.887,paint)
  for t in (.113,pi-.113):
   g.pin(pos(t,7,.31),(s*sin(t),-cos(t),0.),3.61)
  if a.edition==27: # rex, blue lateral band
   g.rows([[pos(t,j,.871) for t in g.arc(52,1.31,1.91)] for j in range(3,12)],c.enamel,sm=True,wrap=False,rev=s>0)
 g.commit()

def defence(a,s,k):
 c=a.c;p,q,r=elbow(a,k)
 O=(-Z).rotation_difference((r-q).normalized())
 L=(r-q).length
 g=Mould(a,'Sleeve.'+k,'Elbow • black rib knit '+k)
 T=g.wheel(69)
 with g.xf(q,O):
  rows=[[loop(z,t,w,d,h) for t in T] for z,w,d,h in [(.0,37.,39.,38.),(24.,42.,43.,44.),(79.,47.,49.,51.),(134.,38.,43.,44.),(201.,33.,34.,32.),(251.,32.,31.,29.),(L-5.,34.,33.,29.),(L+11.,33.,31.,28.)]]
  g.rows(rows,c.flex,sm=True,cap=True,rev=True)
  for d in np.r_[np.arange(0.,44.,4.),np.arange(L-11.,L+12.,4.)]:
   w,h=(42.,44.) if d<45. else (34.,31.)
   strip(g,[loop(d,t,w,h,h) for t in T],1.814,c.joint,True)
 g.commit()
 g=Mould(a,'Sleeve.'+k,'Bracer • folded wing '+k)
 T=g.wheel(89)
 with g.xf(q,O):
  def at(t,i,R=0.):
   inner=step(-s*sin(t),.07,.917)
   f=step(cos(t),.17,.93)
   d=step(s*sin(t),.451,.999)
   lo=31.+18.*inner+21.*f-37.*d
   high=L-14.-8.1*f-22.*inner
   z,w,h,y=[
    (lo+6.,52.,49.,.0),(lo+1.,58.,55.,0.),(lo,61.,56.,0.),
    (lo+2.,63.,59.,0.),(lo+11.,63.,59.,.0),(lerp(lo,112.,.6),64.,62.,1.),
    (112.,61.,61.,2.),(153.,54.,57.,4.),(171.,49.,52.,3.),(198.,44.,48.,2.),
    (high-29.,43.,45.,.0),(high-8.,43.,44.,.0),(high-5.,44.,45.,.0),(high-1.,44.,45.,.0),
    (high,42.,43.,.0),(high-2.,36.,38.,0.),(high-11.,34.,36.,.0)][i]
   return loop(z,t,w+3.41*d,h,h+2.,y,R,.868)
  rows=[[at(t,i) for t in T] for i in range(17)]
  g.rows(rows,[c.lime,c.chalk]+[c.pearl]*8+[c.enamel if a.edition==29 else c.pearl]*4+[c.chalk,c.lime],rev=True,sm=True)
  for i in [3,10,14]:strip(g,rows[i],1.232,c.chalk,True)
  for t in (0.,pi,-s*1.34):
   strip(g,chain([at(t,i,.2431) for i in range(3,14)],5),.93,c.chalk)
  span=g.arc(32,.687,2.416)
  for d,wa,lo,matl in [(1.,.0,2,c.chalk),(2.26,.044,3,c.enamel if a.edition in (27,28) else c.pearl)]:
   rows=[]
   for i in range(lo,7):
    row=[]
    for t in span:
     u=1.57+(t-1.57)*(1.-wa)*(.619 if i==6 else .91 if i==5 else 1.)
     row.append(at(u*s,i,d))
    rows.append(row)
   g.rows(rows,matl,sm=True,wrap=False,rev=s>0)
   for sign in (0,-1):
    edge=[q[sign] for q in rows]
    g.rows([edge,[p0-X*s*4.37 for p0 in edge]],c.chalk,wrap=False)
   edge=rows[-1]
   g.rows([edge,[p0-X*s*4.74 for p0 in edge]],c.chalk,wrap=False)
   strip(g,edge,1.41,c.chalk)
  # A die-cut hard panel, separate catches and a row of tactile toggles.
  path=chain([at(s*1.571,i,2.) for i in range(6,12)],5)
  strip(g,path,3.41,c.chalk)
  for direction in (-1.,1.):
   line=chain([at(s*t,i,1.17) for t,i in zip([1.57+direction*d for d in (.58,.38,.327,.293,.277,.238)],range(6,12))],5)
   strip(g,line,1.667,c.chalk)
  if a.edition==27:
   # Under the elbow, scored in sets of five over the return of the
   # casting. Follow the actual taper of the surface with each mark.
   def at_height(h,t):
    i=int(h)
    return at(s*t,i,.47).lerp(at(s*t,i+1,.47),h-i)
   for a1 in (.396,.717):
    for lo,hi in [(6.31,6.792),(6.93,7.89),(8.16,8.811),(8.98,9.716)]:
     for index in range(5):
      angle=a1+index*.0527
      mark=[at_height(lerp(lo,hi,w),angle-.024*w if index!=4 else a1-.037+.268*w) for w in np.linspace(.0,1.,9)]
      strip(g,mark,.581,c.steel)
  for t in (1.01,2.133):
   p0=at(t*s,5,4.)
   g.pin(p0,(s*sin(t),-cos(t),.0),2.87)
 g.commit()
 g=Mould(a,'Sleeve.'+k,'Bracer • keys '+k,.463)
 with g.xf(q,O):
  if s>0:
   with g.xf((55.4,1.21,-173.4),(0.,-.217,0.)):
    g.rounded((0.,.0,.0),(9.81,32.61,83.),4.41,c.pearl,'YZ')
    g.rounded((4.7,.0,14.),(1.96,25.,42.),3.1,c.lime,'YZ')
    for x in (1.,-1.):g.rounded((5.3,8.*x,-21.),(2.,9.11,12.41),1.41,c.steel,'YZ')
    for j in range(4):
     g.block((5.81,0.,28.-8.57*j),(1.93,18.,2.61),c.wind if j==2 else c.steel)
  else:
   for i in range(5):
    g.block((-61.1+i*3.1,-1.,-132.-11.*i),(7.,19.61,6.74),c.chalk,(0.,.23,0.))
 g.commit()
def hands(a):
 from cast.features import hands as base
 from cast.gauntlet import glove,pattern
 c=a.c
 m=glove(True)
 g0=m.node_tree.nodes
 shader=next(e for e in g0 if e.type=='BSDF_PRINCIPLED')
 # Separate surface. Keep the threads, gussets and seam roughness.
 n='Laminate • sealed hand'
 if (m1:=db.materials.get(n)) is None:
  m1=m.copy();m1.name=n
  sh=next(e for e in m1.node_tree.nodes if e.type=='BSDF_PRINCIPLED')
  src=sh.inputs['Base Color'].links[0].from_socket
  gg=Graph(m1.node_tree,clear=False)
  gg.set(sh,'Base Color',gg.tint(src,(.543,.812,1.061)))
 base(a,m1)
 for s,k in SIDES:
  d=next(o for o in a.co.objects if o.name.endswith('Hand  /  '+k))
  raw=np.empty((len(d.data.vertices),3),'f')
  d.data.vertices.foreach_get('co',raw.ravel())
  pattern(a,d,raw,k)
  g=Mould(a,'Palm.'+k,'Glove • articulated knuckle plate '+k,.761)
  w=a.j0('wrist.'+k)*1000.
  # Back-of-hand plate. Work in the local frame of the middle metacarpal.
  with g.xf(w,a.palms[k]):
   outline=[(-26.,17.),(14.,18.),(33.,37.),(41.,68.),(39.,85.),(24.,87.),(-34.,81.),(-43.,69.),(-41.,36.)]
   g.extrude(outline,8.*s,12.*s,c.joint,'XY')
   top=[(x*.95,50.+(y-50.)*.966) for x,y in outline]
   g.extrude(top,15.*s,9.17*s,c.enamel if a.edition in (27,28) else c.pearl,'XY')
   for u in (28.,-27.):
    g.pin((u,49.,24.21*s),Z*s,2.774,c.steel)
   if a.edition==27:
    from atelier.pauldron import tallies
    tallies(g,V((-13.,61.,24.*s)),X,Y,c.chalk,2,.527,11.)
  g.commit()
