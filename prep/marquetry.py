"""Symmetric motif pattern blocks in millimetres for 04.
Paths are hand drawn against the 04/02 face and 04/03 fabric art in the user's pack.
These are flat manufacturing marks only, no source photography is sampled.
"""
from pathlib import Path
import numpy as np,cv2
P=Path(__file__).resolve().parents[1]/'assets/cast'
cv2.setNumThreads(1)
def c(a,b,e,d):
 t=np.linspace(0,1,36)[:,None]
 return (1-t)**3*a+3*t*(1-t)**2*b+3*t*t*(1-t)*e+t**3*d
def path(pat,col=255,copy=True,stroke=0):
 for side in ([1,-1] if copy else [1]):
  q=1.*np.asarray(pat)
  q[:,0]*=side
  q=np.rint((q*np.array([1,-1])+np.array([100.,100.]))*(n-1)/200.).astype('i')
  if stroke:cv2.polylines(canvas,[q],False,col,int(stroke*n/200),cv2.LINE_AA)
  else:cv2.fillPoly(canvas,[q],col,lineType=cv2.LINE_AA)
n=2380
canvas=np.zeros((n,n),np.uint8)
# paired tapering white blades above the eyes, stepped down to the nasal bridge
q=np.r_[c([3.,6.],[5.9,23.],[48.3,29.],[58.,6.]),c([58.,6.],[43.,23.],[15.,16.],[3.,6.])]
path(q)
path([[0,5.5],[3.6,13.2],[2.,23.4],[6.2,32.7],[3.,40.],[7.4,48.8],[4.9,56.],[9.2,65.],[7.2,77.],[1.6,78.],[5.1,65.6],[.65,55.],[3.6,48.4],[.52,40.2],[3.3,32.6],[0,26.]])
path([[12.,46.8],[15.4,54.4],[24.3,57.1],[30.8,47.1],[20.6,40.1]])
path(np.r_[c([.5,4.9],[3.,14.2],[3.25,16.6],[0.,25.3]),c([0,25.3],[1.35,16.7],[.6,15.],[.5,4.9])])
path(np.r_[c([60.,-19.],[59.,-22.3],[51.,-33.1],[42.,-40.1]),[[44.7,-45.]],c([44.7,-45.],[46.5,-53.],[39.1,-63.],[37.,-67.2]),c([37.,-67.2],[45.8,-61.6],[51.7,-52.2],[51.2,-44.3]),[[50.9,-42.1],[62.7,-31.9],[61.6,-33.],[61.1,-12.9]]])
white=canvas;canvas=np.zeros_like(white)
# Line and taper at the outer eye, subtle lip gradient applied later in shader
path(np.r_[c([11.,-.61],[19.,16.],[44.,11.5],[56.1,9.]),c([56.1,9.],[54.5,7.9],[53.,.23],[45.6,.17]),c([45.6,.17],[35.,9.],[22.,7.5],[11.,-.61])])
eye=canvas;canvas=np.zeros_like(white)
path(np.r_[c([12.,-13.],[4.,25.],[46.,24.],[60.,6.1]),c([60.,6.1],[54.,-6.8],[36.,-13.],[12.,-13.])])
shadow=cv2.GaussianBlur(canvas,(0,0),47)
out=cv2.merge((cv2.GaussianBlur(shadow,(0,0),6.),cv2.GaussianBlur(eye,(0,0),10.),cv2.GaussianBlur(white,(0,0),3.45)))
cv2.imwrite(str(P/'Mercury.png'),cv2.resize(out,(1600,1600),interpolation=cv2.INTER_AREA))
canvas=np.zeros((n,n),np.uint8)
# stylised double blossom below the waist
for h,f in [(58,.72),(-22,1.013)]:
 for sign in (1,-1):
  def m(v):return np.asarray(v)*[f,.9*f*sign]+[0,h]
  path(m(np.r_[c([5,0],[47.,0],[84.,37.],[67.,44.]),c([67.,44.],[43.,52.],[12.,20.],[5.,0])]),181)
  path(m(np.r_[c([15,4],[37,11],[62.,33.],[54.,35.]),c([54.,35.],[46.,38.],[29.,20.],[15,4])]),25)
  path(m(np.r_[c([0,0],[8,8],[24,42],[0,61.]),c([0,61.],[11,28],[2.,13.],[0.,0])]),206)
 path(np.r_[c([0,h-8],[12,h-9],[14,h+8],[0,h+9])],214)
path(np.r_[c([74,98],[97.,37],[97.,-49],[2,-95])],191,stroke=2.5)
path(np.r_[c([68,98],[88,35],[91,-46],[0,-86])],131,stroke=1.54)
cv2.imwrite(str(P/'Blossom.png'),cv2.resize(canvas,(768,768),interpolation=cv2.INTER_AREA))

