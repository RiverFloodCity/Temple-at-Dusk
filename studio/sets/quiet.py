from lib.masonry import *
from cast.seated import *
def build(a):
 co=collection('14  /  Artist • rest and relaxation')
 h=House()
 s=Actor('Ruen',co,(0,0,0),0,form='lotus',lod=0)
 meditation(s)
 cushion(co,'Rest',(0,-.163,0),fabric('5f3829','jacquard'),fabric('daa961','braid'))
 ground=surface('Seamless stage','#4d5761',.42,0,tex='smooth_concrete_floor',repeat=4,bump=.001)
 block('Floor',(0,0,-.125),(32,38,.25),ground,co)
 block('Wall',(0,3.8,3),(32,.3,7),ground,co)
 w=db.worlds.new('Test stage');w.use_nodes=True;sc().world=w
 w.node_tree.nodes.get('Background').inputs[0].default_value=c4('#c0d9f4')
 w.node_tree.nodes.get('Background').inputs[1].default_value=.185
 panel(co,'Gold',(-3.7,-1.,1.64),(0,0,.83),1.137,2.4,194,'#ffcc8d')
 panel(co,'Blue',(1.45,-2.17,1.94),(0,0,1.14),2.118,2.48,61,'#dbeaff')
 panel(co,'Hair',(-.65,1.69,3.476),(0,0,.949),1.27,.888,184,'#ffbe81')
 cam('Profile',(2.975,.72,.91),(0.,-.13,.671),49,co)
 cam('Expression',(.446,-1.324,1.079),(0.,-.199,1.005),76,co)
 cam('Lotus',(-.586,-1.767,1.072),(0.,-.232,.373),59,co)
 cam('Gentle',(-1.853,-3.211,1.063),(0.,-.17,.667),53,co)

