"""48k stereo edit of the two original sound fields. No score.
Sound is edited on the exact source sample clock and never stretched."""
from mapcut import *
import numpy as np, soundfile as sf, subprocess
from scipy.ndimage import maximum_filter1d,uniform_filter1d
from scipy.signal import butter,sosfiltfilt
SR=48000;step=SR//24
def n(t):return round(t*SR)
def read(fn):
 x,r=sf.read(fn,dtype='float32')
 assert x.shape[1]==2 and r==SR
 return x
def gain(d):return 10**(d/20)
def rms(x):return 10*np.log10(np.mean(x**2)+1e-14)
def meter(file):
 p=subprocess.run(['ffmpeg','-nostdin','-v','info','-hide_banner','-threads','2','-filter_threads','2','-i',str(file),'-vn','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,text=True,check=True)
 s=p.stderr.rsplit('Summary:',1)[-1]
 def value(k):return float(re.search(k+r':\s+(-?\d+\.\d+)',s).group(1))
 return dict(integrated=value('I'),range=value('LRA'),peak=value('Peak'))
def pull(x,start,stop):
 y=np.zeros((stop-start,2),'f')
 a=max(0,start);b=min(len(x),stop)
 y[a-start:b-start]=x[a:b]
 return y
def room(x):
 # Natural low-level returns for the isolated city stem.
 y=x.copy()
 for t,d in [(.084,-19),(.157,-22),(.321,-26),(.49,-31)]:
  y[n(t):]+=x[:-n(t),::-1]*gain(d)
 return y
def assemble():
 A=read('../delivery/Film/Temple_at_Dusk_Soundscape.wav')
 B=read('../Journey/sound/Atrium.wav')
 outside=read('../work/sound/City-dry.wav')
 switch=read('../work/sound/Mechanisms-dry.wav')
 city=room(outside[n(136.4):])
 city=sosfiltfilt(butter(2,[31,15750],btype='bandpass',fs=SR,output='sos'),city,axis=0).astype('f')
 mix=np.zeros((sum(r['frames'] for r in shots.values())*step,2),'f')
 edits=[];cuts={};at=0
 for k,r in shots.items():
  track='A' if k[0]=='S' else 'B'
  off=r['off']*step
  level=-1.04 if track=='A' else -.2
  if k=='S21':track='City';off=n(.6);level=10.8
  if k=='S22':track='City';off=n(4.6);level=10.2
  if k=='J53':level=-1.8
  if k=='J54':level=-1.8
  if k=='J36':level=-1.63
  length=step*r['frames']
  cuts[k]=at
  if edits and edits[-1][:2]==[track,level] and off==edits[-1][2]+edits[-1][4]:
   edits[-1][4]+=length
  else:edits.append([track,level,off,at,length,k])
  at+=length
 tracks={'A':A,'B':B,'City':city}
 seams={k:n(d) for k,d in dict(J10=.165,S03=.145,S05=.085,J28=.159,J34=.233,J36=.127,S10=.131,S14=.268,J50=.175,S23=.283,S15=.209,J49=.162,S17=.242,J46=.247,S26=.142,S21=.133,J53=.223,J54=.326,S22=.147).items()}
 for i,(tr,level,off,at,d,k) in enumerate(edits):
  left=seams[k] if i else 0
  right=seams[edits[i+1][-1]] if i!=len(edits)-1 else 0
  x=pull(tracks[tr],off-left,off+d+right)*gain(level)
  if left:x[:2*left]*=np.sin(np.linspace(0,np.pi/2,2*left))[:,None]
  if right:x[-2*right:]*=np.cos(np.linspace(0,np.pi/2,2*right))[:,None]
  mix[at-left:at+d+right]+=x
  print(k,tr,off/SR,at/SR,d/SR,round(float(rms(x)),2))
 # Contactors follow the new onset of the bridge and outer ring. The 69
 # facade lights complete their cycle in J54. No second pulse on S22.
 for k,local,source,d,level in [('S21',69,139.08,.471,10.4),('S21',89,139.62,.46,10.),('J53',27,140.543,.462,6.),('J54',6,141.665,.693,8.),('J54',40,143.124,.668,7.),('J54',70,144.372,.686,8.4)]:
  event=switch[n(source):n(source)+n(d)].copy()*gain(level)
  event[:620]*=np.linspace(0,1,620)[:,None];event[-5310:]*=np.linspace(1,0,5310)[:,None]
  st=cuts[k]+step*(local-1);mix[st:st+len(event)]+=event
 mix[-n(2.36):]*=(.5+.5*np.cos(np.linspace(0,np.pi,n(2.36))))[:,None]
 mix[-1800:]=0
 assert np.isfinite(mix).all() and len(mix)==7512000
 tmp=Path('cache/level.wav')
 sf.write(tmp,mix,SR,subtype='FLOAT');a=meter(tmp);tmp.unlink()
 mix*=gain(-21.1-a['integrated'])
 protect=maximum_filter1d(np.max(np.abs(mix),axis=1),n(.016))
 g=uniform_filter1d(np.minimum(1.,gain(-2.25)/np.maximum(1.e-7,protect)),n(.008))
 dest=Path('sound/Temple_III_Ambience.wav')
 sf.write(dest,mix*g[:,None],SR,subtype='PCM_24')
 print('WAV',len(mix),a,meter(dest),'limit',round(float(100*(g<.99).mean()),5))
if __name__=='__main__':assemble()

