"""Fit the two eyeballs relative to their actual deformed, neutral centres.
S20 uses a corrective eye shape and an isolated reflected opening."""
from lib.craft import *
def coords(o):
 pts=np.empty((len(o.data.vertices),3),'f')
 o.data.vertices.foreach_get('co',pts.ravel())
 return pts
def neutral(o,yaw=.55,lift=.51):
 # Fit the scleral surface outside the pigmented limbus. The clear cap
 # occupies a different part of the UV map, so it cannot bias the fit.
 m=o.data;pos=coords(o).astype(float)
 uv=np.array([a.uv[:] for a in m.uv_layers.active.data])
 index=np.array([x.vertex_index for x in m.loops])
 actual={}
 for side,(cx,cy) in ((1,(.292,.291)),(-1,(.708,.703))):
  u,v=(uv-(cx,cy)).T
  r=np.hypot(u,v)
  sclera=pos[np.unique(index[(r>.119)&(r<.21)])]
  mean=sclera.mean(0)
  z=sclera-mean
  x0=np.linalg.lstsq(np.column_stack((2.*z,np.ones(len(z)))),(z*z).sum(-1),rcond=None)[0]
  pivot=mean+x0[:3]
  assert np.std(np.linalg.norm(sclera-pivot,axis=1))<.00045
  iris=r<.112
  D=np.column_stack((np.ones(len(u)),u,v,r*r))
  a=np.linalg.lstsq(D[iris],pos[index[iris]],rcond=None)[0][0]
  val=V(a-pivot).normalized()
  assert val.y<-.858 and pivot[0]*side>.012
  pan=math.degrees(atan2(val.x,-val.y))
  tilt=math.degrees(asin(val.z))
  turn=-pan*yaw
  tip=-tilt*lift
  # Tilt in the radial plane first and yaw around the pole of the globe.
  rz=lambda ang:Q((0,0,1),rad(ang))
  rot=rz(pan+turn)@Q((1,0,0),rad(-tip))@rz(-pan)
  mask=pos[:,0]*side>0
  pos[mask]=(pos[mask]-pivot)@np.asarray(rot.to_matrix()).T+pivot
  actual[side]=[round(v,3) for v in (pan,tilt,turn,tip,pan+turn,tilt+tip)]
 return pos,actual


def near_field(group):
 """Correct two fitted optical axes during the close look. The incoming and
 departing attitudes, the blinks and the two eye darts stay on the base rig."""
 from lib.masonry import panel
 eye=db.objects['Eran • eyes / high-poly']
 assert not eye.data.shape_keys and eye.data.users==1
 coords_new,angles=neutral(eye)
 eye.shape_key_add(name='Basis',from_mix=False)
 target=eye.shape_key_add(name='Near gaze',from_mix=False)
 target.data.foreach_set('co',np.ascontiguousarray(coords_new,'f').ravel())
 eye.data.update()
 print('OPTICAL fit',angles,flush=True)
 # Cold light from the opening, isolated to the outer cornea.
 # The first bounce is already present in the adjoining scenes.
 old=db.objects['Trace over the rail']
 add=panel(group,'Return from the marble',(-.073,-.061,1.627),(.308,-.089,1.727),.041,.043,.157,'#d1e6ff',102)
 add.light_linking.receiver_collection=old.light_linking.receiver_collection
 add.visible_diffuse=False
 add.visible_volume_scatter=False
 add.data.diffuse_factor=0.
 add.data.volume_factor=0.
 # Ease the reflected patch in as the lens clears the sleeves. Neither
 # the position nor the angular size of the reflecting surface changes.
 previous=old.data.energy;incoming=add.data.energy
 for f,h in ((1,0.),(59,0.),(75,.673),(83,1.),(148,1.),(156,.534),(164,0.),(168,0.)):
  key(target,'value',f,h)
  key(old.data,'energy',f,previous*(1.-h))
  key(add.data,'energy',f,incoming*h)

