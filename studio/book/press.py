"""Make the offline field guide. Run with the studio Python once the final conform is complete."""
import ast,sys,shutil
from ledger import *
from PIL import Image
I=DOC/'Images'
S=D/'Review'/'Architecture'
for t in S,I, S/'Passage',S/'Survey':t.mkdir(exist_ok=True,parents=True)
def url(p):return str(p.relative_to(D))
def stage(p):
 if p.exists():return url(p)
 missing.append(str(p));return ''
def small(p,w,stem=None):
 if not p.is_file():return ''
 dst=I/((stem or p.stem)+'.jpg')
 if not dst.exists() or dst.stat().st_mtime<p.stat().st_mtime:
  with Image.open(p) as a:
   a.thumbnail((w,w*2),Image.Resampling.LANCZOS)
   a.convert('RGB').save(dst,quality=91,subsampling=0,progressive=True,optimize=True)
 return url(dst)
def filecopy(p,dst):
 if not p.is_file():return False
 if not dst.exists() or p.stat().st_mtime>dst.stat().st_mtime:shutil.copy2(p,dst)
 return True
def entries(file,which):
 src=ast.parse(Path(f'studio/post/{file}.py').read_text())
 env={}
 for n in src.body:
  if isinstance(n,ast.Assign) and any(isinstance(e,ast.Name) and e.id in ('NAME',which) for e in n.targets):
   class Resolve(ast.NodeTransformer):
    def visit_Name(self,n):return ast.Constant(value=env[n.id])
   val=ast.literal_eval(Resolve().visit(n.value))
   env[n.targets[0].id]=val
 return env[which]
def angles():
 cards=[]
 for s,t,l,f,ev,arch,n in entries('angles','VIEWS'):
  name=f'{s}_{t}_{f:04d}.png';src=Path('work/preview/survey')/name;p=S/'Survey'/name
  if not filecopy(src,p):
   missing.append(str(src));continue
  cards.append(dict(id=s,frame=f,cam=l,full=url(p),small=small(p,572),label=n))
 return cards
def walk():
 cards=[]
 for t,c,f,ev,n in entries('spine','SPINE'):
  name=f'S03_{t}_{f:04d}.png';src=Path('work/preview/route')/name;p=S/'Passage'/name
  if not filecopy(src,p):
   missing.append(str(src));continue
  cards.append(dict(id='Procession',frame=f,cam=c,full=url(p),small=small(p,572,'walk_'+t),label=n))
 return cards
def hangar():
 cards=[];pair=[]
 dock=D/'Review'/'Fleet';dock.mkdir(exist_ok=True)
 captions=[
  'Nu 级 · 返航舱门与登船梯','T-6 · 水平停泊','LAAT/i · 双座驾驶舱',
  'Delta-7B · 中置导航机器人','Delta-7 · 翼根导航机器人','Eta 级 · 折翼停泊',
  'T-6 · 转翼巡航','Eta 级 · 外翼放下']
 for i,label in enumerate(captions):
  f=i*24+1
  src=Path(f'work/preview/berth/S24_flightbook_{f:04d}.png');p=dock/f'NorthPier_{f:04d}.png'
  if not filecopy(src,p):
   missing.append(str(src));continue
  cards.append(dict(id='NorthPier',frame=f,full=url(p),small=small(p,806),label=label))
 deck=dock/'FlightDeck.png'
 if deck.is_file():
  cards.append(dict(id='FlightDeck',frame=1,full=url(deck),small=small(deck,1008),label='北坪总览 · 八种配置同尺投影'))
 else:missing.append(str(deck))
 for i,(a,b,t,u) in enumerate((
  ('versions/spring/survey/S24_opposite_0161.png','survey/S24_opposite_0161.png','原先的侧门接驳机','折翼 Nu 级 · 正面接送'),
  ('preview/berth/S24_registerB_0025.png','berth/S24_flightbook_0025.png','T-6 · 初绘翼面','T-6 · 前缘分色与翼肋'),
  ('preview/berth/S24_registerB_0073.png','berth/S24_flightbook_0073.png','Delta-7B · 初次装配','Delta-7B · 导航机器人与起落架'),
  ('preview/berth/S24_registerE_0049.png','berth/S24_flightbook_0049.png','LAAT/i · 驾驶舱原貌','LAAT/i · 舱盖、护圈与短支脚'),
  ('versions/bays/insignia/front/S24_nose_0176.png','survey/S24_nose_0176.png','Nu 级 · 舱口接缝初稿','Nu 级 · 倒角检修盖与拉手'),
  ('versions/bays/thermal/front/S24_engine_0176.png','survey/S24_engine_0176.png','Nu 级 · 尾部圆喷口试装','Nu 级 · 双组三联导流片与隔热衬套'))):
  src=Path('work')/a;p=dock/f'Test_{i+1}.png'
  u0=Path('work/preview')/b
  if not filecopy(src,p) or not u0.is_file():
   missing.append(str(u0) if not u0.is_file() else str(src));continue
  k=next(x for x in cards if x['frame']==int(u0.stem[-4:])) if b.startswith('berth/') else next(x for x in angles() if x['full'].endswith(u0.name))
  pair.extend([dict(label=t,full=url(p),small=small(p,806)),dict(label=u,full=k['full'],small=small(D/k['full'],806,'after_'+str(i+1)))])
 return cards,pair
