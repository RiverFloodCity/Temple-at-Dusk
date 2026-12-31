"""Couture pieces, field armour and the silent guard's mask."""
from cast.rig import *
from cast.costume import surfaceloft, fabric
from lib.finish import *
from lib.ornament import *
def applied(a,g,bone=None,w=None):
 if not g.v:return None
 o=g.finish()
 attr(o,'cut','FLOAT_VECTOR','POINT',g.v)
 # finish bevels before the rigid transform. This keeps topology stable for subframe blur.
 bind(o,a.armature,bone,w)
 return o
def capelet(a):
 b=a.bodice;H=a.H;n=128 if a.lod<2 else 66
 env=a.suit=='envoy';vig=a.suit=='vigil';arc=a.suit=='archive'
 ceremonial=a.suit in ('chair','elder') or a.name=='Thenn'
 # shoulder collar: an elongated prow at the breast with a dip between the shoulder blades
 ts=[0,.006,.028,.05,.072,.12,.21,.31,.44,.59,.68,.73,.76,.8,.83,.85,.875,.898,.92,.967,.984,1.]
 rows=[];weights=[]
 def sample(v,t):
  front=max(0,cos(t));back=max(0,-cos(t))
  E=sin(t)
  if arc:width=.118+.019*E
  elif vig:width=.154
  else:width=.158 if env else .148
  drape=.039+(front**2)*(.033 if vig else .038)+(.057 if env else .029)*front**19+(.03 if not arc else .05)*back**5
  if arc:drape+=.028*(-.49-.83*E)*front
  if vig:drape+=.048*max(0,1-abs(E)*1.75)-.029*front**19
  if env:drape+=.021*abs(E)**1.7+.012*front
  if ceremonial:drape+=.023*sin(t+.2)+.012
  if ceremonial:drape+=.021+.013*back
  if a.name=='Thenn':width=.171;drape+=.007-.027*sin(t+.2)+.017*front**6
  start=.004 if env else .001
  z=b.top+start-.008*cos(t)-drape*v**1.64
  w=lerp(.043,width,sin(v*pi*.5))
  if arc:w=lerp(.045,width,v**.87)
  d=lerp(.046,.129 if cos(t)>0 else .109,v**.88)
  cy=lerp(b.cy,-.016,v)
  if front>.01:
   z+=v**2*.0025*sin(9*t)
  ridge=(.002*sin(10*t+v*2.1)+.0015*sin(19*t+v*.88)+.001*sin(35*t))*v
  ridge+=.0016*sin(v*31+sin(8*t)*1.84)*v
  return V(((w+ridge)*sin(t),cy-(d+ridge)*cos(t),z+ridge))*H
 for j,v in enumerate(ts):
  r=[]
  for k in range(n):
   t=tau*k/n
   p=sample(v,t);r.append(p)
   # Only outer corners follow raised arms. The rest hangs from the sternum.
   side='L' if sin(t)>0 else 'R'
   weights.append(linear_combo('Chest','Arm.'+side,.34*step(abs(sin(t)),.77,1)*step(v,.57,.98)))
  rows.append(r)
 def ix(i,j):
  if i in (1,14,18,20):return 2
  if i in (2,12,13,15,16,17,19):return 1
  if i in (3,11):return 3
  return 0
 silk=fabric({'archive':'70503a','envoy':'244351','vigil':'e3dbbf','chair':'542436','elder':'723f29','sable':'453936'}.get(a.suit,'685746'),'jacquard')
 ob=surfaceloft(a,'Shoulder mantle · double brocade',rows,[silk,a.mantle,a.band,a.trim],weights=weights,wrap=True,subd=1,thick=.0041,sections=ix,rev=True)
 if a.lod>1:return
 if env and 'constellations' in sc().get('Variant','').split('+'):
  from cast.goldwork import constellations
  constellations(a,rows,weights,ts)
 else:
  g=a.group('Hand sewn filigree')
  # Repeating couching follows warp and weft. Knotwork is actual geometry.
  def add(t,u):
   return sample(u,t)+V((.0015*sin(t),-.0018*cos(t),.0016))*H
  for j in range(0,58,2 if arc else 1):
   t=j*tau/58;d=tau/58
   path=[add(t+step*(1.67 if arc else 1),.53+dv*(.43 if arc or vig else 1.)) for step,dv in [(0.,.17),(.34*d,.033),(.37*d,-.026),(0,-.274),(-.37*d,-.026),(-.34*d,.033)]]
   g.rope(path,H*(.0006 if env else .00048),a.band,6,loop=True)
   if j%2==0 or env:
    g.oval(add(t,.514),.00138*H,a.gold if not arc else a.trim,9,5)
   g.rope([add(t+d*.44,.64),add(t+d*.50,.56),add(t+d*.54,.39)],H*.00048,a.gold if env else a.linen,5)
  applied(a,g,w=[linear_combo('Chest','Arm.'+('L' if p[0]>0 else 'R'),.15*step(abs(p[0])/H,.11,.146)) for p in g.v])
 g=a.group('Orders • enamel and gold',.00029)
 q=sample(.78,-.53 if arc else .29 if ceremonial else 0)
 with g.xf(q,(1.025,0,-.53 if arc else .29 if ceremonial else 0),H):
  r=.017 if not vig else .021
  g.cyl((0,0,.00187),r,.0048,a.gold,32)
  g.cyl((0,0,.00435),r*.89,.0022,a.black,32)
  g.hoop((0,0,.0056),r*.86,.00068,a.gold,42,8)
  if vig:wing(g,(0,0,.00563),r*.87,.0011,a.gold,a.silver)
  else:
   wheel(g,(0,0,.00542),r*.8,.00096,a.gold,a.silver,N=10,full=False)
   g.oval((0,0,.0067),(.0056,.0056,.00264),a.gem,20,9)
 applied(a,g,'Chest')
