"""Droids and hand training remotes. Separate hubs for motion. Reuse fixed parts."""
from atelier.helmet import ceramic
from atelier.register import *
from lib.finish import *
class Mechanism:
 def __init__(self,j,co=None):
  self.H=RISE[j];self.edition=j
  self.co=collection('Cast   /   '+label(j),co)
  self.co['Front']='-Y';self.co['Source number']=j
  self.root=obj(TITLES[j-1]+' / parking',None,self.co)
  self.root['Reference']=TITLES[j-1]
  self.root['Edition']=j
  self.root['Standing metres']=self.H
  self.e=V((0.,-.16,.721*self.H))
 def j0(self,name):return self.e.copy()
def optical(name,col,metal=.723):
 return surface('Optic • '+name,col,.198,metal,repeat=.087,grain=.128,bump=.000028,locked=True,Coat_Weight=.51,Coat_Roughness=.164)
def target(co,tapping=False):
 """Model supplied in Temple_Assets, no. 97, by alexeyshadrin80 CC BY 4.0.
 The designer's nacelles define the optical axes. Keep them intact. Smooth only
 within machined boundaries. Establish dark breaks between overlapping plates."""
 root=obj('Practice float • aperture and gimbals',None,co)
 root.empty_display_size=.033
 root['Adaptation']='Marksman-H | alexeyshadrin80 | CC BY 4.0 | supplied 34 / 097'
 root['Diameter / sensor to sensor']=.234
 names=['Sealed casing','Polished iris','Sensors','Adjusters','Sight rings','Reaction jets','Bearings','Infrared']
 for i,k in enumerate([5,7,8,9,10,11,12,13]):
  name='Marksman • '+names[i]
  if db.meshes.get(name):
   obj(name,db.meshes[name],co,root)
   continue
  p=AS/'cast/Remote'/('097_'+str(k)+'.npz')
  if not p.is_file():p=ROOT/'work/atelier/source'/p.name
  with np.load(p) as src:
   v=src['v']*(.234/109.596611)
   f=src['tri']
  nickel=surface('School • annealed bronze','978977',.287,.876,repeat=.089,bump=.000071,grain=.282,locked=True)
  smoked=surface('School • sight glass','#173043',.198,.814,repeat=.38,grain=.118,bump=.000016,locked=True,Coat_Weight=.81,Coat_Roughness=.146,glow='#fb9848',power=1.79)
  mats=[ceramic(0),nickel,smoked,ceramic(0),ceramic(3),ceramic(1),optical('gimbal','40424e'),optical('polariser','3a495b')]
  o=mesh(name,v.tolist(),f.tolist(),mats[i],co,root,sm=True)
  import bmesh
  bm=bmesh.new();bm.from_mesh(o.data)
  bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.00000193)
  if k==9:
   trim=surface('School • smoked chrome','#545056',.387,.721,repeat=.096,grain=.251,bump=.000083,locked=True)
   for m in (nickel,trim,ceramic(1)):o.data.materials.append(m)
   bm.verts.ensure_lookup_table()
   rest=set(bm.verts[:])
   while rest:
    hit={rest.pop()};queue=list(hit)
    while queue:
     q=queue.pop()
     for e in q.link_edges:
      y=e.other_vert(q)
      if y not in rest:continue
      queue.append(y);hit.add(y);rest.remove(y)
    count=len(hit)
    i0=0 if count>=1800 else 1 if count<122 or count>=780 else 2 if count<300 else 3
    if i0:
     for q in hit:
      for p in q.link_faces:p.material_index=i0
  bm.normal_update()
  for e in bm.edges:
   if not e.is_manifold or e.calc_face_angle()>rad(23.7):e.smooth=False
  print('FLOAT',k,name,len(bm.faces),'open',sum(not e.is_manifold for e in bm.edges),flush=True)
  bm.to_mesh(o.data);bm.free()
  attr(o,'cut','FLOAT_VECTOR','POINT',np.array([v.co for v in o.data.vertices]))
 # Amber iris with a deep flint meniscus. Match the eight different optical axes.
 name='Marksman • collimator'
 if db.meshes.get(name):
  obj(name,db.meshes[name],co,root)
  return root
 glass=optical('field lens','#162c42',.51)
 gasket=surface('School • crevice','161523',.45,.28,repeat=.092,bump=.00002,locked=True)
 halo=surface('School • status arc','8d451a',.34,.56,glow='#ffcd6e',power=2.4,locked=True)
 g=Batch(name,co,root)
 for i in range(8):
  up=i>=4
  phi=i*pi*.5+up*pi*.25
  h=V((.7988*cos(phi),.7988*sin(phi),.6015*(1 if up else -1))).normalized()
  with g.xf((0.,0.,0.),h.to_track_quat('Z','Y'),.234/109.596611):
   g.hoop((0.,0.,41.88),4.18,.244,metal0:=optical('chrome','#a4998d'),68,8)
   g.hoop((0.,0.,42.062),3.732,.301,gasket,68,9)
   g.oval((0.,0.,41.851),(3.832,3.832,1.086),glass,62,17)
   for j in range(3):
    g.hoop((0.,0.,42.346),3.435,.079,halo,31,6,j*tau/3,1.572)
   g.hoop((0.,0.,42.454),3.072,.083,metal0,51,6)
   g.oval((0.,0.,42.961),(.651,.651,.207),smoked,32,11)
 lens=g.finish()
 attr(lens,'cut','FLOAT_VECTOR','POINT',g.v)
 return root
def figure(j,lod):
 if j==33:
  from atelier.protocol import figure as protocol
  return protocol(lod)
 if j in (31,32):
  from atelier.pilot import figure as droid
  return droid(j,lod)
 a=Mechanism(j)
 if j==34:
  q=target(a.co)
  q.parent=a.root
  q.location.z=.234*50.7746315/109.596611
  a.e=V((0.,-.039,q.location.z))
  # Ground frame for comparison. In flight, show the sensing ports from above.
  for f in range(1,97):
   u=step(f,7.,63.)
   key(q,'location',f,(0.,0.,a.e.z+u*(.033+.009*sin(.105*f))))
   key(q,'rotation_euler',f,(.515*u*sin(.035*f),-.224*u*cos(.092*f),f*.0138))
 return a

