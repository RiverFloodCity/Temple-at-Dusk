"""Check the delivered cut against Blender, finished shots and sound."""
from master import *
import soundfile as sf
def inspect(path):
 assert path==hd;mark=False
 v=check(path,total,1920,1080,'h264','yuv420p')
 assert v['color_space']=='bt709'
 data=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-show_chapters','-of','json',str(path)]))
 a,=[s for s in data['streams'] if s['codec_type']=='audio']
 assert abs(float(a['duration'])-150.5)<.002 and int(a['sample_rate'])==48000 and a['channels']==2
 assert len(data['chapters'])==26*mark
 for k,c in zip(order,data['chapters']):
  assert abs(float(c['start_time'])-advance[k]/24)<.001 and c['tags']['title'].split()==[name(k),k,shots[k]['label']]
 packets=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','packet=pts,duration,flags','-of','json',str(path)]))['packets']
 pts=sorted(packets,key=lambda p:int(p['pts']))
 assert len(pts)==total and v['time_base']=='1/24000'
 assert all(int(p['pts'])==n*1000 and int(p['duration'])==1000 for n,p in enumerate(pts))
 assert all('K' in pts[n]['flags'] for n in advance.values())
 audio=sp.check_output(['ffmpeg','-v','error','-i',str(path),'-map','0:a','-c','copy','-f','hash','-hash','sha256','-'],text=True).strip()
 say('CHECK',path,v['nb_frames'],v['pix_fmt'],len(data['chapters']))
 return dict(info=v,audio=audio,chapters=len(data['chapters']),sha=digest(path))
def cameras():
 src=read('../Conform/cut/Shots.csv')
 assert len(list(Path('shots').glob('C??_*.blend')))==26
 assert not any(Path('frames').glob('C11*'))
 assert len(list(Path('reels').glob('C??.mp4')))==26
 used=0
 for k in order:
  assert done(k)
  a=next(d for d in src if d['来源号']==k)
  assert Path(a['分场文件']).is_file() and Path(a['分场文件']).stat().st_size>1024
  r={int(row[0]):row for row in [json.loads(line)for line in Path('log',k+'_onsite.jsonl').read_text().splitlines()]}
  N=shots[k]['frames'];assert sorted(r)==list(range(N))
  first=int(a['现场首帧'])
  approved={int(row[0]):row for row in [json.loads(line)for line in Path('../Conform/log',k+'_onsite.jsonl').read_text().splitlines()]}
  for i in range(N):
   assert r[i][1]==first+i and np.allclose(r[i],approved[i],atol=.00001,rtol=1e-6)
  used+=N
 assert used==3612
 say('CAMERAS',used)
def images():
 pairs=[];cut=[];last=None;idx=0
 rd=get(str(hd))
 diff=[]
 for k in order:
  N=shots[k]['frames']
  for f in range(N):
   ok,img=rd.read();assert ok
   p=cv.resize(img,(448,252),interpolation=cv.INTER_AREA)
   if f==N//2:
    pairs.append((img,name(k)+'   '+k+'     '+tc(advance[k])))
   if f in [0,N//2,N-1]:
    ref=cv.imread('study/%s_%03d.jpg'%(name(k),f))
    assert cv.absdiff(p,cv.resize(ref,(448,252),interpolation=cv.INTER_AREA)).mean()<9
    if k in ('J34','S10','S11'):cut.append((img,name(k)+'     '+tc(idx)))
   assert p.std()>5 and (last is None or cv.absdiff(p,last).mean()>.01)
   last=p;idx+=1
 assert not rd.read()[0] and idx==total

 table('Training',384,3,cut)
 table('Film',384,4,pairs)
 Path('study/Film.jpg').replace('media/Overview.jpg')
 say('PLAYOUT',idx)
def run():
 cameras()
 files={p.name:inspect(p) for p in [hd]}
 assert len({i['audio']for i in files.values()})==1
 assert sf.info(sound).frames==7224000
 images()
 Path('log/Final.json').write_text(json.dumps(files,indent=1))
 say('VERIFIED')
if __name__=='__main__':run()

