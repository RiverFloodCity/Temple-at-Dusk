"""Print the cropped viewfinder strips from qa/passby.py in shot order.
Both the duration and the background motion are those of the film.
The view follows the centre of the object, with no reframing of the master.
"""
from stock import *
import sys,json,csv,subprocess
def print_view(root,shot):
 clock=json.loads((root/'plane.json').read_text())
 width,height=clock[0]['w'],clock[0]['h']
 start=clock[0]['frame']
 movie=root/(shot+'_Flight.mp4')
 dims=f'{width}x{height}'
 cmd=['ffmpeg','-loglevel','error','-nostdin','-y','-f','rawvideo','-pixel_format','bgr24','-video_size',dims,'-framerate','24','-i','pipe:0','-filter_threads','1','-vf','scale=iw:ih:out_color_matrix=bt709','-an','-c:v','libx264','-crf','11','-threads','2','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',str(movie)]
 values=[]
 with subprocess.Popen(cmd,stdin=subprocess.PIPE) as proc:
  for i,item in enumerate(clock):
   f=item['frame']
   if f!=i+start:raise ValueError('Expected continuous motion, no skipped or held frames')
   x=linear(root/f'{shot}_{f:04d}.exr')
   if x.shape[:2]!=(height,width):raise ValueError((f,x.shape))
   orig=x.copy()
   y=process(x,shot,f,2,grain=.0015,principal=False)
   xmid,ymid=item['center']
   dx,dy=round(xmid-item['x']),round(ymid-item['y'])
   sy,sx=slice(max(dy-34,0),min(dy+34,height)),slice(max(dx-43,0),min(dx+43,width))
   roi=y[sy,sx]
   if roi.size:
    v=luminance(roi.copy())
    values.append([f,dx,dy]+[round(float(t),4) for t in [v.mean(),*np.quantile(v,[.15,.5,.85,.96]),orig[sy,sx].max()]])
   frame=np.clip(np.rint(y[:,:,::-1]*255.),0,255).astype('uint8')
   proc.stdin.write(frame.tobytes())
  proc.stdin.close()
 if proc.returncode:raise ValueError('Video encoder failed')
 with (root/'flight.csv').open('w') as h:
  w=csv.writer(h);w.writerow(['frame','cx','cy','mean','p15','median','p85','p96','hdr_max']);w.writerows(values)
 print(movie,'length',len(clock),'frames')
if __name__=='__main__':print_view(Path(sys.argv[1]),sys.argv[2])
