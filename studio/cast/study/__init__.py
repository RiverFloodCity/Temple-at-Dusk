from .library import install
from .hinge import *
def transfer(s,name,choice):
 ob,rec=install(s,name)
 rig=s.objects[name+'  •  performance']
 pole=rig.data.bones['Gaze.L'].head_local.copy();pole.x=0;pole.y+=rec['advance']
 if name=='Issa':
  soft(s,ob,rig,pole,choice)
  if 'sway' in choice:
   from .collar import line
   line(s,rig)
   from .balance import apply
   apply(ob[3],rig,pole,s.name[:3],choice)
  if 'blink' in choice:
   from .lid import sweep
   sweep(s,ob,rig,pole)
  if 'glass' in choice or 'clear' in choice:
   from .lens import blue
   blue(s,ob,choice)
 if name=='Oren':
  from .men import salute
  salute(s,ob,rig,pole,choice)
 if name=='Eran':
  from .men import sky
  sky(s,ob,rig,pole,choice)
 if name=='Vela':
  from .senator import fit
  fit(s,ob[0],rig,pole)
 rec['fit']=choice
 return ob,rec


def participants(k):
 if k in (3,4,5,6):return 'Eran Issa Oren'.split()
 if k in (15,16,17,18):return ['Oren']
 if k in (19,20,21):return ['Eran','Vela']
 if k==26:return ['Vela']
 raise ValueError('No library replacement scheduled for '+str(k))
def join(s,k=None,actors=None):
 frame=s.frame_current
 s.frame_set(1)
 result=[]
 for name in actors if actors else participants(k):
  ob,info=transfer(s,name,'swayblinkclear')
  if 'altofit' in s.get('Variant','').split('+') and name!='Vela':
   from .fit import adapt
   item='S%02d'%k if k is not None else '%02d'%s['Wardrobe number']
   adapt(s,name,item)
   info['attachment']=list(s.objects[name+'  •  performance']['Fit at jaw'])
  result.append(info)
  print('FITTED',name,info['native'],info['source'],info['parts'],flush=True)
 s.frame_set(frame)
 return result

