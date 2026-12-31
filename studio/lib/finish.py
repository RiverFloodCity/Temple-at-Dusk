"""Surface graphs and practical lights. Values are scene-linear. Web colour codes are sRGB."""
from lib.craft import *
class Graph:
 def __init__(self,t,clear=True):
  self.t=t;self.ns=t.nodes;self.lk=t.links
  if clear:self.ns.clear()
  self.used=set()
 def node(self,kind,name=None,**props):
  n=self.ns.new('ShaderNode'+kind)
  if name:n.label=name
  for k,v in props.items():setattr(n,k,v)
  return n
 def set(self,n,k,v):
  if v is None:return n
  a=n.inputs[k]
  if isinstance(v,b.types.NodeSocket):self.lk.new(v,a)
  elif isinstance(v,b.types.Node):self.lk.new(v.outputs[0],a)
  elif a.type=='RGBA':a.default_value=c4(v)
  else:a.default_value=v
  return n
 def wire(self,n,*args):
  for k,t in enumerate(args):self.set(n,k,t)
  return n.outputs[0]
 def val(self,op,*args,cl=False):return self.wire(self.node('Math',operation=op,use_clamp=cl),*args)
 def vec(self,op,*args):return self.wire(self.node('VectorMath',operation=op),*args)
 def dot(self,a,w):
  n=self.node('VectorMath',operation='DOT_PRODUCT');self.wire(n,a,w);return n.outputs[1]
 def combine(self,x,y,z):return self.wire(self.node('CombineXYZ'),x,y,z)
 def xyz(self,v):return self.set(self.node('SeparateXYZ'),0,v).outputs
 def mul(self,*args,cl=False):
  t=args[0]
  for a in args[1:]:t=self.val('MULTIPLY',t,a,cl=cl)
  return t
 def add(self,*args):
  t=args[0]
  for a in args[1:]:t=self.val('ADD',t,a)
  return t
 def madd(self,x,k,m,cl=False):return self.val('MULTIPLY_ADD',x,k,m,cl=cl)
 def map(self,x,a,w,c,d,cl=True):
  return self.wire(self.node('MapRange',clamp=cl),x,a,w,c,d)
 def mix(self,a,w,f,mode='MIX',cl=False):
  n=self.node('MixRGB',blend_type=mode,use_clamp=cl)
  return self.wire(n,f,a,w)
 def tint(self,a,w,f=1):return self.mix(a,w,f,'MULTIPLY')
 def noise(self,p,k=1,detail=3,rough=.54,dist=0):
  n=self.node('TexNoise');self.set(n,'Scale',k);self.set(n,'Detail',detail);self.set(n,'Roughness',rough);self.set(n,'Distortion',dist)
  return self.wire(n,p)
 def ramp(self,fac,values,mode='LINEAR'):
  n=self.node('ValToRGB')
  t=n.color_ramp;t.interpolation=mode
  t.elements.remove(t.elements[1])
  for i,(k,c) in enumerate(values):
   e=t.elements.new(k) if i else t.elements[0]
   e.position=k;e.color=c4(c)
  return self.wire(n,fac)
 def bump(self,height,distance,strength,normal=None,invert=False):
  n=self.node('Bump',invert=invert)
  for k,v in zip(['Strength','Distance','Height','Normal'],[strength,distance,height,normal]):self.set(n,k,v)
  return n.outputs[0]
 def tex(self,f,uv=None,color='sRGB',box=False,inter='Linear'):
  im=image(f,color)
  n=self.node('TexImage',im.name,image=im,interpolation=inter)
  if box:n.projection='BOX';n.projection_blend=.17
  self.set(n,0,uv)
  return n
 def bsdf(self,col,rough=.55,metal=0,norm=None,glow=None,power=0,**args):
  n=self.node('BsdfPrincipled')
  for k,v in {'Base Color':col,'Roughness':rough,'Metallic':metal,'Normal':norm,'Emission Color':glow,'Emission Strength':power,**{k.replace('_',' '):v for k,v in args.items()}}.items():self.set(n,k,v)
  return n
 def em(self,col,k=1):return self.wire(self.node('Emission'),col,k)
 def blend(self,t,a,w):return self.wire(self.node('MixShader'),t,a,w)
 def arrange(self,root):
  levels={};edges=defaultdict(list)
  for lk in self.lk:edges[lk.to_node].append(lk.from_node)
  def walk(n,dep):
   if n in levels and levels[n]>=dep:return
   levels[n]=dep
   for inp in edges[n]:walk(inp,dep+1)
  walk(root,0)
  offsets=defaultdict(int)
  for n,dep in levels.items():
   n.location=(600-dep*310,300-offsets[dep])
   offsets[dep]+=max(245,136+len(n.inputs)*27,440 if 'Tex' in n.bl_idname else 0)
 def result(self,surface,volume=None,world=False):
  o=self.node('OutputWorld' if world else 'OutputMaterial')
  self.set(o,0,surface);self.set(o,1,volume);self.arrange(o)
