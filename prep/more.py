from tex import *
import sys,zipfile
def get(name):
 if '_cc0' in name:
  u='https://files.makehumancommunity.org/asset_packs/'+name[:-4]+'/'+name+'.zip'
  p=Path('work/cache')/(name+'.zip')
  if p.exists() and zipfile.is_zipfile(p):return
  with s.get(u,stream=True,timeout=70) as r:
   r.raise_for_status()
   with p.open('wb') as f:
    for packet in r.iter_content(262144):f.write(packet)
  with zipfile.ZipFile(p) as z:
   print(name,len(z.namelist()),p.stat().st_size,flush=True)
   (geo/(name+'.txt')).write_text('\n'.join(z.namelist()))
  return
 name,res=name.split(':')
 js=geo/(name+'.files')
 if js.is_file():j=json.loads(js.read_text())
 else:
  j=s.get('https://api.polyhaven.com/files/'+name,timeout=18).json()
  js.write_text(json.dumps(j))
 p=j['hdri'][res]['hdr']
 file=out/(p['url'].rsplit('/',1)[1])
 if file.is_file():return
 print(name,p['size'],flush=True)
 if p['size']>150e6:return
 resp=s.get(p['url'],timeout=78);resp.raise_for_status()
 assert len(resp.content)==p['size'] and hashlib.md5(resp.content).hexdigest()==p['md5']
 file.write_bytes(resp.content);file.chmod(0o444)
def run2(name):
 try:get(name)
 except Exception as e:print('fail',name,e,flush=True)
with ThreadPoolExecutor(3) as pool:list(pool.map(run2,sys.argv[1:]))
