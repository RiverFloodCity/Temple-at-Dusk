from lib.masonry import *
from cast.passage import *
def build(a):
 co=collection('The encounter   /   fitting')
 h=House();p=duet(co)
 touching(p,a.variant)
 block('Ground',(0,0,-.103),(50,40,.206),h.slate,co)
 block('Wall',(0,3.57,3.281),(55,.189,6.572),h.basalt,co)
 world_fill('#86a5e3',.146)
 panel(co,'Gold',(-3.2,-1.844,2.127),(0,0,1.27),1.157,2.26,101,'#ffc486')
 panel(co,'Blue',(1.85,-2.163,2.084),(0,0,1.53),1.815,2.18,116,'#c4d4ff')
 panel(co,'Hair',(.516,1.279,2.303),(0,0,1.34),.967,1.009,163,'#ffc89d')
 cam('Knuckles',(-.127,-1.011,1.05),(0,-.221,.964),52,co)
 cam('Expression',(.03,-2.433,1.697),(0.,-.02,1.541),59,co)
 cam('Hands',(-.129,-1.903,1.161),(0.,-.221,1.018),65,co)
 cam('Close',(.041,-2.473,1.308),(.0,.0,1.291),47,co)
 cam('Entire',(-.04,-3.493,1.194),(0,.0,1.002),34,co)
