"""The shared vocabulary of temple interiors. All trim dimensions are in metres."""
from lib.finish import *
from lib.ornament import *
def stone(name,color,rough=.34,tex='marble_01',scale=3.2,glaze=.14,vein=.24,floor=False,dark=False):
 n='Masonry • '+name
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,color,rough)
 # Weathering and mineral streaks in architectural units. Sample adjoining faces together.
 p=g.node('TexCoord').outputs['Object']
 phase=g.node('ObjectInfo').outputs['Random']
 root=g.vec('ADD',p,g.combine(g.mul(phase,3.78),g.mul(phase,1.88),0))
 uv=g.vec('MULTIPLY',root,(.88/scale,1.12/scale,.97/scale))
 diff=g.tex(findmap(tex,'diff'),uv,box=True).outputs[0]
 lum=g.wire(g.node('RGBToBW'),diff)
 roughtex=g.tex(findmap(tex,'rough'),uv,'Non-Color',True).outputs[0]
 detail=g.noise(root,37,3,.63,.23)
 tone=g.noise(uv,3.6,6,.592,.46)
 dirt=g.map(detail,.286,.563,.822,1)
 threads=g.map(lum,.108,.65,1-vein,1+vein)
 hue=g.mul(threads,g.madd(tone,.37,.805),g.madd(phase,.053,.973),dirt)
 stain=g.map(tone,.163,.346,.192,.0)
 col=g.mix(g.tint(color,hue),'#654938' if not dark else '#292021',stain)
 micro=g.noise(root,238,3,.55)
 cut=g.madd(roughtex,.22,-.112)
 gloss=g.add(rough,cut,g.madd(detail,.19,-.096),g.mul(stain,.18))
 if floor:
  # A mild hone following the principal foot traffic and irregular polishing marks
  x,y,z=g.xyz(root)
  worn=g.tex(findmap('concrete_floor_worn_001','rough'),g.vec('MULTIPLY',root,(.172,.198,.17)),'Non-Color').outputs[0]
  walked=g.map(g.val('ABSOLUTE',g.add(x,g.mul(.5,tone))),1.6,4.,-.037,.013)
  gloss=g.add(gloss,walked,g.madd(worn,.33,-.18))
  bump=g.bump(worn,.00043,.28)
 else:bump=None
 bump=g.bump(micro,.000138 if floor else .000257,.451,bump)
 bump=g.bump(lum,.00045 if floor else .0014,.51,bump)
 if floor and name.startswith('Court • warm') and 'leafmould' in sc().get('Variant','').split('+'):
  from sets.ochre import years
  col,gloss,bump=years(g,col,gloss,bump,p,tone)
 scuffed='nacre' in sc().get('Variant','').split('+') and 'hand scuffed' in name
 spec=.316 if scuffed else .424
 polish=glaze*(.67 if scuffed else 1.)
 if scuffed and 'groundglass' in sc().get('Variant','').split('+'):
  # Each year the footwork circle is re-honed. Its matt centre leaves
  # the cool reflection of the windows intact on the peripheral band.
  x0,y0,_=g.xyz(p)
  radius=g.val('SQRT',g.add(g.mul(x0,x0),g.mul(y0,y0)))
  worn=g.map(g.add(radius,g.madd(tone,.517,-.223)),2.36,4.96,1.,0.)
  k=g.add(.221,g.mul(worn,.779))
  src=g.add(g.madd(detail,.183,.371),g.madd(tone,.067,-.031))
  gloss=g.add(gloss,g.mul(k,g.add(src,g.mul(-.91,gloss))))
  polish=g.mul(glaze,g.madd(k,-.513,.654))
  spec=g.madd(k,-.189,.326)
  col=g.tint(col,g.madd(worn,-.146,1.))
 g.result(g.bsdf(col,gloss,0,bump,Specular_IOR_Level=spec,Coat_Weight=polish,Coat_Roughness=gloss))
 return m
def alloy(name,col,patina,rough=.335,metal=.81,wear=.366,scale=.58):
 n='Metalwork • '+name
 if db.materials.get(n):return db.materials[n]
 m,g=startmat(n,col,rough,metal)
 p=g.node('TexCoord').outputs['Object']
 f=g.noise(p,4/scale,5,.618,.14)
 s=g.noise(p,61/scale,2,.694)
 spots=g.map(g.add(g.mul(.55,f),g.mul(.45,s)),.44,.633,0,wear)
 color=g.mix(g.tint(col,g.madd(f,.31,.842)),patina,spots)
 gloss=g.add(rough,g.mul(spots,.207),g.madd(s,.205,-.1))
 norm=g.bump(s,.000085,.38)
 oxide=g.madd(spots,-.412,metal)
 g.result(g.bsdf(color,gloss,oxide,norm,Anisotropic=.23))
 return m
