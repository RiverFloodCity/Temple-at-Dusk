import bpy as b,os,sys,math,time,json
from pathlib import Path
from collections import Counter
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path.cwd()/'bin'))
from mapcut import *
def curves(o):
 ad=o.animation_data
 if ad and ad.action:
  for l in ad.action.layers:
   for st in l.strips:
    bag=st.channelbag(ad.action_slot)
    if bag:yield from bag.fcurves
def fcs(o):
 return [dict(prop=c.data_path,i=c.array_index,interp=dict(Counter(p.interpolation for p in c.keyframe_points)),m=[m.type for m in c.modifiers],key=[[p.co.x,p.co.y,p.handle_left_type,p.handle_right_type]for p in c.keyframe_points])for c in curves(o)]
def anim(o):
 ad=o.animation_data
 return dict(name=o.name,fc=fcs(o),nla=len(ad.nla_tracks) if ad else 0,drivers=[d.data_path for d in ad.drivers] if ad else [])
def load(k):
 r=shots[k];path=Path(r['file']).resolve()
 b.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
 if k[0]=='J':
  sc,=[s for s in b.data.scenes if s.get("Take")==k]
  if b.context.window.scene!=sc:b.context.window.scene=sc
 else:sc=b.context.scene
 assert sc.camera.name==r['camera'],(k,sc.camera.name,r['camera'])
 return sc
def camera(s):
 c=s.camera
 t=c.evaluated_get(b.context.evaluated_depsgraph_get())
 p=t.matrix_world.translation;q=t.matrix_world.to_quaternion()
 z=t.data
 return [*p,*q,z.lens,z.dof.focus_distance,z.shift_x,z.shift_y]
def inspect(k):
 r=shots[k];s=load(k);c=s.camera
 start=s.get('Source begin',1);end=s.get('Source end',s.frame_end)
 info=dict(**r,range=[s.frame_start,s.frame_end],begin=start,end=end,rate=s.get('Clock rate',1),fps=s.render.fps/s.render.fps_base,remap=[s.render.frame_map_old,s.render.frame_map_new],sensor=c.data.sensor_width,gate=c.data.sensor_fit,obj=anim(c),data=anim(c.data),markers=[[m.name,m.frame,m.camera.name]for m in s.timeline_markers if m.camera],parent=c.parent.name if c.parent else None,constraints=[co.type for co in c.constraints],focus=c.data.dof.focus_object.name if c.data.dof.focus_object else None,dof=c.data.dof.use_dof)
 print(k,c.name,info['range'],start,end,info['rate'],info['parent'],info['constraints'],info['markers'],info['focus'],info['gate'],flush=True)
 if k in ['S21','J53','J54','S22','S23','S07','S10','S17']:
  aux={}
  for a in [*b.data.materials,*b.data.worlds,*b.data.lights]:
   for o in [a,a.node_tree]:
    if o and o.animation_data:aux[a.name+' / '+o.name]=anim(o)
  info['lamp']=aux
  info['co']=[co.name for co in b.data.collections if len(co.all_objects)>0 and not co.library]
  info['air']=[(o.name,o.users_collection[0].name if o.users_collection else '') for o in s.objects if o.animation_data and not o.parent and o.type in ('EMPTY','MESH')][:180]
 info['path']=[]
 for n in range(r['frames']):
  frame=start+(end-start)*n/(r['frames']-1)
  s.frame_set(math.floor(frame),subframe=frame%1)
  info['path'].append(camera(s))
 Path('study/'+k+'.json').write_text(json.dumps(info,ensure_ascii=False))
 print('READ',k,len(info['path']),flush=True)
if __name__=='__main__':
 for k in (sys.argv[sys.argv.index('--')+1:] or order):
  if not Path('study/'+k+'.json').exists():inspect(k)
 print('FINISHED',flush=True)
 os._exit(0)

