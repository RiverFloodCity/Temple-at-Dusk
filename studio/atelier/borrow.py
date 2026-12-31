"""Bring numbered wardrobe assets into a new work file.

Use as a module by calling bring in an active scene. The command line examples
belong in a clean background Blender session in the project root.
  blender -b --factory-startup -P studio/atelier/borrow.py -- 14 15 4
  blender -b --factory-startup -P studio/atelier/borrow.py -- 35 3 --local
"""
from pathlib import Path
import sys, argparse, tempfile, json
import bpy as b
ROOT=Path(__file__).resolve().parents[2]
PLAYERS=ROOT/'delivery/Cast/Players'

def bring(index,at=(0.,0.,0.),yaw=0.,local=False,parent=None,shelf=PLAYERS):
 """Insert one character at a floor position. Use radians about +Z for yaw."""
 d=b.data;scene=b.context.scene
 parent=parent or scene.collection
 src,=Path(shelf).glob(f'{index:02d}_*.blend')
 with d.libraries.load(str(src),link=not local,assets_only=True,relative=False) as (available,chosen):
  names=[s for s in available.collections if s.startswith(f'Cast   /   {index:02d} ')]
  if len(names)!=1:raise LookupError((src,available.collections))
  chosen.collections=names
 co,=chosen.collections
 if not co or not len(co.all_objects):raise ValueError(('No objects',src))
 anchor=d.objects.new(co.name+'  /  mark',None)
 parent.objects.link(anchor)
 anchor.empty_display_type='CIRCLE';anchor.empty_display_size=.33
 anchor['Wardrobe']=index
 anchor['Origin']=src.name
 if local:
  # Keep the local animation channels intact; move only the new parent.
  parent.children.link(co)
  actors=set(co.all_objects)
  for ob in actors:
   if ob.parent is None:ob.parent=anchor
   elif ob.parent not in actors:raise ValueError(('Outside parent',ob.name))
  if co.asset_data:co.asset_clear()
 else:
  anchor.instance_type='COLLECTION';anchor.instance_collection=co
 anchor.location=at
 anchor.rotation_euler[2]=yaw
 return anchor,co

def main():
 arg=argparse.ArgumentParser(description=__doc__)
 arg.add_argument('numbers',nargs='+',type=int,choices=range(1,36))
 arg.add_argument('--local',action='store_true',help='Append a separate editable rig at each mark')
 arg.add_argument('--test',action='store_true',help='Read assets from the staging shelf in work/shelf')
 opt=arg.parse_args(sys.argv[sys.argv.index('--')+1:])
 shelf=ROOT/'work/shelf/Players' if opt.test else PLAYERS
 temp=ROOT/'work/call';temp.mkdir(parents=True,exist_ok=True)
 folder=Path(tempfile.mkdtemp(dir=temp,prefix='append_' if opt.local else 'link_'))
 path=folder/'Rehearsal.blend'
 if not b.app.background or b.data.filepath or b.data.is_dirty:
  raise RuntimeError('Run the CLI from a clean background session. To add to an existing scene, call bring().')
 b.ops.wm.read_factory_settings(use_empty=True)
 scene=b.context.scene
 scene.unit_settings.system='METRIC'
 scene.frame_end=96;scene.render.fps=24
 width=min(7,len(opt.numbers))
 h=[]
 for j,i in enumerate(opt.numbers):
  x=((j%width)-.5*(width-1))*1.62
  anchor,co=bring(i,(x,2.08*(j//width),0.),local=opt.local,shelf=shelf)
  arm=[o for o in co.all_objects if o.type=='ARMATURE']
  h.append(dict(number=i,collection=co.name,objects=len(co.all_objects),armatures=[o.name for o in arm],mark=anchor.name))
 scene.frame_set(1)
 b.ops.wm.save_as_mainfile(filepath=str(path),compress=True,relative_remap=True,check_existing=False)
 b.ops.file.make_paths_relative()
 b.context.preferences.filepaths.save_version=0
 b.ops.wm.save_as_mainfile(filepath=str(path),compress=True,check_existing=False)
 b.ops.wm.open_mainfile(filepath=str(path),use_scripts=False,load_ui=False)
 d=b.data
 if any(not lib.filepath.startswith('//') for lib in d.libraries):raise ValueError('Unexpected absolute paths')
 for item in h:
  o=d.objects[item['mark']]
  co=d.collections[item['collection']] if opt.local else o.instance_collection
  assert item['objects']==len(co.all_objects) and set(item['armatures'])=={o.name for o in co.all_objects if o.type=='ARMATURE'}
  if opt.local:
   assert not co.library
   for v in co.all_objects:
    if v.parent==o:break
   else:raise AssertionError((co.name,'No moveable objects'))
  else:
   assert co.library and co.asset_data
   assert co.preview and co.preview.is_image_custom
   assert co.asset_data.catalog_id and co.asset_data.catalog_id!='00000000-0000-0000-0000-000000000000'
   item['catalog_id']=co.asset_data.catalog_id
 print('CAST',len(h),'items',sum(v['objects'] for v in h),'objects',len(d.libraries),'links',len(d.armatures),'rigs',flush=True)
 print(path,flush=True)
 (folder/'Roles.json').write_text(json.dumps(h,ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':main()
