"""Profile an imported source with no changes to the source file.
Profiles are visual measuring guides, not final render geometry."""
import sys,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from atelier.inventory import *
from mathutils.bvhtree import BVHTree
def run(k):
 b.ops.wm.read_factory_settings(use_empty=True)
 no,j,h,item=ITEMS[k-1]
 load_source(locate(no,item['path']))
 for i,o in enumerate(sc().objects):
  if o.type!='MESH':continue
  v=verts(o)
  m=o.data
  tris=np.zeros((len(m.loop_triangles),3),'i')
  m.loop_triangles.foreach_get('vertices',tris.ravel())
  print(o.name,len(v),m.name,i,flush=True)
  labels=np.zeros(len(m.loop_triangles),'i')
  m.loop_triangles.foreach_get('material_index',labels)
  np.savez_compressed(ROOT/('work/atelier/source/%03d_'%k+str(i)+'.npz'),v=v,tri=tris,slot=labels,materials=[s.material.name if s.material else '' for s in o.material_slots])
for n in sys.argv[sys.argv.index('--')+1:]:run(int(n))
sys.stdout.flush();os._exit(0)
