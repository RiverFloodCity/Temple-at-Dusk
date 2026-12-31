import sys,bpy as b,os
from pathlib import Path
from mathutils import Vector as V
def bounds(o):
 p=[o.matrix_world@V(c) for c in o.bound_box]
 return [' '.join('%.4f'%fun(t) for t in zip(*p)) for fun in [min,max]]
for k in sys.argv[sys.argv.index('--')+1:]:
 b.ops.wm.open_mainfile(filepath=str(Path('../delivery/Blender',k+'.blend').resolve()),load_ui=False,use_scripts=False)
 s=b.context.scene
 if k=='S03':
  for c in b.data.collections:
   if 'A •' in c.name:
    print(c.name,[(o.name,bounds(o)) for o in c.objects if bounds(o)[1].split()[2]>'1.49' or 'head' in o.name.lower()][:12])
  print([m.name for m in b.data.materials if any(n in m.name for n in ['gold','inlay','patina','processional','highlight'])])
  print([(o.name,list(o.location),list(o.scale)) for o in s.objects if o.instance_collection and 'A •' in o.instance_collection.name])
 if k=='S02':
  print([(o.name,o.data.energy,*o.data.color) for o in s.objects if o.type=='LIGHT'][:8],list(m.name for m in b.data.materials[:48]))
 if k in ['S07','S05','S08']:
  print([m.name for m in b.data.materials if any(n in m.name.lower() for n in ['gold','brass','copp','gilt','ebony','lamp','light','bronze','stone','light','walnut'])][:35])
  print([(o.name,bounds(o))for o in s.objects if any(n in o.name.lower() for n in ['armill','meridian','spindle','orrery'])][:20])
sys.stdout.flush();os._exit(0)
