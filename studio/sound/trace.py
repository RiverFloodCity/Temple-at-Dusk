"""Extract performance and camera positions from the actual baked animation.
Run in a background Blender session. Hides meshes in RAM only and never saves scenes."""
import os,sys,traceback,json,csv
from pathlib import Path
import bpy as b
import numpy as np
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'studio'))
from cast.ensemble import CAST
cars=('First messenger','The last courier','Outbound','Last departure','Approach corridor','Pale underwing','Passing leaf • pivot')
joint_keys=['Base','Head','Sleeve.L','Sleeve.R','Palm.L','Palm.R','Prop','finger2-3.R','finger2-3.L']
def scan(shot):
 label,sep,source=shot.partition('=')
 shot=label
 path=ROOT/source if sep else ROOT/'delivery/Blender'/(shot+'.blend')
 b.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
 sc=b.context.scene
 for ob in sc.objects:
  if ob.type not in {'ARMATURE','EMPTY','CAMERA'}:ob.hide_viewport=True
 rigs=[o for o in sc.objects if o.type=='ARMATURE' and (o.pose.bones.get('Boot.L') or o.pose.bones.get('Foot.L')) and o.pose.bones.get('Base')]
 labels=[o.parent.get('Role',o.name.split()[0]) for o in rigs]
 hts=[float(o.parent['Standing metres']) if 'Standing metres' in o.parent else CAST[t].H for o,t in zip(rigs,labels)]
 costumes=[o.parent.get('Wardrobe','') for o in rigs]
 objects=[o for o in sc.objects if o.name.startswith(cars) or o.name in ('R2-D2 / parking','R4-P17 / parking','R2 / Turret','R4 / Turret','R2 / Drum','R4 / Drum')]
 plates=[]
 if shot=='S24':
  # Extract the real plate boundaries, in metres. Each upper polygon
  # contains rounded corners and one treadable surface.
  table=sc.objects['Case • inlaid paving']
  for p in table.data.polygons:
   if len(p.vertices)<8:continue
   vs=np.array([table.matrix_world@table.data.vertices[i].co for i in p.vertices])
   if abs(vs[:,2]).max()>.0002:continue
   plates.append([*vs.min(0)[:2],*vs.max(0)[:2]])
  assert len(plates)>90,len(plates)
  for ident in ['R2','R4']:
   for item in ['Nose wheel','Truck.L','Truck.R','Axle']:
    objects.append(sc.objects[ident+' / '+item])
 N=sc.frame_end
 markers={}
 if shot=='S24' and sc.objects.get('Hearth • unit 71'):
  # North pier is instanced in deck coordinates. The ship axes are -Y forward.
  markers={k:np.zeros((N,3)) for k in ('aft','lock','delta')}
  hull=sc.objects['Hearth • unit 71']
  departure=b.data.objects['Last departure']
  bank=sc.objects['Below the terrace']
 track=np.zeros((len(rigs),N,len(joint_keys)+4,3))
 ship=np.zeros((len(objects),N,3))
 turn=np.zeros((len(objects),N,3))
 gaze=np.zeros((len(rigs),N,3))
 cameras=np.zeros((N,4,4))
 focal=np.zeros(N)
 shift=np.zeros((N,2))
 for j in range(N):
  sc.frame_set(j+1)
  cameras[j]=np.array(sc.camera.matrix_world)
  focal[j]=sc.camera.data.lens/sc.camera.data.sensor_width
  shift[j]=[sc.camera.data.shift_x,sc.camera.data.shift_y]
  if markers:
   markers['aft'][j]=hull.matrix_world@Vector((-3.807,8.69,4.684))
   markers['lock'][j]=hull.matrix_world@Vector((-.812,-9.632,4.236)) # port jamb, beside the pressure signal
   markers['delta'][j]=bank.matrix_world@departure.matrix_world.translation
  for i,o in enumerate(objects):
   ship[i,j]=o.matrix_world.translation
   turn[i,j]=o.rotation_euler
  for i,(o,H) in enumerate(zip(rigs,hts)):
   bones=o.pose.bones;m=o.matrix_world
   gaze[i,j]=(m@bones['Head'].matrix@bones['Head'].bone.matrix_local.inverted()).to_3x3()@Vector((0.,-1.,0.))
   for k,key in enumerate(joint_keys):
    if key in bones:bone=bones[key]
    elif key=='Prop':bone=bones.get('Staff') or bones['Base']
    elif key.startswith('finger'):bone=bones.get('index3.'+key[-1]) or bones['Digit 1.2.'+key[-1]]
    else:raise KeyError((o.name,key))
    track[i,j,k]=m@(bone.tail if key.startswith('finger') else bone.head)
   for n,side in enumerate(['L','R']):
    if 'Boot.'+side not in bones:
     foot=bones['Foot.'+side]
     track[i,j,len(joint_keys)+2*n:len(joint_keys)+2*n+2]=[m@foot.head,m@foot.tail]
     continue
    foot=bones['Boot.'+side]
    boot=m@foot.matrix@foot.bone.matrix_local.inverted()
    root=foot.bone.head_local.copy()
    root.z=-.015*H
    for edge,(y,z) in enumerate([(.032,0.),(-.121,.002)]):
     track[i,j,len(joint_keys)+2*n+edge]=boot@(root+Vector((0,y*H,z*H)))
 if np.max(np.abs(shift))>1.e-10:markers['shift']=shift
 target=Path(os.environ.get('TEMPLE_LOCATORS',Path(__file__).parent/'motion'))
 target.mkdir(parents=True,exist_ok=True)
 path=target/(shot+'.npz')
 part=target/('.'+shot+'.pending.npz')
 np.savez_compressed(part,names=np.array(labels,dtype='U24'),heights=hts,cloth=np.array(costumes,dtype='U18'),
  keys=joint_keys+['heel.L','toe.L','heel.R','toe.R'],xyz=track,cam=cameras,focal=focal,
  ships=np.array([o.name for o in objects],dtype='U42'),transit=ship,angles=turn,gaze=gaze,plates=np.array(plates),**markers)
 part.replace(path)
 print(shot,N,labels,[o.name for o in objects],flush=True)
if __name__=='__main__':
 try:
  selection=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
  with (ROOT/'studio/shots.csv').open(encoding='utf-8-sig') as inp:
   timeline=[r['id'] for r in csv.DictReader(inp)]
  for s in selection or timeline:scan(s)
 except Exception:
  traceback.print_exc()
  sys.stderr.flush();os._exit(1)
 sys.stdout.flush();os._exit(0)
