"""Nautolan. Original film sculpture. Centre on the eye plane, in millimetres.
The crown is continuous with the roots of seven pairs of later tendrils.
References are the supplied 07/02 and 07/03. No print meshes are incorporated."""
from model_clay import *
from bracken import dye
from pathlib import Path
root=Path(__file__).resolve().parents[1]
# Parametric inflow strip. A sense organ runs along the direction of a tendril.
# Each row covers the thickness of the root only. Extension curves are rigged separately.
paths=[
 [(20,-100,74,17),(21,-68,94,28),(22,-21,96,31),(21,23,90,30),(22,64,67,29),(27,91,33,28),(27,101,4,26)],
 [(53,-92,53,18),(62,-50,71,32),(62,-9,77,30),(62,39,65,29),(64,76,27,29),(61,91,-6,28)],
 [(70,-97,31,18),(79,-75,44,34),(87,-40,43,36),(89,3,34,33),(95,44,12,31),(98,62,-21,29)],
 [(72,-91,6,15),(83,-67,4,31),(85,-17,3,36),(90,20,-18,31),(99,43,-55,25)],
 [(49,-82,-22,17),(63,-60,-32,32),(71,-31,-39,35),(85,-29,-65,32),(96,-37,-91,29)],
 [(36,-16,-32,19),(44,11,-28,33),(55,40,-45,30),(58,66,-81,27)],
 [(8,16,-6,17),(13,39,-16,28),(18,50,-53,25),(18,61,-89,24)]]
def stitch(x,y,z,a,b):
 d,e,f=np.subtract(a[:3],b[:3])
 t=np.clip(((x-b[0])*d+(y-b[1])*e+(z-b[2])*f)/(d*d+e*e+f*f),0.,1.)
 h=np.sqrt((x-b[0]-d*t)**2+(y-b[1]-e*t)**2+(z-b[2]-f*t)**2)
 return h-(b[-1]+(a[-1]-b[-1])*t)
