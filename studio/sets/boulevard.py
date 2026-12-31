"""Individually sited skyline accents and joints for the avenues in the south."""
from lib.finish import *
def flank(air,ma,details,v):
 base,silver,void,hull,brass,warm,cool,red=details
 eng=collection('73 / The Arch • courier interchange')
 g=Batch('Exchange / service flues',eng)
 def local(x,z):return (.891*x+.454*z,.454*x-.891*z,0)
 slender='reed' in v
 p=local(-1447,467) if slender else local(-1311,997)
 stride=(.649,.651,.903) if slender else 1.
 if 'quay' in v:
  p=local(-1594,-438)
  stride=(.743,.705,.839)
 if 'switch' in v:
  p=local(-1349,386)
  stride=(.577,.64,.739)
 if 'far' in v:
  p=local(-1873,-1090)
  stride=(.829,.71,1.113)
 if 'landing' in v:
  p=local(-1885,-1653)
  stride=(.912,.865,1.181)
 if 'spur' in v:
  p=local(-1603,-616)
  stride=(.739,.727,.941)
 if 'needle' in v:
  # western exchange. A sheltered gallery suspended from a triangular concrete comb.
  with g.xf(p,r=.734,s=stride):
   g.lathe((0,0,0),[(81,-12),(81,65),(65,78),(65,286),(51,303),(36,414),(31,462),(19.3,514),(11,552),(11,566)],[ma[0],base,ma[5],base,hull,ma[2],base,ma[5],hull],36,False)
   g.lathe((0,0,0),[(49,260),(76,303),(76,309),(72,314),(72,340),(67,343),(67,361),(49,370)],[base,brass,hull,ma[3],brass,void,base],36,False)
   for j in range(6):
    with g.xf(r=tau*j/6):
     g.lathe((62,0,0),[(26,25),(19,248),(19,329),(5,405)],[ma[3],base,hull],9,False)
     g.rod((79.,0,115),(79.,0,293),1.77,brass,6)
     g.cyl((62,0,417),.78,42,void,5)
     if j%2==1:
      for i in range(16):
       g.block((80,0,170+6.911*i),(2.63,3.25,4.11),cool if i%5 in (1,3) else warm)
     g.taper(33,0,340,482,18,17,7,6,ma[5],-8)
   for z,r in [(295,68),(305,76),(329,75),(351,70),(370,60),(405,42),(464,33),(490,26),(512,20),(544,15)]:
    g.cyl((0,0,z),r,5,void,40,False)
    g.cyl((0,0,z+3),r+.45,1.29,brass,40,False)
    if z in (305,351,490):g.cyl((0,0,z+.74),r+1,1.6,warm,40,False)
   g.cyl((0,0,579),8.41,33,void,24,False,3)
   for z in [585,599,613]:
    g.cyl((0,0,z),2,19,brass,8)
   g.cyl((0,0,624),1.65,3,red,10)
   for j in [0,1]:
    g.lathe((-71-45*j,-25,0),[(21,61),(21,192-j*40),(14,212-j*40),(8,217-j*40),(6,263-j*40)],[ma[1],base,void,ma[1]],14,False)
 if 'drum' in v:
  # Eastern departure node with opposing decks
  with g.xf(local(1116,575),r=-.293):
   g.lathe((0,0,0),[(98,-56),(80,43),(81,136),(55,186),(52,257),(31,265),(24,323),(16,344),(5,361)],[ma[4],ma[3],base,ma[1],hull,ma[5],void,brass],24,False)
   for z,r in [(60,91),(103,84),(142,89),(146,88),(176,76),(254,63),(268,40),(280,32),(307,31)]:
    g.cyl((0,0,z),r,3.3,brass,32,False)
    g.cyl((0,0,z+3),r-.851,3.7,void,36,False)
    if z%3==1:g.cyl((0,0,z+2),r+.2,1.4,warm,36,False)
   for j in range(10):
    with g.xf(r=tau*j/10):
     g.taper(75,0,-18,205,35,26,15,12,ma[2],-24)
     g.cyl((53,0,210),7,13,void,10,False,6.1)
     g.block((90,0,31),(3.6,9.78,87),base)
     if j%3==0:g.cyl((53,0,226),1.3,29,base,8)
   for j in [1,2,3]:
    g.cyl((3*j,1.6*j,351),1.17,40+j*24.,base,9)
 if 'joint' in v:
  rng=random.Random(4199);u=rng.uniform
  for light,y,z,x0,x1 in [(warm,-822,18,-16,20),(warm,-1412,73,-12,22),(cool,-2002,98,-8,23),(warm,-2592,0,1,-1)]:
   for i in range(x0,x1+1):
    x=i*98
    g.block((x,y-27.6,z-1.3),(12,6.5,13.4),base)
    g.block((x,y-30,z-1.3),(5.6,2.64,10.),void)
    g.block((x,y-31.77,z-2.47),(1.2,.81,6.4),brass)
    g.block((x+48.4,y-29.73,z-3.42),(77.,.74,1.2),void)
    g.block((x+47,y-28.86,z+4.47),(76.,1.,1.2),base)
    for k in (-1,1):
     g.beam((x+k*36,y-24,z-6),(x+k*8.9,y-18,z-27),2.1,2.7,hull)
    if i%4==1:
     g.block((x,y-29,z+4),(17,12,14),hull)
     g.block((x,y-28,z+12),(18.1,17,.92),void)
     g.cyl((x,y-28,z+19),.61,16,base,6)
     g.cyl((x,y-28,z+27.1),.6,1.33,red,6)
    for off in (10,58):
     if rng.random()<.55:g.block((x+off,y-27.6,z+11.75),(4.72,.712,.779),light)
    if i%5==2:g.block((x+27,y+22.5,z+11),(36,3,6.51),hull)
 g.finish()

