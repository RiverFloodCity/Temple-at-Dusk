"""Print the 24-bit, 48 kHz original stereo effects track."""
import argparse,time as clock
from acoustics import *
from atmosphere import background
from drive import plasma,controls
from foley import walkers
from inhabitants import canopy,clothturns,presence
from mastering import bounce
from hinges import visitors,held
from runway import runway
def main():
 p=argparse.ArgumentParser()
 p.add_argument('--print',dest='publish',action='store_true',help='Write the delivery sound master')
 p.add_argument('--stems',action='store_true',help='Retain pre-dub stems in the work folder')
 p.add_argument('--target',type=float,default=-19.9)
 p.add_argument('--tag',default='rough')
 a=p.parse_args()
 start=clock.monotonic()
 s=Stage()
 for action in [background,walkers,plasma,controls,canopy,held,clothturns,presence,visitors,runway]:
  action(s)
  print(action.__name__,len(s.events),'events',int(clock.monotonic()-start),'seconds',flush=True)
 print('reflecting',flush=True)
 mix=s.reflect()
 s.log()
 if a.stems:
  for name,x in s.layers.items():sf.write(TEMP/(name+'-dry.wav'),x,FS,subtype='FLOAT')
  np.testing.assert_allclose(sum(s.layers.values()),mix,atol=.00001)
 dest=SOUND if a.publish else TEMP/(a.tag+'.wav')
 final,volume=bounce(mix,dest,target=a.target)
 print(dest,len(final),volume,'time',round(clock.monotonic()-start,1),flush=True)
if __name__=='__main__':main()

