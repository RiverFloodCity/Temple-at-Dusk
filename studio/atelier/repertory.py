"""Individually cast, reusable background performances in five sizes of habit.
Each library contains five live armatures at unit scale, with a separate
instance for display. The crowd references those same collections by link.
Blender -b --factory-startup --python-exit-code 1 -P studio/atelier/repertory.py -- 0,1
"""
import os,sys,argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from atelier.stage import CORE,HOME,WORK,booth
from atelier.register import *
from cast.motion import *
from lib.finish import *
from film import setup,shelve
from dataclasses import replace


NAMES="""Mira Venn Srid Jano Gann
Idir Kehl Tuni Noa Seo
Lore Nemat Seen Quin Rillan
Kelli Obin Devra Teroa Winn
Tavu Lio Shena Hema Voss
Nel Ferrin Evele Dai Neth""".split()
# The walking paths are local to the asset. Time runs from 1 to 96 inclusive.
# Same metric centre for every asset (no hidden display-stage spacing).
NUMBERS=(17,18,19,20,21)
STYLES=['crown clip wave clip clip','clip grizzled loose knot wave','clip curls knot clip clip','curls wave crown knot wave','knot clip crown clip curls','clip wave loose crown wave']
HEIGHT=[
 (1.527,1.848,1.701,1.238,1.784),(1.643,1.712,1.683,1.137,1.873),
 (1.568,1.749,1.636,1.331,1.799),(1.582,1.803,1.768,1.286,1.789),
 (1.66,1.924,1.711,1.165,1.762),(1.521,1.774,1.612,1.357,1.835)]
# variation is in the performer before its geometry is built
KIN=[[1,2,1,0,2],[2,0,2,2,0],[0,1,2,1,1],[1,0,0,2,0],[2,0,1,0,2],[0,2,0,1,1]]
AGE=[[-.453,.111,.488,-.978,.546],[-.276,.754,.256,-1.,.04],[-.551,.206,.322,-.845,.278],[-.434,.077,.539,-.904,.358],[-.367,.216,.083,-1.,.733],[-.567,.342,.256,-.763,.191]]
# colours multiply the wool, leaving seams and the shadow response intact
CLOTH=[((1.22,.937,.751),(.81,.683,.618),(1.01,.68,.56)),((.491,.538,.617),(.724,.617,.589),(.513,.823,.863)),
       ((.579,.642,.733),(1.34,1.31,1.227),(.625,.521,.418)),((1.228,1.368,1.41),(.687,.524,.513),(1.029,1.211,1.314)),
       ((.494,.371,.326),(1.01,.839,.729),(.631,.806,1.263)),((.754,.881,.61),(.77,.911,.717),(1.026,.939,.613))]
