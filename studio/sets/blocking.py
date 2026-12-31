from cast.motion import *
from sets.performance import studio
def build(args):
 co=collection('Movement tests')
 studio(co)
 name=args.variant if args.variant!='main' else 'Eran'
 a=Actor(name,co,(0,1.59,0),0,lod=1)
 H=a.H
 walk(a,phase=1,stop=81,ease=12)
 for k,(p,to,lens) in enumerate([((3.2,-3.5,1.13),(0,0,.965),50),((4.54,.36,.95),(0,0,.961),47),((2.7,-.18,.46),(0,0,.344),72),((.28,-5.45,.95),(0,0,.97),56)]):
  c=cam(['turn','side','feet','front'][k],p,to,lens,co)
  for f in list(range(1,121,5))+[120]:
   root=a.steps(f)['root']
   key(c,'location',f,V(p)+root)
 sc().camera=db.objects['turn']

