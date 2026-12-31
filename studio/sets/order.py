"""Spire stonework. Alternating light wells, shadow panels and ribs.
The plinth is sized to each tower. The same pitched reveal occurs on the roof apron."""
from lib.finish import *

def collar(t,co,num,R,main,location):
 h=Batch('Skirt / hammered plinth',co)
 p=Batch('Skirt / flying ribs',co,bv=.025,seg=1)
 g=Batch('Skirt / covers and expansion joints',co)
 count=27 if main else 16
 for k in range(count):
  a=tau*k/count+pi/count
  with h.xf(r=a),g.xf(r=a),p.xf(r=a):
   # The base of the western nave has a raised ambulatory contiguous with the old tree.
   if not (main and -sin(a)>.877):
    for low,r,d,w,ang,m in [(442.107,2.04,.073,.619,6,t.plates[2]),(443.627,1.86,.094,1.178,5,t.copper),(445.423,1.77,.128,.975,4,t.trava),(446.893,1.61,.129,1.452,4,t.bronze)]:
     if k%4==0 and low<444.:continue
     N=count*ang;delta=tau/N;span=(r*R)*tan(delta*.5)*2
     for l in range(ang):
      alpha=(l-.5*ang+.5)*delta
      with h.xf(r=alpha):
       y=-R*r
       colour=m if low!=445.423 else t.plates[(k*7+l*2+num*3)%6]
       h.block((0,y,low),(span-.044,d*2.586,w),colour)
       if low==443.627:
        h.block((0,y-.122,low+.293),(span-.11,.11,.116),t.bronze)
        h.block((0,y-.111,low-.352),(span-.14,.077,.063),t.ash)
        if k%2==1 and l in (0,4):
         h.block((0,y-.206,low-.006),(span*.813,.229,.512),t.slit)
         for i in (-1,0,1):h.block((i*span*.24,y-.309,low),(.155,.171,.529),t.copper)
        else:
         for i in range(4):
          h.block((span*(i-1.5)*.143,y-.102,low-.069),(.096,.166,.332),t.ash)
       elif low==446.893 and l in (1,2):
        h.block((0,y-.189,low),(.951,.168,.974),t.copper)
        for side in (-1,1):
         h.block((side*.194,y-.257,low),(.187,.225,.74),t.bronze)
         h.block((side*.194,y-.357,low+.247),(.114,.074,.192),t.inter if k%4==2 else t.ash)
    if k%4:
     for u in (-1,1):
      # Bolt cover over the point where the strut enters the stone sheath.
      x=u*1.796
      p.taper(x,-1.659*R,445.667,446.716,.924,1.631,.742,1.075,t.ash,0,.64)
      h.block((x,-1.651*R,446.136),(1.077,1.477,.146),t.copper)
      h.block((x,-1.651*R-.832,446.294),(.557,.276,.322),t.bronze)
    # Bowed radial plates wrap around the original cylinder segments.
    for dr,width,z,thick,m in [(2.04,.249,441.749,.19,t.copper),(1.77,.144,445.928,.126,t.ash),(1.77,.19,446.089,.111,t.bronze),(1.77,.344,446.185,.082,t.trava),(1.61,.224,447.728,.241,t.ash)]:
     if k%4==0 and z<444:continue
     ra=R*dr
     h.band((0,0,z),ra-.209,ra+width,thick,m,7,False,-pi*.5-pi/count+.0007,tau/count-.0014)
  # Splayed fins, given emphasis at the foot by a stepped bronze strap.
  with p.xf(r=a-pi/count),g.xf(r=a-pi/count):
   def B(z):
    tilt=(z-443.7)/22.3
    return (2.3-.95*tilt,-R*1.49-3.+(R*.51+1.5)*tilt)
   zlo=448.11 if not main or sin(a)>-.904 else 456.11
   for i in range(8):
    lo=448.+2.211*i;hi=lo+2.179
    if lo<zlo-.12:continue
    xa,ya=B(lo)
    xb,yb=B(hi)
    p.taper(0,ya,lo,hi,xa*1.844,.186,xb*1.844,.186,t.plates[(num+i+k)%6],0,yb-ya)
   for u in (-1,1):
    for m,col,bw in [(.88,t.ash,.219),(.778,t.bronze,.109)]:
     xa,ya=B(zlo);xb,yb=B(465.672)
     g.taper(u*m*xa,ya-.089,zlo,465.672,bw,.247,bw*.71,.182,col,u*m*(xb-xa),yb-ya)
   if zlo>450:continue
   for z,w,d,dy,tz,m in [(448.73,4.291,.866,0,1.331,t.ash),(449.472,4.181,.619,-.016,.247,t.bronze),(449.854,3.988,.458,-.048,.514,t.plates[1]),(450.184,3.847,.384,.013,.127,t.rail),(451.111,3.612,.689,.071,.684,t.copper)]:
    yy=B(z)[1]
    p.block((0,yy+dy,z),(w,d,tz),m)
   # Inlaid, split feather. A step up the corner reveals a different depth of relief.
   for u in (-1,1):
    for i in range(3):
     lo=451.392+.672*i;hi=lo+1.522-.12*i
     g.beam((u*.119,B(lo)[1]-.249,lo),(u*(1.148-.222*i),B(hi)[1]-.242,hi),.194,.127,t.bronze)
   g.beam((0,B(450.742)[1]-.286,450.742),(0,B(455.565)[1]-.092,455.565),.163,.213,t.copper)
 for b in (h,p,g):b.finish((*location,0))

