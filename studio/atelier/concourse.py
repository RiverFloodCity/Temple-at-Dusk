"""An ensemble rehearsal on the Great Hall set.
$ blender -b --factory-startup -P studio/atelier/concourse.py --
$ blender -b --factory-startup -P studio/atelier/concourse.py -- --reopen --width 1600 --views 1:21,2:53,3:48
"""
import os,sys,time,argparse,json,resource
from dataclasses import asdict
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from atelier.footing import *
from atelier.traffic import pack,report
from film import setup
from atelier.passage import connect,ARCHIVE
FLOOR=ROOT/'delivery/Blender/S05.blend'
TARGET=HOME/'Concourse.blend'
AIR=HOME/'Company'
CAMERAS=[
 ('01  •  Along the nave',(5.12,10.1,4.545),(-1.48,32,3.661),28),
 ('02  •  In the crowd',(-.162,16.21,1.558),(-.912,35.63,1.396),58),
 ('03  •  Birds',(4.62,7.16,18.93),(-1.42,35,.6),28),
 ('04  •  The arcade',(16.66,73.714,1.711),(16.29,49.,1.537),42),
 ('05  •  Aerial',(0.,47.11,25.987),(0.,57.,0),23),
 ('06  •  Late sun',(-1.44,65.19,1.51),(1.72,39,2.47),49),
 ('07  •  The crossing',(-14.593,88.325,2.246),(13.47,88.345,1.233),37),
 ('08  •  Twin masks',(-7.358,20.943,1.46),(-2.33,26.975,1.213),57),
 ('09  •  Following the light',(-5.874,17.315,.904),(.397,25.672,1.549),37),
 ('10  •  Into the sun',(7.09,17.85,1.246),(.698,26.56,1.361),48),
 ('11  •  Long axis',(.127,2.736,7.607),(0.,51.884,4.17),29.39),
 ('12  •  Passage',(1.979,7.53,1.791),(2.731,49.613,2.827),39.6)]
def link_hall():
 with db.libraries.load(str(FLOOR),link=True,relative=False) as (src,dst):
  dst.collections=[n for n in src.collections if n.startswith(('18   /','19   /','21   /','15   /'))]
  dst.worlds=['Sky • copper']
  dst.objects=[n for n in src.objects if n.startswith('City origin • ')]
 assert len(dst.collections)==4
 for c in dst.collections:sc().collection.children.link(c)
 assert len(dst.objects)==1
 sc().collection.objects.link(dst.objects[0])
 sc().world=dst.worlds[0]
 return dst.collections[0].library
def measure(banner):
 print(banner,'Peak RSS',round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1048576,2),'GiB',flush=True)
def optic():
 co=collection('00   /   Study views')
 for n,p,t,lens in CAMERAS:
  cam(n,p,t,lens,co)
