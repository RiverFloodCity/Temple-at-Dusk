"""The pierced brass mantle and the shoe that carries each window.
The bay-of-twelve wheel is cut on the arch keys, as in the lift beneath."""
from lib.masonry import *
def finish(L):
 co,t=L.co,L.t
 g=Batch('Lantern / chisel, keeper and folded edge',co,bv=.0067,seg=2)
 p=Batch('Lantern / chased channels',co)
 h=Batch('Lantern / returning stone and underside',co,bv=.012)
 fin=t.air.apply(alloy('Rain-polished bronze','#a6845c','#223131',.321,.764,.614,.619),.82)
 silver=t.air.apply(alloy('Covered brass','#daba7d','#503d2c',.257,.776,.455,.39),.82)
 ebony=t.air.apply(alloy('Violet nickel','#534345','#262733',.399,.655,.78,1.1),.82)
 for i in range(12):
  a=tau*i/12
  with g.xf(r=a),p.xf(r=a),h.xf(r=a):
   # Room dividers carry the architrave. A lower rail supports lights and grilles.
   for end in [-1,1]:
    h.taper(2.217*end,-9.622,24.408,25.149,.531,.481,.443,.59,t.trava,dx=-.041*end,dy=.183)
    g.taper(2.243*end,-9.856,24.377,25.156,.21,.091,.181,.167,fin,dx=-.048*end,dy=.165)
    for k in range(3):
     p.rod((end*(2.239-.011*k),-9.847+k*.041,24.513+.175*k),(end*(2.239-.011*k),-9.934+k*.041,24.513+.175*k),.057,silver,10)
    # Bolt and clamp sets below the sill, repeated in visual scale above the opening.
    for z,w,r,m in [(23.718,.253,10.548,ebony),(23.844,.164,10.412,fin),(24.071,.12,10.16,fin),(29.213,.213,8.419,fin),(29.612,.177,8.921,ebony)]:
     k=2.039*end if z<28 else 1.72*end
     g.block((k,-r+.28,z),(.296,.47,w),m)
     p.rod((k,-r+.11,z),(k,-r-.017,z),min(.06,w*.31),silver,12)
   # The lamp visible from the yard is baffled to reduce upward spill.
   if L.guest:
    g.block((0,-8.522,29.076),(3.693,.387,.087),ebony)
    g.block((0,-8.642,29.434),(3.777,.406,.126),fin)
    p.block((0,-8.747,29.422),(3.87,.322,.022),silver)
    for k in range(-10,11):
     if k and k%5:continue
     g.block((k*.178,-8.562,29.242),(.062,.213,.374),t.copper)
     p.block((k*.178,-8.671,29.231),(.028,.058,.343),fin)
    # Articulated inclined stone returns around the glazing.
    for s in (-1,1):
     g.taper(1.894*s,-8.939,24.85,28.859,.076,.103,.068,.114,fin,dx=-s*.226,dy=.773)
     for j in range(3):
      z0=24.992+j*1.219
      h.taper(s*(1.997-j*.082),-9.029+j*.247,z0,z0+1.162,.189,.429,.181,.41,t.plates[(i+j)%6],dx=-s*.077,dy=.233)
      p.taper(s*(1.931-j*.082),-9.28+j*.249,z0,z0+1.162,.043,.112,.039,.1,t.bronze,dx=-s*.077,dy=.242)
  with g.xf(r=a+pi/12),p.xf(r=a+pi/12),h.xf(r=a+pi/12):
   # Ends of the moulding return into the masonry. Carved eyes below the band.
   for z,r,w in [(23.504,12.584,1.588),(28.494,10.473,1.182),(31.376,9.527,1.159)]:
    g.taper(0,-r+.099,z-.228,z-.055,w-.176,.633,w+.109,.799,fin,dy=.018)
    g.taper(0,-r+.129,z+.057,z+.205,w+.11,.779,w-.166,.611,ebony,dy=.017)
    p.block((0,-r-.281,z-.076),(w+.165,.152,.021),silver)
    g.rounded((0,-r-.288,z),(.399,.146,.299),.081,fin,'XZ')
    g.rounded((0,-r-.353,z),(.306,.097,.257),.058,ebony,'XZ')
    with p.xf((0,-r-.399,z),(pi/2,0,0)):
     p.cyl((0,0,0),.128,.029,fin,24)
     p.cyl((0,0,.02),.106,.038,t.copper,24)
     wheel(p,(0,0,.039),.101,.013,silver,t.bronze,12,False)
    for k in (-1,1):
     g.block((k*(w*.5-.038),-r+.127,z),(.214,.938,.253),ebony)
     g.block((k*(w*.5-.038),-r-.257,z),(.171,.263,.186),fin)
     p.rod((k*(w*.5-.039),-r-.34,z),(k*(w*.5-.039),-r-.431,z),.051,silver,8)
     for u in [.251,.323]:
      p.rod((k*w*u,-r-.25,z-.009),(k*w*u,-r-.359,z-.009),.041,ebony,10)
    for j in (-1,1):
     d=0 if z<28 else .138
     g.taper(w*j*.432,-r+.271,z-.942,z-.207,.125,.626,.205,.674,t.bronze,dy=.231-d)
   # Long taper and riveted straps. The middle of the buttress remains open to light.
   for z0,z1,r,r1,w,w1 in [(25.004,28.47,11.866,10.479,1.467,1.182),(28.496,30.443,10.472,9.984,1.182,1.163)]:
    n=7 if z0<28 else 4
    for sign in (-1,1):
     for j in range(n):
      d=(j+.45)/n
      x=lerp(w,w1,d)
      z=lerp(z0,z1,d);a=lerp(r,r1,d)
      p.rod((x*sign*.326,-a+.043,z),(x*sign*.326,-a-.113,z),.025,fin,8)
     p.taper(w*.326*sign,-r-.017,z0,z1,.024,.089,.019,.086,ebony,dx=(w1-w)*sign*.326,dy=r-r1)
     p.taper(w*.138*sign,-r-.145,z0,z1,.026,.062,.021,.049,silver,dx=(w1-w)*sign*.138,dy=r-r1)
     # Five short divisions on the inner plane of each buttress.
     for j in range(n):
      u0=(j+.033)/n;u1=(j+.964)/n
      x=lerp(w,w1,u0);x1=lerp(w,w1,u1)
      z=lerp(z0,z1,u0);z2=lerp(z0,z1,u1)
      a=lerp(r,r1,u0);b=lerp(r,r1,u1)
      g.taper(x*.503*sign,-a+.862,z,z2,.07,.521,.065,.515,t.plates[(i+j)%6],dx=(x1-x)*.503*sign,dy=a-b)
   # Down-facing termination over the lamp.
   h.taper(0,-10.748,28.153,28.347,.306,.351,.461,.333,fin,dy=.063)
   h.taper(0,-12.086,25.169,25.437,.436,.29,.227,.263,fin,dy=.096)
 for ob in [g,p,h]:ob.finish(L.at)

