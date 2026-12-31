"""Forward-projected, feathered nets for the west clerestory in the archive.
All offsets and edge feathering are in world metres before projection. The toes
of the two luminance ramps keep the visitor, walking in shadow, out of the key."""
import cv2 as cv, numpy as np
from pathlib import Path
from functools import lru_cache

@lru_cache(maxsize=1)
def tracks():
 with np.load(Path(__file__).with_name('dawn.npz')) as data:
  return {k:v for k,v in data.items()}
@lru_cache(maxsize=1)
def coverage():
 with np.load(Path(__file__).with_name('lamp.npz')) as data:
  return data['masks'],data['offset']
def shape(f,x,y,tile,scale):
 masks,offset=coverage()
 pupil,clerk=np.unpackbits(masks[f-1],axis=-1).astype('f')
 # Neither of the two characters is perfectly in focus. Do not burn in a cut-out.
 front=cv.GaussianBlur(pupil,(0,0),2.57)
 back=cv.GaussianBlur(clerk,(0,0),3.31)
 # Allow a little spill into the edge of the desk, and no spill on the boy.
 amount=(1.-front)*(.116+.884*back)
 T=np.array([[scale,0,offset[0]*scale-x],[0,scale,offset[1]*scale-y]],'f')
 return cv.warpAffine(amount,T,(tile.shape[1],tile.shape[0]))
def net(plate,f,role,settings,v=1):
 h,w=plate.shape[:2]
 # The position pass contains the centre of the eyes, the fingers of each hand
 # and the chest. The third value is width-normalised pixels per metre.
 points=tracks()[role][f-1]*(w/3840.)
 minx,miny=(points[:,:2]-.48*points[:,2:]).min(axis=0)
 maxx,maxy=(points[:,:2]+.48*points[:,2:]).max(axis=0)
 y0=max(0,int(miny));x0=max(0,int(minx))
 tile=plate[y0:int(maxy)+1,x0:int(maxx)+1]
 if not tile.size:return
 y,x=np.ogrid[y0:y0+tile.shape[0],x0:x0+tile.shape[1]]
 stop=np.zeros(tile.shape[:2],np.float32)
 for i,(cx,cy,rx,ry,level) in enumerate(settings):
  u,t,s=points[i]
  d2=((x-u-cx*s)/(rx*s))**2+((y-t-cy*s)/(ry*s))**2
  radius=np.sqrt(d2)
  a=np.clip((1.713-radius)/.982,0.,1.)
  a=a*a*(3.-2.*a)*level
  stop=np.maximum(stop,a.astype('f'))
 lum=tile[:,:,0]*.2126+tile[:,:,1]*.7152+tile[:,:,2]*.0722
 # Rebuild the shoulder in scene light. At very low levels the net is clear.
 mix=lum/(lum+.202)
 if role=='Maela':stop*=shape(f,x0,y0,tile,w/3840.)
 if v==1:
  mix=.219+.815*mix
 elif v==2:
  mix=.282+.872*mix
 elif v==3:
  mix=.122+.696*mix
 lift=np.exp2(-stop*mix)
 tile*=lift[:,:,None]
def archive(x,f,v=1):
 net(x,f,'Maela',[
   (.023,-.009,.137,.163,1.486),
   (-.012,.014,.171,.102,2.455),
   (-.019,.012,.155,.109,2.262),
   (.03,-.023,.236,.181,.862)],v)
 net(x,f,'Una',[(.012,-.009,.169,.217,.889)],v)
 return x