def pauldron(a):
 H=a.H;worn=a.suit=='field'
 shell=surface('Field cuirass • chalk' if worn else 'Field cuirass • midnight','#9c9281' if worn else '#393943',.412,.57,'concrete_floor_worn_001',.237,.218,.00031,variation=.07)
 edge=mat('Field cuirass • pale rim','#d1cab8',.312,.61)
 if 'marshal' in sc().get('Variant','').split('+'):
  from cast.plates import dress_uniform
  return dress_uniform(a,shell,edge)
 for si,S in SIDES:
  q=a.j0('upperarm01.'+S)
  g=a.group('Shoulder lames '+S,.0006)
  with g.xf(q,(-.04,.155*si,0),H):
   for tier in range(3):
    h=.057-.025*tier;R=.074-.002*tier
    rows=[]
    for v in [0,.1,.36,.64,.83,.89,.96,1]:
     row=[]
     for t in np.linspace(-1.54,1.91,37):
      r=R*(1-.82*(1-v)**1.7 if tier==0 else .969-.10*(1-v))
      z=h-.036*v-.021*(abs(sin(t)))**4
      row.append((r*si*cos(t)-.011*si,r*sin(t),z))
     rows.append(row)
    g.rows(rows,[shell,shell,shell,shell,edge if tier==1 else a.strap,shell,a.black],wrap=False,sm=True,rev=si==1)
    g.rope(rows[-1],.00162,a.black,7)
   if si==1:
    with g.xf((.03,-.059,.013),(pi*.5,0,.59),1):
     g.cyl((0,0,0),.0165,.003,a.black,29)
     wing(g,(0,0,.0014),.014,.0012,edge,a.gold)
  wg=[linear_combo('Chest','Arm.'+S,step(q.z-p[2],-.053*H,.092*H)) for p in g.v]
  applied(a,g,w=wg)
