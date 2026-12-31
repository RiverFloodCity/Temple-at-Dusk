"""Hair design. Row of hand drawn guides (millimetres from the eyes),
transported width and depth, interpolated tufts, sub-clumps and escape hairs."""
from cast.groom import *
def ease(a,lo=0.,hi=1.):
 t=np.clip((a-lo)/(hi-lo),0.,1.)
 return t*t*(3.-2.*t)
def cat(x,v):
 k=v.shape[1];x=np.broadcast_to(x*(k-1),(len(v),x.shape[1]))
 j=np.clip(np.floor(x).astype(int),0,k-2)
 i=np.arange(len(v))[:,None];t=(x-j)[...,None]
 p,q,r,s=[v[i,np.clip(j+u,0,k-1)] for u in (-1,0,1,2)]
 return q+.5*t*((r-p)+t*(2*p-5*q+4*r-s+t*(-p+3*q-3*r+s)))
def brush(c):
 a=c.a
 c.tilt=V((0.,0.,a.j0('eye.L').z))
 if a.edition in (2,14):
  auburn(c);jaw(c)
 else:
  chestnut(c)
def ribbon(c,n,controls,tag,depth=4.,width=6.,curl=1.,fluff=1.,stray=1.,k=24,modify=None,root=True):
 """Lay irregular groups across a drawn surface. Roots are planted on the cranium."""
 R=c.R
 count,hairs=(max(5,round(n*.78)),27) if c.small else (n,73)
 k=k-4 if c.small else k
 x=np.arange(count)
 u=(x+R.uniform(.035,.965,count))/count
 # sample along the surface of a lock
 ctrl=np.array(controls,dtype='f')
 u=np.tile(u[:,None],(1,ctrl.shape[1])).reshape(-1,1)
 A=np.broadcast_to(ctrl.transpose((1,0,2)),(count,ctrl.shape[1],ctrl.shape[0],3))
 centres=cat(u,A.reshape((-1,ctrl.shape[0],3))).reshape(count,ctrl.shape[1],3)
 s=np.linspace(0.,1.,k)[None,:,None];w=s[:,:,0]
 # Each main part takes a slightly different route on the way home.
 noise=R.standard_normal(centres.shape)
 centres+=noise*np.array([2.4,2.72,2.37])*fluff
 def clump(mean=0.,dev=1.):return np.repeat(R.normal(mean,dev,(count,1,1)),hairs,axis=0)
 def strokes():return R.standard_normal((count*hairs,1,1))
 def wild():return R.random((count*hairs,1,1))
 guides=cat(w,centres)
 g=np.gradient(guides,axis=0)
 if modify is not None:guides=modify(guides,w)
 tangent=unit(np.gradient(guides,axis=1))
 N=unit(np.cross(tangent,g))
 L=unit(np.cross(N,tangent))
 # parallel transport through the ends of curling guides
 for j in range(1,k):
  sign=np.where((L[:,j-1]*L[:,j]).sum(-1,keepdims=True)<0.,-1.,1.)
  L[:,j]*=sign;N[:,j]*=sign
 def split(x):return np.repeat(x,hairs,axis=0)
 T,N,L=map(split,(tangent,N,L))
 gust=wild()**17
 pt=split(guides)
 q=clump(0.,2.8)+strokes()*.184
 h=clump(0.,2.72)
 r=np.sqrt(wild());ang=wild()*tau
 # the tips part gently, without becoming identical needles
 bend=(.92+.09*clump())*np.sin((7.71+.346*clump())*s+q)*curl
 wiggle=(1.31+.377*clump())*np.sin(s*9.6+h)*curl
 fly=gust*s*stray
 layer=(1.-.561*ease(s,.38,.94))*(.83+.18*clump())*(.86+1.42*fly)
 path=pt+L*(width*layer*r*np.sin(ang)+bend)+N*(depth*r*layer*np.cos(ang)+wiggle)
 path+=T*(s*s*(2.51*strokes()+3.24*clump())+strokes()*.482)
 wave=R.normal(0.,1.,(hairs*count,1,3))
 path+=fluff*s*(.61+.226*strokes()+1.9*fly)*np.sin(s*(10.7+.88*strokes())+h+wave)
 path+=fly*R.normal(0.,4.,(hairs*count,1,3))
 p=.001*path+np.asarray(c.tilt)
 if root:
  d=unit(p-c.cm)
  cap=c.place(d,c.H*(-.00091-.00237*(1.-ease(w,.0,.28))))
  rad=np.sum((p-cap)*d,axis=-1,keepdims=True)
  mass=ease(d[:,:,2:],-.28,.07)
  # strands can sink into the undercoat at the ends
  p+=d*np.maximum(0.,-rad)*(1.-ease(s,.79,1.))*mass
  p=mixn(cap,p,ease(s,0.,.194))
 c.filaments(tag,p,.927,.822)
 if c.a.edition==3 and 'sidelight' in sc().get('Variant','').split('+'):
  from atelier.sidelight import fray
  fray(c,tag,p,count,hairs)
