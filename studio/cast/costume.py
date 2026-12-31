"""Pattern cutting and binding. Layers are independent skinned surfaces in metre scale."""
from cast.rig import *
from lib.finish import *
from lib.ornament import *
from cast.ensemble import palettes
def fabric(c,style='linen'):
 n='Textile • '+style+' / '+c
 if db.materials.get(n):return db.materials[n]
 silk=style=='silk';patt=style in ('braid','jacquard')
 m,g=startmat(n,c,.532)
 uv=g.node('Attribute',attribute_name='cut').outputs['Vector']
 # Rest coordinates follow the deforming garment and all subd levels.
 rep=.427 if style=='linen' else .336 if patt else .291
 coords=g.vec('MULTIPLY',uv,(1/rep,)*3)
 dif=g.tex(findmap('quatrefoil_jacquard_fabric' if patt else 'rough_linen','disp'),coords,'Non-Color',box=True)
 L=g.wire(g.node('RGBToBW'),dif)
 Vg=g.noise(uv,113,3,.65)
 n0=g.noise(uv,14,4,.61)
 gr=g.noise(uv,1360,1,.5)
 contrast=1.063 if not patt else 1.19
 cloth=g.mul(g.madd(Vg,.33,.83),g.madd(n0,.22,.89),g.madd(L,contrast,.485 if not patt else .379))
 dye=g.tint(c,cloth)
 rough=g.add(g.madd(gr,.172,.386 if silk else .48),g.madd(L,.173,-.079))
 norm=g.bump(gr,.00024,.28 if not silk else .16)
 norm=g.bump(L,.00077 if not patt else .001104,.665,norm)
 sh=g.bsdf(dye,rough,.12 if patt else .04 if silk else 0,norm,Sheen_Weight=.15 if not silk else .23,Sheen_Tint=mix(c,'#fff2df',.4),Sheen_Roughness=.62,Specular_IOR_Level=.205 if not silk else .274,Anisotropic=.53 if silk else .14)
 g.result(sh)
 return m
def surfaceloft(a,n,rows,ma,bone=None,weights=None,wrap=False,subd=1,thick=0,rev=False,sections=None):
 if not rows or not len(rows[0]):return
 v=[tuple(x) for r in rows for x in r];mi=[];f=[]
 N=len(rows[0]);M=len(rows)
 for i in range(M-1):
  for j in range(N if wrap else N-1):
   k=(j+1)%N;pol=(i*N+j,i*N+k,(i+1)*N+k,(i+1)*N+j)
   f.append(pol[::-1] if rev else pol)
   if sections is not None:mi.append(sections(i,j))
 ob=a.mesh(n,v,f,ma,bone=bone,weights=weights,sm=True,subd=subd if a.lod<2 else 0,idx=mi if sections else None)
 attr(ob,'cut','FLOAT_VECTOR','POINT',v)
 if thick and a.lod<2:thicken(ob,thick)
 return ob
def dress(a,c):
 if c not in palettes:raise KeyError(c)
 coat,linen,trim,belt,braid,outer=palettes[c]
 formal=c in ('archive','envoy','chair','iris','vigil')
 a.coat=fabric(coat,'silk' if formal else 'linen')
 a.linen=fabric(linen)
 a.trim=fabric(trim,'jacquard' if formal else 'linen')
 a.mantle=fabric(outer,'silk' if c=='envoy' else 'linen')
 a.band=fabric(braid,'braid')
 a.strap=surface('Girdle • '+belt,belt,.463,.024,'brown_leather',.34,.38,.00045,variation=.19)
 a.gold=mat('Cast • patinated gold','#d6a650',.27,.79)
 a.black=mat('Cast • iron oxide','#37333b',.32,.69)
 a.silver=mat('Cast • polished steel','#ced3d9',.235,.79)
 a.gem=mat('Cast • feldspar','#376f7c',.2,.47,Coat_Weight=.38)
 a.formal=formal
def close_cut(a):
 return 'sartor' in sc().get('Variant','').split('+') and a.form=='chair' and a.name in ('Tisse','Voll','Una','Salme')
