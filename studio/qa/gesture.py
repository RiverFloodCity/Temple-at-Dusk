"""Read shoulder, elbow and wrist trajectories from cold .blend files.
Example: blender -b --factory-startup --disable-autoexec -P studio/qa/gesture.py -- --publish
The old trial is optional. It can be read from the enclosed comparison CSV.
Distances are expressed in the seated pelvis / standing hip frame, in mm.
+X points away from the torso on the current side. +Y points forwards.
"""
import bpy as b
from pathlib import Path
import csv,sys,os,json,math,hashlib,argparse
ROOT=Path(__file__).resolve().parents[2]
public=ROOT/'delivery/Review/Motion'
old=ROOT/'delivery/Before'
keys={'S06':{'Eran':'安纳金','Oren':'欧比旺','Issa':'阿索卡','Nalo':'同行武士'},
      'S13':{'Sora':'卢米娜拉','Issa':'巴丽丝','Milo':'卡尔','Kei':'浅衣幼徒','Rani':'褐衣幼徒'}}
fields=['shot','performer','character','side','edition','frame','time_s','humerus_deg','x_shoulder','y_shoulder','z_shoulder',
        'x_elbow','y_elbow','z_elbow','x_wrist','y_wrist','z_wrist','blend_sha256']
def capture(p,shot,which,count=144,roles=None):
 with p.open('rb') as f:
  h=hashlib.sha256()
  for block in iter(lambda:f.read(1<<20),b''):h.update(block)
  sign=h.hexdigest()
 b.ops.wm.open_mainfile(filepath=str(p),load_ui=False,use_scripts=False)
 s=b.context.scene
 for o in s.objects:
  if o.type=='MESH':o.hide_viewport=True
 print('Tracking',p.name,which,s.frame_end,flush=True)
 roles=roles or keys[shot]
 actors={n:b.data.objects[n+'  •  performance'] for n in roles}
 assert s.frame_start==1 and s.frame_end==count and s.render.fps==24
 for f in range(1,count+1):
  s.frame_set(f)
  for n,a in actors.items():
   t=a.pose.bones
   floor=t['Base'].bone.matrix_local@t['Base'].matrix.inverted()
   chest=t['Chest'].bone.matrix_local@t['Chest'].matrix.inverted()
   for side,sigma in (('L',1.),('R',-1.)):
    up=t['Arm.'+side];down=t['Sleeve.'+side]
    # Angle from the sagittal plane in thorax space. No trunk sway or global yaw.
    lateral=(chest.to_3x3()@(up.tail-up.head)).normalized().x*sigma
    angle=round(math.degrees(math.asin(min(1.,max(-1.,lateral)))),2)
    def point(v):
     q=floor@v
     return [round(x*1000,2) for x in (sigma*q.x,-q.y,q.z)]
    row=[shot,n,roles[n],side,which,f,round((f-1)/24.,6),angle,*point(up.head),*point(down.head),*point(down.tail),sign]
    yield row
def readout(r):
 # Two more measurements from rigid links. Both poses are in the same
 # metric root space. Flexion is zero for an extended arm.
 p=list(map(float,r[8:17]))
 arm=[p[i+3]-p[i] for i in range(3)]
 forearm=[p[i+6]-p[i+3] for i in range(3)]
 dot=sum(x*y for x,y in zip(arm,forearm))/(math.hypot(*arm)*math.hypot(*forearm))
 angle=math.degrees(math.acos(min(1.,max(-1.,dot))))
 return [round(float(r[7]),1),round(float(r[15])),round(float(r[11])),round(float(r[14])),round(angle,1)]

def build(args):
 out=public if args.publish else ROOT/'work/audit/gestures'
 out.mkdir(parents=True,exist_ok=True)
 release=public/'Tracks.csv';rows=[]
 for shot,names in keys.items():
  src=args.original/(shot+'.blend')
  if src.exists():rows.extend(capture(src,shot,'before'))
  else:
   with release.open(encoding='utf-8-sig') as f:
    rows.extend(r for r in csv.reader(f) if r[0]==shot and r[4]=='before')
  rows.extend(capture(ROOT/'delivery/Blender'/(shot+'.blend'),shot,'print'))
 data={}
 for r in rows:
  shot,n,ch,side,ed,f=r[:6]
  actor=data.setdefault(shot,{}).setdefault(n,{'label':ch})
  tab=actor.setdefault(side,{}).setdefault(ed,[])
  assert len(tab)==int(f)-1
  tab.append(readout(r))
 assert len(rows)==sum(len(x) for x in keys.values())*144*4
 with (out/'Tracks.csv').open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(fields);w.writerows(rows)
 code=(ROOT/'delivery/Documentation' if args.publish else out)/'tracking.js'
 code.write_text('window.GESTURES='+json.dumps(data,ensure_ascii=False,separators=(',',':'))+';\n',encoding='utf-8')
 print('Traces',len(rows),out,flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser()
 ap.add_argument('--publish',action='store_true')
 ap.add_argument('--original',type=Path,default=old)
 build(ap.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []))
 sys.stdout.flush();os._exit(0)
