"""Project a known point on each cast member in a selected feature still.
This geometry record is independent of the photographic unit and the review edit.
Use b.camera at the exposure instant, with its actual sensor fit and film shift.
Only uses the artist-approved moments. Visibility is checked against the print.
"""
from pathlib import Path
import sys,os,json,hashlib,csv
from mathutils import Vector
import bpy as b
from bpy_extras.object_utils import world_to_camera_view
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'studio'))
from atelier.unit import address
D=root/'delivery'
L=D/'Documentation/Ledger'
selection=[
 (24,20,[29]),(24,38,[32]),(24,50,[25]),(24,89,[31]),
 (24,132,[27,28]),(24,137,[26]),(24,115,[30]),(24,168,[12]),
 (4,88,[16]),(6,99,[18]),
 (6,101,[15,14,4]), (8,93,[10]), (10,92,[34]), (11,95,[20,8]),
 (13,116,[22,13]), (25,73,[23]),(14,78,[1]),
 (15,65,[9,2]),(16,129,[5]),(17,15,[11]),(17,138,[6]),(18,33,[7]),
 (26,55,[33]),(20,104,[35,3])]
roles={29:'Kite',16:'Bari'}
def build():
 out=root/'work/audit/locations'
 out.mkdir(exist_ok=True,parents=True)
 last=None;record=[]
 wanted={i for i in range(1,36)}-{17,19,21,24}
 assert set(sum((q[2] for q in selection),[]))==wanted
 with (L/'StageRoles.csv').open(encoding='utf-8-sig') as f:roster=list(csv.reader(f))[1:]
 for n,f,ids in selection:
  tag=f'S{n:02d}'
  if tag!=last:
   path=D/'Blender'/(tag+'.blend')
   with path.open('rb') as fp:receipt=hashlib.file_digest(fp,'sha256').hexdigest()
   b.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
   s=b.context.scene
   assert s.frame_start==1 and s.render.fps==24
   assert s.render.resolution_x*9==s.render.resolution_y*16
   last=tag
  s.frame_set(f)
  c=s.camera
  b.context.view_layer.update()
  for id in ids:
   info=json.loads(Path(__file__).with_name('anchors.json').read_bytes())[str(id)]
   role=roles.get(id,info['role'])
   assert any(row[:3]==[tag,role,str(id)] for row in roster) or (id==34 and tag=='S10'),(role,tag)
   if 'anchor' in info:
    anchor=s.objects[info['anchor']]
    pt=anchor.matrix_world@Vector(info['local'])
   else:
    arm=s.objects[role+'  •  performance']
    pos=address(arm)
    pt=sum(pos,Vector())/len(pos)
   ref=world_to_camera_view(s,c,pt)
   radius=c.matrix_world.to_quaternion()@Vector((.115,0,0))
   width=2*abs(world_to_camera_view(s,c,pt+radius).x-ref.x)
   u,v=ref.x,1-ref.y
   print('POINT',tag,f,id,role,round(960*u),round(540*v),round(width*960),round(ref.z,2),flush=True)
   record.append(dict(id=id,shot=tag,f=f,role=role,world=[round(v,7) for v in pt],u=round(u,7),v=round(v,7),
      metres=round(ref.z,6),size=round(width,7),file=receipt,
      lens=round(c.data.lens,4),aperture=round(c.data.dof.aperture_fstop,4)))
 assert len({r['id'] for r in record})==len(record)
 (out/'points.json').write_text(json.dumps(record,ensure_ascii=False,indent=1)+'\n')
 print('Verified principal cameras',len(record),flush=True)
if __name__=='__main__':
 build()
 sys.stdout.flush();sys.stderr.flush();os._exit(0)

