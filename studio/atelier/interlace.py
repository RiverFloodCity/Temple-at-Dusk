"""A narrow pressed grain and cross laced details for the scout's leathers."""
from atelier.cutter import *
def cover(a):
 name='Estuary • honeycomb hide'
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,'56332b',.468)
 cut=g.node('Attribute',attribute_name='cut').outputs['Vector']
 raw=g.tex(findmap('brown_leather','disp'),g.vec('MULTIPLY',cut,(4.63,)*3),'Non-Color',box=True)
 grain=g.wire(g.node('RGBToBW'),raw)
 hair=g.noise(cut,843.,2.,.613)
 edge=g.noise(cut,143.,3.76,.681)
 fog=g.noise(cut,9.53,4.,.661,.21)
 x,y,z=g.xyz(cut)
 # A pressed square rotated twenty-seven degrees. Let fine variations
 # displace both axes, retaining irregularity under the burnished topcoat.
 u=g.add(g.mul(x,427.),g.mul(z,257.),g.mul(y,147.),g.madd(fog,2.91,-1.46),g.mul(grain,.96))
 v=g.add(g.mul(z,511.),g.mul(x,-239.),g.mul(y,-131.),g.mul(fog,4.52),g.mul(grain,.81))
 u=g.mul(u,1.48);v=g.mul(v,1.463)
 a0=g.map(g.val('COSINE',u),.55,.961,.0,1.)
 b0=g.map(g.val('SINE',v),.61,.992,.0,1.)
 line=g.val('MAXIMUM',a0,b0)
 cc=g.val('ABSOLUTE',x)
 sleeve=g.map(cc,.167,.242,.0,1.)
 high=g.map(z,1.19,1.291,.0,1.)
 decorated=g.mul(g.madd(high,.777,.223),g.madd(sleeve,-.943,1.))
 inset=g.mul(decorated,line)
 tone=g.mix('5b372f','341f22',g.mul(.721,sleeve))
 tone=g.tint(tone,g.mul(g.madd(grain,.693,.684),g.madd(hair,.322,.857),g.madd(fog,.381,.783)))
 tone=g.tint(tone,g.madd(inset,-.364,1.))
 abraded=g.mul(g.map(g.add(g.mul(.68,edge),g.mul(.413,hair),g.mul(.378,grain)),.797,.979,.0,.237),g.madd(inset,-.971,.98))
 tone=g.mix(tone,'ab8059',abraded)
 rough=g.add(g.madd(edge,.247,.342),g.mul(inset,.162),g.mul(abraded,-.164))
 norm=g.bump(hair,.000188,.24)
 norm=g.bump(grain,.0011,.549,norm)
 norm=g.bump(inset,.000628,.667,norm,True)
 g.result(g.bsdf(tone,rough,.058,norm,Specular_IOR_Level=.341,Sheen_Weight=.075,Sheen_Tint='#976544',Coat_Weight=.069,Coat_Roughness=.34))
 return m

def lightsaber(a,p,r):
 """Geometric source 014, local Y corrected, packed occlusion, metal
 and tangent-space normal detail. No emissive object in travel mode."""
 folder=AS/'cast/Parts'
 q=np.load(folder/'12_Saber.npz')
 m=db.materials.get('Estuary • Nyxxakai / Saber_Hilt')
 if not m:
  m,g=startmat('Estuary • Nyxxakai / Saber_Hilt')
  al=g.tex(folder/'12_Silicate.png').outputs[0]
  oc,rough,metal=g.xyz(g.tex(folder/'12_Pack.png',color='Non-Color').outputs[0])
  n=g.wire(g.node('NormalMap'),.72,g.tex(folder/'12_Normal.png',color='Non-Color').outputs[0])
  # Metallic pack is a one-bit, constant white map in the supplied file.
  cut=g.node('Attribute',attribute_name='cut').outputs['Vector']
  grain=g.noise(cut,2462,1.733,.583)
  polish=g.madd(g.noise(cut,58.,3.,.643),.163,.061)
  rough=g.add(polish,g.mul(rough,.123),g.madd(grain,.119,-.064))
  g.result(g.bsdf(g.tint(al,g.madd(grain,.396,.642)),rough,g.mul(metal,.943),g.bump(grain,.000046,.186,n)))
  for key in ['url','author','license']:m[key]=str(q[key])
 ob=a.mesh('Weapon • Estuary',np.array(p)+q['p']@np.array(r.to_matrix()).T,q['f'],m,bone='Base',uvs=q['u'])
 attr(ob,'cut','FLOAT_VECTOR','POINT',q['p'])
 ob['Source']='Nyxxakai • Ø 47 mm, L 282 mm | Station 014'
 ob['License']=str(q['license'])
 ob['URL']=str(q['url'])
 ob.data.set_sharp_from_angle(angle=rad(47.))

