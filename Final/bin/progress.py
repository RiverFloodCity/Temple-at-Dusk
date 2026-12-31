from mapcut import *
from collections import Counter,defaultdict
import statistics,shutil
from datetime import datetime
found=Counter(p.name[:3] for p in Path('frames').glob('C??_????.exr'))
dur=defaultdict(list)
for q,t in re.findall('^FRAME (C[0-9]{2}) [0-9]+ ([0-9.]+)',Path('log/Capture.log').read_text(),re.M):dur[q].append(float(t))
todo=0;ready=0;etc=0
for k in order:
 q=name(k);n=shots[k]['frames']
 v=statistics.median(dur[q][-16:]) if dur[q] else 15
 if n>found[q]:
  if found[q]:print(q,k,found[q],'/',n,'seconds per frame',round(v,2),'left in shot',round(v*(n-found[q])/60,1),'min')
  todo+=(n-found[q])*v
 else:ready+=1
print(datetime.now().isoformat(timespec='seconds'),'frames',sum(found.values()),'/ 3612','shots',ready,'prints',len(list(Path('reels').glob('C??.json'))),'free GiB',shutil.disk_usage('.').free>>30)

