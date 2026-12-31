"""Check bass, clarity, specks, stereo fold-down, event headroom and transition continuity."""
from acoustics import *
import sys
def report(path):
 y,sr=sf.read(path,dtype='float32')
 assert sr==FS and y.shape==(SIZE,2)
 def bands(y):
  x=y.reshape((-1,FS//2,2))
  spec=np.fft.rfft(x,axis=1)
  w=2*np.arange(spec.shape[1]);p=np.mean(np.abs(spec)**2,axis=(0,2))
  hz=(0,35,76,159,316,630,1260,2560,5120,10240,24001)
  dbs=[10.*np.log10((p[(w>=a)&(w<b)].sum()+1.e-10)/p.sum()) for a,b in zip(hz,hz[1:])]
  return np.round(dbs).astype(int)
 print('band edges',0,35,76,159,316,630,1260,2560,5120,10240)
 print('all',bands(y))
 for n in LENGTH:
  t=y[nsm(CUT[n]):nsm(END[n])]
  peak=np.max(np.abs(t),axis=1)
  corr=float(np.corrcoef(t.T)[0,1])
  energy=level(np.sqrt((t.reshape((-1,6000,2))**2).mean(axis=(1,2))))
  dip=level(rms(t.mean(axis=1))/rms(t))
  flat=round(n*.0+float(level(peak.max())),1)
  print(f'{n:02d}',bands(t),'1/8 s',np.round(np.percentile(energy,[5,50,95])).astype(int),'peak',flat,'at',1+round(np.argmax(peak)/2000),'mono',round(float(dip),2))
if __name__=='__main__':report(sys.argv[1])

