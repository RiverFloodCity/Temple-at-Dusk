"""Photographs on the fixed 154 s North Light clock.
Creates actual Cycles negatives on the joined set. Each plate is a
single shutter position in the moving camera. The listening book allows
time between plates so that sound and perspective can be compared.
"""
from cut import *
from promenade import curves,track,incidence,filtration,print_lights
import sys,shutil
sys.path.insert(0,str(ROOT/'studio'))
from northline import *
LEDGER=ROOT/'delivery/Documentation/Ledger/Walk'
FILM=ROOT/'delivery/Film'
FINAL=ROOT/'delivery/Review/Architecture/North'
WORK=ROOT/'work/trajectory'
VIEWS=(1,78,230,409,701,920,1342,1474,1846,1967,2105,2434,2845,3108,3408,3696)
def seal(p):
 with p.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def source(a):
 stage=ROOT/'delivery/Blender'/a.scene
 if not stage.is_file():raise FileNotFoundError(stage)
 return dict(width=a.width,height=a.width*9//16,samples=a.samples,minimum=a.minimum,
     target=a.target,stage=stage.name,optic=a.camera,
     files={p.name:seal(p) for p in [stage,*[stage.with_name(s+'.blend') for s in ('S02','S24','S05','S07')]]})
def negatives(a):
 data=source(a)
 stamp=a.path/'Source.json'
 if stamp.exists():
  if json.loads(stamp.read_bytes())!=data:raise ValueError('Scene, names or settings changed.')
 else:
  if any(a.path.glob('*.exr')):raise ValueError('Untagged data in '+str(a.path))
  write_data(stamp,data)
 todo=[i for i in a.positions if not (a.path/f'S03_{i:04}.exr').exists()]
 print('Exposures',len(todo),'requested',flush=True)
 if todo:
  cmd=[ROOT/'studio/render','S03','--load','--batch','--blend',ROOT/'delivery/Blender'/a.scene,
       '--format','exr','-o',a.path,'--camera',a.camera,'-w',str(a.width),'-s',str(a.samples),
       '--noise-target',str(a.target),'--minimum',str(a.minimum),'-f',','.join(map(str,todo))]
  if a.cpu:cmd+=['--cpu']
  rc=subprocess.run(cmd,cwd=ROOT).returncode
  if rc:raise SystemExit(rc)
def prints(a):
 doc=json.loads((a.path/'Source.json').read_bytes())
 if a.publish:
  assert doc['optic']==SHIFT and not a.no_trim
  assert doc['width']>=1920 and doc['samples']>=48 and doc['stage']=='NorthLight.blend'
  assert all(seal(ROOT/'delivery/Blender'/name)==sha for name,sha in doc['files'].items())
  assert tuple(a.positions)==CONTACTS
  FINAL.mkdir(exist_ok=True,parents=True)
  index=[]
 for n in a.positions:
  path=a.path/f'S03_{n:04}.exr'
  negative=linear(path)
  if not a.no_trim:negative=incidence(negative,n)
  assert negative.shape==(doc['height'],doc['width'],3)
  ev=curves(not a.no_trim)[n-1]
  im=process(negative,'S03',n,2,trim=ev-expose('S03'),fade=False,grain=.00185,ca=.27,principal=False)
  im8=np.rint(np.clip(im[:,:,::-1],0,1)*255.).astype('uint8')
  measures,_=inspect(im,None)
  print('%4d %+.3f  '%(n,ev),' '.join('%.4f'%i for i in measures[:7]),flush=True)
  out=(FINAL if a.publish else a.path)/f'North_{n:04}.png'
  if out.exists() and a.publish:raise FileExistsError(out)
  cvsave(out,im8,[cv.IMWRITE_PNG_COMPRESSION,4])
  if a.publish:
   thumb=out.with_suffix('.jpg')
   web=cv.resize(im8,(1600,900),interpolation=cv.INTER_AREA)
   cvsave(thumb,web,[cv.IMWRITE_JPEG_QUALITY,94,cv.IMWRITE_JPEG_PROGRESSIVE,1])
   index.append(dict(frame=n,metres=round(float(track()[n-1,2]),4),ev=round(float(ev),5),rgb=filtration(n).tolist(),
                     filename=out.name,picture=seal(out),screen=seal(thumb),negative=seal(path)))
 if a.publish:
  write_data(LEDGER/'Contact.json',dict(source=doc,plates=index,filtration=print_lights()))
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('mode',choices=['probe','render','print','rehearse'])
 p.add_argument('--path',default='earbook')
 p.add_argument('--scene',default='NorthLight.blend')
 p.add_argument('--camera',default=SHIFT)
 p.add_argument('-w','--width',type=int,default=2560)
 p.add_argument('-s','--samples',type=int,default=88)
 p.add_argument('--minimum',type=int,default=14)
 p.add_argument('--target',type=float,default=.012)
 p.add_argument('--positions',default='')
 p.add_argument('--no-trim',action='store_true')
 p.add_argument('--cpu',action='store_true')
 p.add_argument('--publish',action='store_true')
 a=p.parse_args()
 a.path=(WORK/a.path).resolve()
 assert a.path.is_relative_to(WORK) and a.path!=WORK
 a.path.mkdir(exist_ok=True,parents=True)
 assert a.width%32==0 and a.minimum<=a.samples and Path(a.scene).name==a.scene
 a.positions=tuple(map(int,a.positions.split(','))) if a.positions else (VIEWS if a.mode in ('probe','rehearse') else CONTACTS)
 assert 1<=min(a.positions)<=max(a.positions)<=FRAME_COUNT
 cv.setNumThreads(2)
 if a.mode in ('probe','render'):negatives(a)
 else:prints(a)
