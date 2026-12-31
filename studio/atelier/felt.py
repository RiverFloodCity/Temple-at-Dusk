"""A little coat cut from a larger one. The turning at the cuff and neck
shows the looped nap of the lining. The lap crosses over the centre front
and returns inside the coat. Measurements in mm throughout the pattern."""
from atelier.cutter import *
from cast.groom import rooted,unit
from math import exp
def prickle():
 n='Listener • palms and heels'
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,'778456')
 p=g.node('Attribute',attribute_name='cut').outputs['Vector']
 k=g.noise(p,86,3,.69)
 d=g.noise(p,2167,2,.631)
 skin=g.tint(g.mix('668766','c99472',g.map(k,.28,.993,.06,.61)),g.madd(d,.331,.78))
 b=g.bump(d,.000174,.479)
 b=g.bump(g.noise(p,371,4,.72),.000314,.61,b)
 g.result(g.bsdf(skin,.55,.0,b,Subsurface_Weight=.136,Subsurface_Radius=(1,.52,.199),Subsurface_Scale=.00248,Specular_IOR_Level=.294))
 return m
def barefoot(a):
 d=a.hands
 skin=prickle();horn=mat('Listener • cloudy nail','d8c8a2',.317,.014,Coat_Weight=.194)
 def end(p,v,bone,width,length):
  h=V(v).normalized()
  b1=h.orthogonal().normalized()
  b2=h.cross(b1)
  rows=[]
  for t,r in [(-.52,.123),(-.38,.763),(.161,1.),(.49,.849),(.847,.447),(1,.143),(1.02,.023)]:
   base=V(p)+h*(t*length)-Z*(.18*width*t*t)
   rows.append([base+(b1*cos(u)+b2*sin(u)*.864)*(r*width) for u in np.arange(12)*tau/12.])
  surfaceloft(a,'Nails • '+bone,rows,horn,bone,wrap=True)
 for si,S in SIDES:
  mirror=[si,1,1]
  def faces(key):
   return d[key] if si>0 else d[key][:,::-1]
  bn=['Sleeve.'+S,'Palm.'+S]+[f'Digit {i}.{k}.'+S for i in range(3) for k in range(3)]
  w=[{bn[j]:t[j] for j in np.where(t>.00047)[0]} for t in d['w']]
  a.surface('Hands • '+S,d['p']*mirror,faces('f'),skin,weights=w,subd=1)
  a.surface('Feet • '+S,d['s']*mirror,faces('i'),skin,bone='Foot.'+S,subd=1)
  for j,chain in enumerate(d['b']):
   v=chain[3]-chain[2]
   p=chain[3]+np.array([.000926 if j else -.000244,-.001132 if j==0 else -.00033,.000151])
   end(p*mirror,v*mirror,bn[4+3*j],.001841,.006132)
  for j,p in enumerate(d['toes']):
   end((p+[0,0,.00204])*mirror,((j-1)*.138*si,-1,-.227),'Foot.'+S,.00316,.01136)
def shearling(c,k,dist):
 n='Lambswool • '+c
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,c)
 t=g.node('Attribute',attribute_name='cut').outputs['Vector']
 u=g.noise(t,53,4,.712)
 scuff=g.noise(t,202.,4,.686,.47)
 fiber=g.noise(t,1678,3,.735)
 grain=g.noise(t,710,4,.691,.11)
 r=g.add(g.madd(u,.645,-.237),g.madd(scuff,.662,-.247),g.madd(grain,.457,-.138))
 color=g.mix(k,c,g.map(r,.019,.401,.003,.996))
 color=g.tint(color,g.mul(g.madd(u,.397,.772),g.madd(fiber,.613,.654)))
 b=g.bump(fiber,.000374,.669)
 b=g.bump(grain,dist,.83,b)
 b=g.bump(scuff,.000436,.317,b)
 if dist<.00041:
  pos=g.vec('MULTIPLY',t,(5.11,5.11,5.11))
  l=g.tex(findmap('rough_linen','disp'),pos,'Non-Color',box=True)
  w=g.wire(g.node('RGBToBW'),l)
  color=g.tint(color,g.madd(w,.683,.658))
  b=g.bump(w,.000432,.721,b)
 g.result(g.bsdf(color,.737,0.,b,Sheen_Weight=.365,Sheen_Tint='efdbc1',Sheen_Roughness=.604,Specular_IOR_Level=.228))
 return m
