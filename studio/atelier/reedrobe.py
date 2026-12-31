"""A short, densely woven brown surcoat and a weathered, open mantle for
the elder. Wear is strongest on the bound front edge and the undersleeve."""
from atelier.cutter import *
from math import exp
def wool(kind):
 name='Worn wool • '+kind
 if db.materials.get(name):return db.materials[name]
 lo,hi={'coat':('6b4b35','b49876'),'turn':('664431','a5825e'),'binding':('94724c','baa180'),'robe':('392119','65402e'),'obi':('553622','8a6243'),'fault':('41291f','80573a')}[kind]
 m,g=startmat(name,lo)
 n=g.node('Attribute',attribute_name='cut').outputs['Vector']
 uv=g.vec('MULTIPLY',n,(5.42,)*3)
 w=g.wire(g.node('RGBToBW'),g.tex(findmap('rough_linen','disp'),uv,'Non-Color',box=True))
 fleck=g.noise(n,834.,4,.723,.291)
 yarn=g.noise(g.vec('MULTIPLY',n,(.61,.71,1.28)),1386.,2.,.636,.788)
 pull=g.noise(n,67,4,.691)
 cloud=g.noise(n,23,4,.776,.645)
 tint=g.mix(lo,hi,g.map(g.add(g.mul(pull,.348),g.mul(cloud,.652)),.298,.667,0.,1.))
 thick=g.add(g.mul(fleck,.45),g.mul(yarn,.31),g.mul(w,.24))
 tint=g.tint(tint,g.madd(thick,1.331,.341))
 bump=g.bump(w,.0011,.736)
 bump=g.bump(fleck,.000614,.664,bump)
 bump=g.bump(yarn,.000411,.461,bump)
 g.result(g.bsdf(tint,g.madd(fleck,.21,.503),.013,bump,Sheen_Weight=.23,Sheen_Roughness=.733,Sheen_Tint=mix(hi,'fff3dd',.29),Specular_IOR_Level=.107))
 return m
def belt(a):
 rows=[];W=[]
 for u in np.r_[0.,.02,.044,np.linspace(.064,.961,29),.982,1.]:
  row=[]
  for t in np.linspace(-pi,pi,102,endpoint=False):
   h=.0054*sin(1.28*t+.263)+.0022*sin(3.17*t-.48)
   z=.363+.0585*(u-.5)+h+.0021*cos(5*t+u*3.73)
   pinch=.00219*sin(21.*u+2.7*sin(t+.4))+ .0029*cos(10.8*u-1.37*sin(2*t+.42))
   ridge=.0014*cos(34.*u+2.77*cos(3*t))+.0014*cos(51*u+t)
   extra=.0053*(.5+.5*cos(t+.912))**7
   r=.099+pinch*.78+ridge+extra*.56-.0073*step(abs(sin(t)),.416,.969)
   if a.seated:
    z-=.0037*step(u,.41,.0)
    r+=.0021*step(u,.26,.02)
   row.append(V((r*sin(t),.002-(r-.0093)*cos(t),z)));W.append(linear_combo('Base','Chest',.478*step(z,.329,.398)))
  rows.append(row)
 surfaceloft(a,'Cloth • wound sash',rows,[a.obi,a.fault],weights=W,wrap=True,thick=.00328,
  sections=lambda i,j:int(i==1 or i==len(rows)-3))
