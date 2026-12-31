"""Reduce horizontal mesh sections into pen strokes in world coordinates.
Input comes from walkplan.py. World north points up the page. At the
bottom centre of the gate x=0 and y=0. No footprint is inferred behind
the walls illustrated here.
"""
from pathlib import Path
from collections import defaultdict
import sys
import numpy as np
ROOT=Path(__file__).resolve().parents[2]
source=ROOT/'work/audit/sections/north_plan.npz'
atlas=ROOT/'delivery/Documentation/Drawings/NorthPlan.svg'
def simplify(chain,epsilon):
 # Douglas Peucker split for a chain of strokes
 a=np.array(chain,dtype=float)
 keep={0,len(chain)-1};stack=[(0,len(chain)-1)]
 while stack:
  i,j=stack.pop()
  if j-i<=1:continue
  relative=a[i+1:j]-a[i]
  axis=a[j]-a[i]
  proj=np.clip((relative@axis)/max(1.,axis@axis),0.,1.)
  rem=relative-proj[:,None]*axis[None,:]
  d=(rem*rem).sum(axis=1)
  if d.max()<epsilon**2:continue
  k=i+1+int(d.argmax())
  keep.add(k);stack.extend(((i,k),(k,j)))
 return [chain[i] for i in sorted(keep)]
def strokes(paths,minsize=.34,step=.06):
 # A small joint tolerance connects the mitres while retaining the stairs.
 pts=np.rint(paths*np.array([-1.,1.])/step).astype(int)
 graph=defaultdict(set)
 for edge in pts:
  (x,y),(u,v)=edge
  if x==u and y==v:continue
  graph[x,y].add((u,v));graph[u,v].add((x,y))
 out=[]
 for seed in sorted(graph,key=lambda k:len(graph[k])):
  while graph[seed]:
   wire=[seed]
   while True:
    p=wire[-1]
    if not graph[p]:break
    if len(wire)==1:q=min(graph[p])
    else:
     x,y=p[0]-wire[-2][0],p[1]-wire[-2][1]
     def alignment(t):
      u,v=t[0]-p[0],t[1]-p[1]
      return (x*u+y*v)/max(1.,(u*u+v*v)**.5)
     q=max(graph[p],key=lambda t:(alignment(t),t))
    graph[p].remove(q);graph[q].remove(p)
    wire.append(q)
    if q==seed:break
   w=np.asarray(wire,dtype=float)
   if np.max(np.ptp(w,axis=0))*step<minsize:continue
   short=simplify(wire,1.12) if len(wire)>2 else wire
   def u(f):return f'{f*step:.2f}'.rstrip('0').rstrip('.')
   out.append('M'+' '.join(u(x)+','+u(y) for x,y in short))
 return ''.join(out)
def draw():
 data=np.load(source)
 items=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="-145 -235 212 387" fill="none" stroke-linejoin="round" stroke-linecap="round" role="img">','<title>从北侧泊位到档案馆</title>']
 for key,color,thick,alpha,limit in [('high','#6c8592',.33,.5,.38),('toe','#7b8f99',.36,.67,.34),('wall','#b9c6c4',.47,.89,.23)]:
  d=strokes(data[key],minsize=limit)
  print(key,len(data[key]),len(d))
  items.append(f'<path d="{d}" stroke="{color}" opacity="{alpha}" stroke-width="{thick}"/>')
 # Dimensioned tread lines between the cuts. Read the step gauge of
 # sets/north.py directly. Omit the level sections between flights.
 import ast
 constants=ast.parse((ROOT/'studio/sets/north.py').read_text())
 values={n.targets[0].id:ast.literal_eval(n.value) for n in constants.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('Y0','D')}
 origin=values['Y0'];run=values['D']
 lines=''.join(f'M-10.36,{origin+i*run:.3f}h20.72' for i in range(40) if i not in (11,12,13,14,26,27,28,29))
 items.append(f'<path d="{lines}" stroke="#b8c4c2" stroke-width=".24" stroke-opacity=".8"/>')
 items.append('</svg>')
 target=ROOT/'work/trajectory/plan.svg'
 target.write_text('\n'.join(items),encoding='utf-8')
 if '--publish' in sys.argv:atlas.write_bytes(target.read_bytes())
if __name__=='__main__':draw()
