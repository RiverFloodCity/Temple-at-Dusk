"""Verify the compressed picture data at each edit without re-encoding it.

Run after studio/post/master.py master and studio/post/reduction.py all --join.
This complements the decoded checks in timeline.py. The source comparison
also requires the editor's temporary shot reels under work/cut.
"""
from pathlib import Path
import hashlib,sys,json,subprocess as sp,csv,argparse,os
ROOT=Path(__file__).resolve().parents[2]
MOVIES=ROOT/'delivery/Film'
DEST=ROOT/'delivery/Documentation/Ledger'
WORK=ROOT/'work/cut'
EDIT=ROOT/'studio/shots.csv'
PICS={'UHD':MOVIES/'Temple_at_Dusk_UHD.mp4','HD':MOVIES/'Temple_at_Dusk_HD.mp4',
      'TC':ROOT/'delivery/Review/Temple_at_Dusk_TC.mp4'}
def sha(p):
 with p.open('rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()
def digest(rows):
 return hashlib.sha256(b''.join(bytes.fromhex(t) for t in rows)).hexdigest()
def packets(f,fmt):
 q=['ffmpeg','-nostdin','-hide_banner','-v','error','-threads','1','-i',str(f)]
 if fmt=='AAC':
  q+=['-map','0:a:0','-c:a','copy']
 else:
  bsf='hevc_mp4toannexb,filter_units=pass_types=0-31' if fmt=='UHD' else 'h264_mp4toannexb,filter_units=pass_types=1-5'
  q+=['-map','0:v:0','-c:v','copy','-bsf:v',bsf]
 raw=sp.run(q+['-f','framehash','-hash','sha256','pipe:1'],text=True,capture_output=True,check=True)
 if raw.stderr:raise ValueError(raw.stderr)
 out=[]
 for ln in raw.stdout.splitlines():
  if not ln or ln[0]=='#':continue
  fields=ln.split(',')
  # AAC priming has skip-sample side data. This digest concerns the payload.
  if len(fields)>6 and not fields[6].strip().startswith('S='):raise ValueError(ln)
  if len(fields)<6 or len(fields[5].strip())!=64 or int(fields[4])<1:raise ValueError(ln)
  out.append(fields[5].strip())
 if not out:raise ValueError(f'No samples in {f.name}')
 return out
def scan(movie,fmt,base,edit,masters):
 film=packets(movie,fmt)
 if len(film)!=sum(n for _,n in edit):raise ValueError(('length',fmt,len(film)))
 temp=base if fmt=='UHD' else base/fmt
 cursor=0
 info=[]
 for s,n in edit:
  sub=temp/(s+'.mp4')
  if masters and sha(sub)!=masters[s][fmt]:raise ValueError((s,fmt,'source'))
  ref=packets(sub,fmt)
  if len(ref)!=n:raise ValueError((s,fmt,len(ref)))
  seg=film[cursor:cursor+n]
  if seg!=ref:raise ValueError((s,fmt,'mismatch',next(j for j,(a,b) in enumerate(zip(ref,seg)) if a!=b)))
  info.append({'shot':s,'length':n,'first':cursor+1,'data':digest(seg)})
  cursor+=n
 print(fmt,cursor,'picture packets from',len(edit),'cuts match',flush=True)
 return {'file':movie.name,'vcl_sha256':digest(film),'length':cursor,'reels':info}
def main():
 parser=argparse.ArgumentParser(description=__doc__)
 act=parser.add_mutually_exclusive_group()
 act.add_argument('--publish',action='store_true')
 act.add_argument('--study',type=Path,help='20-frame tests from S25, S02 and S03')
 a=parser.parse_args()
 if a.study:
  for view in ['HD','TC']:
   scan(a.study/(view+'_study.mp4'),view,a.study,[(s,20) for s in ('S25','S02','S03')],None)
  return
 with EDIT.open(encoding='utf-8-sig') as fp:
  edit=[(i['id'],int(i['seconds'])*24) for i in csv.DictReader(fp)]
 if len(edit)!=26 or sum(v for s,v in edit)!=3576:raise ValueError('Check the edit list')
 docs={}
 delta={}
 frame=0
 for s,n in edit:
  r=json.loads((WORK/'rgb16'/(s+'.json')).read_bytes())
  k=r['basis']
  if (k['shot'],k['start'],k['length'],r['first'],r['last'])!=(s,frame,n,1,n):raise ValueError((s,'stale receipt'))
  docs[s]={q:r['result'][q]['sha256'] for q in ['HD','TC']}
  docs[s]['UHD']=k['UHD']
  frame+=n
  delta[s]=r['drift']
 output={'method':'One hash per compressed picture in decode order after removal of non-VCL units and conversion to Annex B. Each reel and full-picture digest is SHA-256 of the binary hashes in sequence. Compare the three AAC streams packet by packet. Separately compare eight numerical image statistics during preparation of viewing copies.',
 'max_stat_difference_by_shot':delta}
 track=None
 for view,path in PICS.items():
  output[view]=scan(path,view,WORK/('master' if view=='UHD' else 'rgb16'),edit,docs)
  audio=packets(path,'AAC')
  first=sp.check_output(['ffprobe','-loglevel','error','-read_intervals','%+#16','-select_streams','a:0','-show_packets','-of','json',path])
  lead=json.loads(first)['packets'][0]
  padding=(lead['pts'],lead['duration'],lead.get('side_data_list',[]))
  if track is not None and padding!=previous:raise ValueError((view,'audio priming'))
  previous=padding
  if track is not None and track!=audio:raise ValueError((view,'AAC packets'))
  track=audio
 output['audio']={'priming':previous,'packets':len(track),'sha256':digest(track)}
 print('Matching audio',len(track),'packets',flush=True)
 target=DEST if a.publish else ROOT/'work/audit'
 target.mkdir(parents=True,exist_ok=True)
 part=target/'PictureLock.tmp'
 part.write_text(json.dumps(output,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
 part.replace(target/'PictureLock.json')
if __name__=='__main__':main()