def loops(a,rows,bone,n,step0=1.31,d=.071,rev=False,wrap=True):
 # Scatter coiled fibres on the final, rolled surface, away from the seam.
 if a.lod>1:return
 if a.lod:n=int(n*.227)
 r=np.random.default_rng(53373+n)
 s=np.array(rows)
 dx=np.roll(s,-1,axis=1)-s
 dy=np.diff(s,axis=0)
 c=np.cross(dx[:-1],dy)
 area=np.linalg.norm(c,axis=-1)
 ns=unit(c.reshape(-1,3)).reshape(c.shape)
 if not wrap:area[:,-1]=0.
 p=area.ravel()
 h,j=np.unravel_index(r.choice(len(p),n,p=p/p.sum()),area.shape)
 f=r.random((n,1))
 v=r.random((n,1))
 u=s[h,j]+f*dx[h,j]+v*(dy[h,j]+f*(dx[h+1,j]-dx[h,j]))
 N=ns[h,j]*(-1 if rev else 1)
 A=unit(np.cross(N,r.normal(size=(n,3))))
 B=np.cross(N,A)
 N=N[:,None,:];A=A[:,None,:];B=B[:,None,:]
 t=np.linspace(0.,1.,8)[None,:,None]
 def rand():return r.random((n,1,1))
 ln=step0*(.549+.679*rand()+.776*rand()**6)
 phase=t*(4.52+rand()*1.673)
 traj=u[:,None,:]+ln*.001*(A*((1.-np.cos(phase))*.279+t*.671)+B*(.318*np.sin(phase*1.83)+t*(rand()-.517))+N*(np.sin(t*2.71)+.18*t-.138))
 ma=mat('Lambswool • tufts','bca48c',.782,.0,Sheen_Weight=.196)
 rooted(a,'Purl • '+bone,traj,(.001*d*(.71+.551*rand())*(1.-.61*t*t))[:,:,0],ma,bone)
