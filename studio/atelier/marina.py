"""Eight ship fittings from the north apron, with a linked member of the deck crew.
All distance units are physical metres. Each bay uses the same neutral radiometry.
"""
from pathlib import Path
import argparse,sys,os,math,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sets.fleet import *
from lib.masonry import world_fill, panel, pool
from lib.ornament import inscription
from film import setup,shelve

GALLERY=ROOT/'delivery/Blender/NorthPier.blend'
PRE=ROOT/'work/preview/berth'
CREW=ROOT/'delivery/Cast/Players/25_Deck_Engineer.blend'
VERTICAL='06_T-6_Vertical'

# Collection, camera azimuth and elevation, width at target, framing target
# relative to ground, service mechanic, offset from landing datum.
SKINS=[
 (NU,-35.,10.4,41.8,(0.,-1.638,7.156),(-3.56,-12.911,0.),0.),
 (T6,35.,15.1,39.93,(.0,-.468,3.46),(5.51,-9.792,0.),.224),
 (GUN,-34.5,15.,27.96,(0.,.0,3.467),(-4.258,-7.451,0.),.323),
 (FIGHTER,-42.5,16.,9.713,(0.,-.138,1.061),(-2.134,-.345,0.),.537),
 (DELTA,42.5,16.,9.713,(0.,-.138,1.061),(2.134,-.345,0.),.537),
 (ETA,32.,6.8,42.824,(0.,.011,7.982),(3.108,-6.843,0.),0.),
 (VERTICAL,-29.,8.2,59.917,(0.,-.414,12.123),(-6.313,-5.1,0.),.641),
 ('07A_Eta',151.,8.4,49.66,(0.,-.216,10.676),(7.376,1.136,0.),6.963)]
def carpet():
 m,g=startmat('Field • dark titanium and silica','2f3442')
 c=g.node('TexCoord').outputs['Object']
 lines=g.noise(g.vec('MULTIPLY',c,(1.,.084,1.)),48.,4,.671,.26)
 t=g.noise(c,1.1,4.7,.712,.125)
 grain=g.noise(c,268.,2.5,.662,.68)
 base=g.tint('434455',g.madd(t,.767,.571))
 rough=g.add(g.madd(lines,.236,.19),g.mul(t,.147),g.mul(grain,.071))
 g.result(g.bsdf(base,rough,.532,g.bump(grain,.000425,.614,g.bump(lines,.000761,.623))))
 return m