def fitloop(a,pants):
 from mathutils.bvhtree import BVHTree
 def hull(ob):return BVHTree.FromPolygons([p.co for p in ob.data.vertices],[p.vertices[:] for p in ob.data.polygons])
 hulls=[hull(a.skin_surface),hull(pants)]
 def ctr(t,u):
  z=a.H*(.527+.045*u-.0061*cos(t)+.0021*sin(2*t+.23)+.0031*sin(t)**4)
  return V((0.,-.035,z))
 N=144;theta=np.linspace(0,tau,N,endpoint=False)
 Y=np.linspace(-.048,1.08,24)
 def measure(t,u):
  p=ctr(t,u);d=V((sin(t),-cos(t),0.))
  return max(.091,*[h.ray_cast(p,d,.205)[3] or 0 for h in hulls])
 radii=np.array([[measure(t,u) for t in theta] for u in Y])
 raw=radii.copy()
 for _ in range(25):
  radii=(4.*radii+np.roll(radii,1,1)+np.roll(radii,-1,1)+np.r_[radii[:1],radii[:-1]]+np.r_[radii[1:],radii[-1:]])*.125
  radii=np.maximum(radii,raw-.0017)
 def pin(t,u,d=0):
  w=(t%tau)/tau*N;i=int(w)%N;k=(i+1)%N
  r=lerp(np.interp(u,Y,radii[:,i]),np.interp(u,Y,radii[:,k]),w-int(w))
  r+=d+.00791+.00121*cos(5*t-1.34*u)+.00068*sin(t*21.-u*2.14)
  return ctr(t,u)+V((sin(t),-cos(t),0.))*r
 return pin
