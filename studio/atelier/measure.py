"""Comparative plates. One optical bench, common floor and fixed orthographic scale.
Load collections by reference so later costume revisions flow through automatically.
Example: blender -b --factory-startup -P studio/atelier/measure.py -- --whole
"""
import os,sys,json,argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from atelier.stage import HOME,WORK,prefix
from atelier.register import *
from film import setup,shelve
from lib.masonry import *
CASES=[(1,2,3,4,5,6,7),(8,9,10,11,12,13,35),(14,15,16,17,18,19,20),(21,22,23,24,25,26,27),(28,29,30,31,32,33,34)]
def dress(j):
 path=prefix(j,'',True)
 with db.libraries.load(str(path),link=True,relative=False) as (src,dst):
  names=[n for n in src.collections if n.startswith('Cast   /   %02d '%j)]
  if len(names)!=1:raise ValueError((j,src.collections))
  dst.collections=names
 co=dst.collections[0]
 if not co:raise ValueError(j)
 return co
def label3(co,word,x,y,z,h,m,align='CENTER'):
 d=db.curves.new(word,'FONT');d.body=word;d.size=h
 d.align_x=align;d.align_y='CENTER';d.space_character=1.16
 d.materials.append(m)
 return obj(word,d,co,p=(x,y,z),r=(pi/2,0,0))
