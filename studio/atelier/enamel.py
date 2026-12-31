"""Use the actual profile of a training dome as a paint gauge.
Lengths are measured in millimetres on the undeformed surface.
S10 and S11 share a film finish for the school domes. Each child has
a different set of worn palm contact points around the lower lip.
Use the Value labelled "Time in service" on the two enamel materials
to adjust how much of the primer is visible; these are regular nodes.
"""
from lib.craft import *
from lib.finish import Graph
from mathutils.kdtree import KDTree
import numpy as np

def surface_map(ob):
 # helmet.schoolcap lays the two ends of the profile down first.
 m=ob.data
 n=len(m.polygons[0].vertices)
 k=len(m.polygons[1].vertices)
 assert n==k and n in (81,144)
 stops=max(m.polygons[1].vertices)+1
 assert stops//n==82 and stops%n==0
 xyz=np.empty((len(m.vertices),3),'f')
 m.attributes['cut'].data.foreach_get('vector',xyz.ravel())
 grid=xyz[:stops].reshape(-1,n,3)
 dt=np.linalg.norm(np.diff(grid,axis=0),axis=-1)
 assert np.median(dt[29])<.005
 distances=np.vstack([np.zeros(n),np.cumsum(dt*1000.,axis=0)])
 # Folded metal borders two levels. Each can lose paint at the turn.
 d=np.abs(distances-distances[30])
 d[:27]=np.abs(distances[:27]-distances[26])
 theta=np.arange(n)*2.*np.pi/n
 name=ob.name.partition(' • ')[0]
 offset,mult,dirn={'Kei':(0.,1.,1),'Rani':(-.311,.847,1),'Pell':(.189,.936,-1),'Nima':(.367,.728,-1),'Tero':(-.55,.587,1)}[name]
 theta=theta*dirn+offset
 grip=np.zeros(n)
 # The broadest breaks are near the points where hands grasp the lip.
 for t,v,w in [(-2.36,2.4,.096),(-1.54,1.12,.242),(-.946,4.8,.104),
               (-.765,2.04,.206),(-.397,2.37,.061),(-.243,4.75,.079),
               (-.071,2.4,.051),(.163,1.71,.117),(.291,2.21,.038),
               (.647,3.59,.084),(.775,5.87,.06),(.876,1.86,.187),
               (1.138,1.84,.053),(1.348,2.1,.21),(2.17,1.8,.116)]:
  grip+=v*np.exp(-.5*((np.arctan2(np.sin(theta-t),np.cos(theta-t)))/w)**2)
 # The lower return sits just inside the outer lip.
 cloth=np.full(xyz.shape,[80.,0.,80.],dtype='f')
 field=cloth[:stops].reshape(-1,n,3)
 field[:,:,0]=d
 field[:,:,1]=grip*mult
 field[:27,:,1]*=.67
 # Locate the three raised, painted plates by their 19-column fairing grid.
 # Distances on the insert are geodesic along its two rulings. The dome
 # immediately around it is measured to the nearest point of its outline.
 verts=[]
 i=2+n*81
 while i<len(m.polygons):
  face=m.polygons[i]
  if len(face.vertices)==4:
   l,m1,m2,m3=face.vertices[:]
   if (m1,m2,m3)==(l+1,l+20,l+19) and l+608<=len(xyz):
    assert m.polygons[i+31*18-1].vertices[2]==l+607
    name=m.materials[face.material_index].name
    if name.startswith(('School • salt','School • teal')):
     panel=xyz[l:l+608].reshape(32,19,3)
     cut=np.zeros((32,19),'f')
     for axis in [0,1]:
      a=np.linalg.norm(np.diff(panel,axis=axis),axis=-1)
      v=np.zeros((32,19),'f')
      if axis==0:v[1:]=np.cumsum(a,axis=0)
      else:v[:,1:]=np.cumsum(a,axis=1)
      edge=np.minimum(v,v.max(axis=axis,keepdims=True)-v)
      cut=edge if not axis else np.minimum(edge,cut)
     mark=cloth[l:l+608].reshape(32,19,3)
     mark[:,:,2]=cut*1000.
     spline=np.concatenate([panel[0],panel[1:,-1],panel[-1,-2::-1],panel[-2:0:-1,0]])
     for u in (0.,.3333333,.6666667):verts.extend(spline+u*(np.roll(spline,1,axis=0)-spline))
    i+=31*18
    continue
  i+=1
 assert len(verts)==3*98*3,(ob.name,len(verts))
 tree=KDTree(len(verts))
 for j,v in enumerate(verts):tree.insert(v,j)
 tree.balance()
 for j,p in enumerate(xyz[:stops]):
  cloth[j,2]=min(80.,1000.*tree.find(p)[2])
 assert 'Wear at lip' not in m.attributes
 attr(ob,'Wear at lip','FLOAT_VECTOR','POINT',cloth)
 print('Dome',ob.name,n,np.round(grip.max(),2),len(verts),flush=True)