def belt(a,pants):
 pin=fitloop(a,pants)
 N=164;theta=np.linspace(0,tau,N,endpoint=False)
 rows=[[pin(t,v,-.00128*sin(v*2.*pi)**2) for t in theta] for v in [0,.011,.034,.065,.099,.128,.167,.241,.378,.491,.637,.812,.869,.907,.957,.981,.992,1.]]
 surfaceloft(a,'Waist • hide',rows,[a.strap,a.trim,a.coat],bone='Base',wrap=True,thick=.0073,sections=lambda i,j:1 if i in (2,14) else 2 if i in (5,6,7,8,9,10) else 0)
 g=a.group('Girdle • hand rolled')
 for u in [.017,.201,.79,.988]:
  g.rope([pin(t,u,.00045) for t in theta],.00213 if u in (.017,.988) else .00093,a.trim if u in (.017,.988) else a.strap,7,loop=True)
 for u in [.085,.927]:
  for t in theta:
   g.rod(pin(t,u,.00083),pin(t+tau*.617/N,u,.00083),.0005,a.braid,5)
 applied(a,g,'Base')
 def frame(t,u,d):
  y=(pin(t,u,d)-pin(t+.036,u,d)).cross(Z).normalized()
  e=V((sin(t),-cos(t),0.))
  if y.dot(e)>.1:y=-y
  return pin(t,u,d),qq(Z,math.degrees(math.atan2(-y.x,y.y)))
 # Bisected side closure. An oxidised clip and slots on the darker insert.
 g=a.group('Girdle • side closure',.00051)
 for t in (-2.23,-1.31,-.618,.563,1.13,1.78,2.49):
  c,R=frame(t,.51,.0037)
  with g.xf(c,R):
   g.rounded((0,0,0),(.021,.008,.081),.0043,a.strap,'XZ')
   for d in [-1,1]:
    g.rounded((0,-.004,d*.027),(.0197,.0027,.0033),.00139,a.trim,'XZ')
    g.oval((0,-.004,d*.033),(.00246,.00141,.00251),a.copper,19,7)
  if -1.6<t<-1.:
   with g.xf(c,R):
    g.rounded((0,-.009,.006),(.081,.014,.072),.0085,a.coat,'XZ')
    g.rounded((0,-.017,.006),(.068,.011,.066),.0071,a.strap,'XZ')
    g.rounded((0,-.024,.006),(.061,.006,.059),.0046,a.black,'XZ')
    g.rounded((0,-.0276,.005),(.053,.003,.0532),.0041,a.copper,'XZ')
    g.rounded((0,-.030,.005),(.044,.004,.0441),.0043,a.strap,'XZ')
    for d in [-1,1]:
     g.rounded((-.0042*d,-.033,.012*d+.006),(.031,.0061,.009),.0028,a.copper,'XZ')
     g.oval((.014*d,-.033,.012*d+.006),(.00311,.0023,.00311),a.silver,19,8)
 # hang on the left side to clear the reaching arm
 c,r=frame(1.13,.418,.008)
 anchor=c-r@Y*.032
 k=qq(Z,109.)@qq(X,169.)@qq(Z,-16.)
 with g.xf(c,r):
  g.rounded((0,-.004,0),(.028,.014,.047),.0044,a.black,'XZ')
  g.rounded((0,-.014,-.003),(.021,.017,.023),.0049,a.copper)
  g.oval((0,-.019,-.004),(.011,.0121,.0093),a.strap,18,11)
 with g.xf(anchor,k):
  g.hoop((0,0,.002),.0174,.0037,a.copper,42,9)
  g.hoop((0,0,-.0043),.0168,.00207,a.strap,42,9)
 applied(a,g,'Base')
 lightsaber(a,anchor-k@Z*.017,k)
 tabard(a,pin)
 streamers(a,pin)
 from atelier.ribbons import install
 install(a)

def tabard(a,pin):
 # The back flap is untooled. The front uses leather laces physically
 # threaded over and under one another, with clipped runs along the welt.
 for sign in [-1,1]:
  back=sign>0
  width=.083 if back else .089
  def flap(s,v,d=0):
   h=step(v,.732,1.)
   x=width*s*(1.-.074*v+.039*sin(5*v))+.006*v*v-.0026*v
   p_start=pin(pi-s*.711 if back else s*.742,.109,.00189)
   y0=.115 if back else -.174
   z0=.656 if back else .681
   y=y0+sign*(.017*sin(pi*(v+.036))-.0106*s*s+.0021*cos(7*s-6*v)+.0013*sin(9*v-2*s)+.017*v**4)
   if back:y-=.051*step(v,.331,.908)+.014*step(v,.29,.56)-.012*sin(v*7.)*step(v,.641,1.)
   p=V((x,y,z0+.039*h*(sqrt(.0017+s*s)-.03)+.0044*x-.0023*cos(4.*s)))
   r=p_start.lerp(p,v)
   r.y=lerp(p_start.y,y,step(v,-.029,.319))+d*sign
   return r
  rows=[[flap(s,v) for s in np.linspace(-1.,1.,32)] for v in np.linspace(0.,1.,40)]
  surfaceloft(a,'Hip panel • '+('back' if back else 'front'),rows,[a.coat,a.strap],bone='Base',rev=not back,thick=.0057,sections=lambda i,j:int(j in (0,30) or i==38))
  g=a.group('Field binding')
  for k in [1.,.915]:
   line=[flap(k,v,.0016) for v in np.linspace(.013,k*.091+.909,42)]
   line+=[flap(s,k*.091+.909,.0016) for s in np.linspace(k,-k,43)[1:]]
   line+=[flap(-k,v,.0016) for v in np.linspace(k*.091+.909,.013,42)[1:]]
   g.rope(line,.00192 if k==1. else .00113,a.strap if k==1. else a.trim,7)
  for s in np.linspace(-.793,.793,9):g.oval(flap(s,.122,.00183),(.00297,.00174,.00311),a.copper,11,7)
  applied(a,g,'Base')
  if back:continue
  g=a.group('Field binding • diamond plait')
  for way in (-1,1):
   for k in range(-18,19):
    # x(v)=k+way*v; the crossing number controls which strip sits high
    u0=max(.127*13,(-4.2-k if way>0 else k-4.2))
    u1=min(.942*13,(4.2-k if way>0 else k+4.2))
    if u1-u0<.11:continue
    lace=[]
    for u in np.linspace(u0,u1,2+int((u1-u0)*6)):
     row=[]
     for j in [-1.,-.789,.0,.789,1.]:
      s=(k+way*u+.167*j)/4.8
      v=(u-.107*way*j)/13.
      d=.00265+.00144*way*cos(u*2*pi)+.00043*(1.-j*j)
      row.append(flap(s,v,d))
     lace.append(row)
    g.rows(lace,a.trim if way>0 else a.strap,wrap=False,rev=True,sm=True)
  applied(a,g,'Base')

