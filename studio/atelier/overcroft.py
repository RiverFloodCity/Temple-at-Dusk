"""Renew the local lower cuts of the current exterior in a linked tour.
The replacement sections come from the same S02 as the film. Never touch
the rail, opening times, local tesserae, landing gear or gallery lights.
"""
import sys,os,argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from atelier.procession import *
from mathutils.bvhtree import BVHTree
stage=TARGET.parent
def update():
 co=db.collections['High piers • roof of transport hall']
 prefix='Splice • '
 existing=[o for o in co.objects if o.type=='MESH' and o.name.startswith(prefix)]
 names=[o.name[len(prefix):] for o in existing]
 assert len(names)==len(set(names))==4,names
 with db.libraries.load(str(STONE),link=True,relative=True) as (src,dst):
  for n in names:assert n in src.objects,n
  dst.objects=names
 def describe(mesh):
  x=np.zeros((len(mesh.vertices),3),'f')
  mesh.vertices.foreach_get('co',x.ravel())
  # Datum in the exterior stage. Check the 54 m clear nave plus both
  # upper aisles, from y=0 to y=120, with the portal facing +Y.
  polys=[p.vertices[:] for p in mesh.polygons]
  frame=BVHTree.FromPolygons(x.tolist(),polys)
  def headroom(xs):
   heights=[500.]
   for u in xs:
    for v in range(438,568,3):
     loc,_,_,_=frame.ray_cast((u,v,102.75),(0,0,1),340.)
     if loc is not None:heights.append(loc.z-102.75)
   return round(float(min(heights)),4)
  return len(polys),headroom(range(-12,13,3)),headroom(list(range(-28,-12))+list(range(13,29)))
 for old,linked in zip(existing,dst.objects):
  assert np.max(abs(np.array(old.matrix_world)-np.array(linked.matrix_world)))<1.e-6
  src=linked.data.copy()
  left=describe(old.data)
  bm=bmesh.new()
  bm.from_mesh(src)
  selectisland(bm,withdraw)
  bm.to_mesh(src);bm.free()
  src.update()
  before=old.data
  original=before.name
  assert before.users==1
  before.name=original+' (old)'
  src.name=original;old.data=src
  after=describe(src)
  print('EAVES',old.name,left,'to',after,flush=True)
  assert after[1]>30.46 and after[2]>25.15,(old.name,after)
 for lib in db.libraries:
  if Path(b.path.abspath(lib.filepath)).resolve()==STONE.resolve():lib.filepath='//S02.blend'
def west_return(ratio=1.):
 # S05 turns the last sun down the side galleries by means of a second
 # light. The exterior model has a solid core behind the light wells.
 # Preserve its exterior shadows while admitting exactly the stage's
 # reflected beam to the original set. The piers and internal baffles
 # still cast shadows. No surface or light in S05.blend is modified.
 s=sc()
 def collection_for(n):
  return next(c for c in s.collection.children if c.name.startswith(n+'   /'))
 house=[collection_for(n) for n in ('18','19')]
 lights=collection_for('21')
 sunlight=next(o for o in lights.objects if o.name=='West reflectors')
 assert sunlight.type=='LIGHT' and sunlight.data.type=='SUN'
 local=lights.copy()
 local.name='21   /   Reflected sunlight with exterior'
 local.objects.unlink(sunlight)
 s.collection.children.link(local);s.collection.children.unlink(lights)
 house.append(local)
 lantern=collection('21A  /   West reflectors')
 interior=collection('West return • hall and clerestory',False)
 exterior=collection('West return • exterior only',False)
 for c in house:
  interior.children.link(c)
  exterior.children.link(c)
 for e in exterior.collection_children:e.light_linking.link_state='EXCLUDE'
 outside=sunlight.copy()
 outside.name='West reflectors • facade'
 outside.light_linking.receiver_collection=exterior
 lantern.objects.link(outside)
 sun=sunlight.copy()
 sun.data=sunlight.data.copy();sun.data.energy*=ratio
 sun.name='West reflectors • admit return at west openings'
 sun.light_linking.receiver_collection=interior
 sun.light_linking.blocker_collection=interior
 lantern.objects.link(sun)
 s['West reflected sunlight']=ratio
 print('WELL',round(sun.data.energy,4),sun.name,len(interior.all_objects),flush=True)
def clerestory(strength,preserve=False):
 from sets.atrium import START,SPAN,N
 s=sc()
 co=next(c for c in s.collection.children if c.name.startswith('21   /'))
 mist=[o for o in co.objects if o.name.startswith('Fine air')]
 print('MIST',[(o.name,o.hide_render,o.visible_camera,o.data.materials[0].name) for o in mist],flush=True)
 slot=collection('21B  /   Cool returns from the eastern clerestory')
 # The continuous solid hillside prevents the sky from reaching the light
 # wells in the linked survey. These are the diffuse returns of the slats.
 for k in range(0,N,2):
  y=START+(k+.5)*SPAN
  energy=(.72,1.12,.826,1.163,.92)[k//2]*strength
  high=panel(slot,'East slot • high sky',(-8.66,y,24.89),(8.715,y+7.257,11.178),6.176,3.164,4533*energy,'#95b8ff',103,0.)
  high.visible_glossy=False
  sky=panel(slot,'East slot • on the cornice',(-21.468,y,15.83),(-4.778,y+2.565,6.077),9.844,5.166,2939*energy,'#8fb8f7',121,0.)
  sky.visible_glossy=False
 if preserve:
  assert len(mist)==1
  house=db.collections['West return • hall and clerestory']
  for lamp in slot.objects:
   lamp.light_linking.receiver_collection=house
   lamp.light_linking.blocker_collection=house
   if 'cornice' in lamp.name:lamp.data.energy*=.376
  s['Keep film aerosol']=mist[0].name
 elif mist:
  assert len(mist)==1
  o=mist[0];co.objects.unlink(o)
  fog=o.copy();fog.data=o.data.copy();co.objects.link(fog)
  fog.name='Fine air / eastern shaft'
  air=atmosphere('Aerosol • upper lamp return','#b9d6ff',.00253,.302,emission=('#6d99f7',.000146*strength))
  fog.data.materials.clear();fog.data.materials.append(air)
 s['Diffuse sky returns']=strength
def run():
 p=argparse.ArgumentParser()
 p.add_argument('source')
 p.add_argument('dest')
 p.add_argument('--reflect',type=float,default=0.)
 p.add_argument('--open-sky',type=float,default=0.)
 p.add_argument('--keep-air',action='store_true',help='Retain the film haze and limit sky reflectors to the hall.')
 a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
 src=(stage/a.source).resolve();out=(stage/a.dest).resolve()
 assert src.parent==out.parent==stage and src.suffix==out.suffix=='.blend'
 if out.exists():raise FileExistsError(out)
 b.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
 b.context.preferences.filepaths.save_version=0
 update()
 if a.reflect>0.:west_return(a.reflect)
 if a.open_sky>0.:
  assert a.reflect>0.
  clerestory(a.open_sky,a.keep_air)
 b.ops.wm.save_as_mainfile(filepath=str(out),compress=True,relative_remap=False)
 print('STAGE',out,flush=True)
if __name__=='__main__':run()

