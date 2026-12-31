"""Match stair cues in the printed dry stem to the evaluated soles in S03.
The printed stem also carries scuffs, straps and overlapping arrivals. Measure
the time of the correlation peak in a 40 ms window about each expected hit.
"""
from pathlib import Path
import json,csv,hashlib,sys,argparse
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sound'))
from foley import walkers,shots
from acoustics import Stage,ROOT,TEMP,FS,nsm,level,rms,CUT,np,sf,sig

class Isolate(Stage):
 def __init__(self):self.takes=[]
 def lay(self,name):self.label=name
 def put(self,t,x,vol,pan=0.,room=None,wet=-8.,tag='',env=1.,lp=None):
  if not tag.startswith('3 '):return
  self.dry=np.zeros((len(x),2),'f')
  self.events=[];self.layers={}
  super().put(0.,x,vol,pan,None,wet,tag,env,lp)
  self.takes.append((tag,t,pan,vol,self.dry))
def check():
 model=ROOT/'delivery/Blender/S03.blend'
 table=json.loads((ROOT/'studio/sound/motion/Ascent.json').read_bytes())
 assert table['stage']==hashlib.sha256(model.read_bytes()).hexdigest()
 with (TEMP/'events.csv').open(encoding='utf-8-sig') as f:
  events={v['action']:v for v in csv.DictReader(f) if v['layer']=='Steps' and v['action'].startswith('3 ')}
 with (ROOT/'delivery/Review/Motion/Steps.csv').open(encoding='utf-8-sig') as f:
  samples={(r['actor'],r['foot'],int(r['frame'])):r for r in csv.DictReader(f)}
 camera=shots(3)['cam'][:,:3,3]
 marks=table['marks']
 solo=Isolate()
 walkers(solo,[3])
 assert len(marks)==len(events)==len(solo.takes)==34
 with sf.SoundFile(TEMP/'Steps-dry.wav') as stream:
  assert stream.channels==2 and stream.samplerate==FS
  for item,(tag,at,pan,vol,dry) in zip(marks,solo.takes):
   actor=item['actor'];side=item['foot'];t=item['frame'];f=item['first']
   assert tag==f'3 {actor} {side} f{t:.2f}'
   assert int(samples[(actor,side,f)]['support_points'])>0 and not int(samples[(actor,side,f-1)]['support_points'])
   assert 0.<t<=f+1 and t>=f-1 and item['gap_mm']<=.5
   eye=np.array([np.interp(t,1+np.arange(len(axis)),axis) for axis in camera.T])
   delta=np.array(item['point'])-eye
   dist=np.linalg.norm(delta)
   hit=(t-1.)/24+CUT[3]
   delay=at-hit
   assert abs(delay-dist/343.)<.1/FS
   assert abs(float(events[tag]['start'])-at)<.00001
   pad=nsm(.02)
   stream.seek(nsm(at)-pad)
   clip=stream.read(len(dry)+pad*2,dtype='float32')
   corr=sum(sig.correlate(clip[:,i],dry[:,i],mode='valid',method='fft') for i in (0,1))
   offset=int(np.argmax(corr)-pad)
   rel=float(corr[pad]/np.sum(dry**2))
   balance=float(level(rms(dry[:,1])/rms(dry[:,0])))
   assert np.sign(balance)==np.sign(pan)
   yield [actor,side,item['step'],f,t,item['gap_mm'],round(hit,6),round(at,6),round(dist,4),round(delay*1000.,3),round(pan,5),round(balance,3),round(vol,2),offset,round(rel,3)]
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--publish',action='store_true')
 a=p.parse_args()
 path=ROOT/('delivery/Review/Motion' if a.publish else 'work/audit')/'StoneSound.csv'
 rows=list(check())
 print('OFFSET max',max(abs(r[-2]) for r in rows),'RELATIVE min',min(r[-1] for r in rows),flush=True)
 if a.publish:assert max(abs(r[-2]) for r in rows)<=8
 path.parent.mkdir(exist_ok=True,parents=True)
 with path.open('w',encoding='utf-8-sig',newline='') as fp:
  w=csv.writer(fp)
  w.writerow('actor,foot,step,first,contact_frame,clearance_mm,hit_s,arrival_s,distance_m,delay_ms,pan,right_minus_left_dB,level_dB,offset_samples,relative_gain'.split(','))
  w.writerows(rows)