LIGHTS=['#5d4431','#573a27','#386165','#34433a','#674128','#644628','#3e3529']
def company_path(i):return HOME/'Company'/('Unit_%02d.blend'%(i+1))
def tag(i,k):return 'Company   /   %02d  ·  %s'%(i*5+k+1,NAMES[5*i+k])
def profile(i,k):
 j=NUMBERS[k]
 role,suit=RUNWAY[j]
 default=record(CAST[role],j)
 idx=5*i+k;seed=18078+idx*728
 R=random.Random(seed)
 sex=('female' if j==19 else 'male' if j in (18,21) else 'female' if (i+int(k==3))%2==0 else 'male')
 family=KIN[i][k];age=AGE[i][k]
 derm=('_'.join(('middleage' if age>.298 else 'young',('caucasian','african','asian')[family],sex)))
 # Each head is a new mixture of MakeHuman targets and uses a different set of landmarks.
 pop=np.array([R.uniform(.049,.25) for _ in range(3)])
 pop[family]=R.uniform(.422,.963);pop/=pop.sum()
 face=R.choice(('head-oval','head-square','head-invertedtriangular','head-rectangular'))
 marks={face:R.uniform(.242,.621),'head-scale-horiz-incr':R.uniform(-.087,.151),
        'chin-prominent-incr':R.uniform(-.155,.25),'chin-height-incr':R.uniform(-.21,.181),
        'chin-width-incr':R.uniform(-.259,.231),'cheek-bones-incr':R.uniform(.113,.374),
        'mouth-angles-up':R.uniform(-.17,.23),'mouth-upperlip-volume-incr':R.uniform(.031,.242),
        'nose-width1-incr':R.uniform(-.112,.351),'nose-curve-convex':R.uniform(-.157,.315),
        'nose-scale-depth-incr':R.uniform(-.173,.21),'eyebrows-angle-up':R.uniform(-.193,.26),
        'cheek-volume-incr':R.uniform(.203,.39) if k in (0,3) else R.uniform(.0,.138)}
 # Two original non-human families, completely separate from the named players.
 crest={12:'pearl',16:'ivory',23:'pearl'}.get(idx,'')
 name=NAMES[idx]
 hair='short02' if sex=='male' else 'bob02'
 pigment=R.choice(['22181a','3b2217','211922','1e1817','472917','332018'] if family>0 else ['885034','492b1d','572718','71533b','352719'])
 part=replace(default,name=name,sex=sex,derm=derm,mix=tuple(pop),H=HEIGHT[i][k],age=age,
  dye='#'+pigment,iris=LIGHTS[(idx+i)%len(LIGHTS)],brow=R.choice((3,5,7,8,9,11)),hair='' if crest else hair,crest=crest,
  changes=' '.join(f'{x}:{q:.4f}' for x,q in marks.items()),bulk=R.uniform(.941,1.035))
 style=dict(casting=part,cut=STYLES[i].split()[k],salt=(max(0.,age-.26)*.891),stubble=j==21 and i in (0,2,4))
 return part,suit,style
def tintmaterial(mat,col,suffix):
 """Separate look per prototype, with the same textile node tree and shared source images."""
 if not mat or not mat.node_tree:return None
 m=mat.copy();m.name=mat.name+'  ·  '+suffix
 t=m.node_tree;g=Graph(t,False)
 n=next((n for n in t.nodes if n.type=='BSDF_PRINCIPLED'),None)
 if not n:return m
 p=n.inputs['Base Color']
 src=p.links[0].from_socket if p.links else tuple(p.default_value[:3])
 c=g.tint(src,col)
 t.links.new(c,p)
 c.node.location=n.location+V((-245.,27.))
 return m
def dye(a,i,k):
 key=(2*i+k)%6;scheme=CLOTH[key]
 palette={}
 for source,tint in zip((a.coat,a.trim,a.mantle),scheme):
  if source not in palette:palette[source]=tintmaterial(source,tint,a.name)
 # Additional coloured facings: different value to the coat beneath.
 if hasattr(a,'faces') and k in (1,2,4):
  palette[a.faces]=tintmaterial(a.faces,scheme[1] if k!=2 else [(1.063,.54,1.),(2.,.918,.837),(.754,.873,1.43),(2.673,.631,.34),(1.26,1.183,.936),(2.22,1.31,.71)][i],a.name)
 for ob in a.co.all_objects:
  if ob.type!='MESH':continue
  for slot in ob.material_slots:
   m=palette.get(slot.material)
   if m:slot.material=m