def auburn(c):
 # A low break at the left temple. The broad side rises in a sharp wave at
 # the widow's peak, then relaxes into two layers above the right ear.
 ribbon(c,88,[
 [(38,-140,54),(24,-157,61),(-6,-165,72),(-47,-158,69),(-70,-138,49),(-78,-111,22),(-74,-85,9)],
 [(34,-131,69),(19,-153,82),(-17,-157,94),(-53,-143,83),(-76,-126,65),(-85,-89,43),(-80,-57,25)],
 [(27,-106,95),(9,-126,116),(-31,-127,116),(-66,-110,92),(-87,-80,68),(-92,-45,36),(-84,-16,19)],
 [(24,-60,108),(8,-85,125),(-35,-98,125),(-69,-76,99),(-81,-32,68),(-82,-11,33),(-76,8,13)],
 [(19,-42,109),(-3,-47,122),(-31,-45,117),(-58,-32,98),(-76,-8,64),(-76,1,38),(-72,27,5)]],
 'Wave • above the right brow',7.,6.8,1.28)
 ribbon(c,61,[
 [(35,-143,55),(55,-137,53),(76,-119,43),(80,-91,24),(78,-63,11),(75,-44,5)],
 [(28,-126,76),(58,-117,78),(82,-89,69),(91,-54,36),(87,-15,17),(73,12,7)],
 [(31,-79,100),(54,-75,107),(77,-45,85),(88,-20,52),(77,8,18),(63,35,-11)],
 [(29,-38,98),(50,-33,109),(66,-11,97),(76,7,65),(60,35,21),(47,40,-15)]],
 'Wave • left temple',5.5,6.1,1.1)
 for sign in (-1,1):
  def at_back(g,w):
   g[:,:,0]*=sign;return g
  ribbon(c,67,[
   [(-8,-79,110),(-4,-51,124),(0,6,110),(7,49,74),(12,63,24),(4,65,-22),(-8,48,-58)],
   [(36,-61,102),(38,-31,109),(42,8,94),(51,33,63),(44,52,20),(35,55,-27),(27,41,-72)],
   [(70,-64,61),(77,-34,66),(81,-8,49),(74,20,26),(70,29,-7),(67,30,-32),(53,23,-65)],
   [(77,-44,28),(83,-25,28),(82,-8,14),(78,3,-3),(78,9,-19),(71,18,-40),(66,16,-57)]],
   'Nape • cropped ends',5.2,6.4,1.27,1.14,modify=at_back)
 for s in (-1,1):
  def soft(g,w):
   g[:,:,0]=27.+(.998 if s==-1 else -.619)*(g[:,:,0]-29.)
   g[:,:,1]+=np.where(g[:,:,0]>37.,(g[:,:,0]-37.)*.778,0.)
   g[:,:,2]+=(.0 if s==-1 else 2.2)*w+np.cos(np.arange(len(g))*.718)[:,None]*1.217
   return g
  # Irregular underlayer at the part, brushed smoothly into the temple
  ribbon(c,49,[
   [(31,-140,60),(30,-149,60),(17,-155,61),(-4,-161,58),(-31,-154,59),(-45,-136,63)],
   [(33,-141,69),(29,-149,73),(21,-153,76),(-1,-157,79),(-24,-151,78),(-39,-138,79)],
   [(29,-114,85),(26,-135,94),(18,-142,94),(-11,-143,94),(-32,-125,96),(-49,-115,88)]],
   'Single part • soft roots',3.6,4.73,1.02,1.144,1.13,16,modify=soft)
  # stray side burns following the notch in front of the ear
  def cheek(g,w):
   g[:,:,0]*=s
   return g
  ribbon(c,13,[[(66,-101,41),(68,-112,27),(69,-104,12),(72,-91,-6),(72,-86,-19)],
               [(72,-81,37),(74,-87,26),(75,-85,13),(74,-81,-2),(72,-81,-13)]],
         'Soft landing • temple',2.42,3.16,.536,.791,.84,13,modify=cheek)
