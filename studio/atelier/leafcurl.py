"""Dried leaf litter in raking light.
Subdivide in the plant's own frame. Preserve the original contact in
the moving shot. Only the still of the east cornice adds dry curls,
freckling, settlement and milled edges. Leave all animated blades intact."""
from lib.finish import db,attr,obj,startmat,mat
import numpy as np

def autumn(detail=False):
 name='Amber   /   over the drain' if detail else 'Amber   /   fallen plane leaves'
 if db.materials.get(name):return db.materials[name]
 leaf,g=startmat(name,'#c68227')
 uv=g.node('TexCoord').outputs['UV']
 u,v,_=g.xyz(uv)
 tone=g.node('Attribute',attribute_name='Season').outputs['Fac']
 fleck=g.node('Attribute',attribute_name='Fleck').outputs['Fac']
 age=g.combine(u,v,g.mul(fleck,37.3))
 seed=g.noise(age,6.7,3,.637,.173)
 torn=g.noise(age,42.3,2,.447,.668)
 if detail:
  patina=g.map(fleck,.13,.83,-.284,.102)
  sat=g.add(g.mul(seed,.355),-.207,tone,g.mul(v,.082),patina)
 else:
  sat=g.add(g.mul(seed,.253),-.143,tone,g.mul(v,.081))
 hue=g.ramp(sat,[(0,'#411913'),(.105,'#895023'),(.22,'#ae761b'),(.321,'#cb8e10'),(.461,'#e4b728'),(.616,'#ecc442'),(.738,'#f3d968'),(.903,'#f6db80'),(1,'#ffe5a3')])
 mid=g.val('ABSOLUTE',g.add(u,-.5))
 # Rib and branching veins. Finer reticulation runs into the burnt edge.
 angle=g.add(v,g.mul(mid,-.45),g.mul(seed,.037),g.mul(mid,mid,-.264))
 dist=g.val('ABSOLUTE',g.add(g.val('FRACT',g.madd(angle,7.5,.132)),-.5))
 fourth=g.val('ABSOLUTE',g.add(g.val('FRACT',g.mul(g.add(u,v,g.mul(torn,.038)),19.1)),-.5))
 if detail:
  axis=g.map(mid,.004,.022,1,0)
 else:
  axis=g.map(mid,.002,.016,1,0)
 stem=g.mul(g.map(dist,.006,.034,1,0),g.map(mid,.13,.492,1.,.217))
 thread=g.mul(g.map(fourth,.012,.053,1,0),g.map(torn,.154,.67,.36,.95))
 veins=g.add(axis,g.mul(stem,.614),g.mul(thread,.217))
 border=g.map(g.add(mid,g.mul(seed,.03),g.mul(torn,.022)),.473,.536,0,.758)
 scar=g.add(g.map(torn,.677,.767,0,.729),g.map(seed,.23,.334,.61,0),border)
 if detail:
  freckle=g.map(g.add(torn,g.mul(fleck,-.136)),.512,.652,0,.69)
  base=g.mix(hue,'#5c200a',g.mul(.91,g.add(freckle,scar),cl=True))
  base=g.mix(base,'#c6450b',g.mul(g.map(fleck,.01,.116,.49,0),seed))
 else:
  base=g.mix(hue,'#51260e',g.mul(.776,scar,cl=True))
 base=g.mix(base,'#6a3213',g.mul(.606,veins))
 base=g.mix(base,'#f6d790',g.mul(.521,axis,g.map(v,.17,.89,.78,.135)))
 n=g.bump(torn,.00031,.567)
 n=g.bump(veins,.000397,.618,n)
 ground=g.bsdf(base,g.madd(seed,.237,.34),.0,n,Sheen_Weight=.092,Sheen_Roughness=.647,Sheen_Tint='#ffd681',Specular_IOR_Level=.282)
 thin=g.node('BsdfTranslucent');g.set(thin,0,g.tint(base,(1.37,1.16,.817)))
 if detail:
  g.result(g.blend(g.madd(seed,.172,.111),ground,thin))
 else:
  g.result(g.blend(g.madd(seed,.156,.174),ground,thin))
 return leaf

