"""Measure direct cue positions on the two dry stems. No film processing.
Reprint the -dry.wav files via studio/sound/mix.py --stems before measuring.
"""
from pathlib import Path
import argparse,sys,hashlib,csv,json
import numpy as np
import soundfile as sf
import scipy.signal as ss
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'sound'))
from acoustics import Stage,CUT,FS,ROOT,TEMP,HERE,nsm
import inhabitants
from floor import shots
class Capture(Stage):
 def __init__(self,layer):
  self.rows=[]
  self.layer=layer
 def lay(self,name):
  self.active=name==self.layer
 def put(self,t,x,vol,pan=0.,room=None,wet=-8.,tag='',env=1.,lp=None):
  if not self.active:return
  if not tag.startswith('sleeves S') and tag!='small wax pop':return
  self.layers={};self.events=[];self.label=self.layer
  self.dry=np.zeros((len(x),2),'f')
  super().put(0,x,vol,pan,None,wet,tag,env,lp)
  self.rows.append((tag,t,self.dry))
def measure(stem,offset,ref):
 # Search the input PCM independently in each channel over +/- 80 ms.
 half=round(.08*FS)
 stem.seek(offset-half)
 y=stem.read(len(ref)+2*half,dtype='float64')
 assert len(y)==len(ref)+2*half
 lag=[]
 gains=[]
 for chan in range(2):
  r=ref[:,chan].astype(float)
  s=ss.correlate(y[:,chan],r,mode='valid',method='fft')
  peak=int(np.argmax(s))
  lag.append(peak-half)
  gains.append(float(s[peak]/np.sum(r*r)))
 L,R=np.mean(ref.astype(float)**2,axis=0)
 pan=(R-L)/(L+R)
 return lag,gains,pan
def acoustic(n,loc):
 q=shots(n)
 rel=loc-q['cam'][:,:3,3]
 eye=np.einsum('ni,nij->nj',rel,q['cam'][:,:3,:3])
 d=np.linalg.norm(rel,axis=1)
 pos=2.*q['focal']*eye[:,0]/np.maximum(.01,-eye[:,2])
 if 'shift' in q:pos-=q['shift'][:,0]*2.
 pan=np.clip(.7*eye[:,0]/d+.57*np.clip(pos,-1.,1.),-.83,.83)
 return np.arange(1.,len(eye)+1.),d,(1.+pos)*.5,pan
def candles():
 src=Capture('Presence')
 inhabitants.presence(src)
 assert len(src.rows)==4
 lamp=json.loads((HERE/'motion/Tapers.json').read_bytes())
 with (ROOT/'delivery/Blender/S14.blend').open('rb') as file:
  assert hashlib.file_digest(file,'sha256').hexdigest()==lamp['sha256']
 e=np.array(lamp['luminous_power'])
 with sf.SoundFile(TEMP/'Presence-dry.wav') as file:
  assert file.samplerate==FS and file.channels==2
  for (burn,f),(_,t,sig) in zip([(2,13.5),(1,37.5),(2,79.5),(3,117.5)],src.rows):
   k=burn-1;i=int(f-2.5)
   growth=(e[i+3,k]-e[i,k])/e[:,k].mean()
   pos,d,x,p=acoustic(14,np.array(lamp['position_m'][k]))
   dist=float(np.interp(f,pos,d));xx=np.interp(f,pos,x)
   stamp=nsm(CUT[14]+(f-1.)/24.+dist/343.)
   assert stamp==nsm(t) and .28<xx<.45 and growth>.04
   lag,g,pan=measure(file,stamp,sig)
   assert abs(pan-np.interp(f,pos,p))<1e-5 and max(map(abs,lag))<=1 and min(g)>.8
   yield ['S14',f,'flame '+str(burn),round(xx,4),round(dist,3),round(dist/343.*1e3,3),round(stamp/FS,6),round(pan,5),*lag,*np.round(g,4),round(growth,4)]
def sleeves():
 src=Capture('Cloth')
 inhabitants.clothturns(src)
 checks={3:[15,87],5:[32,86,143],7:[19,76],10:[20,63,112],13:[41,82,126],16:[45,85,125],17:[6,29,57,88,108,131,158],18:[15,40,76,93]}
 with sf.SoundFile(TEMP/'Cloth-dry.wav') as file:
  assert file.samplerate==FS and file.channels==2
  for n,be in checks.items():
   q=shots(n)
   names=inhabitants.movement[n].split()
   cues=[r for r in src.rows if r[0]=='sleeves S%02d'%n]
   assert len(names)==len(cues)==len(be)
   for f,who,(_,t,sig) in zip(be,names,cues):
    loc=q['xyz'][list(q['names']).index(who),:,2:4].mean(axis=1)
    pos,d,x,angle=acoustic(n,loc)
    u=f+np.arange(len(sig))/FS*24.
    dist=np.interp(f+.36*(u[-1]-f),pos,d)
    stamp=nsm(CUT[n]+(f-1.)/24.+dist/343.)
    assert stamp==nsm(t)
    lag,g,pan=measure(file,stamp,sig)
    target=np.average(np.interp(u,pos,angle),weights=np.sum(sig.astype(float)**2,axis=1))
    assert max(map(abs,lag))<=1 and min(g)>.7 and abs(pan-target)<1e-5,(n,f,lag,g,pan,target)
    yield ['S%02d'%n,f,who,round(float(x[f-1]),4),round(dist,3),round(dist/343.*1e3,3),round(stamp/FS,6),round(pan,5),*lag,*np.round(g,4),'']
def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--publish',action='store_true')
 a=p.parse_args()
 rows=[*candles(),*sleeves()]
 out=ROOT/('delivery/Documentation/Ledger' if a.publish else 'work/audit')/'Quiet.csv'
 out.parent.mkdir(parents=True,exist_ok=True)
 with out.open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f)
  w.writerow('scene frame source u_at_start metres delay_ms arrival_s pan_power lag_samples_L lag_samples_R gain_L gain_R three_frame_relative_rise'.split())
  w.writerows(rows)
 print('cues',len(rows),'max lag',max(abs(y) for x in rows for y in x[8:10]),'min gain',min(g for x in rows for g in x[10:12]))
if __name__=='__main__':main()