class Bodice:
 def __init__(self,a):
  self.a=a;self.H=H=a.H
  self.male=a.part.sex=='male';self.b=a.part.bulk;self.woman=not self.male and not a.child
  self.top=top=a.neck.z/H+.003
  self.d=dz=top-.86
  self.mid=.582+dz*.57
  self.shoulder=sh=a.j0('upperarm01.L').x/H
  sca=self.b*(1 if not self.woman else .96)
  # radius, depth and centre shift for the 9 cut sections of the shirt
  self.curve=[
   (.527,.094,.064,-.008),(.534,.095,.066,-.008),(.539,.095,.065,-.011),
   (self.mid-.018,.094,.067,-.012),(self.mid,.088,.063,-.015),(self.mid+.029,.091,.066,-.016),
   (.645+dz*.61,.09,.063,-.017),(.693+dz*.81,.096,.071,-.023 if self.woman else -.018),
   (.73+dz,.106,.081 if self.woman else .077,-.021),(.77+dz,.116,.073,-.014),
   (.796+dz,sh+.021,.067,-.009),(.812+dz,sh+.017,.061,-.008),(.826+dz,sh+.006,.056,-.008),
   (.839+dz,.075,.047,-.01),(.849+dz,.05,.043,-.012),(top,.041,.039,-.014),(top+.004,.04,.037,-.014)]
  self.cy=a.neck.y/H-.004
  self.curve=[(z,w*sca if z<.76+dz else w*(1+(sca-1)*sat((top-z)/.08)),d*(1+(sca-1)*sat((top-z)/.075)),lerp(cy,self.cy,step(z,top-.067,top))) for z,w,d,cy in self.curve]
  if a.edition in (14,15):
   self.curve=[(z,w*(1.-(.138 if a.edition==14 else .078)*step(z,.617,.713)*step(z,.839,.771)),d,cy) for z,w,d,cy in self.curve]
  if a.edition==10:
   self.curve=self.curve[:-2]+[(self.top-.004,.038,.038,self.cy),(self.top+.004,.035,.036,self.cy),(self.top+.009,.034,.035,self.cy),(self.top+.0098,.034,.035,self.cy)]
  if a.edition==16 and 'baldric' in sc().get('Variant','').split('+'):
   self.curve=[(z,w*(1.-.062*step(z,.47,.545)*step(z,.778,.644)),d,cy) for z,w,d,cy in self.curve]
  self.zs=[p[0] for p in self.curve]
  self.make()
 def section(self,z):
  for i,p in enumerate(self.curve[1:]):
   if p[0]>=z:
    q=self.curve[i];t=sat((z-q[0])/(p[0]-q[0]))
    return tuple(lerp(q[j],p[j],t) for j in range(1,4))
  return self.curve[-1][1:]
 def ripple(self,t,z):
  a=self.a
  t0=t+sin(2*t+9*z)*.051+(z-.64)*.32
  k=.0017*sin(19*t0+.5)+.00146*sin(12*t0+3*z)+.00058*sin(41*t0-13*z)
  k+=.0033*sin(68*z+3*sin(3.1*t)+7*t)*math.exp(-((z-self.mid-.053)/.062)**2)
  k+=.0015*sin(z*121+8*t)*math.exp(-((z-self.mid-.011)/.049)**2)
  return k*sat((self.top-z)/.04)
 def point(self,t,z,offset=0):
  x,d,y=self.section(z)
  e=self.ripple(t,z)+offset
  return V(((x+e)*sin(t),(y-(d+e)*cos(t)),z))*self.H
 def front(self,x,z,offset=.004):
  rx=self.section(z)[0]
  return self.point(asin(max(-.985,min(.985,x/rx))),z,offset)
 def weight(self,z):return linear_combo('Base','Chest',step(z,self.mid-.05,.75+self.d))
 def make(self):
  a=self.a;H=self.H;N=80 if a.lod<2 else 40
  zs=set(self.zs)
  for u0,u1 in zip(self.zs,self.zs[1:]):
   if u1-u0>.01:zs.update([u0+(u1-u0)*k/4 for k in (1,2,3)])
  zs=sorted(zs);rows=[];wts=[]
  for z in zs:
   rows.append([self.point(i*tau/N,z) for i in range(N)])
   wts.extend([self.weight(z)]*N)
  def assign(i,j):
   theta=abs((j+.5)*tau/N-pi)
   if a.edition==10 and zs[i]>self.top-.046:return 1 if pi-theta<(.31+step(zs[i],self.top-.046,self.top-.017)*3.1) else 0
   return 1 if (pi-theta)<(zs[i]-(.731+self.d))*4.15 and pi-theta<1.03 else 0
  surfaceloft(a,'Undertunic',rows,[a.coat,a.linen],weights=wts,wrap=True,sections=assign,thick=.0018)
  if a.edition in (10,14,15):return
  # Banded collar around the throat
  reader=a.name=='Nalo' and 'folio' in sc().get('Variant','').split('+')
  profile=[(-.041,.044,.044),(-.032,.048,.048),(-.012,.048,.048),(-.003,.046,.046),(.004,.044,.044),(.009,.042,.042),(.0105,.042,.042),(.012,.041,.041),(.013,.041,.041)]
  rows=[]
  for l,(h,rx,ry) in enumerate(profile):
   row=[]
   for i in range(N):
    t=tau*i/N
    lift=-.0065*max(0,cos(t))**4
    if a.name=='Eran' and 'collarbone' in sc().get('Variant','').split('+'):
     lift-=.0069+.0047*max(0,cos(t))**2
     rx*=.945;ry*=.948
    row.append(V((rx*sin(t),self.cy-ry*cos(t),self.top+h+lift-.003))*H)
   rows.append(row)
  if reader:
   from atelier.combing import neck
   neck(a,self)
  else:surfaceloft(a,'Inner collar',rows,[a.linen,a.trim],bone='Chest',wrap=True,thick=.0025,sections=lambda i,j:int(i in (2,5)))
  if a.suit in ('knight','field') and 'liner' in sc().get('Variant','').split('+'):
   # Inner layer folded across the collarbone under the travelling straps.
   rows=[];wts=[]
   for j in range(21):
    t=j/20.
    z=self.d+.757+.088*t
    xx=-.025+.057*t-.0043*sin(t*pi)
    row=[]
    for i in range(12):
     u=i/11
     edge=xx+(u-.5)*.024
     height=.0005+.00142*sin(u*pi)+.00135*math.exp(-((u-.201)/.126)**2)+.00051*cos(10.*t+4*u)
     row.append(self.front(edge,z,height));wts.append(self.weight(z))
    rows.append(row)
   surfaceloft(a,'Facing under collar',rows,[a.linen,a.trim],weights=wts,thick=.0012,sections=lambda i,j:int(j==1))
  # Bias-cut crossing bands, their narrow folded edges extending around the nape
  if a.style.get('tailored_shell'):return
  for si in [-1,1]:self.wrap(si)
  if a.suit not in ('pupil','pupil2','pupil3'):
   for s in [-1,1]:self.tabard(s)
  self.sash()
 def wrap(self,si):
  a=self.a;d=self.d;H=self.H
  profiles=[
   (.565+d*.55,-.072,.021),(.585+d*.55,-.067,.024),(.616+d*.63,-.052,.026),(.688+d*.85,-.021,.024),(.725+d,.003,.022),(.75+d,.016,.022),(.779+d,.028,.021),(.818+d,.043,.019),(.838+d,.037,.017),(.848+d,.029,.014),(.856+d,.025,.012)]
  rows=[];wts=[];n=13
  # subdivide profile before fitting it onto the front
  for x,z0 in enumerate(spline(profiles,5)):
   z,xc,w=z0;row=[]
   for i in range(n):
    u=-1+2*i/(n-1)
    ht=(.009 if si==1 else .004)+.0018*cos(u*pi)+.001*sin(6*u+.6)+.0007*sin(127*z+u*2)
    ht+=.002 if i in (0,1,n-1) else 0
    row.append(self.front(si*(xc+w*u),z,ht))
   wts.extend([self.weight(z)]*n)
   rows.append(row)
  def sel(i,j):
   if j in [0,1]:return 1
   if j in [2,10] and a.formal:return 2
   return 0
  surfaceloft(a,'Crossed silk · '+('L' if si==1 else 'R'),rows,[a.trim,a.linen,a.band],weights=wts,thick=.0038,rev=si<0,sections=sel)
 def tabard(self,s):
  a=self.a;H=self.H
  rows=[];wts=[];N=17
  for z in np.linspace(self.mid-.019,self.top-.027,42):
   t=step(z,self.mid,.805+self.d);xc=lerp(.059,.086,t);w=lerp(.022,.026,t)
   if a.suit in ('archive','vigil'):xc-=.006;w+=.007
   if a.suit=='envoy':w=.019+.006*t
   if a.suit=='field':w=.028
   if ('marshal' in sc().get('Variant','').split('+') and a.suit in ('field','knight','tutor')) or close_cut(a):
    xc-=.0091*step(z,self.top-.14,self.top-.046)
    w-=.005*step(z,self.top-.14,self.top-.028)
   row=[]
   for j in range(N):
    u=j/(N-1)
    x=(xc+w*(u*2-1))*s
    r=self.front(x,z,.012+.0014*cos(t*18+u*7)+.0025*sin(u*16+t*4))
    row.append(r)
   wts.extend([self.weight(z)]*N);rows.append(row)
  # Seat the apron over the shoulder onto the back.
  mentor=(a.name=='Sora' and 'facing' in sc().get('Variant','').split('+')) or close_cut(a)
  last=rows[-1]
  # The warp takes a longer path near the collar. Ease the cut over
  # the cap before following the line of the two shoulder blades.
  if mentor:
   for j in range(N):
    w=j/(N-1);u=w*2-1
    x=s*(.073+.021*u)
    z=self.top-.033
    end=self.point(s*(pi-asin(min(abs(x)/self.section(z)[0],.99))),z,.013+.00121*cos(j*.67))
    for k in range(1,16):
     if j==0:rows.append([]);wts.extend([{'Chest':1}]*N)
     angle=k/15*pi
     f=.5-.5*cos(angle)
     pt=last[j].lerp(end,f)
     pt.z+=H*(.0158-.0089*w+.001*cos(7*w))*sin(angle)
     rows[41+k].append(pt)
  else:
   for k in range(1,15):
    angle=k/14*pi
    row=[]
    for j,pt in enumerate(last):
     xx,yy,zz=pt/H
     dd=(-yy-.008)
     row.append(V((xx,-.008-dd*cos(angle),zz+(.010-.006*j/N)*sin(angle)+.0006*cos(3*angle)))*H)
    rows.append(row);wts.extend([{'Chest':1}]*N)
  for z in np.linspace(self.top-(.036 if mentor else .03),self.mid-.019,27):
   row=[]
   for j in range(N):
    x=lerp(.056,.083,step(z,self.mid,self.top-.045))+(.026*(2*j/(N-1)-1))
    if ('marshal' in sc().get('Variant','').split('+') and a.suit in ('field','knight','tutor')) or close_cut(a):
     x-=(.01+.004*(2*j/(N-1)-1))*step(z,self.top-.14,self.top-.038)
    rx=self.section(z)[0]
    t=pi-asin(min(.99,x/rx))
    offset=.007+.003*sin(10*j/N)
    if mentor:offset=.0101+.00121*cos(j*.67)+.003*step(z,self.top-.121,self.top-.041)
    row.append(self.point(s*t,z,offset))
   rows.append(row);wts.extend([self.weight(z)]*N)
  def sel(i,j):
   if mentor and j in (1,N-3):return 2
   if j in (1,N-3):return 2 if a.formal else 1
   if j in (0,N-2):return 1
   if a.formal and j in (4,11):return 2
   return 0
  surfaceloft(a,'Long stole • seam',rows,[a.mantle,a.trim,a.band],weights=wts,thick=.0032,rev=s<0,sections=sel)
  if a.name=='Nalo' and 'folio' in sc().get('Variant','').split('+'):
   from atelier.combing import placket
   placket(a,self,rows,s)
  if mentor and 'keeper' in sc().get('Variant','').split('+'):
   from cast.keeper import fasten
   fasten(a,self,rows,wts,s)
  if a.suit in ('vigil','archive','envoy','chair') and a.lod<2:
   # Inlaid lozenges conform to the surface of the garment
   if a.suit=='envoy' and 'collarbone' in sc().get('Variant','').split('+'):
    from cast.goldwork import girdle
    girdle(a,self,rows,s)
    return
   batch=a.group('Embroidery • interlocked lozenges')
   for j in range(8,40,4):
    rad0=.00137*H
    q=[rows[k][l]+V((.0015*s,-.0024,0)) for k,l in [(j,8),(j+2,11),(j+4,8),(j+2,5)]]
    batch.rope(q,rad0,a.band,6,loop=True)
   ob=batch.finish()
   attr(ob,'cut','FLOAT_VECTOR','POINT',batch.v)
   bind(ob,a.armature,weights=[self.weight(pt[2]/H) for pt in batch.v])
 def sash(self):
  vigil=self.a.edition==16 and 'baldric' in sc().get('Variant','').split('+')
  a=self.a;H=self.H;N=72 if a.lod<2 else 36
  rows=[];wts=[]
  for i,z in enumerate(np.linspace(-.0105 if a.edition in (18,19,21) and a.suit=='rest' else -.032,.028,22)):
   row=[]
   for j in range(N):
    t=j*tau/N;h=self.mid+z+.005*sin(t+.8)-.004*cos(2*t)
    r=(.111+.001*sin(13*t))*self.b-.105*z
    if vigil:r*=.927
    d=(.09+.001*sin(t*6+.71))*self.b
    fold=.0019*cos(i*1.63+sin(t*4)*.7)+.0016*cos(i*.6+t)
    row.append(V(((r+fold)*sin(t),-.013-(d+fold)*cos(t),h))*H)
    wts.append(self.weight(h))
   rows.append(row)
  surfaceloft(a,'Wound sash',rows,[a.trim,a.mantle],weights=wts,wrap=True,thick=.004,sections=lambda i,j:int(i in (3,10,16)))
  rows=[];wts=[];R=.115*self.b;D=.096*self.b
  if vigil:R*=.927
  if a.name=='Dari' and 'register' in sc().get('Variant','').split('+'):
   R=.1141*self.b;D=.0941*self.b
  for h in [-.019,-.018,-.015,-.014,-.012,.009,.011,.012,.015,.016]:
   row=[]
   for j in range(N):
    t=j*tau/N
    z=self.mid+h+.004*sin(t-.3)-.003*cos(t*2)
    row.append(V((R*sin(t),-.013-D*cos(t),z))*H);wts.append(self.weight(z))
   rows.append(row)
  surfaceloft(a,'Waist leather',rows,[a.strap,a.gold if a.formal else a.black],weights=wts,wrap=True,thick=.004,sections=lambda i,j:int(i in [2,6]))
  g=a.group('Fastenings',.0008)
  with g.xf((0,(-.013-D)*H,(self.mid-.006)*H),s=H):
   g.rounded((0,-.0028,0),(.05,.008,.028),.005,a.gold if a.formal else a.silver,'XZ')
   g.rounded((0,-.0071,0),(.043,.002,.021),.004,a.black,'XZ')
   g.rounded((0,-.0085,0),(.032,.002,.014),.002,a.gold if a.formal else a.strap,'XZ')
   if a.name=='Ruen' and 'insignia' in sc().get('Variant','').split('+'):
    # The old steward carries the eight-spoke seal once picked out on
    # the doors. Pale electrum inlaid in a worn, leather-backed plaque.
    with g.xf((0,-.00936,0),r=(pi/2,0,0)):
     g.cyl((0,0,.00068),.0088,.00151,a.gold,44)
     g.cyl((0,0,.00145),.00817,.00046,a.black,44)
     wheel(g,(0,0,.00164),.00831,.00059,a.silver,a.gold,8,True,.177)
     g.oval((0,0,.00227),(.00158,.00158,.00095),a.gem,22,9)
     for s in [-1,1]:
      g.block((s*.0138,0,.00021),(.0081,.00074,.00094),a.gold)
      g.cyl((s*.0188,0,-.00074),.00159,.00271,a.silver,20)
      for j in (-1,1):g.oval((s*.01842,.0067*j,-.00061),.00121,a.gold,14,6)
   else:g.rounded((0,-.0098,0),(.014,.0018,.009),.0023,a.gem if a.formal else a.silver,'XZ')
  shiftgear=a.edition in (14,15) and 'gird' in sc().get('Variant','').split('+')
  loops=(-.653,-.339,.372,1.227,2.318,-2.21) if shiftgear else (-.874,-.438,.372,1.081,2.12,-2.21) if a.edition in (14,15) else (-1.05,-.66,.66,1.1,2.31,-2.31)
  if shiftgear and 'ferrulefit' in sc().get('Variant','').split('+'):loops=(-.653,-.339,.332,2.318,-2.21)
  if a.child and a.edition in (0,13,20) and 'waistband' in sc().get('Variant','').split('+'):
   loops=(-.861,-.482,.482,.861,2.416,-2.416)
  if a.name=='Nalo' and 'indexcuff' in sc().get('Variant','').split('+'):
   # Keep the two notes cases, shift both toward the buckle. The overhang
   # and the outside of the key studs stay below the crook of the wrist.
   loops=(-.773,-.377,.376,.766,2.416,-2.416)
  if vigil:loops=(-.735,-.385,.39,.736,2.31,-2.31)
  for t in loops:
   x=R*sin(t);y=-.013-D*cos(t)
   with g.xf(V((x,y,self.mid+.004*sin(t-.3)-.003*cos(t*2)))*H,t,H):
    g.rounded((0,-.002,0),(.016,.008,.04),.002,a.strap if not a.formal else a.black,'XZ')
    g.oval((0,-.006,.008),.00235,a.gold,8,5)
    g.oval((0,-.006,-.009),.00219,a.gold,8,5)
    if (a.edition in (5,24) and t<-.81 and t>-1.223) or (a.suit in ('knight','page','field','tutor') and (1.<abs(t)<2. or .764<abs(t)<.775 and a.name=='Nalo' and 'indexcuff' in sc().get('Variant','').split('+')) and not shiftgear) or (a.edition in (14,15) and t<-.816 and t> -1.03) or (shiftgear and t in (-.653,2.318)):
     g.rounded((0,-.013,-.013),(.038,.022,.051),.004,a.strap,'XZ')
     if a.edition in (2,3,4,5,14,15,16,17,18,19,21,24):
      from atelier.fittings import pouch
      pouch(a,g)
     else:
      g.block((0,-.026,.001),(.037,.004,.018),a.strap)
      g.oval((0,-.029,-.006),.0028,a.silver,8,4)
  f=g.finish();bind(f,a.armature,weights=[self.weight(p[2]/H) for p in g.v])

