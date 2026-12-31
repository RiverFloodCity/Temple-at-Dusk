import sys,os,shutil,subprocess,time,argparse,math,fcntl,json,re,hashlib,runpy
from pathlib import Path
import bpy as b
sys.dont_write_bytecode=True
base=Path.cwd()
assert base.name=='Journey'
sys.path[:0]=[str(base/'bin'),str(base.parent/'studio')]
from lens import apply,timing
from film import device,free_card
def guard():
    if shutil.disk_usage(base).free<62<<30:raise RuntimeError('free space')
    mem=int(re.search(r'MemAvailable:\s+(\d+)',Path('/proc/meminfo').read_text())[1])
    if (base/'lab/hold').exists() or mem<14*1024*1024 or not args.cpu and not free_card():
        print('HOLD',flush=True);sys.stdout.flush();os._exit(75)
def empty(s,key):
    hides=('Present before the lift arrives','Cast   /','Back from the front','In transit','a line of inquiry','Circle of students','Out into the air','The session','Cast, seams and seats','The last guests','Evening watch','The last passenger','Eye light','The other guests','Cypress','Off the path','Keepers of the roof','Cleaning the clerestory')
    for c in b.data.collections:
        if any(h in c.name for h in hides):c.hide_render=True;c.hide_viewport=True
    if key in ['S16','S17','S18']:
        from atelier.chamberlens import vacate
        vacate(s)
    b.context.view_layer.update()
def show(key):
    scene=b.context.scene
    return scene
def configure(s):
    r=s.render;r.engine='CYCLES'
    r.resolution_x=args.width;r.resolution_y=args.width//2;r.resolution_percentage=100
    r.image_settings.file_format='OPEN_EXR';r.image_settings.color_mode='RGB'
    r.image_settings.color_depth='16';r.image_settings.exr_codec='ZIP'
    r.use_motion_blur=False;r.use_persistent_data=True;r.use_border=False
    c=s.cycles;c.device='CPU' if args.cpu else 'GPU'
    c.seed=23;c.use_animated_seed=False;c.samples=args.samples
    c.use_adaptive_sampling=False;c.use_denoising=True
    c.max_bounces=min(c.max_bounces,5);c.diffuse_bounces=min(c.diffuse_bounces,2)
    c.denoiser='OPENIMAGEDENOISE';c.denoising_use_gpu=not args.cpu
    r.use_compositing=False
def runset(k,live,group):
    def plan(a):
        length=int(round(a.get('sec',0)*args.fps)) or 1
        frames=range(length) if not args.pose else [0,length//2,length-1] if length>1 else [0]
        for n in frames:
            if args.step and n%args.step and n!=length-1:continue
            dest=folder/(a['id']+'_%04d.exr'%n)
            if dest.is_file() and dest.stat().st_size>2020:continue
            yield a,n,length,dest
    imgs=[t for row in group for t in plan(row)]
    if not imgs:return
    guard()
    path=base.parent/'delivery'/'Blender'/(k+'.blend')
    print('SET',k,live,len(imgs),flush=True)
    t0=time.time()
    b.ops.wm.open_mainfile(filepath=str(path),load_ui=False,use_scripts=False)
    s=b.context.scene
    if not live:empty(s,k)
    if args.design:
        import mill
        mill.fit(k,s,live,args.design)
    configure(s)
    camera=b.data.objects.new('Journey • survey',b.data.cameras.new('Journey • 36mm'))
    s.collection.objects.link(camera);s.camera=camera
    print('LOADED',k,round(time.time()-t0,2),flush=True)
    last=-1;clk=0
    for row,n,N,dest in imgs:
        if time.monotonic()-clk>1.45:
            guard();clk=time.monotonic()
        t=time.monotonic()
        row['fps']=args.fps
        f=timing(row,n,N,s.frame_end)
        if f!=last:
            s.frame_set(math.floor(f),subframe=f%1);last=f
        if k=="S02" and args.design:
            b.data.objects["Broken cloud • rake"].data.energy=row.get("sun",1.24)
            b.data.objects["Sky • soft return"].data.energy=row.get("blue",.39)
        apply(camera,row,n/(N-1) if N>1 else .5)
        s.camera=camera
        tmp=dest.with_name('.w'+dest.name)
        s.render.filepath=str(tmp)
        b.ops.render.render(write_still=True)
        tmp.replace(dest)
        print('FRAME',dest.name,round(time.monotonic()-t,3),round(f,3),flush=True)
    print('OK',k,round(time.time()-t0,3),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('list');p.add_argument('out');p.add_argument('--only',default='');p.add_argument('--cpu',action='store_true')
    p.add_argument('--width',type=int,default=576);p.add_argument('--samples',type=int,default=8)
    p.add_argument('--fps',type=int,default=12);p.add_argument('--pose',action='store_true')
    p.add_argument('--step',type=int,default=0);p.add_argument('--empty',action='store_true')
    p.add_argument('--design',type=int,default=0)
    args=p.parse_args(sys.argv[sys.argv.index('--')+1:])
    assert 0<args.width<=1024 and 0<args.samples<=32 and args.fps<=24
    assert re.fullmatch('[a-zA-Z0-9_]+',args.list) and re.fullmatch('[a-zA-Z0-9_]+',args.out)
    folder=base/'exposures'/args.out;folder.mkdir(exist_ok=True)
    lock=(base/'lab'/'take.lock').open('a')
    if not args.cpu:fcntl.flock(lock,fcntl.LOCK_EX)
    guard();device(args)
    rows=runpy.run_path('plans/'+args.list+'.py')['rows']
    assert len(rows)==len(set(x['id'] for x in rows))
    groups={}
    for row in rows:
        if args.only and row['scene'] not in args.only.split(',') and row['id'] not in args.only.split(','):continue
        groups.setdefault((row['scene'],bool(row.get('live')) and not args.empty),[]).append(row)
    assert groups
    for g,items in groups.items():runset(*g,items)
    print('COMPLETE',args.out,flush=True)
