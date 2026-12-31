"""Process the two paired wardrobe photographs and their reverse angles.
For print, keep these separate from the Unit plates which have timecode.
"""
from cut import *
from pathlib import Path
import argparse
def digest(p):
 with p.open('rb') as fp:return hashlib.file_digest(fp,'sha256').hexdigest()
def print_one(path,ev,install=False):
 meta=json.loads(path.with_suffix('.json').read_bytes())
 s=meta['shot'];f=meta['stage_frame'];k=path.stem
 assert k==meta['id'] and not meta['feature']
 who=sorted(meta['wardrobe'])
 assert (s,who) in [('S10',['17','24']),('S19',['19','21'])]
 assert all(e['residual_degrees']<.12 for e in meta['wardrobe'].values())
 x=linear(path)
 w,h=meta['lens']['gate']
 assert x.shape==(h,w,3)
 label='Lesson' if s=='S10' else 'Arrival'
 im=process(x,s,f,2,trim=ev,fade=False,grain=.00206,principal=False)
 r,_=inspect(im,None)
 target=path.with_suffix('.png')
 cvsave(target,np.rint(np.clip(im[:,:,::-1],0.,1.)*255).astype('uint8'),[cv.IMWRITE_PNG_COMPRESSION,5])
 print(k,s,w,h,ev,round(r[0],3),round(r[5],4),round(r[6],4),flush=True)
 if not install:return
 assert meta['samples']>=62 and ((k in who and w>=1536 and h*3==4*w) or (not k.isdecimal() and w>=3072 and h*16==9*w))
 assert digest(ROOT/'delivery/Blender'/(s+'.blend'))==meta['location_sha256']
 dest=ROOT/'delivery/Cast/Companion'
 notes=ROOT/'delivery/Documentation/Ledger/Companion'
 dest.mkdir(parents=True,exist_ok=True);notes.mkdir(parents=True,exist_ok=True)
 name=label if not k.isdecimal() else k
 out=dest/(name+'.png')
 record=notes/(name+'.json')
 meta.update(trim=ev,sha256=digest(target),pair=label)
 if out.exists() and digest(out)!=meta['sha256']:raise FileExistsError('Keep the earlier print before replacing '+str(out))
 if k.isdecimal():assert k in who
 shutil.copyfile(target,out)
 assert digest(out)==meta['sha256']
 write_data(record,meta)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('folder',type=Path)
 p.add_argument('--trim',type=float,default=0.)
 p.add_argument('--only',default='')
 p.add_argument('--publish',action='store_true')
 a=p.parse_args()
 assert a.folder.resolve().is_relative_to(ROOT/'work')
 if a.publish:assert a.only
 files=[a.folder/(f+'.exr') for f in a.only.split(',')] if a.only else sorted(a.folder.glob('[!.]*.exr'))
 for path in files:
  assert path.parent.resolve()==a.folder.resolve()
  print_one(path,a.trim,a.publish)
