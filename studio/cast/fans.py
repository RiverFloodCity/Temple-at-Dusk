"""Free-standing nacre fins. No human likeness or existing creature is used as reference."""
from lib.finish import *
from cast.rig import *
from mathutils.bvhtree import BVHTree
def pigment(a,g,tex,diff):
 v=g.node('Attribute',attribute_name='dermis').outputs['Vector']
 x,y,z=g.xyz(v)
 x=g.val('ABSOLUTE',x)
 sea=a.name=='Ilu'
 lum=g.wire(g.node('RGBToBW'),tex.outputs[0])
 # Dorsal pigmentation: fluted markings descend over the malar arches.
 tissue=g.tint((.129,.47,.554) if sea else (.758,.362,.168),g.madd(lum,1.4,.02))
 s=g.mix(diff,tissue,.846 if sea else .824)
 rough=g.noise(v,39,4,.521,.661)
 field=g.add(z,g.mul(.614,x),g.mul(.241,y),g.madd(rough,.008,-.004))
 f=g.mul(g.map(field,.039,.091,.0,.84),g.map(z,.133,.101,0,1))
 c=g.tint('#144b58' if sea else '#642c1b',g.madd(rough,.58,.714))
 s=g.mix(s,c,f)
 trace=g.add(z,g.mul(.181,y),g.mul(-.481,x),g.mul(.0039,g.noise(v,108,2,.72)))
 side=g.mul(g.map(x,.022,.033,0,1),g.map(z,.009,.026,1,0))
 irid=g.mul(g.map(g.val('COSINE',g.mul(trace,995)),.332,.903,0,1),side,g.map(z,-.014,.001,0,1),g.map(y,-.026,-.049,0,1))
 s=g.mix(s,'#93c4b3' if sea else '#ffcc74',g.mul(.411,irid))
 freck=g.noise(v,311,3,.471)
 return g.mix(s,'#0d4355' if sea else '#45160e',g.map(freck,.644,.797,0,.478))
