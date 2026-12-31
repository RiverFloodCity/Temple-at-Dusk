from collections import Counter,defaultdict
from pathlib import Path
import runpy, sys, math, re, statistics, time
ex=Path('exposures')/'Atlas'
rows=runpy.run_path("plans/slate.py")["rows"]
times=defaultdict(list)
for f in Path('log').glob('Proxy24*.log'):
 for k,t in re.findall(r'^FRAME (J\d\d)_\d+.exr ([0-9.]+)',f.read_text(),re.M):times[k].append(float(t))
default={'S01':.553,'S02':.78,'S03':.5,'S05':.472,'S07':.222,'S08':.29,'S10':.31,'S13':.532,'S14':.246,'S17':.359,'S21':.384,'S23':1.69,'S24':.44,'S22':.63,'NorthLight':1.5}
live={'S03':1.84,'S05':1.964,'S07':.644,'S08':.667,'S10':1.41,'S13':1.59,'S15':1.89,'S17':3.05,'S20':1.16,'S23':2.33,'S24':2.19,'S25':1.207}
done=[];summary=Counter();partial=[];left=0
for r in rows:
 k=r['id'];N=round(r['sec']*24)
 files=list(ex.glob(k+'_????.exr'))
 j=len(files)
 cost=(live if r['live'] else default)[r['scene']]
 if len(times[k])>6:cost=statistics.median(times[k][-12:])
 left+=(N-j)*cost
 if j==N:done.append(k)
 elif j>1+math.ceil(N/8):partial.append((k,j,N))
 summary['frames']+=j;summary['total']+=N
print(len(done),'takes',summary['frames'],'/',summary['total'],'est',int(left/60),'min left',partial)
print(' '.join(done) if len(sys.argv)>1 else '')

