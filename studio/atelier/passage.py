"""Join the two full-size location builds at the west threshold.
A continuous inspection move tests the depth and height of both interiors.
The linked collections contain the dressing and the practicals, no crowd rigs."""
import os,sys,time,argparse,resource
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from lib.masonry import *
from film import setup
ARCHIVE=ROOT/'delivery/Blender/S07.blend'
SCOUT=ARCHIVE.with_name('WestPassage.blend')
CENTRE=90.37
AXIS=88.325
def connect():
 with db.libraries.load(str(ARCHIVE),link=True,relative=False) as (src,dst):
  dst.collections=[n for n in src.collections if n.startswith(('01   /','05   /','Last light','Late shafts'))]
 assert len(dst.collections)>=2
 co=collection('22   /   The turning • a level walk to the archive')
 for source in dst.collections:
  sub=source
  if source.name.startswith('01   /'):
   # S07 has a return wall 8.5 m behind its entrance camera. Keep the
   # other two ends closed. Only the temporary return is removed, in a
   # local copy of one mesh, leaving S07 and its film cut intact.
   import bmesh
   sub=collection('Archive • level approach',False)
   for child in source.children:sub.children.link(child)
   count=0
   for o in source.objects:
    if o.name.startswith('Boundary • public way'):
     copy=o.copy();copy.data=o.data.copy()
     copy.name='Archive • flanking doors';copy.data.name='Archive • side doors only'
     bm=bmesh.new();bm.from_mesh(copy.data)
     bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.y< -35.],context='VERTS')
     bm.to_mesh(copy.data);bm.free()
     sub.objects.link(copy);count+=1
    elif not o.name.startswith('Reader entrance • borrowed sky'):sub.objects.link(o)
   assert count==1,count
  o=instance(sub,source.name,(CENTRE,AXIS,0.),co,r=-pi/2)
  o['District X']=-CENTRE;o['District Y']=568.-AXIS
 # The last half-metre is where the stone changes. Inset a brass threshold
 # above the shared plinth, and sleeve the opening between the two lintels.
 gold=mat('Threshold • rolled brass','#ad7a49',.316,.68)
 black=mat('Threshold • iron jamb','#30292f',.42,.492)
 blue=mat('Threshold • fired tile','#475062',.426,.213)
 vitreous=emit('Threshold • candle','#83d6fe',2.877)
 warm=emit('Threshold • copper','#ffb657',2.135)
 g=Batch('Sleeve • west throat',co,bv=.0071)
 h=Batch('Shoe • inset',co,bv=.0006)
 with g.xf((51.02,AXIS,0.)),h.xf((51.02,AXIS,0.)):
  h.block((.0,0.,-.022),(.468,8.111,.055),black)
  for x,w,m in ((-.211,.023,gold),(-.166,.037,blue),(-.125,.012,gold),(-.051,.011,gold),(.19,.046,gold)):
   h.block((x,0,.00586),(w,7.91,.0016),m)
  for k in range(-4,5):
   with h.xf((.062,k*.217,.0064),pi*.25):
    h.block((0.,0.,0.),(.106,.106,.001),gold)
    h.block((0.,0.,.001),(.076,.076,.0015),blue if k else black)
  g.block((-1.396,0,6.627),(2.989,9.938,.843),black)
  g.block((-1.39,0,7.693),(3.019,10.997,1.519),blue)
  for i in (-1.,1.):
   with g.xf(s=(1.,i,1.)):
    g.block((-1.164,3.251,3.181),(2.648,3.45,6.471),black)
    g.block((-1.188,1.577,3.126),(2.577,.252,6.259),blue)
    for k in range(5):
     x=-2.393+k*.489
     g.block((x,1.448,3.08),(.371,.136,6.183),black)
     g.block((x+.151,1.367,3.17),(.021,.043,5.94),gold)
     g.block((x-.119,1.376,3.06),(.037,.031,4.58),warm if k==0 else vitreous)
     if i>0:g.block((x,0.,6.149),(.206,3.052,.14),gold if k in (0,4) else blue)
    for z,d in ((.29,.119),(.391,.051),(5.787,.076),(5.924,.149)):
     g.block((-1.18,1.32,z),(2.573,.173,d),gold if d<.11 else black)
 for x,c in ((48.712,'#f4b168'),(50.417,'#6fb4ff')):
  panel(co,'Link • borrowed light',(x,AXIS,5.927),(x,AXIS,.12),.617,1.996,86,c,137)
 g.finish();h.finish()
 from atelier.entablature import vestibule
 vestibule(co)
 return dst.collections[0].library
