"""Package only the eight dressed configurations from NorthPier at metric scale.
No linked people, source meshes, animation, Python handlers or external maps.
Build in studio with blender -b --factory-startup --disable-autoexec
 -P studio/atelier/pontoon.py -- work/stations
The external ledger and the embedded previews are read back on a clean import.
"""
import argparse,sys,hashlib,uuid,csv,json,math,os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from lib.craft import *
from lib.finish import mat,emit
from lib.masonry import world_fill,panel
from film import setup,shelve

DEL=ROOT/'delivery'
BASE=DEL/'Blender/NorthPier.blend'
NAME='FlightDeck.blend'
CATS='01 接驳 · Shuttles','02 常备 · Ready','03 巡航 · Deployed'
BIG='Temple at Dusk'
# Source key, label, serial on the floor, English label, gallery frame,
# catalog, layout centre, airborne datum (None means land exactly).
CRAFT=[
 ('05_Nu_Shuttle','Nu 级 · 登船','05','NU',1,0,(-31.,15.1),None),
 ('06B_T-6_Horizontal','T-6 · 水平翼','06B','T-6   /   DOCKED',25,0,(-6.76,13.0),None),
 ('06_T-6_Vertical','T-6 · 垂直翼','06','T-6   /   VERTICAL',145,2,(14.06,13.0),.641),
 ('02_Delta-7B','Delta-7B · 中置导航','02','DELTA-7B',73,1,(26.2,9.82),None),
 ('03_Delta-7','Delta-7 · 左舷导航','03','DELTA-7',97,1,(36.1,9.82),None),
 ('01_LAAT-i','LAAT-i · 运兵','01','LAAT/i',49,1,(-30.9,-11.92),None),
 ('07_Eta_Shuttle','Eta 级 · 收翼','07','ETA   /   DOCKED',121,0,(-10.69,-11.77),None),
 ('07A_Eta','Eta 级 · 展翼','07A','ETA   /   OPEN',169,2,(18.16,-11.76),6.963)]
