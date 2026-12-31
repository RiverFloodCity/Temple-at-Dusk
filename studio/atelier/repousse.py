"""A bronze mantle for the gate niches. Fixed cast only, independent of wardrobe.
Curves are specified per thousand units of height, before the niche compression."""
from lib.craft import Batch,step,db,V,cos,sin,pi,tau,tan,acos
from math import exp

TITLES=('Bearer of fire','Keeper of time','Singer of the passage','Keeper of tides')
def parts(co,n):
 (o,)=[o for o in co.objects if o.name.startswith('Bronze / '+n)]
 return o
def release(o):
 me=o.data
 db.objects.remove(o,do_unlink=True)
 if not me.users:db.meshes.remove(me)
def ring_centre(o,j,n,k):
 return sum((V(o.data.vertices[j*n+i].co) for i in range(n)),V())*(1./n/k)
def sleeve(f,t,side,o,scale,mm):
 metal,dark,light,gold=mm
 a,e,w=[ring_centre(o,j,28,scale) for j in (4,18,34)]
 start,finish=e-a,w-e
 d0,d1=start.length,finish.length
 u,v=start.normalized(),finish.normalized()
 theta=acos(min(1,max(-1,u.dot(v))))
 bend=u.cross(v).normalized()
 inner=bend.cross(u).normalized()
 R=min(90.,.838*min(d0,d1)/tan(theta*.5))
 margin=R*tan(theta*.5)
 cut=d0-margin
 cen=a+u*cut+inner*R
 arc=theta*R
 tip=cut+arc
 end=tip+d1-margin
 radius=(52.,62.,52.,52.)[t]
 far=(61.,57.,61.,61.)[t]
 def path(s):
  if s<=cut:return a+u*s,u
  if s>=tip:return w+v*(s-end),v
  q=(s-cut)/R
  return cen+R*(u*sin(q)-inner*cos(q)),u*cos(q)+inner*sin(q)
 def at(s,h,offset=0.):
  p,spine=path(s)
  axial=bend.cross(spine)
  r=radius-.018*max(0.,s)-(radius-13)*step(-s,-7.,44.)
  r+=step(s,end-89.,end)*(far-(radius-.018*end))
  compression=exp(-((s-.5*(cut+tip))/(arc*.605+30.))**2)
  radial=cos(h)
  duty=step(s,-36,17)*step(end-s,2,30)
  # The outer elbow acquires weight as the cast turns.
  r+=min(21.,.009*theta*theta*R+6.9*theta)*compression*(.36-max(-1.,radial))
  # The return of the fold never crosses the axis of the bend.
  r-=max(0.,r-R*.696)*step(radial,.315,1)*step(s,cut-26,cut)*step(s,tip+26.,tip)
  # Three laps of gathered cloth and a long flute under the forearm.
  peak=sin(3*h+1.83)+.47*cos(5*h-.69)
  wave=sin(.079*s+peak*1.4+.26*sin(4*h)+.2*side)
  amp=2.37+1.55*compression
  dr=amp*(.63*wave+.24*wave**3+.24*cos(2*h+1.1*wave+s*.042)+.326*sin(7*h+s*.016))
  flute=sin(h*6.-s*.009+.31*sin(s*.032))+1.25*sin(3*h+.009*s)
  radius0=r+duty*dr+(1.0+.9*step(s,cut,end))*flute*step(s,-33,35)
  cuff=step(s,end-39.,end)
  sag=V((0.,0.,-3.87*cuff))
  return p+(axial*radial+bend*sin(h))*(radius0+offset)+sag
 steps=[(-42,0.,dark)]+[(i*(end+19)/87.-41.,0.,metal) for i in range(88)]
 steps += [(end-x,r,m) for x,r,m in (
  (20,0.,dark),(18.6,-.47,dark),(17.7,.67,gold),(16.7,.88,gold),(15.7,.48,dark),(14.9,0.,dark),
  (13.,0.,dark),(12.,.68,gold),(11.6,.84,gold),(7.6,.84,gold),(7.1,.35,dark),(6.4,0.,dark),(3.9,0.,dark),
  (3.4,.64,light),(2.6,1.1,gold),(1.2,1.1,gold),(.25,.53,gold),(-.45,-1.1,gold),(-.32,-2.8,gold),
  (.54,-4.,dark),(2.5,-4.6,dark),(11.,-4.6,dark),(19.,-4.6,dark),(29.,-6.7,dark),(37.,-16.,dark),(42.,-38.,dark))]
 n=68
 rows=[[at(s,tau*i/n,z) for i in range(n)] for s,z,m in steps]
 f.rows(rows,[m for s,z,m in steps],sm=True,cap=True)
