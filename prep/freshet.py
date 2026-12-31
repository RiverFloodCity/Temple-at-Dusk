"""Adult Togruta. Crown derived from 09/01..03. Measurements relative to the
outer ocular canthi. Continuous surface from swept horns over the collar bones.
The etched pigment is a draw mask in rest space, not photographic projection."""
from model_clay import *
from pathlib import Path
dest=Path(__file__).resolve().parents[1]/'assets/cast'
def mature(x,y,z):
 x=np.abs(x)
 sides=lobe(x,y,z,[
 (218,102,-12,.8,.9),
 (214,97,-10,4.,6.),
 (206,88,-7,11.,12.),
 (197,77,-4,16.,17.),
 (178,68,-3,18.,26.),
 (144,70,0,29.,56.),
 (119,75,0,39.,82.),
 (87,78,-6,52.,97.),
 (52,81,-6,57.,111.),
 (21,86,-8,53.,116.),
 (-17,90,-13,48.,109.),
 (-53,93,-29,52.,94.),
 (-78,98,-50,52.,88.),
 (-111,105,-82,48.,80.),
 (-147,114,-127,44.,71.),
 (-181,119,-168,40.,61.),
 (-208,125,-202,39.,54.),
 (-241,134,-233,38.,45.),
 (-296,146,-256,35.,37.),
 (-372,158,-260,32.,34.),
 (-438,161,-253,30.,31.),
 (-524,157,-227,27.,27.),
 (-622,154,-211,23.,23.),
 (-711,160,-231,18.,18.),
 (-779,169,-251,14.,13.),
 (-856,171,-272,8.,7.),
 (-903,167,-282,3.,2.8),
 (-911,164,-283,1.1,1.1)])
 # open a high, steep and heart-shaped arch above the brow
 skull=el(x,y,z,(0,-23,31),(102.,119.,106.))
 tail=lobe(x,y,z,[
 (114,0,33,16.,23.),(61,0,42,87,66),(1,0,63,104,80),
 (-55,0,93,82,66),(-116,0,116,68,71),(-165,0,151,61,62),
 (-224,0,192,56,59),(-302,0,214,51,54),(-394,0,207,45,48),
 (-505,0,198,39,41),(-608,0,193,36,38),(-711,0,207,29,30),
 (-800,0,237,23,24),(-881,0,247,16,17),(-939,0,242,6,6),
 (-958,0,237,1.2,1.2)])
 skin=union(union(sides,skull,26.),tail,38.)
 skin=subtract(skin,el(x,y,z,(0,-116,-3),(70.,107.,109.)),7.8)
 skin=subtract(skin,el(x,y,z,(0,-62,-71),(63.,124.,107.)),11.)
 skin=subtract(skin,el(x,y,z,(0,-47,-24),(63.,67.,86.)),8.)
 return skin
def surface():
 for name,h in [('hero',3.27),('player',5.26),('long',7.31)]:
  v,f=contour(mature,[(-205,205),(-325,295),(-982,234)],h,3)
  np.savez_compressed(dest/('Tide_09_%s.npz'%name),v=v,f=f)
def enamel():
 import cv2
 cv2.setNumThreads(1)
 n=2984
 def c(a,b,e,d):
  t=np.linspace(0,1,47)[:,None]
  return (1-t)**3*a+3*t*(1-t)**2*b+3*t*t*(1-t)*e+t**3*d
 def path(pat,col=255,stroke=0):
  for side in (1,-1):
   q=np.rint((np.asarray(pat)*[side,-1]+[100.,100.])*(n-1)/200.).astype('i')
   if stroke:cv2.polylines(m,[q],False,col,int(stroke*n/200),cv2.LINE_AA)
   else:cv2.fillPoly(m,[q],col,lineType=cv2.LINE_AA)
 m=np.zeros((n,n),np.uint8)
 # Concave longitudinal cuts divide the white around the forehead
 path(np.r_[c([3,-7],[4,3],[10,12],[10,28]),c([10,28],[9,58],[3,74],[25,86]),c([25,86],[55,105],[72,27],[72,5]),c([72,5],[68,-13],[59,-20],[47,-18]),c([47,-18],[19,-16],[12,-11],[3,-7])])
 path(np.r_[c([21,24],[26,31],[18,48],[26,62]),c([26,62],[15,59],[19,44],[21,24])],0)
 path(np.r_[c([2,-7],[6,5],[13,7],[15,11]),c([15,11],[14,3],[9,-6],[2,-7])])
 path(np.r_[c([0,77],[4,75],[4,81],[0,86]),c([0,86],[1,82],[1,79],[0,77])])
 path(np.r_[c([-.1,-56],[6,-54],[18,-57],[22,-62]),c([22,-62],[11,-59],[7,-61],[-.1,-60])])
 # short pointed chin mark
 path(np.r_[c([-.3,-76],[8,-76],[12,-74],[18,-72]),c([18,-72],[12,-80],[4,-82],[-.3,-83])])
 white=m;m=np.zeros_like(m)
 path(np.r_[c([10,-1.5],[22,14],[36,12],[57,6]),c([57,6],[55,2],[51,-.8],[44,-3]),c([44,-3],[47,6],[21,7],[10,-1.5])])
 path(np.r_[c([12,-1.5],[29,-7.1],[45,-5.1],[55,4.])],214,stroke=1.84)
 path(np.r_[c([9,14],[23,22],[39,26],[55,13.]),c([55,13],[30,22],[25,13],[9,14])],158)
 kohl=m;m=np.zeros_like(m)
 path(np.r_[c([6,-1],[12,26],[46,25],[60,9]),c([60,9],[55,-12],[32,-15],[6,-1])])
 shadow=cv2.GaussianBlur(m,(0,0),43)
 out=cv2.merge((shadow,cv2.GaussianBlur(kohl,(0,0),9.1),cv2.GaussianBlur(white,(0,0),5.4)))
 cv2.imwrite(str(dest/'Alabaster.png'),cv2.resize(out,(1712,1712),interpolation=cv2.INTER_AREA))
if __name__=='__main__':
 surface()
 enamel()