def coat(mat,wear=1.,label='porcelain'):
 m=mat.copy();m.name=mat.name+' / '+label
 g=Graph(m.node_tree,False)
 shader=next(q for q in g.ns if q.type=='BSDF_PRINCIPLED')
 out=next(q for q in g.ns if q.type=='OUTPUT_MATERIAL')
 def inp(k):return shader.inputs[k].links[0].from_socket
 base,normal,rough,metal=[inp(k) for k in ('Base Color','Normal','Roughness','Metallic')]
 uv=g.node('Attribute','Follows the cast shell',attribute_name='cut').outputs['Vector']
 wearvec=g.node('Attribute','Lip, hand contact, crown insert',attribute_name='Wear at lip').outputs['Vector']
 d,grip,inset=g.xyz(wearvec)
 control=g.node('Value','Time in service');control.outputs[0].default_value=wear
 w=control.outputs[0]
 coarse=g.noise(uv,82.,3.,.676,.384)
 fine=g.noise(uv,354.,3.,.74,.318)
 band=g.noise(g.vec('MULTIPLY',uv,(.53,.72,2.11)),147.,3.,.691)
 particle=g.noise(uv,1125.,2.,.695)
 # Breaks are discontinuous. Thin fingers of sound lacquer reach the lip,
 # interspersed with islands of the grey undercoat at the rolled edge.
 web=g.noise(g.vec('MULTIPLY',uv,(1.121,.928,.276)),186.,3.,.628,.278)
 jacket=g.noise(g.vec('MULTIPLY',uv,(.918,1.09,.184)),47.,2.,.593)
 hold=g.mul(g.map(web,.395,.519,.21,1.11),g.map(jacket,.357,.591,.76,1.066))
 strength=g.add(g.mul(coarse,6.131),g.mul(fine,7.544),g.mul(band,4.58),g.mul(particle,5.09),-11.6725)
 fray=g.add(g.mul(w,g.add(g.mul(grip,hold),.512)),strength,g.mul(d,-.846),-1.937)
 seat=g.add(g.mul(w,1.941),g.mul(strength,1.177),g.mul(inset,-1.06),-1.713)
 edge=g.val('MAXIMUM',fray,seat)
 binder=g.map(edge,-.971,-.136,.0,.923)
 loss=g.map(edge,-.376,.46,.0,.972)
 nick=g.map(edge,.824,2.024,.0,.92)
 recess=g.map(inset,2.,9.,.226,.0)
 patina=g.mul(g.map(d,0.,21.,.161,0.),g.map(coarse,.26,.72,.043,.965))
 stain=g.add(recess,patina)
 warm=g.mix(base,'836548',stain)
 primer=g.mix(warm,'a9a494',binder)
 under=g.mix(primer,'49484c',loss)
 steel=g.mix(under,g.mix('4f5054','b8bbc2',g.map(band,.314,.628,.0,1.)),nick)
 g.set(shader,'Base Color',steel)
 g.set(shader,'Metallic',g.mix(metal,.744,nick))
 g.set(shader,'Roughness',g.mix(rough,g.add(.518,g.mul(nick,-.166)),binder))
 hi=g.bump(binder,.000135,.407,normal,invert=True)
 hi=g.bump(loss,.000109,.477,hi,invert=True)
 g.set(shader,'Normal',hi)
 g.set(shader,'Coat Weight',g.madd(binder,-.155,.184))
 g.arrange(out)
 return m,control
def shells():
 return [o for o in sc().objects if o.type=='MESH' and 'Training • bonewhite shell' in o.name]
def treatment(amt=1.06,tag='training hall'):
 batch=shells()
 assert batch
 swaps={}
 for o in batch:
  surface_map(o)
  for j,m in enumerate(list(o.data.materials)):
   if m.name in ('School • salt white','School • teal grey'):
    if m not in swaps:swaps[m]=coat(m,amt,tag)
    o.data.materials[j]=swaps[m][0]
 assert len(swaps)==2
 return {v:k for k,(v,_) in swaps.items()},[c for _,c in swaps.values()]


