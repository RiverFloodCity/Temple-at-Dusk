"""Confirm the stills of the sets, route and transports at native resolution.

Use the gallery.py selection names. Without --adopt the program checks only.
--adopt archives a previous working print before installing an approved one.
Use --publish after book/press.py has copied the selected photographs to
delivery. Neither the cut negatives nor the footage are touched.
"""
from pathlib import Path
from functools import lru_cache
import argparse,csv,os,sys,hashlib,shutil,json
from PIL import Image
import OpenEXR as ex
from gallery import catalogue,ROOT
ex.set_global_thread_count(1)
proof=ROOT/'work/preview'
vault=ROOT/'work/versions/bays/gallery'
D=ROOT/'delivery'
def digest(p):
 with p.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
@lru_cache
def model(name):
 return digest(D/'Blender'/(name+'.blend'))
def receipt(v,a):
 target=proof/v.section
 src=proof/'edition'/v.section
 dest=target/v.path
 if not (src/(v.path+'.exr')).is_file():src=target
 neg=src/(v.path+'.exr');img=neg.with_suffix('.png')
 h=ex.File(str(neg),header_only=True).header()
 cam=h['Camera']
 assert int(h['Frame'])==v.f and (v.camera==cam or not v.camera),(v.path,cam,v.f)
 assert (h['dataWindow'][0]==[0,0]).all() and (h['dataWindow'][1]==[3839,2159]).all()
 assert h['colorInteropID']=='lin_rec709_scene'
 assert int(h['cycles.ViewLayer.samples'])>=v.film[0],(v.path,v.film[0],h['cycles.ViewLayer.samples'])
 with Image.open(img) as i:
  assert i.size==(3840,2160) and i.mode=='RGB'
  i.verify()
 n=digest(neg);i=digest(img)
 print(v.section,v.path,cam,int(h['cycles.ViewLayer.samples']),i[:8],flush=True)
 if a.adopt and src!=target:
  if shutil.disk_usage(proof).free<45*(1<<30):raise RuntimeError('Disk reserve')
  target.mkdir(parents=True,exist_ok=True)
  for entry,sign in ((neg,n),(img,i)):
   new=dest.with_suffix(entry.suffix)
   if new.is_symlink():raise ValueError(new)
   if new.exists():
    before=digest(new)
    if before==sign:continue
    b=vault/v.section/before[:14]/new.name
    b.parent.mkdir(parents=True,exist_ok=True)
    if not b.exists():shutil.copy2(new,b)
    assert digest(b)==before
   tmp=new.with_name('.candidate_'+new.name)
   if tmp.exists():raise FileExistsError(tmp)
   shutil.copyfile(entry,tmp)
   assert digest(tmp)==sign
   tmp.replace(new)
 if v.section=='berth':public=D/'Review/Fleet'/f'NorthPier_{v.f:04d}.png'
 else:public=D/'Review/Architecture'/('Survey' if v.section=='survey' else 'Passage')/img.name
 if a.publish:
  assert digest(dest.with_suffix('.exr'))==n and digest(dest.with_suffix('.png'))==i
  assert digest(public)==i,public
 return (public.relative_to(D).as_posix(),v.caption,v.file+'.blend',v.f,cam,int(v.empty),v.ev,*v.film,model(v.file),n,i)

def main():
 q=argparse.ArgumentParser(description=__doc__)
 q.add_argument('--only',default='survey,route,berth')
 q.add_argument('--skip',default='')
 m=q.add_mutually_exclusive_group()
 m.add_argument('--adopt',action='store_true')
 m.add_argument('--publish',action='store_true')
 a=q.parse_args()
 views=list(catalogue())
 assert len(set((v.section,v.path) for v in views))==len(views)
 targets=set(a.only.split(','));skip=set(a.skip.split(','))
 records=[]
 for v in views:
  k={v.path,v.section,v.file,v.tag}
  if k&targets and not k&skip:records.append(receipt(v,a))
 if not records:q.error('Empty selection')
 if a.publish:
  if len(records)!=len(views):q.error('Need the complete gallery to publish the camera record')
  out=D/'Documentation/Ledger/Gallery.csv'
  tmp=out.with_suffix('.tmp')
  with tmp.open('w',encoding='utf-8-sig',newline='') as f:
   table=csv.writer(f)
   table.writerow('照片 标题 摄影棚 镜内帧号 相机 隐去演员 曝光补偿EV 最大采样 降噪前自适应阈值 最小采样 工程SHA256 底片SHA256 照片SHA256'.split())
   table.writerows(records)
  tmp.replace(out)
 print('Verified',len(records),'photographs')
if __name__=='__main__':main()

