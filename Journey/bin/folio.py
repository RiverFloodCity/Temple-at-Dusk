"""Still frames from the same EXRs as the moving preview. Local HTML, no web dependencies."""
from show import *
from pathlib import Path
import json,csv,sys
from collections import defaultdict
root=Path('preview')
g=root/'stills';g.mkdir(exist_ok=True)
shots=rowset('slate')
ledger=[];l=0
ready='--complete' in sys.argv
for id,r in shots.items():
 n=int(r['sec']*24)
 u={'J01':.53,'J02':.74,'J10':.77,'J11':.67,'J13':.43,'J17':.84,'J20':.6,'J25':.81,'J33':.72,'J34':.24,'J38':.36,'J42':.554,'J44':.36,'J52':.99,'J53':.89,'J54':.68,'J56':.611}.get(id,.5)
 j=min(n-1,round((n-1)*u/8)*8)
 tag=id+'_%04d.exr'%j
 src=Path('exposures/Atlas')/tag
 x=picture(src,r,j)
 def save(path,im):cv.imwrite(str(g/path),im,[cv.IMWRITE_JPEG_QUALITY,95])
 save(id+'.jpg',x)
 y=Path('exposures/Vacant')/tag
 if r['live']:
  if ready:assert y.exists(),str(y)
  if y.exists():save(id+'b.jpg',picture(y,r,j))
 if id=='J02':save('Dawn.jpg',x)
 suffix='Zenith' if id=='J05' else 'Scale' if r['live'] else 'Stone'
 ledger.append(dict(id=id,title=r['label'],lens=r['mm'],move=r['move'],kind=r['scale'],start=l/24.,sec=r['sec'],act=r['chapter'].split()[0],chapter=r['chapter'].split()[-1],scene=r['scene']+'_'+suffix,people=r['role'],cast=r['live'] and y.exists(),frame=j))
 l+=n
template=Path('art/Screen.html').read_text()
(root/'Review.html').write_text(template.replace('/*LEDGER*/',json.dumps(ledger,ensure_ascii=False,separators=(',',':'))))
with open('cut/Scenes.csv','w',encoding='utf-8-sig')as f:
 w=csv.writer(f);w.writerow(['片中顺序','镜号','文件','摄影机','建筑内容','秒'])
 for index,r in enumerate(ledger,1):w.writerow([index,r['id'],r['scene']+'.blend','Camera  /  '+r['id'],r['title'],r['sec']])
print(len(ledger),l,sum(r['cast'] for r in ledger),'pairs',flush=True)
