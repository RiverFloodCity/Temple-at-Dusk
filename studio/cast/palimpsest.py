"""Maela. Sculpt the large planes in the neutral pose, carry their surface
distances through the expression shapes, and comb individual brow hairs in
the same space. Helpers use millimetres at the level of the eye centres.
"""
from cast.rig import *
from lib.finish import *
from mathutils.bvhtree import BVHTree
from mathutils.interpolate import poly_3d_calc

def fade(x,a,b):
 t=np.clip((x-a)/(b-a),0.,1.)
 return t*t*(3.-2.*t)
def anatomy(a,v,o=None):
 dust='cashmere' in sc().get('Variant','').split('+')
 e=a.j0('eye.L')
 x,y,z=((v-np.array([0,e.y,e.z]))*1000.).T
 u=abs(x)
 front=fade(y,13.,-4.)
 eye=e.x*1000.
 def arc(x,c,w):return np.exp(-((x-c)/w)**2)
 def post(c,h,w,t):return arc(u,c,w)*arc(z,h,t)*front
 # Compress beside the smile, return the cheek, and soften the jawline.
 t=fade(z,-36.,-82.)
 laugh=u-(16.2+19.5*t-3*t*t+1.35*np.sin(t*3.77)+.413*np.sign(x))
 lip=fade(z,-36.,-47.)*fade(z,-91.,-71.)*front
 under=z+13.41-.016*(u-eye+.74)**2+.87*np.sin(.194*x)
 if o is None:
  dent=1.56*arc(laugh,0.,2.93)*lip-.75*arc(laugh,5.4,5.91)*lip
  dent+=.784*post(39.,-38.,14.24,14.)-.82*post(39.,-23.,12.6,13.)
  dent+=.638*post(29.,-17.5,15.,5.17)-.929*post(28.,-11.,14.,3.6)
  dent+=.821*post(47.,5.66,7.,6.132)-.631*post(28.,10.8,11.,4.12)
  dent-=1.102*post(39.4,-65.,11.,11.)
  sag=(1.42*post(42.,-65.,12.3,18.)+.637*post(38.7,-23.,11.,10.))
  v[:,1]+=.001*dent;v[:,2]-=.001*sag
  return
 # Signed distances and their smooth masks are interpolated separately.
 # No line drawing across the eye opening or at the back of the skull.
 outer=u-44.18
 lateral=fade(u,39.,47.)*fade(u,62.3,51.)*fade(y,20.,-1.)
 brow=(z-29.6+.00593*u*u+.67*np.sin(.18*x+.432)+np.cos(.15*x))
 arcs=[
  (under,post(30.5,-12.,19.,7.4)*.881),
  (laugh/1.52,lip*(.679 if dust else .897)),
  (brow,post(3.,29.,28.,8.6)*(.598 if dust else .729)),
  (z-.335*outer-1.472-.032*outer**2,lateral*.536),
  (z+.238*outer+.353+.011*outer**2,lateral*.768),
  (z+.782*outer+4.164+.011*outer**2,lateral*(.402 if dust else .621)),
  (brow-5.209-.688*np.sin(x*.117),post(13.,35.,32.,9.)*.547),
  (u-4.05-.007*(z-10.)**2,post(5.,15.,8.,9.4)*.507),
  (z+76.11-.013*u*u,post(0.,-76.,15.,7.9)*.733)
 ]
 for i in range(3):
  q=arcs[i*3:i*3+3]
  attr(o,'score%d'%i,'FLOAT_VECTOR','POINT',np.column_stack([d for d,m in q]))
  attr(o,'force%d'%i,'FLOAT_VECTOR','POINT',np.column_stack([m for d,m in q]))

def patina(g,base,bump,warm,pore):
 knot=g.add(g.madd(warm,1.68,-.84),g.madd(pore,.625,-.312))
 broad=[];tips=[]
 for i in range(3):
  ds=g.xyz(g.node('Attribute',attribute_name='score%d'%i).outputs['Vector'])
  ms=g.xyz(g.node('Attribute',attribute_name='force%d'%i).outputs['Vector'])
  for d,w in zip(ds,ms):
   h=g.val('ABSOLUTE',g.add(d,knot))
   crest=g.map(h,1.156,.041,0.,1.)
   core=g.mul(crest,crest,w)
   tips.append(core)
   broad.append(g.mul(w,g.map(h,2.87,.28,0.,1.)))
 soft=g.add(*broad)
 fine=g.mul(g.add(*tips),g.map(warm,.28,.648,.122,1.))
 level=g.add(g.mul(fine,.593),g.mul(soft,.242))
 base=g.tint(base,g.mix((1.,1.,1.),(.213,.091,.04),g.mul(level,.722,cl=True)))
 bump=g.bump(level,.000662,.752,bump,True)
 return base,bump

def brows(a,ob):
 # The root and tip travel with the barycentric position along the original
 # expression study. The moving surface never drifts through a rigid patch.
 rng=random.Random(9183);e=a.j0('eye.L')
 vert=[v.co.copy() for v in ob.data.vertices]
 polys=[list(p.vertices) for p in ob.data.polygons]
 tree=BVHTree.FromPolygons(vert,polys)
 dust='cashmere' in sc().get('Variant','').split('+')
 mat1=mat('Cast • ash roots','#675549' if dust else '#52433c',.514,Specular_IOR_Level=.251)
 mat2=mat('Cast • silver','#bcb1ab' if dust else '#99847a',.488,Specular_IOR_Level=.31)
 m3=mat('Cast • umber','#554138' if dust else '#392c25',.462,Specular_IOR_Level=.28)
 batch=a.group('Fine brows')
 lift=ob.data.shape_keys.key_blocks['brow'].data
 shifts=[]
 for side in [-1.,1.]:
  for i in range(191):
   f=rng.random()**1.197
   center=14.8+34.1*f
   root=rng.gauss(-1.13,1.108)*(1.-.439*f)
   length=rng.uniform(2.5,6.4)*(1.-.24*f)
   bend=rng.uniform(.016,1.081)
   rise=rng.uniform(.23,1.14)*(.78+2.*(1.-f)**4)
   path=[];disp=[]
   for j in range(6):
    t=j/5.
    x=center+length*t*(.48+.52*step(f,.03,.26))
    z=15.71-.0211*(x-32.8)**2+root+rise*t+bend*sin(t*pi)
    z+=.301*side-.943*step(f,.34,.92)
    source=V((side*.001*x,e.y-.1,e.z+.001*z))
    pos,normal,which,dist=tree.ray_cast(source,Y)
    if pos is None:break
    pv=polys[which]
    w=poly_3d_calc([vert[k] for k in pv],pos)
    disp.append(sum(((lift[k].co-vert[k])*b for k,b in zip(pv,w)),V()))
    path.append(pos+normal*(.00024+.000521*sin(t*2.53)+t*.000213))
   if len(path)!=6:continue
   r=rng.uniform(.000068,.000129)
   if dust:r*=.907*(.672+.328*step(f,.0,.16))*(1.-.452*step(f,.696,.977))
   batch.rope(path,[r*(1-.81*(j/5)**2) for j in range(6)],rng.choice((mat1,mat1,mat2,mat2,m3)),4)
   shifts.extend([d for d in disp for _ in range(4)])
 hair=batch.finish()
 a.bind(hair,'Head')
 hair.shape_key_add(name='Basis',from_mix=False)
 k=hair.shape_key_add(name='brow',from_mix=False)
 assert len(shifts)==len(k.data)
 for p,d in zip(k.data,shifts):p.co+=d
 k.slider_min=-.28;k.slider_max=1.42
 a.add_expr(k,'brow')
