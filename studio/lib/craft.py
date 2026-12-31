"""Architectural geometry in metres. Z up. Floor grid in XY. Front is -Y."""
import bpy as b, numpy as np, os, sys, json, time, random, math
from math import pi, tau, sin, cos, tan, sqrt, radians as rad, atan2, asin, acos, hypot, floor
from pathlib import Path
from collections import defaultdict
from contextlib import contextmanager
from mathutils import Vector as V, Matrix as M, Euler, Quaternion as Q
ROOT=Path(__file__).resolve().parents[2]
AS=ROOT/'assets'
db=b.data
def sc():return b.context.scene
def hexa(s):
 if isinstance(s,str):
  t=s.lstrip('#')
  def linear(x):return ((x+.055)/1.055)**2.4 if x>.04045 else x/12.92
  return tuple(linear(int(t[i:i+2],16)/255) for i in (0,2,4))
 if isinstance(s,(int,float)):return (s,)*3
 return tuple(s[:3])
def c4(s):return (*hexa(s),1)
def times(s,k):return tuple(x*k for x in hexa(s))
def mix(a,b,t):return tuple(x*(1-t)+y*t for x,y in zip(hexa(a),hexa(b)))
def lerp(x,y,t):return x*(1-t)+y*t
def sat(k):return max(0,min(1,k))
def smooth(k):
 k=sat(k);return k*k*(3-2*k)
def step(t,t0,t1):return smooth((t-t0)/(t1-t0))
def rot(t):return M.Rotation(t,4,'Z')
def trans(p):return M.Translation(p)
def basis(p,a=(0,0,0),scale=(1,1,1)):
 if isinstance(scale,(float,int)):scale=(scale,)*3
 if isinstance(a,(int,float)):a=(0,0,a)
 return M.LocRotScale(V(p),a if isinstance(a,Q) else Euler(a),V(scale))
def look(p,to):return (V(to)-V(p)).to_track_quat('-Z','Y')
def key(o,k,f,v=None):
 if v is not None:setattr(o,k,v)
 o.keyframe_insert(data_path=k,frame=f)
def linear_keys(o,mode='LINEAR'):
 if not o.animation_data or not o.animation_data.action:return
 a=o.animation_data.action
 for layer in a.layers:
  for strip in layer.strips:
   bag=strip.channelbag(o.animation_data.action_slot)
   if not bag:continue
   for f in bag.fcurves:
    for k in f.keyframe_points:k.interpolation=mode
def framepct(u):return 1+(sc().frame_end-1)*u
def collection(name,parent=None):
 co=db.collections.new(name)
 if parent is not False:
  (parent if parent is not None else sc().collection).children.link(co)
 return co
def obj(n,data=None,co=None,parent=None,p=(0,0,0),r=0,s=1):
 o=db.objects.new(n,data)
 (co if co is not None else sc().collection).objects.link(o)
 if parent:o.parent=parent
 o.location=p
 if isinstance(r,Q):o.rotation_mode='QUATERNION';o.rotation_quaternion=r
 else:o.rotation_euler=(0,0,r) if isinstance(r,(int,float)) else r
 o.scale=(s,s,s) if isinstance(s,(int,float)) else s
 if data is None:o.empty_display_type='PLAIN_AXES';o.empty_display_size=.16
 return o
def instance(source,n,p,co=None,parent=None,r=0,s=1):
 o=obj(n,None,co,parent,p,r,s);o.instance_type='COLLECTION';o.instance_collection=source
 return o
def sub(o,n=1):
 m=o.modifiers.new('Tailored surface','SUBSURF');m.render_levels=n;m.levels=min(1,n);m.use_limit_surface=True
 return m
def thicken(o,d=.006,offset=-1):
 m=o.modifiers.new('Edge thickness','SOLIDIFY');m.thickness=d;m.offset=offset
 return m
def bevel(o,w=.01,seg=2,ang=30,weighted=True,clamp=True):
 if not w:return
 m=o.modifiers.new('Cut edges','BEVEL');m.width=w;m.segments=seg;m.limit_method='ANGLE';m.angle_limit=rad(ang);m.use_clamp_overlap=clamp;m.harden_normals=True
 if weighted:
  m=o.modifiers.new('Masonry normals','WEIGHTED_NORMAL');m.keep_sharp=True;m.weight=65
