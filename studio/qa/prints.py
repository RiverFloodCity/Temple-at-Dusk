"""Verify that each UHD still reprints the colour-timed camera negative.
Use the production workspace. EXR negatives are not needed to view the images,
and do not ship with the portable copy. --publish writes no images.
"""
from pathlib import Path
import argparse,sys,hashlib,os,csv
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'post'))
from cut import grade,shots,starts,src,quantize,shotlist,tc,ROOT,np,cv
cv.setNumThreads(1)
def digest(p):
 with p.open('rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()
def check(p):
 k,f=p.stem.split('_')
 f=int(f)
 assert k in shots and 1<=f<=shots[k],p.name
 frame=starts[k]+f
 exr=src(k,f,'master')
 if not exr.is_file():raise FileNotFoundError(exr)
 with p.open('rb') as h:
  sig=h.read(100)
  assert sig[:8]==b'\x89PNG\r\n\x1a\n' and sig[24:26]==b'\x10\x02' and b'sRGB' in sig
 a=quantize(grade(k,f))
 b=cv.imread(str(p),cv.IMREAD_UNCHANGED)
 assert a.dtype==b.dtype==np.uint16 and a.shape==b.shape==(2160,3840,3)
 dd=cv.absdiff(a[:,:,::-1],b)
 return [k,f,frame,tc(frame-1),digest(exr),digest(p),int(np.count_nonzero(dd)),int(dd.max())]
def main():
 q=argparse.ArgumentParser(description=__doc__)
 q.add_argument('shots',nargs='?',default='all')
 q.add_argument('--publish',action='store_true')
 a=q.parse_args()
 chosen=shotlist(a.shots)
 dest=ROOT/'delivery'
 rows=[]
 for p in sorted((dest/'Stills').glob('S??_????.png')):
  if p.stem[:3] not in chosen:continue
  r=check(p)
  print(p.name,r[3],r[-2:],flush=True)
  rows.append(r)
 if not rows or any(r[-1] for r in rows):raise ValueError([r[:3] for r in rows if r[-1]])
 if a.publish:
  assert a.shots=='all' and set(r[0] for r in rows)==set(shots)
  with (dest/'Documentation/Ledger/Stills.csv').open('w',encoding='utf-8-sig',newline='') as w:
   out=csv.writer(w);out.writerow('shot local_frame film_frame timecode sha256_exr sha256_png unequal_channels max_delta_16bit'.split())
   out.writerows(sorted(rows,key=lambda r:r[2]))
 print('Exact reprints',len(rows),flush=True)
if __name__=='__main__':main()