def streamers(a,pin):
 for s,S in SIDES:
  for i in [0,1]:
   t0=s*(.813+i*.172)
   # Two independent strips turn towards the leg. Their attachment
   # inherits the belt and the tails follow the top of the thigh.
   rows=[];weights=[]
   for v in np.linspace(0,1,40):
    row=[]
    for t in np.linspace(-1,1,10):
     p=pin(t0+.059*t,.49,.0036)
     x=(.199+i*.027)*s+.0088*sin(5*v-1.74*i+.529*s)*s
     y=-.136-.033*sin(v*3.41-.2)+.048*i-.037*v*v
     z=.612-.055*i+.028*s+.013*cos(6*i+3.*s)+.0057*t
     end=V((x,y,z))+V((.0088*cos(v*1.24),s*.0095*sin(v*1.24),0.))*t
     p=p.lerp(end,v)
     p.y-=.013*step(v,.01,.18)
     p.x+=.012*s*sin(pi*v)
     row.append(p)
     weights.append(linear_combo('Base','Thigh.'+S,step(v,.117,.921)*.832))
    rows.append(row)
   g=a.group('Belt • strap peg '+S)
   c=pin(t0,.435,.0062)
   g.oval(c,(.0042,.0042,.00441),a.copper,19,9)
   g.oval(pin(t0,.241,.0073),(.0032,.0031,.0035),a.strap,18,9)
   g.rope(rows[0],.00138,a.trim,7)
   applied(a,g,'Base')
   surfaceloft(a,'Keeper • '+S+' '+str(i+1),rows,[a.coat if i==0 else a.strap,a.trim],weights=weights,thick=.0039,rev=True,sections=lambda k,j:int(j in (1,7) or k==36))


