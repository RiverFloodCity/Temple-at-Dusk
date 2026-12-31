"""Two halves of the lift seal, fixed to the moving leaves.
The existing twenty sunrays take a narrow chased crest. Cut rings
take the depth of the casting at their own radius. Dimensions in metres.
"""
from lib.masonry import *

def chase(leaf,si,style='frost'):
 assert si in (-1,1)
 assert style in ('bracken','frost','evenfall','thin')
 thin=style=='thin'
 warm=style=='bracken'
 ink=style=='evenfall'
 co=leaf.users_collection[0]
 name='Meridian • '+('west' if si<0 else 'east')
 # Rolled gold, copper backing, oxidised silver and vitreous inlay.
 lip=alloy('Leaf • polished wire','#f4d9a2','#936637',.219,.876,.225,.228)
 coin=alloy('Leaf • satin wire','#a4794b','#6d4735',.318,.82,.495,.243)
 wet=alloy('Leaf • silver point','#e4dbbb','#867665',.238,.895,.261,.144)
 dark=alloy('Leaf • patinated brass','#4d3021','#312426',.376,.716,.567,.187)
 inkblue=alloy('Leaf • ink','#18222b','#3e5045',.301,.59,.291,.091)
 sage=alloy('Leaf • inset','#354c46','#463d33',.278,.617,.29,.114)
 fire=alloy('Leaf • garnet','#692617','#422021',.268,.45,.329,.167)
 edge=lip if warm or thin else wet
 ground=dark if warm else sage if not ink else inkblue
 pen=coin if not ink else lip
 g=Batch(name+' / Setting',co,leaf)
 k=Batch(name+' / Hand work',co,leaf,bv=.000316,seg=3)
 shift=(-si*.627,.157,1.538)
 angle=(-pi/2.,0.,0.)
 a0=-pi/2 if si>0 else pi/2
 def arch(r,t,z,finish,lo=.035,hi=.035):
  g.hoop((0,0,z),r,t,finish,157,9,a0+lo,pi-lo-hi)
 def ring(r,R,z,Z,finish,n=167):
  off=.006
  g.lathe((0,0,0),[(R,Z-.0032),(R,Z),(r,z),(r,z-.0032)],finish,n,False,False,True,a0+off,pi-2.*off)
 def xy(t,r,z):
  return si*r*cos(t),r*sin(t),z
 def mark(t,r,z,u,v,depth,ma):
  k.block(xy(t,r,z),(u,v,depth),ma,float(si*t))
 # Turned wires follow each change of slope on the outer casting.
 with g.xf(shift,angle),k.xf(shift,angle):
  arch(.3983,.0021,.0255,coin)
  arch(.3883,.0012,.0329,edge)
  arch(.3446,.0017,.02067,pen)
  arch(.3187,.00133,.0264,edge)
  if not thin:
   ring(.352,.375,.02454,.03290,ground)
   arch(.352,.00172,.0244,lip)
   arch(.375,.00125,.03263,coin)
   ring(.286,.293,.01812,.02288,dark)
   # A system of long and short cuts set into the same arc.
   for j,t in enumerate(np.linspace(-1.476,1.476,91)):
    if j%9!=0:
     mark(t,.3631,.02851,.0078 if j%3==0 else .0048,.00171,.0028,pen if j%3 else lip)
    else:
     g.cyl(xy(t,.3631,.02923),.00644,.0041,dark,18)
     g.hoop(xy(t,.3631,.03135),.00464,.000923,edge,19,8)
     g.oval(xy(t,.3631,.03128),(.00387,.00387,.00163),fire if ink else coin,20,10)
  # Two narrow shoulders and one central amber accent at the join.
  # No crossing of the seal at any time, even at full closure.
  arch(.0627,.00262,.00769,pen,.155,.155)
  arch(.0537,.00152,.00748,edge,.223,.223)
  if not thin:
   ring(.021,.0524,.00756,.00798,ground,72)
   arch(.027,.00253,.00842,coin,.354,.354)
   arch(.046,.00081,.00828,lip,.249,.249)
   # The chiselled ridges on the original rays catch the actual moving
   # reflection. The feet preserve a quiet interval around the hub.
   rays=np.linspace(-1.333,1.333,10)
   for j,t in enumerate(rays):
    contour=[(.114,0.),(.226,-.035),(.246,0.),(.226,.035)]
    lo=[xy(t+b,r,.02045) for r,b in contour]
    hi=[xy(t+b,r,.02195) for r,b in contour]
    if si<0:lo.reverse();hi.reverse()
    g.rows([lo,hi],dark,cap=True,sm=False)
    centre=g.vid([xy(t,.222,.0246)])
    ix=g.vid(hi)
    for n,ma in enumerate((lip,edge,coin,coin) if si>0 else (coin,edge,lip,lip)):
     g.face((ix+n,ix+(n+1)%4,centre),ma)
   for t in (rays[1:]+rays[:-1])*.5:
    if ink:
     k.extrude([xy(t+b,r,0.)[:2] for r,b in ((.095,0.),(.174,.052),(.204,0.),(.174,-.052))],.0062,.0023,inkblue,'XY')
    mark(t,.1393,.00755,.0874,.00218,.00165,coin)
    g.cyl(xy(t,.193,.00751),.00382,.002,dark,14)
    g.oval(xy(t,.193,.00821),(.00292,.00292,.00137),edge,14,8)
  else:
   for t in np.linspace(-1.333,1.333,10):
    mark(t,.198,.02132,.068,.00178,.00102,lip)
 # The closure meets a recessed dark strip with its own fastenings.
 for z in (.495,.571,1.01,1.99,2.584,2.672):
  x=-si*.637
  k.rod((x,.112,z),(x,.1156,z),.00471,dark,16)
  k.rod((x,.115,z),(x,.1161,z),.00316,pen,16)
 for x in [-.43,-.397,.397,.43]:
  for z in (.489,1.032,1.967,2.604):
   k.block((x,.15455,z),(.00983,.00227,.02934),coin)
 return [g.finish(),k.finish()]

