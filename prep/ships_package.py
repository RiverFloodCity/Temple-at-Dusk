"""Verify and unpack the production shipment. Import no bundled scripts."""
from zipfile import ZipFile
from pathlib import Path, PurePosixPath
import hashlib,json,stat
root=Path(__file__).resolve().parents[1]/'source'
p=next(Path.home()/x/'Temple_Ships.zip' for x in ['下载','Downloads'] if (Path.home()/x/'Temple_Ships.zip').is_file())
def sha(file):
 with open(file,'rb') as s:return hashlib.file_digest(s,'sha256').hexdigest()
files=[]
with ZipFile(p) as z:
 assert sum(i.file_size for i in z.infolist())<1<<31
 for it in z.infolist():
  name=PurePosixPath(it.filename)
  assert not name.is_absolute() and '\\' not in str(name) and '..' not in name.parts
  assert name.parts[0]=='Temple_Ships' and not stat.S_ISLNK(it.external_attr>>16)
  if it.is_dir():continue
  out=root/name
  assert out.resolve().is_relative_to(root)
  out.parent.mkdir(exist_ok=True,parents=True)
  data=z.read(it)
  if not out.exists():
   with out.open('xb') as g:g.write(data)
   out.chmod(0o444)
  s=sha(out)
  assert s==hashlib.sha256(data).hexdigest()
  files.append(dict(file=str(name),sha256=s,bytes=it.file_size))
(root/'Ships-sha256.json').write_text(json.dumps(dict(archive=p.name,sha256=sha(p),files=files),indent=1,ensure_ascii=False))
print(len(files),'verified')
