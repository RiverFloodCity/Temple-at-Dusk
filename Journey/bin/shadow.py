"""From the matching empty-camera test, or a new exposure if the set was redressed."""
import runpy,os
from pathlib import Path
root=Path('exposures')
dst=root/'Vacant';dst.mkdir(exist_ok=True)
for r in runpy.run_path('plans/slate.py')['rows']:
 k=r['id']
 if r['live'] and r['scene'] in ['S24','S07','S08']:continue
 source=root/('Atlas' if not r['live'] else ('Extra' if k in ['J46','J50','J56','J51'] else 'Stone'))
 N=int(r['sec']*24)
 for j in sorted(set([*range(0,N,8),N-1])):
  src=source/(k+'_%04d.exr'%j)
  if not (dst/src.name).exists():os.link(src,dst/src.name)
print(len(list(dst.glob('*.exr'))))