class House:
 def __init__(self):
  self.lime=stone('Calcite','#cfb693',.422,'grey_plaster_02',3.1,.05,.14)
  self.bone=stone('Ivory travertine','#e4d3b5',.328,'marble_01',3.8,.12,.216)
  self.umber=stone('Umber porphyry','#654733',.379,'granite_tile_03',2.81,.123,.32,dark=True)
  self.sand=stone('Mesa','#b3845e',.394,'grey_plaster_02',2.413,.05,.192)
  self.red=stone('Iron clay','#893d28',.381,'white_plaster_02',2.22,.08,.238)
  self.ink=stone('Carbonite','#282928',.372,'granite_tile_03',2.313,.125,.34,dark=True)
  self.basalt=stone('Honed olivine','#43413b',.43,'concrete_floor_worn_001',2.72,.115,.24,dark=True)
  self.tile=stone('High polish • shell','#baa280',.239,'marble_01',3.15,.21,.238,True)
  self.slate=stone('High polish • shale','#343436',.248,'marble_01',4.28,.21,.28,True,True)
  self.russet=stone('High polish • jasper','#77412d',.235,'granite_tile_03',4.4,.214,.31,True,True)
  self.ochre=stone('High polish • ochre','#9d775a',.237,'marble_01',3.7,.211,.23,True)
  self.brass=alloy('temple gilt','#d7a262','#724429',.256,.8,.321)
  self.lightgold=alloy('electrum','#e1bc7f','#948157',.233,.83,.27)
  self.bronze=alloy('worked bronze','#8e5c37','#244141',.341,.77,.71)
  self.copper=alloy('chased copper','#b16543','#3a251e',.321,.77,.435)
  self.steel=alloy('satin nickel','#9a9d9d','#55565a',.29,.79,.31)
  self.forge=alloy('blued iron','#333039','#472d27',.342,.72,.419)
  self.trim=alloy('espresso','#4e3527','#242227',.362,.68,.472)
  self.ebony=surface('Timber • ebonised','#44271d',.352,.085,'mocha_oak_veneer',2.17,.44,.00056,scales=(1.41,1.14,.53),variation=.189,Coat_Weight=.22,Coat_Roughness=.285)
  self.walnut=surface('Timber • walnut','#74402a',.327,.056,'mocha_oak_veneer',1.61,.67,.00072,scales=(1.34,1.18,.5),variation=.216,Coat_Weight=.205,Coat_Roughness=.341)
  self.padding=surface('Leather • worn oxblood','#6b251e',.423,.024,'brown_leather',.52,.236,.00053,variation=.324,Coat_Weight=.089)
  self.gap=mat('Recess • lamp black','#131315',.69,.04)
  self.globe=emit('Practical • opal','#ffce91',5.4)
  self.amber=emit('Practical • flame','#ff9436',4.11)
  self.wick=emit('Practical • lantern core','#ffe0a8',11.1)
  self.white=emit('Practical • soft white','#ffebcb',2.79)
  self.blue=emit('Practical • cerulean','#73dcff',3.72)
  self.jade=emit('Practical • status','#68f6d4',3.484)
  self.warning=emit('Practical • bell','#ff3821',4.77)
  self.screen=mat('Inset • black glass','#11191c',.186,.377,Coat_Weight=.48,Coat_Roughness=.098)
def floortile(g,x,y,z,w,h,ma,d=.11,gap=.005):
 g.block((x,y,z-d*.5),(w-gap,h-gap,d),ma)
def cornice(g,p,w,h,profile,corner=.02,j=3):
 """Stack chamfered cross sections. Each entry is (z, outward extension, material above)."""
 with g.xf(p):
  rows=[]
  for z,d,m in profile:
   r=min(.48*min(w+2*d,h+2*d),max(.000001,corner+.23*d))
   rows.append([(x,y,z) for x,y in rounded(w+2*d,h+2*d,r,j)])
  g.rows(rows,[p[2] for p in profile],cap=True,sm=False)
