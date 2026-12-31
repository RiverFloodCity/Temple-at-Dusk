"""Stereo WAV proofing, true-peak protection and reproducible per-scene statistics."""
from acoustics import *
def examine(path):
 import re
 p=subprocess.run(['ffmpeg','-nostdin','-v','info','-hide_banner','-threads','2','-i',str(path),'-vn','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,text=True,check=True)
 s=p.stderr.rsplit('Summary:',1)[-1]
 def get(k):return float(re.search(k+r':\s+(-?\d+\.\d+)',s).group(1))
 return {'integrated':get('I'),'range':get('LRA'),'peak':get('Peak')}
def stats(x):
 for n in LENGTH:
  a=x[nsm(CUT[n]):nsm(END[n])]
  e=a.reshape((-1,12000,2))
  rms0=np.sqrt(np.mean(e**2,axis=1))
  print('S%02d'%n,'rms',round(float(level(rms(a))),1),'max250ms',round(float(level(peak(rms0))),1),'peak',round(float(level(peak(a))),1),'L/R',round(float(level(rms(a[:,0])/rms(a[:,1]))),2),'corr',round(float(np.corrcoef(a.T)[0,1]),2))
def limit(x,goal=-2.45):
 # Feed-forward linked release with 5.5 ms look-ahead.
 a=np.maximum(1.e-8,np.max(np.abs(x),axis=1))
 h=maximum_filter1d(a,nsm(.015))
 g=np.minimum(1.,db(goal)/h)
 j=uniform_filter1d(g,nsm(.009))
 for k,amount in [(.033,.25),(.092,.66)]:
  j=np.minimum(j,uniform_filter1d(g,nsm(k))*(1-amount)+amount)
 print('limiter fraction',round(float(np.mean(j<.96)),5),'deepest dB',round(float(level(j.min())),2),flush=True)
 return x*j[:,None]
def bounce(mix,dest,store_stems=False,target=-19.9):
 assert mix.shape==(SIZE,2) and np.isfinite(mix).all()
 # Remove out-of-band energy and keep stereo bass playback mono-compatible.
 mix=filt(mix,31.,17950.,3)
 woof=sig.sosfiltfilt(butter(0.,88,2),.5*(mix[:,0]-mix[:,1])).astype('f')
 mix[:,0]-=woof*.6;mix[:,1]+=woof*.6
 t=secs(.44);mix[:len(t)]*=step(t,.005,.362)[:,None]
 t=secs(2.36);mix[-len(t):]*=step(t,2.297,.064)[:,None]
 temp=TEMP/'pre.wav'
 sf.write(temp,mix,FS,subtype='FLOAT')
 report=examine(temp)
 print('raw',report,flush=True)
 adj=target-report['integrated']
 dest.parent.mkdir(exist_ok=True,parents=True)
 for k in range(2):
  final=limit(mix*db(adj))
  d=rng('final noise floor')
  final+=(d.random(final.shape,dtype='f')-d.random(final.shape,dtype='f'))*2.**-23
  final[-1800:]=0.
  sf.write(dest,final,FS,subtype='PCM_24')
  test=examine(dest);print('print',test,k,flush=True)
  if abs(test['integrated']-target)<.26 and test['peak']<-1.55:break
  adj+=min(target-test['integrated'],-1.8-test['peak'])
 stats(final)
 return final,test

