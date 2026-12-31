"""Check both sleeves against the new waist wrap on every frame of S17.
The control is the very same sleeve evaluated without its final contact modifier.
Runs inside Blender. All extra objects exist only in this in-memory scene.
"""
import argparse, csv, json, sys, hashlib
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from atelier.tuck import local, db, b, ROOT, sc, np
from mathutils.bvhtree import BVHTree

opt=argparse.ArgumentParser(description=__doc__)
opt.add_argument('scene',nargs='?',default='delivery/Blender/S17.blend')
opt.add_argument('--stride',type=int,default=1)
opt.add_argument('--publish',action='store_true')
a=opt.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
src=ROOT/a.scene
b.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
s=sc()
assert 'cincture' in s['Variant'].split('+') and s.frame_end==168
waist=[o for o in s.objects if o.name.startswith('Thenn • Bindings • ')]
cuffs=[o for o in s.objects if o.name.startswith('Thenn • Robes • bishop sleeve')]
assert len(waist)>=2 and len(cuffs)==2
for o in s.objects:
 if o.type in ('MESH','CURVE','CURVES','LIGHT','VOLUME','POINTCLOUD') and o not in waist+cuffs:o.hide_viewport=True
pairs={}
for o in cuffs:
 old=o.copy()
 assert old.modifiers[-1].name=='Sleeve against hip'
 old.modifiers.remove(old.modifiers[-1])
 s.collection.objects.link(old)
 pairs[o.name[-1]]=(old,o)
assert set(pairs)==set('LR')
rows=[]
for f in range(1,s.frame_end+1,a.stride):
 s.frame_set(f)
 dg=b.context.evaluated_depsgraph_get()
 mats=[np.asarray(o.matrix_world) for o in waist+cuffs+list(t[0] for t in pairs.values())]
 assert np.max(np.abs(np.subtract(mats,mats[0])))<1e-5
 bands=[BVHTree.FromObject(o,dg) for o in waist]
 for side,(ctrl,hero) in sorted(pairs.items()):
  counts=[]
  for sleeve in (ctrl,hero):
   tree=BVHTree.FromObject(sleeve,dg)
   counts.append(sum(len(tree.overlap(k)) for k in bands))
  x,y=[local(o.evaluated_get(dg)) for o in (ctrl,hero)]
  delta=(y-x)*1000.
  assert np.isfinite(y).all() and len(x)>1000
  assert np.max(np.abs(delta[:,1:]))<.012
  direction=1 if side=='L' else -1
  assert np.min(direction*delta[:,0])>-.005
  rows.append([f,side,*counts,len(x),int((np.abs(delta[:,0])>.5).sum()),round(float(np.max(np.abs(delta[:,0]))),4)])
 if f%24==1:print('SLEEVE',rows[-2:],flush=True)
report={}
for side in 'LR':
 filtered=[r for r in rows if r[1]==side]
 report[side]=dict(frames=len(filtered),control_intersecting_frames=sum(r[2]>0 for r in filtered),dressed_intersecting_frames=sum(r[3]>0 for r in filtered),maximum_compression_mm=max(r[-1] for r in filtered))
print(report,flush=True)
assert all(r[3]==0 for r in rows),[r for r in rows if r[3]][:8]
if a.publish:
 assert src.resolve()==ROOT/'delivery/Blender/S17.blend' and len(rows)==336
 out=ROOT/'delivery/Documentation/Ledger'
 with (out/'Sleeves.csv').open('w',encoding='utf-8-sig',newline='') as h:
  wr=csv.writer(h);wr.writerow(['frame','side','control_triangle_pairs','fitted_triangle_pairs','vertices','adjusted_over_0.5mm','peak_adjustment_mm'])
  wr.writerows(rows)
 report.update(sha256=hashlib.sha256(src.read_bytes()).hexdigest(),object='Thenn / Plo Koon',scope='Two outer sleeves against two layers of the new sash. Local space, evaluated at frame centres. Base garment inside rolled edges excluded.')
 (out/'Sleeves.json').write_text(json.dumps(report,indent=1)+'\n')

