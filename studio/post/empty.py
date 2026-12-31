"""Same 3D room at the same instant, with the live performance removed.
These optional stills only appear on the offline comparison page. See --help."""
from pathlib import Path
import os,sys,hashlib,json,subprocess,argparse,shutil
from cut import ROOT,grade,cvsave,cv,np,photo
BOOK=[
 ('S24',132,'北坪','归队','先看机腹下的光，再沿着舷梯找出两条相反的动线。技师面向舱门，归来的队伍朝门廊走。'),
 ('S06',101,'高厅','过廊','侧窗的光斜切过柱脚。小队刚走到这道光里，学徒就要转向另一条路。'),
 ('S08',74,'档案馆','星图','查询台背后，铜环围着一团光缓缓转动。两侧蓝色的藏卷一直排到上层回廊。'),
 ('S11',70,'训练厅','落在地上的光','夕阳把窗框的长影投在练习场上。从幼徒手里斜伸出去的，还有一道短得多的蓝光。'),
 ('S13',116,'树庭','风过树下','看种植池边的窄台阶。孩子们从树下经过，金色的叶子一直落到石板上。'),
 ('S17',71,'议事塔','十二席','日轮四周，十二组枝叶纹向外展开。看与升降门相邻的两把空椅。'),
 ('S20',104,'接待廊','柱间','远处的城市被分成几扇竖长的画面。两人停在同一对廊柱之间，另一边仍有人值班。')]
W=ROOT/'work'/'rooms'
D=ROOT/'delivery'
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def approved(s):
 # On the edit machine, and in a fresh unpack of the published Studio, respectively.
 stamp=ROOT/'work/audit'/(s+'.json')
 if stamp.is_file():return json.loads(stamp.read_bytes())['sha256']
 import csv
 with (D/'Documentation/Ledger/Files.csv').open(encoding='utf-8-sig') as fp:
  return next(e['SHA256'] for e in csv.DictReader(fp) if e['文件']==f'delivery/Blender/{s}.blend')
def photograph(s,f,mode,cpu=False):
 preview=mode=='study'
 out=W/('practice' if preview else 'vacant')
 out.mkdir(exist_ok=True,parents=True)
 tag=f'{s}_{f:04d}'
 exr=out/(tag+'.exr');rec=out/(tag+'.json')
 plan=dict(s=s,f=f,model=sha(D/'Blender'/(s+'.blend')),pixels=768 if preview else 3840)
 assert plan['model']==approved(s)
 if rec.exists():assert json.loads(rec.read_bytes())==plan
 elif not exr.exists():rec.write_text(json.dumps(plan)+'\n')
 else:raise ValueError(tag)
 if not exr.is_file() and mode in ['render','study']:
  cmd=[ROOT/'studio/render',s,'--load','--batch','--vacant','-w',str(plan['pixels']),'-f',str(f),'--format','exr','-o',out]
  if cpu or preview:cmd.append('--cpu')
  if preview:cmd.extend(['-s','12'])
  else:cmd.extend(['-s','88','--noise-target','.02','--minimum','10'])
  rc=subprocess.run(cmd,cwd=ROOT).returncode
  if rc:raise SystemExit(rc)
 if mode=='render':return
 if preview:
  x=grade(s,f,'daily',negative=exr,dimensions=(768,432))
  cvsave(out/(tag+'.png'),np.rint(x[:,:,::-1]*255).astype('uint8'))
  return
 target=out/(tag+'.png')
 if not target.is_file():photo(s,f,target,negative=exr)
 if mode=='publish':
  dest=D/'Review/Architecture/Rooms'/target.name
  dest.parent.mkdir(parents=True,exist_ok=True)
  if not dest.exists():shutil.copy2(target,dest)
  assert sha(dest)==sha(target)
  main=D/'Stills'/target.name
  assert main.exists() and sha(dest)!=sha(main)
  return dict(**plan,room=sha(dest),film=sha(main))
if __name__=='__main__':
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument('mode',choices=['study','render','print','publish'])
 a.add_argument('--cpu',action='store_true',help='Use Cycles on CPU for a full-size exposure.')
 a.add_argument('shots',nargs='*')
 opt=a.parse_args()
 if set(opt.shots)-{v[0] for v in BOOK}:a.error('No comparison at that station')
 notes=[]
 for s,f,*_ in BOOK:
  if not opt.shots or s in opt.shots:notes.append(photograph(s,f,opt.mode,opt.cpu))
 if opt.mode=='publish':
  assert not opt.shots and len(notes)==len(BOOK)
  (D/'Documentation/Ledger/Rooms.json').write_text(json.dumps(notes,indent=1,ensure_ascii=False)+'\n')

