from lib.finish import *
from cast.props import *
def studio(co):
 w=db.worlds.new('Rehearsal stage');sc().world=w
 w.node_tree.nodes.get('Background').inputs[0].default_value=c4('#7c98ad')
 w.node_tree.nodes.get('Background').inputs[1].default_value=.21
 light('Clerestory',(-3,-2.4,4.1),'AREA',236,'#ffcc93',co,(0,0,1.21),2.2)
 light('Bounce',(3.2,-1.4,1.56),'AREA',91,'#cedafa',co,(0,0,1.34),1.3,2)
 light('Edge',(.73,1.86,3.7),'AREA',486,'#ffbf7c',co,(0,0,1.4),1.81)
 floor=surface('Rehearsal grout','#514536',.353,0,tex='smooth_concrete_floor',repeat=5,bump=.00041)
 block('Floor',(0,0,-.125),(34,26,.25),floor,co)
 block('Wall',(0,3.8,3),(34,.3,7),floor,co)
def build(args):
 co=collection('Camera rehearsals')
 studio(co)
 name=args.variant if args.variant!='main' else 'Kei'
 A=Actor(name,co,prop='pike' if name in ('Bari','Kesen') else 'blue')
 H=A.H
 p=V((-.073,-.26,.665))*H
 if A.suit=='vigil':p=V((-.203,-.13,.638))*H
 ax=V((-.6,-.27,.78)) if A.child else Z
 q=hold(A,p,ax,forward=(-.21,-1,.05),other=-.056*H if A.child else 0,forward2=(-.53,-1,0))
 A.pose(1,head=(6,2,-27),gaze=(3,-4),express=dict(smile=.04),**q)
 print('Wrist miss (mm)',{s:(A.anchors[s]-V(u['at'])).length*1000 for s,u in q['arms'].items()})
 cam('wide',(0,-4.31*H,.56*H),(0,0,.535*H),76,co)
 cam('angle',(-.59*H,-1.78*H,.838*H),(0,-.09*H,.812*H),64,co)
 cam('left',p+V((.44,-.19,.17))*H,p-.024*H*Z,62,co)
 cam('end',p+V((.04,-.51,.046))*H,p-.024*H*Z,62,co)
 cam('right',p+V((-.464,-.158,.148))*H,p-.024*H*Z,62,co)

