"""Field dress from the stairs to the junction. Every journey case is tailored to its bearer."""
from cast.costume import fabric,surfaceloft
from cast.regalia import applied
from cast.props import *
def journey(a):
 if a.edition in (4,14,15):return a
 p=a.name;H=a.H;B=a.bodice
 metal=surface('Gunmetal • marked in the field','#515760',.384,.62,'concrete_floor_worn_001',.43,.219,.00024,variation=.188)
 brass=surface('Capped brass • garrison','#bd8e51',.301,.774,'grey_plaster_02',.296,.326,.00012)
 bone=surface('Flaked ceramic armor','#b7af96',.37,.43,'grey_plaster_02',.518,.205,.00024)
 if p=='Nalo':return a
 if p=='Issa':
  # An asymmetric coarse-weave under-jacket. Warm facing underneath, dark petrol on the back.
  moss=fabric('304649','jacquard');selvage=fabric('ae7449','braid')
  strap=a.group('Porters’ clasp',.0005)
  for side in [0,1]:
   rows=[];weights=[]
   for v in np.linspace(0,1,42):
    z=lerp(B.mid+.021,B.top-.026,v)
    x=lerp(-.047,.062,smooth(v))
    row=[]
    for k in range(12):
     u=k/11;d=x+(u-.5)*.036
     ang=asin(max(-.88,min(.88,d/B.section(z)[0])))
     off=.011+.0031*sin(u*pi)+.00092*sin(4*tau*u)*sin(v*pi)
     q=B.point(ang if not side else pi-ang,z,off if not side else off+.009)
     row.append(q);weights.append(B.weight(z))
    rows.append(row)
   surfaceloft(a,'Runner • tablet sash',rows,[moss,selvage,a.linen],weights=weights,thick=.0029,rev=side==1,sections=lambda i,j:1 if j in (0,1,9,10) else 2 if j in (2,8) else 0)
  with strap.xf(B.point(.542,B.top-.052,.017), (pi/2+.311,-.145,.342),H):
   strap.cyl((0,0,0),.01661,.006,metal,26)
   strap.band((0,0,.0031),.0131,.016,.003,brass,24)
   wing(strap,(0,0,.004),.011,.002,brass,bone)
  applied(a,strap,'Chest')
  kit=a.group('Field orders • tube',.0008)
  with kit.xf((-.02*H,.108*H,(B.mid+.022)*H),(0,1.287,.03),H):
   kit.cyl((0,0,0),.024,.213,metal,24)
   for s in (-1,1):
    for z,n,m in [(.041,.018,a.strap),(.078,.008,brass),(.102,.016,a.silver),(.109,.004,metal)]:kit.cyl((0,0,z*s),.0268,n,m,24)
  applied(a,kit,'Base')
  return a
 # Travelling case. The halves are strapped separately to the dorsal lames.
 pack=a.group('Panniers for the journey',.0012)
 size=.984 if p=='Oren' else .834
 alloy=bone if p=='Oren' else metal
 for s in (-1,1):
  with pack.xf((s*.071*H,.063*H,(B.top-.117)*H),r=-.199*s,s=H):
   pack.rounded((0,.0,.0),(.028,.041,.186),.009,a.strap,'XZ')
   for k in (-1,1):pack.rod((0,.013,k*.078),(0,.028,k*.078),.0067,brass,12)
 with pack.xf((.0,.085*H,(B.top-.122)*H),s=H*size):
  pack.rounded((0,.007,0),(.163,.067,.189),.024,a.strap,'XZ')
  pack.rounded((0,.037,.009),(.151,.036,.164),.024,metal,'XZ')
  pack.rounded((0,.049,.0),(.143,.033,.151),.019,alloy,'XZ')
  pack.rounded((0,.068,.012),(.119,.012,.027),.009,a.black,'XZ')
  for i in range(11):
   pack.block(((i-5)*.0095,.074,.012),(.0046,.007,.018),alloy)
  for i in [-1,1]:
   for x in [-.057,.057]:
    pack.rod((x,.056,i*.061),(x,.073,i*.061),.005,brass,9)
   with pack.xf((.081*i,.037,.01)):
    pack.cyl((0,0,0),.014,.119,a.black,16)
    for j in (-1,1):pack.cyl((0,0,.053*j),.015,.015,a.silver,16)
  for i in range(6):pack.block((.0125*i-.031,.068,-.031),(.007,.007,.012),brass if i<4 else a.black)
  if p=='Oren':
   for z in [-.09]:
    with pack.xf((0,.04,z),(0,pi/2,0)):
     pack.cyl((0,0,0),.037,.191,a.mantle,32)
     for s in (-1,1):
      pack.cyl((0,0,.064*s),.0389,.018,a.strap,30)
      pack.block((0,.038,.064*s),(.014,.006,.015),brass)
      for i in range(4):pack.hoop((0,0,.096*s),.032-.007*i,.0021,a.trim,24,6)
 applied(a,pack,'Chest')
 # Hilts are hung from the leather belt. The swivel is raised behind the hip to clear the wrist.
 side=1 if p=='Oren' else -1
 g=a.group('Hanger and folded hilt',.0005)
 p0=V((side*.112,.074,B.mid))*H
 with g.xf(p0,r=(.27,-side*.347,-side*.197)):
  g.rounded((-.015*side,-.023,.021),(.045,.074,.058),.009,a.strap)
  g.rod((0,-.036,.002),(0,.029,.002),.015,brass,19)
  g.cyl((0,.017,.017),.027,.037,a.black,22)
  hilt(g,a,(0,.017,-.081),1.029)
 applied(a,g,'Base')
 # Wear near the throat, a stamped rectangular clasp and a small radiation badge.
 badge=a.group('Field insignia',.00051)
 z=B.top-.089
 inset='marshal' in sc().get('Variant','').split('+')
 with badge.xf(B.point(-.582,z-.024,.019) if inset else B.point(-.786,z,.014),r=(.138,.019,-.439 if inset else -.541),s=H*(.89 if inset else 1.)):
  badge.rounded((0,0,0),(.044,.009,.027),.004,a.black,'XZ')
  badge.rounded((0,-.005,0),(.039,.007,.022),.003,metal,'XZ')
  for k in range(4):
   badge.block((-.0135+.009*k,-.009,.004),(.0065,.003,.0065),brass if k<2 else a.silver)
   badge.block((-.0135+.009*k,-.009,-.004),(.0065,.003,.004),bone if k<3 else a.gem)
 applied(a,badge,'Chest')
 return a