pitch=1.127
# Five groups share a physical floor, a lens scale and a 2.344 m vertical field.
# Include the hems of the wide cloaks and keep the adjacent bay out of frame.
FIELD=2.344*5504/1536
CENTRES=FIELD+.346
def stations(labels):
 groups=(len(labels)+6)//7
 return [(j,(i//7-(groups-1)*.5)*CENTRES+(i%7-3)*pitch) for i,j in enumerate(labels)]
def setwall(width,people):
 co=collection('01   /   Datum • 10 centimetre tick marks')
 back=mat('Cyc • Grey 12','#434c5a',.83)
 deck=mat('Plinth • smoked granite','#32394a',.466,.108)
 ink=emit('Calibration • alabaster','#e8ded2',2.081)
 line=mat('Calibration • graphite','#4b5663',.617)
 gilded=mat('Calibration • feather gold','#b19364',.475,.311,glow='#a07f52',power=.375)
 g=Batch('Datum • polished treads',co)
 g.block((0,1.716,2.03),(width+12,.06,6.1),back)
 g.block((0,.66,-.138),(width+12,2.68,.276),deck)
 for h in range(1,23):
  k=h%5==0
  g.block((0,1.68,h*.1),(width+12,.006,.0019 if k else .0012),gilded if k else line)
 for i,(j,x) in enumerate(people):
  label3(co,'%02d   /   %s'%(j,TITLES[j-1].replace(' • ',' - ').upper()),x,-.72,-.098,.0469,ink)
  g.block((x,-.705,-.031),(.029,.004,.0027),gilded)
  # Repeat metric tick scale every seven places.
  edge=x+(-1 if i%7==0 else 1)*((FIELD*.5-.101)-pitch*3)
  if i%7 in (0,6):
   for k in range(1,22):
    z=k/10
    g.block((edge,1.666,z),(.101 if k%5==0 else .056,.007,.0033),gilded)
    if k%5==0:label3(co,'%.1f'%z,edge,1.655,z+.041,.044,ink)
 g.finish()
 # Strips extend past the end actors, preventing a falloff in the last bay.
 co=collection('02   /   North light')
 world_fill('#c0d1ec',.305)
 sc().view_settings.exposure=-1.364
 for n,x,y,z,w,h,col,p in [('Porcelain',-1.8,-2.687,3.727,1.94,2.66,'#ffe4cc',147),('Bounce',1.711,-1.926,1.53,1.64,1.97,'#bfd7ff',33),('Rim',1.,1.38,3.397,1.51,1.016,'#ffe6cd',223)]:
  # An uninterrupted rectangular luminaire with uniform luminance.
  panel(co,n,(x,y,z),(x,0,.968),width+10.,h,p*(width+10.)/w,col,114)
 light('Window • direct',(-1.48,-2.24,3.655),'SUN',1.96,'#ffe6d3',co,(0,0,1),26)
 return co
def levels(people):
 # Measure evaluated visible surfaces using the full world transforms of the instances.
 # Silhouette heights include hats, hair is listed separately as fibre geometry.
 s=sc();s.frame_set(1);dg=b.context.evaluated_depsgraph_get();ls={j:[] for j,x in people}
 for item in dg.object_instances:
  if not item.is_instance or not item.parent:continue
  k=item.parent.get('Index')
  ob=item.object
  if k not in ls or ob.hide_render or ob.type not in ('MESH','CURVES'):continue
  if ob.type=='MESH':arr=ob.data.vertices;attr='co'
  else:
   d=ob.data.attributes.get('position')
   if d is None:continue
   arr=d.data;attr='vector'
  if not len(arr):continue
  v=np.empty((len(arr),3),'f');arr.foreach_get(attr,v.ravel())
  M=np.array(item.matrix_world)
  v=v@M[:3,:3].T+M[:3,3]
  if not np.isfinite(v).all():raise ValueError(ob.name)
  ls[k].append((v.min(0),v.max(0),ob.name))
 summary={}
 for j,x in people:
  if not ls[j]:raise ValueError('empty '+title(j))
  bot=min(ls[j],key=lambda t:t[0][2]);top=max(ls[j],key=lambda t:t[1][2])
  limit=np.stack([np.min([a for a,z,n in ls[j]],0),np.max([z for a,z,n in ls[j]],0)])
  limit[:,0]-=x
  summary[j]={'stage_x':x,'nominal_m':RISE[j],'bounds_m':limit.round(5).tolist(),'heel':bot[2],'crown':top[2],'objects':len(ls[j])}
  print('%02d'%j,bot[2],top[2],limit[:,0].round(4),limit[:,2].round(5),flush=True)
 return summary
def place(a):
 b.ops.wm.read_factory_settings(use_empty=True)
 b.context.preferences.filepaths.save_version=0
 s=sc();s.name='TOWER LIGHT   /   The company';setup(s)
 s.render.use_motion_blur=False;s.frame_end=96;s['Frame of comparison']=1
 s['Plate']='Orthographic front. One storey, one lens scale. Base units in metres.'
 path=HOME/'Measure.blend'
 if a.whole:labels=sum([list(v) for v in CASES],[]);dest=HOME
 else:
  labels=list(map(int,a.roles.split(',')));path=WORK/'edit'/(a.name+'.blend');dest=WORK/'looks'
 width=FIELD+(len(CASES)-1)*CENTRES if a.whole else len(labels)*pitch
 people=stations(labels) if a.whole else [(j,(i-(len(labels)-1)/2)*pitch) for i,j in enumerate(labels)]
 co=collection('03   /   Players • linked')
 for j,x in people:
  source=dress(j)
  o=instance(source,label(j),(x,0,0),co)
  o['Index']=j;o['Ground']='±0 mm';o['Design height']=RISE[j]
 # Subsequent library loads in a factory file can resolve existing // prefixes.
 # Assign all relative links after the last load, just before saving.
 for j,x in people:
  source=next(o.instance_collection for o in co.objects if o.get('Index')==j)
  source.library.filepath=b.path.relpath(str(prefix(j,'',True)),start=str(path.parent))
 setwall(width,people)
 cco=collection('00   /   Plates • 1.0 m')
 def camera(n,centre,w):
  h=.982
  o=cam(n,(centre,-14.,h),(centre,0.,h),81,cco)
  o.data.type='ORTHO';o.data.ortho_scale=w
  o['Plate aspect']=w/2.344
  return o
 cams={}
 for i in range(0,len(labels),7):
  n=i//7
  group=people[i:i+7]
  cams[n]=camera('%02d  •  wardrobe'%(1+n),np.mean([x for j,x in group]),FIELD if a.whole else 7*pitch+.17)
 full=camera('00  •  company',0.,max(width+.25,3.))
 s.camera=cams[0] if a.whole else full
 s.frame_set(1)
 meta=levels(people)
 directory=dest/'Scale';directory.mkdir(parents=True,exist_ok=True)
 (directory/(a.name+'.json')).write_text(json.dumps(meta,ensure_ascii=False,indent=2))
 s.render.resolution_x=round(1620*s.camera['Plate aspect']);s.render.resolution_y=1620
 s.render.filepath='//../../Frames/Company_'
 shelve(s,path)
 return s,cams,full,directory
def segment(a):
 # A lighting bench can be several metres wider than the active plate.
 # Keep neighbouring people just outside the frame for indirect light.
 # This disposable view never edits or saves the assembled 35-player file.
 import resource
 assert a.whole and a.reopen and 1<=a.plate<=len(CASES)
 b.ops.wm.read_factory_settings(use_empty=True)
 s=sc();setup(s)
 s.render.use_motion_blur=False;s.frame_end=96
 directory=HOME/'Scale'
 meta=json.loads((directory/(a.name+'.json')).read_text())
 with db.libraries.load(str(HOME/'Measure.blend'),link=True,relative=False) as (src,dst):
  dst.collections=[n for n in src.collections if n.startswith(('00   /   Plates','01   /   Datum','02   /   North light'))]
  dst.worlds=[n for n in src.worlds if n.startswith('Cool return')]
 assert len(dst.collections)==3 and len(dst.worlds)==1
 for g in dst.collections:s.collection.children.link(g)
 s.world=dst.worlds[0];s.view_settings.exposure=-1.364
 cam0=db.objects['%02d  •  wardrobe'%a.plate]
 co=collection('03   /   Neighbours')
 labels=sum([list(v) for v in CASES],[])
 lo=(a.plate-1)*7
 for j in labels[max(0,lo-1):lo+8]:
  source=dress(j)
  o=instance(source,label(j),(meta[str(j)]['stage_x'],0.,0.),co)
  o['Index']=j
 s.camera=cam0;s.frame_set(1)
 print('Plate',a.plate,'libraries',len(db.libraries),'RSS GiB',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1048576,3),flush=True)
 return s,{a.plate-1:cam0},None,directory
def run(a):
 if a.plate:
  s,cams,full,directory=segment(a)
 elif a.reopen:
  path=HOME/'Measure.blend' if a.whole else WORK/'edit'/(a.name+'.blend')
  b.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
  s=sc()
  full=db.objects['00  •  company']
  cams={i:db.objects['%02d  •  wardrobe'%(i+1)] for i in range(5)} if a.whole else {}
  directory=(HOME if a.whole else WORK/'looks')/'Scale'
  for l in db.libraries:
   assert os.path.isfile(b.path.abspath(l.filepath)),l.filepath
  assert not any(o.is_missing for o in db.objects)
  assert not any(c.is_missing for c in db.collections)
  print('Opened from disk:',len(db.libraries),'performers',flush=True)
 else:
  s,cams,full,directory=place(a)
 if not a.height:return
 s.cycles.device='CPU';s.cycles.denoising_use_gpu=False
 s.cycles.samples=a.samples;s.cycles.use_adaptive_sampling=a.samples>=17
 if a.whole and a.samples>=17:
  s.cycles.adaptive_threshold=.0175
  s.cycles.adaptive_min_samples=8
 s.cycles.max_bounces=5;s.render.resolution_y=a.height
 for key,c in (cams.items() if a.whole else [(0,full)]):
  s.camera=c
  s.render.resolution_x=round(a.height*c['Plate aspect'])
  s.render.filepath=str(directory/(a.name+'_%02d.png'%(key+1)))
  b.ops.render.render(write_still=True)
  import resource
  print('Peak resident',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1048576,3),'GiB',flush=True)
if __name__=='__main__':
 ap=argparse.ArgumentParser()
 ap.add_argument('--roles',default='10,8,20,13,22,4,16')
 ap.add_argument('--whole',action='store_true');ap.add_argument('--reopen',action='store_true')
 ap.add_argument('--height',type=int,default=0);ap.add_argument('--samples',type=int,default=20)
 ap.add_argument('--name',default='Company')
 ap.add_argument('--plate',type=int,default=0)
 run(ap.parse_args(sys.argv[sys.argv.index('--')+1:]))
 sys.stdout.flush();os._exit(0)
