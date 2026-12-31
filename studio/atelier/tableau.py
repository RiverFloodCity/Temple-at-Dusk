"""Two independent wardrobe studies in the actual sets.

Rebuild the off-duty pair in front of the press or in the guest gallery.
The four costumes have no frame numbers in the feature.  This keeps
the posing separate from every shot and from the asset-browser takes.
Positions are in metres.  A gaze correction is in the actor's head frame.
"""
from pathlib import Path
import argparse,os,sys,hashlib,shutil,json
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from atelier.stage import CORE,PRESETS,booth
from atelier.register import *
from cast.motion import *
from atelier.unit import focus,address,rel
from lib.masonry import panel

FITTING={**PRESETS,24:'linework+relax+silversmith+pads+padform+reserve+oiled+passing+repose+longhair'}
LOCATIONS={'lesson':('S10',1,[17,24]),'arrival':('S19',24,[19,21])}
# Position and the blocking of each pair are independent of the feature.
# Each group turns towards the other from an open stance. Camera left
# in the practice room is east; in the loggia it is west.
POSITIONS={
 17:((-4.937,-6.712,.001),-125.5),
 24:((-6.093,-6.776,.001),113.81),
 19:((-.612,.36,.002),43.81),
 21:((.552,.297,.002),-53.15)}
def costume(j):
 return '+'.join((CORE,FITTING[j]))
def body(a,j):
 H=a.H
 # Inward elbow, the thumb forward, and a different load on either
 # foot. Keep shoulders relaxed as the nearer wrist begins to move.
 arms=rest_arms(a)
 for si,S in SIDES:
  w=(.164 if j==17 else .177)+si*(.008 if j in (19,24) else -.006)
  arms[S].update(at=H*V((si*w,-.091-.011*si,.502+si*.009)),
     pole=(si*.483,.668,-.758),thumb=(-.056*si,-.984,.141),
     fingers=(-si*.11,-.239,-.966),curl=(.225,.233,.271,.327,.368))
 if j in (19,21):
  arms['L'].update(at=H*V((.181,-.152,.501)),pole=(.173,.714,-.766),
    fingers=(.015,-.448,-.917),thumb=(-.19,-.87,.394))
 if j==17:
  arms['R'].update(at=H*V((-.171,-.103,.506)),fingers=(.038,-.309,-.952))
  arms['L'].update(at=H*V((.052,-.149,.666)),pole=(.474,.48,-.864),
     fingers=(-.77,-.636,.161),thumb=(-.306,.005,.93),curl=(.224,.341,.427,.48,.531))
  hip=(.1,1.,2.7);chest=(-.78,1.26,6.83);head=(-4.13,4.07,20.43)
  expr=facecue(1,smile=.306,brow=.173,squint=.108)
 elif j==24:
  arms['R'].update(at=H*V((-.098,-.255,.723)),pole=(-.408,.414,-.903),
     fingers=(-.145,-.972,.162),thumb=(.535,.49,.776),fan=(5.1,1.16,-1.07,-4.11),
     curl=(.262,.072,.17,.212,.254))
  hip=(.32,-.3,-1.83);chest=(1.28,-1.,-5.21);head=(4.73,-1.9,-13.33)
  expr=facecue(1,smile=.162,brow=.192,squint=.103,part=.057)
 elif j==19:
  arms['R'].update(at=H*V((-.221,-.236,.681)),pole=(-.434,.356,-.928),
     fingers=(-.401,-.821,.193),thumb=(.843,.328,.371),curl=(.237,.093,.104,.167,.243))
  hip=(.07,.25,2.22);chest=(-1.37,-.72,6.34);head=(-5.22,2.4,26.178)
  expr=facecue(1,smile=.271,brow=.041,squint=.11,part=.082)
 else:
  arms['R'].update(at=H*V((-.018,-.194,.676)),fingers=(.687,-.65,.235),
     thumb=(.12,.286,.924),curl=(.392,.227,.271,.357,.484),spread=.42)
  hip=(1.4,-.2,-2.46);chest=(2.44,-.31,-6.68);head=(4.81,-2.,-21.91)
  expr=facecue(1,smile=.087,brow=.15,squint=.103)
 return dict(arms=arms,pelvis=H*V((.0077 if j in (17,19) else -.006,0,.006)),
      hip=hip,chest=chest,head=head,gaze=(0,0)),expr
