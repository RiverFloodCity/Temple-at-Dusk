"""Re-draw the small garnet wing motif on the supplied 14 / 03 shoulder.
The painted mask shares the fitted shoulder's local tangent plane. No photo maps."""
import cv2, numpy as np
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'assets/cast'
cv2.setNumThreads(1)
n=2048
ink=np.zeros((n,n),np.uint8)
def pt(q):return np.rint((np.array(q)*[1,-1]+1)*n*.5).astype('int32')
def curve(a,b,c,d,steps=31):
 t=np.linspace(0,1,steps)[:,None]
 return (1-t)**3*a+3*t*(1-t)**2*b+3*t*t*(1-t)*c+t**3*d
def both(path,color=255):
 for s in (-1,1):cv2.fillPoly(ink,[pt(path*[s,1])],color,lineType=cv2.LINE_AA)
both(np.r_[curve([.55,.744],[1.31,.14],[.866,-.852],[0,-.946]),curve([0,-.946],[.544,-.573],[.833,.177],[.55,.744])])
both(np.r_[curve([.286,.881],[.937,-.091],[.571,-.776],[0,-.945]),curve([0,-.945],[.255,-.479],[.603,.025],[.286,.881])])
both(np.r_[curve([.489,.245],[.449,-.246],[.248,-.499],[0,-.587]),curve([0,-.587],[.242,-.205],[.394,-.186],[.489,.245])])
both(np.array([[0,.971],[.058,-.09],[.241,.027],[.116,-.199],[.382,-.212],[.116,-.27],[.233,-.46],[.061,-.342],[0,-.891]]))
cv2.imwrite(str(p/'Vermilion.png'),cv2.resize(ink,(768,768),interpolation=cv2.INTER_AREA))