def torso(a):
 n=128
 rows=[];W=[]
 for z,ar,br,cy in spline([(.317,.089,.082,.002),(.335,.092,.082,.003),(.362,.09,.079,.004),(.387,.093,.083,.005),(.403,.098,.09,.003),
   (.431,.101,.086,-.002),(.45,.106,.082,-.009),(.467,.103,.076,-.009),(.48,.088,.071,-.011),(.489,.065,.063,-.014),
   (.493,.059,.056,-.015),(.496,.057,.056,-.015),(.503,.056,.053,-.016),(.506,.055,.052,-.016)],5):
  row=[]
  for t in np.linspace(-pi,pi,n,endpoint=False):
   high=step(z,.435,.487)
   pivot=.48*sin(17*t+43*z)+.21*sin(22*t-33*z)+.3*cos(9*t+.9+24*z)
   r=.0042*pivot+.0023*cos(311.*z+t*4.+sin(6*t))*step(z,.421,.387)
   rise=.0087*high*max(0.,cos(t))**3
   shrink=.997-.081*step(z,.412,.369)
   row.append(V(((ar+r)*sin(t)*shrink,cy-(br+r)*cos(t)*shrink,z-rise)))
   W.append(linear_combo('Base','Chest',step(z,.331,.44)))
  rows.append(row)
 surfaceloft(a,'Cloth • shirt',rows,[a.robe,a.fault,a.obi],weights=W,wrap=True,thick=.00342,sections=lambda i,j:1 if i>49 else 2 if i==48 else 0)
 # Press the underlap into the chest. The facing side sits a stitch proud.
 for s in (-1,1):
  rows=[]
  for u in np.linspace(0.,1.,56):
   row=[]
   for h in np.linspace(-1.,1.,17):
    z=lerp(.426,.495,u)-h*.0024
    x=s*(-.022+.066*u+.0127*h)
    theta=asin(x/.105)
    fr=-.0995+.018*step(u,.538,1.)+.021*step(u,.762,1.)-.0023*s
    y=fr+.087*(1.-cos(theta))-.0011*cos(6*h+4.72*u)+.029*step(u,.361,.0)+.012*step(u,.275,.053)
    row.append(V((x,y,z)))
   rows.append(row)
  surfaceloft(a,'Cloth • stand collar',rows,[a.fault,a.robe],bone='Chest',rev=s<0,thick=.00237,sections=lambda i,j:int(j in (0,2)))
def pants(a,si,S):
 rows=[];W=[]
 profile=[(.058,.043,.052),(.083,.052,.063),(.108,.056,.066),(.141,.058,.066),(.159,.057,.061),(.192,.059,.073),(.229,.056,.077),(.274,.057,.083),(.301,.059,.086),(.336,.059,.069)]
 for z,rx,ry in spline(profile,4):
  row=[]
  for t in np.linspace(-pi,pi,61,endpoint=False):
   x=lerp(.077,.044,step(z,.074,.301))*si
   y=.011-.024*step(z,.05,.159)*step(z,.344,.159)
   q=.0047*sin(7.*t+28.*z)+.0036*cos(11.*t-17*z)+.00525*cos(281*z+2*sin(t*4.))
   row.append(V((x+(.658*rx+q*.443)*sin(t),y-(.684*ry+q*.491)*cos(t),z+.005*cos(t+.39))))
   W.append(linear_combo('Shin.'+S,'Thigh.'+S,step(z,.132,.191)))
  rows.append(row)
 surfaceloft(a,'Cloth • breeches '+S,rows,a.robe,weights=W,wrap=True,thick=.00233)
def skirt(a):
 rows=[];W=[]
 for v in np.r_[0.,.006,.017,.024,np.linspace(.036,1.,51)]:
  row=[]
  for t in np.linspace(-pi,pi,137,endpoint=False):
   q=t+.052*cos(3*t+v)+.036*sin(5*t-1.39*v)
   h=step(v,.981,.042)
   l=step(v,.012,.366)
   down=.0093*cos(t+1.56)+.0142*sin(2*t+1.28)+.0051*cos(8.*q)
   z=lerp(.056,.366,v)+down*(1.-l)
   fold=.00541*(cos(12*q+.818*v)+.71*cos(22*q-2.1*v)+.4*cos(26*q-.554*v))
   r=fold*(.69+h)+.0031*cos(v*41.+q*3.)*step(v,.784,.974)
   rx=.091+.044*h+.011*step(v,.987,.822)
   ry=.078+.039*step(v,.967,.311)
   x=(rx+r)*sin(q)-.0068*sin(q)*step(v,.836,.971)
   y=.007-(ry+r-.0071*step(v,.835,.959))*cos(q)
   row.append(V((x,y,z)));W.append(linear_combo('Base','Hem',.82*step(v,.887,.054)))
  rows.append(row)
 surfaceloft(a,'Cloth • skirt',rows,[a.robe,a.fault],weights=W,wrap=True,thick=.0031,sections=lambda i,j:int(i in (1,3)))