def turn(a,D):
 Q=rot(rad(a.yaw)).to_3x3()
 H=Q@D['Head'].to_3x3()
 p=a.p+Q@(D['Head']@((a.j0('eye.L')+a.j0('eye.R'))*.5))
 return p,H
def act(s,jobs,frame):
 base=s['Variant']
 people={}
 notes={}
 for j in jobs:
  s['Variant']=costume(j)
  name,suit=RUNWAY[j]
  p,yaw=POSITIONS[j]
  a=Actor(name,p=p,yaw=yaw,suit=suit,lod=0,edition=j)
  q,expr=body(a,j)
  D=a.solve(**q)
  people[j]=a,q,expr,turn(a,D)
 for j,(a,q,expr,(p,H)) in people.items():
  s['Variant']=costume(j)
  other=next(k for k in jobs if k!=j)
  aim=people[other][-1][0]
  local=(H.inverted()@(aim-p)).normalized()
  pitch=-math.degrees(asin(local.z));yaw=math.degrees(atan2(local.x,-local.y))
  q['gaze']=(pitch,yaw)
  print('AIM',j,'correction',round(pitch,1),round(yaw,1),flush=True)
  assert max(abs(pitch),abs(yaw))<22.4
  a.pose(frame,express=expr,**q)
 s['Variant']=base
 s.frame_set(frame);b.context.view_layer.update()
 group={j:people[j][0].armature for j in people}
 for j,o in group.items():
  p=sum(address(o),V())*.5
  alt=next(v for k,v in group.items() if k!=j)
  q=sum(address(alt),V())*.5
  look=sum((rel(o,'Gaze.'+v)@V((0,-1,0)) for v in ('L','R')),V()).normalized()
  theta=math.degrees((q-p).angle(look))
  print('EYES',j,tuple(round(v,4) for v in p),'residual',round(theta,4),flush=True)
  assert theta<.12
  notes[j]=dict(eye=list(p),aim=list(q),gaze=list(look),residual_degrees=theta,
        actor=RUNWAY[j][0],costume=costume(j),feet=POSITIONS[j])
 return group,notes

def lights(s,k,option):
 if option=='room':return
 co=collection('Portrait  /  bounce')
 def fill(name,p,q,w,h,pw,tint,angle):
  a=panel(co,name,p,q,w,h,pw,tint,angle)
  a.visible_glossy=False
 if k=='lesson':
  fill('Amber off the floor',(-5.803,-5.833,2.191),(-5.076,-6.718,1.512),.788,.829,10.14,'#eeeaff',112)
  fill('Daylit door',(-4.221,-7.408,2.457),(-5.654,-6.813,1.582),.388,1.21,10.69,'#ffdda8',92)
  fill('The shelf',(-6.53,-7.548,2.16),(-5.951,-6.776,1.703),.29,.843,9.3,'#ffbf7e',86)
 else:
  fill('Last light through the arch',(.187,.581,2.104),(.15,.219,1.438),.45,.871,2.331,'#ffceb2',112)
  fill('Blue return',(-.278,-.873,1.739),(.48,.21,1.568),.872,1.047,3.18,'#a0b8ff',114)
  fill('The face in the hood',(-.637,-.476,1.756),(.368,.194,1.748),.543,.842,1.612,'#ffe5d4',63)
  fill('Edge against the sky',(.886,.878,2.452),(.375,.263,1.612),.611,1.312,17.223,'#aecbff',96)
  fill('Over the hand',(.18,-.586,2.057),(-.52,.355,1.623),.668,1.12,2.531,'#f1d5b8',81)
def views(k):
 if k=='lesson':
  return dict(
    Study=((-5.331,-3.157,1.505),(-5.514,-6.74,1.34),66.04,2.91,-.062),
    Bench=((-7.125,-3.815,1.566),(-5.401,-6.68,1.342),67.547,3.72,.092),
    Tablet=((-4.102,-3.57,1.476),(-5.507,-6.742,1.355),70.73,4.06,.15),
    **{'17':(-145,1.2,.815,.475,.315,81,2.74),
       '24':(129,-.4,.928,.584,.327,83,2.56)})
 return dict(
    Threshold=((-.816,-3.891,1.592),(-.035,.325,1.423),72.83,4.85,-.106),
    Arcade=((-.423,-3.263,1.476),(-.046,.313,1.46),59.542,4.821,-.136),
    Compass=((-1.245,-3.683,1.661),(-.027,.31,1.398),70.86,4.88,-.034),
    **{'19':(28.5,.83,.794,.399,.322,72,3.136),
       '21':(-30.15,-1.56,1.043,.573,.327,72,3.998)})
