"""Civil air routes west of the north landing. Three depths, opposite
traffic, constant separation in metres and a very slight gradient into
the district. Only the passage out of the shuttle sees the three lanes.
Use after assembling Procession, or after assembling North Light.
"""
import sys, argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sets.transit import Air,ships,flight
from lib.masonry import *

# x at fixed easting, height at y=0, grade, signed metres per second,
# minimum and maximum headway in metres, conspicuity and scale of traffic.
roads=[
 (-701.,112.2,.034,59.,122.,238.,.573),
 (-1313.,155.,-.052,-91.,83.,181.,.738),
 (-2157.,388.26,.034,132.,132.,278.,.836)]
class Haze(Air):
 def apply(self,m,k=1.):
  # Existing linked materials may carry their own aerial perspective.
  # Keep every node in the source file untouched.
  if m.users or m.library:
   m=m.copy()
   m.name='Western lane • '+m.name
  return super().apply(m,k)
def link(s,detail='cross'):
 assert detail in ('cross','thin','horizon')
 assert not s.get('Western lanes')
 air=Haze(144.4,4.12,'peach',.0,.000517,.707)
 craft=ships(air)
 co=collection('25   /   Southbound and local traffic')
 count=0
 centre=242 if s.frame_end==3696 else 155
 footprints=[]
 for row,(x,z,k,v,mn,mx,span) in enumerate(roads):
  if detail=='thin' and row==2:continue
  if detail=='horizon' and row==0:continue
  G=random.Random(92188+row)
  earlier,later=(-(centre-1)/24.,(s.frame_end-centre)/24.)
  y=-540.-abs(v)*7.5
  seq=0
  while y<(.718 if row==1 else .872)*abs(x)+abs(v)*8.25:
   y+=G.uniform(mn,mx)
   seq+=1
   types=[[0,0,0,1,2,2,3],[0,0,1,1,2,2,3,4],[0,1,2,3,4,4]][row]
   what=G.choice(types)
   scale=span*G.triangular(.656,1.249,.942)
   if row==0 and what==1:scale*=.811
   xx=x+G.uniform(-2.56,2.56)
   dz=G.uniform(-1.33,1.33)
   incl=G.uniform(-5.5,5.5)
   if (detail=='thin' and seq%4==1) or (detail=='horizon' and row==2 and seq%4==1):continue
   start=y+v*earlier;end=y+v*later
   def way(val):return (xx,val,z+dz+k*val)
   obj=flight(co,craft[what],'Line %d • carriage %02d'%(row+1,seq),
                 way(start),way(end),scale,incl)
   obj['Order']=row+1
   obj['Local origin']=way(y)
   obj['Grade']=k
   obj['m/s']=v
   footprints.append([row,seq,y,scale,what,*way(start),*way(end)])
   count+=1
 s['Western lanes']=detail
 print('Three grades',count,'vehicles',detail,centre,'of',s.frame_end,flush=True)
 return footprints
if __name__=='__main__':
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument('src',type=Path)
 a.add_argument('out',type=Path)
 a.add_argument('--stream',default='cross',choices=['cross','thin','horizon'])
 a.add_argument('--sisters',action='store_true')
 args=a.parse_args(sys.argv[sys.argv.index('--')+1:])
 src=args.src.resolve()
 dst=args.out.resolve()
 if dst.exists():raise FileExistsError(dst)
 assert src.is_file() and src.suffix==dst.suffix=='.blend'
 b.ops.wm.open_mainfile(filepath=str(src),use_scripts=False,load_ui=False)
 b.context.preferences.filepaths.save_version=0
 s=sc()
 assert 'Below the north walk' in s
 log=link(s,args.stream)
 s.frame_set(s.frame_current)
 dst.parent.mkdir(exist_ok=True,parents=True)
 b.ops.wm.save_as_mainfile(filepath=str(dst),compress=True,relative_remap=not args.sisters)
 print('Wings',dst.name,len(log),flush=True)
