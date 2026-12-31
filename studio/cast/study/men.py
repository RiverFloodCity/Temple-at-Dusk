"""Costume fittings for the two officers. Use the head parts of each of the
two supplied characters. Eyes follow their original centre of rotation.
Only the reaction of the beard to the gorget is unique to one shot."""
from .hinge import *
from .lens import reflect,Graph,basic
from .lid import tracks,split
def live(s,o,name,tint=.8):
 m=o.active_material
 if m.users>1:
  m=m.copy();o.active_material=m
 m.name='Eye   /   '+name+'   /   '+str(o['Part'])
 g=Graph(m.node_tree,False)
 n=basic(m)
 g.set(n,'Roughness',.241)
 g.set(n,'IOR',1.36)
 g.set(n,'Specular IOR Level',.31)
 pigment=n.inputs['Base Color']
 if pigment.links:
  rgb=pigment.links[0].from_socket
  g.set(n,'Base Color',g.tint(rgb,(tint,tint*.99,tint*.96)))
 reflect(g,s,name,n,.0165)
 g.arrange(next(q for q in g.ns if q.type=='OUTPUT_MATERIAL' and q.is_active_output))
def beard(o,rig,pole,control,s):
 a=point(o,pole)
 x,y,z=a.T
 u=abs(x)
 if s.name[:3]=='S06':
  # Height of the sprung rim, measured in the space of the jaw.
  # Lift the combed tip only when bowing past the rim.
  times=np.arange(1,s.frame_end+1)
  val=smooth(times,95.,104.)*smooth(times,114.,105.)
  val=np.power(val,.782)
  bend=smooth(z,-78.,-116.)*smooth(u,56.,26.)*smooth(y,34.,-16.)
  key(o,'Gorget   /   pressure',bend[:,None]*[0.,-.756,11.47],val)
def funnel(o,rig,base,actor):
 p=point(o,base)
 x,y,z=p.T;v=p.copy()
 if actor=='Oren':
  # Stretch the open bottom rim inside the shirt, clear of the chin.
  w=smooth(z,-85.,-121.)
  low=smooth(z,-92.,-132.)
  v[:,2]-=low*51.
  v[:,1]+=low*27.
  v[:,0]*=1.+low*.094
  wt=smooth(z,-83.,-136.)
 else:
  # The supplied Anakin includes four disconnected rings holding the
  # neck on a diagonal. Seat those rings inside the existing high collar.
  seam=np.minimum(1.,smooth(z,-69.,-112.)*smooth(y,-21.,15.))
  radial=x-.179*(np.minimum(y,55.)-12.)
  v[:,0]-=12.*seam
  v[:,1]+=seam*12.
  wt=seam*.37
  assert len(v)==2231
  # Give coincident edges exactly the same binding below the ear.
  eye=np.zeros(len(p))
  for j,indices in enumerate([slice(2031+50*k,2031+50*k+50) for k in range(4)]):
   a=p[indices];lo=a[:,2]
   r=np.clip((-lo-91.)/103.,.0,1.)
   # A progressive rather than planar transition into the hidden part.
   eye[indices]=np.maximum(eye[indices],.14+.16*j+.12*r)
  # Rings share unwelded vertices. Tag every copy by common position.
  q=np.rint(p*1.e2).astype('i')
  _,ix=np.unique(q,axis=0,return_inverse=True);ix=ix.ravel()
  m=np.zeros(len(v))
  np.maximum.at(m,ix,eye)
  heel=m[ix]
  v[:,0]-=heel*16.
  v[:,1]+=heel*41.
  v[:,2]-=heel*47.
  wt=np.clip(wt+.983*heel,0.,1.)
 key(o,'Fit   /   below collar',v-p)
 drift(o,rig,wt)
