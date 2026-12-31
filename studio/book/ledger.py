"""Generate the delivery credits from staged files and Blender's measured inventories."""
import csv,hashlib,json,re,os
from pathlib import Path
from collections import defaultdict
ROOT=Path(__file__).resolve().parents[2]
os.chdir(ROOT)
D=Path('delivery')
A=Path('work/audit/atlas')
DOC=D/'Documentation'
L=DOC/'Ledger'
L.mkdir(parents=True,exist_ok=True)
def read(f):return json.loads(Path(f).read_text('utf8'))
def digest(p):
 h=hashlib.sha256()
 with Path(p).open('rb') as f:
  while block:=f.read(1<<20):h.update(block)
 return h.hexdigest()
def table(name,keys,rows):
 with (L/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f)
  w.writerow(keys.split())
  for row in rows:
   assert len(row)==len(keys.split()),(name,len(row))
   w.writerow(["'"+v if isinstance(v,str) and v[:1] in ('=','+','-','@') else v for v in row])
def cc(code):
 code=code.lower().replace('cc-','')
 if code=='cc0':return 'https://creativecommons.org/publicdomain/zero/1.0/'
 return 'https://creativecommons.org/licenses/'+code[::-1].replace('-','/',1)[::-1]+'/'
names='尤达 欧比旺·克诺比 安纳金·天行者 阿索卡·塔诺 基·阿迪·芒迪 普洛·孔 基特·菲斯托 卢米娜拉·昂杜利 莎克·缇 乔卡斯塔·纽 梅斯·温杜 艾拉·塞库拉 卡尔·凯斯提斯 欧比旺／指挥官甲 安纳金／指挥官甲 圣殿守卫 绝地学徒 绝地武士 绝地领事 幼徒 朝圣者 巴丽丝·奥菲 格罗古 辛·德拉利格 甲板技师 共和国军官 雷克斯 科迪 第501军团 克隆人士兵 R2-D2 R4-P17 C-3PO 训练遥控球 帕德梅·阿米达拉'.split()
views={'A':'正面','B':'四分之三','C':'侧后','D':'背面','V':'全身','P':'服装'}
adopt={
 1:'改制头、耳、手和足，重算表面与绑定',
 14:'光剑握柄、头尾控制线和外形依据',
 **{i:'指挥官装甲分件，适体重排、修形、重建材质及运动关系' for i in [*range(17,46),47]},
 **{i:'守卫长柄武器，组合、缩放、重做表面' for i in range(53,58)},
 67:'改制头部，重新配色与表情',
 97:'提取八组网格，焊接和重排，恢复传感器、视窗与独立转轴，重做表面',
}
EDIT={
 'S01':'一架 T-6 穿过西侧航道。暮色已经爬上斜墙，五座塔尖还在阳光里。',
 'S02':'沿屋面低飞，塔脚的机房和检修道渐渐露出来。',
 'S24':'穿梭机收起双翼，停在北坪。有人沿舷梯登机，一队白甲向门廊走去。',
 'S03':'沿主阶仰看两尊守护者。雕像之间，一线冷光直通高厅。',
 'S04':'从门廊向外望，两名守卫让开了通往城市的路。',
 'S05':'穿过柱列的幼徒与刚返航的队伍，在高厅的日轮前交错。',
 'S06':'侧窗的光斜穿过柱脚。走到岔口，三个人分开了。',
 'S07':'穿过暖色的门框，成排的蓝色藏卷一直延伸到穹顶下面。',
 'S08':'抬头越过查询台，远处的铜环正围着一团光旋转。',
 'S09':'两排半身像之间，限制区的铜门始终紧闭。',
 'S10':'夕阳穿过训练厅的高窗。训练球分批升起，练习圈里还亮着最后一道蓝光。',
 'S11':'沿练习圈绕到西窗下，一把蓝色光刃熄灭了。',
 'S12':'门扇打开，树庭里的风声渐渐盖过剑声。',
 'S13':'古树根部的石台伸到塔下，散课的师徒经过树影。',
 'S25':'落叶沿着台阶聚在一起，有一片停在了半空。',
 'S14':'百叶窗漏进几线余晖。尤达独自坐在静室中央。',
 'S23':'一架 Eta 级穿梭机飞过议事塔。环窗内，靠近升降门的两把椅子还空着。',
 'S15':'从议事厅回望升降机，门内的暖光落到地纹上。',
 'S16':'环窗外是整座城，十二张红椅围着一枚日轮。',
 'S17':'俯看议事厅。地面的十二道嵌花向外展开，各自指向一把椅子。',
 'S18':'视线降到窗台以下，最远的航灯和近处的椅背排在了一起。',
 'S26':'接待廊的西端通向露台。来访者示意两台机器人在此留步。',
 'S19':'隔着廊柱看过去，接待台上还亮着灯。两个身影在窗边靠近。',
 'S20':'一段栏杆将廊内的灯光和远处的天际线分开。柱边有人停下。',
 'S21':'脚步声渐远，视线越过栏杆，落到已经亮灯的北坪。',
 'S22':'一架 T-6 又从五塔前经过。斜墙暗下来，航道上依然繁忙。'}
