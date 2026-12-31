from mapcut import *
from collections import defaultdict
import statistics,time,shutil
rates=defaultdict(list)
for g in ('Tests','Crop','Proxy*','Retake*'):
 for file in sorted(Path('log').glob(g+'.log')):
  for k,x in re.findall('^FRAME (C[0-9]{2}) [0-9]+ ([0-9.]+)',file.read_text(),re.M):rates[k].append(float(x))
left=0;done=0;count=0;total=0;allshots=[]
for k in order:
 ident=name(k)
 n=shots[k]['frames'];j=len(list(Path('frames').glob(ident+'_????.exr')))
 rate=statistics.median(rates[ident][-22:]) if rates[ident]else 1.5
 left+=(n-j)*rate
 count+=j;total+=n
 if j==n:done+=1
 if j>2+n//16 or '--table'in sys.argv:allshots.append([k,j,n,round(rate,2)])
print('takes',done,'frames',count,'of',total,'est',round(left/60,2),'minutes left; free',int(shutil.disk_usage('.').free/2**30),'GiB')
print(allshots if '--table' in sys.argv else [q for q in allshots if q[1]!=q[2]])

