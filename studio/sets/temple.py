"""The Temple complex. Four elevations, maintenance levels, roof and five inhabited towers."""
from lib.air import *
from lib.ornament import *
class Temple:
 def __init__(self,air,detail=False,late=False):
  self.air=air;self.detail=detail;self.late=late
  self.through=False
  self.co=collection("10   /   The Temple •  Ring of ascent")
  self.core=collection("11   /   The Temple •  Four gates")
  self.towers=collection("12   /   The Temple •  Five towers")
  self.terraces=collection("13   /   The Temple •  Sky gardens")
  self.fittings=collection("14   /   The Temple •  Logistics")
  self.rng=random.Random(5029)
  self.materials()
 def materials(self):
  a=self.air
  def use(m):return a.apply(m,.82 if self.detail else .081)
  self.plates=[]
  for i,c in enumerate(['#bcb5a4','#b1a894','#aca18c','#c6bca8','#ada08c','#b5ab96']):
   self.plates.append(use(surface('Temple • travertine %02d'%(i+1),c,.306+i*.024,.19,'smooth_concrete_floor' if i!=5 else 'grey_plaster_02',repeat=32,grain=.48,bump=.049,variation=.35)))
  self.trava=self.plates[0]
  self.ash=use(surface('Temple • weathered ash','#706353',.405,.21,'concrete_floor_worn_001',repeat=23,bump=.034,variation=.68,grain=.46))
  self.lime=use(surface('Temple • marble','#ded2b7',.285,.14,'marble_01',repeat=16,bump=.021,variation=.24))
  self.bronze=use(surface('Temple • hammered orichalcum','#ba8f59',.295,.77,'grey_plaster_02',repeat=22,bump=.024,variation=.3))
  self.copper=use(surface('Temple • blued bronze','#54595d',.393,.65,'concrete_floor_worn_001',repeat=11,grain=.27,bump=.028))
  self.slit=use(mat('Temple • recess','#1d1e23',.52,.38))
  self.glass=use(mat('Temple • azure glass','#284761',.157,.83))
  self.rail=use(mat('Temple • platinum','#ded3b8',.238,.78))
  self.panes=use(emit('Temple • rooms','#ffc078',5.7 if self.late else .69))
  self.nite=use(emit('Temple • luminous alabaster','#a5e8fc',7.8 if self.late else 1.42))
  self.ruby=use(emit('Temple • ruby marker','#ff3c14',18 if self.late else 7.75))
  self.accents=use(emit('Temple • amber inlay','#ffa359',11 if self.late else 2.05))
  self.inter=use(emit('Temple • reflected vault','#87aab6',1.05 if self.late else .105))
  self.flood=[]
  for i in range(3):
   m,g=startmat('Temple • reflected facade glow %02d'%i,'#927754',.39,.31)
   uv=g.node('TexCoord').outputs['UV']
   u,v,_=g.xyz(uv)
   x=g.val('ABSOLUTE',g.madd(u,2,-1))
   dist=g.val('DIVIDE',x,g.madd(v,.61,.17))
   fac=g.map(dist,.06,1.,1,0);s=g.mul(fac,g.val('POWER',g.map(v,.01,1.,1,0),2.3))
   col=g.mix('#aea38e','#bbb39d',g.noise(uv,6))
   sh=g.bsdf(col,.41,.24,None,glow=['#ffb570','#8bcbde','#d8eee4'][i],power=g.mul(s,4.4 if self.late else .91))
   g.result(g.blend(g.mul(g.val('POWER',s,.48),.82),g.node('BsdfTransparent'),sh));self.flood.append(use(m))
 def glowpanel(self,n,width,h,p,kind,mx,co):
  if getattr(self,"watch",False):return
  v=[(-width/2,0,0),(width/2,0,0),(width/2,0,h),(-width/2,0,h)]
  v=[tuple(mx@(V(pt)+V(p))) for pt in v]
  return mesh(n,v,[(0,1,2,3)],self.flood[kind],co,uvs=[(0,0),(1,0),(1,1),(0,1)])
 def foundation(self):
  c=self.rng.choice;u=self.rng.uniform
  g=Batch('Raft • undercroft and sunken engine courts',self.co,bv=.32)
  h=Batch('Raft • buttress joints and windows',self.co)
  g.block((0,0,-53),(1196,1196,161),self.ash)
  for z,d,w,m in [(24,12,1180,self.slit),(30,7,1170,self.copper),(34,2,1164,self.bronze),(35,3,1156,self.ash)]:
   g.block((0,0,z),(w,w,d),m)
  if self.through:
   from sets.nave import podium
   podium(self,g)
  else:
   g.taper(0,0,35,121,1131,1131,1044,1044,self.ash)
   g.block((0,0,120),(1056,1056,6),self.copper)
   g.block((0,0,126),(1044,1044,8),self.trava)
  for i in range(4):
   with g.xf(r=i*pi/2),h.xf(r=i*pi/2):
    for k in range(-14,15):
     x=39*k
     g.block((x,-589,3),(36,25,43),self.copper)
     g.block((x,-604,13),(33,8,20),self.slit)
     for n in range(7):
      h.block((x+4*n-12,-609,12),(1.85,4.1,17),c([self.ash,self.copper]))
      if (k+n)%3==0:h.block((x+4*n-10,-609,18),(.88,1,2.5),self.panes)
     if k%2==0:g.taper(x,-599,-33,35,8,21,11,14,self.ash)
    for k in range(-9,10):
     if not k:continue
     x=k*54
     # deep, canted light wells flanked by structural piers
     with g.xf((x,-567,36),(-rad(26.8),0,0)),h.xf((x,-567,36),(-rad(26.8),0,0)):
      for j in range(3):
       g.block((0,-.12,16+j*31),(53.84,1.86,30.78),c(self.plates))
      g.block((0,-1.7,48),(17.2,4,64),self.ash)
      g.block((0,-4,49),(13.2,2.5,60.5),self.bronze)
      g.block((0,-5.3,49),(10,2.2,57.1),self.slit)
      h.block((0,-6.7,49),(5.2,.65,48.7),self.glass)
      h.block((0,-7,49.4),(2.9,.48,46.5),self.nite)
      for z in range(26,74,6):h.block((0,-7.54,z),(6,.74,.67),self.copper)
      for s in [-1,1]:
       g.taper(s*10,-2,11,82,3.1,12,2.4,6,self.trava)
       h.block((s*18,-1.24,45),(.47,.53,73),self.copper)
      g.block((0,-5,12),(21,8,6),self.lime)
      g.block((0,-3,81),(19,6,3),self.lime)
      for z in [5,88]:
       h.block((0,-1.47,z),(53,1,1.7),self.bronze)
     g.taper(x-27,-572,35,79,5.2,24,2.8,8,self.ash,dy=25)
     h.block((x,-535,119),(42,1,2),self.slit)
     for n in range(9):
      h.block((x+n*5-20,-535.67,119),(2.7,.8,1.1),c([self.panes,self.slit,self.inter]))
    for s in [-1,1]:
     g.taper(s*532,-556,34,123,53,36,28,25,self.ash,-s*25,42)
     for kk in range(3):h.rod((s*(528+kk*7),-578,38),(s*(502+kk*7),-529,121),2.3,self.bronze,8)
  g.finish();h.finish()
 def mass(self):
  co=self.co;c=self.rng.choice;u=self.rng.uniform
  g=Batch('Slopes • the four inclined curtain walls',co,bv=.186)
  h=Batch('Slopes • flashing, inlaid stone & light wells',co)
  if self.through:
   from sets.nave import slopes
   slopes(self,g)
  else:g.taper(0,0,128,404,986,986,697,697,self.ash)
  g.block((0,0,421),(697,697,40),self.ash)
  for i in range(4):
   with g.xf(r=i*pi/2),h.xf(r=i*pi/2):
    # vertical flanking piers & balcony framing on both quadrants of each side
    for s in [-1,1]:
     # replace along substrate with individually bedded trapezoidal plates
     slope=144/274;D=lambda z:495-(z-130)*slope
     for j in range(18):
      z=130+j*274/18+.12;zt=z+274/18-.25
      x0=49;x1=D(z)-.46;xt=D(zt)-.46
      w=40.4;offset=(j%4)*10
      edges=sorted(set([x0,x1]+[k*w+offset for k in range(1,14) if x0+4<k*w+offset<x1-11]))
      for lo,hi in zip(edges,edges[1:]):
       hit=xt if hi>=x1 else hi;mid=(lo+hi)/2;mid2=(lo+hit)/2
       rough=3.52+u(-.1,.07); p=c(self.plates)
       g.taper(s*mid,-D(z),z,zt,hi-lo-.23,rough,hit-lo-.23,3.52,getattr(self,'face',{}).get(p,p),s*(mid2-mid),D(z)-D(zt))
     ang=math.atan(slope);L=hypot(274,144)
     with g.xf((s*201,-497.1,130),(-ang,0,0)),h.xf((s*201,-497.1,130),(-ang,0,0)):
      # embossed bands, transoms and carved vertical slots
      g.block((0,-.53,L/2),(74.6,2,L),self.ash)
      for k in [-1,1]:
       g.block((k*37.3,-2,L/2),(4.7,5.8,L),self.trava)
       h.block((k*35.3,-6,L/2),(1.34,2.7,L),self.bronze)
       h.block((k*43.1,-1,L/2),(1.11,2.2,L),self.bronze)
       h.block((k*53.2,-.6,L/2),(.94,1.7,L),self.copper)
      g.block((0,-.53,L/2),(54,3.8,L-.6),self.copper)
      for f in [-1,0,1]:
       x=f*15.3
       for j in range(11):
        z=16+27.7*j
        g.block((x,-2.4,z),(12.8,3.35,27.4),c([self.bronze,self.ash,self.ash,self.copper]))
       g.taper(x,-4.5,7,145,10,3.7,5,3.7,self.slit)
       g.taper(x,-6.5,11,142,4.4,1.45,.9,1.45,self.glass)
       h.block((x,-7.3,38),(3.26,1.2,51.5),self.inter)
       h.block((x,-7.9,29),(1.7,.53,31),self.nite)
       for z in range(19,109,9):h.block((x,-8.2,z),(6,.61,.51),self.copper)
       g.block((x,-10,8),(8,12,9),self.lime)
       if f!=0:
        self.glowpanel('Narrow wash on buttress',17,83,(x,-8.15,11),1,g.mx,co)
      for k in [-29,-24,24,29]:
       h.block((k,-3,L/2),(1.25,3.8,L-1),self.rail if abs(k)<26 else self.bronze)
      with h.xf((0,-5.5,180),(pi/2,0,0)):
       h.cyl((0,0,.14),25,.24,self.ash,64)
       h.band((0,0,.29),23.7,24.8,.43,self.bronze,64,False)
       h.band((0,0,.28),21,21.82,.34,self.lime,64,False)
       wing(h,(0,0,.35),20,.61,self.lime,self.bronze)
      for z in [4,297,302,306]:
       h.block((0,-4.7,z),(68,5,1.25),self.bronze if z==302 else self.ash)
      for k in range(6):
       w=3+k*.3;dx=90+k*6.2
       h.rod((s*dx,-1,1),(s*dx,-1,301),.51 if k%2 else .33,self.copper,6)
     for j in range(6):
      g.block((s*199,-350,404+j*6.27),(298.3,6.7,6.04),c([self.trava,self.ash,self.trava]))
     g.block((s*199,-354,428),(299,5.8,8.2),self.slit)
     g.block((s*199,-358,436.42),(299,11,5.3),self.trava)
     for k in range(43):
      x=53.7+k*6.92
      h.block((s*x,-358,427.9),(4.84,1.72,3.3),c([self.panes,self.inter,self.nite,self.slit,self.inter]))
      h.block((s*(x+3.22),-358.4,428.5),(.65,2.35,7.62),self.bronze)
      if k%4==0:g.block((s*x,-359,427.5),(2.4,10,12.1),self.lime)
     for ii in range(21):
      xx=s*(61+ii*13.79)
      for zz in [405.3,410.4,416.7,421.4]:
       h.block((xx,-353.66,zz),(13.67,.95,4.93),self.plates[(ii+int(zz))%5])
      h.block((xx,-359,428),(1.23,2.3,6.62),self.bronze)
      h.block((xx,-359,432),(3.51,3.9,.97),self.copper)
      h.block((xx,-359,434),(2.6,4.22,.14),self.lime)
      h.block((xx,-359,424),(2.6,3.74,.78),self.ash)
     for k in [402.1,413.8,421.6,438.6]:
      g.block((s*199,-356,k),(298,5.5,1.25),self.bronze)
     # square corner buttresses, offset from the receding elevation
     g.block((s*345,-345,422),(27,27,38),self.trava)
     h.block((s*345,-345,442),(28.5,28.5,1.4),self.copper)
  g.finish();h.finish()
 def gate(self):
  c=self.rng.choice;u=self.rng.uniform
  g=Batch('Four processional piers • sanctuary and inspection gorges',self.core,bv=.34)
  d=Batch('Pier mouldings • service fascias',self.core)
  for i in range(4):
   with g.xf(r=i*pi/2),d.xf(r=i*pi/2):
    if self.through:
     g.block((0,-427.5,288.013),(94,177,307.974),self.ash)
     g.block((0,-518.5,279.837),(66,14,291.326),self.copper)
    else:
     g.block((0,-427.5,282.5),(94,177,319),self.ash)
     g.block((0,-518.5,278),(66,14,295),self.copper)
    g.block((0,-526,276),(52,7,283),self.ash)
    for j in range(13):
     z=147+21.5*j
     g.block((0,-530,z),(48,6,21.19),c(self.plates))
     if j%4==0:g.block((0,-533,z+9.81),(48,.9,1.22),self.bronze)
    for s in [-1,1]:
     # reveal the buttress return as it emerges from the stone slope
     g.block((s*44,-444,285),(14.7,149,317),self.trava)
     g.block((s*49.5,-433,285),(6,130,317),self.ash)
     for j in range(9):
      y=-506+17.45*j
      g.block((s*52.36,y,288),(2.2,17.16,305),c(self.plates))
      if self.detail:
       for k in range(20):
        p=self.plates[(k*3+j)%5]
        d.block((s*53.5,y,141+k*15.2),(.93,17.19,15.1),getattr(self,'face90',{}).get(p,p))
       if not getattr(self,'vents',False):
        d.block((s*54.31,y,412.7),(1.1,14.62,4.16),self.bronze)
        d.block((s*54.6,y,412.7),(1.1,13.44,3.38),self.copper)
        for n in range(5):
         d.block((s*55.15,y-5.1+n*2.52,412.7),(.44,1.46,2.38),self.inter)
       for z0 in [316,375,401,420,424]:d.block((s*54.2,y,z0),(.64,17.39,.75),self.bronze)
      d.block((s*54,y,435),(3,11,11.1),self.copper)
      pane=c([self.inter,self.slit,self.slit,self.panes])
      if not getattr(self,'vents',False):d.block((s*55.5,y,435),(1.2,6.5,3.2),pane)
      if j%4==0:g.block((s*54.7,y,287),(4,4,313),self.bronze)
     for k in [28,31.5,38.5,46.3]:
      g.block((s*k,-524,284),(2.2,12,310),self.bronze if k<34 else self.ash)
      d.block((s*k,-531,284),(.75,2.5,302),self.rail)
     for z in [132,432,439,443]:
      g.block((s*47,-433,z),(22,184,3.4),self.trava if z!=432 else self.bronze)
    g.block((0,-519,435),(90,32,17),self.trava)
    g.block((0,-521,441),(91,33,4.1),self.bronze)
    d.block((0,-535.6,430),(61,1.9,4),self.slit)
    for x in range(-27,28,5):d.block((x,-536.7,429),(3,.6,2.15),self.inter)
    self.glowpanel('Portal • reflected vertical wash',47,178,(0,-534,135),1,g.mx,self.core)
    if getattr(self,'integrated',False):
     # Recess behind the exact close-up design of the threshold.
     if self.through:
      from sets.nave import shoulders
      shoulders(self,g)
     else:
      g.block((0,-541,127),(98,34,26),self.ash)
      g.block((0,-556,115),(91,8,42),self.slit)
     for s in (-1,1):
      g.block((s*46,-549,108),(12,32,62),self.trava)
     g.block((0,-557,137),(104,16,6),self.lime)
     g.block((0,-560,140),(96,23,1.1),self.bronze)
    else:
     g.block((0,-542,127),(98,38,26),self.ash)
     g.block((0,-558,115),(91,18,42),self.slit)
     for s in [-1,1]:
      g.block((s*46,-551,108),(12,34,62),self.trava)
      g.block((s*18,-567,113),(6,10,39),self.bronze)
     g.block((0,-559,137),(104,23,6),self.lime)
     g.block((0,-560,140),(96,23,1.1),self.bronze)
     d.block((0,-568,135),(88,2,2),self.nite)
     for x in [-36,-13,13,36]:
      g.block((x,-568,114),(3.8,4.5,39),self.lime)
      d.block((x,-571,111),(1.32,1.15,24),self.panes)
    for j in range(28):
     z=38+j*2
     g.block((0,-634+j*2.44,z-1),(97,5.5,z*.2),self.plates[j%3])
    for s in [-1,1]:
     g.beam((s*47,-634,32),(s*47,-566,92),5,6,self.lime)
    self.platform(g,d,(0,-587,97),43,206,95)
  g.finish();d.finish()
 def platform(self,g,h,p,w,length,r):
  with g.xf(p),h.xf(p):
   g.block((0,-length*.5,-5),(w,length+70,11),self.copper)
   g.block((0,-length*.5,0),(w,length+68,2.2),self.ash)
   g.cyl((0,-length,-11),r*.76,6,self.copper,64,False,r*.93)
   g.cyl((0,-length,-6),r,5,self.slit,64,False)
   g.cyl((0,-length,-1.8),r,4.1,self.ash,64,False)
   h.band((0,-length,.69),r*.93,r,1.12,self.rail,80,False)
   h.band((0,-length,.31),r*.72,r*.742,.32,self.bronze,80,False)
   h.band((0,-length,.31),r*.41,r*.418,.49,self.rail,80,False)
   for i in range(32):
    x,y,z=polar(tau*i/32,r*.952,1)
    if abs(x)>w*.51 or y<0:
     h.block((x,y-length,z),(5.4,1.3,1.2),self.nite if i%4 else self.accents,tau*i/32+pi/2)
   for s in [-1,1]:
    h.block((s*w*.44,-length*.38,1.6),(2,length*.77,1.1),self.bronze)
    for j in range(int((length-r)/8)):
     h.block((s*w*.39,-8*j,1.44),(1.2,4.1,.64),self.nite)
   if length>150:g.taper(0,-length,-224,-13,57,57,51,51,self.ash)
   for kk in range(4):
    with g.xf((0,-length,0),kk*pi/2):
     h.rod((0,-21,-85),(0,-67,-12),3.96,self.bronze,10,7)
     h.block((0,-26,-88),(18,6,140),self.copper)

 def spires(self):
  c=self.rng.choice;u=self.rng.uniform
  for it,(x,y) in enumerate([(0,0),(-147,-147),(147,-147),(-147,147),(147,147)]):
   if it in getattr(self,"skip",()):continue
   core=it==0
   name=['Sanctuary','First light','High Council','Reconciliation','The Crossing'][it]
   co=collection('Spire %d  /  '%it+name,self.towers)
   g=Batch(name+'  /  bearing core',co)
   h=Batch(name+'  /  wrapped limestone and balcony rails',co,bv=.075 if self.detail else 0)
   j=Batch(name+'  /  clerestory, service glass and fins',co)
   solid=self.trava;metal=self.bronze;rim=self.rail;dark=self.slit
   r0=31.2 if core else 18.7;rt=18.8 if core else 13.7
   top=756 if core else 622
   def radius(z):return lerp(r0,rt,(z-452)/(top-452))
   for rr,z,w,m in [(2.04,441.7,2.4,self.ash),(1.86,443,3.6,self.copper),(1.77,445,2.25,self.trava),(1.61,446.8,2.1,metal),(1.3,450,7.5,self.ash),(1.37,453,1.64,self.trava)]:
    g.cyl((0,0,z),rr*r0,w,m,64,False)
   cnt=27 if core else 16
   for k in range(cnt):
    with h.xf(r=tau*k/cnt),j.xf(r=tau*k/cnt):
     h.taper(0,-r0*1.49,443.7,466,4.6,6,2.7,3,solid,0,r0*.51)
     j.block((0,-r0*1.36,450),(1.65,.5,3),self.panes)
   g.lathe((0,0,0),[(r0,450),(rt,top)],self.ash,96)
   n=32 if core else 24;seg=22 if core else 14
   for row in range(seg):
    z=452+row*(top-452)/seg;z1=z+(top-452)/seg
    r=radius(z);r1=radius(z1)
    for k in range(n):
     t=tau*k/n+pi/n
     with h.xf(r=t),j.xf(r=t):
      width=2*(r+.6)*tan(pi/n)-.12;wt=2*(r1+.6)*tan(pi/n)-.12
      if k%3==1 and not core or k%4==1 and core:
       h.taper(0,-r,z+.1,z1-.09,width,1.24,wt,1.24,self.copper,0,r-r1)
       h.taper(.02,.1-r,z+.16,z1-.17,width*.63,1.68,wt*.63,1.68,self.ash,0,r-r1)
       for l in [0,1,2]:
        Z=z+2.4+(z1-z)*l/3
        j.block((0,-radius(Z)-.86,Z),(width*.42,.58,2.8),dark)
        j.block((0,-radius(Z)-1.22,Z+.24),(width*.36,.14,1.65),c([self.glass,self.glass,self.slit,self.inter,self.panes]))
      else:
       h.taper(0,-r,z+.09,z1-.09,width,1.52,wt,1.52,c(self.plates),0,r-r1)
      if row in (4,seg-3):
       j.block((0,-r-.77,z+.13),(width+.06,.42,.43),metal)
   for k in range(n):
    with h.xf(r=tau*k/n):
     ismaj=k%(4 if core else 3)==1
     w=1.8 if ismaj else .42
     h.taper(0,-r0-.85,453,top,w,w+1,w*.7,w+.52,self.lime if ismaj else metal,0,r0-rt)
     if ismaj:
      h.taper(0,-r0-2.12,454,top,.27,.74,.25,.38,metal,0,r0-rt+.4)
      h.taper(0,-r0-3.16,449,477,3.82,4.83,w,w+.82,self.trava,0,3.4)
   if core:
    for i in range(8):
     with h.xf(r=tau*i/8):
      h.taper(0,-22,734,764,3.5,6,6,6,self.ash,dy=-10)
      h.taper(0,-25,746,764,2.6,5.7,4.6,4,self.bronze,dy=-10)
    g.lathe((0,0,0),[(19.2,746),(20,750),(23,754),(31,759),(35,761),(35,762),(36.5,763),(36.5,765),(34,766),(32,766.5),(32,779),(35,782),(36,785),(35.8,787),(32,789),(28,789.6)],
     [self.ash,solid,metal,solid,self.copper,rim,solid,dark,metal,self.glass,solid,self.copper,metal,rim,solid],96,False)
    for k in range(48):
     with h.xf(r=tau*k/48),j.xf(r=tau*k/48):
      if k%4==0:
       h.taper(0,-34.7,759,787,2.35,6.32,3.5,5.4,self.trava,0,-.44)
       h.block((0,-38.12,778),(.67,.69,16.8),metal)
       j.block((0,-38.57,783),(.41,.34,3.17),self.nite)
      else:
       h.block((2.1,-32,773.85),(.41,2.6,17),metal)
       h.block((0,-32.25,774),(3.49,.58,11),self.slit)
       for z in [769,773.3,777.4]:j.block((0,-32.65,z),(3.05,.3,2.16),c([self.inter,self.accents,self.panes,self.glass]))
    g.lathe((0,0,0),[(25,789),(19,791),(17,792),(15,795),(11.3,806),(10,810),(7,814),(4,816),(3.3,818),(2,819)], [self.copper,solid,solid,self.bronze,solid,self.trava,metal,self.rail,self.bronze],72)
    for k in range(16):
     with h.xf(r=tau*k/16):
      h.rod((0,-16,792),(0,-7.7,813),.83,metal,8,.61)
      h.cyl((0,-17.6,792.5),1.34,2,self.trava,10)
    g.cyl((0,0,822),1.37,8.5,self.copper,12,True,.5);g.cyl((0,0,826.5),.84,1.53,self.ruby,8)
   elif 'cresset' in sc().get('Variant','').split('+'):
    from sets.cresset import Lantern
    Lantern(self,it,co,(x,y,top))
   else:
    g.lathe((0,0,0),[(14,top-1),(15,top+.41),(15,top+1.37),(13.8,top+2),(13.4,top+7),(12.9,top+11),(13.8,top+12.2),(13.3,top+13),(12.4,top+18.4),(12.68,top+19.4),(12.54,top+20.46),(10,top+21.25)], [self.lime,self.bronze,rim,self.copper,solid,rim,self.bronze,self.trava,self.copper,self.bronze,self.lime],72,False)
    for k in range(24):
     with h.xf(r=tau*k/24),j.xf(r=tau*k/24):
      j.block((0,-14,top+5.87),(3.08,.43,3.82),self.glass)
      if (k+it)%5:j.block((0,-14.31,top+6.57),(2.54,.22,1.05),c([self.panes,self.inter,self.inter,self.nite]))
      h.block((1.86,-13.68,top+6.18),(.53,1.86,9.68),self.ash)
      h.block((0,-13.63,top+10.55),(3.1,.41,.45),rim)
    # The lantern. Open bays are real gaps silhouetting the observation balcony.
    g.cyl((0,0,top+22),10.54,2.77,dark,64)
    g.cyl((0,0,top+23.6),10.71,.57,rim,64)
    if not (getattr(self,'watch',False) and it==2):g.cyl((0,0,top+24),9.3,.75,self.panes if self.late else self.inter,64)
    if self.late and not (getattr(self,'watch',False) and it==2):
     g.cyl((0,0,top+27.32),6,5.9,self.inter,40)
     g.cyl((0,0,top+28.1),5.9,.93,self.panes,40)
    for k in range(12):
     with h.xf(r=tau*k/12):
      h.taper(0,-11.5,top+16,top+23,1.78,2.4,1.56,2.9,solid,0,.5)
      h.taper(0,-11,top+23,top+31,1.56,2.9,1.19,2.4,solid,0,2.4)
      h.taper(0,-8.6,top+31,top+36,1.19,2.4,1.27,2.2,metal,0,3.1)
      h.rod((0,-12.1,top+23),(0,-9.9,top+31),.41,metal,7,.23)
    g.lathe((0,0,0),[(9.,top+30.44),(8.9,top+31),(8.6,top+32),(7.13,top+34.8),(5.11,top+36.86),(4,top+37.11),(2.4,top+37.6),(1.,top+38.1)], [dark,self.bronze,self.copper,self.bronze,solid,self.lime,metal],64)
    g.cyl((0,0,top+38.35),.93,.86,self.ruby if self.late else metal,12)
   if 'portico' in sc().get('Variant','').split('+'):
    from sets.pediment import place
    place(self,co,it,r0,core,(x,y))
    if 'triglyph' in sc().get('Variant','').split('+'):
     from sets.order import collar,mullions
     collar(self,co,it,r0,core,(x,y))
     mullions(self,co,it,r0,rt,top,core,(x,y))
   self.spire_dressing(g,h,j,r0,core)
   g.finish((x,y,0));h.finish((x,y,0));j.finish((x,y,0))
 def roof(self):
  c=self.rng.choice;u=self.rng.uniform
  co=self.terraces;g=Batch("Spire precincts • courtyards and galleries",co,bv=.15)
  h=Batch("Sky courts • service decks, lights and collectors",co)
  # Paths, open courtyards and expansion joints
  for i in range(-12,13):
   for j in range(-12,13):
    x=i*27.8;y=j*27.8
    g.block((x,y,441.22),(27.58,27.58,.75),c(self.plates))
  for i in range(4):
   with g.xf(r=i*pi/2),h.xf(r=i*pi/2):
    for s in [-1,1]:
     g.block((s*32,-213,441.71),(5.9,260,.36),self.ash)
     h.block((s*35,-213,441.84),(1,260,.28),self.bronze)
     for k in range(13):
      y=-79-k*21
      h.block((s*37.2,y,442.6),(1,5,.53),self.inter)
      h.block((s*37.2,y,442.2),(3,9,1.3),self.copper)
     # rising stepped mechanical courtyards on each side of avenue
     from sets.filigree import GALLERIES
     for x,y,w,d,z in GALLERIES if getattr(self,"watch",False) else [(96,-233,87,42,4),(240,-149,61,100,7.5),(126,-70,95,28,5.5),(69,-135,33,118,3.5),(138,-282,137,45,4.9),(256,-295,28,58,4.2),(180,-250,20,19,7)]:
      if s==1:continue
      g.block((x,y,441+z/2),(w,d,z),self.ash)
      g.block((x,y,441+z),(w+1,d+1,1.52),self.trava)
      g.block((x,y,442+z),(w-3,d-3,.67),self.ash)
      self.shed(g,h,x,y,w,d,442.36+z)
      for q in range(5):
       xx=x+u(-.38,.38)*w;yy=y+u(-.38,.38)*d
       if abs(yy-y)<d*.28:continue
       h.cyl((xx,yy,442.46+z),u(1.6,3.41),1.27,c([self.ash,self.trava,self.copper]),16,False)
       h.cyl((xx,yy,443.29+z),1.2,.42,self.slit,16,False)
      for m in range(int(w/4)):
       h.block((x-w*.5+2+m*4,y-d*.5-.21,440.46+z),(2.56,.66,.84),c([self.slit,self.slit,self.inter,self.panes]))
     g.block((s*195,-341,442.5),(302,9,2.2),self.ash)
     g.block((s*195,-341,443.7),(302,9.34,.87),self.lime)
     for k in range(39):
      x=s*(50+k*7.64);p=u(.9,2.5)
      h.block((x,-342.48,444.64),(1.3,1.3,1.52),self.copper)
      h.cyl((x,-342.48,445.6),.48,.69,self.accents if k%5==0 else self.nite,8)
      h.block((x,-340,444.81),(p*2,p,2),self.ash)
      if k%8==3:
       z=u(3.75,8.1)
       h.cyl((x,-340,445+z*.5),.68,z,self.rail,12,False,.35)
       h.cyl((x,-340,445.24+z),.44,1,self.ruby,8)
     for yy in (-326,-321,-317):
      h.block((s*194,yy,441.72),(266,2.4,.38),self.ash)
      for k in range(24):
       h.block((s*(66+k*11),yy,441.96),(9,.5,.21),self.bronze)
    g.cyl((268,-258,442),41,2,self.copper,64)
    g.cyl((268,-258,443.4),38.7,1.44,self.trava,64)
    h.band((268,-258,444.32),32,34,.43,self.bronze,72,False)
    h.band((268,-258,444.39),31.2,31.54,.5,self.nite,72,False)
    self.landing(g,h,268,-258,444.6)
    for xx,yy,R in [(280,-61,22),(313,-212,13),(211,-217,10),(236,-73,10),(91,-198,10)]:
     g.cyl((xx,yy,443.2),R,5.34,self.copper,40,False)
     g.cyl((xx,yy,445.45),R+.78,1.3,self.trava,40,False)
     h.cyl((xx,yy,446.31),R-.74,.58,self.rail,36,False)
     h.cyl((xx,yy,446.8),R-1.33,.76,self.glass,36)
     for z in range(3):
      h.cyl((xx,yy,447.5+z),R-3.1-z*1.46,1.22,self.bronze if z==0 else self.copper,36,False)
     for a in range(8):
      with h.xf((xx,yy,449),a*pi/4):
       h.block((0,-R,0),(1,2.3,6.4),self.ash)
       h.block((0,-R,3.6),(.39,.96,1.3),self.nite)
    self.innercourt(g,h,i)
    # Service quarter • vents and radiators, antenna masts and lightning rods
    for k in range(42):
     x=u(57,314);y=u(-333,-313)
     r=u(1.21,3.78);z=441.5+u(1.47,4.8)
     if k%5==0:
      h.cyl((x,y,z-1.73),r,4,self.copper,12)
      h.cyl((x,y,z+.51),r*1.06,1,self.bronze,12)
      h.cyl((x,y,z+1.13),r*.79,.51,self.slit,12)
     else:
      h.block((x,y,(441+z)*.5),(r*1.87,r,z-441),c([self.trava,self.copper,self.ash]))
      for n in range(5):h.block((x-.7*r+.35*r*n,y,z+.12),(.22*r,r*.91,.44),self.ash)
     if k%9==0:
      h.cyl((x,y,z+3.5),.51,7.8,self.rail,9)
      h.cyl((x,y,z+7.5),.34,.7,self.ruby,9)
  g.finish();h.finish()

 def spire_dressing(self,g,h,j,R,main):
  a=R*1.46
  for k in range(3):g.band((0,0,444.65+k*.41),R*(1.68-.052*k),R*(1.731-.052*k),.33,self.bronze,80,False)
  n=27 if main else 16
  for k in range(n):
   with h.xf(r=(k+.5)*tau/n),j.xf(r=(k+.5)*tau/n):
    h.taper(0,-R*1.35,444.3,449.5,5.5,6.2,4.3,4,self.copper)
    j.block((0,-R*1.36-1.28,449.74),(3.1,1.4,.38),self.rail)
    j.block((0,-R*1.36-1.35,449.97),(2.17,.53,.26),self.inter)
    for s in [-1,1]:
     j.rod((s*1.8,-R*1.71,444.6),(s*1.76,-R*1.25,455),.34,self.bronze,9)
    if k%4==0 and 'portico' not in sc().get('Variant','').split('+'):
     # blue entry light at the foot of the spire
     h.block((0,-a-2.8,446),(5.8,7,6.5),self.lime)
     h.block((0,-a-6.39,445.8),(4.1,1.1,5.3),self.slit)
     h.block((0,-a-6.96,446.17),(3.2,.62,4.13),self.bronze)
     h.block((0,-a-7.32,446.83),(1.61,.24,2.48),self.inter)
     for fi in range(6):h.block((0,-a-8.1-.92*fi,443.6-.32*fi),(4.5,1.6,.62),self.ash)
  if 'portico' in sc().get('Variant','').split('+'):return
  for rr,zz,m in [(2.18,441.7,self.ash),(2.26,441.71,self.bronze),(2.56,441.8,self.bronze)]:
   h.band((0,0,zz),rr*R-.61,rr*R,.24,m,96,False)
 def shed(self,g,h,x,y,w,d,z):
  # Sawtooth clerestory, a roof over the galleries below
  with g.xf((x,y,z)),h.xf((x,y,z)):
   for s in [-1,1]:
    g.block((s*(w/2-2),0,.65),(.89,d-3,1.3),self.ash)
    g.block((0,s*(d/2-2),.65),(w-3,.9,1.3),self.ash)
    h.block((0,s*(d/2-2),1.24),(w-2,.99,.22),self.bronze)
   ww=w-10;dd=d*.47
   g.block((0,0,.43),(ww+1,dd+2.3,.97),self.copper)
   g.taper(0,0,.9,3.65,ww,dd,ww-2,dd*.46,self.glass)
   n=max(2,int(ww/3.43))
   for k in range(n+1):
    xx=ww*(-.5+k/n);xt=(ww-2)*(-.5+k/n)
    for s in [-1,1]:
     h.beam((xx,s*dd*.5,.92),(xt,s*dd*.23,3.68),.37,.57,self.rail if k%3 else self.ash)
    h.block((xt,0,3.76),(.47,dd*.47,.53),self.copper)
   for k in [-1,1]:
    h.block((0,.23*k*dd,3.86),(ww-.41,.6,.72),self.bronze)
    h.block((0,k*dd*.63,.57),(ww,.86,1.22),self.copper)
    h.block((0,k*dd*.63,1.25),(ww,.91,.13),self.rail)
   h.block((0,0,3.84),(ww-.48,.94,.68),self.bronze)
 def landing(self,g,h,x,y,z):
  with h.xf((x,y,z)):
   for r in [8.7,9.25,24.9,25.37,28,32]:h.band((0,0,-.39),r-.24,r,.58,self.bronze if r>10 else self.rail,72,False)
   for i in range(24):
    with h.xf(r=tau*i/24):
     h.block((0,-27.12,-.21),(.67,1.41,.35),self.rail)
     h.block((0,-35,-.18),(1.44,3.17,.43),self.ash)
     if not i%2:
      h.block((0,-35,.4),(1.3,1.3,2.13),self.copper)
      h.cyl((0,-35,1.75),.52,.56,self.panes if i%4==0 else self.nite,8)
      h.block((0,-35,2.08),(.97,.92,.19),self.bronze)
    if i%6==0:
     with h.xf(r=tau*i/24):
      h.extrude([(-8,28),(-4,28),(-4,30),(-8,30)],-.31,.21,self.rail,'XY')
      for k in range(4):h.block((6+k*1.5,27.8,-.14),(.86,1.76,.31),self.lime)
 def innercourt(self,g,h,i):
  u=self.rng.uniform
  # Roof level meets a canted service pier
  for x in [-39,39]:
   g.block((x,-429,443.31),(7.26,174,1.17),self.ash)
   for dx in [-2,2]:h.block((x+dx,-428,443.75),(.69,173,.44),self.bronze)
  for iy in range(13):
   y=-511+iy*12.61
   for ix in range(8):
    x=-31.5+ix*9
    h.block((x,y,442.48),(8.86,12.38,.99),self.rng.choice(self.plates))
   h.block((0,y,443.08),(2.1,12.2,.17),self.copper)
   h.block((0,y,443.22),(.42,12.3,.18),self.bronze)
   for s in [-1,1]:
    h.block((s*27,y,443.29),(1.9,12.3,.37),self.ash)
    g.block((s*42,y,444.82),(2.12,3.16,2.36),self.trava)
    h.block((s*42,y,446.22),(1.93,2.96,.48),self.nite)
  g.block((0,-513,445),(73,8,4.9),self.trava)
  h.block((0,-513,447.42),(71,5.8,.39),self.bronze)
  for s in [-1,1]:
   g.block((s*24,-491,445),(12,24,4.41),self.copper)
   g.taper(s*24,-491,446,449,10,23,8,21,self.ash)
   for k in range(11):h.block((s*24,-501+2*k,449.25),(7.4,1,.76),self.copper)
  # Two levels of rail and inspection walkways
  for s in [-1,1]:
   for z in [445.18,445.86]:
    h.block((s*43,-258,z),(.22,124,.23),self.bronze)
   for n in range(24):h.block((s*43,-318+n*5.37,443.92),(.23,.26,4.17),self.ash)
   g.block((s*43,-257,442),(4.31,124,.86),self.trava)
  for xx in [48,289]:
   for y in [-207,-136,-115]:
    if xx==48 and y!=-207:continue
    with h.xf((xx,y,442)):
     h.cyl((0,0,1),3,2.4,self.ash,16,False)
     h.cyl((0,0,2.3),2.5,.44,self.bronze,16)
     h.cyl((0,0,5),1.22,6,self.copper,12,False)
     h.cyl((0,0,10),.61,6,self.lime,10,False,.44)
     h.cyl((0,0,15),.26,6.3,self.copper,8,False,.17)
     for z in [6.1,7.6,10,11.9]:h.cyl((0,0,z),1.66,.38,self.bronze,12)
     h.cyl((0,0,18.2),.28,.62,self.ruby,8)
 def moorings(self):
  if 'summit' in sc().get('Variant','').split('+'):
   from sets.summit import find
   return find(self)
  from sets.transit import ships
  veh=ships(self.air,True)
  for i in range(4):
   a=tau*i/4
   p=rot(a)@V((268,-258,448.12))
   if i<3:
    instance(veh[5],'Landed ferry',p,self.fittings,r=a+1.76,s=.95)
    j=Batch('Tugs, pads and flight crew',self.fittings)
    for y in [-9,10]:
     for x in [-2,2]:
      j.rod((x*1.2,y,.33),(x,y,3.49),.35,self.copper,8)
      j.block((x*1.2,y,.22),(1.25,1.18,.59),self.ash)
    for k in range(7):
     x,y=self.rng.uniform(11,17),self.rng.uniform(-17,13)
     if k in (1,4):
      j.block((x,y,.85),(3.41,1.87,1.56),self.bronze)
      j.block((x,y,1.63),(1.8,1.19,.34),self.copper)
     else:
      j.cyl((x,y,.69),.45,1.36,self.ash,6,False,.29)
      j.oval((x,y,1.53),(.17,.18,.22),self.lime,6,5)
    j.finish(p-V((0,0,3.62)),a)