def sleever(a,S,si):
 H=a.H;A=a.j0
 q=A('upperarm01.'+S);e=A('lowerarm01.'+S);w=A('wrist.'+S)
 u=(e-q).normalized();v=(w-e).normalized()
 N=56 if a.lod<2 else 28
 indexcuff=a.name=='Nalo' and 'indexcuff' in sc().get('Variant','').split('+')
 fitted=('marshal' in sc().get('Variant','').split('+') and a.suit in ('field','knight','tutor')) or close_cut(a)
 hinged=fitted and a.suit!='tutor' or a.edition in (2,3,4,10,8,22,13,35,5,11,24,6,9,25,26,17,18,19,21) 
 up=u.rotation_difference(V((0.,0.,-1.)))
 def path(t):
  if t<.88:return q.lerp(e,t)
  if t>1.12:return e.lerp(w,t-1)
  s=(t-.88)/.24
  return q.lerp(e,.88)*(1-s)**2+2*e*s*(1-s)+e.lerp(w,.12)*s*s
 def one(n,ts,radii,mats,splits,scale=1.,fold=.004):
  rows=[];weights=[];pole=V((0,-1,0))
  for i,(t,rad0) in enumerate(zip(ts,radii)):
   row=[]
   z=(path(t+.005)-path(t-.005)).normalized()
   y=z.cross(pole).normalized();x=y.cross(z).normalized();pole=x
   p=path(t)-X*si*H*(.0015 if a.edition in (14,15) else .016)*(1-step(t,-.16,.49))
   r=rad0*H*scale
   if a.edition==16:
    from cast.threshold import forearm
    r*=forearm(a,n,t)
   for k in range(N):
    t0=k*tau/N
    ang=t0+.34*(t-1)+.08*sin(8*t+2*t0)
    ease=min(1.,sat((t+.24)/.28),.4+sat((1.99-t)*5))
    crumple=.35*sin(11*ang+1.2*sin(8*t))+.58*cos(6*ang+4*t)+.43*sin(4*t0+t)
    crease=.64*sin(33*t+sin(5*t0)*2+cos(2*t0))+.31*sin(55*t+cos(t0*3)*3)
    height=(cos(t0*3)*.0024*ease+.001*sin(7*t0+2*t))*min(fold/.004,1)*(.3+.7*sat((1.85-t)*4))
    wr=1.26*math.exp(-((t-1)/.36)**2)+.61*math.exp(-((t-1.71)/.13)**2)
    radius=r+H*fold*ease*(.615*crumple+crease*wr*.991)
    if 'Draped' in n:radius*=.88+.12*step(t,-.12,.61)
    if fitted and 'Under' in n:radius*=.69+.31*step(t,.2,.62)
    direction=x*cos(t0)+y*sin(t0)
    if a.child and a.edition in (0,13,20) and 'linethread' in sc().get('Variant','').split('+'):
     contact=step(-si*direction.x,-.36,.686)*step(t,1.018,1.52)
     pinch=.213 if n=='Draped sleeve' else .145
     if n=='Draped sleeve' and 'flax' in sc().get('Variant','').split('+'):
      # Keep the raised inside blanket stitch off the skirt when
      # the forearm crosses the back of the hip.
      pinch+=.052*step(t,1.557,1.786)
     radius*=1.-pinch*contact
    if indexcuff:
     # Recut only the inside of the travelling sleeve. Keep enough fabric
     # near the seam to turn the cuff in against the waxed linen.
     inside=step(-si*direction.x,-.346,.589)
     pinch=step(t,.673,1.362)
     if 'indexpress' in sc().get('Variant','').split('+'):
      pinch=step(t,.48,.984)
      inside=step(-si*direction.x,-.38,.521)
      # The inside elbow flattens at belt height as the shoulder relaxes.
      tuck=1.-step(t,1.387,1.772)
      setin=.042 if S=='L' and 'slack' in sc().get('Variant','').split('+') else 0.
      radius*=1.-pinch*(.064+(.32+(.155+setin)*tuck)*inside)
     else:radius*=1.-pinch*(.063+.312*inside)
    pt=p+direction*radius+z*height*H
    if hinged and t<.79:
     # Round off the hidden sleeve head under the pin rather than
     # carrying a tubular section all the way to the apex.
     pt-=u*(-.0118*H*(1-step(t,-.32,-.071)))
     anchor=q+up@(pt-q)
     rehang=step((q.z-anchor.z)/H,-.003,.102)
     if a.edition==10:rehang=step((q.z-anchor.z)/H,-.006,.091)
     pt=q+Q().slerp(up,1.-rehang)@(pt-q)
    row.append(pt)
    if a.edition==4 and t<.392:
     b0=step(t,.389,-.146)
     pt.x-=si*.013*H*b0
     pt.z-=.0184*H*b0
     pt.y=lerp(pt.y,q.y,.166*b0)
     row[-1]=pt
    if a.edition in (25,26) and t<.74:
     ease0=step(t,.67,-.01)
     pt.y=q.y+(pt.y-q.y)*(1.-.087*ease0)+.0096*H*ease0
     pt.x+=si*.0093*H*ease0
     pt.z-=.0061*H*step(t,.153,-.205)
     row[-1]=pt
    if a.edition==10 and t<.984:
     lock=1-step(t,.14,.812)
     pt.y=q.y+(pt.y-q.y)*(1-.089*lock)+.0151*H*lock*(1-step(t,.072,.52))
     pt.x+=si*H*.0151*lock
     pt.z-=.01063*H*(1.-step(t,-.119,.222))
     row[-1]=pt
    if hinged and t<.79:
     weights.append(linear_combo('Chest','Arm.'+S,rehang))
    elif t<.22:weights.append(linear_combo('Chest','Arm.'+S,step(t,-.2,.28)))
    else:weights.append(linear_combo('Arm.'+S,'Sleeve.'+S,step(t,.70,1.27)))
   rows.append(row)
  tailored=a.edition not in (3,35) and 'couching' in sc().get('Variant','').split('+') and a.name in ('Vela','Eran')
  if tailored:
   from cast.mantua import cuff,wristband
   if n=='Draped sleeve':cuff(a,S,rows)
   if n=='Under sleeve':wristband(a,S,rows)
  elif n=='Draped sleeve' and a.lod<2:
   g=a.group('Cuff • two rows of blanket stitch')
   for h0 in (-2,-5):
    t=ts[h0];p=path(t)
    def cord(pt,rad):return pt+(pt-p).normalized()*rad
    g.rope([cord(pt,.00049) for pt in rows[h0]],.00118,a.band if a.formal else a.trim,5,loop=True)
    if a.lod==0:
     for k,pt in enumerate(rows[h0]):
      qstitch=rows[h0][(k+1)%N]
      g.rope([cord(pt,.00099),cord(pt.lerp(qstitch,.5),.00133)+v*.00174,cord(pt.lerp(qstitch,.83),.00153)],.00063,a.linen if not a.formal else a.band,4)
   go=g.finish()
   attr(go,'cut','FLOAT_VECTOR','POINT',g.v);a.bind(go,'Sleeve.'+S)
  return surfaceloft(a,n+' '+S,rows,mats,weights=weights,wrap=True,thick=.0024,subd=2 if tailored else 1,sections=lambda i,j:splits.get(i,0))
 if a.edition in (25,26):
  from atelier.sortie import sleeve
  return sleeve(a,S,si,one)
 if a.edition==9:
  from atelier.selvedge import sleeve
  sleeve(a,S,si,one);return
 if a.edition==6:
  from atelier.abbot import turn
  return turn(a,S,si,one)
 if a.edition in (5,24):
  from atelier.proctor import sleeves
  sleeves(a,S,si,one);return
 if a.edition in (2,3,7,11) or (a.edition in (18,19,21) and a.suit=='rest'):
  from atelier.voyage import sleeve
  sleeve(a,S,si,one);return
 if a.edition==35:
  from atelier.senate import bell
  bell(a,S,si,one);return
 if a.edition==17 or a.edition==13 and 'apricot' in sc().get('Variant','').split('+'):
  from atelier.pupils import half
  half(a,S,si,one);return
 if a.edition in (8,22):
  from atelier.mirial import sleeve
  sleeve(a,S,si,one);return
 if a.edition==4:
  from atelier.saffron import arm
  arm(a,S,si,one);return
 # close-fitting under-sleeve, seam and overlapping cuff
 ts=[-.245,-.12,0,.23,.41,.6,.73,.91,.97,1.,1.08,1.18,1.3,1.46,1.58,1.69,1.76,1.8,1.86,1.89,1.91,1.94,1.98,2.0]
 rs=[.018,.029,.039,.042,.041,.037,.035,.036,.034,.032,.031,.035,.036,.032,.03,.027,.024,.024,.024,.023,.022,.022,.021,.020]
 if a.edition in (14,15):
  if a.edition==14:rs=[r*(.663+.104*step(t,.869,1.)) for t,r in zip(ts,rs)]
  if a.edition==15:rs=[r*(1.154+.047*sin(t*7)-.351*step(t,1.14,1.35)) for t,r in zip(ts,rs)]
  if 'ferrulefit' in sc().get('Variant','').split('+'):rs=[r*(1.-(.138 if a.edition==15 else .058)*step(t,.854,1.291)) for t,r in zip(ts,rs)]
  one('Campaign sleeve',ts,rs,[a.coat,a.shadow],{18:1,20:1},fold=.0018 if a.edition==14 else .0039)
  if a.edition==15:
   from atelier.command import brace
   brace(a,S,si)
  return
 if a.edition==10:ts,rs=ts[14:],[r*.972 for r in rs[14:]]
 if a.child and a.edition in (0,20) and 'quarte' in sc().get('Variant','').split('+'):
  # For a raised two-hand guard the elbow folds through the deep
  # pleat of the training jacket. A short linen lining turns back
  # inside the bell. Its last 11 rows retain the full pleated wrist.
  trim=12
  rr=[r*.888*(.561 if i==0 else .838 if i==1 else 1.) for i,r in enumerate(rs[trim:])]
  one('Under sleeve',ts[trim:],rr,[a.linen,a.trim],{18-trim:1,20-trim:1},fold=.0024)
 elif indexcuff:
  trim=14
  rr=[r*c for r,c in zip(rs[trim:],(.522,.714,.893,.923,.951,.973,1.,1.,1.,1.))]
  one('Under sleeve',ts[trim:],rr,[a.linen,a.trim],{18-trim:1,20-trim:1},fold=.00184)
 elif a.child and a.edition in (0,20) and 'narrowband' in sc().get('Variant','').split('+'):
  # A linen wrist facing. The inner strip turns back up the inside of
  # the bell and tapers under the pleat. Both stitch bands remain full.
  trim=14
  rr=[r*.888*factor for r,factor in zip(rs[trim:],(.552,.778,.883,.954,1.,1.,1.,1.,1.,1.))]
  one('Under sleeve',ts[trim:],rr,[a.linen,a.trim],{18-trim:1,20-trim:1},fold=.00196)
 else:
  one('Under sleeve',ts,[r*.888 for r in rs] if a.child else rs,[a.linen,a.trim],{18:1,20:1},fold=.0024)
 armored=a.suit in ('field','knight','vigil')
 # soft upper arm cap and folded seam
 ts=[-.32,-.245,-.18,-.11,-.06,0,.09,.19,.255,.34,.4,.53,.61,.66,.76,.84,.91,.97,1.,1.05,1.09,1.15,1.23,1.29,1.35,1.41,1.48,1.56,1.62,1.68,1.74,1.81,1.835,1.851,1.88]
 rs=[.012,.028,.039,.046,.05,.055,.055,.055,.054,.054,.055,.049,.049,.051,.05,.05,.047,.049,.046,.041,.043,.047,.046,.048,.047,.045,.046,.046,.045,.047,.048,.048,.048,.049,.048]
 if a.formal:rs=[w0+max(0,t-.76)*.011 for w0,t in zip(rs,ts)]
 if a.edition==10:
  rs=[r*(.736+.112*step(t,.038,.638)+.292*step(t,.95,1.82)) for t,r in zip(ts,rs)]
 if a.child:rs=[w0*.88+max(0,t-1)*.004 for w0,t in zip(rs,ts)]
 if ('marshal' in sc().get('Variant','').split('+') and a.suit in ('field','knight','tutor')) or close_cut(a):
  rs=[r*(1.-(.265 if a.suit=='tutor' else .287)*(1-step(t,.082,.591))) for t,r in zip(ts,rs)]
 if 'twill' in sc().get('Variant','').split('+') and a.name in ('Vela','Eran'):
  # Leave uninterrupted cloth beneath the hanging shutters of the mantle.
  rs=[r*(1.-(.111 if a.name=='Eran' else .123)*(1-step(t,.062,.7))) for t,r in zip(ts,rs)]
 if armored:
  ts=ts[:24]+[1.33,1.36,1.38,1.405];rs=rs[:24]+[.047,.048,.048,.048]
 one('Draped sleeve',ts,rs,[a.coat if not a.suit in ('archive','vigil','chair') else a.mantle,a.trim,a.band],{len(ts)-3:2 if a.formal else 1,len(ts)-4:1,len(ts)-5:1,len(ts)-2:1},1 if a.child else a.part.bulk,fold=.0069 if a.child else .0048)
 if armored:
  tm=a.suit=='vigil'
  ts=[1.28,1.29,1.31,1.33,1.42,1.46,1.5,1.56,1.58,1.6,1.71,1.74,1.76,1.84,1.86,1.87,1.89,1.91,1.92,1.93]
  rs=[.039,.042,.042,.041,.039,.038,.037,.037,.038,.037,.034,.034,.033,.031,.031,.032,.032,.03,.03,.029]
  one('Vambrace',ts,rs,[a.strap if not tm else a.trim,a.black,a.gold],{1:2,2:1,4:1,7:1,8:2,11:1,14:1,15:2,16:1},fold=.0006)
  g=a.group('Shield clip '+S,.00086)
  z=(w-e).normalized();x=V((0,-1,0));y=z.cross(x).normalized();x=y.cross(z)
  with g.xf(e.lerp(w,.61),M((x,y,z)).transposed().to_quaternion(),H*(.85 if a.edition==16 and 'baldric' in sc().get('Variant','').split('+') else 1.)):
   g.rounded((0,-si*.035,0),(.026,.012,.052),.005,a.black,'XZ')
   g.rounded((0,-si*.042,0),(.019,.003,.041),.003,a.gold if tm else a.silver,'XZ')
   for i in range(4):g.block((0,-si*.044,-.013+i*.008),(.013,.002,.002),a.black)
  a.bind(g.finish(),'Sleeve.'+S)