def compose(s,people,key,params,width):
 if key.isdecimal():
  j=int(key)
  angle,rise,span,tx,ty,focal,stop=params
  p,q,d,eyes,look=focus(dict(span=span,at=(tx,ty),yaw=angle,rise=rise,absolute=True,lens=focal),people[j])
  h=width*4//3
 else:
  p,q,focal,stop,pull=params
  d=(V(p)-V(q)).length+pull
  h=round(width*9/16)
 lens=cam('Tableau   /   '+key,p,q,focal,ap=stop,focus=d)
 if key.isdecimal():
  lens.data.sensor_fit='VERTICAL'
  lens.data.sensor_height=32.;lens.data.sensor_width=24.
 else:lens.data.sensor_fit='HORIZONTAL';lens.data.sensor_width=36.
 lens.data.dof.aperture_blades=9
 s.camera=lens
 s.render.resolution_x=width;s.render.resolution_y=h
 return dict(seat=list(p),aim=list(q),lens=focal,aperture=stop,focus=d,gate=[width,h])
def main(a):
 from film import setup
 shot,f,players=LOCATIONS[a.room]
 src=ROOT/'delivery/Blender'/(shot+'.blend')
 if a.fitting:
  b.ops.wm.read_factory_settings(use_empty=True)
  s=sc();setup(s);s['Variant']='';booth()
 else:
  b.ops.wm.open_mainfile(filepath=str(src),load_ui=False,use_scripts=False)
  s=sc()
  for col in list(db.collections):
   if col.name.startswith('Cast   /   '):col.hide_render=True;col.hide_viewport=True
  for o in s.objects:
   if o.name.startswith(('Practice float','Movement  /  lesson','Floating study')):o.hide_render=True
  s.frame_set(f)
 people,notes=act(s,players,f)
 if a.fitting:return
 lights(s,a.room,a.key)
 r=s.render;r.use_border=False;r.use_motion_blur=False;r.use_persistent_data=True;r.resolution_percentage=100
 r.pixel_aspect_x=r.pixel_aspect_y=1.
 r.image_settings.file_format='OPEN_EXR';r.image_settings.color_mode='RGB'
 r.image_settings.color_depth='16';r.image_settings.exr_codec='PIZ'
 s.cycles.device='CPU';s.cycles.denoising_use_gpu=False;s.cycles.use_denoising=True
 s.cycles.samples=a.samples;s.cycles.use_adaptive_sampling=a.samples>18
 s.cycles.adaptive_min_samples=max(4,round(a.samples*.132));s.cycles.adaptive_threshold=.01
 dst=a.path.resolve()
 assert dst.is_relative_to(ROOT/'work')
 dst.mkdir(exist_ok=True,parents=True)
 with src.open('rb') as fp:sha=hashlib.file_digest(fp,'sha256').hexdigest()
 for k,params in views(a.room).items():
  if a.only and k not in a.only.split(','):continue
  width=a.still if k.isdecimal() else a.width
  lens=compose(s,people,k,params,width)
  out=dst/(k+'.exr')
  data=dict(shot=shot,stage_frame=f,id=k,lens=lens,wardrobe=notes,samples=a.samples,light=a.key,location_sha256=sha,feature=False)
  receipt=out.with_suffix('.json')
  raw=json.dumps(data,indent=1,ensure_ascii=False)
  if out.exists():
   assert receipt.read_text()==raw,'use a new folder for a different take'
   continue
  if shutil.disk_usage(dst).free<45*(1<<30):raise OSError('Disk reserve')
  r.filepath=str(dst/('.proof_'+k+'.exr'))
  print('TABLEAU',k,width,flush=True)
  b.ops.render.render(write_still=True)
  receipt.write_text(raw)
  Path(r.filepath).replace(out)
if __name__=='__main__':
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument('room',choices=LOCATIONS)
 p.add_argument('path',type=Path)
 p.add_argument('--fitting',action='store_true')
 p.add_argument('--key',choices=('room','bounce'),default='room')
 p.add_argument('-w','--width',type=int,default=512)
 p.add_argument('--still',type=int,default=348)
 p.add_argument('-s','--samples',type=int,default=12)
 p.add_argument('--only',default='')
 a=p.parse_args(sys.argv[sys.argv.index('--')+1:])
 assert a.still%3==0 and a.width%16==0
 main(a);sys.stdout.flush()
 os._exit(0)
