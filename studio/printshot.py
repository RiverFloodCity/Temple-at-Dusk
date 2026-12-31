"""Cold-start a production stage, render an isolated frame and apply the film grade.
Nothing in delivery or in the final frame cache is written by this command.
"""
from pathlib import Path
import argparse, json, os, subprocess, sys, tempfile
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'studio/post'))
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
os.environ.setdefault('OMP_NUM_THREADS','2')
from cut import slug,shots,src,photo,grade,cvsave,linear,process,LOOK,cv,np
samples={"S01":160,"S02":160,"S03":82,"S04":67,"S05":80,"S06":80,"S07":92,"S08":78,"S09":88,"S10":78,"S11":78,"S12":94,"S13":75,"S14":76,"S15":70,"S16":80,"S17":72,"S18":78,"S19":80,"S20":80,"S21":84,"S22":160,"S23":104,"S24":92,"S25":88,"S26":80}
adaptive={"S04":[6,0.032],"S06":[7,0.026],"S08":[7,0.026],"S09":[8,0.022],"S11":[7,0.026],"S12":[10,0.02],"S14":[7,0.026],"S15":[7,0.03],"S16":[8,0.026],"S17":[7,0.028],"S18":[8,0.026],"S19":[7,0.025],"S20":[7,0.025],"S21":[7,0.025],"S24":[9,0.023],"S25":[9,0.022],"S26":[7,0.025]}

def stock(shot):
 # Camera samples, adaptive minimum, noise tolerance. Use the set's native
 # sampling controls for the earlier rolls.
 if shot not in adaptive:return []
 low,noise=adaptive[shot]
 return ['--minimum',str(low),'--noise-target',str(noise)]
def main():
 a=argparse.ArgumentParser(description=__doc__)
 a.add_argument("shot",type=slug,choices=list(shots))
 a.add_argument("frame",type=int,help="Frame within this shot, starting at one")
 a.add_argument("--gpu",action='store_true',help='OptiX on an unoccupied NVIDIA GPU')
 a.add_argument("--rebuild",action='store_true',help='Generate from the recorded settings in a new .blend file')
 a.add_argument("--study",action='store_true',help='Fast 960 px proof, 10 samples')
 opt=a.parse_args()
 s=opt.shot;f=opt.frame
 if not 1<=f<=shots[s]:a.error(f'Expected a local frame in 1…{shots[s]}')
 base=root/'work/proofs';base.mkdir(exist_ok=True,parents=True)
 dest=Path(tempfile.mkdtemp(prefix=f'{s}_{f:04d}_',dir=base))
 w,k=(960,10) if opt.study else (3840,samples[s])
 args=['bash',str(root/'studio/render'),s,'-w',str(w),'-s',str(k),'-f',str(f),'--format','exr','-o',str(dest)]
 if not opt.study:args+=stock(s)
 if opt.rebuild:
  variant=json.loads((root/'delivery/Documentation/Ledger/Variants.json').read_text())[s]
  args+=['--save','--blend',str(dest/(s+'.blend')),'--variant',variant]
 else:args+=['--load']
 if not opt.gpu:args+=['--cpu']
 print('Output',dest,flush=True)
 subprocess.run(args,cwd=root,check=True)
 path=dest/f'{s}_{f:04d}.exr'
 out=path.with_suffix('.png')
 if opt.study:
  rgb=process(linear(path),s,f,LOOK.get(s,2),grain=.0017)
  cvsave(out,np.rint(rgb[:,:,::-1]*255).astype('uint8'))
  print(out)
  return
 photo(s,f,out,negative=path)
 prior=src(s,f,'master')
 if prior.exists():
  image=grade(s,f,negative=path)
  ref=grade(s,f)
  d=np.abs(ref-image)*255.
  stats=dict(frame=f,shot=s,mean=float(np.mean(d)),p99=float(np.percentile(d,99)),max=float(d.max()),
             note='Absolute error in graded RGB in units of one 8-bit code value')
  print(stats)
  (dest/'comparison.json').write_text(json.dumps(stats,indent=2)+'\n')
if __name__=='__main__':main()
