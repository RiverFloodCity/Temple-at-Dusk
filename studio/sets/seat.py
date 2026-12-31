from lib.thrones import *
from cast.bench import *
def build(a):
 co=collection('Cushion, hand and soles')
 h=House();finishes(h)
 name=a.variant.split('-')[0]
 i=CIRCLE.index(name)
 member=Actor(name,co,form='chair',lod=0)
 chair(h,co,i,(0,0,0),0,name)
 q=seated(member,i)
 member.pose(1,**q)
 print(name,member.anchors,flush=True)
 block('Floor',(0,0,-.16),(30,30,.32),h.tile,co)
 block('Wall',(0,3.8,3),(32,.3,7),h.basalt,co)
 world_fill('#d5e3ff',.26)
 panel(co,'Gold',(-3.7,-1.,1.64),(0,0,.83),1.137,2.4,194,'#ffcc8d')
 panel(co,'Blue',(1.45,-2.17,1.94),(0,0,1.14),2.118,2.48,61,'#dbeaff')
 panel(co,'Hair',(-.65,1.69,3.476),(0,0,.949),1.27,.888,184,'#ffbe81')
 cam('Profile',(2.975,.1,.91),(0.,-.13,.671),39,co)
 cam('Expression',(.446,-1.324,1.389),(0.,-.079,1.338),54,co)
 cam('Grip',(-1.21,-.817,.878),(-.29,-.245,.704),83,co)
 cam('Knees',(-.496,-2.217,1.272),(0.,-.2,.656),59,co)
 cam('Rear',(.744,2.759,1.252),(0.,.1,.731),35,co)
 cam('Port',(-1.52,-2.81,1.326),(0,-.106,.704),38,co)

