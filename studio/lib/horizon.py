"""Depth-tested atmospheric strata for the long lenses in the two exterior views.
Evaluate parcels at the intersection of a camera ray with horizontal districts,
not on the image plane. No footage projected onto geometry.
"""
from lib.finish import *
def vector_scale(g,p,f):return g.vec('MULTIPLY',p,g.combine(f,f,f))
def trace(g,sh,p,inc,dist,a,dp,night,weight):
 # The varying height of the smog over the undercity separates the viaduct,
 # the temple, and the districts behind. Layers run parallel with that road.
 axis=V((.454,-.891,0))
 zc=g.dot(p,axis)
 ang=g.val('MAXIMUM',.2,g.dot(inc,axis))
 forward=g.val('POWER',a,57 if night else 90)
 if night:
  sun=(.046,.036,.089);shade=(.009,.017,.048)
 else:sun=(.78,.294,.128);shade=(.169,.065,.044)
 col=g.mix(shade,sun,forward)
 for u,z,r,l,amp in [(-860,162,197,1.15,.38),(770,88,102,1.,.191),(1910,53,113,.84,.26),(3417,63,82,.53,.106)]:
  x=g.val('DIVIDE',g.add(u,g.mul(zc,-1)),ang)
  loc=g.vec('ADD',p,vector_scale(g,inc,x))
  nv=g.vec('MULTIPLY',loc,(.0015/l,.0018/l,.0067/l))
  zz=g.xyz(loc)[2]
  turb=g.noise(nv,1,6.3,.575,.102)
  key=g.map(turb,.315,.721,.05,1.82)
  d=g.val('ABSOLUTE',g.add(zz,-z))
  cover=g.map(d,0,r,1,0)
  amount=g.mul(g.map(x,-361,364,0,1),g.map(g.add(dist,g.mul(x,-1)),-310,315,0,1),dp.outputs['Is Camera Ray'],amp*weight,cover,cover,key,cl=True)
  sh=g.blend(amount,sh,g.em(col))
 return sh
def weather(w,az,alt,nite,t=1.,bank=False):
 g=Graph(w.node_tree,False)
 camera=[n for n in g.ns if n.type=='BACKGROUND'][-1]
 src=camera.inputs[0].links[0].from_socket
 uv=next(n for n in g.ns if n.type=='TEX_COORD').outputs['Generated']
 D=g.xyz(uv)[2]
 facing=g.val('MAXIMUM',g.dot(uv,sunvec(az,alt)),.01)
 # Altitude layer clouds light around the low disc. The body and the
 # sunward rim use the same density field, with a small vertical offset.
 c=g.vec('MULTIPLY',uv,(9.721,9.721,44.48))
 c=g.vec('ADD',c,(2.38,4.08,17.94))
 def profile(o):
  p=g.vec('ADD',c,(0,0,o))
  low=g.noise(p,.62,5.44,.589,.174)
  curl=g.noise(p,2.154,5.99,.511,.079)
  n=g.add(low,g.madd(curl,.481,-.24))
  return g.map(n,.432,.693,0,1)
 mask=profile(0)
 up=profile(.206)
 zfac=g.map(D,.007,.092,0,1)
 light=g.val('POWER',facing,64)
 if nite:
  body=g.mix((.062,.119,.334),(.39,.181,.275),light)
  rim=(.66,.254,.284)
 else:
  body=g.mix((.335,.147,.118),(1.55,.67,.376),light)
  rim=(2.41,.823,.295)
 edge=g.val('MAXIMUM',0,g.add(up,g.mul(mask,-.98)))
 illum=g.map(light,.0,.786,.153,.67)
 m=g.mul(g.map(light,.1,1.,.997,.125),g.madd(zfac,.87,.12),mask,.863*t)
 sheen=g.mix(src,body,m)
 sh=g.mix(sheen,rim,g.mul(edge,illum,zfac,.738*t),'ADD')
 if bank:
  # A single broad cloud field cropped by the edges of the long lens.
  f=g.vec('MULTIPLY',uv,(5.241,5.241,26.7))
  f=g.vec('ADD',f,(-3.21,1.446,1.087))
  l=g.noise(f,1,7.6,.566,.513)
  v=g.noise(g.vec('ADD',f,(0,0,.19)),1,7.6,.566,.513)
  broad=g.map(l,.394,.609,0,1)
  sq=g.map(light,.06,.94,.79,.134)
  dist=g.map(D,.002,.077,.148,1)
  m=g.mul(sq,broad,dist)
  c0=g.mix((.038,.071,.198) if nite else (.117,.104,.119),(.184,.091,.236) if nite else (1.206,.431,.195),light)
  sh=g.mix(sh,c0,m)
  silver=g.val('MAXIMUM',0,g.add(v,g.mul(l,-.92)))
  sh=g.mix(sh,(.263,.152,.31) if nite else (2.76,1.04,.32),g.mul(silver,sq,dist,.713),'ADD')
 g.set(camera,0,sh);g.arrange(next(n for n in g.ns if n.type=='OUTPUT_WORLD'))