def exchange(a,i,k):
 # Paired conversations. Each listener has a different interval before responding,
 # an individual rest posture and a different angle to their partner's eyeline.
 h=a.H;rn=a.rng;sp=i==5
 lead=[1.,-1.,-1.,1.,1.][k]*(1. if sp else -1.)
 onset=(7,26,5,31,13)[k]+(0 if sp else 32)
 nod=(37,21,68,8,42)[k]+(11 if sp else 0)
 other=HEIGHT[4 if sp else 5][k]
 pitch=math.degrees(atan2((h-other)*.942,1.31))
 skew=[6.7,-12.93,-4.21,9.71,3.61][k]*(-1 if sp else 1)
 a.co['Aim']=skew;a.co['Beat']=onset
 resting=rest_arms(a)
 for si,S in SIDES:
  resting[S].update(at=h*V((si*(.19 if k!=4 else .202),rn.uniform(-.093,-.072),.513+si*.009)),pole=(.503*si,.715,-.962),fingers=(.161*si,-.228,-1.),curl=(.22,.185,.203,.248,.36))
 def listen(q,t,f):
  inflect=step(f,onset-4,onset+16)*step(f,onset+52,onset+28)
  nodding=3.88*pulse(f,nod+5,8.)-1.946*pulse(f,nod+13,9.)
  q['chest']=(.681*sin(4*t)+.344+1.265*inflect,-.56*lead*inflect,skew*.257)
  q['head']=(.773*pitch+nodding+sin(t*5)*.41,.46+2.796*lead*inflect,skew*.661-.634*lead*inflect)
  q['gaze']=(pitch*.227+.244-nodding*.476,.083*skew+1.1*lead*inflect)
  ex=q['express'];ex['smile']=.06+(.338 if sp else .16)*inflect
  ex['brow']=.193*inflect;ex['part']=(.129+.107*cos(f*1.12))*inflect if sp else .018*pulse(f,nod+5,13.)
  q['arms']={s:dict(g) for s,g in resting.items()}
  for si,s in SIDES:
   arm=q['arms'][s]
   reaching=(.947 if sp else .446)*inflect
   if si==lead:
    palm=V((si*.136,-.239,.684))
    arm['at']=arm['at'].lerp(palm*h,reaching)
    arm['fingers']=V(arm['fingers']).lerp(V((-si*.325,-.834,.316)),reaching)
    arm['thumb']=V(arm['thumb']).lerp(V((-si*.764,.088,.666)),reaching)
    arm['curl']=tuple(lerp(x,y,reaching) for x,y in zip(arm['curl'],(.274,.101,.135,.189,.276)))
   else:
    arm['at']+=V((.002*si,-.007,.011))*inflect*h
    arm['curl']=tuple(x*(1.+.421*inflect) for x in arm['curl'])
 quiet(a,ground=.0063,arms=resting,relax=.517,acting=listen,every=3,blinks=[rn.randint(14,64)])
def build_player(i,k,lod=1):
 j=NUMBERS[k]
 part,suit,style=profile(i,k)
 a=Actor(part.name,suit=suit,edition=j,lod=lod,**style)
 a.co.name=tag(i,k)
 a.co['Individual']=part.name;a.co['Group']=TITLES[j-1];a.co['Height']=part.H
 a.co['Detail']=lod;a.co['Cloth mix']=(2*i+k)%6
 a.co['Palette']=part.dye;a.co['Model']=part.derm+'   '+part.crest+'   '+style['cut']
 a.co['Performance']='Transit' if i<4 else 'Listen' if i==4 else 'Reply'
 a.co.asset_mark();a.co.asset_data.author='Tower Light'
 for s in (TITLES[j-1],'Company',a.co['Performance']):a.co.asset_data.tags.new(s)
 dye(a,i,k)
 R=a.rng
 f0=R.randint(15,52);look=R.choice((-1,1))*R.uniform(12,28)
 if i<4:
  def onway(q,t,f):
   w=step(f,f0-9,f0+7)*step(f,f0+43,f0+26)
   pitch,roll,yaw=q['head']
   q['head']=(pitch-2.5*w,roll+1.138*w,yaw+look*w)
   q['gaze']=(-.627*w,.934*look*.215*w)
   q['express']['smile']+=.27*w
   for si,S in SIDES:
    if a.edition in (18,19,21) and 'lilt' not in sc().get('Variant','').split('+'):
     # Angle the travel cloak away from the hand nearest the hilt.
     arm=q['arms'][S]
     arm['at'].x+=si*.013*a.H
     arm['at'].y-=.012*a.H
     arm['curl']=(.179,.127,.158,.204,.269)
  rate=R.uniform(12.54,15.34) if j!=20 else R.uniform(10.66,12.44)
  velocity=R.uniform(.79,.982) if j!=20 else R.uniform(.718,.817)
  # Low discrepancy phase offsets at the first and most readily seen steps.
  phase=(19.-rate*((.165+k*.777+i*1.221+R.uniform(-.048,.048))%2))%(2*rate)
  a.co['Phase start']=phase
  walk(a,speed=velocity,stepframes=rate,phase=phase,blinks=[f0,89-i*3-k],acting=onway,every=2,sway=R.uniform(.67,.929),pitch=R.uniform(.1,4.1))
  a.co['Speed']=velocity;a.co['Period']=2*rate
 else:
  exchange(a,i,k)
  a.co['Speed']=0.
 a.co['Duration']=sc().frame_end
 print('PERFORMER',a.name,j,round(part.H,3),a.co['Performance'],len(a.co.all_objects),flush=True)
 return a