def scout():
 # A slow, one-way camera rail. Speeds are for unrendered architectural inspection.
 b.ops.wm.read_factory_settings(use_empty=True)
 b.context.preferences.filepaths.save_version=0
 from atelier.concourse import link_hall,FLOOR
 s=sc();s.name='TOWER LIGHT   /   West passage';setup(s)
 s.frame_end=1800;s.render.use_motion_blur=False;s.cycles.samples=48
 s.render.resolution_x=2560;s.render.resolution_y=1440
 hall=link_hall();west=connect()
 s.render.filepath='//../../Frames/West_'
 s['Coverage']='S05 and S07. Select the moving camera for a full architectural walkthrough.'
 co=collection('00   /   Continuous survey')
 c=cam('Walk • from the steps into the archive',(0,-33.,-2.4),(0.,3.,9.48),22.4,co)
 route=[
 (1,(1.41,-32.41,-2.646),(-1.2,-2.1,6.083),23.),
 (78,(1.28,-23.51,-1.765),(-.5,-3.2,6.33),21.5),
 (175,(.14,-11.63,1.196),(-.15,8.672,5.862),21.),
 (242,(0,-3.663,2.066),(0,18.,5.33),21.2),
 (314,(0,5.74,2.33),(0.,31.,6.598),22.6),
 (525,(-1.172,32.63,2.925),(1.683,70.,8.785),25.),
 (793,(-.041,66.316,2.551),(-.68,104.66,5.114),27.1),
 (862,(-.187,76.11,2.334),(5.97,98.3,3.479),25.77),
 (909,(.131,82.26,2.11),(12.394,94.472,3.414),24.4),
 (965,(4.526,87.331,1.912),(21.289,88.38,2.72),23.13),
 (1014,(10.468,88.32,1.824),(34.037,88.127,3.111),22.78),
 (1138,(25.748,88.325,1.746),(48.,88.33,2.841),21.4),
 (1291,(44.672,88.325,1.663),(56.81,88.325,2.244),27.13),
 (1374,(53.71,88.325,1.65),(73.241,87.759,4.15),25.76),
 (1503,(67.433,88.363,1.793),(79.257,88.246,4.21),24.74),
 (1611,(78.638,87.18,1.691),(90.38,87.421,4.026),24.5),
 (1689,(84.817,84.552,1.688),(91.33,88.342,3.24),22.72),
 (1800,(92.876,82.525,1.712),(89.747,88.063,3.246),22.9)]
 travel(c,[((f-1)/1799,p,t,None,l) for f,p,t,l in route])
 for f,n in [(1,'01 • North stair'),(263,'02 • Bronze doors'),(428,'03 • Nave'),(1003,'04 • Crossing'),(1148,'05 • West gate'),(1342,'06 • Threshold'),(1508,'07 • Blue stacks'),(1677,'08 • Octagon')]:
  s.timeline_markers.new(n,frame=f)
 s.frame_set(1014);s.camera=c
 hall.filepath=b.path.relpath(str(FLOOR),start=str(SCOUT.parent))
 west.filepath=b.path.relpath(str(ARCHIVE),start=str(SCOUT.parent))
 for screen in db.screens:
  for area in screen.areas:
   if area.type=='VIEW_3D':
    v=area.spaces.active;v.clip_end=22000;v.clip_start=.052;v.overlay.show_overlays=False
    v.shading.color_type='MATERIAL';v.region_3d.view_perspective='CAMERA';v.region_3d.view_camera_zoom=4
 b.ops.wm.save_as_mainfile(filepath=str(SCOUT),compress=True,relative_remap=False)
if __name__=='__main__':scout()