def mantle(a):
 rows=[];W=[]
 n=158 if a.lod<2 else 81
 profile=[(.018,.204,.157,.029),(.021,.205,.157,.03),(.029,.204,.156,.028),(.046,.201,.153,.026),(.146,.181,.147,.019),
  (.243,.153,.132,.016),(.313,.132,.119,.013),(.37,.118,.109,.007),(.403,.117,.109,.002),
  (.442,.122,.107,-.005),(.465,.128,.099,-.01),(.482,.119,.091,-.011),(.49,.094,.086,-.012),
  (.496,.076,.077,-.014),(.5,.069,.066,-.017),(.504,.063,.064,-.017)]
 for i,(z,rx,ry,cy) in enumerate(spline(profile,6)):
  row=[]
  for j,f in enumerate(np.linspace(-1.,1.,n)):
   h=abs(f)
   flare=step(z,.429,.031)
   lap=step(z,.335,.489)
   shoulder=step(z,.423,.475)
   roll=step(h,.854,.987)
   allowance=.679-.177*lap-.131*step(z,.469,.506)-.041*flare
   t=(pi-allowance)*f
   q=t+.092*sin(3.*t-z*4.31)+.051*cos(4*t-3.76*z)+.084*sin(z*11.28+f+.569)
   f0=(.617*cos(q*12+z*1.71)+.303*cos(q*19-1.71*z)+.321*sin(q*33+.84*z)+.148*sin(q*42-2*z))
   peak=max(0.,sin(24.*q+4.93*z))**4
   r=(.0079+.0191*flare)*(f0-.293*peak)
   r+=.00181*cos(t*7.+z*59.74)+.00258*sin(74.4*z+8.71*t)
   r+=.0033*sin(236.*z+2.*sin(t*7.1))*step(z,.417,.477)
   r*=1.-.443*shoulder
   r+=.0057*exp(-((h-.939)/.019)**2)+.00268*exp(-((h-.993)/.011)**2)
   r-=.0052*exp(-((h-.902)/.024)**2)
   x=(rx+r)*sin(t)
   y=cy+(ry+r)*cos(t)
   y-=.0297*step(h,.634,.9)*step(z,.19,.037)
   x*=1.+.058*step(z,.14,.022)*step(h,.432,.81)
   y-=.029*roll+.0172*step(h,.571,.852)*step(z,.475,.362)
   x*=1.-.026*step(h,.659,.9)*step(z,.211,.33)*step(z,.471,.407)
   z0=z-.0051*step(z,.084,.018)+.0059*sin(t*11.1+z*8.24)*step(z,.154,.03)+.0032*cos(t*4.-z*8.)
   z0+=.0061*cos(t*5.718+z*9.7)*shoulder
   z0-=.0067*sin(t)**2*shoulder+.011*roll*shoulder
   z0+=.0166*step(z,.454,.505)*step(h,.979,.521)
   z0-=.0081*step(h,.897,.997)*step(z,.458,.496)
   if a.seated:
    from atelier.reedseat import openfold
    x,y,z0=openfold(a,z,x,y,z0,t,h,r)
   w=step(z,.3,.437)
   row.append(V((x,y,z0)))
   W.append({'Chest':w,'Base':(1.-w)*step(z,.0,.311),'Hem':(1.-w)*step(z,.311,.0)})
  rows.append(row)
 surfaceloft(a,'Cloth • full mantle',rows,[a.coat,a.binding,a.turn],weights=W,rev=True,thick=.00417,
  sections=lambda i,j:2 if j in (0,n-2) or i<2 else 1 if i in (3,6) or j in (2,n-4,7,n-9) else 0)
 hood(a)
