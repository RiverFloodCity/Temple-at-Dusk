"""Print architectural photographs in the survey and passage series.
The clean aperture is 3840 by 2160. Replace one camera by giving --only
S24_engine, or select an entire room with --only S24. --only route selects
the connected inspection camera file. --only berth renders the separate
hangar studies with a mechanic to show scale. Input scenes are never modified.
"""
from cut import *
from angles import VIEWS
from spine import SPINE
from dataclasses import dataclass

@dataclass(frozen=True)
class View:
 shot:str
 code:str
 camera:str
 f:int
 ev:float
 empty:bool
 caption:str
 section:str='survey'
 @property
 def tag(self):return f'{self.shot}_{self.code}'
 @property
 def path(self):return f'{self.tag}_{self.f:04d}'
 @property
 def file(self):return {'route':'Procession','berth':'NorthPier'}.get(self.section,self.shot)
 @property
 def film(self):
  if self.section=='berth':return (124,.0085,18)
  if self.tag in ('S02_threshold','S02_door','S02_axis'):return (384,.004,48)
  if self.tag in ('S03_entry','S03_main','S03_inside','S03_left','S03_cross','S05_opposite','S05_perch'):return (216,.0084,27)
  if self.tag=='S16_finish':return (168,.0086,22)
  if self.shot=='S02' or self.tag in ('S03_back','S07_drum','S03_reader','S13_leaf'):return (162,.009,22)
  if self.shot in ('S03','S24','S05','S07','S08','S16'):return (142,.0096,19)
  return (128,.0107,18)

def catalogue():
 yield from (View(*row) for row in VIEWS)
 for tag,cam,f,ev,cap in SPINE:
  yield View('S03',tag,cam,f,ev,False,cap,'route')

 for i,title in enumerate(('Nu 级','T-6 · 收翼','LAAT/i','Delta-7B','Delta-7','Eta · 着陆','T-6 · 航行','Eta · 航行')):
  yield View('S24','flightbook','',1+i*24,-1.884,False,title,'berth')

def print_view(v,opt):
 dest=opt.output/v.section;dest.mkdir(exist_ok=True,parents=True)
 negative=dest/(v.path+'.exr')
 image=dest/(v.path+'.png')
 print(v.section,v.path,v.caption,v.film,flush=True)
 if opt.plan:return
 if not negative.exists() and not opt.grade:
  n,thresh,lo=v.film
  args=[ROOT/'studio/render',v.shot,'--load','--batch','--blend',ROOT/'delivery/Blender'/(v.file+'.blend'),
       '--tag',v.code,'-o',dest,'--format','exr','-f',str(v.f),'-w','3840',
       '-s',str(n),'--minimum',str(lo),'--noise-target',str(thresh)]
  if v.camera:args.extend(['--camera',v.camera])
  if v.empty:args.append('--vacant')
  if opt.cpu:args.append('--cpu')
  code=subprocess.run(args,cwd=ROOT).returncode
  if code:raise SystemExit(code)
 if not negative.is_file():raise FileNotFoundError(negative)
 if opt.grade or not image.exists() or image.stat().st_mtime<negative.stat().st_mtime:
  x=linear(negative)
  if x.shape!=(2160,3840,3):raise ValueError((v.tag,x.shape))
  grain=.0017 if v.section=='route' else .0018
  y=process(x,v.shot,min(v.f,shots[v.shot]),2,trim=v.ev-expose(v.shot),fade=False,grain=grain,principal=False)
  cvsave(image,np.rint(y[:,:,::-1]*255.).clip(0,255).astype('uint8'))
  print('NEGATIVE',v.tag,hashlib.sha256(negative.read_bytes()).hexdigest()[:16],flush=True)

def bind(views,a):
 """Each group has its own set, cast state and folder. Cycles evaluates
 changes of camera and time within the group. Releasing the lock between
 sets gives other jobs the same protection as in single-exposure mode.
 """
 import json
 batches={}
 for v in views:
  dest=a.output/v.section
  dest.mkdir(parents=True,exist_ok=True)
  negative=dest/(v.path+'.exr')
  if negative.exists() and negative.stat().st_size>8000:continue
  # Resolve the study of a surface separately from other views of a room.
  # The photograph uses the same physical materials at finer scales.
  local=v.code if v.tag in ('S13_leaf','S16_finish') else ''
  batches.setdefault((v.shot,v.file,v.empty,dest,v.film,local),[]).append(
      dict(frame=v.f,tag=v.code,camera=v.camera,sampling=v.film))
 for (key,stage,vacant,dest,sampling,_),takes in batches.items():
  args=[ROOT/'studio/render',key,'--load','--batch','--blend',ROOT/'delivery/Blender'/(stage+'.blend'),
        '-o',dest,'--format','exr','-w','3840','--album',json.dumps(takes,ensure_ascii=False),
        '-s',str(sampling[0]),'--noise-target',str(sampling[1]),'--minimum',str(sampling[2])]
  if a.cpu:args.append('--cpu')
  if vacant:args.append('--vacant')
  print('ROLL',stage,len(takes),flush=True)
  code=subprocess.run(args,cwd=ROOT).returncode
  if code:raise SystemExit(code)
def main():
 cv.setNumThreads(2)
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--cpu',action='store_true')
 p.add_argument('--bind',action='store_true',help='Reuse the same scene for adjacent cameras.')
 p.add_argument('--negatives',action='store_true',help='Bind cameras and leave printing until later.')
 p.add_argument('--only',default='survey,route')
 p.add_argument('--skip',default='')
 p.add_argument('--output',type=Path,default=ROOT/'work/preview/edition')
 p.add_argument('--grade',action='store_true')
 p.add_argument('--plan',action='store_true')
 a=p.parse_args()
 include=set(a.only.split(','));exclude=set(a.skip.split(','))
 chosen=[]
 for v in catalogue():
  keys={v.tag,v.section,v.path,v.file}
  if not keys&include or keys&exclude:continue
  chosen.append(v)
 if not chosen:p.error('Unknown or empty selection')
 if a.negatives and a.grade:p.error('Use --negatives and --grade in separate passes.')
 if (a.bind or a.negatives) and not (a.plan or a.grade):
  bind(chosen,a)
 if not a.negatives or a.plan:
  for v in chosen:print_view(v,a)
 print('GALLERY',len(chosen))
if __name__=='__main__':main()
