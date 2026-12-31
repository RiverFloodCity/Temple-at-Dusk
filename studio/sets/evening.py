"""The façade wash is turned on by lift circuit. Each tube has a separate luminaire and reflector."""
from lib.masonry import *

def bell(t,a):
 co=collection('16   /   Blue hour • circuit indicators')
 g=Batch('Grazers and troughs',co)
 power=.352 if 'fiery' in a.variant else .193 if 'vesper' in a.variant else .113
 def aimed(loc,to,wt,angle,sz,k,colour):
  q=light('Votive flood • %02d'%k,loc,'SPOT',wt*power,colour,co,to,sz)
  q.data.spot_size=rad(angle);q.data.spot_blend=.879;q.visible_glossy=True
  stamp=7+k*12.186
  for f,v in [(1,0.),(stamp,.0),(stamp+8,.19),(stamp+18,.811),(stamp+38,1.),(192,1.)]:
   key(q.data,'energy',f,v*wt*power)
  return q
 for i in range(4):
  r=rot(i*pi/2)
  with g.xf(r=i*pi/2):
   for s in [-1,1]:
    for j,(x,y,tilt,en,colour) in enumerate([(117.,-518.5,225.,894000,'#ffd19a'),(201.,-518.,289.,712000,'#a8dbff'),(267.,-518.5,218.,809000,'#ffcb8c'),(381.,-517.,196.,472000,'#ffd9ad')]):
     k=(1,0,1,3)[j]+(s+1)//2
     z=134.25
     main=V((s*x,y,z));aim=V((s*x,-495+(tilt-130)*144/274.,tilt))
     # A broad beam shapes the taper from a service step on the ledge.
     pt=V((s*x,y,132.287))+(aim-main).normalized()*3.31
     aimed(r@pt,r@aim,en,28 if j==1 else 36,1.232,k,colour)
     g.block((s*x,y,130.234),(10.98,6.541,2.38),t.copper)
     g.block((s*x,y,131.468),(11.16,6.822,.42),t.rail)
     for side in [-1,1]:
      g.block((s*x+side*4.,y,z-2.66),(1.4,4.461,1.33),t.ash)
      g.block((s*x+side*4.,y,z-1.83),(1.2,3.85,.38),t.bronze)
     with g.xf((s*x,y,132.287),V((0,0,1)).rotation_difference((aim-main).normalized())):
      g.cyl((0,0,0),1.857,2.871,t.ash,16,False,2.539)
      g.cyl((0,0,1.37),2.611,.258,t.bronze,16)
      g.cyl((0,0,1.513),2.206,.315,t.nite if j==1 else t.panes,16)
    for j,dx in enumerate([34.83,44.68]):
     aimed(r@V((s*dx,-546.,144.)),r@V((s*dx,-531.,272.)),2981400.,21.,1.372,j+4,'#ffba72' if j else '#a5b6ff')
    g.block((s*41,-546.48,140.887),(15.6,7.33,1.61),t.copper)
    g.block((s*41,-546.19,141.87),(13.49,4.549,.611),t.bronze)
    g.block((s*41,-546.19,142.4),(10.86,3.9,.86),t.panes)
 g.finish()
 for j,(x,y) in enumerate([(0,0),(-147,-147),(147,-147),(-147,147),(147,147)]):
  for k in ((3,6,9,11) if j else (5,9,11,13,16)):
   angle=tau*k/(12 if j else 18)
   dx,dy=cos(angle),sin(angle)
   r=21. if j else 34.51
   p=(x+dx*(r+11.),y+dy*(r+11.),456.)
   to=(x+dx*r*.842,y+dy*r*.842,523.)
   aimed(p,to,6900000. if j else 7190000.,17,1.163,5+(j%2==0) if j else 7,'#ffd3a3')

