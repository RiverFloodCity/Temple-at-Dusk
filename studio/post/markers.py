"""Verify editorial jump targets in presentation order.
The flat HD and UHD films contain picture and sound only. The review
copy also carries named chapter marks, one at each actual camera cut.
"""
import csv,json,subprocess,sys
from pathlib import Path
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[2]
LEDGER=ROOT/'delivery/Documentation/Ledger'
TRIM=LEDGER/'Chapters.ffmetadata'
def intervals():
 with (ROOT/'studio/shots.csv').open(encoding='utf-8-sig') as f:
  first=0
  for row in csv.DictReader(f):
   n=Fraction(row['seconds'])*24
   if n.denominator!=1:raise ValueError('Not an integral frame count')
   label=row['id']+'   '+row['space']
   yield first,first+int(n),label
   first+=int(n)
def keys():
 # Integer seconds in this edit. Force additional closed-GOP entry points
 # just before the two referenced walks, without adding menu items.
 return ','.join('%.8f'%(n/24) for n,_,title in intervals()
    for n in ([n,n+96] if title[:3] in ('S06','S13') else [n]))
def metadata(target=TRIM):
 out=[';FFMETADATA1']
 for start,end,label in intervals():
  if any(t in label for t in '=;#\\\n'):raise ValueError(label)
  out+=['[CHAPTER]','TIMEBASE=1/24','START='+str(start),'END='+str(end),'title='+label]
 target.parent.mkdir(parents=True,exist_ok=True)
 data='\n'.join(out)+'\n'
 if not target.exists() or target.read_text(encoding='utf-8')!=data:
  tmp=target.with_suffix('.new')
  tmp.write_text(data,encoding='utf-8')
  tmp.replace(target)
 return target
def probe(path,chapters=False,extra=False):
 def fetch(items):
  return json.loads(subprocess.check_output(['ffprobe','-v','error','-of','json']+items+[str(path)]))
 tracks=fetch(['-show_streams','-show_chapters'])
 listing=tracks['chapters']
 points=list(intervals())
 if chapters:
  assert len(listing)==len(points)
  for tag,(start,end,label) in zip(listing,points):
   assert tag['tags']['title']==label,(tag,label)
   for k,t in [('start_time',start),('end_time',end)]:
    assert abs(float(tag[k])-t/24)<.0005,(label,k,tag[k])
 else:assert not listing
 if any(t.get('codec_type')=='subtitle' for t in tracks['streams']):raise ValueError('Unexpected subtitle track')
 pkts=fetch(['-select_streams','v:0','-show_packets','-show_entries','packet=pts_time,flags'])['packets']
 head={int(round(float(z['pts_time'])*24)) for z in pkts if 'K' in z['flags']}
 expected={start for start,_,_ in points}
 if extra:expected.update(round(24*float(q)) for q in keys().split(','))
 diff=sorted(expected-head)
 if diff:raise ValueError('Missing keyframes '+str(diff))
 return dict(required=len(expected),verified=len(expected&head),chapters=len(listing),cuts=len(points))
if __name__=='__main__':
 if '--write' in sys.argv:print(metadata(),keys())
 else:
  for what in ('UHD','HD','TC'):
   dst=ROOT/'delivery'/('Review' if what=='TC' else 'Film')/f'Temple_at_Dusk_{what}.mp4'
   print(what,probe(dst,what=='TC',what!='UHD'))