def bell(x):return np.exp(-x*x)
def mask(X,y,z):
 x=np.abs(X)
 # Narrow, short lower jaw below the much larger sphenoid. Large lobes
 # merge before the jaw and leave a dark notch in front of the ear.
 s=lobe(x,y,z,[(118,0,-34,1,3),(115,0,-45,26,41),(104,0,-43,46,68),
   (87,0,-53,66,75),(71,0,-53,77,81),(43,0,-54,82,91),(27,0,-53,84,92),
   (9,0,-54,86,91),(-10,0,-54,83,93),(-28,0,-64,75,85),
   (-46,0,-71,68,84),(-63,0,-85,58,73),(-82,0,-97,49,60),
   (-97,0,-107,41,44),(-114,0,-112,29,27),(-119,0,-113,1,1)])
 for i,path in enumerate(paths):
  a=np.minimum.reduce([stitch(x,y,z,p,q) for p,q in zip(path,path[1:])])
  s=union(s,a,12.7 if i<4 else 9.4)
 # Brow ridges rising over the lateral orbit. A depression between two
 # cheek volumes defines the zygomatic arch and its lower supporting tendons.
 g=z-.607*(x-41)+.006*(x-58)**2
 d=el(x,y-.419*(x-42),g,(41,-124,31),(54,28,16))
 s=union(s,d,8.4)
 s=union(s,el(x,y-.529*(x-49),z-.197*(x-49),(50,-121,-17),(32,31,20)),11)
 s=union(s,el(x,y-.377*(x-54),z-.311*(x-51),(50,-107,-33),(20,29,28)),9.1)
 s=union(s,el(x,y-.521*(x-39),z-.216*(x-40),(43,-123,-23),(31,26,13)),8)
 s=union(s,el(x,y-.389*(x-31),z-.107*(x-39),(41,-109,-46),(15,26,23)),10.71)
 s=union(s,el(x,y,z,(0,-122,-95),(33,38,21)),7.6)
 # Pad above the lower lip, shallow philtrum, bridge and double nasal aperture.
 s=union(s,el(x,y,z,(0,-139,-60),(31,22.3,17.6)),6.93)
 s=union(s,el(x,y,z,(0,-138,-75),(29,21,11.9)),5.9)
 s=union(s,el(x,y-.202*z,z,(0,-136,-5),(13,19,44)),8.1)
 s=union(s,el(x,y,z,(0,-151,-28),(14.7,18.9,20)),6.1)
 s=union(s,el(x,y,z,(.0,-157,-32.8),(12.13,18.41,10.16)),5.3)
 s=union(s,el(x,y+.128*x,z-.26*x,(13.3,-150,-39.),(11.35,15.79,8.63)),4.18)
 s=union(s,el(x,y,z,(0,-158.,-40.),(4.74,8.71,7.21)),4.41)
 na=el(x,y+.34*z+.063*x,z-.301*x,(11.91,-172.41,-42.34),(7.1,12.1,4.47))
 s=subtract(s,na,2.89)
 # Shape the mouth with separate cupid peaks and a deep commissure.
 arc=-65.36+.0036*x*x-.91*bell((x-9)/5.442)
 ym=-149.77+.0161*x*x
 lip=el(x,y-ym,z-arc,(6,-9.,5.1),(22,8.22,5.16))
 s=union(s,lip,2.31)
 s=union(s,el(x,y-ym,z-arc,(.0,-9.11,-4.76),(25.7,9.16,5.49)),2.72)
 s=subtract(s,el(x,y-ym,z-arc,(.0,-17.55,.117),(32.846,11.63,1.83)),1.36)
 s-=ramp(y,-133.,-157.)*(1.2*bell((x-5.)/3.)-.88*bell(x/2.231))*bell((z+47)/9.)
 # Internal orbital chamber. The full eye and mobile supplementary lids
 # seat into this recess, centred on the gaze bone.
 g=np.sqrt((x-43.4)**2+(y+132.8)**2+z*z)-31.1
 s=subtract(s,g,3.68)
 # Radial structures and creased tendons, with gradually increasing detail.
 m=ramp(y,-71.,-128.)*ramp(x,81.,54.)
 k=x-.017*X+.963*np.sin(.037*y+.081*z)
 w=z+.266*np.sin(.108*x+.388*z)+.38*np.cos(.13*k+.067*y)
 j=k-14.-.632*(w-18)+.00274*(w-18)**2
 s+=m*ramp(z,4.,33.)*ramp(z,113.,65.)*(3.7*bell((j-11.)/3.21)+1.37*bell((j-4.17)/1.663)-3.2*bell((j-18.)/3.71))
 s+=m*ramp(z,2.,67.)*(2.747*bell(k/2.88)-3.2*bell((k-6.46)/4.49))
 # Suborbital roll and under-eye creases
 h=np.hypot(k-43.4,w)
 s+=m*ramp(z,3.,-22.)*ramp(k,8.,24.)*(1.396*bell((h-35.)/1.82)-1.71*bell((h-37.71)/2.17)+1.32*bell((h-41.8)/1.69))
 # Cheek folds flow from the nostrils round the corners of the mouth.
 r=k-19.8+.712*(w+34.)+.00474*(w+32.)**2
 s+=m*ramp(z,-28.,-43.)*ramp(z,-85.,-66.)*(2.32*bell((r-2.4)/1.39)-1.75*bell((r-5.61)/2.67)+1.511*bell((r-9.)/2.21))
 s+=m*ramp(z,-61.,-77.)*(2.441*bell((w+80.-.004*k*k)/3.53)+1.24*bell((w+85.-.0033*k*k)/1.79)+1.27*bell((w+99.2+.001*k*k)/2.37))
 s+=.263*np.cos(.212*x+.123*X+.217*z)*np.sin(.177*y-.051*z)
 s+=.131*np.sin(.384*z+.198*y+.356*x)*np.sin(.268*x-.26*y)
 return s
if __name__=='__main__':
 for tier,mm in [('player',2.396),('long',4.13),('hero',1.187)]:
  v,f=contour(mask,[(-154.,154.),(-195.,149.),(-145.,149.)],mm,2 if mm>=2. else 1)
  low,high=dye(v,f)
  n=coo_matrix((np.ones((f.size)),(f.ravel(),np.roll(f,-1,axis=1).ravel())),shape=(len(v),len(v))).tocsr()
  assert not (n>1).nnz and not (n-n.T).nnz
  np.savez_compressed(root/'assets/cast'/f'Fenn_{tier}.npz',v=v,f=f,cv=np.c_[low,high].astype('f'))

