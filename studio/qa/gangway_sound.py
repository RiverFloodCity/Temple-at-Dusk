"""Check the boarding cues against the camera, step log and mixed footfall stem.
Run after studio/sound/mix.py --stems, using the same project Python.
Only the original contact noise on the steps track is used for the timing test.
"""
import sys,csv,argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sound'))
from foley import boarding,shots,project
from acoustics import Stage,ROOT,TEMP,FS,nsm,level,rms,CUT,np,sf,sig

class Solo(Stage):
 def __init__(self):self.takes={}
 def put(self,t,x,vol,pan=0.,room=None,wet=-8.,tag='',env=1.,lp=None):
  if ' / Kite' not in tag:return
  self.dry=np.zeros((len(x),2),'f')
  self.events=[];self.layers={};self.label='Steps'
  super().put(0.,x,vol,pan,None,wet,tag,env,lp)
  self.takes[int(tag.split()[1])]=(self.dry,pan,t,vol,tag)

def test():
 with (ROOT/'delivery/Review/Motion/Boarding.csv').open(encoding='utf-8-sig') as f:contacts=list(csv.DictReader(f))
 with (TEMP/'events.csv').open(encoding='utf-8-sig') as f:events={v['action']:v for v in csv.DictReader(f) if '/ Kite' in v['action']}
 mix=sf.SoundFile(TEMP/'Steps-dry.wav')
 assert mix.samplerate==FS and mix.channels==2
 q=shots(24)
 ident=list(q['names']).index('Kite')
 solo=Solo()
 boarding(solo,q)
 assert len(contacts)==len(solo.takes)==len(events)
 for c in contacts:
  r=int(c['riser']);foot=c['boot'];p=9 if foot=='L' else 11
  j=int(c['first_sample_supported'])-1
  hit=(float(c['impact_clock_frame'])-1.)/24+CUT[24]
  pos=q['xyz'][ident,:,p:p+2].mean(axis=1)
  _,_,uv,distance,balance=project(q,pos)
  dry,pan,at,vol,tag=solo.takes[r]
  l,r0=[rms(dry[:,i]) for i in (0,1)]
  diff=float(level(r0/l))
  delay=(at-hit)*1000.
  assert 0.<delay<72. and abs(float(events[tag]['start'])-at)<.00001
  assert np.sign(uv[j,0])==np.sign(pan)==np.sign(diff)
  # Scan a ±15 ms neighbourhood for the original pulse in the composite stem.
  margin=int(.015*FS)
  mix.seek(nsm(at)-margin)
  mixed=mix.read(len(dry)+2*margin,dtype='float32')
  curve=sum(sig.correlate(mixed[:,i],dry[:,i],mode='valid',method='fft') for i in (0,1))
  shift=int(np.argmax(curve)-margin)
  center=float(curve[margin]/np.sum(dry**2))
  yield [r,foot,round(hit,6),round(at,6),round(distance[j],3),round(delay,3),
         round(float(uv[j,0]),4),round(float(pan),4),round(diff,2),round(vol,1),shift,round(center,4)]
 mix.close()
if __name__=='__main__':
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('--publish',action='store_true')
 args=parser.parse_args()
 path=ROOT/('delivery/Review/Motion' if args.publish else 'work/audit')/'DeckSound.csv'
 data=list(test())
 path.parent.mkdir(exist_ok=True,parents=True)
 with path.open('w',encoding='utf-8-sig',newline='') as f:
  writer=csv.writer(f)
  writer.writerow('step,boot,hit_s,arrival_s,distance_m,delay_ms,image_x,pan,right_minus_left_dB,requested_dB,peak_offset_samples,relative_gain'.split(','))
  writer.writerows(data)
 for r in data:print(*r)