def chestnut(c):
 # Plait-like masses organised in three connected waves. Part on the right.
 ribbon(c,94,[
 [(-32,-149,64),(-14,-163,69),(15,-173,61),(49,-158,43),(72,-131,32),(85,-110,23),(84,-85,-4),(74,-71,-34)],
 [(-30,-139,77),(-3,-164,95),(37,-165,87),(66,-143,63),(84,-119,49),(91,-87,29),(89,-60,-5),(91,-48,-31)],
 [(-20,-120,95),(11,-148,117),(52,-136,105),(75,-108,81),(95,-82,67),(103,-54,46),(95,-23,12),(86,-13,-9)],
 [(-17,-89,107),(3,-122,129),(41,-116,130),(81,-95,109),(94,-56,80),(100,-22,49),(89,8,23),(91,11,7)],
 [(-9,-67,116),(3,-87,136),(38,-76,135),(77,-51,111),(93,-24,85),(90,13,38),(84,24,19),(75,31,8)]],
 'Swell • left brow',7.7,8.3,1.51,1.09,1.391,31)
 ribbon(c,61,[
 [(-36,-148,49),(-49,-149,66),(-73,-143,63),(-83,-116,35),(-81,-94,11),(-83,-86,-17),(-97,-72,-35)],
 [(-41,-130,82),(-54,-134,93),(-83,-115,79),(-93,-84,53),(-101,-69,28),(-92,-52,-4),(-88,-38,-33)],
 [(-31,-102,105),(-59,-113,111),(-91,-90,98),(-107,-63,65),(-109,-34,37),(-92,-15,6),(-95,1,-26)],
 [(-28,-65,116),(-50,-77,121),(-80,-53,107),(-101,-26,78),(-102,2,43),(-91,3,9),(-81,32,-22)]],
 'Swell • right brow',6.5,7.4,1.72,1.19,1.63,29)
 for side in (-1,1):
  def part(g,w):
   g[:,:,0]*=side
   return g
  def curl(g,w):
   x=np.linspace(0.,pi*4.13,len(g))[:,None]
   a=18.*w+x+np.sin(x*3.)
   s0=np.sin(w*2.56)
   g[:,:,0]=(g[:,:,0]+6.9*s0*np.cos(a)+2.87*np.cos(37*w+x))*side
   g[:,:,1]+=7.12*s0*np.sin(a)
   g[:,:,2]+=4.83*s0*np.cos(a-.41)+3.73*side+3.42*np.cos(x+side*.788)*w**2
   g[:,:,1]+=(6+4*side)*w+np.sin(x)*s0*4.
   g[:,:,0]*=1.-.037*w
   return g
  ribbon(c,81,[
   [(-7,-85,108),(-3,-42,139),(7,18,119),(15,61,85),(2,79,34),(-7,68,-23),(-5,65,-69),(-13,74,-107)],
   [(24,-69,109),(32,-39,131),(43,19,111),(56,47,76),(57,61,30),(52,56,-18),(63,51,-56),(54,66,-87)],
   [(47,-73,98),(66,-50,117),(84,-11,90),(86,21,49),(80,37,6),(85,36,-41),(92,29,-69),(85,17,-95)],
   [(69,-83,71),(90,-58,88),(98,-18,70),(106,-2,33),(99,2,-5),(95,-11,-48),(106,-17,-81),(92,-13,-101)]],
   'Loose comb • crown',10.,9.6,2.66,1.49,1.3,34,modify=curl)
  ribbon(c,89,[
   [(-9,38,40),(-4,71,7),(3,76,-25),(16,65,-67),(12,58,-107),(8,65,-134),(2,57,-154)],
   [(44,3,31),(46,61,1),(56,57,-38),(51,54,-77),(55,37,-111),(65,53,-135),(71,63,-142)],
   [(73,-8,27),(77,22,-13),(82,23,-44),(83,9,-81),(80,12,-108),(93,30,-137),(81,43,-156)],
   [(79,-26,23),(99,-23,-7),(95,-28,-41),(89,-30,-74),(98,-14,-99),(108,-29,-124),(93,-38,-142)],
   [(76,-61,7),(93,-60,-12),(91,-65,-40),(82,-77,-67),(86,-71,-93),(99,-73,-110),(103,-81,-98)]],
   'Loose comb • neck',9.7,10.,2.36,1.85,1.99,32,modify=curl)
 ribbon(c,11,[
 [(-43,-135,71),(-25,-164,85),(4,-174,61),(31,-165,40),(35,-164,19),(52,-146,9)],
 [(-37,-130,88),(-16,-161,86),(23,-175,79),(43,-161,51),(49,-157,34),(65,-136,23)]],
 'Falling wave • double tip',3.5,3.9,.76,.73,1.17,23)
 parted(c)



