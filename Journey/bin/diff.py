from show import *
D=Path('exposures')
for k,r in rowset('arc').items():
 if not r.get('live'):continue
 ds=[]
 for f in sorted((D/'Life').glob(k+'*.exr')):
  ref=next(src/f.name for src in [D/'Extra',D/'Stone'] if (src/f.name).exists())
  x=picture(f,r,0);y=picture(ref,r,0)
  diff=cv.absdiff(x,y).astype('float32').max(axis=2)
  ds.append(100*(cv.GaussianBlur(diff,(5,5),1.1)>17).mean())
 if ds:print(k,('%.3f / %.3f'% (np.median(ds),max(ds))),flush=True)