def image(f,color='sRGB'):
 f=str(Path(f).resolve())
 im=db.images.load(f,check_existing=True)
 if im.colorspace_settings.name!=color:im.colorspace_settings.name=color
 return im
def startmat(name,col='#888888',rough=.45,metal=0,sample=False):
 m=db.materials.new(name);m.use_nodes=True
 m.diffuse_color=tuple(min(1,x) for x in c4(col));m.roughness=min(1,rough);m.metallic=metal
 if not sample:m.cycles.emission_sampling='NONE'
 return m,Graph(m.node_tree)
def mat(name,col,rough=.45,metal=0,glow=None,power=0,sample=False,**kwargs):
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,col,rough,metal,sample)
 g.result(g.bsdf(col,rough,metal,glow=glow,power=power,**kwargs));return m
def emit(name,col,power=1,sample=False,camera_only=False):
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,col,sample=sample)
 sh=g.em(col,power)
 if camera_only:sh=g.blend(g.node('LightPath').outputs['Is Camera Ray'],g.node('BsdfTransparent'),sh)
 g.result(sh)
 return m
def findmap(tex,suffix):
 a=AS/'raw/haven'
 f=a/f'{tex}_{suffix}_2k.jpg'
 if f.exists():return f
 if suffix=='diff':return a/f'{tex}_albedo_2k.jpg'
 return None
def surface(name,col,rough=.4,metal=0,tex=None,repeat=2.4,grain=.24,bump=.0004,scales=None,variation=.12,world=False,glow=None,power=0,locked=False,**kwargs):
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,col,rough,metal)
 p=g.node('NewGeometry').outputs['Position'] if world else g.node('TexCoord').outputs['Object']
 if locked:p=g.node('Attribute',attribute_name='cut').outputs['Vector']
 sca=tuple(i/repeat for i in scales) if scales else (1/repeat,)*3
 uv=g.vec('MULTIPLY',p,sca)
 blot=g.noise(uv,1.85,4,.66,.18)
 vari=g.madd(blot,variation*2,1-variation)
 norm=None;h=None
 if tex:
  diff=g.tex(findmap(tex,'diff'),uv,box=True).outputs[0]
  lum=g.wire(g.node('RGBToBW'),diff)
  h=g.tex(findmap(tex,'disp'),uv,'Non-Color',True).outputs[0] if findmap(tex,'disp') else lum
  sheen=g.tex(findmap(tex,'rough'),uv,'Non-Color',True).outputs[0]
  tonal=g.madd(lum,grain*2.8,1-grain*.72)
 else:
  h=g.noise(uv,46,4,.62)
  sheen=h;tonal=g.madd(h,grain*2.5,1-grain*1.25)
 col1=g.tint(col,g.mul(tonal,vari))
 microrough=g.add(g.madd(sheen,.24,rough-.12),g.madd(blot,.18,-.09))
 if bump:
  fine=g.noise(p,550,2,.6) if repeat<7 else None
  if fine is not None:norm=g.bump(fine,min(.00015,bump*.27),.4)
  norm=g.bump(h,bump,.65,norm)
 g.result(g.bsdf(col1,microrough,metal,norm,glow,power,**kwargs));return m
def glass(name='Inert gas • clear',tint='#b6defd',weight=.095,rough=.05):
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,tint,rough)
 r=g.wire(g.node('Fresnel'),1.46)
 # dual surface approximation, the sun passes through the windows
 f=g.add(weight,g.mul(r,1-weight))
 f=g.mul(f,g.val('SUBTRACT',1,g.node('LightPath').outputs['Is Shadow Ray']))
 g.result(g.blend(f,g.node('BsdfTransparent'),g.bsdf(tint,rough,1)))
 return m
def sunvec(az,alt):
 return V((sin(rad(az))*cos(rad(alt)),cos(rad(az))*cos(rad(alt)),sin(rad(alt))))
SKIES={
 'saffron':('industrial_sunset',.6011,4.25,(1.38,.80,.48)),
 'copper':('industrial_sunset_02',.5995,2.30,(1.35,.90,.66)),
 'rose':('belfast_sunset',.605,2.10,(1.28,.74,.77)),
 'violet':('qwantani_dusk_2',.610,9.0,(.94,.90,1.22)),
 'blue':('qwantani_dusk_2',.610,8.6,(.32,.54,1.10))}
