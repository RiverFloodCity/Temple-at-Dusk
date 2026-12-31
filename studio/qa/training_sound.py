"""Compare the actual PCM of Practice-dry.wav to the twelve hand / blade cues.
Reprojects evaluated endpoints and hilts, independent of synthesis timing.
The correlation search is within an 80 ms window around the first light change.
"""
from pathlib import Path
import sys,csv,argparse
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sound'))
from drive import plasma
from floor import shots
from acoustics import Stage,FS,ROOT,HERE,CUT,TEMP,nsm,sf,np,sig,level,rms

class Cues(Stage):
 def __init__(self):self.cues={}
 def lay(self,name):self.label=name
 def put(self,t,x,vol,pan=0.,room=None,wet=-8.,tag='',env=1.,lp=None):
  if not tag.startswith(('blade extends ','power down ')):return
  self.layers={};self.events=[]
  self.dry=np.zeros((len(x),2),'f')
  super().put(0.,x,vol,pan,None,wet,tag,env,lp)
  assert tag not in self.cues
  self.cues[tag]=(self.dry,t,vol,wet)

def playback():
 with (TEMP/'events.csv').open(encoding='utf-8-sig') as f:
  events={(10 if float(v['start'])<CUT[11] else 11,v['action']):v for v in csv.DictReader(f) if v['layer']=='Practice'}
 src=Cues()
 plasma(src)
 assert len(src.cues)==12
 with sf.SoundFile(TEMP/'Practice-dry.wav') as stem:
  assert stem.channels==2 and stem.samplerate==FS
  for n in (10,11):
   track=shots(n)
   blades=np.load(HERE/'motion'/('S%dblade.npz'%n))
   for name in blades:
    data=blades[name]
    length=np.linalg.norm(data[:,:3]-data[:,3:],axis=1)
    lo,hi=min(length),max(length)
    transitions=[]
    if n==10:
     transitions.append((np.flatnonzero(length>lo+.03*(hi-lo))[0],'blade extends ','thumb switch '))
    if n==11 or name!='Kei':
     k=np.flatnonzero((np.arange(len(length))>=int(length.argmax())) & (length<hi-.03*(hi-lo)))[0]
     transitions.append((k,'power down ','thumb release ' if n==10 else 'thumb switch '))
    for k,action,switch in transitions:
     event=action+name
     assert k>=1
     position=track['cam'][k,:3,3]
     dist=np.linalg.norm(position-data[k,:3])
     direct=CUT[n]+k/24.+dist/343.-.006
     cue,t,vol,wet=src.cues[event]
     assert nsm(t)==nsm(direct),(n,name,k,t,direct,nsm(t-direct))
     assert abs(float(events[n,event]['start'])-t)<1.e-5
     thumb=float(events[n,switch+name]['start'])
     assert abs(direct-thumb-.025)<1.e-5
     pad=nsm(.04)
     stem.seek(nsm(direct)-pad)
     clip=stem.read(len(cue)+pad*2,dtype='float32')
     # Suppress the overlapping sustained low end.
     filt=sig.butter(2,340,fs=FS,output='sos',btype='highpass')
     a=sig.sosfilt(filt,clip,axis=0)
     b=sig.sosfilt(filt,cue,axis=0)
     corr=sum(sig.correlate(a[:,j],b[:,j],mode='valid',method='fft') for j in range(2))
     delta=int(corr.argmax())-pad
     lr=level(rms(cue[:,1])/rms(cue[:,0]))
     yield ['S%02d'%n,name,k+1,round(float(length[k-1]),4),round(float(length[k]),4),round(float(dist),4),round(dist/343.*1000,2),round(t,6),round(vol,2),round(wet,2),round(lr,2),delta]

def main():
 p=argparse.ArgumentParser()
 p.add_argument('--publish',action='store_true')
 a=p.parse_args()
 records=sorted(playback(),key=lambda q:q[7])
 for r in records:print(*r,flush=True)
 assert len(records)==12 and max(abs(r[-1]) for r in records)<=1
 folder=ROOT/'delivery/Review/Motion' if a.publish else TEMP
 with (folder/'TrainingSound.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f)
  w.writerow(['shot','performer','frame','prior_m','current_m','camera_m','delay_ms','sound_start_s','direct_db','send_db','right_over_left_db','dry_lag_samples'])
  w.writerows(records)
if __name__=='__main__':main()