def vigil(a):
 from cast.features import hands
 H=a.H;b=a.bodice
 hands(a,a.strap)
 # Ceremonial cowl. One continuous folded edge under the chin.
 pewter=surface('Vigil • kiln enamel','#ccc3a6',.276,.14,'white_plaster_02',.183,.127,.00011,Coat_Weight=.41,Coat_Roughness=.27)
 shade=mat('Vigil • obsidian','#0f1014',.176,.539,Coat_Weight=.39)
 join=surface('Vigil • leather joint','#392a24',.43,.22,'brown_leather',.3,.2,.00031)
 bronze=surface('Vigil • antiqued brass','#b68136',.347,.69,repeat=.22,bump=.00021)
 pale=mat('Vigil • rim','#f2d797',.311,.59)
 hood=fabric('d2c3a3')
 web=fabric('90754f','jacquard')
 c=a.j0('head')
 g=a.group('Guard • liner')
 with g.xf(c,s=H):
  g.oval((0,.0,.013),(.056,.074,.072),join,48,32)
  g.oval((0,-.013,-.025),(.045,.049,.066),join,36,26)
 applied(a,g,'Head')
 # Width and transverse bend vary down the face. Vents sit on raised cheek panels.
 profile=[(-.053,.014,.052,.016),(-.049,.028,.065,.03),(-.041,.038,.074,.035),(-.022,.047,.082,.042),(-.009,.049,.084,.046),(.003,.049,.084,.048),(.014,.051,.081,.049),(.024,.052,.079,.052),(.032,.051,.077,.049),(.048,.047,.07,.047),(.065,.034,.049,.035),(.07,.013,.04,.029)]
 def mask(x,z,t=0):
  w,d,bend=[np.interp(z,[k[0] for k in profile],[k[j] for k in profile]) for j in [1,2,3]]
  q=min(1.012,abs(x/w))
  return V((x,-d+bend*(.7*q**1.86+.3*q**6.1)-t,z))
 g=a.group('Vigil • porcelain',.00027)
 with g.xf(c,s=H):
  rows=[]
  for z in np.linspace(-.053,.069,58):
   w=np.interp(z,[k[0] for k in profile],[k[1] for k in profile])
   rows.append([mask(w*t,z) for t in np.linspace(-1,1,53)])
  g.rows(rows,pewter,wrap=False,sm=True)
  g.rope(rows[0],.002,bronze,8)
  for si in (-1,1):
   # almond slits in bronze flanges
   for h,m in [(1.1,bronze),(.76,shade)]:
    band=[]
    for t in np.linspace(0.,1.,26):
     x=(.0045+.0409*t)*si;z=.018+.001*sin(t*pi)+.006*t
     r=(.001+.0041*sin(pi*t)**.67)*h
     band.append([mask(x,z+k*r,.0032 if m==shade else .00166) for k in (-1,1)])
    g.rows(band,m,wrap=False,sm=True,rev=si<0)
   path=[mask(si*x,z,.002) for x,z in spline([(.006,.022),(.011,.024),(.028,.026),(.042,.029),(.049,.035)],5)]
   g.rope(path,.00119,pale,7)
   for j in range(3):
    path=[mask(si*x,z,.00175) for x,z in spline([(.004+j*.003,-.045+j*.002),(.008+j*.005,-.029),(.015+j*.007,-.016),(.021+j*.007,.003),(.045+j*.002,.014)],6)]
    g.rope(path,.0012 if j==1 else .0007,bronze if j!=1 else pale,7)
   for j in range(4):
    x=(.029+j*.00276)*si
    z=-.016+j*.0034
    g.rope([mask(x,z,.0015),mask(x+si*.003,z+.009,.0015)],.00092,shade,7)
   with g.xf((.047*si,-.026,.004),(0,si*pi/2,0)):
    g.cyl((0,0,.001),.021,.012,bronze,22)
    g.band((0,0,.009),.016,.02,.006,pale,24)
    g.cyl((0,0,.009),.015,.005,join,22)
  path=[mask(0,z,.0026) for z in np.linspace(-.039,.067,50)]
  g.rope(path,[.0009+.0022*sin(k/49*pi)**2 for k in range(50)],bronze,9)
  for z in [-.021,-.016,-.011,-.006]:
   for si in [-1,1]:
    g.rope([mask(si*.0037,z,.0017),mask(si*.008,z+.002,.0017)],.00086,shade,7)
  g.oval(mask(0,.037,.0034),(.003,.0019,.012),pale,15,10)
 applied(a,g,'Head')
 # Mantled hood, highest near the brow, falling away into large folds at the nape
 rows=[];wts=[]
 for j in range(49):
  s=j/48
  row=[]
  for i in range(89):
   u=(i/88-.5)*pi*1.472
   r=.069-.006*s+.023*abs(sin(u))**5*s+.019*s**3
   q=(.0036*sin(8*u+.5*s)+.0021*sin(17*u+s*3)+.0014*cos(23*u))*(.33+.67*s)
   x=(r+q)*sin(u)
   z=.020+(.068+q)*cos(u)-.047*s**2-.024*s**5
   y=-.083+.155*s+.044*sin(u)**2*(1-s)
   z+=.008*cos(s*pi*2.3+u*1.9)*s
   y+=.01*cos(3*u)*s
   if i<7 or i>81:
    y+=.036*step(abs(u),1.94,2.31)
    z-=.027
   row.append(c+V((x,y,z))*H)
   wts.append(linear_combo('Head','Chest',.52*step(s,.35,1)))
  rows.append(row)
 surfaceloft(a,'Cowl • folded linen',rows,[hood,web,a.band],weights=wts,subd=1,thick=.005,sections=lambda i,j:2 if i in (0,4) else 1 if i in (1,2,3,6) else 0)
def regalia(a):
 if a.form=='lotus':return
 if a.suit in ('archive','envoy','vigil','chair','elder') or a.name=='Thenn':capelet(a)
 if a.suit in ('field','knight'):pauldron(a)
 if a.suit=='vigil':
  if a.edition==16:
   from atelier.vigil import vest
   vest(a)
  else:vigil(a)

