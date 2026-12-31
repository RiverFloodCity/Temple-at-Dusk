"""Read only verified static MakeHuman CC0 geometry, skinning and morphs. No plug-in code."""
from pathlib import Path
import numpy as np, json, re
from collections import defaultdict
from functools import lru_cache
from io import StringIO
MH=Path(__file__).resolve().parents[2]/'assets/raw/human'
@lru_cache(None)
def objdata(path,group=None):
 v,f,uv,uvf=[],[],[],[];g=''
 with open(path) as fp:
  for line in fp:
   if line.startswith('v '):v.append([float(q) for q in line.split()[1:4]])
   elif line.startswith('vt '):uv.append([float(q) for q in line.split()[1:3]])
   elif line.startswith('g '):g=line.split()[1]
   elif line.startswith('f ') and (group is None or g==group):
    ix=[mark.split('/') for mark in line.split()[1:]]
    f.append([int(a[0])-1 for a in ix])
    uvf.append([int(a[1])-1 for a in ix])
 return np.array(v),f,np.array(uv),uvf
@lru_cache(None)
def rigdata():
 return json.load(open(MH/'rigs/default.mhskel')),json.load(open(MH/'rigs/default_weights.mhw'))['weights']
@lru_cache(None)
def base():return objdata(MH/'3dobjs/base.obj','body')
@lru_cache(None)
def targets():return {f.stem:f for f in sorted((MH/'targets').rglob('*.target')) if 'expression' not in str(f)}
@lru_cache(None)
def delta(path):
 a=np.loadtxt(path);q=np.zeros_like(base()[0]);q[a[:,0].astype(int),:]=a[:,1:];return q
def interp(v):return v[:,[0,2,1]]*np.array((1,-1,1))
def morph(name):
 return delta(targets()[name])
def raw(sex='female',age=0,family=(.54,.18,.28),edits={}):
 v=base()[0].copy()
 for eta,aw in [('child',max(0,-age)),('old',max(0,age)),('young',1-abs(age))]:
  if aw<=.0001:continue
  for pop,wt in zip(['caucasian','african','asian'],family):
   if not wt:continue
   v+=morph('-'.join([pop,sex,eta]))*(wt*aw)
 for name,wt in edits.items():v+=morph(name)*wt
 return v
def facer(name,family):
 path=MH/'targets/expression/units'
 return sum(delta(path/pop/(name+'.target'))*wt for pop,wt in zip(['caucasian','african','asian'],family))
def normalize(v,height):
 xyz=interp(v)
 top=xyz[:13380,2].max()
 foot=xyz[:13380,2].min()
 scl=height/(top-foot)
 center=np.array([0.,0.,foot])
 return (xyz-center)*scl,scl,center
def joints(v):
 rig=rigdata()[0]
 return {k:np.mean(v[ix,:],axis=0) for k,ix in rig['joints'].items()}
@lru_cache(None)
def proxy_read(kind,name):
 root=MH/kind/name
 lines=(root/(name+'.mhclo')).read_text().splitlines()
 norms=np.ones(3)
 sc=[];info={};x=[];started=False
 for t in lines:
  a=t.split()
  if not a or t[0]=='#':continue
  if a[0]=='verts':started=True
  elif started and a[0].isdigit():
   x.append(list(map(float,a)) if len(a)>1 else [float(a[0])]*3+[1,0,0,0,0,0])
  elif started and x:break
  else:info[a[0]]=a[1:]
 for let in ['x','y','z']:
  v=info[let+'_scale']
  sc.append((int(v[0]),int(v[1]),float(v[2])))
 vs,fs,uv,uf=objdata(root/info['obj_file'][0])
 assert len(vs)==len(x),(name,len(vs),len(x))
 mhmat=root/info['material'][0]
 if kind=='eyes':return (vs,fs,uv,uf),sc,np.array(x),MH/'eyes/materials/brown_eye.png'
 tex=next((line.split()[1] for line in mhmat.read_text().splitlines() if line.strip().startswith('diffuseTexture')),None)
 return (vs,fs,uv,uf),sc,np.array(x),mhmat.parent/tex if tex else None
def proxy(v,kind,name):
 (vs,fs,uv,uf),sc,w,tex=proxy_read(kind,name)
 if w.shape[1]==1:v2=v[w[:,0].astype(int)]
 else:
  scales=[abs((v[i,n]-v[j,n])/s) for n,(i,j,s) in enumerate(sc)]
  v2=(v[w[:,0:3].astype(int)]*w[:,3:6,None]).sum(axis=1)+w[:,6:9]*np.array(scales)
 return v2,fs,uv,uf,tex
if __name__=='__main__':
 f=base()[1];print('base',len(base()[0]),'faces',len(f),'verts',min(map(min,f)),max(map(max,f)),set(map(len,f)))
 for sex,h,age in [('male',1.82,0),('female',1.68,.4),('male',1.33,-.92)]:
  raw0=raw(sex,age);v,scl,c=normalize(raw0,h)
  print(sex,age,'scl',scl,'bounds',v[:13380].min(0),v[:13380].max(0))
  j=joints(v)
  if sex=='male' and age==0:
   for k in ['root','spine05','spine04','spine03','spine02','spine01','neck03','neck02','neck01','head','eye.L','pelvis.L','upperleg01.L','upperleg02.L','lowerleg01.L','lowerleg02.L','foot.L','clavicle.L','shoulder01.L','upperarm01.L','upperarm02.L','lowerarm01.L','lowerarm02.L','wrist.L','finger1-1.L','finger1-3.L','finger2-1.L','finger2-3.L','finger3-1.L','finger3-3.L','finger5-1.L','finger5-3.L']:
    b=rigdata()[0]['bones'][k]
    print(k,b['parent'],np.round(j[b['head']],4),np.round(j[b['tail']],4))
  for kind,n in [('eyes','high-poly'),('eyebrows','eyebrow001'),('eyelashes','eyelashes01'),('hair','short01')]:
   vs,fs,uv,uf,t=proxy(raw0,kind,n);q=(interp(vs)-c)*scl
   if age==0:print(kind,len(vs),len(fs),np.round(q.min(0),4),np.round(q.max(0),4),t.name if t else '')