def yoke(f,t,obj,k,mm):
 bronze,patina,sun,gold=mm
 c=ring_centre(obj,0,66,k)
 # Shoulder caps, left and right, follow the two positions of the staff.
 a,b=((195,178),(187,176),(170,181),(179,192))[t]
 def drape(h,u):
  co,si=cos(h),sin(h);fore=max(co,0.)
  width=b+(a-b)*step(si,-.81,.81)
  reach=fore**5*step((1 if t==1 else -1)*si,-.17,.28)
  drop=(83,106,102,84)[t]+(44 if t in (1,2) else -19.)*fore**6-4.1*si+5.1*sin(2*h+.35*t)
  if t in (1,2):drop-=reach*14.
  else:drop=drop*(1.-.14*fore**4)
  gather=(1.31*sin(10*h+1.74*u)+.54*sin(18*h-2.38*u)+.63*cos(5*h+u))*(u**1.8)
  bow=sin(pi*u)*(2.8-13.6*fore**.74)
  r=sin(1.502*u)
  x=(1-u)*c.x+si*(37+(width-37)*r*(1.+.215*co*co)+gather)
  depth=(151.+7.*reach if t in (1,2) else 144.) if co>0 else 125
  y=(1-u)*c.y-u*17.-co*(41+(depth-41)*sin(u*1.44)*(1.+.209*si*si)+gather)
  z=c.z+3.-6.7*co+bow-drop*u**2.19+gather*1.05
  # Broad fluting echoing the double ring above.
  flutes=step(u,.16,.332)*step(u,.774,.65)*(.67+.33*co)
  z+=.63*flutes*(1.44*cos(u*40+.56*sin(7*h))+1.5*sin(13*h+u))
  return V((x,y,z))
 def point(h,u,lift=0.):
  a=drape(h,u)
  if lift==0.:return a
  U=drape(h+.0009,u)-drape(h-.0009,u)
  W=drape(h,u+.0009)-drape(h,u-.0009)
  return a+W.cross(U).normalized()*lift
 edge=[(.638,0,bronze),(.677,.89,bronze),(.68,1.24,gold),(.685,1.66,gold),(.693,1.66,gold),
  (.702,.1,patina),(.713,-.52,patina),(.721,.38,patina),(.736,.55,bronze),
  (.785,1.37,bronze),(.791,1.07,patina),(.799,0,patina),(.804,.52,sun),(.811,.71,sun),
  (.815,0,patina),(.84,0,patina),(.89,.58,patina),(.923,.69,patina),(.931,.69,gold),
  (.936,1.88,gold),(.955,2.02,gold),(.962,1.36,gold),(.965,.21,patina),(.977,.21,patina)]
 rows=[(.0,0.,bronze),(.018,0.,gold),(.056,.4,gold),(.061,.74,sun),(.069,1.16,sun),(.08,1.16,gold),
       (.086,.71,gold),(.101,0.,patina),(.112,.11,gold),(.126,.57,gold),(.132,.36,bronze)]
 steps=rows+[(.132+.50*j/31,0,bronze) for j in range(1,32)]+edge
 steps+=[(.982,.36,gold),(.988,.93,gold),(.994,.93,gold),(.999,.13,gold),(1.,-1.,gold),
         (1.,-2.9,patina),(.998,-4.57,patina),(.992,-5.5,patina),(.976,-5.9,patina)]
 steps+=[(.961-i*.96/20,-5.95,patina) for i in range(21)]
 n=216
 f.rows([[point(j*tau/n,u,offset) for j in range(n)] for u,offset,m in steps],
        [m for u,offset,m in steps],rev=True,sm=True,loop=True)
 # Gold sun appears between two flanks of incised steps. All the
 # cells lie in the relief surface, including its return at the shoulder.
 for j in range(44):
  pos=tau*j/44
  for side in (-1,1):
   ribbon=[]
   for x,z,u in [(.016,.89,.911),(.033,.869,.907),(.047,.85,.895),(.056,.839,.885)]:
    h=pos+side*x
    ribbon.append([point(h,v,d) for v,d in [(z,.26),(z+.004,1.14),(u-.004,1.19),(u,.28)]])
   f.rows(ribbon,[gold],False,sm=False,rev=side<0)
  f.rope([point(pos+.017*sin(tau*l/16),.854+.011*cos(tau*l/16),.73) for l in range(16)],.627,sun if j%11==0 else gold,n=6,loop=True)
 for s in (1,-1):
  # A thumb-shaped tapered plate pins the robe on the clavicle.
  for j in range(-2,3):
   ribbon=[]
   for v in range(14):
    q=v/13;w=.004+.017*step(q,.0,.31)*step(q,1.,.82)
    h=(.868+.057*j+.117*q)*s
    u=.16+.46*q+abs(j)*.021
    ribbon.append([point(h+s*x,u,g) for x,g in [(-w,-.45),(-w*.74,1.3),(0,1.94),(.74*w,1.3),(w,-.45)]])
   f.rows(ribbon,[gold if abs(j)==2 else bronze],False,sm=True,rev=s>0)
  h=s*.98;u=.603
  normal=(point(h,u,4)-point(h,u)).normalized()
  with f.xf(point(h,u),normal.to_track_quat('Z','Y'),.86):
   f.lathe((0,0,0),[(.33,-4),(18,-3),(17.5,1.7),(16.2,2.2),(15.6,1.9),(14.5,1.7),(10,2.37),(5.,3.56),(.19,4.01)],
           [bronze,bronze,gold,gold,patina,patina,bronze,gold],64)
   f.hoop((0,0,2.21),13.78,.64,gold,46,6)
   for j in range(12):
    with f.xf(r=j*pi/6):
     f.extrude([(-1,5.6),(0,12.8),(1,5.6)],1.6,1.89,gold,'XY')
   f.oval((0,0,3.),(4.1,4.1,2.25),sun,n=24,k=8)
