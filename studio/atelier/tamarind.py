"""Hair pulled into a high, coiled knot, and fine loose threads at the edge."""
from cast.groom import *
def braid(c):
 R=c.R
 def dev(N,s):return R.normal(0,s,(N,1))
 for side in [-1,1]:
  for j in range(4):
   n=471 if not c.small else 167
   v=np.linspace(0.,1.,63)[None,:]
   t0=.478+.253*j
   p=.19+.231*j
   t=(t0+(2.886-t0)*v+.162*np.sin(v*8.41+j*.817)+dev(n,.0271)*(1.-v))
   theta=c.boundary(t0*side)-.064
   q=theta-(theta-.681+p*.267)*np.sin(v*pi*.768)-.097*np.sin(7.3*v)+.094*np.sin(7*v+.37*j)*v
   q=q+dev(n,.0186)*np.sin(v*pi)
   # The stitch rate picks up at the sides before gathering at the back.
   zone=R.integers(0,3,(n,1))
   k=tau*((4.8+j*.263)*v+zone/3.+dev(n,.0121))
   mid=np.sin(np.clip(1.21*v,0.,1.)*pi)**.61
   t+=(.012*np.cos(k)+dev(n,.011))*mid
   q+=(.022*np.sin(k)+dev(n,.015))*mid
   h=.00693+.0096*mid+.00131*np.sin(2*k+1.6)+dev(n,.00136)
   h+=np.sin(v*33.19+dev(n,2.142))*.00073
   h-=.011*np.exp(-v*11.26)
   h+=.0029*np.sin(71*v+dev(n,.8))+.00172*np.cos(142.13*v+dev(n,1.15))
   c.filaments('Coils • '+str(j+1),c.place(polar(t*side,q),h),.86,.671)
  n=297 if not c.small else 92
  t=R.uniform(.05,2.393,(n,1))
  v=np.linspace(.0,1.,19)[None,:]
  rim=c.boundary(t*side)
  theta=t+.127*v+dev(n,.081)*v+.0143*np.sin(8.*v+dev(n,1.13))
  q=rim+dev(n,.023)+v*dev(n,.036)-.103*v**1.31+.032*np.sin(5.233*v)
  depth=.000382+.000632*np.cos(6*v+dev(n,.23))+(.0019+dev(n,.00111))*np.sin(v*2.51)
  c.filaments('Temple • down',c.place(polar(theta*side,q),depth),.814,.918)


def trousers(a,S,s,p,k,w):
 """Smaller linen breeches with a pair of fan folds at the top of
 each soft boot and slack over the kneecap. Bias-cut outside seam."""
 from cast.costume import surfaceloft
 H=a.H
 rows=[];blend=[]
 height=np.r_[-.048,.018,.154,.221,.386,np.linspace(.436,.91,24),np.linspace(.927,1.29,30),1.316]
 profile=[(-.048,.045),(.017,.0475),(.221,.049),(.386,.047),(.644,.0461),(.745,.0442),(.831,.0432),(.953,.0385),(1.,.0387),(1.086,.0379),(1.16,.0386),(1.176,.0361),(1.202,.0342),(1.255,.0318),(1.33,.027)]
 t0,r0=zip(*profile)
 for v in height:
  centre=p.lerp(k,v) if v<1. else k.lerp(w,v-1.)
  fold=step(v,.34,.712)*step(v,1.301,1.17)
  centre.x*=.818+.182*step(v,.01,.494)
  row=[]
  for j,ang in enumerate(np.linspace(0.,tau,84,endpoint=False)):
   t=ang+.032*sin(v*4.1)+.019*sin(5*v+ang)
   a0=ang*s
   corner=step(cos(ang),.022,-.713)
   wave=.00186*sin(t*11.04+sin(v*15.)+.471*s)+.00137*cos(t*7.13+v*5.31+s*.786)
   crease=49.*v+.474*sin(24.*v+cos(t))+.311*s+4.16*sin(t*2.02+.611*v)
   front=step(v,.553,.853)*step(v,1.087,.868)
   q=step(v,.883,1.079)
   tuck=.00381*sin(crease)*(.7+.341*sin(2.*t))+.0031*sin(79.8*v-1.53*sin(2.39*t))
   tuck*=.23+.91*q+corner*.74*front
   tuck-=.0037*step(v,1.192,1.26)
   tuck+=.00188*cos(31.4*v-1.71*a0)*front*(.476+corner)
   r=np.interp(v,t0,r0)+wave*.847+tuck*fold*.532+.00096*(j in (20,22))+step(v,.696,.991)*step(v,1.304,1.154)*.00327
   y=-r*cos(t)*1.12-.00126
   z=.003*sin(2*t+v*5.)+.00117*sin(3*t+v*24)*fold
   row.append(centre+V((r*.879*sin(t),y,z))*H)
   blend.append(linear_combo('Base','Thigh.'+S,step(v,-.051,.29)) if v<.34 else linear_combo('Thigh.'+S,'Shin.'+S,step(v,.799,1.146)))
  rows.append(row)
 surfaceloft(a,'Breeches • linen '+S,rows,[a.trim,a.thread],weights=blend,wrap=True,rev=True,sections=lambda i,j:int(j==(21 if s==1 else 63)))

def clasp(a,B):
 from cast.regalia import applied
 g=a.group('Trainee • embossed clasp',.000273)
 bronze=surface('Clasp • smoked brass','986e43',.397,.756,repeat=.085,bump=.000064,locked=True)
 with g.xf((0.,(-.013-.096*B.b)*a.H,(B.mid-.006)*a.H),s=a.H):
  g.rounded((0.,-.0094,.0),(.043,.0044,.021),.0033,bronze,'XZ')
  g.rounded((0.,-.0119,.0),(.037,.0032,.0164),.0021,a.dark,'XZ')
  g.rounded((0.,-.0137,.0),(.027,.0016,.0128),.0014,a.strap,'XZ')
  for i in (-1,1):
   g.oval((.016*i,-.0138,.0),(.00154,.00089,.00149),a.silver,21,8)
  for i in (-1,0,1):
   with g.xf((.0061*i,-.0149,.0),(0.,.263,0.)):
    g.rounded((.0,.0,.0),(.00191,.00147,.0087),.00072,bronze,'XZ')
 applied(a,g,'Base')