def pattens(a,pants,shirt):
 # Contour leather with a contrasting patch on either knee. Two floating
 # leaves let the knee bend, with the piping bound to the edge exactly.
 from mathutils.bvhtree import BVHTree
 def hull(ob):return BVHTree.FromPolygons([p.co for p in ob.data.vertices],[p.vertices[:] for p in ob.data.polygons])
 bp=hull(pants);upper=hull(shirt)
 for s,S in SIDES:
  k=a.j0('lowerleg01.'+S);foot=a.j0('foot.'+S);hi=a.j0('upperleg01.'+S)
  def knee(phi,v,e=.0):
   dz=(v-.5)*.132+.0115*cos(phi*2.34)*sin(1.92*v-.683)+.0063*cos(phi+.971*s)
   mid=k.lerp(hi,dz/(hi.z-k.z)) if dz>0 else k.lerp(foot,dz/(foot.z-k.z))
   d=V((sin(phi),-cos(phi),0.))
   r=bp.ray_cast(mid,d,.119)[3] or .067
   return mid+d*(r+.00386+.0035*sin(v*pi)+.00133*cos(phi*2.11)+e)
  def wt(p):return linear_combo('Shin.'+S,'Thigh.'+S,step(p.z,k.z-.048,k.z+.058))
  for index in [0,1,2]:
   full=index!=2
   rows=[]
   for u in [0,.016,.033,.059,.107,.17,.229,.395,.453,.57,.645,.747,.863,.943,.967,.982,1.]:
    half=1.351+.193*sin(pi*u)-.04*u+.018*sin(3*u+s)
    row=[]
    for t in np.linspace(-1.,1.,84 if full else 60,endpoint=not full):
     phi=pi*t if full else t*half
     v=(.182+.549*index)+.183*(u-.5) if full else u
     p=knee(phi,v,-.0011 if full else .00389)
     row.append(p)
    rows.append(row)
   surfaceloft(a,('Soft knee band ' if full else 'Knee shield ')+S,rows,[a.strap if full else a.coat,a.trim],weights=[wt(p) for row in rows for p in row],thick=.0037,wrap=full,sections=lambda i,j:int(i in (2,13) or (not full and j in (3,55))))
   if full:continue
   g=a.group('Overstitch • knee '+S)
   links=[]
   for row in [rows[1],rows[-2]]+[[r[j] for r in rows] for j in (0,-1)]:
    g.rope(row,.001526,a.pipe,6)
    for p in row:links.extend([wt(p)]*6)
   for j in (3,-4):
    for i in (4,-5):
     p=rows[i][j]
     m=len(g.v);g.oval(p,(.00316,.00316,.00368),a.copper,12,6);links+=[wt(p)]*(len(g.v)-m)
   applied(a,g,w=links)
 # Fit the forearm, leaving a free lip beyond the sleeve. The two
 # fasteners sit on the outside, where the other hand can reach them.
 w=a.j0('wrist.L');d=(a.j0('lowerarm01.L')-w).normalized()
 v=d.cross(X).normalized();u=v.cross(d)
 def tip(t,z,R=0.):
  p=w+d*(.011+z*.107+.008*cos(t)*z)
  ray=u*cos(t)+v*sin(t)
  L=upper.ray_cast(p,ray,.079)[3] or .0376+.009*z
  h=max(L,.034+.013*z)+.00585+.00107*cos(4*t+.743*z)-.000873*cos(3*t+1.)
  return p+ray*(h+R)
 theta=np.linspace(0,tau,64,endpoint=False)
 grid=[[tip(t,z) for t in theta] for z in [0,.016,.036,.069,.118,.176,.304,.491,.557,.673,.856,.927,.933,.978,1.]]
 surfaceloft(a,'Long glove • wrist turn',grid,[a.strap,a.trim,a.coat],bone='Sleeve.L',wrap=True,thick=.0048,sections=lambda i,j:1 if i in (2,11,12) else 2 if 4<=i<9 else 0)
 g=a.group('Long glove • frog closures',.00043)
 for z in [.13,.889]:
  g.rope([tip(t,z,.00012) for t in theta],.00168,a.trim,6,loop=True)
  t=-.231
  c=tip(t,z,.0027)
  r=frame2(v*cos(t)-u*sin(t),-u*cos(t)-v*sin(t))
  with g.xf(c,r):
   g.rounded((.0,.001,0.),(.025,.0086,.0136),.0047,a.black,'XZ')
   g.rounded((.0,-.004,0.),(.0176,.0031,.0084),.0027,a.copper,'XZ')
   g.oval((.003,-.006,0.),(.00246,.00131,.00211),a.silver,14,7)
 applied(a,g,'Sleeve.L')

