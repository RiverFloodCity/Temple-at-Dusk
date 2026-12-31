"""Aayla. Adapted guidance curves from the supplied Nyxxakai mesh (#014).
See assets/cast/Estuary.json, prep/estuary.py. New sections, deformation,
surface colouring and headdress, in the production rig's bind coordinates."""
from atelier.cutter import *
from atelier.ease import sf

def indigo(a,g,p,diff,rough,bump,soft,warm,frac):
 e=a.j0('eye.L')
 x,y,z=g.xyz(g.vec('MULTIPLY',g.vec('SUBTRACT',p,(0.,e.y,e.z)),(1000.,)*3))
 u=g.val('ABSOLUTE',x)
 value=g.wire(g.node('RGBToBW'),diff)
 sat=g.map(value,.04,.582,.46,1.12)
 lum=g.tint('#2f74b5',g.mul(sat,g.madd(warm,.224,.877),g.madd(soft,.366,.833)))
 harmony=g.map(soft,.25,.727,0.,.576)
 hue=g.mix(lum,g.tint('#357da8',g.madd(sat,.791,.163)),harmony)
 flush,sheen,cool=g.xyz(g.node('Attribute',attribute_name='complexion').outputs['Vector'])
 hue=g.mix(hue,g.tint(hue,(1.49,.778,1.012)),g.mul(flush,.938,cl=True))
 hue=g.mix(hue,g.tint(hue,(.566,.541,.798)),g.mul(cool,1.25,cl=True))
 # Violet at the waterline, warmth in the vermilion, narrow dark lashes.
 front=g.mul(g.map(y,32.,6.,0.,1.),g.map(z,-132.,-107.,0.,1.))
 d=g.val('ABSOLUTE',g.add(u,-e.x*1000))
 wing=g.mul(g.map(u,7,17,0.,1.),g.map(u,53.,37.,0.,1.))
 offset=g.add(z,g.madd(u,-.109,3.34),g.madd(soft,.986,-.49))
 lid=g.mul(front,wing,g.map(offset,-6.,4.,0.,.814),g.map(offset,18.,9.,0.,1.))
 hue=g.mix(hue,g.tint(hue,(.459,.298,.563)),lid)
 height=500.*(a.j1('oris05').z+a.j1('oris01').z-2*e.z)
 # The bow loses pigment on the outer edge. Press the lower contour
 # into two arcs and let the corners dissolve into the cheek.
 dz=g.add(z,-height,g.mul(-.00242,u,u),g.madd(warm,1.03,-.557))
 bow=g.add(g.map(u,.41,6.2,5.12,6.94),g.map(u,6.,20.3,0.,-4.12),g.mul(-.0046,u,u))
 hollow=g.add(-8.96,g.mul(.01561,u,u),g.map(u,2.,9.,.72,.0))
 upper=g.map(g.val('SUBTRACT',dz,bow),1.99,-1.28,0.,1.)
 lower=g.map(g.val('SUBTRACT',dz,hollow),-1.97,1.69,0.,1.)
 lip=g.mul(front,upper,lower,g.map(u,24.,19.,0.,1.),g.map(y,-9.,-22.,0.,1.))
 stain=g.mix('#432954','#623d64',g.map(dz,1.,-6.45,0.,1.))
 hue=g.mix(hue,g.tint(stain,g.madd(value,1.81,.293)),lip)
 haze=g.add(g.mul(.548,frac),g.mul(.517,warm),g.mul(.194,soft))
 freck=g.map(haze,.735,.838,0.,.486)
 hue=g.mix(hue,g.tint(hue,(.461,.447,.675)),freck)
 rough=g.add(rough,g.mul(lip,-.049),g.mul(lid,.065))
 return hue,rough,g.bump(freck,.00013,.435,bump,True)

