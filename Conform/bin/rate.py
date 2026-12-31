"""Camera motion in metres/second, world quaternion angle in degrees/second.
Compare the first/last eight frame intervals with the whole take. Sensor
noise from float transforms can be larger than the change of one ultralong lens.
This program reads the saved camera after Blender evaluates the scene."""
from measure import *
onsite='--onsite' in sys.argv
direct=[];curves=[];timeline=[];edge=[]
total=0
for k,r in shots.items():
 plan=json.load(open('cut/'+k+'.json'))
 prev=readpath(k);before=np.array(prev['path'])
 first,last=plan['interval']
 n=r['frames']
 if onsite:
  src={int(m[0]):m for m in [json.loads(l)for l in Path('log/'+k+'_onsite.jsonl').read_text().splitlines()]}
  full=np.array([src[i]for i in range(n)])
  assert np.all(full[:,1]==np.arange(first,last+1))
  x=full[:,2:]
 else:x=np.array(json.load(open('log/'+k+'_camera.json')))[8:-8]
 assert n==len(x)
 old=split(before);new=split(x)
 a,b,c=map(rateprofile,old);d,e,f=map(rateprofile,new)
 iv=sorted(set(i for u in ['obj','data'] for seq in prev[u]['fc'] for i in seq['interp']))
 print(r['num'],k,*['%.3f'%v for v in [a[1],a[2],d[1],d[2],d[3],d[4],e[1],e[2],e[3],e[4]]])
 assert min(d[3],e[3])>.25 and max(d[4],e[4])<1.7
 if max(new[2])>.0001:assert f[3]>.91
 curves.append([r['num'],k,','.join(iv),prev['rate'],*[round(float(t),5) for t in (a[1],a[2],b[1],b[2],*d,*e,*f)],plan['mode']])
 for i in range(1,n):direct.append([r['num'],k,tc(total+i),first+i,*[round(float(v[i-1])*24,6)for v in [*old,*new]]])
 z=r['off']
 timeline.append([r['num'],k,r['label'],tc(total),tc(total+n),n,n/24,'塔影将暮' if k[0]=='S' else 'An Architectural Journey',tc(z),tc(z+n),tc(picks[k]*24) if k in picks else '',r['camera'],r['num']+'  /  '+k+'  /  Camera','shots/'+r['num']+'_'+k+'.blend',first,last,round(float(x[0,7]),3),round(float(x[-1,7]),3),plan['mode']])
 edge.append([a[1],a[2],d[1],d[2],b[1],b[2],e[1],e[2]])
 total+=n
def write(p,heads,items):
 with open('cut/'+p+'.csv','w',encoding='utf-8-sig')as out:
  w=csv.writer(out);w.writerow(heads.split());w.writerows(items)
write('Shots','镜号 来源号 空间 成片入点 成片出点不含 帧数 秒 来源 原片入点 原片出点不含 选片定位点 原摄影机 第三版摄影机 分场文件 现场首帧 现场末帧 初焦距mm 末焦距mm 运镜处理',timeline)
write('Motion','镜号 来源号 源关键帧类型 原场景时钟比例 原位移首比 原位移尾比 原旋转首比 原旋转尾比 速度m每秒 位移首比 位移尾比 位移最小比 位移最大比 角速度度每秒 旋转首比 旋转尾比 旋转最小比 旋转最大比 变焦对数百分比每秒 变焦首比 变焦尾比 变焦最小比 变焦最大比 处理',curves)
write('Samples','镜号 来源号 时间码 现场帧 原米每秒 原度每秒 原镜头对数变焦率 米每秒 度每秒 镜头对数变焦率',direct)
print('FRAMES',total,total/24,tc(total),'Median',np.round(np.median(edge,axis=0),4))
print('Min',np.round(np.min(edge,axis=0),4),'Max',np.round(np.max(edge,axis=0),4))
assert total==3756