class Coat:
 def __init__(self,a):
  self.a=a
  self.kin=shearling('ae9378','705140',.000893)
  self.felt=shearling('92785d','705441',.000327)
  self.edge=shearling('a08767','7a5d45',.000371)
  self.lining=shearling('57402e','493123',.000817)
  self.stitch=fabric('967357')
  self.sag()
  self.hidden()
  self.fold()
  for si,S in SIDES:self.sleeve(si,S)
 def hidden(self):
  a=self.a
  # The backs of the knees disappear into the lining under a gathered tunic.
  for si,S in SIDES:
   rows=[];W=[]
   for h,r in [(23.,14.),(29.,19.),(31.,21.),(37.,22.1),(44.,23.),(56.,24.),(69.,25.),(79.,26.),(91.,28.),(114.,30.),(119.,31.)]:
    row=[]
    for t in np.linspace(0.,tau,32,endpoint=False):
     d=r+.922*sin(11.*t+h*.074)+.57*cos(5.*t-.311)
     row.append(V((si*33.+d*sin(t),2.-1.07*d*cos(t),h+.97*sin(3.*t)))*.001)
     W.append(linear_combo('Foot.'+S,'Base',step(h,34.,68.)))
    rows.append(row)
   surfaceloft(a,'Smallclothes • gaiter '+S,rows,self.lining,weights=W,wrap=True,thick=.002)
  rows=[]
  for h,d in [(73.,54.),(71.,59.),(76.,61.),(87.,62.),(98.,61.),(130.,57.),(143.,53.)]:
   rows.append([V((d*sin(u),-.759*d*cos(u),h+2.11*sin(7.*u)))*.001 for u in np.linspace(0.,tau,57,endpoint=False)])
  ob=surfaceloft(a,'Smallclothes • body',rows,self.lining,bone='Base',wrap=True,thick=.002)
  n=len(rows[0]);a.surface('Smallclothes • seat',np.array(rows[0]+[V((0.,-.011,.067))]),[(n,(i+1)%n,i) for i in range(n)],self.lining,bone='Base')
 def zag(self,u,h,q=0):
  # The right side swags under the palm; the yoke is gathered at the shoulder.
  d=1.-h/222.
  a=u+.21*d+.087*sin(6.53*d+3.*u)+.086*sin(11.*d-.643)*cos(u)
  left=sin(u-.419)
  soft=.69+.25*left
  width=65.3+13.8*d+3.46*sin(10.5*d-.421)+1.9*exp(-((d-.897)/.053)**2)
  depth=51.4+11.*d+7.3*sin(d*3.64+.097)+1.4*sin(21.16*d+1.762)
  shift=-4.7*sin(4.71*d)+2.93*d
  sway=3.44*d*cos(7.881*d+.11)
  b=4.68*sin(7.*a+.421)+2.98*cos(11.*a-.253)+1.646*cos(19.*a+12.8*d)
  b+=-5.11*exp(-((sin(a*4.+.421)/.331)**2))
  b*=.645+soft*d*.81
  # sharp valleys in larger folds, a few bias folds below the armhole
  diagonal=26.53*d+4.18*cos(2.*u-1.46)+5.*u
  b+=sin(diagonal)*(.94+3.29*exp(-((d-.656)/.296)**2))
  b+=.863*cos(2.*diagonal+.883)+1.117*cos(62.68*d+8.*u)*exp(-((d-.901)/.127)**2)
  b*=.85+.159*sin(12.*u+7.23*d)
  b*=.63+.37*step(d,.02,.183)
  b+=q
  z=h+(.75+1.41*d)*sin(5.*u+4.61*d)+1.13*sin(11.*a-d)
  z+=step(d,.732,.972)*(6.4+3.17*cos(7.*u)+2.3*sin(18.*a)+6.87*step(cos(u),.511,.991))
  z+=5.17*step(d,.23,.82)*sin(4.*u-.728)+1.926*step(d,.37,.7)*cos(4.*u)
  # Let the skirts rest on the toes.
  x=(width+b)*sin(u)+sway
  front=step(cos(u),.196,.773)
  ankle=step(d,.683,.94)*front
  t=step(abs(x),7.,24.)*step(abs(x),76.,54.)
  z+=ankle*(4.81+9.88*t+.023*h)
  z+=(3.97*exp(-((x+20.)/10.)**2)+2.33*exp(-((x+38.)/12.)**2))*ankle
  b+=2.43*ankle
  z=max(z,3.414+h*.26)
  return V((sway+(width+b)*sin(u),shift-(depth+b)*cos(u),z))*.001
 def weight(self,h):
  if h>108:return linear_combo('Base','Chest',step(h,111.,187.))
  return linear_combo('Base','Hem',step(h,119.,43.))
 def seam(self,h):
  return .018+.132*sin(h*.024-1.47)+.037*sin(h*.072+.35)+.074*h/218
 def sag(self):
  a=self.a;N=152 if a.lod==0 else 87
  t=np.arange(N)*tau/N;hs=[0.,.77,2.,4.2,*np.linspace(7.,210.,53),214.,216.]
  def sleeve(n,rows,ma,g,rev=False):
   return surfaceloft(a,n,rows,ma,weights=[self.weight(h) for h,r in zip(hs,rows) for p in r],wrap=True,rev=rev,thick=g)
  r=[[self.zag(u,h) for u in t] for h in hs]
  sleeve('Tunic • biased folds',r,self.felt,.0037)
  sleeve('Tunic • lining',[[self.zag(u,h+2.,-5.33) for u in t] for h in hs],self.lining,.001,True)
  # folded overlock
  rows=[]
  hs=[2.,1.,.5,.5,.5,2.,3.51,4.22,5.]
  for h,width,dip in zip(hs,[-5.7,-5.8,-4.3,-2.4,.1,1.31,1.69,1.61,1.2],[.74,.41,-.21,-.76,-.26,-.49,.24,.32,.28]):
   rows.append([self.zag(u,h,width)+Z*(dip+sin(23.*u)*.63+sin(37.*u-.31)*.391)*.001 for u in t])
  sleeve('Tunic • twice turned hem',rows,self.edge,.001)
  loops(a,rows,'Hem',1631,1.44,.085)
  # padded placket with inset seam and piping
  hs=np.r_[.13,.54,.96,np.linspace(2.1,221.,96)]
  rows=[];w=[]
  for h in hs:
   profile=[(-.146,-1.3),(-.133,1.422),(-.119,4.68),(-.098,5.2),(-.088,4.4),(-.07,5.71),(.012,5.43),(.081,6.328),(.089,5.1),(.112,5.58),(.119,4.9),(.123,1.7),(.123,-1.4)]
   rows.append([self.zag(u+self.seam(h),h,q) for u,q in profile])
   w.extend([self.weight(h)]*len(profile))
  surfaceloft(a,'Tunic • storm flap',rows,self.edge,weights=w,thick=.000897)
  for k in [0,1]:
   rows=[];w=[]
   for h in hs:
    rows.append([self.zag(u+self.seam(h)+(-.089 if k==0 else .09),h,5.08+v) for u,v in [(-.012,-.59),(-.009,.292),(.002,.41),(.006,.387),(.008,-.61)]])
    w.extend([self.weight(h)]*len(rows[-1]))
   surfaceloft(a,'Tunic • rolled piping',rows,self.stitch,weights=w)
  # The side seams are lapped with the pile on the outside. Change
  # the allowances where the sleeve is let into the coat.
  for si,S in SIDES:
   def base(h):
    return si*(1.626+.081*sin(h*.042+.612)+.104*sin(h*.0195+.881))+.083
   rows=[];W=[]
   for h in np.linspace(2.,147.,119):
    row=[]
    for q,b0 in [(-.068,-.74),(-.052,1.9),(-.019,2.71),(-.008,2.31),(-.002,1.7),(.012,2.41),(.031,2.71),(.054,1.81),(.069,-.63)]:
     row.append(self.zag(base(h)+q,h,b0+.46*sin(2.*h)))
     W.append(self.weight(h))
    rows.append(row)
   surfaceloft(a,'Tunic • side binding '+S,rows,self.edge,weights=W,thick=.001414)
   # Small heaps of unshorn pile and irregular tabs exposed at the side seam.
   n=63 if a.lod==0 else 33
   rng=random.Random(725-si)
   rows=[];W=[]
   for j in range(n):
    h=4.+109.*j/n
    bias=rng.uniform(.862,1.233)*(.891+.16*sin(.073*h-1.332))
    rows.append([self.zag(base(h)+u,h,d*bias) for u,d in [(-.047,1.3),(-.031,1.91),(-.009,3.2),(.002,3.7),(.019,2.91),(.034,1.74)]])
    W.extend([self.weight(h)]*6)
   surfaceloft(a,'Tunic • seam allowance '+S,rows,self.kin,weights=W,thick=.001416)
   loops(a,rows[:int(n*.71)],'Hem',1521,1.48,.072,False,False)
   loops(a,rows[int(n*.71):],'Base',676,1.28,.069,False,False)
 def fold(self):
  # The upper inside roll cradles the chin. The lip lies higher
  # over the right shoulder, and turns down over the placket.
  a=self.a
  rows=[];t=np.arange(176 if not a.lod else 108)*(tau/(176 if not a.lod else 108))-pi
  profile=[(51.,35.,189.),(66.,51.,185.),(74.,62.,184.),(79.,67.,186.),(82.,69.,193.),(85.,71.,204.),(88.,72.,211.),(87.,72.,217.),(85.,71.,226.),(81.,68.,233.),(73.,62.,237.),(60.,56.,236.),(51.,51.,234.),(43.,44.,231.),(38.,42.,227.),(38.,39.,220.),(39.,37.,210.),(42.,37.,202.),(48.,37.,196.)]
  def hem(u,i):
   W,D,h=profile[i];r=i*.113
   # A notch just beside centre, low beneath the chin
   v=u-.128+.316*(r-.81)
   top=step(i,3.,10.)*step(i,16.,10.)
   e=exp(-((v+.162)/.147)**2)
   b=exp(-((v-.137)/.213)**2)
   centre=step(cos(u),.52,.999)
   h+=3.87*sin(u-.23)-1.988*sin(4.*u+.11)+4.*(1.-cos(u))+.536*sin(13.*u-.85)
   h+=top*(1.67*cos(5.*u+r)-11.75*centre-2.16*e-1.83*centre*cos(7.*r))
   h-=7.84*e
   h+=top*(7.6*exp(-((v+.494)/.353)**2)+3.7*centre)
   h-=3.626*sin(u+.57)*step(i,0.,6.)
   e1=2.7*sin(4.*u-.56+1.11*r)+1.46*sin(9.*u+2.35*r)+.898*sin(16.*u+7.4*r)
   e1-=14.12*e
   e1+=4.53*exp(-((v+.451)/.362)**2)+2.76*b
   e1+=2.18*b+2.8*centre
   e1+=1.37*cos(12.*r+2.*u)
   return V(((W+e1)*sin(u),-6.-(D+e1)*cos(u),h))*.001
  for i in range(len(profile)):rows.append([hem(u,i) for u in t])
  rows.append(rows[0])
  surfaceloft(a,'Coat • turned collar',rows,self.kin,'Chest',wrap=True,subd=2 if not a.lod else 1)
  loops(a,rows[2:-4],'Chest',38217,1.213,.074)
  # inner lining visible around neck as a second, denser layer
  rows=[]
  for j,(d,h) in enumerate([(66.,206.),(64.,216.),(61.,222.),(58.,226.),(51.,227.),(39.,226.),(34.,225.),(33.,222.),(33.,214.)]):
   rows.append([V(((d+sin(6.*u+.37))*sin(u),-8.-(.89*d+1.3*sin(8.*u-.228*j))*cos(u),h+1.87*sin(3.*u+.179)-6.9*cos(u)+1.87*sin(2.*u)))*.001 for u in t])
  surfaceloft(a,'Coat • underside',rows,self.lining,'Chest',wrap=True,thick=.00213)
 def sleeve(self,si,S):
  a=self.a
  along=V((.566,-.668,-.487)).normalized()
  A=Z.cross(along).normalized()
  B=along.cross(A)
  def point(t,d,k,m,kind=False):
   turn=step(k,0.,1.)
   # rotate plane of section from upper arm to forearm
   p=V((d[0],d[1],d[2])) if d else a.j0('Palm.'+S)
   v=t+.37-.71*k+.18*sin(t*3.+3.*k)+.2*si
   b=1.76*sin(v*6.)+1.39*cos(3.*v-.42)+.79*sin(10.*v+6.*k)
   b+=1.34*sin(k*17.3+3.13*sin(t+.6)+1.29)*(.12 if kind else 1.)
   wing=1.72*sin(t*3.+k*3.23)+1.71*sin(t-.27)
   if kind:b*=.356
   p+=((m+b)*cos(t)*A+(m*1.03+b)*sin(t)*B)+along*wing
   p.x*=si
   return p*.001
  t=np.arange(88 if not a.lod else 57)*tau/(88 if not a.lod else 57)
  profile=[(33.,-1.,183.,9.),(42.,0.,183.,25.),(54.,1.,182.,35.),(60.,2.,180.,37.21),(67.,1.,176.,37.66),(74.,1.,172.,36.83),(79.,-1.,168.,34.6),(82.,-2.,164.,33.98),(84.,-5.,162.,35.1),(87.,-7.,159.,36.4),(90.,-9.,157.,34.54),(93.,-13.,154.,32.1),(94.,-15.,153.,32.03),(96.,-17.,151.,32.33),(99.,-20.,149.,34.1),(102.,-23.,147.,34.7),(106.,-26.,144.,32.3),(109.,-29.,143.,31.),(111.,-30.,141.,29.91)]
  rows=[];w=[]
  for i,p in enumerate(profile):
   rows.append([point(u,p,i/len(profile),p[3]) for u in t])
   cb=step(i,0.,5.)
   elb=step(i,7.,16.)
   w.extend([{'Chest':1.-cb,'Arm.'+S:cb*(1.-elb),'Sleeve.'+S:cb*elb}]*len(t))
  surfaceloft(a,'Coat • puffed sleeve '+S,rows,self.felt,weights=w,wrap=True,rev=si<0,thick=.0036)
  rows=[]
  for dx,R0 in [(-19.,30.),(-17.,34.),(-14.,35.),(-9.,35.3),(-3.,35.1),(.42,34.),(2.33,32.),(3.1,28.),(2.43,24.),(.6,21.),(-3.,20.),(-11.,19.),(-19.,16.1),(-23.,8.2),(-25.,6.)]:
   p=V((117.,-39.,137.))+along*dx
   rows.append([point(u,p,.935+dx*.006,R0,True) for u in t])
  surfaceloft(a,'Coat • cuff '+S,rows,[self.kin,self.lining],bone='Sleeve.'+S,wrap=True,rev=si<0,sections=lambda i,j:int(i>=9))
  loops(a,rows[1:10],'Sleeve.'+S,7168,1.13,.074,si<0)
def jacket(a):
 barefoot(a);Coat(a)
