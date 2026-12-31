from pathlib import Path
import zipfile
out=Path('assets/raw/human')
with zipfile.ZipFile('work/cache/makehuman_system_assets_cc0.zip','r') as z:
 for name in z.namelist():
  p=Path(name)
  if p.is_absolute() or '..' in p.parts or p.parts[0] not in ['hair','eyebrows','eyelashes','teeth','skins'] or p.suffix not in ['.png','.mhmat','.mhclo','.obj','.jpg'] or any(x in name for x in ['special_suit','toon']):continue
  f=out/p
  if f.exists():continue
  f.parent.mkdir(exist_ok=True,parents=True)
  f.write_bytes(z.read(name))
  f.chmod(0o444)
