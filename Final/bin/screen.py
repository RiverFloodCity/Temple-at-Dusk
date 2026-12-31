"""Check a real-time FFplay run, with both streams decoded together, in a
headless audio and video sink. The check measures cadence and decode
coverage. It cannot say how pleasing the artistic result will be.
Use an ordinary player and the contact sheets for visual grading.
"""
import re,os,subprocess as sp,json,argparse,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def project(movie):
 stream=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',movie]))['streams']
 v,=filter(lambda s:s['codec_type']=='video',stream)
 a,=filter(lambda s:s['codec_type']=='audio',stream)
 assert a['sample_rate']=='48000' and a['channels']==2
 assert v['avg_frame_rate']=='24/1'
 frames=int(v['nb_frames'])
 t=time.monotonic()
 result=sp.run(['ffplay','-loglevel','info','-hide_banner','-threads','3','-filter_threads','2','-autoexit','-sync','audio','-noframedrop','-nostats','-vf','showinfo',movie],
  env={**os.environ,'SDL_AUDIODRIVER':'dummy','SDL_VIDEODRIVER':'dummy','SDL_RENDER_DRIVER':'software'},capture_output=True,text=True)
 elapsed=time.monotonic()-t
 if result.returncode:raise RuntimeError(result.stderr[-740:])
 # Keep the two traces separate: interleaved stdout from ashowinfo and
 # showinfo can split a timing row. The audio probe decodes every AAC block.
 blocks=sp.check_output(['ffprobe','-v','error','-select_streams','a:0','-show_frames','-show_entries','frame=pts,nb_samples','-of','csv=p=0',movie],text=True)
 audio=[(i,*map(int,line.split(',')[:2]))for i,line in enumerate(blocks.splitlines())if line]
 target=ROOT/'log/playback';target.mkdir(exist_ok=True,parents=True)
 rows=r'(?<![a-z])n:\s*(\d+)\s+pts:\s*(-?\d+)\s+pts_time:'
 vt=[(int(g[1]),int(g[2]),float(g[3])) for g in re.finditer(rows+r'([\d.]+)\s+duration:',result.stderr)]
 print(movie.name,'wall',round(elapsed,3),'frames',len(vt),vt[:1],vt[-1:],'audio',len(audio),audio[:1],audio[-1:],flush=True)
 assert len(vt)==frames and all(n==j for j,(n,t,_) in enumerate(vt))
 # FFplay may rescale timestamps to a 1/24 filter time base.
 unit=vt[1][1]-vt[0][1]
 assert unit>0 and all(t==unit*n for n,t,_ in vt)
 assert all(abs(seconds-n/24.)<.001 for n,_,seconds in vt)
 assert audio and audio[0][1]==0 and all(n==j and (not j or p==audio[n-1][1]+audio[n-1][2]) for j,(n,p,s) in enumerate(audio))
 samples=audio[-1][1]+audio[-1][2]
 assert frames*2000<=samples<frames*2000+1024,samples
 record=dict(movie=movie.name,wall_s=round(elapsed,5),images=frames,first=vt[0][2],last=vt[-1][2],expected_s=frames/24.,
  audio_blocks=len(audio),decoded_per_channel=samples,codec_padding=samples-frames*2000,decoder='FFplay and FFprobe (audio frames)',picture='SDL dummy',sound='SDL dummy',timestamp_gaps=0)
 (target/(movie.stem+'.json')).write_text(json.dumps(record,indent=1)+'\n')
 return record
if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('movies',type=Path,nargs='+')
 for m in p.parse_args().movies:project(m)

