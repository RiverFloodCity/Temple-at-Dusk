"""Prepare or check an offline copy. No files are fetched.
Run from the project tree with Python 3.11 or newer.

    python3 studio/edition.py inventory
    python3 studio/edition.py verify
    python3 studio/edition.py package
    python3 studio/edition.py verify --archive Temple_at_Dusk_Studio.zip
"""
from pathlib import Path, PurePosixPath
import argparse, hashlib, json, os, shutil, tempfile, zipfile, collections
ROOT=Path(__file__).resolve().parents[1]
NAME='Temple_at_Dusk'
ARCHIVE=ROOT/(NAME+'_Studio.zip')
HASH=ROOT/'SHA256SUMS'
MANIFEST=ROOT/'delivery/Documentation/Ledger/Inventory.json'
LIMIT=45<<30
def reserve(at,needed):
 if shutil.disk_usage(at).free<needed+LIMIT:
  raise OSError('Insufficient space to keep 45 GiB free on the destination volume')
def includes(root):
 for folder in ['assets','studio','prep','delivery']:
  base=root/folder
  for p in sorted(base.rglob('*')):
   rel=p.relative_to(root)
   if any(n.startswith('.') or n=='__pycache__' for n in rel.parts):continue
   if not p.is_file():continue
   if p.is_symlink():raise ValueError('Non-portable link '+str(rel))
   if p.name.endswith(('~','.blend1','.blend2','.pyc','.bak','.tmp','.crash.txt','.so')):continue
   if folder=='prep':
    if 'comparisons' in rel.parts:continue
    if 'research' in rel.parts and p.name not in ('metric_cast.json','polyhdr.json','polytex.json','makehuman_system_assets_cc0.txt') and p.suffix!='.py':continue
   name=rel.as_posix()
   if any(k in name for k in ('\n','\r','\\')):raise ValueError('Unexpected name '+name)
   if name==MANIFEST.relative_to(ROOT).as_posix():continue
   yield name
 for name in ['README.md']:
  if (root/name).is_file():yield name
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def atomic(file,data):
 tmp=file.with_suffix(file.suffix+'.part')
 tmp.write_text(data,encoding='utf-8');tmp.replace(file)
def inventory():
 files=sorted(includes(ROOT))
 db={}
 sizes=collections.Counter()
 for name in files:
  p=ROOT/name
  group='/'.join(name.split('/')[:2]) if name.startswith('delivery/') else name.split('/')[0]
  size=p.stat().st_size
  sizes[group]+=size
  db[name]=(size,digest(p))
 report={'bytes':sum(sizes.values()),'files':len(db),'categories':dict(sizes),'note':'Includes the film, companion material and rebuild inputs. Excludes this index, checksums, source submissions and render caches.'}
 atomic(MANIFEST,json.dumps(report,ensure_ascii=False,indent=2)+'\n')
 db[MANIFEST.relative_to(ROOT).as_posix()]=(MANIFEST.stat().st_size,digest(MANIFEST))
 atomic(HASH,''.join(val+'  '+k+'\n' for k,(_,val) in sorted(db.items())))
 print(report,flush=True)
def checknames(data):
 files={}
 for line in data.splitlines():
  if not line:continue
  val,k=line.split('  ',1)
  path=PurePosixPath(k)
  if path.is_absolute() or '..' in path.parts or k in files or len(val)!=64:raise ValueError('Invalid checksum list')
  files[k]=val
 return files
def verify(z=None):
 bad=[]
 if z:
  with zipfile.ZipFile(z) as src:
   prefix=NAME+'/'
   files=checknames(src.read(prefix+HASH.name).decode())
   expected={prefix+k for k in files}|{prefix+HASH.name}
   if set(src.namelist())!=expected or len(src.namelist())!=len(expected):raise ValueError('Missing, extra or duplicate entries')
   for k,val in files.items():
    with src.open(prefix+k,'r') as h:
     if hashlib.file_digest(h,'sha256').hexdigest()!=val:bad.append(k)
 else:
  files=checknames(HASH.read_text())
  for k,val in files.items():
   p=ROOT/k
   if not p.is_file() or digest(p)!=val:bad.append(k)
 print(len(files),'checked;',len(bad),'failures',flush=True)
 if bad:raise ValueError(bad)
def package():
 inventory()
 files=list(checknames(HASH.read_text()))+[HASH.name]
 reserve(ROOT,sum((ROOT/k).stat().st_size for k in files)+(128<<20))
 tmp=ARCHIVE.with_suffix('.zip.part')
 with zipfile.ZipFile(tmp,'w',zipfile.ZIP_STORED,allowZip64=True) as arch:
  for k in files:arch.write(ROOT/k,NAME+'/'+k)
 verify(tmp)
 tmp.replace(ARCHIVE)
 atomic(ARCHIVE.with_suffix('.zip.sha256'),digest(ARCHIVE)+'  '+ARCHIVE.name+'\n')
 print(ARCHIVE,ARCHIVE.stat().st_size)
def rehearsal():
 # A new copy without access through relative paths to the source submissions,
 # virtual environment, caches or previous builds. For local acceptance tests.
 base=ROOT/'work'
 base.mkdir(exist_ok=True)
 tmp=Path(tempfile.mkdtemp(prefix='dailies_',dir=base))
 keys=[k for k in includes(ROOT) if k.startswith(('studio/','assets/','delivery/Blender/','delivery/Cast/','delivery/Before/','delivery/Fleet/','delivery/Documentation/Ledger/','delivery/Film/Temple_at_Dusk_Soundscape.wav','delivery/Film/NorthLight.wav','delivery/Review/Motion/Steps.csv','delivery/Review/Motion/Boarding.csv')) and (not k.startswith('delivery/Cast/') or k.endswith('.blend'))]
 reserve(base,sum((ROOT/k).stat().st_size for k in keys))
 for k in keys:
  q=tmp/k
  q.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(ROOT/k,q)
 print(tmp,flush=True)
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('action',choices=['inventory','verify','package','rehearsal'])
 parser.add_argument('--archive',type=Path)
 opt=parser.parse_args()
 if opt.action=='verify':verify(opt.archive)
 elif opt.action=='package':package()
 elif opt.action=='rehearsal':rehearsal()
 else:inventory()
