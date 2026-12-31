"""Optical flow on delivered frames, in px per frame referred to 768 px width.
These are scene movements (including parallax and subject motion), separate
from the measurements of the actual cameras in rate.py. No flow is used in
rendering, resampling or finishing the pictures.
"""
from delivery import band,clean,marked
from board import *
import statistics,subprocess as sp
def ffprobe(path):
 return json.loads(sp.check_output(['ffprobe','-v','error','-show_entries','stream=index,codec_type,codec_name,width,height,duration,avg_frame_rate,nb_frames,sample_rate,channels,color_space:chapter=start_time,end_time:chapter_tags=title','-of','json',str(path)]))
def metadata(path,keys,review):
 r=ffprobe(path)
 v,=[s for s in r['streams']if s['codec_type']=='video']
 a,=[s for s in r['streams']if s['codec_type']=='audio']
 size=sum(shots[k]['frames']for k in keys)
 assert v['codec_name']=='h264' and (v['width'],v['height'])==(768,432+review*64)
 assert v['avg_frame_rate']=='24/1' and int(v['nb_frames'])==size and v['color_space']=='bt709'
 assert a['channels']==2 and a['sample_rate']=='48000' and a['codec_name']=='aac'
 for stream in [v,a]:assert abs(float(stream['duration'])-size/24)<.0005
 assert len(r.get('chapters',[]))==review*len(keys),r
 scan=json.loads(sp.check_output(['ffprobe','-v','error','-select_streams','v:0','-show_entries','stream=time_base:packet=pts,duration,flags','-of','json',str(path)]))
 num,den=map(int,scan['streams'][0]['time_base'].split('/'))
 ticks,rem=divmod(den,num*24)
 assert rem==0
 packets=sorted(scan['packets'],key=lambda h:int(h['pts']))
 assert len(packets)==size
 assert all(int(h['pts'])==i*ticks and int(h['duration'])==ticks for i,h in enumerate(packets))
 assert all('K' in packets[int(i)]['flags'] for i in np.cumsum([0]+[shots[k]['frames']for k in keys[:-1]]))
 f=0
 for k,q in zip(keys,r.get('chapters',[])):
  assert abs(float(q['start_time'])-f/24)<.0001
  f+=shots[k]['frames']
  assert abs(float(q['end_time'])-f/24)<.0001
  assert q['tags']['title'].split()==[name(k),k,shots[k]['label']]
 aud=sp.check_output(['ffmpeg','-nostdin','-v','error','-i',str(path),'-map','0:a','-c','copy','-f','hash','-hash','sha256','-'],text=True).strip()
 print(str(path),v['width'],v['height'],v['avg_frame_rate'],v['nb_frames'],a['duration'],'chapters',len(r.get('chapters',[])),aud,flush=True)
 (Path('log')/(Path(path).stem+'.json')).write_text(json.dumps(r,ensure_ascii=False,indent=1))
 return aud