def trousers(a,S,si):
 H=a.H;A=a.j0
 q=A('upperleg01.'+S);k=A('lowerleg01.'+S);w=A('foot.'+S)
 gown=a.suit in ('archive','envoy','elder','chair','vigil','iris') and a.form=='stand' and a.edition!=16 or a.edition in (8,22)
 n=44 if a.lod<2 else 24
 recline=a.form=='chair' and 'plication' in sc().get('Variant','').split('+')
 rows=[];weights=[]
 for t,r in [(-.1,.05),(.02,.063),(.14,.063),(.2,.061),(.34,.06),(.52,.057),(.64,.054),(.72,.054),(.86,.049),(.94,.046),(.98,.046),(1.04,.041),(1.09,.045),(1.15,.045),(1.21,.042),(1.28,.047),(1.34,.044),(1.4,.039),(1.53,.034),(1.63,.031),(1.74,.03)]:
  if gown or (recline and t<1.09):continue
  if recline and 'sheaf' in sc().get('Variant','').split('+') and t<1.28:continue
  p=q.lerp(k,t) if t<=1 else k.lerp(w,t-1)
  row=[]
  for i in range(n):
   theta=tau*i/n
   rr=r+.003*cos(8*theta+t*2)+.0021*sin(13*theta+5*t)+.003*sin(45*t+3*cos(2*theta))*step(t,.41,.94)
   if a.edition in (2,3,5,7,11,24,14,15) or (a.edition in (18,19,21) and a.suit=='rest'):
    rr*=.574+.238*step(t,.044,.57)+.13*step(t,.938,1.159)
   if a.edition==4:
    rr=(r+.0012*cos(7*theta+t*6.)+.0016*sin(61*t+3*cos(3*theta))*step(t,.56,.96))*(.71+.141*step(t,.023,.56)-.06*step(t,.896,1.21))
   if a.edition in (13,17,20):rr*=.793+.201*step(t,.211,.781)-.114*step(t,.986,1.392)
   if a.edition==16:rr*=.718+.17*step(t,-.125,.533)-.182*step(t,.882,1.417)
   if a.edition==16 and 'guardseam' in sc().get('Variant','').split('+'):rr*=.879+.121*step(t,.321,.694)
   if a.edition==14:rr*=1.-.361*step(t,.762,.996)
   pp=p.copy()
   if a.edition in (2,3,4,5,7,11,24,14,15,17,19,21) or (a.edition==18 and a.suit=='rest'):
    pp.x*=.787+.213*step(t,-.1,.537)
    pp.y-=.0067*H*(1.-step(t,-.1,.39))
   row.append(pp+V((rr*sin(theta)*.88,-rr*cos(theta)*1.08,.0031*sin(3*theta+t*5)))*H)
   if t<.31:weights.append(linear_combo('Base','Thigh.'+S,step(t,-.11,.29)))
   else:weights.append(linear_combo('Thigh.'+S,'Shin.'+S,step(t,.79,1.25)))
  rows.append(row)
 if a.edition in (25,26):
  from atelier.sortie import breeches
  breeches(a,S,si,q,k,w)
 elif a.edition==17:
  from atelier.tamarind import trousers as trainee_legs
  trainee_legs(a,S,si,q,k,w)
 elif a.edition==12:pass
 else:
  obj=surfaceloft(a,'Trouser leg '+S,rows,a.trim,weights=weights,wrap=True,rev=True)
  if a.name=='Nalo' and 'indexcuff' in sc().get('Variant','').split('+'):
   from atelier.turnup import trousers as allow
   allow(obj,0,a.name)
  if a.child and a.edition in (0,13,20) and 'turnup' in sc().get('Variant','').split('+'):
   from atelier.turnup import trousers as inset
   cues=sc().get('Variant','').split('+')
   inset(obj,a.edition,a.name,'herringbone' in cues,'chalkline' in cues)
 # Foot lasts are modelled from the sole up, heel under the ankle.
 wrel=w.z/H+.015
 g=a.group('Fitted boot '+S)
 with g.xf(w-Z*(wrel*H),s=H):
  g.rounded((0,.006,.008),(.055,.052,.016),.008,a.black)
  levels=[(.002,.032,.076,-.046),(.005,.034,.077,-.046),(.011,.034,.078,-.046),(.014,.033,.077,-.045),(.016,.032,.076,-.045),(.022,.031,.075,-.045),(.03,.031,.068,-.04),(.035,.03,.044,-.016),(.05,.028,.034,-.004),(.061,.027,.031,.002),(.068,.028,.032,.002),(.074,.027,.03,.002)]
  boots=[]
  for z,rx,ry,cy in levels:
   vs=[]
   for i in range(n):
    t=tau*i/n
    def cs(x):return math.copysign(abs(x)**.75,x)
    vs.append((rx*cs(sin(t))*(1+.117*cos(t)),-ry*cs(cos(t))+cy,z))
   boots.append(vs)
  if a.edition==14:
   from atelier.command import patina
   g.rows(boots,[a.black]*3+[patina(True,2)]*4+[a.coat]*4,sm=True,cap=True)
  else:g.rows(boots,[a.black]*3+[a.strap]*8,sm=True,cap=True)
 ob=g.finish();a.bind(ob,'Boot.'+S);attr(ob,'cut','FLOAT_VECTOR','POINT',g.v)
 rows=[]
 for t,r in [(0,.029),(.04,.028),(.095,.031),(.14,.031),(.17,.033),(.21,.035),(.29,.035),(.36,.037),(.45,.04),(.53,.045),(.63,.048),(.71,.049),(.732,.049),(.74,.051),(.77,.051),(.8,.05)]:
  if a.edition==14:
   if t>.387:continue
   r*=.884
  if gown and t>.55:continue
  if recline and t>.738:continue
  if recline and 'sheaf' in sc().get('Variant','').split('+') and t>.552 and a.suit in ('elder','chair','iris','ochre'):continue
  if recline and 'tailored' in sc().get('Variant','').split('+'):
   r*=1.-.216*step(t,.27,.641)
  if a.edition==16:r*=.998-.126*step(t,.714,.809)
  if a.edition in (4,12):r*=.821+.139*step(t,.37,.12)
  if a.edition in (25,26):r*=.892+.123*step(t,.37,.12)
  p=w.lerp(k,t)
  rows.append([p+V(((r+sin(6*i*tau/n+3*t)*.0012)*sin(i*tau/n)*.91,-r*cos(i*tau/n)*1.06,.0014*sin(2*i*tau/n)))*H for i in range(n)])
 surfaceloft(a,'Boot leather '+S,rows,[a.strap,a.black,a.gold],bone='Shin.'+S,wrap=True,thick=.002,sections=lambda i,j:1 if i in [2,3,11,13] else (2 if i==12 and a.formal else 0))
