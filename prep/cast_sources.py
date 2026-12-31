"""Ingest the two supplied character archives without modifying the originals."""
from pathlib import Path,PurePosixPath
from zipfile import ZipFile
import os,json,hashlib,shutil,stat
ROOT=Path(__file__).resolve().parents[1]
dst=ROOT/'source'/'Cast'
dst.mkdir(parents=True,exist_ok=True)
def digest(f):
 with f.open('rb') as a:return hashlib.file_digest(a,'sha256').hexdigest()
import sys
for kind in (sys.argv[1:] or ['References','Assets']):
 name='Padme_35.zip' if kind=='Senator' else 'Temple_'+kind+'.zip'
 src=next(Path.home()/d/name for d in ('下载','Downloads') if (Path.home()/d/name).is_file())
 out=dst/kind
 report={'archive':name,'bytes':src.stat().st_size,'sha256':digest(src),'files':[]}
 with ZipFile(src) as z:
  seen=set()
  assert sum(x.file_size for x in z.infolist())<(1<<32)
  for entry in z.infolist():
   rel=PurePosixPath(entry.filename)
   assert not rel.is_absolute() and '..' not in rel.parts and '\\' not in entry.filename and not stat.S_ISLNK(entry.external_attr>>16)
   if entry.is_dir():continue
   target=out/rel
   assert target.resolve().is_relative_to(dst) and rel not in seen
   seen.add(rel)
   target.parent.mkdir(parents=True,exist_ok=True)
   with z.open(entry) as f:
    if target.exists():
     assert digest(target)==hashlib.file_digest(f,'sha256').hexdigest()
    else:
     with target.open('xb') as g:shutil.copyfileobj(f,g)
     target.chmod(0o444)
   report['files'].append(dict(path=str(rel),size=target.stat().st_size,sha256=digest(target)))
 (dst/(kind+'-sha256.json')).write_text(json.dumps(report,ensure_ascii=False,indent=1))
 print(name,len(seen),report['sha256'])