def read_digits():
 # Locate the nearest glyph in each of the three mirror-frame digits and
 # every digit of the clock. White strokes are well separated from black.
 masks={}
 for i,n in enumerate([100,10,1]):
  x=round(378+10.24*i)
  masks[('F',x,10)]=[band('S01',d*n-1,0)[21:46,x:x+10,1]>132 for d in range(10)]
 for i,n in enumerate([864000,86400,14400,1440,240,24,10,1]):
  x=round(749-(11-i-i//2)*12.65)
  masks[('T',x,13)]=[band('S01',0,d*n)[21:46,x:x+13,1]>132 for d in range(3 if n==10 else 6 if n in [14400,240]else 10)]
 bank={key:np.array(arr)for key,arr in masks.items()}
 def verify(b,j,n):
  seen=''
  for (_,x,w),arr in bank.items():
   region=b[21:46,x:x+w,1]>132
   seen+=str(int(np.argmin(np.count_nonzero(arr!=region,axis=(1,2)))))
  expect='%03d'%(j+1)+tc(n).replace(':','')
  assert seen==expect,(seen,expect,n)
 return verify
def gray(im):
 if im.shape[1]!=768:im=cv.resize(im,(768,round(768/im.shape[1]*im.shape[0])),interpolation=cv.INTER_AREA)
 return cv.cvtColor(im,cv.COLOR_BGR2GRAY)
def flow(a,b):
 # Track feature points across adjacent exposures. Require consistency in
 # forward and backward projection. Use a spatial grid to avoid allowing
 # e.g. a light saber or a single busy window to dominate the distribution.
 p=cv.goodFeaturesToTrack(a,390,.003,11,blockSize=5)
 if p is None:return np.zeros(5)
 opt=dict(winSize=(19,19),maxLevel=3,criteria=(cv.TERM_CRITERIA_EPS|cv.TERM_CRITERIA_COUNT,16,.015))
 q,ok,e=cv.calcOpticalFlowPyrLK(a,b,p,None,**opt)
 z,back,_=cv.calcOpticalFlowPyrLK(b,a,q,None,**opt)
 keep=(ok.ravel()==1)&(back.ravel()==1)&(np.linalg.norm((z-p)[:,0],axis=1)<.9)&(e.ravel()<28.)
 if not keep.any():return np.zeros(5)
 coords=p[keep,0,:]
 cell=(coords[:,0]//96+8*(coords[:,1]//72)).astype(int)
 speed=np.linalg.norm(q[keep,0,:]-coords,axis=1)
 weights=1./np.maximum(4.,np.bincount(cell)[cell])
 idx=np.argsort(speed)
 return np.r_[len(speed),np.interp(np.array([.35,.5,.8,.95])*weights.sum(),weights[idx].cumsum()-.5*weights[idx],speed[idx])]
def stats(k,data):
 v=np.array(data)
 med=v[:,2];a=np.median(med)
 edge=np.median(med[:8]),np.median(med[-8:])
 smooth=np.median(np.lib.stride_tricks.sliding_window_view(med,7),axis=-1)
 # Compare neighbouring 6-frame windows as well as each step with a local
 # median. A hard cut never contributes to the measurement.
 speed=np.median(np.lib.stride_tricks.sliding_window_view(med,6),axis=-1)
 delta=np.abs(speed[6:]-speed[:-6])/(.4+(speed[6:]+speed[:-6])*.5)
 jump=np.abs(med-np.pad(smooth,3,mode='edge'))/(.4+np.pad(smooth,3,mode='edge'))
 metrics=[*edge,a,np.min(smooth),np.max(smooth),np.median(v[:,3]),np.max(delta),np.argmax(delta)+7,np.max(jump),np.argmax(jump)+2,int(np.min(v[:,0]))]
 metrics=[round(float(u),3)if type(u) in [np.float64,float]else int(u) for u in metrics]
 print(name(k),k,' '.join(map(str,metrics)),flush=True)
 return [name(k),k,*metrics]
def analyse(keys,movies=None,sources=False):
 prefix=('Origin'if sources else 'Probe'if movies is None else 'Screen'if len(keys)==27 else 'Test')
 if sources:
  readers={'S':get('../delivery/Film/Temple_at_Dusk_HD.mp4'),'J':get('../Journey/preview/Architectural_Journey_Preview.mp4')}
 elif movies:
  assert metadata(movies[0],keys,False)==metadata(movies[1],keys,True)
  verify=read_digits()
  plain,review=(get(str(p))for p in movies)
 else:from print import pic
 cards=[];gallery=[];report=[];vectors=[];errs=[];lums=[];n=0
 for pos,k in enumerate(order):
  N=shots[k]['frames']
  if k not in keys:n+=N;continue
  if sources:
   rd=readers[k[0]];rd.set(cv.CAP_PROP_POS_FRAMES,shots[k]['off'])
  values=[];last=None
  for f in range(N):
   if sources:
    ok,im=rd.read();assert ok
   elif movies:
    ok,im=plain.read();ok2,r=review.read();assert ok and ok2
    verify(r[432:],f,n)
    er=cv.mean(cv.absdiff(r[432:],band(k,f,n)))[:3];eb=cv.mean(cv.absdiff(r[:432],im))[:3]
    errs.append((float(np.mean(er)),float(np.mean(eb))))
    assert errs[-1][0]<4 and errs[-1][1]<4,(k,f,n,errs[-1])
    if f in [0,N//2,N-1]:cards.append((im,name(k)+'   '+k+'   '+tc(n)))
    if f==N//2:gallery.append((im,name(k)+'  '+k+'      '+tc(n-f)))
    if f==0 or (f+1)==N:
     thumb=Path('cache/edges');thumb.mkdir(exist_ok=True)
     cv.imwrite(str(thumb/(name(k)+('a'if f==0 else 'z')+'.jpg')),im,[cv.IMWRITE_JPEG_QUALITY,94])
    if f==0 or f==N-1 or f==18 or f==N//2:assert np.std(im)>3
   else:im=pic(k,f)
   gr=gray(im)
   lums.append((float(gr.mean()),float(gr.std())))
   if last is not None:
    diff=cv.mean(cv.absdiff(last,gr))[0]
    if not sources:assert diff>.003,(k,f,diff)
    v=flow(last,gr)
    values.append(v);vectors.append([name(k),k,tc(n),f+1,int(v[0]),*[round(float(u),4)for u in v[1:]],round(diff,4)])
   last=gr;n+=1
  report.append(stats(k,values))
  if cards and ((pos+1)%9==0 or k==keys[-1]):table(prefix+str((pos//9)+1),308,3,cards);cards=[]
 if movies:
  assert not review.read()[0] and not plain.read()[0]
  print('Max band/body error',np.max(errs,axis=0),'min avg/std luma',np.min(lums,axis=0),flush=True)
  assert min(z[1]for z in lums)>3.
  table(prefix+'Overview',352,3,gallery)
  if len(keys)==27:
   Path('study/ScreenOverview.jpg').replace('media/Overview.jpg')
 path='cut/' if prefix=='Screen'else 'log/'
 for tag,columns,records in [('','镜号 来源号 首8帧 尾8帧 全镜中位数 七帧中位数最小 七帧中位数最大 P80中位数 相邻六帧窗口最大相对变化 窗口交界帧 单步最大相对偏差 对应帧 最少追踪点',report),('Samples','镜号 来源号 时间码 镜内帧 追踪点 P35 P50 P80 P95 平均亮度绝对差',vectors)]:
  with open(path+prefix+tag+'.csv','w',encoding='utf-8-sig')as f:
   w=csv.writer(f);w.writerow(columns.split());w.writerows(records)
 print('OK',prefix,len(report),len(vectors),flush=True)
if __name__=='__main__':
 if '--trial'in sys.argv:analyse(order[:2],['cache/demo.mp4','cache/timer.mp4'])
 elif '--sources'in sys.argv:analyse(order,sources=True)
 elif '--raw'in sys.argv:analyse(sys.argv[2:])
 else:analyse(order,[clean,marked])