def fan(a,head):
 H=a.H;P=a.j0('head');sea=a.name=='Ilu'
 # Roots derived from intersections with the actor's cranium.
 tree=BVHTree.FromPolygons([v.co for v in head.data.vertices],[list(f.vertices) for f in head.data.polygons])
 def scalp(t,z,xm=0):
  side=V((sin(t),-cos(t),0));q=P+Z*z*H
  pt,normal,ii,d=tree.ray_cast(q+side*.161*H,-side,.17*H)
  return (pt if pt is not None else q+side*.029*H)+side*xm*H
 tone=surface('Ilu • deep opal' if sea else 'Thenn • striated horn','#327382' if sea else '#8b5242',.317,.089,repeat=.061,bump=.000122,grain=.52,Subsurface_Weight=.064,Subsurface_Scale=.00118,Coat_Weight=.14)
 ivory=surface('Ilu • pearl' if sea else 'Thenn • chalcedony','#a8ded2' if sea else '#deb68b',.306,.274,repeat=.062,bump=.00012,grain=.335,Coat_Weight=.197)
 edge=surface('Ilu • peacock' if sea else 'Thenn • film','#1a3f48' if sea else '#3f2224',.419,.131,repeat=.038,bump=.00021,grain=.439)
 dew=mat('Gem • amber','#c69a58',.196,.463,Coat_Weight=.21)
 line=mat('Gold • hammered','#ecc58b',.262,.798)
 g=a.group('Pinna • fluted rays')
 laminate=not sea and 'horn' in sc().get('Variant','').split('+')
 streams=[]
 if laminate:
  from cast.lamella import horn as keratin
  tone=keratin('Thenn • flame horn','#914e38')
  ivory=keratin('Thenn • pale horn','#d8b287',True)
 def horn(points,w,t,edges,si,dims,grad,roughness=1.):
  centers=[P+p*H for p in bez(*points,n=37)]
  rows=[]
  for j,p in enumerate(centers):
   u=j/(len(centers)-1)
   tangent=(centers[min(j+1,len(centers)-1)]-centers[max(0,j-1)]).normalized()
   b=tangent.cross(V((si,.032,.211))).normalized()
   c=b.cross(tangent).normalized()
   radius=w*H*float(np.interp(u,dims,grad))
   row=[]
   for k in range(30):
    ang=k*tau/30
    f=1.+roughness*(.035*cos(8*ang+u*7)+.106*cos(3*ang+u*1.7)+.017*sin(71*u))
    row.append(p+(c*cos(ang)*t+b*sin(ang))*f*radius)
   rows.append(row)
  collars=[tone]*36
  for j,l,m in edges:
   for k in range(j,l):collars[k]=m
  if laminate:streams.append((len(g.v),len(rows),len(rows[0])))
  g.rows(rows,collars,cap=True,sm=True)
  if a.lod>=2:return
  for i in (1,4,8,13,18,24,27):
   p=[row[i] for row in rows[2:-3]]
   g.rope(p,[.00013+(.00077 if i==1 else .00055)*sin(pi*(j+.74)/len(p)) for j in range(len(p))],ivory if i==1 else edge,5)
  for j,l,m in edges:
   if m==line:
    g.rope(rows[j],.0011,line,7,loop=True);g.rope(rows[l-1],.00084,line,7,loop=True)
  return rows
 if sea:
  for s in (-1,1):
   # Narrow fins and a curling auditory shield.
   for i in range(5):
    q=i/4
    p=[(.031*s,-.017+.008*q,.041-.036*q),(.052*s,.021,.089-.063*q),((.071-.005*q)*s,.061+.036*q,.117-.072*q),((.052+.006*q)*s,.108+.033*q,.112-.092*q)]
    horn(p,.0217,.572,[(12,15,edge),(15,16,ivory),(19+i,20+i,line),(26+i,27+i,edge),(29+i,36,ivory)],s,[0,.14,.347,.66,.939,1],[.56,.87,1,.661,.18,.015])
   q=[(.037*s,-.023,.005),(.073*s,-.007,.032),(.066*s,.048,.014),(.059*s,.031,-.007)]
   horn(q,.024,.476,[(5,9,edge),(14,15,ivory),(17,18,line),(22,25,line),(25,36,ivory)],s,[0,.33,.66,.92,1],[.68,1.,.477,.201,.022])
   for j in range(8):
    v=j/7;pt=scalp(s*(.521+.516*v),.033+.012*v+.006*cos(v*3),.00055)
    g.oval(pt,H*(.00151-.00069*v),ivory if j%3 else dew,10,6)
  # Head crest and irregular pearl-like cells
  for i in range(3):
   t=(i-1)*.48
   pts=[scalp(t+sin(k*2.4)*.036,.041+.045*k/8,.00078) for k in range(9)]
   for k,pt in enumerate(pts):
    if k%2!=0 and i==1:g.oval(pt,.00241,dew,13,7)
    else:g.oval(pt,.002,ivory,13,7)
 else:
  # Older speaker: fanlike shield extending well behind the ears, ridged dorsal lamellae.
  for s in (-1,1):
   for i in range(3):
    q=i/2
    p=[(.029*s,-.017,.021-.014*q),(.056*s,.018,.086-.038*q),((.078+.026*q)*s,.103,.074-.084*q),((.029+.021*q)*s,.132-.009*q,.018-.051*q)]
    horn(p,.0364,.618,[(10+i,11+i,edge),(16+i,19+i,ivory),(19+i,21+i,edge),(26,27,line),(30,36,ivory)],s,[0,.17,.32,.571,.891,1],[.749,1,.927,.781,.225,.012])
   # Low sweeping maxilla and earlobe.
   p=[(.028*s,-.034,.0),(.047*s,-.032,-.011),(.056*s,.031,.008),(.065*s,.021,-.043)]
   horn(p,.0181,.563,[(10,12,edge),(17,18,ivory),(27,28,line),(30,36,ivory)],s,[0,.22,.53,.865,1],[.366,.782,1.,.455,.049])
  for i in range(-3,4):
   k=i/3;q=abs(k)
   p=[(.021*k,-.036,.049),(.027*k,-.043,.118-.031*q),(.043*k,.066,.143-.037*q),(.046*k,.124,.084-.051*q)]
   horn(p,.0245,.481,[(2,5,edge),(11,12,ivory),(17,20,edge),(25,26,ivory),(32,36,edge)],1 if k>0 else -1,[0,.16,.431,.68,.95,1],[.56,.93,1.087,.611,.204,.017],1.57)
  for s in (-1,1):
   for i in range(3):
    ring=[]
    for j in range(14):
     u=j/13;t=(.14+.983*u)*s;z=.042+.0053*i+.003*cos(u*6)+.008*u
     pt=scalp(t,z,-.00092);ring.append(pt)
    g.rope(ring,[.0011+.00276*sin(pi*j/14) for j in range(14)],tone if i>0 else edge,9)
   pt=scalp(s*1.,-.012,.0011);g.oval(pt,(.0063,.0052,.0098),dew,16,8)
 obj=g.finish()
 if laminate:
  local=np.zeros((len(g.v),3),dtype='f')
  order=np.zeros(len(g.v),dtype='f')
  for n,(base,U,Vv) in enumerate(streams):
   at=base+U*Vv
   a0=tau*np.arange(Vv)/Vv
   u=np.linspace(0.,1.,U)[:,None]
   t=a0[None,:]+.168*u+.124*cos(.678*n)
   local[base:at]=np.stack((np.cos(t),np.sin(t),u+np.zeros_like(t)),axis=-1).reshape(-1,3)
   order[base:at]=n*1.5831
  attr(obj,'grain_axis','FLOAT_VECTOR','POINT',local)
  attr(obj,'lamella','FLOAT','POINT',order)
 a.bind(obj,'Head')

