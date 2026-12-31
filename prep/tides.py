"""Head-tail and montral forms. No extracted surfaces.
The two crowns use the supplied 04 and 09 profile studies and silhouettes."""
from model_clay import *
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
dest=ROOT/'assets/cast'
def juvenile(x,y,z):
 x=np.abs(x)
 # paired swept upper cones continuing into tapering anterior appendages
 side=[
 (169,88,-2,1.0,1.),
 (165,86,-3,4.4,5.),
 (151,79,-3,15.3,21.),
 (126,73,-4,24.5,42.),
 (88,66,-9,38.8,74.),
 (55,68,-18,42.6,89.),
 (19,77,-16,41.,96.),
 (-16,81,-18,42.,97.),
 (-41,85,-23,39.,90.),
 (-69,80,-34,36.,79.),
 (-95,72,-51,33.,65.),
 (-115,65,-73,32.,57.),
 (-133,60,-94,28.,45.),
 (-158,61,-124,25.,37.),
 (-186,65,-153,22.,30.),
 (-211,73,-167,17.,21.),
 (-239,91,-179,10.,12.),
 (-265,106,-191,1.8,1.8)]
 main=lobe(x,y,z,side)
 # soft double arch across the cranium
 cap=el(x,y,z,(0,-37,27),(91.4,108.5,101.))
 # arched hairline, ear cover and temple
 opening=el(x,y,z,(0,-125,-17),(73.,92.,97.))
 opening=np.minimum(opening,el(x,y,z,(0,-85,-72),(60.,140.,137.)))
 cap=subtract(cap,opening,6.)
 rear=lobe(x,y,z,[
 (99,0,38,14,8),
 (75,0,45,56,28),
 (30,0,50,74,52),
 (-16,0,59,85,64),
 (-63,0,70,69,65),
 (-92,0,77,54,53),
 (-123,0,94,41,44),
 (-158,0,104,33,32),
 (-193,0,112,29,28),
 (-238,0,120,23,21),
 (-271,0,118,17,16),
 (-307,0,109,11,11),
 (-344,0,97,2.,2.)])
 w=union(union(main,cap,19.),rear,31.)
 w=subtract(w,el(x,y,z,(0,-104,-6),(67.,85.,81.)),12.)
 w=subtract(w,el(x,y,z,(0,-65,-51),(60.,75.,94.)),8.)
 # open the crest into a shallow saddle without creating a cable-like seam
 return w
def build(j,fn,box):
 for name,span in [('hero',3.36),('player',5.12),('long',8.7)]:
  v,f=contour(fn,box,span,3)
  np.savez_compressed(dest/('Tide_%02d_%s.npz'%(j,name)),v=v,f=f)
if __name__=='__main__':
 build(4,juvenile,[(-150,151),(-218,168),(-370,195)])

