"""The heavily travelled centre of the north ashlar stair.
Dimensions use the actual courses of the steps, in metres. No camera
coordinates. Keep the smooth, honed stone where the broad landings return.
"""
from lib.finish import *

def well(treads,amount=.86,depth=.0014):
 from sets.north import Y0,D,RISE
 names=('tea limestone','buff sandstone','agate • frost','wagon • jasper','wagon • ivoried')
 count=0
 for i,m in enumerate(treads.data.materials):
  if m.name.split('Masonry • ')[-1] not in names:continue
  q=m.copy();q.name='Nave steps • '+m.name.split('Masonry • ')[-1]
  g=Graph(q.node_tree,False)
  bs=next(k for k in g.ns if k.type=='BSDF_PRINCIPLED')
  out=next(k for k in g.ns if k.type=='OUTPUT_MATERIAL')
  base,gloss,normal=[bs.inputs[n].links[0].from_socket for n in ('Base Color','Roughness','Normal')]
  p=g.node('TexCoord','The first flight').outputs['Object']
  x,y,z=g.xyz(p)
  ab=lambda k:g.val('ABSOLUTE',k)
  product=g.mul
  frac=lambda k:g.val('FRACT',k)
  # Distances to the joints, the lip and the foot of the riser.
  ax=ab(x)
  strip=g.mul(1.152,ab(g.add(frac(g.madd(x,1/1.152,.5)),-.5)))
  rise=g.madd(frac(g.madd(z,-1/RISE,.004/RISE)),RISE,-.004)
  tread=g.madd(frac(g.madd(y,1/D,(-Y0+.027)/D)),D,-.027)
  window=product(g.map(ax,9.5,10.37,1,0),g.map(y,Y0-.081,Y0-.02,0,amount))
  # The same marks return across a flight, with much longer trails
  # on vertical stone where the rain runs down from the bronze.
  friable=g.noise(p,49,3,.664,.268)
  streak=g.noise(g.vec('MULTIPLY',p,(17.83,8.21,2.14)),1.,4,.526,.189)
  grain=g.noise(g.vec('MULTIPLY',p,(4.27,6.6,9.32)),1.,4,.635,.227)
  steps=g.map(streak,.284,.693,.31,.917)
  noise=g.add(g.madd(grain,.061,-.0305),g.madd(friable,.024,-.012))
  # An infrequent brighter replacement, for a ferrule or a split stop.
  u=g.val('FLOOR',g.mul(x,1/1.152))
  v=g.val('FLOOR',g.madd(y,1/D,(-Y0+.024)/D))
  recut=g.wire(g.node('TexWhiteNoise','Cut to measure'),g.combine(u,v,.418))
  repair=g.map(recut,.927,.954,0.,1.)
  edge=g.add(strip,noise)
  joint=g.map(edge,.0,.051,1.,0.)
  veil=g.map(edge,.013,.146,1.,0.)
  back=g.map(g.add(tread,noise),.346,.443,0,1)
  drip=g.map(g.add(rise,noise),.106,.145,0,1)
  # Dark, short recess behind the projecting lip, with mineral deposits
  # following the underside. Allow sun on the exposed, well used edge.
  lower=g.add(rise,g.madd(noise,.527,-.0415))
  recess=g.map(ab(lower),.0,.021,1.,0.)
  front=g.map(tread,-.018,-.001,0,1)
  lip=g.map(g.add(rise,g.mul(.493,noise)),.001,.032,1.,0.)
  route=g.map(g.add(ax,grain),2.4,7.,1.,.12)
  spur=g.map(g.add(tread,noise),-.01,.112,1.,0.)
  rub=product(route,lip,spur,g.map(friable,.247,.568,.12,1))
  patina=product(window,
    g.add(product(joint,.41),product(veil,steps,.179),product(back,.207),
          product(drip,steps,.374),product(front,recess,.465)),
    g.madd(repair,-.49,1.),cl=True)
  pits=g.map(g.add(friable,g.mul(grain,.192)),.416,.294,0,1)
  chip=product(g.add(rub,joint,g.mul(veil,.407),.123),pits)
  tone=g.add(1.,product(window,g.add(g.mul(rub,.229),g.mul(repair,.067),
                   g.mul(chip,-.564),g.madd(grain,.142,-.071))),
                   g.mul(patina,-.73))
  # The metal hardpoints below the nose leave a narrow greenish residue.
  end=ab(g.add(ax,-1.723))
  close=g.map(end,.517,.592,1,0)
  runs=g.map(ab(g.add(edge,-.055)),.002,.031,1.,0.)
  contact=product(window,close,steps,runs,g.map(rise,.07,.114,0.,.274))
  col=g.mix(g.tint(base,tone),'#414f47',contact)
  rough=g.add(gloss,product(window,g.add(g.mul(rub,-.132),g.mul(chip,.05))),g.mul(patina,.178))
  height=product(window,g.add(g.mul(recess,-.61),g.mul(chip,-1.46),g.mul(joint,-.538),g.mul(rub,-.16)))
  g.set(bs,'Normal',g.bump(height,depth,.674,normal))
  g.set(bs,'Base Color',col)
  g.set(bs,'Roughness',rough)
  g.set(bs,'Coat Roughness',rough)
  g.arrange(out)
  treads.data.materials[i]=q
  count+=1
 assert count==5,count


def lip(g,h,m,x,y,z,k,j):
 """A continuous course, with let-in replacement stones on the worn side.
 Short diagonal scarfs are cut all the way through the leading strip. The
 outer face of the little repair can be dressed back by a few millimetres.
 No piece rises above the walking surface.
 """
 left=x-.5735;right=x+.5735;top=z-.0005;low=top-.041
 rng=random.Random(731*k+j*487+61)
 first={(1,-1),(5,3),(6,-2),(7,0),(8,-3),(8,2),(10,-2),
        (16,-1),(17,-4),(18,1),(20,3),(21,0),(23,2),
        (24,-3),(25,0),(31,1),(32,-2),(34,-3),(35,2),(37,-1),(38,0)}
 if (k,j) in first or (abs(x)>4.4 and rng.random()<.037):
  c=rng.uniform(-.328,.319)+x
  e=rng.uniform(.098,.217)
  a,b=c-e,c+e
  dx=rng.uniform(.012,.029)
  # Thin lime-filled seam and an older stone on each side.
  old=h.dune if rng.random()<.38 else m
  patch=h.pale if rng.random()<.68 and old!=h.pale else h.cha
  returns=.038-rng.uniform(.0015,.0057)
  g.extrude([(left,low),(a-dx,low),(a,top),(left,top)],y-.0195,.035,old)
  g.extrude([(b+dx,low),(right,low),(right,top),(b,top)],y-.0195,.035,m)
  g.extrude([(a-dx+.004,low+.0005),(b+dx-.004,low+.0005),(b-.004,top-.0001),(a+.004,top-.0001)],
            y+.0155-returns,returns,patch)
  return
 if j not in (-7,6) and rng.random()<.197:
  # Roll only a short section of the sandstone at either end.
  c=x+rng.uniform(-.361,.361)
  scale=rng.uniform(.079,.212)
  span=rng.uniform(.005,.012)
  path=[(left,low),(right,low),(right,top),(c+scale,top),
        (c+.43*scale,top-.61*span),(c,top-span),
        (c-.54*scale,top-.42*span),(c-scale,top),(left,top)]
  g.extrude(path,y-.0195,.035,m)
 else:
  g.block((x,y-.002,z-.021),(1.147,.035,.041),m)