def uid(key):return str(uuid.uuid5(uuid.NAMESPACE_URL,'urn:temple:flight-deck:'+key))
def digest(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def survey(o,dg):
 e=o.evaluated_get(dg);m=e.data
 pts=np.empty((len(m.vertices),3),np.float32);m.vertices.foreach_get('co',pts.ravel())
 mat=np.asarray(e.matrix_world)
 pts=pts@mat[:3,:3].T+mat[:3,3]
 assert np.isfinite(pts).all()
 return pts.min(0),pts.max(0),len(m.polygons)
def bounds(c):
 b.context.view_layer.update()
 dg=b.context.evaluated_depsgraph_get()
 boxes=[survey(o,dg) for o in c.all_objects if o.type=='MESH']
 return np.min([e[0] for e in boxes],0),np.max([e[1] for e in boxes],0),sum(e[2] for e in boxes)
def ingest(p,keys):
 with db.libraries.load(str(p),link=False) as (source,dest):
  dest.collections=[next(c for c in source.collections if c.startswith(k)) for k in keys]
 assert len(dest.collections)==8 and all(dest.collections)
 # An append may leave an unused Library ID alive in the open process.
 # Only discard it after proving every datablock was localized.
 users=db.user_map()
 assert not [k for k in users if k.library],[(k.name,k.library.filepath) for k in users if k.library][:3]
 for lib in list(db.libraries):
  assert not users.get(lib),[x.name for x in users.get(lib,())][:6]
  db.libraries.remove(lib)
 return dest.collections
def preview(c,p):
 with b.context.temp_override(id=c):
  result=b.ops.ed.lib_id_load_custom_preview(filepath=str(p))
  assert 'FINISHED' in result,result
 assert c.preview and c.preview.is_image_custom and c.preview.image_size[0]>=64
def asset(c,entry,credits):
 key,label,num,title,f,cat,pos,flight=entry
 row=next(u for u in credits if u['编号'].split('_')[0]==num[:2] and u['采用集合'])
 assert c.library is None and not c.children and c.instance_offset.length<1e-8
 assert all(o.parent is None and o.type in ('MESH','LIGHT') and not o.animation_data for o in c.all_objects)
 sc().collection.children.link(c)
 a0,b0,faces=bounds(c)
 z=float(-a0[2]) if flight is None else flight
 for o in c.all_objects:
  assert len(o.users_collection)==1
  o.location.z+=z
 a1,b1,total=bounds(c)
 assert total==faces and np.max(abs(b1-a1-(b0-a0)))<.00001
 assert abs(a1[2])<1e-5 if flight is None else a1[2]>.1
 sc().collection.children.unlink(c)
 c.name=num+'   /   '+label
 c.asset_mark()
 c['Source']=row['作品页'];c['Model']=row['原作'];c['Provenance']=row['原档SHA256']
 c['Original model author']=row['署名']
 c['License']=row['许可'];c['Fittings']=row['改动']
 c['Axis']='Front -Y, up +Z, 1 BU = 1 m'
 c['Service']='Standing on Z = 0' if flight is None else 'Airborne. Add altitude to the placement datum.'
 c['Minimum Z']=float(a1[2]);c['Original Z shift']=z
 a=c.asset_data
 a.catalog_id=uid(CATS[cat])
 a.author=row['署名'].split(' (')[0][:62]
 if hasattr(a,'license'):a.license=row['许可'].split(' (')[0]
 dims=b1-a1
 d=' × '.join('%.2f'%v for v in dims)
 a.description=label+'   /   '+d+' m   ·   '+('Z0 落地' if flight is None else '飞行构型')+'   ·   -Y front   +Z up.   See Ledger/Fleet.csv'
 for k in (num,title.split(' ')[0],label.split(' · ')[0],label.split(' · ')[1],CATS[cat].split(' · ')[1],'Flight deck','Coruscant','Temple at Dusk'):
  if k not in a.tags.keys():a.tags.new(k)
 image=DEL/f'Review/Fleet/NorthPier_{f:04}.png'
 preview(c,image)
 assert not c.library
 print(c.name,len(c.all_objects),faces,round(z,6),d,flush=True)
 return dict(collection=c.name,source_collection=key,catalog=CATS[cat],uid=a.catalog_id,description=a.description,mode=c['Service'],
  dimensions_m=dims.tolist(),min_xyz_m=a1.tolist(),max_xyz_m=b1.tolist(),correction_m=z,objects=len(c.all_objects),
  lights=sum(o.type=='LIGHT' for o in c.all_objects),faces=faces,author=c['Original model author'],url=c['Source'],
  license=c['License'],reference=str(image.relative_to(DEL)),preview_source_sha256=digest(image),position=list(pos))
def lettering(co,words,x,y,h,finish,align='CENTER'):
 t=db.curves.new('Stencilled lettering','FONT');t.dimensions='2D'
 t.body=words;t.size=h;t.align_x=align;t.align_y='CENTER';t.space_character=1.17;t.resolution_u=6
 t.materials.append(finish)
 return obj('Title  /  '+words,t,co,p=(x,y,.003))
def scale_set(craft,rows):
 # A real two-metre deck with punched crosses and flush reference rings.
 co=collection('Survey   /   apron marks')
 dock=collection('Survey   /   parked instances')
 lightbox=collection('Survey   /   camera and soft boxes')
 deck=mat('Apron • blue graphite','191e28',.656,.363)
 metal=mat('Apron • paired widths','0e1421',.458,.542)
 chalk=mat('Apron • old primer','586371',.54,.313)
 fine=mat('Apron • division','434c58',.62,.291)
 straw=mat('Apron • ochre wash','c08b4d',.534,.264)
 ink=emit('Apron • white type','c6d4e1',1.635)
 glint=emit('Apron • ochre type','f4bf7f',1.846)
 g=Batch('Ledger   /   two metre joints',co,bv=.0029)
 g.block((0.,0.,-.122),(178.,144.,.109),metal)
 for i in range(-29,30):
  for j in range(-17,18):g.block((i*2.,j*2.,-.041),(1.991,1.991,.082),deck)
 g.finish()
 g=Batch('Ledger   /   survey datum',co)
 for i in range(-45,46):
  for j in range(-26,27):
   major=not(i%5 or j%5)
   if not major and (i+j)%2:continue
   for r in (0.,pi/2):
    g.block((i,j,.0007),(.314 if major else .115,.019,.0012),chalk if major else fine,r)
 # One metre ticks and a five metre baseline at both edges.
 for k in (-1.,1.):
  g.block((42.6*k,0.,.0011),(.023,49.03,.002),chalk)
  for j in range(-24,25):
   g.block(((42.87 if j%5 else 43.071)*k,j,.0011),(.464 if j%5 else .88,.034,.002),straw if not j%5 else chalk)
 for index,(ship,cfg,row) in enumerate(zip(craft,CRAFT,rows)):
  key,label,num,title,f,cat,(x,y),flight=cfg
  place=instance(ship,'Position  /  '+label,(x,y,0),dock)
  place['Configuration']=num
  lane=.072 if index<5 else -22.08
  card=8.24 if index in (3,4) else 10.48
  g.rounded((x,lane,.00145),(card,1.41,.0012),.096,metal)
  nameplate=lettering(co,num+'    '+title,x,lane,.682,ink)
  b.context.view_layer.update()
  assert nameplate.dimensions.x<card-.694,(title,nameplate.dimensions.x,card)
  for k in (-1.,1.):g.block((x+k*(card*.5-.037),lane,.00199),(.054,.79,.0015),straw)
  # Annotate actual width at each stern.
  w,l,h=row['dimensions_m']
  ly=y+row['max_xyz_m'][1]+.396
  g.block((x,ly,.00108),(w,.021,.0012),chalk)
  for k in (-1.,1.):g.block((x+k*w/2,ly,.00133),(.021,.325,.0017),straw)
  if index in (3,4):
   g.band((x,y,.00169),4.44,4.477, .0011,straw,216)
   g.band((x,y,.00169),4.331,4.348,.0011,fine,216)
 lettering(co,'N O R T H    P I E R',31.12,22.435,1.44,ink)
 lettering(co,'S E R V I C E     /     F L I G H T',31.12,20.594,.584,glint)
 for y in (19.417,23.956):
  g.block((31.12,y,.0012),(17.4,.031,.0015),straw)
  for k in (-1,1):g.block((31.12+8.646*k,y,.00185),(.154,.156,.001),chalk,pi*.25)
 for x in (26.2,36.1):
  for j in range(40):
   r=2*pi*j/40
   g.block((x+4.608*cos(r),9.82+4.608*sin(r),.0016),(.309 if j%5==0 else .114,.037,.0014),straw if not j%5 else chalk,r)
  lettering(co,'8.00 M',x,3.735,.653,glint)
  for k in (-1,1):g.block((x+k*2.369,3.735,.00184),(1.62,.033,.0017),straw)
 g.block((0.,-23.479,.00116),(85.2,.026,.0018),chalk)
 lettering(co,'TEMPLE AT DUSK    /    CORUSCANT',-42.5,-24.711,.797,ink,'LEFT')
 lettering(co,'ONE METRE DIVISIONS',.0,-24.711,.552,glint)
 lettering(co,'5 M',35.53,-24.764,.647,ink,'RIGHT')
 for j in range(5):g.block((37.4+j,-24.763,.00118),(.988,.212,.002),chalk if j%2 else straw)
 g.finish()
 world_fill('c2cee0',.448)
 panel(lightbox,'Warm strip',(-23.1,-46.,53.),(0.,0.,2.),48.0,8.16,139600.,'ffdbb6')
 panel(lightbox,'Daylight',(34.,17.,44.),(0.,0.,6.),17.,27.,63700.,'acccff')
 panel(lightbox,'Reflection',(-17.,42.9,32.),(0.,0.,2.),32.,5.,73480.,'cedeff')
 hero=cam('Survey   /   orthographic plan',(0.,0.,122.),(0.,0.,0.),62.,lightbox)
 hero.rotation_euler=(0.,0.,0.);hero.data.type='ORTHO';hero.data.ortho_scale=94.
 hero['Scale']='The projection is 94 m wide at a 16:9 aspect ratio.'
 sc().camera=hero
def build(folder):
 b.ops.wm.read_factory_settings(use_empty=True)
 s=sc()
 setup(s);s.name='North Pier   /   eight configurations'
 s.cycles.device='CPU';s.cycles.denoising_use_gpu=False;s.render.use_motion_blur=False;s.frame_end=1
 s['Variant']='flightdeck+sill';s['Guide']='Use the eight marked collections. The deck, light and camera stay here.'
 s.view_settings.exposure=-1.108
 credits=list(csv.DictReader((DEL/'Documentation/Ledger/Fleet.csv').open(encoding='utf-8-sig')))
 ships=ingest(BASE,['Fleet / '+c[0]+' • ' for c in CRAFT])
 # Unmoor keeps a shared fuselage. Give the deployed version independent
 # transforms and mesh data so that landing changes cannot reach it.
 for o in list(ships[-1].objects):
  if len(o.users_collection)>1:
   assert set(o.users_collection)==set(ships[-2:])
   item=o.copy();ships[-1].objects.link(item);ships[-1].objects.unlink(o)
  else:item=o
  if item.data.users>1:item.data=item.data.copy()
 reports=[asset(c,entry,credits) for c,entry in zip(ships,CRAFT)]
 assert len({o for c in ships for o in c.all_objects})==sum(len(c.all_objects) for c in ships)
 scale_set(ships,reports)
 assert not db.libraries
 for im in db.images:
  if im.source=='FILE':assert im.packed_file,im.name
 b.context.preferences.filepaths.save_version=0
 for screen in db.screens:
  for area in screen.areas:
   if area.type=='VIEW_3D':area.spaces.active.shading.color_type='MATERIAL'
 folder.mkdir(exist_ok=True,parents=True)
 out=folder/NAME
 assert not out.exists()
 s.render.filepath='//../../work/preview/FlightDeck_'
 shelve(s,out)
 with (folder/'blender_assets.cats.txt').open('w') as f:
  f.write('VERSION 1\n\n')
  for cat in CATS:f.write(uid(cat)+':'+cat+':'+cat+'\n')
 info=dict(file='Fleet/'+NAME,sha256=digest(out),base=digest(BASE),assets=reports)
 (folder/'FlightDeck.json').write_text(json.dumps(info,ensure_ascii=False,indent=1)+'\n')
 return info

def reopen(folder,test,render,width,samples):
 p=folder/NAME
 ledger=DEL/'Documentation/Ledger/FlightDeck.json' if folder==DEL/'Fleet' else folder/'FlightDeck.json'
 info=json.loads(ledger.read_bytes());data=info['assets']
 assert len(data)==8 and digest(p)==info['sha256']
 if test:
  b.ops.wm.read_factory_settings(use_empty=True)
  ships=ingest(p,[r['collection'] for r in data])
  assert len(db.collections)==8 and not db.libraries
  for row,c in zip(data,ships):
   assert not c.library and len(c.all_objects)==row['objects']
   sc().collection.children.link(c)
   a1,b1,count=bounds(c)
   assert count==row['faces'] and np.max(abs(a1-row['min_xyz_m']))<.00001
   assert np.max(abs(b1-row['max_xyz_m']))<.00001
   assert len(c.asset_data.tags)>4 and c.asset_data.catalog_id==row['uid']
   assert c.preview and c.preview.is_image_custom and c.preview.image_size[0]>=64
   sc().collection.children.unlink(c)
   print('Appended',c.name,c.preview.image_size[:],count,flush=True)
  assert not any(i for i in db.images if i.source=='FILE' and not i.packed_file)
  print('Archive free of external dependencies',len(db.images),len(db.collections),len(db.objects),flush=True)
 if render:
  b.ops.wm.open_mainfile(filepath=str(p),load_ui=False,use_scripts=False)
  assert not db.libraries
  s=sc();s.cycles.device='CPU';s.cycles.denoising_use_gpu=False
  s.render.resolution_x=width;s.render.resolution_y=round(width*9/16);s.cycles.samples=samples
  s.render.image_settings.color_depth='16' if width>=2560 else '8'
  s.render.filepath=str(folder/('Deck_%s.png'%width))
  b.ops.render.render(write_still=True)
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('folder',type=Path)
 parser.add_argument('--verify',action='store_true')
 parser.add_argument('--render',type=int)
 parser.add_argument('--samples',type=int,default=16)
 o=parser.parse_args(sys.argv[sys.argv.index('--')+1:])
 folder=(ROOT/o.folder).resolve()
 assert ROOT/'work' in folder.parents or (o.verify and not o.render and folder==DEL/'Fleet')
 if not o.verify:build(folder)
 reopen(folder,True,bool(o.render),o.render,o.samples)
 if b.app.background:
  # All writes above are synchronous. Skip the desktop sound driver at shutdown.
  sys.stdout.flush();sys.stderr.flush();os._exit(0)