def guide(a):
 data=json.loads((AS/'cast/Estuary.json').read_text())
 a.root['Head tail measurements']='Nyxxakai · CC BY 4.0 · supplied #014 · adapted from skin weights'
 a.root['Artist URL']=data['url']
 org=V((0.,a.j0('eye.L').y,a.j0('eye.L').z))
 routes={}
 for s,S in SIDES:
  c=np.array(data['controls'][S])
  # Fit the wider design to the human cranium and drop the last joint
  # below the shoulder. The two extremities are deliberately off-axis.
  c[:,0]*=.846
  c[:,1]+=-6.31
  c[:,2]*=.932
  c[:,2]-=11.*sf(c[:,2],-84.,-173.)
  c[-3:,0]+=(-5.+8*s,6.-2*s,10.+2*s)
  c[-3:,1]+=(-7.,-4.,21.+4.*s)
  c[-3:,2]-=(1.,16.,42.-27.*s)
  c[0]+=[-7.6*s,.0,-.5]
  c[1]+=[-7.8*s,-1.8,-10.]
  c=np.vstack(([18*s,58.,54.],[33*s,77.,66.],c,c[-1]+[6.,16.,-16.]))
  routes[S]=[org+V(u)*.001 for u in c]
 a.rills=routes
def name(S,i):return 'Lekku '+S+' / %02d'%i
def crest(a,bn):
 guide(a)
 for s,S in SIDES:
  for i in range(2,12):
   bn(name(S,i),a.rills[S][i],a.rills[S][i+1],name(S,i-1) if i>2 else 'Head')
def settle(a,D,rot,base):
 # Keep the first two sections rigid in the skull. From the shoulder down
 # let gravity and chest rotation take over, without scaling any segment.
 for s,S in SIDES:
  p=D['Head']@a.rills[S][2]
  for i in range(2,12):
   q=a.rills[S][i]
   mix=step(i,3.2,8.7)*.954
   r=rot.slerp(base,mix)
   node=name(S,i)
   D[node]=about(q,p,r)
   p=D[node]@a.rills[S][i+1]

def catmull(c,t):
 t=max(0,min(t,len(c)-1.000001))
 i=int(t);u=t-i
 p,q,r,v=c[max(i-1,0)],c[i],c[i+1],c[min(i+2,len(c)-1)]
 return .5*(2*q+(r-p)*u+(2*p-5*q+4*r-v)*u*u+(-p+3*q-3*r+v)*u**3)
def dressing(a):
 ma=a.skin_surface.data.materials[0]
 for side,S in SIDES:lekku(a,side,S,ma)
 a.cone=surface('Estuary • ear cone','#498ab7',.393,.008,repeat=.111,bump=.000069,locked=True)
 fillet(a)
def lekku(a,s,S,ma):
 c=a.rills[S]
 rx=[31.,43.,50.,51.,48.,44.,39.7,36.4,33.4,27.1,19.5,9.73,.41]
 ry=[28.,40.,48.,50.,47.,45.,39.2,35.7,32.7,26.2,19.73,10.8,.4]
 def frame(t):
  p=catmull(c,t)
  d=(catmull(c,t+.031)-catmull(c,t-.031)).normalized()
  v=d.cross(X).normalized();u=v.cross(d)
  return p,u,v,d
 def sample(t,q,layer=0):
  p,u,v,d=frame(t)
  r=catmull(rx,t);w=catmull(ry,t)
  h=(.827*sin(q*3+t*.9)+.492*sin(q*5-.57*t)+.28*sin(16*q+t*2.38))*step(t,11.92,10.35)
  x=r+h+layer;y=w+h+layer
  return p+u*(x*cos(q)*.001)+v*(y*sin(q)*.001)
 def W(t):
  i=int(t+.5)
  if i<2:return {'Head':1.}
  if i>11:return {name(S,11):1.}
  return linear_combo('Head' if i==2 else name(S,i-1),name(S,i),step(t,i-.5,i+.5))
 n=66 if not a.lod else 38
 rows=[];wts=[]
 for t in np.linspace(0.,12.,138 if not a.lod else 82):
  row=[]
  for q in np.linspace(0.,tau,n,endpoint=False):
   row.append(sample(t,q))
   wts.append(W(t))
  rows.append(row)
 ob=surfaceloft(a,'Paired tails '+S,rows,ma,weights=wts,wrap=True)
 vs=np.array(rows).reshape(-1,3)
 attr(ob,'epidermis','FLOAT_VECTOR','POINT',vs)
 # Helical bridle. Twin crossing diagonal bands, then a single
 # narrower binding below, independent of the painterly detail.
 for model,t0,wt0,count in [(0,4.74,.56,1),(1,7.34,.328,2),(2,9.73,.399,1)]:
  for ix in range(count):
   rows=[];wts=[]
   for v in [0,.017,.054,.104,.163,.367,.671,.896,.941,.98,1.]:
    row=[]
    for q in np.linspace(0.,tau,96,endpoint=False):
     shift=.179 if model==0 else .024 if model==2 else .606*(-1)**ix*s
     t=t0+(v-.5)*wt0+shift*sin(q+.81*s)
     row.append(sample(t,q,1.71+ix*2.18+.49*sin(v*pi)+.41*cos(v*4*pi)))
     wts.append(W(t))
    rows.append(row)
   surfaceloft(a,'Bridle '+S,rows,[a.strap,a.trim],weights=wts,wrap=True,thick=.0023,sections=lambda i,j:int(i in (1,8)))


