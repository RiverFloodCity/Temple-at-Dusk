"""Audit the portable reader and its links. No browser, CDN or work tree needed.
Run from an unpacked studio archive with Python 3.11 or newer. This pass
only reads the media and checks the time-to-room relationships.
"""
from pathlib import Path
import argparse, csv, json, re, sys, struct, base64, hashlib
from urllib.parse import urlsplit,unquote
from html.parser import HTMLParser
from collections import Counter
R=Path(__file__).resolve().parents[2]
D=R/'delivery'
B=D/'Documentation'
L=B/'Ledger'
from_directory=lambda s: json.loads((B/(s+'.js')).read_text().split('=',1)[1].strip().rstrip(';'))
chapters=list(csv.DictReader((L/'Shots.csv').open(encoding='utf-8-sig')))
timing={h['镜号']:(int(h['首帧含'])-1,int(h['镜内帧数']),h['段落']) for h in chapters}
stats=Counter()
cited=set()
missing=[]
markup={}
def digest(f):
 with f.open('rb') as p:return hashlib.file_digest(p,'sha256').hexdigest()
def tick(k,f):
 zero,last,_=timing[k]
 assert 1<=f<=last,(k,f,last)
 return zero+f-1
class Scan(HTMLParser):
 def __init__(self,path):
  super().__init__()
  self.ids=set();self.links=[]
  self.feed(path.read_text())
 def handle_starttag(self,tag,pairs):
  d=dict(pairs)
  if 'id' in d:
   key=d['id']
   assert key not in self.ids,('repeated id',key)
   self.ids.add(key)
  for key in ('href','poster','src'):
   if d.get(key):self.links.append(d[key])
def locate(h,fragment):
 if fragment in markup[h].ids:return
 if h.name=='index.html':
  shot=re.fullmatch(r'(S\d{2})-(\d{1,4})',fragment)
  if shot:
   tick(shot[1],int(shot[2]));return
  cast=re.fullmatch(r'cast-(\d\d)-([SMPVABCD])',fragment)
  if cast:
   assert 1<=int(cast[1])<=35
   if not draft:assert cast[2] in guide['actors'][int(cast[1])-1]['plate']
   return
 if h.name=='visit.html' and fragment in stations:return
 if h.name=='north.html' and re.fullmatch('F[0-9]+',fragment) and 1<=int(fragment[1:])<=3696:return
 missing.append('missing mark '+str(h.relative_to(R))+'#'+fragment)
def link(base,v):
 u=urlsplit(v)
 if u.scheme or u.netloc:
  assert u.scheme in ('https','http','mailto'),(base,v)
  stats['references']+=1
  return
 t=(base.parent/unquote(u.path)).resolve() if u.path else base
 if not t.is_relative_to(R) or t.relative_to(R).parts[0]=='work':
  raise ValueError((base,v))
 cited.add(t)
 if not t.exists() or t.is_file() and t.stat().st_size<=0:
  missing.append(f'{base.relative_to(R)} -> {v}');return
 stats['links']+=1
 if t in markup and u.fragment:locate(t,unquote(u.fragment))
def flatten(data):
 if type(data) is list:
  for item in data:yield from flatten(item)
 elif type(data) is dict:
  for item in data.values():yield from flatten(item)
 elif isinstance(data,str):yield data
def picture(src,kind=(3840,2160,16)):
 path=D/src
 link(D/'index.html',src)
 if not path.is_file():return
 if path.suffix=='.png':
  with path.open('rb') as f:m=f.read(26)
  assert m[:8]==b'\x89PNG\r\n\x1a\n' and struct.unpack('>IIB',m[16:25])==kind,(path,kind)
 stats['gates']+=1
