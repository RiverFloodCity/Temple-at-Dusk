"""Build the listening room data. Read a handpicked sequence of real
negatives, a measured camera trajectory and the released 24-bit track.
Preview mode never writes the public index.
"""
from pathlib import Path
import sys,argparse,json,hashlib,wave
import numpy as np
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'studio'))
from northline import *
doc=root/'delivery/Documentation'
ledger=doc/'Ledger'
wav=root/'delivery/Film/NorthLight.wav'
work=root/'work/trajectory'
out=root/'delivery/Review/Architecture/North'
def sig(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def levels():
 with wave.open(str(wav)) as w:
  assert w.getframerate()==48000 and w.getnchannels()==2 and w.getsampwidth()==3
  assert w.getnframes()==FRAME_COUNT*2000
  amp=[]
  for i in range(FRAME_COUNT//3):
   block=np.frombuffer(w.readframes(6000),'u1').reshape(-1,2,3).astype('i')
   audio=np.bitwise_or.reduce(block<<np.array([8,16,24],dtype='i'),axis=2)/2**31
   power=np.sqrt((audio*audio).mean())
   amp.append((power**.72)*(np.max(abs(audio))**.28))
  # One gain and one gamma curve over the entire walk. No gain riding.
  x=np.asarray(amp)
  norm=max(float(np.max(x)),1.e-8)
  return np.rint(np.power(x/norm,.705)*255).astype('i').tolist()
def draw(preview):
 path=np.genfromtxt(ledger/'NorthLight.csv',skip_header=1,delimiter=',')
 assert path.shape==(FRAME_COUNT,8)
 data=np.rint(path[:,[2,3,4,6]]*100).astype('i')
 assert np.all(np.diff(data[:,0])>=0)
 if preview:
  contacts=sorted(int(p.stem[6:]) for p in (work/'look').glob('North_*.png'))
  contacts=[i for i in contacts if i not in (2,3)]
  target=work/'mock.js'
 else:
  table=json.loads((ledger/'Walk/Contact.json').read_bytes())
  assert table['source']['files']['NorthLight.blend']==sig(root/'delivery/Blender/NorthLight.blend')
  contacts=[]
  for card in table['plates']:
   p=out/card['filename'];f=card['frame']
   assert p.name==f'North_{f:04}.png' and card['picture']==sig(p) and card['screen']==sig(p.with_suffix('.jpg'))
   contacts.append(f)
  assert tuple(contacts)==CONTACTS
  assert all(f in contacts for f,_,_,_ in STATIONS)
  target=doc/'north-data.js'
 speech=[dict(first=f,title=title,line=cap,room=room) for f,title,cap,room in STATIONS]
 record=dict(sound=sig(wav),duration=FRAME_COUNT//24,pace=data.tolist(),wave=levels(),stops=speech,shots=contacts,trial=bool(preview))
 if not preview:
  movie=root/'delivery/Film/NorthLight.mp4'
  passport=ledger/'Passage.json'
  if movie.exists() or passport.exists():
   take=json.loads(passport.read_bytes())
   assert take['source']['clock']==FRAME_COUNT and take['audio_sha256']==record['sound']
   assert [tuple(c) for c in take['chapters']]==CHAPTERS
   assert all(take['source']['files'][Path(k).stem]==v for k,v in table['source']['files'].items())
   record['motion']=dict(path='Film/NorthLight.mp4',sha256=sig(movie),space=take['source']['space'])
 target.write_text('window.NORTH='+json.dumps(record,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
 print(len(contacts),'photos',len(speech),'stops',len(record['wave']),'columns',target)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('--preview',action='store_true')
 draw(p.parse_args().preview)
