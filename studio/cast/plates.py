"""An articulated shell, raised on a short leather yoke over the travelling stole."""
from cast.rig import *
from lib.finish import *
from lib.ornament import wing
def dress_uniform(a,shell,edge):
 from cast.regalia import applied
 H=a.H
 for si,S in SIDES:
  q=a.j0('upperarm01.'+S)
  g=a.group('Shoulder lames '+S,.00026)
  with g.xf(q,0,H):
   # Quilted lining. A leather hinge runs along the medial edge.
   g.oval((-.009*si,-.002,.021),(.039,.057,.030),a.strap,45,21)
   if 'liner' in sc().get('Variant','').split('+'):
    # Padded cap. The hide continues underneath the lowest moving lame
    # to cover the gusset during an arm-cross. Four turned welts.
    g.oval((si*.011,-.0036,-.006),(.049,.065,.056),a.strap,44,23)
    for k in range(4):
     ts=np.linspace(-1.584,1.667,48)
     r=.0575-.0026*k
     path=[(si*(.006+r*cos(t)),-.0068+(.0718-.0014*k)*sin(t),-.029-.00518*k-.0041*sin(t)**2) for t in ts]
     g.rope(path,.00273,a.black if k==0 else a.strap,8)
    for t in (-1.48,-.56,.36,1.44):
     g.rod((si*(.004+.056*cos(t)),-.0058+.071*sin(t),-.03),(si*(.006+.052*cos(t)),-.0058+.068*sin(t),-.045),.00142,a.trim,7)
   for tier in range(3):
    # Each return laps behind the lip above. The top plate
    # follows the tunic, the lower ones share some arm swing.
    ts=np.linspace(-1.814+.045*tier,1.867-.02*tier,51)
    def point(t,v):
     theta=.055+v*1.43
     r=sin(theta)**.886 if tier==0 else .959-.049*tier+.059*v
     outside=cos(t)
     z=(.054*cos(theta)+.004-.012*sin(t)**4*v) if not tier else .017-.022*tier+.016-.024*v-.009*sin(t)**4
     return V((si*(.001+(.073+.0029*tier)*r*outside),-.0015+(.085-.00054*tier)*r*sin(t),z-.007*r*outside))
    vs=[0,.14,.24,.33,.423,.51,.602,.68,.774,.823,.871,.895,.927,.946,.974,1.]
    rows=[[point(t,v) for t in ts] for v in vs]
    g.rows(rows,[shell]*10+[edge if tier==1 else a.strap,shell,shell,edge if not tier else a.black,a.black],wrap=False,sm=True,rev=si==1)
    g.rope(rows[-1],.00149,a.black,7)
    for k in [0,-1]:
     g.rope([row[k] for row in rows],.0011,a.black,6)
    if tier==0:
     # A padded lining, cast flange, and riveted hinge pins.
     g.oval((si*.0006,-.001,.051),(.00671,.00894,.00665),a.black,24,11)
     # A flush hinge pin and end stops fasten the shell back to the collar plate.
     with g.xf((si*.001,-.0007,.0547),(pi*.5,.115*si,0.)):
      g.cyl((0,0,0),.0046,.028,a.strap,22)
      g.cyl((0,0,0),.00476,.019,shell,22)
      for d in (-1,1):
       g.cyl((0,0,d*.0126),.00483,.0046,edge,22)
       g.cyl((0,0,d*.0154),.00292,.0013,a.black,16)
       g.cyl((0,0,d*.016),.00156,.00142,a.gold,12)
     for k in [0,-1]:
      r1=[row[k] for row in rows]
      r2=[p+V((si*-.0051,0,-.003)) for p in r1]
      r3=[V((p.x-si*.0041,p.y*.867,p.z-.0165)) for p in r2]
      g.rows([r2,r3],a.strap,False,sm=True,rev=(si==1)==(k==0))
      g.rows([r1,r2],a.strap,False,sm=True,rev=(si==1)==(k==0))
     if si==1:
      # The enamel roundel has its own shoe; the incised leaf sits outside the lip.
      t=-1.084
      cen=point(t,.853)+V((.002,-.0036,.001))
      with g.xf(cen,(1.306,0,.55)):
       g.cyl((0,0,-.0023),.0171,.0064,a.black,48)
       g.band((0,0,.0011),.01566,.01695,.0011,edge,48)
       g.band((0,0,.00153),.01435,.01482,.00093,a.gold,40)
       wing(g,(0,0,.00198),.0133,.00127,edge,a.gold)
     for t in (-.49,.08,.521,1.22):
      g.oval(point(t,.8),(.00142,.00142,.00145),edge,10,5)
  # Cut with the upper arm vertical. Return each row to the skeleton's
  # oblique rest pose using exactly its share of the arm rotation.
  d=(a.j0('lowerarm01.'+S)-q).normalized()
  straight=V((0.,0.,-1.)).rotation_difference(d)
  wg=[]
  for i,p in enumerate(g.v):
   w=step((q.z-p[2])/H,-.003,.102)
   wg.append(linear_combo('Chest','Arm.'+S,w))
   g.v[i]=tuple(q+Q().slerp(straight,w)@(V(p)-q))
  applied(a,g,w=wg)