def fillet(a):
 from mathutils.bvhtree import BVHTree
 eye=a.j0('eye.L').z
 org=V((0.,-.053,eye))
 head=a.skin_surface.data
 tree=BVHTree.FromPolygons([q.co for q in head.vertices],[list(p.vertices) for p in head.polygons])
 N=168;theta=np.linspace(0,tau,N,endpoint=False)
 def height(t,v):
  return .02445+.0163*cos(t)+.0028*cos(2*t)+v*(.043+.00119*cos(t*2))-.00612*abs(sin(t))**7+.00218*cos(t*3+.794+v)
 def run(t,v):
  z=height(t,v)
  direction=V((sin(t),-cos(t),0.))
  _,_,_,dst=tree.ray_cast(org+Z*z,direction,.144)
  return dst if dst and dst>.047 else .076
 ys=np.linspace(-.08,1.13,25)
 sample=np.array([[run(t,v) for t in theta] for v in ys])
 for _ in range(11):
  sample=(sample*3+np.roll(sample,1,1)+np.roll(sample,-1,1)+np.r_[sample[0:1],sample[:-1]]+np.r_[sample[1:],sample[-1:]])/7.
 def brim(t,v,d=0.):
  k=(t%tau)*N/tau;i=int(k);j=(i+1)%N;i%=N
  r=lerp(np.interp(v,ys,sample[:,i]),np.interp(v,ys,sample[:,j]),k-int(k))
  # The brow wrap clears the temples and narrows under the two lobes.
  top=org+Z*height(t,v)
  edge=.00359+.00069*sin(16.81*v+sin(7.*t))+.00059*cos(23*t-v*7)
  return top+V((sin(t),-cos(t),0.))*(r+d+edge)
 rows=[[brim(t,v) for t in theta] for v in [0,.011,.022,.041,.053,.102,.178,.221,.306,.401,.475,.521,.631,.694,.741,.798,.861,.928,.967,.98,.99,1.]]
 surfaceloft(a,'Headband • tanned suede',rows,[a.strap,a.trim],bone='Head',wrap=True,thick=.0046,sections=lambda i,j:int(i in (1,18)))
 g=a.group('Brow • three cords')
 for idx,(v,d,w,ma) in enumerate([(.011,.00116,.00187,a.trim),(.17,.0019,.0039,a.coat),(.489,.00224,.00412,a.trim),(.807,.0019,.00384,a.coat),(.996,.00111,.00169,a.trim)]):
  path=[]
  for t in theta:
   warp=v+(.056*sin(4*t-.74)+.0231*cos(7*t-2*v))*sin(v*pi)
   path.append(brim(t,warp,d))
  g.rope(path,w,ma,10,loop=True)
  if idx in (0,4):
   for i,p in enumerate(path):
    q=path[(i+1)%N];U=V((sin(theta[i]),-cos(theta[i]),0.))
    g.rod(p+U*.00184,p.lerp(q,.664)+U*.00184,.000377,a.braid,5)
 applied(a,g,'Head')
 g=a.group('Temple clasps • hand cut',.000273)
 for si,S in SIDES:
  # Dark wraps loop over the cranium from the front edge around the
  # insertion of each tail, giving support to the outer brow straps.
  rows=[]
  for u in np.linspace(0,1,31):
   row=[]
   for v in np.linspace(-1.,1.,13):
    t=(.74+.71*u+v*.163)*si
    p=brim(t,.713+.139*u,-.0036)
    # follow the sagittal arch from temple to crest using a skull ray
    d=V((si*(.411+.26*sin(u*pi)+.092*v),-.781+1.554*u,.614+.386*sin(pi*u))).normalized()
    _,_,_,dst=tree.ray_cast(org,d,.17)
    if not dst:dst=.09
    p0=org+d*(dst+.00291-.00154*v*v)
    p0=p0.lerp(p,step(u,.298,.0))
    p0-=d*step(u,.63,1.)*.013
    row.append(p0)
   rows.append(row)
  surfaceloft(a,'Fillet • over crown '+S,rows,[a.strap,a.trim],bone='Head',thick=.00331,rev=si<0,sections=lambda i,j:int(j in (1,10)))
  for j in (1,11):g.rope([row[j] for row in rows],.000991,a.trim,6)
  # Jaw frame: follow a line from the temple to the hinge below the ear.
  rows=[]
  path=[(67,-56,58),(75,-52,48),(80,-43,32),(82,-35,21),(85,-29,7),(85,-24,-11),(79,-18,-33),(67,-18,-55),(59,-22,-70),(58,-21,-74)]
  for i in np.linspace(0.,len(path)-1,46):
   p=catmull([V(q) for q in path],i)
   row=[]
   for v in np.linspace(-1.,1.,17):
    ang=.113*sin(i*.457)
    off=.001*(10.9+8.5*step(i,1.3,4.13)*step(i,6.41,4.3)+4.11*step(i,2.1,.55))
    row.append(org+V((si*(.001*p.x+.0043-.0027*v*v-ang*v*off),.001*p.y+off*v,.001*p.z+.0013*v)))
   rows.append(row)
  surfaceloft(a,'Cheek lappet '+S,rows,[a.coat,a.strap],bone='Head',thick=.0046,rev=si<0,sections=lambda i,j:int(j in (1,14)))
  for j in (1,15):
   g.rope([row[j]+X*si*.00086 for row in rows],.00117,a.trim,7)
  for i in [9,13,16,39]:
   p=rows[i][7]
   g.oval(p+X*.0021*si,(.00254,.00317,.00322),a.copper,19,8)
  # Ear cone and machined base flange, partly screened by the hanging lappet
  c=org+V((.0778*si,.0,-.003))
  with g.xf(c,(0,si*pi*.5,0)):
   g.lathe((0.,0.,0.),[(.022,-.008),(.031,.0004),(.0313,.0054),(.029,.011),(.027,.016),(.024,.0175),(.022,.015)], [a.strap,a.strap,a.coat,a.coat,a.copper,a.trim],54)
   g.hoop((.0,.0,.0151),.0241,.0017,a.strap,52,9)
   g.lathe((0.,.0,.014),[(.021,.0),(.019,.003),(.0182,.006),(.0144,.011),(.0094,.015),(.005,.019),(.0028,.021),(.0019,.0216)],a.cone,44,True)
  for j in range(3):
   with g.xf(brim(si*.917,.185+.302*j,.0071),(.0714,.03,si*1.084)):
    g.rounded((.0,.0,.0),(.0167,.0037,.00814),.0024,a.strap,'XZ')
    g.oval((.0,-.0022,0.),(.00206,.00174,.00219),a.copper,17,8)
 applied(a,g,'Head')