def nested(g,x,y,z,w,h,path,plane='XZ',radius=.04):
 """Concentric reveal in the front face. Positive depth comes out toward -Y or upward."""
 for i in range(len(path)-1):
  inset,offset,m=path[i];inset2,offset2,_=path[i+1]
  a=[(u+x,v+z) for u,v in rounded(w-inset*2,h-inset*2,max(.001,radius-inset*.43),5)]
  q=[(u+x,v+z) for u,v in rounded(w-inset2*2,h-inset2*2,max(.001,radius-inset2*.43),5)]
  if plane=='XZ':
   g.rows([[(u,y-offset,v) for u,v in a],[(u,y-offset2,v) for u,v in q]],m)
  else:g.rows([[(u,v,y+offset) for u,v in a],[(u,v,y+offset2) for u,v in q]],m)
def plate(g,x,y,z,w,h,ma,rim,well,d=.022,r=.061):
 g.rounded((x,y,z),(w,d,h),r,ma,'XZ')
 nested(g,x,y-d*.5,z,w,h,[(.0,.0,rim),(.01,.012,rim),(.023,.012,well),(.036,.001,well)],radius=r)
def ringfloor(g,p,rs,n=96):
 x,y,z=p
 for (ri,ma),(ro,_) in zip(rs,rs[1:]):
  g.band((x,y,z-.013),max(.0004,ri),ro,.026,ma,n,False)
def fantrim(g,p,ri,ro,z0,segments,mats,a=0,da=tau,gap=.004,steps=5):
 x,y,z=p
 for i in range(segments):
  u=a+da*i/segments
  q=gap/ri*.5
  aa=np.linspace(u+q,u+da/segments-q,steps)
  pts=[(x+r*cos(t),y+r*sin(t)) for r,ll in ((ro,aa),(ri,aa[::-1])) for t in ll]
  g.extrude(pts,z+z0,.023,mats[i%len(mats)],'XY')
def archribs(g,p,ri,ro,deep,ma,n=48,r=0,start=0,end=pi):
 with g.xf(p,r):
  ts=np.linspace(start,end,n+1)
  rows=[[(R*cos(t),d,R*sin(t)) for t in ts] for R,d in [(ro,deep/2),(ro,-deep/2),(ri,-deep/2),(ri,deep/2)]]
  g.rows(rows,ma,wrap=False,loop=True,sm=True,rev=False)
def flatarch(g,x,y,z,width,rise,thick,depth,m,n=32):
 with g.xf((x,y,z)):
  t=np.linspace(0,pi,n+1)
  rows=[[(R*cos(u),d,h*sin(u)) for u in t] for R,d,h in [(width/2,depth/2,rise),(width/2,-depth/2,rise),(width/2-thick,-depth/2,rise-thick),(width/2-thick,depth/2,rise-thick)]]
  g.rows(rows,m,wrap=False,loop=True,sm=True,rev=False)
def studs(g,p,count,axis,step,r,m):
 for j in range(count):g.oval(V(p)+V(axis)*((j-(count-1)/2)*step),(r,r*.47,r),m,8,5)
def cove(g,p,w,h,m,frame,edge):
 x,y,z=p
 g.rounded(p,(w,.082,h),min(.016,h*.46),frame,'XZ')
 g.rounded((x,y-.043,z),(w-.06,.006,h-.038),min(.013,h*.35),edge,'XZ')
 g.rounded((x,y-.047,z),(w-.1,.004,h-.07),min(.01,h*.4),m,'XZ')
def world_fill(col='#94aabb',power=.34):
 w=db.worlds.new('Cool return');sc().world=w
 g=Graph(w.node_tree)
 g.result(g.wire(g.node('Background'),col,power),world=True)
def panel(co,name,p,to,w,h,power,c,spread=145,spec=1):
 return light(name,p,'AREA',power,c,co,to,w,h,spec=spec,spread=spread)
def pool(co,name,p,to,watts,c,angle=44,blur=.68,size=.15):
 o=light(name,p,'SPOT',watts,c,co,to,size)
 o.data.spot_size=rad(angle);o.data.spot_blend=blur
 return o
def haze(co,p,dims,density=.003,aniso=.3,col='#f0e4d4',bounce=1):
 o=block('Fine air / sunlight',p,dims,atmosphere('Aerosol • '+str(density),col,density,aniso),co)
 o.display_type='WIRE';sc().cycles.volume_bounces=bounce
 return o

