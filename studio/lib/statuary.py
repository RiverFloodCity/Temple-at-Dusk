"""Founders cast in bronze. Original stylised portraits derived from the ensemble base topology."""
from lib.masonry import *
from cast import data
from cast.ensemble import CAST
catalogue=['Voll','Tisse','Suvi','Oren','Nalo','Una','Ysol','Salme']
def bust(h,idx):
 nm='B · Founder %02d'%idx
 if db.collections.get(nm):return db.collections[nm]
 co=collection(nm,False)
 p=CAST[catalogue[idx%len(catalogue)]]
 raw=data.raw(p.sex,min(.99,p.age+.224),p.mix,p.edits)
 v,scl,center=data.normalize(raw,1.0)
 j=data.joints(v)
 h0=j['neck01____head'][2]-.103;top=1.-h0;scale=.725/top
 cy=j['head____head'][1]
 b=alloy('immemorial • verdigris','#826047','#204442',.405,.73,.845,.321)
 hair=alloy('immemorial • highlights','#694839','#193535',.391,.784,.64,.241)
 skin=alloy('immemorial • warm brow','#997054','#215051',.344,.824,.76,.319)
 light=alloy('immemorial • polish','#b49168','#5b5441',.32,.719,.442,.321)
 origin=np.array([0.,cy,h0])
 if 'foundry' in sc().get('Variant','').split('+') and idx not in (0,):
  from lib.foundry import founder
  return founder(h,co,idx,p,v,raw,j,scl,center,origin,scale,b,hair,skin,light)
 fs=data.base()[1]
 keep=v[:,2]>=h0-.005
 idxs,back=np.unique(np.array(fs)[np.all(keep[np.asarray(fs)],axis=1)],return_inverse=True)
 vs=v[idxs].copy();vs[:,2]=np.maximum(vs[:,2],h0)
 fc=back.reshape(-1,4).tolist()
 merge=np.clip((vs[:,2]-h0)/.096,0,1)
 vs[:,0]*=.81+.19*merge
 vs[:,1]=vs[:,1]*merge+((vs[:,1]*.636)+cy)*(1-merge)
 o=mesh('Antique • forehead and neck',((vs-origin)*scale).tolist(),fc,skin,co,sm=True,subd=1)
 g=Batch('Commemorative cast / ' +p.name,co)
 for k,item in [('eyes','low-poly'),('hair',p.hair)]:
  if not item:continue
  if item=='low-poly':item='high-poly'
  pts,ff,_,_,_=data.proxy(raw,k,item)
  pts=(data.interp(pts)-center)*scl
  vs=(pts-origin)*scale
  if k=='hair':vs[:,2]=np.maximum(vs[:,2],0)
  mesh('Contour • '+k,vs.tolist(),ff,hair if k=='hair' else light,co,sm=True,subd=1)
 with g.xf(-V(origin)*scale,s=scale):
  # weight of a basalt-cut cloak below the clavicle
  def outline(t,s):
   angle=sin(t)
   xf=.119+.007*(idx%3)
   slope=abs(angle)*.021
   rise=.083-.027*max(0,cos(t))**4
   x=(lerp(xf,.043,s**2.61)+.0021*sin(18*t+s*5))*sin(t)
   y=lerp(cy,cy+.012,s)-(.081-.024*s+.003*sin(t*14+s*2))*cos(t)
   z=h0+s*(rise+.019)-s*slope-.005*s*sin(3*t+idx)
   return (x,y,z)
  rows=[[outline(t,s) for t in np.arange(88)*tau/88] for s in [0.,.003,.042,.136,.24,.53,.745,.86,.89,.92,.945,.98,1.]]
  g.rows(rows,[b,b,hair,b,b,b,b,hair,light,hair,b,b],cap=True,sm=True)
  for si in [-1,1]:
   for d in range(4):
    pts=[outline(si*(.115+d*.231+s*.5),s) for s in np.linspace(.02,.854,14)]
    g.rope(pts,.0022 if d%2 else .00296,hair if d else light,8)
  if idx in (0,2,5):
   cc=j['head____head']
   with g.xf(V(cc)):
    for si in [-1,1]:
     for i in range(3):
      pts=bez((si*.029,.015,.03),(si*.055,.006,.055),(si*.067,.05,.086),(si*(.047+.013*i),.091+.022*i,.114-.008*i),14)
      g.rope(pts,[.017*(1-t**2)+.001 for t in np.linspace(0,1,len(pts))],hair,16)
 g.lathe((0,0,0),[(.29,-.012,.204),(.316,0,.215),(.315,.026,.215),(.302,.034,.214),(.307,.044,.212),(.303,.066,.208)],[h.trim,h.bronze,h.brass,h.trim,b],64)
 g.finish()
 return co
def plinth(h,idx,wide=1.,historical=True):
 name='P · Heritage stand %02d'%idx
 if db.collections.get(name):return db.collections[name]
 co=collection(name,False)
 g=Batch('Portrait • carved pedestal',co,bv=.0052)
 cornice(g,(0,0,0),.71,.688,[(0.,.104,h.ink),(.065,.104,h.ink),(.084,.093,h.brass),(.099,.093,h.bone),(.113,.082,h.bone),(.176,.082,h.bone),(.245,.025,h.umber),(.252,.025,h.brass),(.264,.025,h.bone),(.285,0,h.bone),(1.174,0,h.bone),(1.216,.034,h.umber),(1.236,.034,h.brass),(1.251,.04,h.bone),(1.313,.08,h.bone),(1.353,.078,h.bone),(1.372,.039,h.trim),(1.383,.032,h.trim)],.039,3)
 for i in range(4):
  with g.xf(r=i*pi/2):
   nested(g,0,-(.346 if i%2==0 else .357),.738,.557,.786,[(0,.0,h.lime),(.023,.026,h.lime),(.045,.024,h.brass),(.051,.013,h.bone),(.069,.006,h.bone)],radius=.032)
   if i==0:
    plate(g,0,-.36,1.007,.435,.169,h.trim,h.brass,h.bronze,.015,.016)
    inscription(g,(0,-.378,1.005),.369,.058,.006,h.lightgold,idx*84,8)
    with g.xf((0,-.361,.691),(pi/2,0,0)):wing(g,(0,0,0),.118,.008,h.bronze,h.brass)
 g.finish()
 if historical:instance(bust(h,idx),'Foundry bronze '+str(idx),(0,0,1.395),co,r=rad((idx%3-1)*12))
 return co