def mesh(n,vs,fs,ma=None,co=None,parent=None,p=(0,0,0),r=0,sm=False,bv=0,seg=2,uvs=None,idx=None,subd=0):
 me=db.meshes.new(n)
 me.from_pydata(vs,[],fs)
 if ma is not None:
  if isinstance(ma,(list,tuple)):
   for m in ma:me.materials.append(m)
  else:me.materials.append(ma)
 if idx is not None:me.polygons.foreach_set('material_index',np.asarray(idx,dtype=np.int32))
 if isinstance(sm,(list,tuple,np.ndarray)):me.polygons.foreach_set('use_smooth',np.asarray(sm,dtype=np.bool_))
 elif sm:me.polygons.foreach_set('use_smooth',np.ones(len(fs),np.bool_))
 if uvs is not None:
  uv=me.uv_layers.new(name='Pattern');uv.data.foreach_set('uv',np.asarray(uvs,dtype=np.float32).ravel())
 me.update()
 o=obj(n,me,co,parent,p,r)
 if subd:sub(o,subd)
 if bv:bevel(o,bv,seg)
 return o
def attr(o,name,kind,domain,values):
 a=o.data.attributes.new(name,kind,domain)
 if kind in ('FLOAT_COLOR','BYTE_COLOR'):a.data.foreach_set('color',np.asarray(values,dtype=np.float32).ravel())
 elif kind=='FLOAT_VECTOR':a.data.foreach_set('vector',np.asarray(values,dtype=np.float32).ravel())
 else:a.data.foreach_set('value',np.asarray(values,dtype=np.float32 if kind=='FLOAT' else np.int32).ravel())
 return a
cube_f=((3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7))
corners=((-1,-1),(1,-1),(1,1),(-1,1))
def polar(t,r,z=0):return (r*cos(t),r*sin(t),z)
def ccw(path):
 return sum(p[0]*q[1]-p[1]*q[0] for p,q in zip(path,path[1:]+path[:1]))>0
def rounded(w,h,r,n=6):
 r=max(0,min(r,w*.4999,h*.4999))
 if not r:return [(x*w/2,y*h/2) for x,y in corners]
 return [(s*(w/2-r)+r*cos(a),v*(h/2-r)+r*sin(a)) for j,(s,v) in enumerate(corners) for a in [(j+2+i/n)*pi/2 for i in range(n+1)]]
def offsetpath(path,d):
 # CCW closed planar contour. Positive distance is outward.
 pts=list(map(V,path));out=[]
 for i,pt in enumerate(pts):
  a=(pt-pts[i-1]).normalized();w=(pts[(i+1)%len(pts)]-pt).normalized()
  off=V((a.y+w.y,-a.x-w.x))*(d/max(.1,1+a.dot(w)))
  out.append(tuple(pt+off))
 return out
def ridge(v):
 # C2 centreline sampling
 return v*v*(3-2*v)
def bez(p0,p1,p2,p3,n=18):
 a,w,c,d=map(V,(p0,p1,p2,p3))
 return [a*(1-t)**3+3*w*t*(1-t)**2+3*c*t*t*(1-t)+d*t**3 for t in np.linspace(0,1,n)]
def spline(pts,n=6,cyclic=False):
 pts=list(map(V,pts));out=[];N=len(pts)
 def at(j):return pts[j%N if cyclic else min(N-1,max(0,j))]
 for i in range(N if cyclic else N-1):
  a,w,c,d=[at(i+j) for j in (-1,0,1,2)]
  out.extend(bez(w,w+(c-a)/6,c-(d-w)/6,c,n+1)[:-1])
 if not cyclic:out.append(pts[-1])
 return out
