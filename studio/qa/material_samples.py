"""Test architectural edges and reflections on the actual 4K gate at adjacent exposure times.
From the project root, run studio/qa/material_samples.py plan for a list or
use "print 25" to repeat both frames at the three planned densities. CPU by
default. With --gpu the regular Blender renderer performs its availability check.
The production choices appear separately in Ledger/Sampling.csv.

Identical bounces, motion blur and sampling sequence. Reference C has a higher sample cap,
stricter error threshold and a higher adaptive floor. It is a comparison, not ground truth.
Echo structure, grain, vignetting and cast trims must not be measured as sample error.
"""
from pathlib import Path
import argparse,json,csv,sys,shutil,hashlib,subprocess as sp,os,time
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'studio/post'))
from stock import np,cv,display,exr,linear,expose
cv.setNumThreads(1)
exr.set_global_thread_count(1)
place=root/'work/material_samples'
tests={18:(65,1776,1376,'Reflected medallion'),16:(125,1780,576,'Frame and skyline'),
 17:(85,1736,952,'Inlaid marble'),15:(57,1632,555,'Lift threshold'),
 14:(70,1216,880,'Baffle at dusk'),25:(55,1072,1576,'Windfall in the lee'),
 4:(68,1872,592,'Distant roofline'),24:(132,507,714,'Shuttle door and rail'),
 12:(68,1500,348,'Crown in the sun'),9:(62,2890,705,'Archive spines and plinth')}
width,height=640,480
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def specs(n):
 s='S%02d'%n
 f,x,y,label=tests[n]
 iso={"S04":[67,6,0.032],"S06":[80,7,0.026],"S08":[78,7,0.026],"S09":[76,7,0.027],"S11":[78,7,0.026],"S12":[65,6,0.031],"S14":[76,7,0.026],"S15":[67,6,0.032],"S16":[68,6,0.031],"S17":[68,6,0.03],"S18":[66,6,0.032],"S19":[80,7,0.025],"S20":[80,7,0.025],"S21":[84,7,0.025],"S24":[76,7,0.028],"S25":[72,7,0.027],"S26":[80,7,0.025]}
 base=iso[s]
 second=[max(94,round(base[0]*1.38)),10,min(.020,round(base[2]*.701,3))]
 reference=[200,16,.011]
 return dict(shot=s,region=[x,y,width,height],frames=[f,f+1],area=label,profile=dict(A=base,B=second,C=reference))
def shoot(a,n):
 item=specs(n)
 k=item['shot']
 at=place/k
 blend=Path('delivery/Blender',k+'.blend')
 item.update(model=sha(blend),device='CPU' if a.cpu else 'GPU')
 with (root/'delivery/Documentation/Ledger/Files.csv').open(encoding='utf-8-sig',newline='') as fp:
  expected={r[0]:r[8] for r in csv.reader(fp) if len(r)>8}
 assert item['model']==expected[str(blend)], 'Published stage has changed'
 at.mkdir(parents=True,exist_ok=True)
 mark=at/'take.json'
 if mark.exists():assert item==json.loads(mark.read_bytes())
 else:mark.write_text(json.dumps(item,indent=2)+'\n')
 print(k,item['area'],time.strftime('%T'),flush=True)
 for test,(cap,minimum,target) in item['profile'].items():
  path=at/test
  todo=[str(f) for f in item['frames'] if not (path/f'{k}_{f:04d}.exr').exists()]
  if not todo:continue
  assert shutil.disk_usage(root).free>50*2**30
  cmd=['bash','studio/render',k,'--batch','--load','-w','3840','-s',str(cap),'--minimum',str(minimum),
     '--noise-target',str(target),'-f',','.join(todo),'--crop',*map(str,item['region']),'--format','exr','-o',str(path)]
  if a.cpu:cmd+=['--cpu']
  with (at/(test+'.log')).open('a') as log:
   code=sp.run(cmd,stdout=log,stderr=sp.STDOUT).returncode
  if code:print('STOP',code,flush=True);raise SystemExit(code)
  print(k,test,time.strftime('%T'),flush=True)
def inspect(n):
 p=specs(n)
 k=p['shot']
 at=place/k
 previous=json.loads((at/'take.json').read_bytes())
 assert all(v==previous[key] for key,v in p.items())
 ref=None
 def read(t,f):
  path=at/t/f'{k}_{f:04d}.exr'
  negative=linear(path)
  h=exr.File(str(path),header_only=True).header()
  assert int(h['Frame'])==f and int(h['cycles.ViewLayer.samples'])==p['profile'][t][0]
  nonlocal ref
  if ref is None:ref=negative.shape
  assert ref==negative.shape and max(abs(ref[0]-height),abs(ref[1]-width))<=1
  negative*=2.**expose(k)
  display().applyRGB(negative)
  assert np.isfinite(negative).all()
  return negative[40:height-40,40:width-40,:]*255
 def stat(v):
  l=cv.transform(v,np.array([[.2126,.7152,.0722]],np.float32))
  block=cv.resize(l,(l.shape[1]//8,l.shape[0]//8),interpolation=cv.INTER_AREA)
  m,p=np.percentile(np.abs(l),[99,99.9])
  return {t:round(float(x),4) for t,x in zip(['mean','rms','p99','p999','blockPeak','blockRms'],[np.abs(l).mean(),np.sqrt((l*l).mean()),m,p,np.max(np.abs(block)),np.sqrt((block*block).mean())])}
 fr=p['frames']
 imgs={t:np.stack([read(t,f) for f in fr]) for t in 'ABC'}
 rows={}
 for t in 'AB':
  err=imgs[t]-imgs['C']
  rows[t]=dict(image=stat(np.vstack(err)),change=stat(err[1]-err[0]))
 def contact(files,name):
  comp=np.vstack([np.hstack(g) for g in files])
  assert cv.imwrite(str(at/(name+'.png')),np.clip(np.rint(comp[:,:,::-1]),0,255).astype(np.uint8))
 contact([[imgs[t][0] for t in 'ABC'],[125.0+10*(imgs[t][0]-imgs['C'][0]) for t in 'AB']+[imgs['C'][1]]],'image')
 contact([[imgs[t][0] for t in 'AB'],[125.+6.*((imgs[t][1]-imgs[t][0])-(imgs['C'][1]-imgs['C'][0])) for t in 'AB']],'difference')
 previous['delta']=rows
 print(k,*[[rows[t]['image']['rms'],rows[t]['change']['rms'],rows[t]['change']['p99'],rows[t]['change']['blockPeak']] for t in 'AB'],flush=True)
 (at/'evidence.json').write_text(json.dumps(previous,indent=2)+'\n')
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('mode',choices=('print','read','plan'))
 parser.add_argument('ids',type=int,nargs='*')
 parser.add_argument('--gpu',dest='cpu',action='store_false')
 a=parser.parse_args()
 os.chdir(root)
 for n in a.ids or tests:
  if a.mode=='plan':print(specs(n));continue
  if a.mode=='print':shoot(a,n)
  inspect(n)

