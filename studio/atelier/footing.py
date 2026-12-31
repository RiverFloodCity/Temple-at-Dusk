"""Fit the common walk performances to the stone/metal transitions in the hall.
Read evaluated boot geometry out of the libraries; don't bake a second set of rigs."""
import os,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from atelier.repertory import *
from mathutils.bvhtree import BVHTree
from math import hypot

def linkcompany(indexes):
 people={}
 for i in indexes:
  path=company_path(i)
  with db.libraries.load(str(path),link=True,relative=False) as (src,dst):
   names=[tag(i,k) for k in range(5)]
   assert set(names).issubset(set(src.collections)),src.collections
   dst.collections=names
  for k,who in enumerate(dst.collections):
   assert who['Individual']==NAMES[5*i+k],(i,k,who)
   people[5*i+k]=who
 return people

def boots(people):
 s=sc(); s.frame_end=96
 preview=collection('Sole test')
 feet=[]
 for j,co in people.items():
  for ob in co.all_objects:
   if ob.type in ('EMPTY','ARMATURE') or 'Fitted boot' in ob.name:
    preview.objects.link(ob)
   if 'Fitted boot' in ob.name:
    feet.append((j,ob,np.empty((len(ob.data.vertices),3),'f')))
 assert len(feet)==2*len(people),len(feet)
 tracings={j:[] for j in people}
 for f in range(1,97):
  s.frame_set(f);dg=b.context.evaluated_depsgraph_get()
  sample={j:[] for j in people}
  for j,boot,v in feet:
   ob=boot.evaluated_get(dg)
   ob.data.vertices.foreach_get('co',v.ravel())
   m=np.array(ob.matrix_world)
   xyz=v@m[:3,:3].T+m[:3,3]
   xyz=xyz[xyz[:,2]<.0111]
   if not xyz.size:continue
   sample[j].append(xyz)
  for j in people:
   if not sample[j]:raise RuntimeError(('No support',NAMES[j],f))
   xyz=np.concatenate(sample[j])
   assert abs(xyz[:,2].min())<.000025,(NAMES[j],f,xyz[:,2].min())
   tracings[j].append(xyz)
  if f%24==0:print('CONTACT',len(people),f,flush=True)
 db.collections.remove(preview)
 for j,t in tracings.items():
  k=np.array([v[:,2].min() for v in t])
  print('SUPPORT',NAMES[j],np.round(np.min(k)*1e3,4),np.round(np.max(k)*1e3,4),'mm')
 return tracings

def inlay():
 b.context.view_layer.update()
 slab=next(o for o in sc().objects if o.name.startswith('Polished brass and porphyry'))
 m=slab.matrix_world.inverted()
 tree=BVHTree.FromObject(slab,b.context.evaluated_depsgraph_get())
 def lift(p,traces):
  c=cos(p.r);s=sin(p.r)
  heights=[]
  for frame in traces:
   h=0.
   for x,y,z in frame:
    if z+h>.0103:continue
    xy=(p.x+c*x-s*y,p.y+s*x+c*y,.022)
    hit=tree.ray_cast(m@V(xy),(0,0,-1),.025)[0]
    if hit and hit.z-z>h:h=hit.z-z
   heights.append(round(float(h),5))
  return heights
 return lift

def set_elevation(o,heights):
 # The inset rosettes are shallow. Ease small changes of support over a 3-frame window.
 smooth=np.convolve(np.pad(heights,1,mode='edge'),(.18,.64,.18),'valid')
 assert max(smooth)<.017 and min(smooth)>-.0001
 if np.ptp(smooth)<.00018:
  o.location.z=float(smooth.mean());return 0
 i=0
 for j,h in enumerate(smooth):
  if j!=0 and j!=len(smooth)-1 and abs(h-smooth[j-1])<.000003 and abs(h-smooth[j+1])<.000003:continue
  o.location.z=h;o.keyframe_insert(data_path='location',index=2,frame=j+1);i+=1
 linear_keys(o)
 return i
if __name__=='__main__':
 b.ops.wm.read_factory_settings(use_empty=True)
 indexes=list(map(int,sys.argv[sys.argv.index('--')+1].split(',')))
 boots(linkcompany(indexes))