def booth():
 co=collection('Stages   /   ground plane and clerestory',False)
 floor=carpet()
 slate=mat('Field • curved rear wall','252c39',.824)
 g=Batch('Seamless horizon',co)
 section=[(-105.,-.015),(17.,-.015)]+[(17.+12*sin(t),11.985-12*cos(t)) for t in np.linspace(.0,pi*.5,43)[1:]]+[(29.,69.)]
 g.rows([[(-152.,y,z),(152.,y,z)] for y,z in section],slate,wrap=False,sm=True)
 g.finish()
 g=Batch('Tiles • two metre folding',co,bv=.005)
 for i in range(-32,33):
  for j in range(-23,9):
   g.block((i*2.0,j*2.,-.072),(1.994,1.994,.144),floor)
 g.finish()
 dark=mat('Graphite • bay','131823',.366,.431)
 metal=mat('Wear strips','818792',.27,.841)
 yellow=mat('Apron • chalk and gold','cda367',.425,.354)
 pale=mat('Apron • fog white','b6b3aa',.52,.123)
 lamp=emit('Apron • lamp','fec38c',3.417)
 g=Batch('Plates • one metre marks',co)
 for i in range(-19,20):
  for j in range(-19,18):
   if i%2 and j%2:continue
   for a in (0,pi/2):
    g.block((i,j,.00046),(.154,.009,.0007),metal,a)
 g.finish()
 g=Batch('North datum • two rails',co)
 for x in (-16.5,16.5):
  g.block((x,-7.,.00061),(.42,44.,.001),dark)
  for k in (-1,1):g.block((x+.22*k,-7.,.0011),(.018,44.,.0013),metal)
  for j in range(-18,16):
   g.block((x,j,.0015),(.348 if j%5==0 else .205,.048,.001),pale if j%5==0 else yellow)
   if j%5==0:g.block((x,j+.26,.002),(.132,.256,.0011),lamp)
 g.finish()
 # The front seam carries a clean, reflected band of light.
 keyPt=(0.,0.,3.3)
 panel(co,'Plane • daylight',(-13.,-17.6,23.634),keyPt,10.8,18.3,20541.,'ffe0bf',122)
 panel(co,'Plane • cool return',(19.7,-15.62,12.95),keyPt,13.62,17.3,10560.,'c6deff',136)
 panel(co,'Skylight • through louvres',(2.8,6.86,29.953),keyPt,27.,4.25,12421.,'d0e6ff',112)
 panel(co,'Rim • amber',(17.541,10.27,16.35),keyPt,5.87,17.51,24105.,'ffcc94',114)
 # Keep the lower edge of the long source above the floor even on
 # the wide angle used to see the vertical wing.
 if opt('suspended'):
  panel(co,'Rim • cobalt',(-19.18,10.21,10.994),keyPt,5.18,15.94,15760.,'b4d5ff',122)
 else:
  panel(co,'Rim • cobalt',(-19.18,10.21,7.863),keyPt,5.18,18.,14890.,'b4d5ff',122)
 for o in co.objects:
  if 'Rim •' in o.name:
   o.visible_glossy=False
   o.data.specular_factor=0.
  if o.name.startswith('Plane • cool'):o.data.energy*=.74
 pool(co,'Cyclorama • gradient',(-1.,4.,26.8),(0.,32.,1.464),67561.,'c1d9f0',71,.867,1.81)
 return co
def crew():
 with db.libraries.load(str(CREW),link=True,relative=False) as (source,out):
  out.collections=[n for n in source.collections if n.startswith('Cast   /   25')]
 assert len(out.collections)==1
 person=out.collections[0]
 return person
def inlay(co,center,code,r):
 dark=mat('Band • dark titanium','191c26',.453,.416)
 cream=mat('Band • calibration','b79e76',.598,.386)
 white=mat('Band • letters','8c949c',.335,.544)
 lightblue=emit('Band • ground line','92ebff',3.51)
 beam=emit('Band • interval','ffe6ae',6.117)
 g=Batch(code+' • points of the compass',co)
 with g.xf(center):
  g.band((0.,0.,.0016),r-.039,r+.044,.0018,cream,384)
  g.band((0.,0.,.0015),r+.13,r+.265,.0018,dark,384)
  g.band((0.,0.,.0016),r+.291,r+.306,.0018,white,384)
  for i in range(120):
   with g.xf(r=i*tau/120):
    g.block((0.,r-.264,.002),(.03 if i%5 else .087,.29 if i%5 else .399,.0012),white if i%5 else cream)
    if i%10==0:
     g.rounded((0.,r+.196,.0028),(.48,.075,.0014),.028,lightblue if i in (0,60) else beam)
    if i%30==0:
     inscription(g,(1.73,r+.639,.002),2.13,.255,.001,white,seed=4+i+len(code),n=13,plane='XY')
 g.finish()
