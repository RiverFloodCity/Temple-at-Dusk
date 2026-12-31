"""Near-focus geometry for Cell, read from the flame positions at the time of exposure.
The animated flame positions, light curves and air movement are shared by all scales."""
from lib.finish import Batch,V,db,mat,surface,startmat
from math import tau,sin,cos,exp
from random import Random
import numpy as np

def halo():
 key='Votive   /   dark foot, tangerine tail'
 if db.materials.get(key):return db.materials[key]
 m,g=startmat(key,'#fdd087',.2,0,False)
 t=g.xyz(g.node('TexCoord').outputs['Generated'])[2]
 c=g.ramp(t,[(0,'#182437'),(.074,'#485a8d'),(.115,'#743329'),(.19,'#e56320'),(.306,'#ffac4c'),(.51,'#ffdb84'),(.79,'#ffb453'),(1,'#fa791e')],'EASE')
 p=g.ramp(t,[(0,.029),(.065,.12),(.117,.049),(.21,.653),(.52,1.),(.87,.73),(1,.139)])
 g.result(g.em(c,g.mul(p,12.93)))
 return m

def pillar(idx,co,r,h,metal,wire):
 # The edges of a dipped candle carry the wax down in shallow lobes.
 # Keep the well level and the hot rim translucent right under the flame.
 body=surface('Votive   /   citron ivory','#dfac65',.413,0,None,.102,.19,.00016,
              variation=.174,Subsurface_Weight=.49,Subsurface_Radius=(1.,.56,.27),Subsurface_Scale=.017)
 lid=surface('Votive   /   lip','#e9bf80',.359,0,None,.046,.065,.00007,glow='#ff9341',power=.22,Subsurface_Weight=.608,Subsurface_Radius=(1.,.51,.24),Subsurface_Scale=.017)
 pool=mat('Votive   /   pool','#f6af66',.218,.016,glow='#ffad60',power=.173,Coat_Weight=.385,Coat_Roughness=.177)
 wick=mat('Votive   /   char','#1f130f',.685)
 coal=mat('Votive   /   embers','#3e1710',.472,glow='#f96617',power=1.16)
 b=Batch('Votive   /   dressed %02d'%(idx+1),co)
 b.lathe((0,0,0),[(r*.984,0),(r*1.39,.003),(r*1.474,.005),(r*1.49,.006),
                (r*1.493,.011),(r*1.48,.012),(r*1.37,.014),(r*1.1,.018),(r*1.09,.021),
                (r*1.11,.026),(r*1.14,.027),(r*1.31,.031),(r*1.328,.033),(r*1.319,.04),
                (r*1.302,.042),(r*1.236,.042),(r*1.218,.041),(r*1.203,.038),(r*.98,.033)],metal,128)
 for z,w,t,m in [(.005,1.463,.00051,wire),(.0118,1.481,.000496,wire),(.021,1.086,.0007,metal),(.0266,1.136,.00067,wire),
                 (.033,1.322,.00053,wire),(.0393,1.315,.00062,wire),(.041,1.212,.00055,metal)]:
  b.hoop((0,0,z),r*w,t,m,128,8)
 seed=975+idx*411
 rng=Random(seed)
 def lip(t):
  wave=sin(3*t+.41*seed)+.417*cos(t*7+.596*seed)+.28*sin(11*t+2.1)+.135*sin(16*t)
  return .00608*wave+.00048*sin(t*26+idx)
 def bulge(t,u):
  return .0043*sin(t*5+.291*seed+u)+.0048*cos(t*3+u*.47)+.00299*sin(t*9+1.1*idx-u*.917)+.00136*cos(t*28+.84*idx)+.0028*cos(u*18.54+.829*tau*cos(t))
 # Flow down the outside is part of the wall, including the final bulge.
 # Work in metres, including at the narrowest tips. The last few rings
 # turn inward to form the meniscus where the wick meets the liquid.
 count=int((h-.049)/.00136)
 rings=[(.987,.033,0)]
 for i in range(count):
  z=.038+(h-.048)*i/(count-1)
  rings.append((1.,z,.778*exp(-(h-.01-z)/.0108)))
 rings.extend([(.994,h-.0066,.839),(.99,h-.004,.96),(.979,h-.0014,.989),
               (.955,h+.00057,1.),(.929,h+.00173,1.),(.906,h+.00169,.991),
               (.881,h+.00046,.963),(.838,h-.0017,.876),(.799,h-.0041,.775),
               (.744,h-.0075,.599),(.703,h-.0103,.479),(.671,h-.0123,.343),
               (.625,h-.0139,.17),(.59,h-.0146,.12),(.531,h-.0151,.05),(.488,h-.0153,.016),
               (.441,h-.01539,0.),(.334,h-.01541,0.),(.228,h-.0155,0.),(.109,h-.01581,0.),(.042,h-.01521,0.)])
 radial,z,q=np.asarray(rings).T[:,:,None]
 div=227
 T=tau*np.arange(div)[None,:]/div
 lip0=np.asarray([lip(x) for x in T[0]])[None,:]
 S=np.asarray([bulge(x,0.) for x in T[0]])[None,:]
 Z=z+q*lip0
 R=radial*r*(1.+S+q*(.017*np.cos(6*T+idx)+.011*np.cos(19*T-.4))+.0024*np.cos(54*z+.33*np.sin(6*T)))
 # Rivulets follow low points of the rim. Some are short and wide,
 # others reunite along a ridge. No separate shells or floating beads.
 n=(9,7,12)[idx]
 for j in range(n):
  center=tau*(j+rng.uniform(-.339,.341))/n-.19+idx*.41
  width=rng.uniform(.0024,.0052)
  phase=rng.random()*tau
  amp=rng.uniform(.00143,.0046)
  length=rng.uniform(.141,.576)
  if j in (0,4):length=[.88,.646,.771][idx]
  if j in (3,8):length=.114
  L=(h-.042)*length
  top=h+lip(center)
  down=(top-Z)
  v=down/L
  angle=T-(center+.05*np.sin(53*down+phase)+.025*np.cos(118*down+phase)+.064*v)
  width0=(.648+1.27*np.exp(-((down-.004)/.016)**2)+.671*np.exp(-((down-L+.002)/.00613)**2)+.086*np.cos(v*18.66+phase))*width
  d=2*r*np.sin(angle*.5)/width0
  peak=np.exp(-.844*d*d)
  swell=amp*(.612+.15*np.sin(v*13+phase)+.776*np.exp(-((L-down-.0019)/.0043)**2))
  taper=.5+.5*np.tanh((L-down)/.00128)
  swell*=taper*(.5+.5*np.tanh((radial-.896)/.058))
  R+=peak*swell
  Z-=.00111*peak*q
  Z+=.00025*np.sin(angle*7.+phase)*q
 # Surface of the melt is horizontal.
 Z[count+17:]=z[count+17:]
 rows=np.stack((R*np.sin(T),-R*np.cos(T),Z),axis=2)
 b.rows(rows.tolist(),[body if j<=count+1 else lid if j<count+16 else pool for j in range(len(rows)-1)],sm=True,cap=True)
 b.rope([(0,0,h-.0181),(-.0013,.0002,h-.009),(-.0007,.001,h-.005),(.0,.0001,h+.0052)],[.00141,.00123,.0015,.00082],wick,11)
 b.oval((.0,.00012,h+.003),(.00133,.00116,.00252),coal,14,10)
 return b
def dress(s):
 if s.get('Votives in focus'):return
 flames=sorted([o for o in s.objects if o.name.startswith('Flame • taper')],key=lambda o:o.location.x)
 original=sorted([o for o in s.objects if o.name.startswith('Votive • wax')],key=lambda o:o.name)
 assert len(original)==len(flames)==3
 for j,(o,f,r,h) in enumerate(zip(original,flames,(.052,.0415,.059),(.217,.329,.154))):
  base=V(f.location);base.z+=.002-h
  print('VOTIVE',j,base,[m.name for m in o.data.materials],flush=True)
  assert abs(base.z-.546)<.0005 and abs(base.x-(-.426,-.256,-.147)[j])<.0005
  c=o.users_collection[0]
  brass,gold=list(o.data.materials)[:2]
  pillar(j,c,r,h,brass,gold).finish(base)
  o.hide_render=True;o.hide_viewport=True
  f.data.materials.clear();f.data.materials.append(halo())
  for poly in f.data.polygons:poly.material_index=0
 s['Votives in focus']=True