def cast(co,t):
 assert co.name=='A • '+TITLES[t]
 from cast.ensemble import CAST
 k=CAST[('Tisse','Voll','Salme','Una')[t]].H*.001
 ob=parts(co,'Shoulder mantle')
 assert len(ob.data.vertices)==1452 and ob.matrix_world.is_identity
 mm=list(ob.data.materials)
 assert len(mm)==4
 for sign,key in ((1,'L'),(-1,'R')):
  sleeve0=parts(co,'Draped sleeve '+key)
  f=Batch('Bronze / Turned cuff '+key,co)
  with f.xf(s=k):sleeve(f,t,sign,sleeve0,k,mm)
  f.finish();release(sleeve0)
  # Only the outer cuff of the lining is visible inside the hollow casting.
  # Remove the hidden garment to avoid a second layer at the elbow.
  import bmesh
  me=parts(co,'Under sleeve '+key).data
  assert len(me.vertices)==672
  mesh=bmesh.new()
  mesh.from_mesh(me)
  bmesh.ops.delete(mesh,geom=list(mesh.verts)[:16*28],context='VERTS')
  mesh.to_mesh(me);mesh.free()
  me.update()
 f=Batch('Bronze / Chased mantle',co)
 with f.xf(s=k):yoke(f,t,ob,k,mm)
 f.finish();release(ob)
 co['Mantle revision']='Q'
 treat(co)