class Batch:
 """Mesh collector. A draw call can contain many different finish IDs."""
 def __init__(self,n,co=None,parent=None,bv=0,seg=2):
  self.n=n;self.co=co;self.parent=parent;self.bv=bv;self.seg=seg
  self.v=[];self.f=[];self.m={};self.mi=[];self.smooth=[];self.mx=None
 @contextmanager
 def xf(self,p=(0,0,0),r=0,s=1,m=None):
  old=self.mx
  xf=m if m is not None else basis(p,r,s)
  self.mx=(old@xf if old is not None else xf)
  try:yield self
  finally:self.mx=old
 def vid(self,vs):
  a=len(self.v)
  if self.mx is not None:
   m=self.mx
   self.v.extend([tuple(m@V(v)) for v in vs])
  else:self.v.extend(vs)
  return a
 def mid(self,m):
  if m not in self.m:self.m[m]=len(self.m)
  return self.m[m]
 def face(self,inds,m,sm=False):
  self.f.append(inds);self.mi.append(self.mid(m));self.smooth.append(sm)
 def add(self,vs,fs,m,sm=False):
  i=self.vid(vs);idx=self.mid(m);nf=len(fs)
  self.f.extend(tuple(i+j for j in f) for f in fs)
  self.mi.extend([idx]*nf);self.smooth.extend([sm]*nf)
 def block(self,p,whd,m,r=0):
  x,y,z=p;w,h,d=whd;w*=.5;h*=.5;d*=.5
  if r:
   if not isinstance(r,(int,float)):
    with self.xf(p,r):self.block((0,0,0),whd,m)
    return
   c=cos(r);s=sin(r)
   xy=[(x+i*w*c-j*h*s,y+j*h*c+i*w*s) for i,j in corners]
   vs=[(a,w,k) for k in (z-d,z+d) for a,w in xy]
  else:
   l=x-w;u=x+w;f=y-h;v=y+h;a=z-d;j=z+d
   vs=[(l,f,a),(u,f,a),(u,v,a),(l,v,a),(l,f,j),(u,f,j),(u,v,j),(l,v,j)]
  i=self.vid(vs);q=self.mid(m)
  self.f.extend(((i+3,i+2,i+1,i),(i+4,i+5,i+6,i+7),(i,i+1,i+5,i+4),(i+1,i+2,i+6,i+5),(i+2,i+3,i+7,i+6),(i+3,i,i+4,i+7)))
  self.mi.extend((q,)*6);self.smooth.extend((False,)*6)
 box=block
 def beam(self,a,b,w,h,m):
  a=V(a);b=V(b);v=b-a
  if v.length<1e-6:return
  with self.xf((a+b)*.5,v.to_track_quat('Z','Y')):self.block((0,0,0),(w,h,v.length),m)
 def rows(self,rows,m,wrap=True,cap=False,sm=False,rev=False,loop=False):
  if len(rows)<2:return
  n=len(rows[0]);k=len(rows);a=self.vid([v for row in rows for v in row])
  if cap and wrap and not loop:
   self.face(tuple(range(a,a+n))[::1 if rev else -1],m[0] if type(m)==list else m)
   self.face(tuple(range(a+n*(k-1),a+n*k))[::-1 if rev else 1],m[-1] if type(m)==list else m)
  for j in range(k if loop else k-1):
   lo=a+n*j;hi=a+n*((j+1)%k);q=self.mid(m[j%len(m)] if type(m)==list else m)
   for i in range(n if wrap else n-1):
    t=(i+1)%n;f=(lo+i,lo+t,hi+t,hi+i)
    self.f.append(f[::-1] if rev else f)
    self.mi.append(q);self.smooth.append(sm)
 def taper(self,x,y,z0,z1,w0,h0,w1,h1,m,dx=0,dy=0):
  self.add([(a+s*w/2,c+t*h/2,z) for a,c,z,w,h in [(x,y,z0,w0,h0),(x+dx,y+dy,z1,w1,h1)] for s,t in corners],cube_f,m)
 def extrude(self,path,a,d,m,plane='XZ',sm=False):
  pts=list(path)
  if not ccw(pts):pts=pts[::-1]
  if plane=='XZ':rows=[[(x,y,z) for x,z in pts] for y in (a+d,a)]
  elif plane=='XY':rows=[[(x,y,z) for x,y in pts] for z in (a,a+d)]
  else:rows=[[(x,y,z) for y,z in pts] for x in (a,a+d)]
  self.rows(rows,m,cap=True,sm=sm,rev=d<0)
 def rounded(self,p,dims,corner,m,plane='XY',n=6):
  x,y,z=p;w,h,d=dims
  if plane=='XY':self.extrude([(x+u,y+v) for u,v in rounded(w,h,corner,n)],z-d/2,d,m,plane)
  elif plane=='XZ':self.extrude([(x+u,z+v) for u,v in rounded(w,d,corner,n)],y-h/2,h,m,plane)
  else:self.extrude([(y+u,z+v) for u,v in rounded(h,d,corner,n)],x-w/2,w,m,plane)
 def surround(self,path1,path2,start,depth,m,plane='XZ',sm=False):
  # in-plane nested contours with same cardinality and winding
  def row(pts,k):
   if plane=='XZ':return [(x,k,y) for x,y in pts]
   if plane=='XY':return [(x,y,k) for x,y in pts]
   return [(k,x,y) for x,y in pts]
  if not ccw(path1):path1=path1[::-1];path2=path2[::-1]
  self.rows([row(path1,start),row(path1,start+depth),row(path2,start+depth),row(path2,start)],m,loop=True,sm=sm,rev=(plane=='XZ')^(depth<0))
 def border(self,path,start,depth,width,m,plane='XZ',sm=False):
  if not ccw(path):path=path[::-1]
  self.surround(path,offsetpath(path,-width),start,depth,m,plane,sm)
 def lathe(self,p,profile,m,n=48,sm=True,cap=True,close=False,a0=0,arc=tau):
  x,y,z=p;full=abs(arc-tau)<1e-6
  cs=[(cos(a0+i*arc/n),sin(a0+i*arc/n)) for i in range(n if full else n+1)]
  self.rows([[(x+t[0]*s,y+(t[2] if len(t)>2 else t[0])*v,z+t[1]) for s,v in cs] for t in profile],m,wrap=full,cap=cap,sm=sm,loop=close)
 def cyl(self,p,r,h,m,n=32,sm=True,top=None,angle=0):
  self.lathe(p,[(r,-h/2),(r if top is None else top,h/2)],m,n,sm,True,False,angle)
 def band(self,p,ri,ro,h,m,n=48,sm=True,a0=0,arc=tau):
  self.lathe(p,[(ro,-h/2),(ro,h/2),(ri,h/2),(ri,-h/2)],m,n,sm,False,True,a0,arc)
 def hoop(self,p,r,t,m,n=48,k=8,a0=0,arc=tau):
  self.lathe(p,[(r+t*cos(tau*j/k),t*sin(tau*j/k)) for j in range(k)],m,n,True,False,True,a0,arc)
 def oval(self,p,scale,m,n=24,k=14,r=None):
  if isinstance(scale,(float,int)):scale=(scale,)*3
  if r is not None:
   with self.xf(p,r):self.oval((0,0,0),scale,m,n,k)
   return
  x,y,z=scale
  self.lathe(p,[(x*cos(t),z*sin(t),y*cos(t)) for t in np.linspace(-pi/2+.003,pi/2-.003,k+1)],m,n)
 def rod(self,a,b,r,m,n=12,top=None,sm=True):
  v=V(b)-V(a)
  if v.length<1e-6:return
  with self.xf((V(a)+V(b))*.5,v.to_track_quat('Z','Y')):self.cyl((0,0,0),r,v.length,m,n,sm,top)
 def rope(self,path,r,m,n=8,sm=True,loop=False):
  path=list(map(V,path));N=len(path);old=None;rows=[]
  for i,p in enumerate(path):
   z=(path[(i+1)%N if loop else min(i+1,N-1)]-path[i-1 if loop else max(i-1,0)]).normalized()
   if old is None:old=z.orthogonal().normalized()
   y=z.cross(old).normalized();x=y.cross(z);old=x
   a=r[i] if isinstance(r,(tuple,list,np.ndarray)) else r
   rows.append([tuple(p+(x*cos(j*tau/n)+y*sin(j*tau/n))*a) for j in range(n)])
  self.rows(rows,m,cap=not loop,sm=sm,loop=loop)
 def finish(self,p=(0,0,0),r=0,subd=0):
  if not self.v:return
  return mesh(self.n,self.v,self.f,list(self.m),self.co,self.parent,p,r,self.smooth,self.bv,self.seg,idx=self.mi,subd=subd)
