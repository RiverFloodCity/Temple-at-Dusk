"""Lined, bias-cut hood. Head weights grade into chest at the fall line."""
from atelier.cutter import *
from math import exp
def wimple(a,c,top,w):
 m=decorated('Indigo • moon silk','222033','5a596f','Eventide.png',.052)
 e=a.j0('eye.L')
 edge=fabric('555161','silk')
 n=108 if a.lod<2 else 54
 zs=(top-c.z)/w-.159
 vv=[0,.004,.011,.017,.023,.035,.049,.055,.061,.084]+list(np.linspace(.095,1,55))
 rows=[];weights=[]
 for v in vv:
  row=[]
  for q in np.linspace(-1.,1.,n+1):
   h=abs(q)
   side=step(h,.379,.779)
   t=q*1.913
   t0=t+.066*sin(v*4.57-1.213)*sin(t*.771)
   fold=(1.18*cos(19*t0+5.1*v)+2.18*cos(8*t0+3.9*v)+2.71*sin(15*t0-3.1*v))*(.437+.671*side+.389*v)
   fall=step(v,.501,.963)
   w0=(92.+16.*step(v,0.,.216)+7.*side+12.*v+21.*side*h**3)
   w0+=fold+side*(10.*sin(9*t0+2.14*v)+6.*sin(5*t0+2.3*v))
   x=w0*sin(t)+6.1*step(h,.782,1.)*q
   z=42.+(117.+fold)*cos(t)-166.*step(h,.609,1.)-9.4*v
   z+=31.*exp(-(h/.301)**2)*exp(-((v-.561)/.433)**2)
   z+=24.*exp(-(h/.136)**2)*exp(-((v-.446)/.221)**2)
   z-=11.2*exp(-((h-.61)/.146)**2)*sin(8.*v+2.5*t0)
   z-=19.*exp(-((v-.089)/.077)**2)*step(h,.46,.0)
   z+=13.4*exp(-((h-.925)/.116)**2)*sin(15*v+2.25*t0)
   z-=5.1*step(v,.065,0.)
   if v<=.511:
    y=lerp(-124.+44.2*sin(t)**2+31.*side-11.*step(h,.789,.96),+7.,v/.511)
   else:
    alpha=(v-.511)/.489*1.82
    z-=fall*(305.-173.*step(h,.038,.761))
    y=7.+(151.+fold-11.*side)*sin(alpha)+11.*sin(2*alpha)-32.*step(h,.432,1.)*fall
    z+=step(v,.641,1.)*sin(11*t0-18.*v)*8.
   y+=2.3*sin(4*t0+1.)+step(v,.035,0.)*3.61*cos(11*t0+.237)
   drape=.643*step(h,.626,.988)+.291*step(v,.372,.893)+.566*step(v,.826,1.)
   row.append(c+V((x,y,z+zs*1000))*w*.001)
   weights.append(linear_combo('Head','Chest',min(.971,drape)))
  rows.append(row)
 lay(a,'Veil  ·  carven-cloud hood',rows,[m,edge,a.mocha,a.under],weights=weights,gauge=.0041,sections=lambda i,j:3 if i==0 else 1 if i in (1,6) else 2 if i==2 else 0,width=3.87,period=.227)


def cloak(a,B):
 # Sculpt the scarf and cape separately, giving the collar two diagonal bias turns.
 # Back drape extends to mid-thigh.
 H=a.H;d=B.d
 m=db.materials['Indigo • moon silk']
 n=98;rows=[];w=[]
 for v in np.r_[0,.005,.013,.023,np.linspace(.036,1.,47)]:
  row=[]
  for f in np.linspace(-1.,1.,n):
   s=step(v,.0,.178)
   q=f*(1.098-.192*step(v,.506,.901))
   turn=q+.013*sin(6.21*f+4.3*v)+.042*cos(4.77*f+3.2*v)
   k=(.0044+.0098*s)*(.45*cos(12.6*turn)+.397*sin(21.*turn+2.29*v)+.237*sin(32.4*turn+1.13*v))
   hang=step(v,.971,.043)
   bust=step(v,.641,.891)
   tip=step(v,.896,1.)
   x=(.123+.082*hang+.057*bust-.050*tip+k)*sin(q)
   y=.021+(.089+.062*hang-.021*bust-.038*tip+k)*cos(q)-.029*step(abs(f),.48,1.)-.008*sin(3*f+5*v)
   y+=.021*exp(-((v-.342)/.203)**2)
   z=lerp(.397+.061*f**2+.012*sin(f*5+.76)*abs(f)**1.6,.838+d-.0158*f**2,v)
   z+=.00431*sin(7*f+4.3*v)*step(abs(f),.41,1.)
   row.append(V((x,y,z))*H)
   if z>B.mid:w.append(B.weight(z))
   else:w.append(foldweight(z,B.mid,q+pi))
  rows.append(row)
 ob=lay(a,'Dusk • upper mantle',rows,[a.mocha,m,a.fleck],weights=w,gauge=.0046,sections=lambda i,j:2 if j in (0,n-2) or i==0 else 1 if i<6 or j in (1,2,3,n-5,n-4,n-3) else 0,width=2.87,period=.248,rev=True)
 from atelier.flow import press
 press(a,ob,n,2.6)
 rows=[];weights=[];n=151
 for v in np.r_[0.,.009,.024,.049,.064,np.linspace(.084,1.,37)]:
  row=[]
  for t in np.linspace(-pi,pi,n,endpoint=False):
   gather=step(v,.66,.0)
   p=(v*4.12+.284*sin(2*t-v+.628)+.138*cos(5*t+1.37))*tau
   h=step(v,.714,.016)
   k=.00487*cos(p)+.00095*sin(2*p+.428)+.0017*cos(19*t+6.12*v)+.00078*sin(31*t+3.*v)
   r=.052+.101*h+k
   depth=.049+.058*h+k+.014*step(cos(t),.462,-.898)*gather
   z=B.top+.021-.112*(1.-v)**1.469+.028*sin(t)**2*gather+.023*sin(t)**2*step(v,.73,.345)+.0074*cos(t+2.11*v)*gather
   z+=.0037*cos(4.11*t-2.11*v)*gather
   row.append(V((r*sin(t),B.cy-depth*cos(t),z))*H)
   weights.append(linear_combo('Chest','Head',.165*v**3))
  rows.append(row)
 lay(a,'Dusk • turned collar',rows,[m,a.under,a.fleck,a.mocha],weights=weights,wrap=True,gauge=.0035,width=4.,period=.206,sections=lambda i,j:2 if i==2 else 1 if i in (0,3) else 3 if i>24 else 0)