def hood(a):
 rows=[]
 for v in np.r_[0.,.016,.031,.047,.061,np.linspace(.083,1.,43)]:
  row=[]
  for h in np.linspace(-1.,1.,112):
   t=h*1.772
   d=abs(h);c=sin(t);val=cos(t)
   z=.481-.022*d-.148*(1.-d**1.716)*(.686+.449*sin(pi*(v+.117))-.706*step(v,.57,1.))
   w=.0086*cos(17.73*v+h*5.81)+.0047*sin(23.86*v+9.*h)+.0031*cos(v*35.+h*7.7)
   w+=.0043*cos(v*7.-11*h)+.0052*sin(t*7.23+v)
   x=(.089+.022*sin(pi*v)+w-.021*step(v,.574,1.))*c
   y=.022+.107*val+.051*sin(pi*v)+w-.067*step(v,.617,.989)
   z+=.00824*sin(t*4.71-.77)+w*step(v,.347,.011)
   if a.form=='chair':y-=.042*step(y,.057,.192)
   row.append(V((x,y,z)))
  rows.append(row)
 surfaceloft(a,'Cloth • open hood',rows,[a.coat,a.turn,a.binding],bone='Chest',rev=True,thick=.00424,
  sections=lambda i,j:2 if i in (0,3) else 1 if i==1 else 0)


def sleeves(a,s,S):
 top,el,w=[a.j0(k+'.'+S) for k in ('Arm','Sleeve','Palm')]
 u=(el-top);v=(w-el)
 def point(t):
  if t<.687:return top+t*u
  if t>1.313:return el+(t-1)*v
  b=step(t,.687,1.313)
  return (top+t*u).lerp(el+(t-1)*v,b)
 for inner in [False,True]:
  knots=[
   (-.431,.017),(-.369,.034),(-.239,.048),(-.136,.054),(-.053,.057),(.146,.057),(.26,.058),(.376,.056),
   (.51,.054),(.62,.053),(.738,.056),(.821,.058),(.937,.062),(1.09,.064),(1.207,.063),(1.311,.063),
   (1.487,.064),(1.631,.068),(1.72,.068),(1.765,.064),(1.812,.066),(1.838,.0675),(1.853,.067),(1.887,.067),(1.902,.066)]
  if inner:knots=[(1.141,.033),(1.29,.037),(1.45,.037),(1.58,.035),(1.714,.033),(1.773,.034),(1.844,.032),(1.907,.029),(1.966,.029),(1.996,.029)]
  rows=[];W=[]
  for i,(t,r) in enumerate(spline(knots,3 if not a.lod else 2)):
   p=point(t)
   axis=(point(t+.0041)-point(t-.0041)).normalized()
   # Parallel transported cross section with a downward weighted bell.
   x=(X-axis*X.dot(axis)).normalized()
   y=axis.cross(x)
   row=[]
   for h in np.linspace(-pi,pi,66 if a.lod<2 else 36,endpoint=False):
    tip=step(t,.871,1.872)
    fall=step(t,.458,1.693)
    crease=.00341*sin(h*7.811+1.88*t)+.00182*cos(13*h+3*t)+.0026*cos(6*h-3.17*t)
    crease+=.00376*step(t,.631,1.231)*sin(24.*t+3.6*cos(3*h+.67))
    crease+=.0031*cos(17*t+.42+3.1*cos(2*h+1.7*t))
    if inner:crease*=.431
    er=x*cos(h)+y*sin(h)
    bump=r+crease*step(t,-.442,.066)
    if not inner:bump*=.816+.132*step(t,.236,1.311)+.069*step(t,.144,-.36)
    else:
     bump=.712*bump+.0147
     if a.form=='lotus':bump+=.0038*step(t,1.441,1.712)+.0033*step(t,1.694,1.839)*step(er.z,.71,-.871)
     elif a.form=='chair':bump+=.0046*step(t,1.441,1.712)+.0029*step(t,1.694,1.839)
     shift=step(t,1.13,1.62)
     p=w.lerp(el,max(0.,2.-t))+.001*Z
     p=p.lerp(w+(a.j1('Palm.'+S)-w).normalized()*(.13*(t-2.)),.532*shift*step(t,1.792,2.))
    pt=p+er*bump
    if not inner:
     low=step(er.z,.33,-.829)
     pt-=Z*(.0042*fall+.019*tip+.031*tip*low)
     pt+=Z*(.0107*tip*step(er.z,.017,.65)+.0091*step(t,.339,-.315)*step(er.z,.32,.82))
     pt+=axis*(.0082*tip*low-.0217*tip*step(er.z,-.066,.827))
     pt+=axis*(.0053*sin(4.31*h+1.856*s)*tip)
    else:
     pt-=axis*.0037*step(t,1.434,2.)
     pt+=Z*(.0017 if a.form=='lotus' else .0042)
    if a.seated:
     from atelier.reedseat import gather
     pt=gather(a,pt,inner,t,er)
    if a.form=='lotus' and not inner:
     shoulder=step(t,1.12,1.68)*step(er.z,.25,.777)
     pt+=Z*.00582*shoulder
     pt+=axis*(.0122*shoulder)
    row.append(pt)
    k=step(t,-.413,.312);g=step(t,.678,1.303)
    W.append({'Chest':1.-k,'Arm.'+S:k*(1.-g),'Sleeve.'+S:k*g})
   rows.append(row)
  surfaceloft(a,('Cloth • undercuff ' if inner else 'Cloth • sleeve ')+S,rows,[a.robe,a.fault,a.obi] if inner else [a.coat,a.binding,a.turn],weights=W,
   wrap=True,thick=.00253 if inner else .00337,sections=lambda i,j:2 if i==len(rows)-2 else 1 if i in (len(rows)-4,len(rows)-8) else 0)