def lids(o,pole,control,label):
 p=point(o,pole)
 x,y,z=p.T
 obi=label=='Oren'
 u=np.abs(x)
 lo=-1.62 if obi else -.842
 span=smooth(u,16.7,22.)*smooth(u,50.53,45.41)*smooth(y,-3.,-10.)*smooth(y,-32.,-21.)
 up=smooth(z,-1.8,1.)*smooth(z,12.34,6.34)
 down=smooth(z,-2.,-4.)*smooth(z,-13.32,-6.07)
 seam=-3.03+.0064*(u-33.)**2
 blink=(seam-.561-z)*up+(seam+.353-z)*down
 extra=span*blink
 deep=smooth(y,-20.,-7.)
 out=np.c_[np.zeros(len(p)),np.minimum(0.,-1.15*span*(up+down)*(1.-deep*.48)),extra]
 arc=np.c_[np.zeros(len(p)),-np.minimum(2.7,(extra**2)/(8.*16.3)),np.zeros(len(p))]
 w=control.get('blink',np.array([]))
 key(o,'Lid   /   touch',out,w)
 key(o,'Lid   /   round the globe',arc,split(w))
 if control:
  lower=np.c_[.11*np.sign(x),-.5*np.ones_like(x),1.94*np.ones_like(x)]
  key(o,'Lid   /   listen',lower*(span*down)[:,None],control['squint']*(1.-w))
def salute(s,ob,rig,pole,setting):
 f=ob[11]
 motion=tracks(s,s.objects['Oren • Head / Oren'])
 eye=ob[6]
 factor=.905/.911
 role='Oren'
 signs=(('L',(31.311,-2.25,.312)),('R',(-31.272,-1.999,.312)))
 for side,pos in signs:
  orient=ring(rig,pole,f,side,Vector(pos)*factor,(0.,1.65),(0.,0.))
  xx=point(eye,pole)[:,0]
  ids=np.where(xx>0. if side=='L' else xx<0.)[0]
  assert len(ids)==3401
  meshhook(eye,*orient,'Eyes   /   '+side,ids=ids)
 live(s,eye,role,.772)
 funnel(f,rig,pole,role)
 lids(f,pole,motion,role)
 beard(ob[7],rig,pole,motion,s)
 if motion:
  # A measured opening of the jaw and a small tug at one corner. Carry
  # the beard and moustache with the same offsets as the skin of the jaw.
  for part in (11,7):
   o=ob[part];a=point(o,pole);x,y,z=a.T;u=abs(x)
   jaw=smooth(z,-65.4,-71.)*smooth(y,53.,-17.)*smooth(u,57.,24.)
   lip=np.exp(-((u-24.)/12.)**2-((z+67.)/6.97)**2)*smooth(y,0.,-23.)
   delta=np.c_[np.zeros_like(z),1.09*jaw,-8.707*jaw]
   key(o,'Speaking   /   release',delta,motion['part'])
   corner=np.c_[np.sign(x)*2.63,.71*np.ones_like(x),4.2+.64*np.tanh(x*.143)]
   key(o,'Listening   /   answer',corner*lip[:,None],motion['smile'])
  for part in (14,11):
   o=ob[part];a=point(o,pole);x,y,z=a.T;u=abs(x)
   w=np.ones(len(x)) if part==14 else smooth(z,6.7,12.27)*smooth(z,38.,22.)*smooth(y,4.,-13.)
   lead=.5+.5*np.tanh(x*.046)
   dz=3.1+3.2*lead-.072*(u-35.)
   key(o,'Brow   /   query',np.c_[x*-.009,dz*-.048,dz]*w[:,None],motion['brow'])
def sky(s,ob,rig,pole,setting):
 f=ob[5];motion=tracks(s,s.objects['Eran • Head / Eran'])
 for ix,gleam,side,pos in [(2,1,'R',(-33.19,.075,-.011)),(3,0,'L',(32.961,.067,-.017))]:
  ball=ring(rig,pole,f,side,Vector(pos),(-6.78,-1.42),(0.,0.))
  whole(ball,ob[ix]);whole(ball,ob[gleam])
  live(s,ob[ix],'Eran',1.141)
 funnel(f,rig,pole,'Eran')
 lids(f,pole,motion,'Eran')
 if motion:
  # His shared controls are retained on the author's face and eyebrows.
  # Never update the basis from a driven state.
  ms=motion['smile'];bl=motion['blink'];t=motion['part']
  performances={1:t*.228,15:motion['brow']*.417,14:motion['squint']*.193*(1.-bl),19:motion['lip']*.124,20:motion['lip']*.133,21:ms*.253,22:ms*.748}
  for i in (5,6):
   keys=ob[i].data.shape_keys.key_blocks
   for number,v in performances.items():
    curve(keys['Expression_%02d'%number],v)