def illustrated(strict=False):
 rows=read(L/'Players.json')
 # Every feature picture is the entire display gate of the principal cut.
 # Fittings use a different set of cameras and have no movie time stamp.
 path=L/'InFrame.json'
 released=path.is_file()
 if strict:assert released
 if released:
  sign=read(path)
  sources=sign['projected']
  assert sources==read('work/audit/locations/points.json')
 else:sources=read('work/audit/locations/points.json')
 cards={m['id']:m for m in sources}
 assert len(cards)==len(sources)==31
 for r in rows:
  i=r['id']
  r.pop('photos')
  r['project']=url(Path(r['project']))
  r['plate']={k:stage(D/'Cast/Plates'/f'{i:02d}_{k}.png') for k in 'PABCDV'}
  r['thumb']=small(D/r['plate']['P'],256)
  if i not in cards:
   assert not r['stages']
   continue
  c=cards[i];s=c['shot'];f=c['f'];tag=f'{s}_{f:04d}'
  assert s in r['stages'] and c['file']==read(A/(s+'.json'))['sha256']
  if released:
   path=I/'InFrame'/(tag+'.jpg')
   assert digest(path)==sign['frames'][tag]['sha256']
   r['plate']['S']=stage(path)
  else:r['plate']['S']='../work/preview/contact/'+tag+'.jpg'
  r['unit']=dict(s=s,frame=f,lens=round(c['lens'],2),fstop=round(c['aperture'],2))
 return rows
def companion(rows):
 # The library-only costumes have a double portrait and a reverse angle.
 # They have no timecode to seek to, and never enter "unit only".
 for a,b,name,title,where in [(17,24,'Lesson','下课后的那句话','训练厅'),(19,21,'Arrival','问路','接待廊')]:
  out=D/'Cast/Companion'
  root=L/'Companion'
  if not (root/(name+'.json')).exists():continue
  meta=read(root/(name+'.json'))
  shot=meta['shot']
  assert not meta['feature'] and set(map(int,meta['wardrobe']))=={a,b}
  saved=read(L/'CompanionStages.json')[name]
  assert saved['photographed_from']==meta['location_sha256'] and saved['room']==shot
  assert saved['feature']==read(A/(shot+'.json'))['sha256']
  assert saved['study']==digest(out/(name+'_Studies.blend'))
  wide=out/(name+'.png')
  assert hashlib.sha256(wide.read_bytes()).hexdigest()==meta['sha256']
  for i,j in ((a,b),(b,a)):
   row=rows[i-1]
   assert not row.get('unit') and not row['stages']
   single=out/f'{i:02d}.png'
   card=read(root/f'{i:02d}.json')
   assert hashlib.sha256(single.read_bytes()).hexdigest()==card['sha256']
   assert not card['feature'] and card['pair']==name and card['location_sha256']==meta['location_sha256']
   assert card['wardrobe']==meta['wardrobe']
   row['plate']['M']=stage(single)
   row['rehearsal']=dict(full=stage(wide),title=title,room=where,other=j)
   model=out/(name+'_Studies.blend')
   row['rehearsal']['file']=stage(model)