def vest(a):
 for part in ['coat','turn','binding','robe','fault','obi']:setattr(a,part,wool(part))
 torso(a);belt(a)
 for si,S in SIDES:sleeves(a,si,S)
 if a.form=='stand':
  for si,S in SIDES:pants(a,si,S)
  skirt(a);mantle(a);staff(a)
 else:
  from atelier.reedseat import lap,under
  if a.form=='chair':under(a)
  lap(a)
  mantle(a)


def staff(a):
 w=a.j0('Palm.R')
 c=w+V(np.array([.033,.002,-.0247])@a.armbasis['R'])
 p=V((-.23,-.138,.00041))
 rows=[]
 level=[(0.,.0057),(.008,.0063),(.031,.0061),(.116,.0076),(.236,.0086),(.336,.0073),(.44,.0087),(.537,.0086),(.588,.0088),(.647,.0092),(.723,.0082),(.791,.0084),(.843,.0102),(.87,.0104),(.908,.0099),(.958,.0121),(.99,.0131),(1.002,.0138),(1.019,.0112),(1.027,.007),(1.031,.002),(1.0312,.00051)]
 for v,r in spline(level,5):
  row=[]
  root=p.lerp(c,v)+V((0.,-.006,.002218))*step(v,.761,.891)
  root+=V((.0077*sin(v*9.-.47)+.0028*cos(18*v+.37),-.0063*cos(v*14.1+.761)+.0049*sin(28*v+.214),.0))*step(v,.976,.799)
  for t in np.linspace(0.,tau,40,endpoint=False):
   q=t+v*.889+.256*sin(16*v)+.081*cos(52*v+t)
   w=r*(1.+.054*sin(q*4.71)+.091*cos(7*q+.591)+.049*sin(11.*q-.219*v))
   x=1.+.283*step(v,.946,.992)
   row.append(root+V((x*w*cos(t),w*sin(t),.009*w*sin(t*7))))
  rows.append(row)
 m,g=startmat('Wood • bog myrtle','381912')
 cut=g.node('Attribute',attribute_name='cut').outputs['Vector']
 p=g.vec('MULTIPLY',cut,(6.8,6.8,.847))
 line=g.noise(p,26.74,4,.783,1.87)
 dust=g.noise(cut,811.,3,.674)
 wood=g.mix('231315','754934',g.map(line,.306,.706,0.,1.))
 b=g.bump(dust,.00041,.532,g.bump(line,.00092,.763))
 g.result(g.bsdf(wood,g.madd(line,.311,.231),.02,b,Coat_Weight=.086,Coat_Roughness=.286))
 surfaceloft(a,'Wood • staff',rows,m,bone='Staff',wrap=True,thick=.00127)