def block(n,p,whd,m,co=None,parent=None,r=0,bv=0):
 a=Batch(n,co,parent,bv);a.block((0,0,0),whd,m);return a.finish(p,r)
def light(n,p,kind,power,col,co=None,to=None,size=1,h=None,parent=None,spec=1,spread=None):
 l=db.lights.new(n,kind);l.energy=power;l.color=hexa(col);l.specular_factor=spec
 if kind=='AREA':
  l.shape='RECTANGLE' if h else 'DISK';l.size=size
  if h:l.size_y=h
  if spread is not None:l.spread=rad(spread)
 elif kind=='SUN':l.angle=rad(size)
 else:l.shadow_soft_size=size
 o=obj(n,l,co,parent,p)
 if to is not None:o.rotation_euler=look(p,to).to_euler()
 return o
def cam(n,p,to,lens,co=None,ap=0,focus=None,sx=0,sy=0,clip=None):
 d=db.cameras.new(n);d.lens=lens;d.sensor_width=36;d.sensor_fit='HORIZONTAL';d.shift_x=sx;d.shift_y=sy
 d.clip_start,d.clip_end=clip or (.025,62000)
 d.dof.use_dof=ap>0;d.dof.aperture_fstop=max(.1,ap);d.dof.aperture_blades=9
 d.dof.focus_distance=focus if isinstance(focus,(int,float)) else (V(p)-V(to if focus is None else focus)).length
 o=obj(n,d,co,p=p,r=look(p,to).to_euler());sc().camera=o
 d.passepartout_alpha=1
 return o
def travel(o,keys,linear=False):
 # u, position, aim, [focus point or metres], [focal length], [roll]
 for t,p,to,*opt in keys:
  f=framepct(t)
  key(o,'location',f,p);r=look(p,to).to_euler('XYZ',o.rotation_euler)
  if len(opt)>2:r.rotate_axis('Z',rad(opt[2]))
  key(o,'rotation_euler',f,r)
  if opt and opt[0] is not None:
   k=opt[0];key(o.data.dof,'focus_distance',f,k if isinstance(k,(float,int)) else (V(p)-V(k)).length)
  if len(opt)>1 and opt[1] is not None:key(o.data,'lens',f,opt[1])
 if linear:linear_keys(o);linear_keys(o.data)
 return o