def shape(o,seed,selected,bed=None):
 # Read basis from the eleven points of the distant model.
 m=o.data
 n=len(m.vertices)//11
 assert len(m.vertices)==n*11 and not m.shape_keys
 p=np.empty(n*33,'f');m.vertices.foreach_get('co',p);p=p.reshape(n,11,3).astype('d')
 H=np.empty(n*11,'f');m.attributes['Season'].data.foreach_get('value',H)
 hue=H.reshape(n,11)[:,0]
 src=[(0,0,0)]
 for t,r in ((.214,.17),(.543,.299),(.807,.226)):
  for k in (-1,0,1):src.append((t,r*k,(.16 if k else .082)*np.sin(np.pi*t)-.126*t*t))
 src.append((1.,-.043,-.283))
 basis=np.linalg.pinv(src)@(p-p[:,:1])
 error=np.max(abs(src@basis-(p-p[:,:1])))
 assert error<8e-6,error
 rng=np.random.default_rng(seed)
 def r():return rng.random((n,1,1))
 a=np.pi*2*r()
 old=p[:,0]
 # Strip width varies with moisture, and the point curls or separates at maturity.
 length=28;cross=9
 y=np.linspace(.0015,.9985,length)[None,:,None]
 x=np.array([-1,-.794,-.431,-.102,0,.102,.431,.794,1])[None,None,:]
 ad=np.abs(x)
 peak=np.sin(np.pi*y)
 w=peak**(.731+r()*.24)*(.235+.088*r())*(.843+.336*y)
 saw=.023*np.sin(81.8*y+a+x*1.17)+.011*np.sin(61.47*y+a*.71-x*.96)
 edge=saw*ad**8-.102*np.exp(-((y-r())/.037)**2)*ad**10*r()
 fold=r()-.5
 q=.041*np.cos(y*9+a)+fold*.283*np.sin(y*3.2)
 Y=y+ad**3*peak*(.012*np.sin(y*7+x*a)+edge*.34)
 X=(x+edge*x)*w+peak*fold*.122-.043*y**4
 Z=.078*peak-.126*y*y-.157*y**6+peak*(ad**.776*(.092+q)+fold*.14*x+ad**4*.036*np.sin(y*23.1+a-x*.97))
 Z+=ad**4*edge*.17+.011*np.sin(y*51.3+ad*.911+x*.167)*peak*ad
 Z+=ad**2*(r()-.237)*y**2*.119+fold*y**4*.252
 if bed is not None:
  # A few leaves are drier and curled almost into tubes.
  q0=np.random.default_rng(seed+1009)
  tube=q0.random((n,1,1))**4
  broken=q0.random((n,1,1))**2
  brittle=q0.random((n,1,1))**3
  shorter=q0.random((n,1,1))
  scar=(.047+.024*shorter)*np.sin(a+.314+34.*y)
  loss=broken*(.52+.4*np.cos(y*19.+a))*np.exp(-((y-.182-.586*shorter+scar)/.076)**2)*(x>.23)
  Z+=tube*(.236*ad**2.1+fold*x*.086)*peak+brittle*y**2.*(.146+.179*fold)
  Z+=.029*broken*ad**2*peak*np.cos(22.*y+a)
  X*=1.-.3*tube*ad**1.8-.55*loss
  basis=basis*(.692+.387*shorter)
 xyz=np.stack([Y,X,Z],axis=-1).reshape(n,-1,3)
 v=xyz@basis+p[:,:1]
 z0=p[:,:,2].min(axis=1)
 z_delta=z0-v[:,:,2].min(axis=1)
 v[:,:,2]+=z_delta[:,None]
 # Reuse one UV chart for every blade.
 cnt=length*cross
 offsets=np.arange(n)[:,None,None]*cnt
 st=np.arange(cnt,dtype='i').reshape(length,cross)
 tile=np.stack([st[:-1,:-1],st[1:,:-1],st[1:,1:],st[:-1,1:]],axis=2).reshape(-1,4)
 rib=np.broadcast_arrays(.5+.5*x,y)
 tex=np.stack(rib,axis=3).reshape(cnt,2)
 # Keep the old mesh available outside the lens cone in motion shots.
 cut=selected(old)
 I=np.flatnonzero(cut)
 if not len(I):return
 if bed:bed.place(v,z0,I,tile,length,cross)
 vs=v[I].reshape(-1,3)
 f=(tile[None,:,:]+offsets[:len(I)]).reshape(-1,4)
 me=db.meshes.new('Needlework   /   windrows')
 me.vertices.add(len(vs));me.vertices.foreach_set('co',np.ascontiguousarray(vs,'f').ravel())
 me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel().astype('i'))
 me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(len(f),dtype='i')*4)
 me.polygons.foreach_set('use_smooth',np.ones(len(f),np.bool_))
 me.update(calc_edges=True)
 uv=me.uv_layers.new(name='Ribs')
 uv.data.foreach_set('uv',np.tile(tex[tile.ravel()].astype('f'),(len(I),1)).ravel())
 me.materials.append(autumn(bed is not None))
 co=o.users_collection[0]
 new=obj('Current   /   '+o.name,me,co,o.parent)
 attr(new,'Season','FLOAT','POINT',np.repeat(hue[I],cnt))
 attr(new,'Fleck','FLOAT','POINT',np.repeat(rng.random(len(I)),cnt))
 assert np.allclose(v[:,:,2].min(axis=1),z0,atol=.000001)
 # Petioles. Most break off. Each ends at or above the surface of the stone.
 stems=[]
 for j in I:
  if rng.random()<.28:continue
  start=v[j,4]
  d=basis[j,0]
  side=basis[j,1]
  length0=np.linalg.norm(d)
  xyz=[start+s*d+side*(.02*np.cos(a[j,0,0]+s*9)-.018) for s in (.043,.0,-.074,-.106,-.144)]
  for k,pt in enumerate(xyz):pt[2]=max(z0[j]+.00063,pt[2]+.00192*np.sin(k*.881))
  ring=[]
  for k,z in enumerate(xyz):
   t=xyz[min(k+1,len(xyz)-1)]-xyz[max(k-1,0)];t/=np.linalg.norm(t)
   normal=np.array([-t[1],t[0],0.])
   normal/=np.linalg.norm(normal)
   radius=min(.00111,length0*(.00645-k*.00061))
   perp=np.cross(t,normal)
   for j0 in range(5):ring.append(z+radius*(np.cos(j0*1.256637)*normal+np.sin(j0*1.256637)*perp))
  stems.append(ring)
 stems=np.asarray(stems)
 L=len(stems);st=stems.reshape(-1,3).astype('f')
 ring=np.arange(25).reshape(5,5);turn=np.roll(ring,-1,axis=1)
 quads=np.stack([ring[:-1],turn[:-1],turn[1:],ring[1:]],axis=-1).reshape(-1,4)
 faces=quads[None,:,:]+np.arange(L)[:,None,None]*25
 me=db.meshes.new('Needlework   /   petioles')
 me.vertices.add(len(st));me.vertices.foreach_set('co',st.ravel())
 me.loops.add(faces.size);me.loops.foreach_set('vertex_index',faces.ravel().astype('i'))
 me.polygons.add(L*20);me.polygons.foreach_set('loop_start',np.arange(L*20,dtype='i')*4)
 me.polygons.foreach_set('use_smooth',np.ones(L*20,np.bool_))
 me.update(calc_edges=True)
 me.materials.append(mat('Cuttings   /   gold straw','#825026',.541))
 obj('Cuttings   /   '+o.name,me,co,o.parent)
 if len(I)==n:o.hide_viewport=True;o.hide_render=True
 else:
  # Keep the polygons for the distant field. Delete a complete local plant only.
  import bmesh
  bm=bmesh.new()
  bm.from_mesh(m);bm.verts.ensure_lookup_table()
  bmesh.ops.delete(bm,geom=[bm.verts[i] for i in (11*I[:,None]+np.arange(11)).ravel()],context='VERTS')
  bm.to_mesh(m);bm.free();m.update()
 print('WINDROW',o.name,len(I),'of',n,'max centre error',round(error*1000,6),'mm',flush=True)
def windrows(s,place):
 if s.get('Gold litter'):return
 if place=='S25':
  # Seen from the side, the whole bounce light would be visible as a
  # rectangle through the mist. Keep its contribution on hard surfaces.
  s.objects['Open arch • returning gold'].visible_volume_scatter=False
 def wanted(pts):
  x,y=pts[:,0],pts[:,1]
  if place=='S25':return (x>21.3)&(x<31.126)&(y>1.821)&(y<9.036)
  return (x>18.)&(x<29.716)&(y>-5.9)&(y<7.1)
 bed=None
 if place=='S13':
  from atelier.amber import Grounding
  bed=Grounding(s.objects['Swept gold • on the lee side'].users_collection[0])
 for j,n in enumerate(['Autumn • lee drifts','Swept gold • on the lee side']):
  shape(s.objects[n],22291+j,wanted,bed)
 if bed is not None:
  from atelier.amber import edgework
  edgework(s)
 s['Gold litter']=True
