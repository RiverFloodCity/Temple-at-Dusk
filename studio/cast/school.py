"""Articulated junior temple guards. A convex shell follows the jaw,
the crown webbing is edged with the same double turn as the training cuffs.
Dimensions below are thousandths of the student's standing height."""
from cast.rig import *
from lib.finish import *
from lib.masonry import alloy
from lib.ornament import *
def cushion(a):
 g=a.group('Practice • temple shields')
 H=a.H
 pos=V((0,a.j0('head').y+.002*H,a.j0('eye.L').z))
 ivory=surface('Dojo • ivory lacquer','#dcbd87',.367,.208,'white_plaster_02',.094,.28,.000123,Coat_Weight=.301)
 alloy0=alloy('Dojo • burnt brass','#b78649','#674130',.335,.755,.447,.083)
 inside=surface('Dojo • pigskin','#2c1b1a',.539,.013,'brown_leather',.132,.19,.000135,variation=.39)
 enamel=mat('Dojo • indigo edge','#252032',.362,.387,Coat_Weight=.194)
 pad=mat('Dojo • quilt','#331e16',.608,.11)
 with g.xf(pos,s=H*.001):
  for side in (-1,1):
   # Constant seat pressure at the tragus, with a softly rolled leather return.
   g.oval((side*52.,.37,-4.46),(8.64,22.62,27.14),inside,40,22)
   def shield(y,z,lift=0.):
    x=64.21-.00811*(y-1.)**2-.0034*(z+7.4)**2
    x-=8.14*step(z,-21.4,-47.7)
    return V((side*(x+lift),y,z))
   path=spline([(-18.62,19.),(-10.,27.48),(-2.7,31.7),(8.,28.4),(20.7,14.7),(23.2,1.8),(18.33,-14.68),(5.7,-21.4),
                (-5.,-29.4),(-15.31,-41.3),(-20.9,-42.4),(-25.2,-38.2),(-25.6,-28.1),(-22.7,-18.5),(-17.31,-4.),(-16.77,8.)],4,True)
   if not ccw(path):path=path[::-1]
   center=V((-1.77,-4.11))
   def outline(f,lift):
    return [shield(*center.lerp(v,f),lift) for v in path]
   seq=[(.02,-6.73),(.68,-6.74),(.95,-6.33),(1.,-5.74),(1.03,-3.42),(1.02,-1.57),(1.,-.73),(.964,-.11),(.92,-.07),(.898,-.423),(.881,-.36),(.85,.06),(.829,.16),(.803,.15),(.74,.21),(.65,.26),(.5,.47),(.29,.598),(.11,.607),(.013,.609)]
   rows=[outline(f,j) for f,j in seq]
   g.rows(rows,[inside,pad,inside,pad,inside,enamel,alloy0,ivory,enamel,enamel,alloy0,ivory,ivory,ivory,ivory,ivory,ivory,ivory,ivory],cap=True,rev=side<0,sm=True)
   for k,r,m in [(4,1.06,inside),(6,.907,alloy0),(10,.54,enamel),(12,.409,alloy0)]:
    g.rope(rows[k],r,m,7,loop=True)
   # Cut a small, stepped vent above the flared cheek piece.
   def line(points,rr,m,h=.861):
    spine=spline(points,4)
    g.rope([shield(y,z,h) for y,z in spine],rr,m,7)
   for j in range(3):
    x=-7.83+4.66*j
    line([(x,-8.-2.92*j),(x+1.19,-2.962*j),(x+.48,8.8-2.33*j)],1.104,inside,.303)
    line([(x+.18,-7.44-2.92*j),(x+1.29,.4-2.962*j),(x+.45,8.25-2.33*j)],.642,enamel,.876)
   line([(-11.6,8.9),(-9.2,15.4),(-3.7,19.),(3.1,14.77),(12.7,4.3),(13.,-4.3),(7.51,-12.8),(-4.23,-18.8),(-12.9,-26.3)],.764,alloy0)
   line([(-13.36,11.1),(-9.72,17.99),(-3.63,21.61),(4.42,18.02),(14.56,5.1),(14.57,-4.49),(7.96,-14.57),(-4.46,-20.59),(-14.69,-28.2)],.49,enamel,.53)
   # Two pressed catches, smaller than the stamping on the temple.
   for y,z,r in ((-3.88,16.77,3.47),(-18.83,-31.261,2.83),(13.184,-4.873,1.62)):
    p=shield(y,z,.66)
    with g.xf(p,(0,pi*side*.5,0)):
     g.cyl((0,0,.15),r,.975,alloy0,18)
     g.cyl((0,0,.62),r*.723,.527,enamel,16)
     g.oval((0,0,.81),(r*.44,r*.44,.942),a.gold,14,7)
   # Lapped lower edging travelling past the ear and back to the binding.
   for k0 in [0,1]:
    line([(-19.55+k0*1.47,-19.),(-16.03+k0*2.11,-14.1),(-13.44+k0*1.554,-7.)],.587,alloy0,.22)
   for j in range(4):
    phi=7.218*j+2.446
    line([(phi*.249+7.,8.-j*3.5),(phi*.249+8.5,6.-j*3.5)],.447,alloy0,.93)
  # The padded ribbon between the ears stands above the hair.
  for band in [0,1]:
   path=[]
   for t in np.linspace(.185,pi-.185,53):
    x=(61.2-1.45*band)*cos(t)
    y=(.56-11.56*sin(t)) if not band else (8.89+55.2*sin(t))
    z=(85.13*sin(t)) if not band else (-6.511+14.01*sin(t))
    path.append(V((x,y,z)))
   U=V((0.,1.,.127)).normalized() if not band else V((0.,-.2,1.)).normalized()
   w=7.16 if not band else 4.36
   seq=[(-w,-1.6),(w,-1.6),(w+.6,-1.),(w+.67,1.1),(w,1.83),(w-.97,1.85),(w-1.4,1.424),(-w+1.4,1.424),(-w+.97,1.85),(-w,1.83),(-w-.67,1.1),(-w-.6,-1.)]
   rows=[]
   for i,p in enumerate(path):
    T=(path[min(i+1,len(path)-1)]-path[max(i-1,0)]).normalized()
    D=U.cross(T).normalized()*(-1 if band else 1)
    rows.append([p+U*u+D*v for u,v in seq])
   g.rows(rows,inside,sm=True,cap=True)
   for k,r,m in ((4,.71,alloy0),(9,.71,alloy0),(5,.42,ivory),(8,.42,ivory)):
    g.rope([r0[k] for r0 in rows],r,m,7)
   if band==0:
    g.rope([(r[5]+r[8])*.5 for r in rows],1.342,ivory,7)
    for i in range(4,49,2):
     for c in (6,7):g.rod(rows[i][c],rows[i][c].lerp(rows[i+1][c],.67),.448,a.gold,6)
 ob=g.finish()
 attr(ob,'cut','FLOAT_VECTOR','POINT',g.v)
 a.bind(ob,'Head')
 return ob