def company(i,args):
 b.ops.wm.read_factory_settings(use_empty=True)
 b.context.preferences.filepaths.save_version=0
 s=sc();s.name='TOWER LIGHT   /   Company %02d'%(i+1)
 setup(s);s['Variant']=CORE+'+apricot+glide+repose+layover+tuck+dart+meridian'
 if i<4:s['Variant']+='+lilt+tuck+gird+roundel+ferrulefit+phrase+balance+company'
 s.frame_end=96;s.render.use_motion_blur=False;s.render.resolution_x=2400;s.render.resolution_y=1240;s.cycles.samples=42
 path=company_path(i) if args.final else WORK/'edit'/('Unit_%02d.blend'%(i+1))
 path.parent.mkdir(parents=True,exist_ok=True)
 co=collection('Population   /   reference instances')
 for k in range(5):
  a=build_player(i,k,args.lod)
  s.collection.children.unlink(a.co)
  o=instance(a.co,a.name,((k-2)*1.088,.617,0),co)
 # Show in the same space as the wardrobe plates, with room to walk forward.
 loc=booth()
 s.camera=cam('Assembly',(0,-9.421,1.463),(0,-.63,.988),43.,loc)
 s.camera.data.type='ORTHO';s.camera.data.ortho_scale=5.854
 # Follow walking players with both the light rig and the camera in this display.
 if i<4:
  pivot=db.objects['Seamless • turn']
  s.camera.parent=pivot
  key(pivot,'location',1,(0.,.617,0.));key(pivot,'location',96,(0.,.617-.859*95/24.,0.));linear_keys(pivot)
 else:
  db.objects['Seamless • turn'].location.y=.617
 s.render.filepath='//../../Frames/Unit_%02d_'%(i+1)
 s.frame_set(1)
 shelve(s,path)
 if args.preview:
  s.cycles.device='CPU';s.cycles.denoising_use_gpu=False;s.cycles.samples=args.samples
  s.render.resolution_x=args.preview;s.render.resolution_y=round(.488*args.preview)
  s.render.image_settings.color_depth='8'
  for f in map(int,args.poses.split(',')):
   s.frame_set(f)
   b.context.view_layer.update()
   s.render.filepath=str(WORK/'looks'/('Unit%02d_%03d.png'%(i+1,f)))
   b.ops.render.render(write_still=True)
def main():
 p=argparse.ArgumentParser()
 p.add_argument('indexes')
 p.add_argument('--lod',type=int,default=1)
 p.add_argument('--final',action='store_true')
 p.add_argument('--preview',type=int,default=0)
 p.add_argument('--poses',default='13')
 p.add_argument('--samples',type=int,default=13)
 opts=p.parse_args(sys.argv[sys.argv.index('--')+1:])
 for i in map(int,opts.indexes.split(',')):company(i,opts)
if __name__=='__main__':main()

