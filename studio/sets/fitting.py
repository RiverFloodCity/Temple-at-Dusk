"""Neutral fitting stage for character continuity."""
from lib.finish import *
from cast.rig import *
def build(args):
 names=args.variant.split('+')
 if names[0]=='main':names=['Maela']
 co=collection("Fittings • unit two")
 for i,name in enumerate(names):
  x=(i-(len(names)-1)*.5)*1.06
  p=name.split(':')
  a=Actor(p[0],co,(x,0,0),-12 if i%2==0 else 18,suit=p[1] if len(p)>1 else None,lod=0)
  H=a.H
  a.pose(1,head=(1,-1,7),gaze=(1,2),chest=(-1,1,-2))
  a.pose(60,head=(1,-1,9),gaze=(-1,3),chest=(-1,1,-3),express={'blink':0.,'smile':.2,'brow':.12})
  a.pose(95,head=(0,1,19),gaze=(0,-4),chest=(1,0,0),express={'blink':1,'smile':.02})
  a.pose(120,head=(1,0,33),gaze=(0,4),chest=(0,0,1),express={'blink':0,'part':.6})
 if len(names)>1:height=1.75
 else:height=H
 w=db.worlds.new('Casting stage');w.use_nodes=True;sc().world=w
 w.node_tree.nodes.get('Background').inputs[0].default_value=c4('#c0d9f4')
 w.node_tree.nodes.get('Background').inputs[1].default_value=.185
 light('Five o’clock | warm key',(-3,-2.7,4.4),'AREA',365,'#ffd4a6',co,(0,0,1.48),2.1)
 light('Toward west • silk',(3.2,-1.5,2.14),'AREA',146,'#a7caf3',co,(0,0,1.48),1.7,2)
 light('Rim',(.86,1.51,3.3),'AREA',410,'#ffc380',co,(0,0,1.54),1.56)
 light('Catch',(-1.,-3.1,1.74),'AREA',28,'#ffe8cc',co,(0,0,1.67),.68,.21)
 ground=surface('Seamless stage','#4d5761',.42,0,tex='smooth_concrete_floor',repeat=4,bump=.001)
 block('Floor',(0,0,-.125),(32,38,.25),ground,co)
 block('Wall',(0,3.8,3),(32,.3,7),ground,co)
 cam('wide',(0,-max(7.41,len(names)*2.29),1.01),(0,0,.937),65,co)
 cam('hands',(.51,-1.42,.82),(0,-.1,.932),60,co)
 cam('back',(.44,2.58,1.68),(0,0,height-.27),81,co)
 cam('profile',(1.76,-.88,height-.11),(0,-.06,height-.154),83,co)
 cam('chest',(.06,-2.336,height-.196),(0,-.05,height-.346),57,co)
 cam('face',(.18,-1.47,height-.104),(0,-.089,height-.135),84,co)
 if len(names)>1:sc().camera=db.objects['wide']
