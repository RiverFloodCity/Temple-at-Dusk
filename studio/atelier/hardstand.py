"""Refit the two service ramps on a saved pre-sill take.
The normal rebuild runs the same geometry through sets.embark.ramp.
Use after --: work/subdirectory S24 NorthPier   (no existing file is replaced).
"""
from pathlib import Path
import bpy as b,sys,hashlib,json
from collections import Counter
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'studio'))
from sets.sole import seat

def signature(item,deck=False):
 xyz=np.empty(len(item.data.vertices)*3,'f');item.data.vertices.foreach_get('co',xyz)
 xyz=xyz.reshape(-1,3)
 if deck:xyz=xyz[xyz[:,2]>.01201]
 return dict(points=len(xyz),minimum=float(xyz[:,2].min()),sha256=hashlib.sha256(xyz[np.lexsort(xyz.T)].tobytes()).hexdigest())
def build(stem,cabinet):
 assert stem in ['S24','NorthPier']
 src=ROOT/('delivery/Blender/'+stem+'.blend')
 out=cabinet/src.name
 assert out.resolve()==out and not out.exists()
 b.ops.wm.open_mainfile(filepath=str(src),use_scripts=False,load_ui=False)
 d=b.data;s=b.context.scene
 assert 'sill' not in s['Variant'].split('+')
 trace={}
 for k in ('110','112','114','130','131'):
  item,=[o for o in d.objects if o.name.startswith('Hearth • '+k+' |')]
  trace[k]=signature(item,k=='110')
 stair,=[o for o in d.objects if o.name.startswith('Hearth • 110 |')]
 assert len(stair.users_collection)==1
 assert stair.data.users==1 and '05_Nu_Shuttle' in stair.users_collection[0].name
 low=signature(stair)
 seat(stair,shoe=True)
 assert trace['110']==signature(stair,True)
 contact=signature(stair)
 extra,=[o for o in d.objects if o.name.startswith('Hearth • 111 |')]
 count=signature(extra)
 assert count['minimum']==contact['minimum']==0
 assert extra.users_collection==stair.users_collection
 report=dict(earlier=low,contact=contact,shoe=count,unchanged=trace,collection=stair.users_collection[0].name)
 print('FOOTPRINT',stem,report,flush=True)
 s['Variant']+='+sill'
 b.context.preferences.filepaths.save_version=0
 b.ops.wm.save_as_mainfile(filepath=str(out),compress=True,relative_remap=False)
 (out.with_suffix('.json')).write_text(json.dumps(report,indent=1,ensure_ascii=False)+'\n')
if __name__=='__main__':
 args=sys.argv[sys.argv.index('--')+1:]
 dest=(ROOT/args[0]).resolve()
 assert (ROOT/'work') in dest.parents
 dest.mkdir(exist_ok=True,parents=True)
 for name in args[1:]:build(name,dest)