def panels(a,bod):
 H=a.H
 wide=a.suit in ('archive','envoy','elder','chair','vigil','iris')
 long=a.suit in ('tutor','archive','vigil','elder','envoy','chair','sand','sable','iris','ochre','rest','field')
 z0=bod.mid-.006
 relief_cast=a.style.get('monument',False)
 # All panels cut against one shared walking cone. Pleats sampled in material space.
 def sample(theta,z,layer=0):
  v=max(0,z0-z)
  u=sat(v/.52);ease=step(v,0,.082)
  rx=.106*bod.b+.061*(1-math.exp(-4.1*v))+.031*u
  ry=.081*bod.b+.05*(1-math.exp(-4.8*v))+.033*u
  q=theta+sin(theta*2+1.1)*v*.197+sin(11*v)*.024+.031*sin(6*theta+3*v)+.011*sin(17*theta+v*7)
  amp=.002+.0082*ease+.0099*u
  fold=amp*(.51*cos(q*10+v*2)+.35*sin(q*17+v*1.8)+.19*cos(q*27-v*3.2)+.15*sin(39*q+.7))
  fold+=.0021*math.exp(-v*11)*sin(101*v+4*q)+.0019*sin(53*v+3*sin(3*q+1)+q)*math.exp(-v*4)+.0016*sin(29*q-6*v)*ease
  if a.edition in (14,15):
   fold*=1.24
   pull=.839*cos(theta+.33)*v*35+3.7*theta+3.*sin(3.*theta+.54)+.917*ease
   fold+=.00426*(cos(pull)+.445*sin(2.*pull)+.266*cos(5.84*pull))*step(v,.017,.081)*step(v,.178,.061)
   fold-=.0051*(.5+.5*cos(16.*theta+sin(6.*theta+1.26)*.86+.652*v))**5*ease
  if relief_cast:
   # Chisel a narrow cleft into each broad return. Carry the same fold
   # phase through adjacent layers to leave room for the overlay.
   az=theta+.088*sin(theta*3+1.33)*v+.036*cos(theta*6+v*2.41)+.009*sin(7*theta-v*12)
   phase=az*17+.844*sin(8*az+1.116)+1.24*v+.111*sin(15*v+theta)
   sharp=(.5+.5*sin(phase))**3
   cleft=(.5+.5*sin(phase+2.015))**5
   extent=.687+.181*sin(5*az+v)+.153*cos(7*az+1.)
   fold=.694*fold+(.34+extent)*(.005+.016*ease+.005*u)*(sharp-.842*cleft-.082)
   fold+=.0028*sin(7*theta-4*v)*ease+.00195*sin(2*phase-1.84)*smooth(u)
  if a.edition==16:
   rx-=.012*ease+.014*u
   ry-=.008*ease+.006*u
   drape=theta*5.2+v*2.32+.541*sin(9.3*theta+3.*v)
   fold+=.0068*ease*sin(drape)-(.0028+.0061*ease)*abs(cos(drape*1.61))**7*ease+.0021*step(v,.24,.068)*cos(71*v+3.57*sin(theta*3.78+.62))
  offset=fold+layer*(.004+.008*step(v,.005,.087)+.005*u)
  # Take in the side seams under the resting hand. The fabric falls free
  # again below the knuckles, and the excess in front carries a stride.
  relief=step(v,.012,.121)*step(v,.387,.194)
  taper=(.013+.0094*layer)*relief*step(abs(sin(theta)),.36,.871)
  if a.name not in ('Oren','Suvi','Eran','Issa','Nalo','Vela') or a.form!='stand':taper=0
  if a.edition==16 and 'baldric' in sc().get('Variant','').split('+'):
   taper+=.0157*step(v,.381,.195)*abs(sin(theta))
  if 'yield' in sc().get('Variant','').split('+') and a.name in ('Oren','Eran') and a.suit in ('field','knight'):
   # The field robe is cut closer at the thigh and flares above the knee.
   taper+=.0108*step(v,.019,.114)*step(v,.291,.192)*step(abs(sin(theta)),.41,.876)
  x=(rx+offset-taper)*sin(theta)
  y=-.012-(ry+offset)*cos(theta)+.012*u**2
  k=step(v,0,.31)
  front=sat(.56+.58*cos(theta))
  s=step(sin(theta),-.42,.42)
  w={'Base':1-k,'Hem':k*(1-front),'Fold.L':k*front*s,'Fold.R':k*front*(1-s)}
  return V((x,y,z))*H,w
 def one(label,end,m,layer,opening=0,spread=0,tail=0):
  n=round((z0-end)*77)+8 if a.lod<2 else 17
  N=108 if a.lod<2 else 52
  if a.edition in (14,15,16) and a.lod<2:n,N=41,152
  if relief_cast:
   n,N=47,192
   if layer==0:end=.053
   if layer==2:end=.046;tail=.01
  rows=[];wts=[]
  for j in range(n):
   f=j/(n-1);t=f*(.87+.13*f)
   if j==n-2:t=1-.0032/(z0-end)
   if relief_cast and j==n-5:t=1-.019/(z0-end)
   if j==n-3:t=1-.008/(z0-end)
   if j==n-4:t=1-.012/(z0-end)
   row=[]
   for i in range(N):
    edge=opening+spread*t
    theta=lerp(edge,tau-edge,i/(N-1)) if opening else tau*i/N
    z=lerp(z0,end,t)+(.011*sin(theta*3+.71)+.003*sin(theta*12)+.007*cos(theta+1.26)-tail*(.5-.5*cos(theta)))*t
    p,w=sample(theta,z,layer)
    row.append(p);wts.append(w)
   rows.append(row)
  mats=[m,a.trim,a.band]
  embroidered=a.edition==16 and layer==1
  if embroidered:
   from atelier.cutter import decorated
   mats.append(decorated('Sentinel • twin pennants','#ddd0af','#c88d42','Plume.png',.374))
  def select(i,j):
   if relief_cast:
    if i in (n-3,n-5) or opening and j in (0,N-2,3,N-5):return 1
    if layer==2 and (i==n-4 or j in (1,N-3)):return 2
    return 0
   if embroidered and min(j,N-2-j)<.095*(N-1):return 3
   if (i==n-3 or (opening and j in (0,N-2))):return 1
   if (i==n-4 or (opening and j in (1,N-3))) and wide and layer==2:return 2
   if (i==n-5 or (opening and j in (2,N-4))) and wide:return 1
   return 0
  obj=surfaceloft(a,label,rows,mats,weights=wts,wrap=not opening,rev=True,thick=.0028,sections=select)
  if embroidered:
   uv=np.array([(sat(min(j,N-1-j)/(.095*(N-1))),1-i/(len(rows)-1),0.) for i in range(len(rows)) for j in range(N)],'f')
   attr(obj,'loom','FLOAT_VECTOR','POINT',uv)
  if a.edition in (14,15,16) or (not a.edition and not a.child and 'balance' in sc().get('Variant','').split('+') and a.name=='Nalo') or a.child and {'phrase','turnup'}.intersection(sc().get('Variant','').split('+')):
   from atelier.flow import press
   press(a,obj,N,layer)
 if a.edition==16:
  one('Drill • mantle lining',.371,a.coat,0,.0,.0,.033)
  one('Drill • upper wings',.282,a.linen,1,.034,.189,.026)
  one('Drill • full coat',.074,a.mantle,2,.63,.384,.027)
  return
 if a.edition in (14,15):
  one('Split tabard lining',.331,a.coat,0)
  one('Eight gore surcoat',.303 if a.edition==14 else .278,a.mantle,1,.012,.169 if a.edition==14 else .223,.004)
  return
 one('Inner gown' if wide else 'Inner facing',.094 if wide else .354,a.coat if wide else a.mantle,0)
 one('Wrap over hip',.288 if a.child else (.263 if wide else .304),a.linen if a.suit=='vigil' else a.coat,1,.015,.184 if wide else .124,.012)
 if long:one('Outer traveling coat',.076 if wide else .152,a.mantle,2,.64,.098,.022)

def costume(a):
 dress(a,a.suit)
 b=Bodice(a)
 a.bodice=b
 for si,S in SIDES:
  sleever(a,S,si)
  if a.form!='lotus':trousers(a,S,si)
 if a.form=='stand':panels(a,b)

 from cast.regalia import regalia
 regalia(a)
