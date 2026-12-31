"""Link only identical source takes shot with the same design and timebase."""
from pathlib import Path
import runpy,os,sys
def load(k):return {r['id']:r for r in runpy.run_path('plans/'+k+'.py')['rows']}
base=Path('exposures')
assert Path.cwd().name=='Journey'
book,roll=sys.argv[1:3]
target=base/roll;target.mkdir(exist_ok=True)
a=load(book)
ref={k:load(k) for k in ['rail','arc']}
def same(x,y):
 ignored={'ev','v','live','label','sketch','role','move','chapter','scale','design'}
 def norm(r):return {k:v for k,v in r.items() if k not in ignored}
 return norm(x)==norm(y) and x.get('design',1)==y.get('design',1)
total=0
for k,r in a.items():
 for sub,doc in ([('Life','arc')] if r['live'] else [('Extra','arc'),('Stone','rail')]):
  if k not in ref[doc] or not same(r,ref[doc][k]):continue
  frames=list((base/sub).glob(k+'_????.exr'))
  if not frames:continue
  for e in frames:
   dest=target/e.name
   if not dest.exists():os.link(e,dest)
  total+=len(frames)
  break
 else:print(k,end=' ')
print(' missing,',total,'existing exposures')

