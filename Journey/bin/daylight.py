"""Small printer-light adjustments after AgX. Channels in RGB order."""
import numpy as np
import cv2 as cv
def printgrade(im,n=0):
 if not n:return im
 # Fewer shared red/yellow midtones. Hold the whites on the brass and cool the
 # dark side of the masonry. Keep the electric blue volume of the library.
 if n==1:
  lift=(-.006,.003,.013);gain=(1.011,1.04,1.02);sat=.913;bias=(.015,.009,-.005);toe=.127
 elif n==2:
  lift=(-.006,.002,.018);gain=(1.039,1.031,.986);sat=.975;bias=(.012,.001,.003);toe=.095
 elif n==3:
  lift=(.0001,.004,.018);gain=(1.018,1.022,1.025);sat=.93;bias=(.012,.01,.008);toe=.067
 elif n==4:
  lift=(.001,.002,-.001);gain=(1.03,1.022,1.003);sat=1.031;bias=(.018,.016,.015);toe=.097
 elif n==5:
  lift=(-.001,.002,.004);gain=(1.,1.,1.);sat=.966;bias=(.021,.020,.028);toe=.034
 grey=cv.transform(im,np.array([[.227,.665,.108]],'f'))[:,:,None].clip(0,1)
 a=np.clip(grey*2.6,0,1)
 weight=4*grey*(1-grey)
 aq=(im-grey)*sat+grey
 shift=(np.array(lift,dtype='f')*(1.-grey)*a*(1.86-.76*grey)+weight*np.array(bias,dtype='f'))
 z=aq*np.array(gain,dtype='f')+shift
 return z+toe*weight*(grey-.395)

