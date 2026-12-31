"""Recheck the rear shells of the two recess-fitted chairs, in the final stages.
Head-on rays sampled on a 2 mm grid in their local frame. Distances concern
the upholstery, not characters. The chair mouldings do not move during a shot.
The test never edits the .blend. Pass --publish to print a ledger in delivery.
"""
import sys, json, hashlib, os
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
import numpy as np
import bpy

ROOT=Path(__file__).resolve().parents[2]
def cove(scene,seat):
 key='Seat %02d    /    '%seat
 shell=scene.objects[key+'cast pedestal']
 pad,=[o for o in scene.objects if o.name.startswith(key) and 'hide,' in o.name and not o.hide_render]
 frame=shell.matrix_world.inverted() @ pad.matrix_world
 assert max(abs(frame[i][j]-int(i==j)) for i in range(4) for j in range(4))<1e-5
 dg=bpy.context.evaluated_depsgraph_get()
 a=BVHTree.FromObject(shell,dg)
 b=BVHTree.FromObject(pad,dg)
 d=Vector((0,1,0))
 gaps=[]
 for ix in range(-275,276,2):
  for iz in range(520,1126 if seat==11 else 1168,2):
   point=Vector((ix/1000,-.55,iz/1000))
   y=a.ray_cast(point,d)[0]
   k=b.ray_cast(point,d)[0]
   if not (y and k):continue
   point.y=1.2
   outside=a.ray_cast(point,-d)[0]
   rear=b.ray_cast(point,-d)[0]
   if outside and rear:gaps.append((y.y-k.y,outside.y-rear.y,outside.y-y.y))
 mm=np.array(gaps)*1000
 assert len(gaps)>80000 and np.all(mm>3), (seat,len(gaps),mm.min(axis=0))
 near=mm.min(axis=0).round(4).tolist()
 return dict(seat=seat,points=len(gaps),front_mm=near[0],rear_mm=near[1],shell_mm=near[2])

def survey():
 doc=dict(method='Closest front and rear clearances between the leather and the chair shell in mm at rest in the final shots. Grid spacing 2 mm in the local XZ plane. Report the minimum over all rays with four hits. This does not test moving costumes or occupants.',scenes=[])
 for title in ('S15','S16','S17','S18'):
  src=ROOT/'delivery/Blender'/(title+'.blend')
  bpy.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
  scene=bpy.context.scene
  assert 'hollow' in scene['Variant'].split('+')
  scene.frame_set(1)
  seats=[cove(scene,i) for i in (7,11)]
  with src.open('rb') as f:sha=hashlib.file_digest(f,'sha256').hexdigest()
  doc['scenes'].append(dict(shot=title,sha256=sha,checked=seats))
  print(title,seats,flush=True)
 if '--publish' in sys.argv:
  dst=ROOT/'delivery/Documentation/Ledger/Chairs.json'
  temp=dst.with_suffix('.part')
  temp.write_text(json.dumps(doc,indent=1)+'\n')
  temp.replace(dst)
if __name__=='__main__':survey()

