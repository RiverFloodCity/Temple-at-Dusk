"""User's decisions. Paths are relative to Conform; no edits in either source tree."""
import csv,re,json,os,sys,runpy
from pathlib import Path
root=Path(__file__).resolve().parents[1]
assert root==Path.cwd()
codes="S01 S02 S24 J10 S03 S05 S06 S07 J28 J34 J36 S10 S11 S12 S13 S14 J50 S23 S15 J49 S17 J46 S26 S21 J53 J54 S22".split()
order=[k for k in codes if k!='J36']
picks=dict(zip("J10 J28 J34 J36 J46 J49 J50 J53 J54".split(),[50,139,168,177,226,242,249,265,270]))
def frames(t):
 t=t.replace('.',':').split(':')
 if len(t)==3:return round(((float(t[0])*60+float(t[1]))+int(t[2])/1000.)*24)
 return ((int(t[0])*60+int(t[1]))*60+int(t[2]))*24+int(t[3])
def read(p):return list(csv.DictReader(Path(p).open(encoding='utf-8-sig')))
one={i['镜号']:i for i in read('../delivery/Documentation/Ledger/Shots.csv')}
two={i['编号']:i for i in read('../Journey/cut/slate.csv')}
v2={i['镜号']:i for i in read('../Journey/cut/Scenes.csv')}
os.chdir(root.parent/'Journey')
try:book={r['id']:r for r in runpy.run_path('plans/slate.py')['rows']}
finally:os.chdir(root)
assert set(one)-set(order)==set("S04 S08 S09 S25 S16 S18 S19 S20".split())
assert set(order)-set(one)==set(picks)-{'J36'} and len(set(order))==len(order)==26
def name(k):
 return 'C%02d'%(codes.index(k)+1)
def shot(k):
 if k in one:
  d=one[k];f=frames(d['入点']);n=int(d['镜内帧数'])
  assert f==int(d['首帧含'])-1
  return dict(num=name(k),key=k,label='议事厅垂直俯拍' if k=='S17'else d['空间'],camera=d['相机'],file='../delivery/Blender/'+k+'.blend',off=f,frames=n,scene=k)
 d=two[k];f=frames(d['入点']);n=frames(d['出点'])-f
 assert [z['编号']for z in two.values() if frames(z['入点'])<=picks[k]*24<frames(z['出点'])]==[k]
 assert n==book[k]['sec']*24
 return dict(num=name(k),key=k,label={'J10':'正门与入口长桥','J28':'档案馆上层视角','J34':'训练厅建筑外景','J36':'训练厅高位俯拍','J46':'议事塔外部近景','J49':'议事厅内部俯视','J50':'议事塔与周围塔群','J53':'夜间停机坪','J54':'圣殿整体夜景'}[k],camera=v2[k]['摄影机'],file='../Journey/scenes/'+v2[k]['文件'],off=f,frames=n,scene=book[k]['scene'])
shots={k:shot(k) for k in order}
def tc(n):return '%02d:%02d:%02d:%02d'%(n//86400,n//1440%60,n//24%60,n%24)
if __name__=='__main__':
 print('source',sum(s['frames'] for s in shots.values())/24)
 for k,r in shots.items():print(r['num'],k,r['label'],tc(r['off']),r['frames'],r['camera'])