def compose(options):
 b.ops.wm.read_factory_settings(use_empty=True)
 b.context.preferences.filepaths.save_version=0
 s=sc();s.name='TOWER LIGHT   /   Between lessons';setup(s)
 s.frame_end=96;s.render.use_motion_blur=False;s.render.fps=24
 s.render.resolution_x=2880;s.render.resolution_y=1620
 s.cycles.samples=48;s.render.filepath='//../../Frames/Rehearsal_'
 people=linkcompany(range(6))
 routes=pack([v['Speed'] for v in people.values()],[v.get('Aim',0.) for v in people.values()],options.seed)
 notes=report(routes)
 print('BLOCKING',notes,flush=True)
 t=boots(people);measure('DEPSGRAPH')
 hall=link_hall()
 west=connect()
 optic()
 s.view_settings.exposure=0.0
 lift=inlay()
 groups=[collection(n) for n in ['20 A  /   In conversation','20 B  /   Coming from the entrance','20 C  /   Walking towards the gate']]
 count=0;levels=[]
 for i,p in enumerate(routes):
  person=people[p.who]
  block=groups[0 if not p.dy else 1 if p.dy>0 else 2]
  o=instance(person,'%03d   •   %s   /   %s'%(i+1,p.scene,person['Individual']),(p.x,p.y,0),block,r=p.r)
  o['Cast ID']=p.who+1;o['Group']=p.scene;o['Speed']=person['Speed']
  heights=lift(p,t[p.who])
  count+=set_elevation(o,heights)
  levels.append(max(heights))
  if i%60==59:measure('INSTANCES  %d'%(i+1))
 s['Stages']='4 s at 24 fps   /   Independent of the final cut'
 s['Active people']=len(routes);s['Shared performances']=len(people)
 s['Nearest centres (m)']=notes['nearest_m'][0];s['Nearest copy (m)']=notes['replica_m'][0]
 s['Choreography seed']=options.seed
 s['Local Z']='Inset transitions sampled on the evaluated soles'
 s.camera=db.objects[CAMERAS[options.main-1][0]]
 s.frame_set(options.frame)
 for j,v in people.items():
  v.library.filepath=b.path.relpath(str(company_path(j//5)),start=str(TARGET.parent))
 west.filepath=b.path.relpath(str(ARCHIVE),start=str(TARGET.parent))
 hall.filepath=b.path.relpath(str(FLOOR),start=str(TARGET.parent))
 for screen in db.screens:
  for area in screen.areas:
   if area.type=='VIEW_3D':
    region=area.spaces.active
    region.overlay.show_overlays=False;region.clip_end=2400;region.clip_start=.05
    region.shading.color_type='MATERIAL';region.region_3d.view_perspective='CAMERA';region.region_3d.view_camera_zoom=6
 b.ops.wm.save_as_mainfile(filepath=str(TARGET),compress=True,relative_remap=False)
 notes.update(seed=options.seed,level_max_m=max(levels),over_inlay=sum(x>0 for x in levels),keys=count,paths=[dict(asdict(p),actor=NAMES[p.who],max_m=levels[i]) for i,p in enumerate(routes)])
 (AIR/'Routes.json').write_text(json.dumps(notes,indent=2,ensure_ascii=False))
 measure('SAVED')
 print('KEYS',count,'inset',max(levels),'m',notes['over_inlay'],'of',len(routes),flush=True)
def reopen():
 b.ops.wm.open_mainfile(filepath=str(TARGET),load_ui=False,use_scripts=False)
 assert len(db.libraries)==8
 for lib in db.libraries:
  assert os.path.isfile(b.path.abspath(lib.filepath)),lib.filepath
 for item in [*db.objects,*db.collections,*db.images]:
  assert not item.is_missing,item.name
 for im in db.images:
  if im.source=='FILE' and not im.packed_file:
   p=b.path.abspath(im.filepath,library=im.library)
   assert os.path.isfile(p),p
 tied=[o for o in sc().objects if o.get('Cast ID')]
 assert len(tied)==240
 assert len({o.instance_collection for o in tied})==30
 print('Verified',len(tied),'instances,',len(db.libraries),'libraries,',len(db.images),'images')
 measure('LINKS')
def run(a):
 if a.reopen:reopen()
 else:compose(a)
 if not a.width:return
 s=sc()
 s.cycles.device='CPU';s.cycles.denoising_use_gpu=False
 s.cycles.samples=a.samples;s.cycles.use_adaptive_sampling=a.samples>=17
 s.render.resolution_x=a.width;s.render.resolution_y=round(a.width*9/16)
 s.cycles.max_bounces=6 if a.final else 4;s.cycles.diffuse_bounces=3 if a.final else 2
 for pair in a.views.split(','):
  i,f=map(int,pair.split(':'))
  s.camera=db.objects[CAMERAS[i-1][0]];s.frame_set(f)
  s.render.filepath=str((AIR if a.final else WORK/'looks')/('Hall_%02d_%03d.png'%(i,f)))
  b.ops.render.render(write_still=True)
  measure(pair)
if __name__=='__main__':
 p=argparse.ArgumentParser()
 p.add_argument('--reopen',action='store_true');p.add_argument('--final',action='store_true')
 p.add_argument('--width',type=int,default=0);p.add_argument('--samples',type=int,default=12)
 p.add_argument('--main',type=int,default=11);p.add_argument('--frame',type=int,default=33)
 p.add_argument('--seed',type=int,default=7871)
 p.add_argument('--views',default='1:36,2:57,3:17')
 run(p.parse_args(sys.argv[sys.argv.index('--')+1:]))
 sys.stdout.flush();os._exit(0)