def scatter(c,n,low,high,deep):
 R=c.R
 face=c.a.skin_surface.data;face.calc_loop_triangles()
 v=(np.array([tuple(v.co) for v in face.vertices])-np.array(c.tilt))*1000.
 f=np.array([list(q.vertices) for q in face.loop_triangles])
 tri=v[f];x,y,z=tri.mean(1).T
 tri=tri[(y<deep)&(z>low)&(z<high)]
 normal=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])
 w=np.linalg.norm(normal,axis=1)
 i=R.choice(len(w),n if not c.small else int(n*.35),p=w/w.sum())
 u=R.random((len(i),2))
 u=np.where((u.sum(1)>1.)[:,None],1.-u,u)
 return np.einsum('nki,nk->ni',tri[i],np.c_[u,1-u.sum(1)]),unit(normal[i])
def jaw(c):
 p,N=scatter(c,94521,-127,7,-64)
 R=c.R
 x,y,z=p.T;r=abs(x)
 # Repeat the angle of the cheek bone. Let the beard join the narrow 
 # sideburn between two and three centimetres forward of the helix.
 v=np.arctan2(r,np.maximum(-y-51.,1.))
 jitter=R.normal(0.,2.836,len(r))+.67*np.cos(z*.276-r*.592)
 upper=np.interp(v,[0.,.09,.143,.199,.275,.419,.636,.864,.971,1.035,1.097,1.184,1.32],[-85.1,-87.3,-93.,-84.7,-71.,-60.,-49.,-34.,-21.,-4.,7.,3.,-11.])
 upper+=.77*np.sin(4.83*v+.7)
 base=-128.58+26.11*ease(r,8.,58.)+19.46*ease(y,-119.,-68.)
 ok=(z<upper+jitter)&(z>base+.628*jitter)&(v<1.232+jitter*.009)&(N[:,2]<.633)
 ok&=(y< -78+jitter*.84)&(y< -112.+.643*r+jitter)
 m=(r<26.53+jitter*.681)&(y< -145.)&(y>-172.)&(z<(-54.83-3.17*ease(r,4.,11.)+.46*jitter))&(z> -63.71-7.682*ease(r,5.,24.)+.58*jitter)
 ok=(ok|m)&(N[:,1]<.232)
 p,N,m=p[ok],N[ok],m[ok]
 x,y,z=p.T;r=abs(x);a=np.sign(x)
 def noise():return R.normal(0.,1.,len(p))
 def rain():return R.random(len(p))
 t=np.linspace(0,1,13 if not c.small else 10)[None,:]
 seed=rain();fall=rain()**23
 # Cut against a faint convex line rising to the hinge of the jaw.
 texture=1.113*np.cos(r*.541-.127*z)+.961*np.sin(.236*z-.213*x)
 bound=132.8-.0106*x*x+texture+z
 length=np.maximum(4.33,np.minimum(bound,21.9-.00343*r*r+4.6*seed))
 length=np.where(m,5.94+5.31*ease(r,5.,21.)+.961*noise(),length)
 length*=.668+.339*rain()+.164*fall
 length*=np.where(m,1.,.372+.613*ease(upper[ok]-z,-4.,12.))
 bend=np.sin(t*8.12+.224*x[:,None]-.081*z[:,None])*t
 ridge=np.sin(t*13.33+noise()[:,None]*pi)*t
 out=(2.011+1.26*seed+1.61*fall+1.022*ease(-z,55.,99.))*np.where(m,.844,.66+.45*ease(upper[ok]-z,-3.,16.))
 mass=np.where(m,.44,1.)[:,None]
 at=-.57+out[:,None]*np.sin(t*2.176)+mass*(.911*bend+.54*ridge)
 vec=np.stack((np.where(m,.788*a,-.203*a)+.137*noise()+.071*np.cos(z*.38-.921*x),
               np.where(m,-.046,.026+.459*ease(r,16.,54.))+.0661*noise(),-1.+.037*noise()),-1)
 v=p[:,None,:]+at[:,:,None]*N[:,None,:]+(length[:,None]*t)[:,:,None]*vec[:,None,:]
 v[:,:,0]+=.641*bend+.45*ridge+(.24+.712*fall[:,None])*np.sin(t*5.66+noise()[:,None])*t
 v[:,:,1]+=.652*bend+.378*ridge+.66*t*noise()[:,None]
 v[:,:,2]+=.39*ridge
 v[:,:,0]*=1.-.112*ease(-v[:,:,2],95.,133.)
 v[:,:,2]+=2.846*ease(-v[:,:,2],104.,140.)*ease(np.abs(v[:,:,0]),27.,65.)
 v+=t[:,:,None]*fall[:,None,None]*R.normal(0.,1.882,(len(p),1,3))
 brown=.61*noise()+.32*np.sin(.221*x+.117*z)+.19*np.sin(.427*x+.017*z)+.077*np.sign(x)
 cen=np.abs(x)<24.5
 print('WHISKERS',len(p),'upper lip',m.sum(),flush=True)
 keep=c.g
 for tag,idx in [('Copper',m),('Temples',~m&~cen),('Under lip',~m&cen)]:
  for j,(color,sel) in enumerate([('#4a2817',brown<.084),('#5d331b',(brown>=.084)&(brown<1.237)),('#70462f',brown>=1.237)]):
   part=sel&idx
   if not np.any(part):continue
   from dataclasses import replace
   import types
   a=types.SimpleNamespace(part=replace(c.a.part,dye=color),name='Tailor')
   c.g=keratin(a,.031 if tag=='Temples' else .011)
   c.filaments('Beard • '+tag+' • '+str(j+1),v[part]*.001+np.array(c.tilt),1.14 if tag=='Copper' else .911,.962)
 c.g=keep