FINISH='+thruster+smolder+husk+transom+drydock+ashfall+capstan+rivetcaps+suspended+sill'
def build(trial=None,options=FINISH):
 output=trial/'NorthPier.blend' if trial else GALLERY
 proof=trial if trial else PRE
 if trial:trial.mkdir(exist_ok=True,parents=True)
 b.ops.wm.read_factory_settings(use_empty=True)
 b.context.preferences.filepaths.save_version=0
 s=sc();setup(s)
 s.name='North Pier   /   Service fleet'
 s['Series']='Flight and apron configurations.  One-metre crosses, two-metre seams.  +Z up, nose -Y.'
 s['Origin']='User source Temple_Fleet.blend, rebuilt and fitted for S01, S02, S03, S21, S22, S23 and S24.'
 s['Variant']='dockmaster+refit+gangway+climb+fireclay+louvre+scree+chine+laminated+dormer+iceclear'+options;s.frame_end=192
 s.render.use_motion_blur=False
 s.view_settings.exposure=-2.015
 world_fill('b8c8dd',.315)
 common=booth();person=crew()
 banks=[];info={}
 for i,(code,angle,elev,span,offset,ground,base) in enumerate(SKINS):
  co=collection('Bay %02d   /   '%(i+1)+code)
  # No geometry is scaled to fill the frame. The camera moves instead.
  center=V(((i-3)*376.,0.,0.))
  instance(common,code+' • light stage',center,co,r=pi if code=='07A_Eta' else 0.)
  instance(person,code+' • scale',center+V(ground),co,r=rad(angle*.514+126.))
  if code=='07A_Eta':
   from sets.paintshop import unmoor
   ship=unmoor(ready(ETA),None)
  else:ship=ready(code,None,code==NU,code==NU)
  ship.asset_mark()
  ship.asset_data.description='Temple at Dusk. '+code+'   /   metric. Add Z '+str(base)+' m on a flat pad.'
  ship.asset_data.author='Temple at Dusk   /   See Ledger/Fleet.csv'
  for tag in ('Apron','Coruscant','Ships','Dusk'):ship.asset_data.tags.new(tag)
  craft=instance(ship,code+' • at rest',center+V((0.,0.,base)),co)
  craft['Ground offset']=base
  if code in (VERTICAL,'07A_Eta'):craft['Status']='Flight, no contact with deck'
  inlay(co,center,code,{NU:14.875,T6:14.345,GUN:11.955,FIGHTER:4.36,DELTA:4.36,VERTICAL:12.,ETA:8.737,'07A_Eta':15.48}[code])
  target=center+V(offset)
  lens=66. if code not in (DELTA,FIGHTER) else 58.
  d=span*lens/36.
  a,z=rad(angle),rad(elev)
  loc=target+V((sin(a)*cos(z),-cos(a)*cos(z),sin(z)))*d
  hero=cam('Survey • '+code,loc,target,lens,co)
  hero['Original source']=code;hero['Span']=span
  marker=s.timeline_markers.new(code,frame=1+i*24);marker.camera=hero
  banks.append(hero)
  for name,vec in [('Profile',(1,0,0)),('Plan',(0,0,1)),('Bow',(0,-1,0))]:
   pt=center+V((0.,0.,offset[2]))
   o=cam(name+' • '+code,pt+V(vec)*56.,pt,67.,co)
   o.data.type='ORTHO';o.data.ortho_scale=55.
   if name=='Plan':o.rotation_euler=(0.,0.,0.)
  info[code]=dict(origin=center[:],angle=angle,elev=elev,span=span,cam=hero.name,source=ship.name,offset=base)
 s.camera=banks[0];s.frame_set(1)
 s.render.filepath='//../../work/preview/berth/North_'
 if not proof.is_dir():proof.mkdir(parents=True)
 (proof/'bays.json').write_text(json.dumps(info,indent=1,ensure_ascii=False))
 person.library.filepath=b.path.relpath(str(CREW),start=str(output.parent))
 print('LIBRARY',person.library.filepath,flush=True)
 shelve(s,output)
if __name__=='__main__':
 parser=argparse.ArgumentParser()
 parser.add_argument('--trial',type=Path)
 parser.add_argument('--options',default=FINISH)
 args=parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
 trial=(ROOT/args.trial).resolve() if args.trial else None
 if trial and (not trial.is_relative_to(ROOT/'work') or (trial/GALLERY.name).exists()):raise ValueError(trial)
 build(trial,args.options)
 sys.stdout.flush();os._exit(0)
