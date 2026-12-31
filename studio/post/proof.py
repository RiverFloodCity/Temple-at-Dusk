"""Inspect encoded frames against the actual grade. Measure RGB, luma before / after encode,
inspect an RGB crop of each at equal magnification, and print a signed residual."""
from cut import *
import math
def read(path,indices,w,h,bits=16):
 which='+'.join('eq(n\\,%d)'%i for i in indices)
 vf='select='+which+',zscale=min=709:rin=limited:m=gbr:r=full:filter=spline36:cin=left,format=gbrp'+('16le' if bits==16 else '')
 cmd=['ffmpeg','-nostdin','-hide_banner','-loglevel','error','-threads','2','-filter_threads','2','-i',str(path),'-an','-vf',vf,'-fps_mode','passthrough','-frames:v',str(len(indices)),'-f','rawvideo','pipe:1']
 with subprocess.Popen(cmd,stdout=subprocess.PIPE) as proc:
  for i in indices:
   data=proc.stdout.read(w*h*3*(bits//8))
   if len(data)!=w*h*3*(bits//8):raise OSError('early EOF')
   gbr=np.frombuffer(data,'<u2' if bits==16 else 'uint8').reshape(3,h,w)
   rgb=cv.merge([gbr[2],gbr[0],gbr[1]])
   yield i,rgb
  if proc.stdout.read():raise ValueError('excess frames')
  if proc.wait():raise OSError('decode failed')
def psnr(err):return -10*math.log10(max(1e-12,(err*err).mean()))
def metric(x,y):
 r=y-x
 L=luminance(r)
 small=cv.resize(r,(r.shape[1]//4,r.shape[0]//4),interpolation=cv.INTER_AREA)
 return dict(error=[round(255*float(a),5) for a in cv.mean(r)[:3]],mean_abs_luma=round(float(np.abs(L).mean())*255,5),psnr=round(psnr(r),3),psnr_Y=round(psnr(L),3),psnr_4=round(psnr(small),3))
def proof(path,s,fs,delta,roi,subdir='codec',daily=False):
 w,h=(896,504) if daily else (3840,2160)
 base=ROOT/'work/preview'/subdir
 for j,y in read(path,[f-1+delta for f in fs],w,h):
  f=j+1-delta
  x=grade(s,f,'daily' if daily else 'master')
  y=y.astype('float32')/65535.
  stats=metric(x,y);print(s,f,stats,flush=True)
  if roi:
   a,b,c,d=roi
   X=x[b:b+d,a:a+c];Y=y[b:b+d,a:a+c]
   row=np.vstack((X,Y,np.clip(.4+(Y-X)*6,0,1)))
   cvsave(base/(s+'_%04d.png'%f),np.rint(row[:,:,::-1]*255).astype('uint8'))
if __name__=='__main__':
 import argparse
 a=argparse.ArgumentParser()
 a.add_argument('file',type=Path)
 a.add_argument('shot')
 a.add_argument('frames',nargs='+',type=int)
 a.add_argument('--delta',type=int,default=0)
 a.add_argument('--full',action='store_true')
 a.add_argument('--daily',action='store_true')
 a.add_argument('--crop',type=int,nargs=4)
 a.add_argument('--tag',default='codec')
 k=a.parse_args()
 proof(k.file,k.shot,k.frames,starts[k.shot] if k.full else k.delta,k.crop,k.tag,k.daily)

