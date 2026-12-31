"""Fetch public MakeHuman CC0 graphics only, locked to recorded file sizes."""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests,json,hashlib,re,time
db=json.load(open('prep/research/makehuman.json'))
base='https://raw.githubusercontent.com/makehumancommunity/makehuman/master/'
prefix='makehuman/data/'
out=Path('assets/raw/human')
targetnames='chin-width-incr chin-width-decr chin-cleft-incr chin-height-incr chin-triangle chin-prominent-incr head-scale-horiz-incr head-age-incr head-square head-oval head-rectangular head-invertedtriangular mouth-angles-up mouth-upperlip-volume-incr mouth-lowerlip-volume-incr mouth-scale-horiz-decr mouth-scale-horiz-incr mouth-laugh-lines-in eyebrows-angle-up eyebrows-trans-up nose-curve-concave nose-curve-convex nose-point-down nose-base-up nose-point-up nose-scale-horiz-decr nose-scale-depth-incr nose-scale-depth-decr nose-scale-vert-incr nose-width1-incr nose-hump-incr nose-flaring-incr'.split()
for s in ['l','r']:targetnames += [s+'-cheek-bones-incr',s+'-cheek-volume-incr',s+'-cheek-inner-decr']
expr=['eye-left-closure','eye-right-closure','eye-left-slit','eye-right-slit','eyebrows-left-inner-up','eyebrows-right-inner-up','mouth-corner-puller','mouth-open','mouth-part-later','eyebrows-left-up','eyebrows-right-up','mouth-compression','mouth-retraction']
def select(s):
 if s=='LICENSE.ASSETS.md':return True
 if not s.startswith(prefix):return False
 p=s[len(prefix):]
 if p in ['3dobjs/base.obj','rigs/default_weights.mhw','rigs/default.mhskel','skins/default.mhmat','eyes/high-poly/high-poly.mhclo','eyes/high-poly/high-poly.obj','eyes/materials/brown_eye.png']:return True
 if not p.endswith('.target'):return False
 if re.match('targets/macrodetails/(asian|african|caucasian)-(male|female)-(young|old|child).target',p):return True
 if p.startswith('targets/expression/units/') and Path(p).stem in expr:return True
 return Path(p).stem in targetnames
sel=[t for t in db['tree'] if select(t['path'])]
def fetch(t):
 p=t['path'];f=out / p.removeprefix(prefix)
 if f.is_file():return
 f.parent.mkdir(exist_ok=True,parents=True)
 for i in range(3):
  try:
   r=requests.get(base+p,timeout=20);r.raise_for_status()
   if len(r.content)!=t['size']:raise ValueError('length')
   if hashlib.sha1(b'blob %d\x00'%len(r.content)+r.content).hexdigest()!=t['sha']:raise ValueError('version')
   f.write_bytes(r.content);f.chmod(0o444);return
  except Exception as e:
   if i==2:print(p,str(e))
   else:time.sleep(1+i)
print('CC0',len(sel),sum(t['size'] for t in sel),flush=True)
with ThreadPoolExecutor(4) as pool:list(pool.map(fetch,sel))
(out/'manifest.json').write_text(json.dumps(dict(source=base,revision=db['sha'],files=sel),indent=2))