def parted(c):
 # The inner short hairs fall forwards. Some longer strokes peel away
 # into the wave on the left. A much smaller fringe crosses the right.
 ribbon(c,54,[
  [(-32,-149,62),(-25,-156,67),(-9,-163,64),(9,-170,59),(35,-166,50),(65,-146,38),(72,-111,26)],
  [(-35,-135,88),(-26,-157,87),(-11,-167,86),(12,-172,70),(39,-161,61),(68,-138,48),(74,-103,39)],
  [(-28,-111,103),(-21,-144,106),(-3,-160,102),(18,-157,97),(43,-154,83),(61,-131,65),(79,-96,57)]],
 'Flame • forehead',6.1,6.4,.774,1.17,1.321,24)
 ribbon(c,32,[
  [(-35,-142,64),(-46,-146,65),(-64,-139,54),(-76,-121,44),(-78,-97,21),(-84,-72,-11)],
  [(-34,-137,75),(-48,-144,81),(-67,-141,73),(-81,-111,49),(-88,-89,21),(-92,-69,-17)],
  [(-31,-120,95),(-51,-138,98),(-70,-129,94),(-92,-108,61),(-97,-76,40),(-91,-56,-3)]],
 'Flame • temple',4.8,4.75,.711,1.287,1.6,21)

