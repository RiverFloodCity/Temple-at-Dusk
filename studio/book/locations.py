"""Chapter names and plate positions for the spherical location book."""
from panorama import *
import sys,csv,math
sys.path.insert(0,str(ROOT/'studio'))
from northline import CONTACTS, STATIONS
captions={
 'lock':('气闸','站在折翼穿梭机的舱门前。舷梯下方是北坪，转身能看到密封门和两侧的检修板。'),
 'bay':('北坪','回望穿梭机，沿着舷梯的栏杆看向舱口。转过身，长桥通往圣殿。'),
 'step':('引桥','沿红色嵌线望向主阶。铜门两侧，持剑的守护者立在柱影里。'),
 'gate':('北门','从柱础仰望门楣，再回头看逆光里的桥面。'),
 'aisle':('中央高厅','穿过门槛后，暖光落在金石镶带上。向西转，蓝光从柱列后面透出来。'),
 'west':('西廊','档案馆在前面。转身可以顺着灯龛，一直望回高厅。'),
 'record':('藏卷厅','近处的金属卡扣将卷盒分层。抬头看，列架上方留出一整层走廊。'),
 'index':('交叉廊','在青铜星象仪旁边，沿拱圈找出几条相交的廊道。'),
 'lesson':('训练厅','站在器械架前回望。天花的日轮、脚下的练习线和学徒们围成的圆互相呼应。'),
 'tree':('树庭','抬头望去，中央塔从树冠后面升起。向左转，越过师徒身后的门槛，可以看见训练厅。'),
 'cell':('静室','坐垫高度的视角。视线从长老身上移开，落在墙面将要退尽的一小块余晖上。'),
 'tower':('议事厅','日轮的图案分别嵌在穹顶与地面上。沿着十二把座椅向两侧看，身后的门通往升降厅。'),
 'blue':('接待廊','走到临空的一侧，窗外的城市刚刚入夜。')
}
# Relative azimuth and elevation to the next visible passage in the photograph.
# These are sight lines along the floor, not straight-line distances through walls.
paths={
 'lock': [('bay',-1,-14)],
 'bay': [('lock',39,-5),('step',161,-4)],
 'step': [('bay',169,-5),('gate',-3,-2)],
 'gate': [('step',-177,-9),('aisle',3,3)],
 'aisle':[('gate',177,-6),('west',2,-5)],
 'west':[('aisle',175,-8),('record',0,-6)],
 'record':[('west',177,-6),('index',-1,-4)],
 'index':[('record',-57,-8)]}
studies={
 'step':('放大正门，两尊守门者之间的横梁遮住了日轮的上半圈。','从台阶下就能看见高厅尽头的整面日轮。对准两尊守门者之间，放大后切换试拍。'),
 'west':('这条走廊只剩冷光。看星象仪正前方的地砖，再切回定稿。','阳光经过高厅，擦过左侧柱脚，在地砖上留下一条斜线。再往前，灯光逐渐变蓝。'),
 'aisle':('顶棚上方的结构挡住了高侧窗。留意日轮上缘的遮挡，再切回定稿。','光从高侧窗落到柱脚和地面。切换到试拍，两版的视角、焦距和曝光相同。'),
 'gate':('门内的暗梁挡住了高厅后半段。对准两面蓝幡之间，放大后切回定稿。','从守门者之间望向高厅，沿着门内一排排亮起的天窗，能看到尽头的拱门。'),
}
def export():
 # Cue to the nearest photograph in the matching part of the walk. The
 # platform panorama looks back at the shuttle from across the apron.
 with (ROOT/'delivery/Documentation/Ledger/NorthLight.csv').open(encoding='utf-8-sig') as f:
  path={int(t['frame']):tuple(float(t[k]) for k in 'xyz') for t in csv.DictReader(f)}
 items=[]
 for key,(title,desc) in captions.items():
  file=TARGET/(key+'.json')
  if not file.exists():continue
  meta=json.loads(file.read_text())
  assert file.with_suffix('.jpg').exists() and file.with_suffix('.js').exists()
  items.append(dict(id=key,label=title,text=desc,tag=meta['name'],frame=meta['frame'],angle=meta['pitch'],width=meta['width']))
  study=TARGET/'Studies'/file.name
  if key in studies and study.is_file():
   a=json.loads(study.read_text())
   for prop in ('name','camera','x','width','frame','vacant','pitch','yaw','ev'):
    assert meta[prop]==a[prop],('Incompatible exposures',key,prop)
   assert study.with_suffix('.jpg').is_file() and study.with_suffix('.js').is_file()
   items[-1].update(earlier=studies[key][0],text=studies[key][1])
  if key in paths:
   def room(n):return next(k for start,_,_,k in reversed(STATIONS) if n>=start)
   choices=[(math.dist(path[n],meta['x']),n) for n in CONTACTS if room(n)==key and (key!='bay' or n>=209)]
   distance,cue=min(choices)
   items[-1].update(cue=cue,offset=round(distance,1))
 # One representative view of the same space or its nearest threshold.
 gates=dict(lock=(24,53),bay=(24,132),step=(3,94),gate=(4,68),aisle=(5,89),
            west=(7,16),record=(7,102),index=(8,74),lesson=(11,70),
            tree=(13,116),cell=(14,68),tower=(17,71),blue=(20,104))
 with (ROOT/'studio/shots.csv').open(encoding='utf-8-sig') as f:
  durations={a['id']:int(a['seconds'])*24 for a in csv.DictReader(f)}
 for row in items:
  sid,f=gates[row['id']]
  shot=f'S{sid:02}'
  assert 0<f<=durations[shot]
  row.update(feature=f'{shot}-{f:04}')
 ids={r['id'] for r in items}
 for r in items:
  r['to']=[v for v in paths.get(r['id'],[]) if v[0] in ids]
 print('SPHERES',len(items),[(e['id'],e['width']) for e in items])
 (ROOT/'delivery/Documentation/rooms.js').write_text('window.PLACES='+json.dumps(items,ensure_ascii=False)+';\n')
if __name__=='__main__':export()
