"""Cold comparison plates. Run with Blender -b --factory-startup
--disable-autoexec -P studio/qa/classwork.py -- --publish
Inputs are the paired source files in delivery/Before and delivery/Blender.
This does not change a rig. The last two fields report forearm flexion
(0 degrees when straight) and the rate of change of the wrist position
in pelvis coordinates. The first sample has no preceding frame.
"""
import sys,os,csv,math,statistics as st,argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from gesture import ROOT,capture,readout,fields
drill={'Sora':'卢米娜拉','Kei':'浅衣幼徒','Milo':'卡尔','Rani':'褐衣幼徒','Pell':'同班幼徒','Nima':'同班幼徒','Tero':'同班幼徒','Issa':'巴丽丝'}
def classwork(args):
 target=ROOT/('delivery/Review/Motion' if args.publish else 'work/audit')
 target.mkdir(parents=True,exist_ok=True)
 data=[]
 for shot,n,cast in [('S10',144,drill),('S11',120,{'Kei':'浅衣幼徒'})]:
  for series,source in [('before','delivery/Before'),('print',args.stage)]:
   previous={};p=ROOT/source/(shot+'.blend')
   subset=[]
   for row in capture(p,shot,series,n,cast):
    k=row[1],row[3]
    v=row[14:17]
    speed=round(math.dist(previous[k],v)*.024,4) if k in previous else ''
    previous[k]=v
    flex=readout(row)[4]
    subset.append(row+[flex,speed])
   assert len(subset)==n*2*len(cast)
   if shot=='S10':
    r=[u for u in subset if u[1]=='Sora' and u[3]=='R']
    print(shot,series,'R elbow F30',r[29][-2],'F66-144 mean humerus',round(st.mean(u[7] for u in r[65:]),2),'F79',r[78][7],flush=True)
   for hand in 'LR':
    k=[u for u in subset if u[1]=='Kei' and u[3]==hand]
    print(shot,series,'Kei',hand,'peak flexion',max((u[-2],u[5]) for u in k),'F47',k[46][-2],flush=True)
   data+=subset
 dest=target/'Practice.csv'
 with dest.with_suffix('.tmp').open('w',encoding='utf-8-sig',newline='') as fp:
  out=csv.writer(fp)
  out.writerow(fields+['elbow_deg','wrist_velocity_pelvis_m_s'])
  out.writerows(data)
 dest.with_suffix('.tmp').replace(dest)
 print(dest,len(data),flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('--publish',action='store_true')
 p.add_argument('--stage',default='delivery/Blender')
 args=p.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
 if args.publish:assert args.stage=='delivery/Blender'
 classwork(args)
 sys.stdout.flush();os._exit(0)

