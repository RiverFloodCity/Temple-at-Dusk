"""Check facial expression targets on skulls with a common face topology.

Run in Blender with -- followed by shot names or by --publish for the complete film.
All measurements are in mesh coordinates before the armature. Only the upper 25 mm
of the rest skull is monitored. Separate eyes, articulated ears, lashes, custom
alien masks, hair, and heads without facial keys are outside of this test.
This does not measure framing. For that use sightlines.py.
"""
from pathlib import Path
import argparse,csv,hashlib,sys,json
import numpy as np
import bpy
ROOT=Path(__file__).resolve().parents[2]
LEDGER=ROOT/'delivery/Documentation/Ledger'
OUT=ROOT/'work/audit/silhouette'
def xyz(block):
 data=np.empty(len(block.data)*3,'f')
 block.data.foreach_get('co',data)
 return data.reshape(-1,3).astype(float)
def action(keys):
 if keys.animation_data is None:return {}
 seq=keys.animation_data
 assert not seq.drivers and not seq.nla_tracks
 if not seq.action:return {}
 result={}
 for layer in seq.action.layers:
  for strip in layer.strips:
   if not hasattr(strip,'channelbags'):continue
   for bag in strip.channelbags:
    if bag.slot_handle!=seq.action_slot_handle:continue
    for q in bag.fcurves:
     assert q.data_path not in result
     if not q.mute:result[q.data_path]=q
 return result
def inspect(key,obj,start,stop,sha):
 data=obj.data.shape_keys
 blocks=data.key_blocks
 rest=blocks[0]
 neutral=xyz(rest)
 subset=neutral[:,2]>=neutral[:,2].max()-.025
 assert subset.sum()>2
 curves=action(data)
 shutter=np.arange(start-.5,stop+.5001,.25)
 lids=np.zeros(len(shutter))
 test={'blink','squint','smile','brow','lip','part'}
 changes=[];weights=[];basis=[];essential=[]
 for block in list(blocks)[1:]:
  if block.name not in test:continue
  path=block.path_from_id('value')
  assert block.relative_key==rest
  q=curves.get(path)
  series=np.array([float(q.evaluate(f)) for f in shutter]) if q else np.full(len(shutter),block.value)
  if block.mute:series.fill(0)
  if block.name=='blink':lids=series
  delta=xyz(block)-neutral
  essential.append(block.name)
  basis.append(float(np.max(np.linalg.norm(delta,axis=1))))
  changes.append(delta[subset]);weights.append(series)
 assert 'blink' in essential and np.isfinite(changes).all()
 changes=np.asarray(changes)*1000.
 total=np.asarray(weights).T@changes.reshape(len(essential),-1)
 excursion=np.max(np.linalg.norm(total.reshape(len(shutter),-1,3),axis=2),axis=1)
 drift=np.linalg.norm(changes,axis=2)
 maximum=float(drift.max());peak=float(excursion.max())
 assert np.isfinite(peak)
 count=int(np.count_nonzero((lids[1:]>=.5)&(lids[:-1]<.5)))+int(lids[0]>=.5)
 field=next((m.object.name for m in obj.modifiers if m.type=='ARMATURE' and m.object),obj.name)
 return [key,field,obj.name,len(neutral),start,stop,int(subset.sum()),len(essential),len(curves),len(shutter),count,round(1000.*basis[essential.index('blink')],5),round(maximum,6),round(peak,6),sha]
def run():
 arg=argparse.ArgumentParser(description=__doc__)
 arg.add_argument('shots',nargs='*')
 arg.add_argument('--publish',action='store_true')
 arg.add_argument('--stages',type=Path,default=ROOT/'delivery/Blender')
 a=arg.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
 allshots=[x['id'] for x in csv.DictReader((ROOT/'studio/shots.csv').open())]
 selected=a.shots or allshots
 r=[]
 if a.publish:
  assert selected==allshots and a.stages.resolve()==ROOT/'delivery/Blender'
  with (LEDGER/'Files.csv').open(encoding='utf-8-sig') as fp:
   ids={f[0]:f[8] for f in list(csv.reader(fp))[1:]}
 for key in selected:
  assert key in allshots
  p=a.stages/(key+'.blend')
  with p.open('rb') as stream:sha=hashlib.file_digest(stream,'sha256').hexdigest()
  if a.publish:assert ids['delivery/Blender/'+key+'.blend']==sha
  bpy.ops.wm.open_mainfile(filepath=str(p.resolve()),load_ui=False,use_scripts=False)
  scene=bpy.context.scene
  rows=[]
  for o in sorted(bpy.data.objects,key=lambda x:x.name):
   if o.type!='MESH' or ' • Head / ' not in o.name:continue
   keys=o.data.shape_keys
   if not keys or not keys.key_blocks.get('blink'):continue
   rows.append(inspect(key,o,scene.frame_start,scene.frame_end,sha))
  print('PROFILE',key,len(rows),'rigs','blinks',sum(x[10] for x in rows),'peak in mm',max((x[13] for x in rows),default=0),flush=True)
  r.extend(rows)
 OUT.mkdir(parents=True,exist_ok=True)
 out=LEDGER/'Blinks.csv' if a.publish else OUT/('probe_'+selected[0]+'.csv')
 if a.publish:
  assert len(r)>=75 and sum(1 for x in r if x[1].startswith('Salme'))==5
  assert max(max(x[12],x[13]) for x in r)<.01
  assert sum(x[10] for x in r)>0
 with out.with_suffix('.tmp').open('w',encoding='utf-8-sig',newline='') as fp:
  t=csv.writer(fp)
  t.writerow('shot rig head vertices first last crown_vertices controls action_curves quarter_frames blink_entries blink_peak_anywhere_mm crown_single_control_mm crown_combined_mm blend_sha256'.split())
  t.writerows(r)
 out.with_suffix('.tmp').replace(out)
 print('PROFILES',len(r),'events',sum(x[10] for x in r),out)
if __name__=='__main__':run()