def valley(g,sh,p,inc,dist,a,dp,night,style):
 # A light pool between the elevated ways, peaked at 20m and rapidly
 # disappearing by the occupied storeys. Continuous over the path of the lens.
 eye=g.vec('ADD',p,vector_scale(g,inc,dist))
 u=V((.454,-.891,0));v=V((.891,.454,0))
 zc=g.dot(p,u);ang=g.val('MAXIMUM',.2,g.dot(inc,u))
 sun=g.val('POWER',a,93 if not night else 49)
 warm=(.037,.039,.099) if night else (.646,.298,.127)
 cold=(.013,.019,.043) if night else (.091,.059,.071)
 color=g.mix(cold,warm,sun)
 dp0=dp.outputs['Is Camera Ray']
 # Both the depth and the height of each pocket change, avoiding a horizontal fog bank.
 for k,(d,height,s) in enumerate([(252,54,.287),(1946,102,.26),(2870,88,.351)]):
  x=g.val('DIVIDE',g.add(d,g.mul(zc,-1)),ang)
  p0=g.vec('ADD',p,vector_scale(g,inc,x))
  z=g.xyz(p0)[2]
  transverse=g.dot(p0,v)
  soft=g.noise(g.vec('MULTIPLY',p0,(.000921,.00128,.00293)),1.,5.7,.598,.338)
  fine=g.noise(g.vec('MULTIPLY',p0,(.00215,.002941,.00964)),1.,5.5,.541,.286)
  density=g.add(g.mul(soft,.786),g.mul(fine,.474))
  h=g.madd(soft,192,height-86.)
  band=g.map(g.add(z,g.mul(h,-1.)),208,-22,0,1)
  # Dark cut from the step-pyramid on the leeward side.
  leeward=g.map(transverse,-56,795,1.,.34)
  light=g.mul(g.map(density,.393,.907,.251,1.55),s)
  amount=g.mul(g.map(x,-216,181,0,1),g.map(g.add(dist,g.mul(x,-1)),-235,222,0,1),light,dp0,band,band,1. if style==1 else 1.43,cl=True)
  col=g.tint(color,g.madd(leeward,.824,.386))
  sh=g.blend(amount,sh,g.em(col))
 return sh

def overcast(w,az,alt,nite,style=1):
 g=Graph(w.node_tree,False)
 camera=[n for n in g.ns if n.type=='BACKGROUND'][-1]
 sh=camera.inputs[0].links[0].from_socket
 uv=next(n for n in g.ns if n.type=='TEX_COORD').outputs['Generated']
 facing=g.val('MAXIMUM',g.dot(uv,sunvec(az,alt)),.0001)
 up=g.xyz(uv)[2]
 f=g.vec('ADD',g.vec('MULTIPLY',uv,(5.4,5.4,32.51)),(.98,-.884,2.376))
 def sample(x):
  f0=g.vec('ADD',f,(0,0,x))
  a=g.noise(f0,1,7.4,.532,.46)
  b=g.noise(f0,3.7,4.,.569,.213)
  return g.add(a,g.madd(b,.43,-.195))
 a=sample(0);b=sample(.101)
 d=g.map(a,.403,.677,0,1)
 z=g.map(up,-.017,.073,.021,1)
 light=g.val('POWER',facing,56)
 haze=g.map(light,.497,.981,.879,.121)
 mask=g.mul(d,z,haze,.761 if style==1 else .998)
 body=g.mix((.016,.039,.092) if nite else (.103,.074,.062),(.27,.106,.192) if nite else (.911,.327,.102),light)
 sh=g.mix(sh,body,mask)
 line=g.map(g.add(b,g.mul(a,-.951)),.02,.137,0,1)
 sh=g.mix(sh,(.115,.047,.063) if nite else (1.52,.472,.196),g.mul(line,z,haze,g.madd(light,.742,.238),.495),'ADD')
 g.set(camera,0,sh);g.arrange(next(n for n in g.ns if n.type=='OUTPUT_WORLD'))


def relief(g,sh,p,inc,dist,a,dp,night,weight):
 # Oblique sunlight reaches the far eastern quarter between the two
 # rows of towers. Sample at fixed depths so the light holds in space.
 axis=V((.454,-.891,0));side=V((.891,.454,0));zc=g.dot(p,axis)
 ang=g.val('MAXIMUM',.2,g.dot(inc,axis))
 for u,h,r,f in [(-1090,233,394,.45),(-2850,396,322,.52),(-5235,500,644,.67)]:
  x=g.val('DIVIDE',g.add(u,g.mul(zc,-1)),ang)
  loc=g.vec('ADD',p,vector_scale(g,inc,x));z=g.xyz(loc)[2]
  noise=g.noise(g.vec('MULTIPLY',loc,(.00136,.00088,.0057)),1.,6.4,.586,.206)
  falloff=g.map(g.val('ABSOLUTE',g.add(z,-h)),0,r,1.,.19)
  w=g.map(g.dot(loc,side),(.028*(5670-u)),.118*(5670-u),0,1)
  cover=g.mul(g.map(x,-664,994,0,1),g.map(g.add(dist,g.mul(x,-1)),-310,315,0,1),dp.outputs['Is Camera Ray'],w,falloff,g.map(noise,.323,.666,.61,1.27),f*weight*(.54 if night else 1.),cl=True)
  a0=g.map(z,246,567,0.,1.)
  if night:col=g.mix((.021,.032,.092),(.118,.076,.154),a0)
  elif weight>1.:
   # Distract less from the near, lit edge of the Temple.
   col=g.mix((.375,.199,.151),(.921,.463,.231),g.map(z,94,418,0.,1.))
   if u==-5235:
    col=g.mix(col,(1.59,.766,.364),.61)
   if u==-1090:
    cover=g.mul(cover,g.map(noise,.33,.62,.586,1.1))
  else:col=g.mix((.307,.123,.071),(.927,.43,.205),a0)
  sh=g.blend(cover,sh,g.em(col))
 return sh