def gallery(guide):
 assert len(guide['shots'])==len(timing)==26
 assert len(guide['actors'])==35
 assert len(guide['pairs'])==7 and len(guide['skyline'])==2
 for r,k in zip(guide['shots'],timing):
  assert r['id']==k and 24*r['t']==timing[k][0] and 24*r['d']==timing[k][1]
  assert r['desc'].rstrip('。')==timing[k][2].rstrip('。')
  assert r['file']==f'Blender/{k}.blend'
  tick(k,r['f'])
 for row in guide['actors']:
  assert 'T' not in row['plate'] and 'close' not in row
  if row.get('unit'):assert row['plate']['S'].startswith('Documentation/Images/InFrame/')
 for v in flatten(guide):
  if v.startswith(('Documentation/','Blender/','Film/','Cast/','Review/','Stills/','Fleet/')):link(D/'index.html',v)
  assert '../work/' not in v
 for group in ('sets','route','plates','pairs'):
  for row in guide[group]:picture(row['full'],(3840,2160,8 if group in ('sets','route') else 16))
 for x in guide['pairs']:
  t=tick(x['s'],x['frame'])
  picture(x['empty'])
  assert x['empty'].endswith(f"/{x['s']}_{x['frame']:04d}.png")
  assert Path(x['empty']).name==Path(x['full']).name
  assert 0<t<3576
 gallery_ids=from_directory('inframe')
 assert len(gallery_ids)==31 and len({r['key'] for r in gallery_ids})==24
 for t in gallery_ids:
  assert tick(t['shot'],t['f'])==t['zero']
  player=guide['actors'][t['id']-1]
  assert player['id']==t['id'] and player['plate']['S']==t['src'],(t,player['plate']['S'])
  link(D/'index.html',t['src'])
 for r in guide['skyline']:tick(r['id'],r['frame'])
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--draft',action='store_true',help='Report incomplete production links before the final film is conformed.')
 parser.add_argument('--unlisted',action='store_true',help='List cached thumbnails not linked from the guide.')
 o=parser.parse_args()
 draft=o.draft
 stations={x['id']:x for x in from_directory('rooms')}
 assert len(stations)==13
 guide={} if draft else from_directory('index-data')
 for p in D.glob('*.html'):markup[p]=Scan(p)
 for p,scan in markup.items():
  for v in scan.links:link(p,v)
 for p in (R/'README.md',D/'README.md',B/'Notes.md',B/'Credits.md'):
  for name in re.findall(r'\]\(([^)\s]+)\)',p.read_text()):link(p,name)
 for k,r in stations.items():
  locate(D/'index.html',r['feature'])
  for other,*_ in r.get('to',[]):assert other in stations
  link(D/'index.html','Blender/'+r['tag']+'.blend')
  for root in ['Review/Sphere/']+(['Review/Sphere/Studies/'] if r.get('earlier') else []):
   for ext in ('.json','.js','.jpg'):link(D/'visit.html',root+k+ext)
   blob=(D/(root+k+'.js')).read_bytes().split(b'base64,')[1].split(b'"')[0]
   assert base64.b64decode(blob,validate=True)==(D/(root+k+'.jpg')).read_bytes()
 for tag in ('S06','S13'):
  for suffix in ('_AB.mp4','_Space.mp4','_Space.jpg'):link(D/'index.html','Review/Motion/'+tag+suffix)
 tests=from_directory('witness')
 assert len(tests)==18
 for test in tests:
  assert test['first']<=test['sample']<=test['last']
  for ext in ('mp4','jpg'):link(D/'index.html','Review/Motion/'+test['key']+'_AB.'+ext)
 if not draft:
  gallery(guide)
  walk=from_directory('north-data')
  assert not walk.get('trial') and len(walk['shots'])==43 and len(walk['pace'])==3696
  assert walk['sound']==digest(D/'Film/NorthLight.wav')
  for n in walk['shots']:
   for ext in ('png','jpg'):link(D/'north.html',f'Review/Architecture/North/North_{n:04d}.{ext}')
 if o.unlisted:
  for p in sorted((B/'Images').rglob('*')):
   if p.is_file() and p not in cited:print('unlisted',p.relative_to(R))
 for what in sorted(set(missing)):print('missing',what)
 print('Checked',dict(stats),'Distinct local targets',len(cited),'Open',len(missing))
 if not draft and missing:raise SystemExit(1)