def chasing(me):
 """Concavity along the exposed folds and lips, in pre-compression space."""
 import numpy as np
 n=len(me.vertices)
 xyz=np.empty(n*3,'f');edges=np.empty(len(me.edges)*2,'i');normal=xyz.copy()
 me.vertices.foreach_get('co',xyz);me.vertices.foreach_get('normal',normal)
 me.edges.foreach_get('vertices',edges)
 a,b=edges.reshape(-1,2).T
 p=xyz.reshape(-1,3)
 d=p[b]-p[a]
 u=d/np.maximum(np.linalg.norm(d,axis=1,keepdims=True),1.e-7)
 N=normal.reshape(-1,3)
 count=(np.bincount(a,minlength=n)+np.bincount(b,minlength=n)).clip(min=1.)
 signal=(np.bincount(a,(u*N[a]).sum(1),minlength=n)-np.bincount(b,(u*N[b]).sum(1),minlength=n))/count
 for _ in range(2):
  signal=.52*signal+.48*(np.bincount(a,signal[b],minlength=n)+np.bincount(b,signal[a],minlength=n))/count
 attr=me.attributes.new('Lost wax',type='FLOAT',domain='POINT')
 attr.data.foreach_set('value',np.clip(signal*7.7+.5,0,1).astype('f'))

def shade(high):
 from lib.finish import startmat
 name='Rain on copper • '+('chased' if high else 'recessed')
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,'#815e3c' if high else '#533d2f',.41,.76)
 obj=g.node('TexCoord').outputs['Object']
 valley=g.node('Attribute',attribute_name='Lost wax').outputs['Fac']
 # Thin bluish traces under a gilded edge, polished bronze on the high points.
 x,y,z=g.xyz(obj)
 p=g.combine(x,y,g.mul(z,.224))
 slow=g.noise(obj,6.3,5.1,.635,.31)
 tears=g.noise(p,39.,4.5,.596,.328)
 speckle=g.noise(obj,129.,2.7,.66,.183)
 cell=g.add(g.mul(slow,.441),g.mul(tears,.30),g.mul(speckle,.259),g.madd(valley,.097,-.036))
 oxide=g.map(cell,.482 if high else .423,.609 if high else .566,0.,.87)
 ribbon=g.map(g.add(g.mul(tears,.78),g.mul(slow,.22)),.559,.687,0.,.59)
 oxidized=g.mix('#294343' if high else '#1c312f','#72947f' if high else '#577977',ribbon)
 patina=g.mix('#956f49' if high else '#674732','#68503a' if high else '#3c3029',g.map(cell,.323,.544,0.,1.))
 finish=g.mix(patina,oxidized,oxide)
 finish=g.tint(finish,g.add(.696,g.mul(speckle,.983),g.mul(valley,-.561)))
 finish=g.mix(finish,'#c19b63' if high else '#896943',g.map(valley,.02,.402,.57,0.))
 wear=g.add(.361,g.madd(speckle,.181,-.076),g.mul(oxide,.149),g.madd(valley,.186,-.061))
 rough=g.bump(speckle,.000133,.338)
 g.result(g.bsdf(finish,wear,g.madd(oxide,-.426,.764),rough,Anisotropic=.151))
 return m
def treat(co):
 for ob in list(co.objects):
  if not ob.name.startswith('Bronze / ') or 'Head /' in ob.name or 'eyes /' in ob.name:continue
  me=ob.data
  mark=False
  for i,m in enumerate(me.materials):
   if m.name in ('Metalwork • processional bronze','Metalwork • fire patina'):
    me.materials[i]=shade(m.name.endswith('bronze'))
    mark=True
  if mark:chasing(me)