def world(style,az,alt,strength=.37,vis=1,rotation=0,ambient=None,lim=9,scale=1,low=False,shift=0,drama=0):
 w=db.worlds.new('Sky • '+style);w.use_nodes=True;sc().world=w;w.cycles.sample_map_resolution=1024
 g=Graph(w.node_tree);imname,u0,elev,tint=SKIES[style]
 f=AS/f'raw/haven/{imname}_puresky_{"2k" if low else "8k"}.hdr'
 im=db.images.load(str(f),check_existing=True)
 n=g.node('TexEnvironment','Afternoon • CC0',image=im,interpolation='Linear')
 v=g.node('TexCoord').outputs['Generated']
 raw_v=v
 if drama:
  z=g.xyz(v)[2]
  source=sunvec(az,alt)
  v=g.vec('ADD',v,-source*(1-1/scale))
  scale=1
 if scale!=1 or shift:
  v=g.vec('MULTIPLY',v,(1.,1.,scale))
  if shift:v=g.vec('ADD',v,(0.,0.,shift))
 zdir=tau*(.5-u0)-pi/2+rad(az+rotation)
 v=g.wire(g.node('VectorRotate',rotation_type='Z_AXIS'),v,None,None,zdir)
 if abs(alt-elev)>.001:
  v=g.vec('ADD',v,(0,0,sin(rad(elev))-sin(rad(alt))))
 sky=g.tint(g.wire(n,v),tint)
 path=g.node('LightPath')
 mask=g.add(path.outputs['Is Camera Ray'],path.outputs['Is Glossy Ray'])
 lit=g.vec('MINIMUM',sky,(lim,)*3)
 if ambient is not None:lit=g.mix(lit,ambient[0],ambient[1])
 a=g.wire(g.node('Background'),lit,strength)
 if drama:
  z=g.xyz(raw_v)[2]
  isblue=style in ('blue','violet')
  a0=hexa('#8789d5') if isblue else (1.48,1.,.58)
  a1=(.17,.36,.59) if isblue else (.62,.392,.222)
  a2=(.13,.22,.41) if isblue else (.18,.146,.139)
  tint2=g.ramp(g.map(z,-.03,.184 if isblue else .127,0,1),[(0,a0),(.28,a0),(.72,a1),(1,a2)],'EASE')
  sky=g.tint(sky,tint2,drama)
  if not isblue:
   # visual highlight compression above the exposure of the city
   sky=g.vec('MINIMUM',sky,(62.,44.,27.))
  zfac=g.map(z,-.05,.027,.74,.0)
  horizon=g.mix([.195,.265,.447] if isblue else [.44,.32,.23],[1.1,.45,.28] if isblue else [3.35,1.75,.63],g.val('POWER',g.val('MAXIMUM',g.dot(raw_v,sunvec(az,alt)),0),8))
  sky=g.mix(sky,horizon,zfac)
  if isblue:
   forward=g.val('POWER',g.val('MAXIMUM',g.dot(raw_v,sunvec(az,1)),0),18)
   zfac=g.map(z,-.01,.095,1.,.0)
   blush=g.tint((1.8,.75,.303),g.mul(zfac,zfac,forward))
   sky=g.mix(sky,blush,1,'ADD')
  else:
   halo=g.val('POWER',g.val('MAXIMUM',g.dot(raw_v,sunvec(az,3)),0),76)
   sky=g.mix(sky,g.tint((1.56,1.2,.138),halo),.83,'ADD')
 c=g.wire(g.node('Background'),sky,vis)
 g.result(g.blend(mask,a,c),world=True)
 return w
def atmosphere(name,col,density,aniso=.32,absorb=None,emission=None):
 m,g=startmat(name,col)
 vs=g.wire(g.node('VolumeScatter'),col,density,aniso)
 if absorb:vs=g.wire(g.node('AddShader'),vs,g.wire(g.node('VolumeAbsorption'),absorb,density))
 if emission:vs=g.wire(g.node('AddShader'),vs,g.em(*emission))
 g.result(None,vs);return m
def motes(co,lo,hi,count,seed=34,mult=1):
 rng=random.Random(seed);j=Batch('Pollen / fine suspended stone',co)
 m=mat('Motes • quartz','#e3cf9a',.56,0,'#fee6bc',.09)
 for i in range(count):
  p=[rng.uniform(a,w) for a,w in zip(lo,hi)];r=rng.uniform(.0003,.002)*mult
  j.oval(p,(r,r*.9,r*1.5),m,4,3)
 o=j.finish()
 if o:
  key(o,'location',1,(0,0,0));key(o,'location',sc().frame_end,(.18,.028,.116));linear_keys(o)
 return o