def dates():
 rr=list(csv.DictReader(Path('studio/shots.csv').open(encoding='utf-8-sig')))
 assert set(EDIT)=={r['id'] for r in rr}
 for r in rr:r['action']=EDIT[r['id']]
 return rr
def conform():
 import ast
 tree=ast.parse(Path('studio/printshot.py').read_text())
 samples=next(ast.literal_eval(x.value) for x in tree.body if isinstance(x,ast.Assign) and getattr(x.targets[0],'id',None)=='samples')
 def time(f):return '%02d:%02d:%02d:%02d'%(f//86400,f//1440%60,f//24%60,f%24)
 def lens(values):
  return '–'.join(dict.fromkeys(f'{x:g}' for x in values))
 frames=0;rows=[]
 for r in dates():
  s=r['id'];data=read(A/(s+'.json'));o=data['optics']
  n=data['frames'];assert n==int(r['seconds'])*24 and o['fps']==24
  rows.append([len(rows)+1,s,r['space'],time(frames),time(frames+n),frames+1,frames+n,n,o['camera'],lens(o['range']),o['back'],o['aperture'],samples[s],r['action']])
  frames+=n
 assert frames==3576
 table('Shots','顺序 镜号 空间 入点 出点不含 首帧含 末帧含 镜内帧数 相机 焦距毫米 片门宽毫米 光圈 采样上限 段落',rows)
def stages():
 return {r['id']:read(A/(r['id']+'.json')) for r in dates()}
def tab(p):
 return list(csv.reader(p.open(encoding='utf-8-sig'),delimiter='\t'))[1:]
def box(q,d=4):return ' × '.join(str(round(float(x),d)) for x in q)
def photos():
 for row in tab(Path('source/Cast/References/sources.tsv')):
  fn,src,raw,*other=row
  if not fn:continue
  yield (int(fn.split('/')[1][:2]),fn,src,raw)
 for row in tab(Path('source/Cast/Senator/35_Padme_Amidala/sources.tsv')):
  fn,t,src,raw,*other=row
  if fn.lower().endswith(('.jpg','.jpeg','.png','.webp','.avif')):yield (35,'35_Padme_Amidala/'+fn,src,raw)
def source_entries():
 for p in sorted(Path('work/atelier/source').glob('*.json')):
  q=read(p)
  q['stem']=p.stem
  yield q
parts=[
 ('F01','Soft',[4],'inkrose','ahsoka-3d0c82c954b949189a8c6492828f680b','原头部、眼睛、面纹、头饰与头尾。整体调整头身比与颈口。分开控制两侧和后侧头尾在衣领上的滑动，增加眨眼'),
 ('F02','Sky',[3,15],'BenJ12','anakin-skywalker-the-clone-wars-season-7-e13fc6ca3df14bb986a224afdd0ef8af','独立头模，沿用面部、发型、眉眼与高光。调整头身比、视线与材质，为后颈发梢增加衣领接触变形'),
 ('F03','General',[2,14],'ezranbridger','obi-wan-kenobi-clone-wars-version-rigged-290e6f6bf0874bf5b565be050dbe7766','从绑定人物取出眼、须、发、头和眉五组网格。调整头身比、颈根轮廓、眼球转动及胡须与领甲接触'),
 ('F04','Senator',[35],'skullvez','padme-head-2-de9866aa9f7f4468b915d526cef455b6','使用原头模、贴图与表情键。接合颈口，保留兜帽、服装与身体动画')]
def native():
 src=Path('assets/cast/study')
 rows=[]
 for code,label,ids,author,link,note in parts:
  data=read(src/(label+'.json'))
  asset=src/(label+'.blend')
  assert digest(asset)==data['library_sha256']
  path=Path(data['source'])
  if path.exists():assert digest(path)==data['sha256']
  objects=data['parts']
  rows.append([code,' '.join(f'{i:02d}' for i in ids),author,'https://sketchfab.com/3d-models/'+link,'CC BY 4.0',cc('CC-BY-4.0'),path,note,len(objects),sum(p['verts'] for p in objects),sum(p['polygons'] for p in objects),asset,data['sha256'],data['library_sha256']])
 table('HeadLibraries','来件 版号 作者 作品页 许可 许可页 归档路径 采用及改动 原网格数 原顶点数 原多边形数 随片库 来源SHA256 库SHA256',rows)
 return {i:(entry[0],entry[-1]) for entry in parts for i in entry[2]}
def cast():
 heads=native()
 company=read(D/'Cast/Scale/Company.json')
 roles=sorted(A.glob('[0-9][0-9]_*.json'))
 assert len(roles)==len(names)==35
 peaks={int(p.stem[:2]):read(p) for p in roles}
 assets=sorted(source_entries(),key=lambda q:q['idx'])
 refs=list(photos())
 assert [a['idx'] for a in assets]==list(range(1,99))
 table('References','组别 文件 资料页 原图出处',refs)
 guide={13:'冠饰轮廓研究',70:'盔甲剖面与人体比例研究',92:'装甲分区、涂装比例研究',93:'盔甲剖面与比例研究',94:'实测机体比例，另制机身',95:'锥顶版本只作对照',96:'截面尺寸参考，另制关节与表面',98:'本 GLB 用于对照。同一作品的 FBX 版已作为 F04 入片'}
 rows=[]
 for a in assets:
  i=a['idx']
  o=a['objects']
  mesh=[sum(int(b.get(k,0)) for b in o) for k in ['open_edges','multi','loose_edges','zero']]
  rows.append((f'{i:03d}',f"{a['id']:02d}",a['rel'],a['author'],a['origin'],a['rights'],cc(a['rights']),adopt.get(i,guide.get(i,'导入和渲染对照')+'，未移入银幕网格'),len(o),a['verts'],a['tri'],*mesh,len(a['materials']),len(a['images']),len(a['rigs']),len(a['actions']),box(a['span']),str(L/'ImportDetails'/(a['stem']+'.json'))))
 table('Imports','编号 组别 来件 署名 作品页 来件许可 许可链接 去向 网格 顶点 三角面 开边 多面共边 游离边 零面积 材质 图像 骨架 动作 库中包围盒（未定标） 导入记录',rows)
 film=stages()
 rows=[];rundown=[]
 for shot,q in film.items():
  for person in q['roles']:
   j=person['Edition']
   rundown.append((shot,person.get('Role',person.get('Reference','')),j or '',names[j-1] if j else '原创群演／未指定版本',person.get('Wardrobe','')))
 table('StageRoles','镜号 内部名 版号 角色或类型 戏服',rundown)
 for i,q in peaks.items():
  allocation=[s for s,r in film.items() if str(i) in r['casting'] or any(p['Edition']==i for p in r['roles']) or i==34 and 'marksman' in r['variant'].split('+')]
  imported=[b['idx'] for b in assets if b['id']==i]
  used=[f'{n:03d}' for n in imported if n in adopt]
  pieces='、'.join(dict.fromkeys(adopt[n] for n in imported if n in adopt))
  if i in heads:
   code,note=heads[i]
   imported.append(code);used.insert(0,code)
   pieces=note+('。'+pieces if pieces else '')
  if not pieces:pieces='按来件形象重新制作' if i not in (17,18,19,20,21,25,26) else '原创造型与服装'
  m=company[str(i)]
  bbox=m['bounds_m'];covered=round(bbox[1][2]-bbox[0][2],4)
  g=[e for e in read('prep/research/metric_cast.json') if e[0]==i]
  _,h,url=g[0] if g else [i,None,'']
  row=dict(id=i,zh=names[i-1],en=q['casting'].get(str(i),'').split('/')[-1].strip() or Path(q['file']).stem[3:].replace('_',' '),
   stages=allocation,source=imported,adapt=used,method=pieces,refs=sum(x[0]==i for x in refs),nominal=m['nominal_m'],extent=covered,
   canonical=h,url=url,project=q['file'],faces=q['faces'],bones=sum(q['bones'].values()),packed=q['packed'],photos=q['photos'],sha256=q['sha256'])
  rows.append(row)
 table('Players','组别 中文 编辑名 分场登记 照片条目 来件序号 采用序号 处理 标定米 展示全高米 资料尺寸米 尺寸出处 面数 骨骼 文件 SHA256',
 [(f"{r['id']:02d}",r['zh'],r['en'],' '.join(r['stages']) or '资产库',r['refs'],' '.join(map(str,r['source'])),' '.join(r['adapt']),r['method'],r['nominal'],r['extent'],r['canonical'],r['url'],r['faces'],r['bones'],r['project'],r['sha256']) for r in rows])
 (L/'Players.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1))
 print('players',len(rows),'refs',len(refs),'imported',len(assets),'adopted',len(adopt),'shelf only',[r['id'] for r in rows if not r['stages']])
 return rows

ships={
 '01':('01_LAAT-i','侧后停机位。按部队规模使用炮艇，保留关闭的侧舱。','保留两名驾驶员与原船涂装。重配表面反射，补双座曲面舱盖、翼缝、侧门压条、机首金属件和四只矮脚'),
 '02':('02_Delta-7B','北坪的单人战机。另两架在屋顶东北泊位并排待命。','改绘金黄饰带，重做机背中央的导航机器人外壳、座舱锁和三点支架'),
 '03':('03_Delta-7','飞离圣殿的单人战机。','左舷翼根保留一具导航机器人，补红色外壳和光学镜。重绘翼面，重设机轴和航迹。仅停泊展示展开支脚'),
 '05':('05_Nu_Shuttle','近景接送多人，冷却时折起主翼。','切开原机壳，重制气闸、舷梯、座舱风挡、仪表、起落架和折翼根部。按来件两侧轮廓重建两组三联喷口，增设导流片、隔热唇和四个辅助喷口。远处另用封舱型'),
 '06':('06B_T-6_Horizontal','北坪和塔顶西北泊位使用水平翼。垂直翼穿过圣殿前后航道。','两种翼位共用同一套沿前缘和对角线分区的旧漆。补件随机翼转动，校正尾鳍离地距离、飞行轴与三台引擎'),
 '07':('07_Eta_Shuttle','北坪和屋顶东南泊位，立翼停放。另有一艘飞过议事塔。','补舷窗、侧舱、支架、表面接缝与引擎。飞过议事塔时以两侧铰链为轴放下外翼，收起起落架')}
def fleet():
 rows=[]
 for ship in read('source/Temple_Ships/manifest.json')['ships']:
  i=ship['id'][:2]
  for a in ship['models']:
   author=a['source'];status='备查，未采用'
   g='';mission='';dim=''
   if i in ships:
    g,mission,status=ships[i];q=read('work/fleet/'+g+'.json')
    dim=box([r-l for l,r in zip(q['lo'],q['hi'])],3)
    if i=='06':
     g+=' / 06_T-6_Vertical'
     q=read('work/fleet/06_T-6_Vertical.json')
     dim+=' / '+box([r-l for l,r in zip(q['lo'],q['hi'])],3)
   rows.append((ship['id'],a['name'],g,ship['selected_length_m'],dim,mission,status,author.get('title',''),author.get('author',''),author.get('source',''),author.get('license',''),ship.get('technical_reference',''),a['original_triangles'],a['glb'],a['sha256']))
 table('Fleet','编号 机型 采用集合 定标米 来件宽长高米 场面用途 改动 原作 署名 作品页 许可 尺度出处 原三角面 原档 原档SHA256',rows)
 print('fleet',len(rows),'used',sum(bool(r[2]) for r in rows))
def resources():
 film=stages()
 group=defaultdict(list)
 ph={**read('prep/research/polytex.json'),**read('prep/research/polyhdr.json')}
 for shot,info in film.items():
  for fn in info['ext']:
   group[fn].append(shot)
 rows=[]
 for fn in sorted(group):
  if '/haven/' not in fn:continue
  key=max((p for p in ph if Path(fn).name.startswith(p+'_')),key=len)
  q=ph[key]
  rows.append((key,q['name'],' / '.join(q['authors']),'https://polyhaven.com/a/'+key,cc('CC0'),fn,' '.join(group[fn]),digest(fn)))
 table('PolyHaven','条目 作品 作者 作品页 CC0 文件 外链分场 SHA256',rows)
 table('Dependencies','相对于工程根目录 分场 MB SHA256',[(k,' '.join(group[k]),round(Path(k).stat().st_size/1e6,2),digest(k)) for k in sorted(group)])
 print('external',len(group),'Poly Haven',len(set(x[0] for x in rows)))
def fresh():
 # A lab take can change the live acting without a change to cast IDs.
 # Verify bytes before reading the recorded camera or build flags.
 errors=[]
 for root in [D/'Blender',D/'Cast',D/'Fleet',D/'Before']:
  for stage in sorted(root.rglob('*.blend')):
   p=(A/'Before' if root.name=='Before' else A)/(stage.stem+'.json')
   entry=read(p) if p.is_file() else {}
   if (entry.get('file')!=str(stage) or entry.get('bytes')!=stage.stat().st_size
       or entry.get('sha256')!=digest(stage) or entry.get('errors')):
    errors.append(str(stage.relative_to(D)))
 if errors:raise ValueError('Refresh studio/atlas_audit.py for '+', '.join(errors))
def inventory():
 rows=[];variants={}
 for fn in sorted([*A.glob('*.json'),*(A/'Before').glob('*.json')]):
  p=read(fn)
  if not Path(p['file']).exists():continue
  rows.append((p['file'],p['frames'],p['objects'],p['faces'],sum(p['bones'].values()),len(p['ext']),len(p['libraries']),p['bytes'],p['sha256'],' '.join(p['errors'])))
  if fn.parent==A and fn.stem in ['S%02d'%i for i in range(1,27)]:variants[fn.stem]=p['variant']
 table('Files','文件 帧数 对象 基础面数 骨骼 外链图像 引用库 字节 SHA256 注记',rows)
 assert len(variants)==26
 (L/'Variants.json').write_text(json.dumps(variants,indent=1))
 print('inventory',len(rows))
if __name__=='__main__':
 fresh();cast();fleet();resources();inventory();conform()