def storyboard(players):
 # Internal editorial choice of thumbnail. The final frame numbers remain in Blender units.
 frames=[96,74,79,55,85,103,133,93,84,73,70,74,114,59,78,58,117,74,101,84,77,116,78,5,57,43]
 t=0;z=[]
 for n,r in enumerate(dates()):
  s=r['id'];f=frames[int(s[1:])-1];d=int(r['seconds'])
  p=Path('work/preview/contact')/f'{s}_{f:04d}.jpg'
  if not p.exists():missing.append(str(p))
  else:filecopy(p,I/(s+'.jpg'))
  z.append(dict(id=s,t=t,f=f,d=d,seconds=t,title=r['space'],desc=r['action'].rstrip('。')+'。',cast=[q['id'] for q in players if s in q['stages']],small=url(I/(s+'.jpg')) if p.exists() else '',file=stage(D/'Blender'/(s+'.blend'))))
  t+=d
 assert t==149
 return z
def library():
 cards=[]
 for p in sorted((D/'Stills').glob('S*.png')):
  shot=p.stem[:3]
  if p.stem=='S01_0096':small(p,2064,'dusk')
  cards.append(dict(id=shot,full=url(p),small=small(p,683,'print_'+p.stem),label=next(x['space'] for x in dates() if x['id']==shot),frame=int(p.stem.split('_')[-1])))
 return cards
def extras():
 return [{'full':url(p),'small':small(p,950,'s_'+p.stem),'label':'列队 '+p.stem[-2:]} for p in sorted((D/'Cast/Scale').glob('Company*.png'))]+[{'full':url(p),'small':small(p,668,'e_'+p.stem),'label':'高厅群演 '+p.stem.split('_')[1]} for p in sorted((D/'Cast/Company').glob('Hall*.png'))]
def rooms(strict=False):
 result=[]
 title=entries('empty','BOOK')
 release=L/'Rooms.json'
 ready=release.is_file()
 if strict:assert ready
 if ready:
  ledger={(a['s'],a['f']):a for a in read(release)}
  assert len(ledger)==len(title)==7
 for s,f,where,label,note in title:
  tag=f'{s}_{f:04d}'
  if ready:
   main=D/'Stills'/(tag+'.png')
   vacant=S/'Rooms'/main.name
   a=ledger[s,f]
   assert a['pixels']==3840 and read(A/(s+'.json'))['sha256']==a['model']
   assert digest(main)==a['film'] and digest(vacant)==a['room']
   assert a['film']!=a['room']
   wide=small(main,2144,'scene_'+tag)
   clean=small(vacant,2144,'room_'+tag)
   full=url(main);empty=url(vacant)
  else:
   # Non-delivery proof only. A complete book always requires the 4K pair.
   wide=full='../work/preview/contact/'+tag+'.jpg'
   clean=empty='../work/rooms/practice/'+tag+'.png'
  result.append(dict(s=s,frame=f,where=where,title=label,note=note,
                     clean=clean,wide=wide,full=full,empty=empty))
 return result
def skyline(strict=False):
 from dissolve import comparison
 items=comparison(strict)
 for item in items:
  p=D/'Stills'/(item['id']+'_%04d.png'%item['frame'])
  if not p.is_file():
   if strict:missing.append(str(p))
   return []
  item.update(full=url(p),image=small(p,2432,'veil_'+p.stem))
 return items
def press(strict=False):
 global missing
 missing=[]
 p=illustrated(strict)
 companion(p)
 q=dict(actors=p,shots=storyboard(p),sets=angles(),route=walk(),plates=library(),extras=extras())
 q['ships'],q['trials']=hangar()
 q['pairs']=rooms(strict)
 q['skyline']=skyline(strict)
 if missing:print('open items',len(missing),missing[:2])
 if strict:assert not missing,missing
 print({k:len(v) for k,v in q.items()})
 if strict:assert '../work/' not in json.dumps(q)
 file=DOC/'index-data.js' if strict else Path('work/preview/index-layout.js')
 file.write_text('window.DUSK='+json.dumps(q,ensure_ascii=False,separators=(',',':'))+';\n','utf8')
if __name__=='__main__':press('--final' in sys.argv)