def mullions(t,co,num,R,r2,top,main,loc):
 h=Batch('Profiles / glazed upright',co)
 g=Batch('Profiles / window head and rail',co)
 r=Batch('Profiles / incised stone',co)
 count=32 if main else 24
 rows=22 if main else 14
 stride=(top-452.)/rows
 radius=lambda z:R+(r2-R)*(z-452.)/(top-452.)
 order=4 if main else 3
 for k in range(count):
  phi=(2*k+1)*pi/count
  with h.xf(r=phi),g.xf(r=phi),r.xf(r=phi):
   for i in range(rows):
    za=452.+i*stride;zb=za+stride
    ra=radius(za);rb=radius(zb)
    wa=2*(ra+.6)*tan(pi/count)-.12
    wb=2*(rb+.6)*tan(pi/count)-.12
    if k%order==1:
     for u in (-1,1):
      for x,depth,d,w,col in [(.276,.861,.428,.108,t.bronze),(.23,.792,.738,.181,t.ash)]:
       h.taper(u*x*wa,-ra-depth,za+.08,zb-.08,w,d,w,d,col,u*x*(wb-wa),ra-rb)
     for l in range(3):
      z=za+2.4+l*stride/3.
      if z<455:continue
      y=-radius(z)
      width=wa*.42
      for offset,dy,b,d,a,m in [(-.789,1.177,1.073,.527,.132,t.ash),(-.67,1.368,1.175,.473,.112,t.bronze),(.984,1.237,1.061,.523,.174,t.copper),(1.153,1.327,1.188,.663,.125,t.plates[1])]:
       g.block((0,y-dy,z+offset),(b*width,d,a),m)
      for u in (-1,1):
       g.block((u*.417*width,y-1.32,z+.034),(.085,.219,2.016),t.bronze if i%4==2 else t.ash)
      g.block((0,y-1.349,z+.089),(.078 if k%2 else .117,.186,1.716),t.copper)
      g.block((0,y-1.371,z+.74),(width,.186,.069),t.ash)
      # Thinner piers carry the spandrel. The face of each panel stays dark.
      if i<10:
       g.block((0,y-1.056,z+1.799),(width*1.021,.615,.981),t.ash)
       g.block((0,y-1.372,z+1.81),(width*.831,.159,.573),t.copper)
       if l==0 or i%3==1:
        for u in (-1,1):
         g.beam((0,y-1.478,z+1.589),(u*.31*width,y-1.478,z+2.056),.111,.077,t.bronze)
       else:
        for j in (-1,0,1):g.block((j*width*.232,y-1.483,z+1.82),(.139,.092,.321),t.ash)
    else:
     # Break only the reflected edge. Most of the shaft is a quiet face.
     if i>11:continue
     for u in (-1,1):
      edge=u*.437
      r.taper(edge*wa,-ra-.729,za+.177,zb-.182,.131,.17,.129,.166,t.plates[(k+num)%6],edge*(wb-wa),ra-rb)
     for z0 in [za+stride*.25,za+stride*.748]:
      r.block((0,-radius(z0)-.768,z0),(wb*.944,.03,.056),t.ash)
     if k%order==2 and i in (1,4,8,10):
      for j in range(3):
       z0=za+stride*.264+j*.488
       r.block(((j-1)*.316,-radius(z0)-.785,z0),(.414,.161,.375),t.plates[3])
  if k%order!=1:continue
  with h.xf(r=phi-pi/count):
   # Long stepped arris to take the first or last glint of the sun.
   for u in (-1,1):
    for x,w,dy,col in [(.675,.12,2.201,t.ash),(.897,.13,1.622,t.bronze)]:
     h.taper(x*u,-radius(466)-dy+.068,466,top,w,.433,w*.644,.334,col,-x*u*.314,radius(466)-r2+.34)
   for z in (476.7,491.1,526.7,579.1,608.):
    d=-radius(z)-1.641
    h.block((0,d,z),(1.964,1.633,.252),t.ash)
    h.block((0,d-.077,z+.224),(1.718,1.467,.113),t.bronze)
 for b in (h,r,g):b.finish((*loc,0))

