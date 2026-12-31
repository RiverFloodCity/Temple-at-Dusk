"""Flight dome for the younglings. The segmented crown rides on three pads,
over a flexible coif. Adjustment and face clearance are measured per wearer.
All hardware is positively attached to the helmet or ear pieces."""
from atelier.cutter import *
from math import exp
def ceramic(t=0):
 # Distressed upper coat revealing graphite underspray and fine contact scratches.
 name='School • '+['salt white','teal grey','graphite','oxblood'][t]
 if db.materials.get(name):return db.materials[name]
 col=['d9d5c6','7d8585','282837','8a2821'][t]
 m,g=startmat(name,col,.36)
 uv=g.node('Attribute',attribute_name='cut').outputs['Vector']
 scratch=g.noise(g.vec('MULTIPLY',uv,(22.,.96,1.39)),65.,4,.659,.123)
 nick=g.noise(uv,124.,4,.7,.146)
 speck=g.noise(uv,652.,3,.675)
 wear=g.add(g.mul(nick,.681),g.mul(scratch,.164),g.mul(speck,.233))
 chip=g.map(wear,.698,.745,.0,.686)
 warm=g.madd(g.noise(uv,21.,2,.693),.296,.848)
 grey=g.mix(col,'5e5350' if t!=2 else 'bda584',chip)
 tone=g.tint(grey,g.mul(warm,g.madd(nick,.178,.916)))
 bump=g.bump(speck,.000068,.27)
 bump=g.bump(scratch,.000028,.61,bump)
 bump=g.bump(chip,.000252,.663,bump)
 gloss=g.add(g.madd(speck,.128,.269),g.mul(chip,.327))
 g.result(g.bsdf(tone,gloss,g.madd(chip,.573,.166 if t in (0,3) else .423),bump,Coat_Weight=.184,Coat_Roughness=.26))
 return m
def schoolcap(a):
 white,accent,steel=[ceramic(j) for j in range(3)]
 leather=surface('School • chestnut headphone','36211b',.61,.036,'brown_leather',.168,.33,.000264,locked=True)
 liner=surface('School • blacked leather','1f1920',.63,.074,'brown_leather',.17,.296,.000351,locked=True)
 edge=surface('School • silver nose','b9b8a9',.369,.821,repeat=.074,bump=.000053,locked=True)
 H=a.H
 eye=a.j0('eye.L');c=a.j0('head')
 roof=a.v[(a.v[:,2]>eye.z+.018)&(abs(a.v[:,0])<.114)]
 x=abs(roof[:,0]).max()
 ylo,yhi=roof[:,1].min(),roof[:,1].max()
 pos=V((0,(ylo+yhi)*.5,eye.z))
 gap=roof[:,2].max()-eye.z
 w=max(.127,min(.156,x*1.664))
 k=a.edition==20
 bun=a.name in ('Kei','Nima')
 deep=gap+.028+(.014 if bun else 0.)
 r=max(.142,.596*(yhi-ylo)+.0375)
 print('DOME',a.name,'radius',round(w,4),'sag',round(r,4),'clearance',round(deep,4),'eye to centre',np.round(pos-eye,3),flush=True)
 white0=white if a.name not in ('Rani','Pell','Tero') else ceramic(0)
 def point(t,v,h=0):
  # spheric upper dome blending into the turned lip at the brow
  front=cos(t)
  u=v*pi*.497
  ri=cos(u)
  sweep=.0216*front-.0029+.0038*cos(t*2.)+.00732*step(front,.2,.89)
  if 'apricot' in sc().get('Variant','').split('+'):
   sweep+=.001+.0094*step(front,-.54,.904)+.0037*step(front,-.368,.222)
  sweep*=ri**1.391
  return V(((w+h)*sin(t)*ri,-(r+h)*front*ri,(deep+h)*sin(u)+sweep))
 g=a.group('Training • bonewhite shell')
 with g.xf(pos):
  n=144 if a.lod<2 else 81
  def ring(v,h):return [point(t,v,h) for t in np.linspace(0,tau,n,endpoint=False)]
  # enclosing liner, underside padding, return lip, two machined wells and main surface
  profile=[(1.,-.013),(.917,-.013),(.82,-.013),(.736,-.013),(.6,-.013),(.485,-.013),(.376,-.013),(.258,-.013),(.14,-.013),(.081,-.013),(.06,-.014),(.031,-.014),(.018,-.0135),(.003,-.011),(-.001,-.006),(-.002,-.004),(-.001,-.002),(.003,0.),(.007,.001),(.012,.0015),(.019,.0013),(.023,.001),(.028,.0008),(.034,.00086),(.043,.0008),(.055,.0004),(.063,.0),(.067,-.00086),(.074,-.00072),(.077,.0009),(.085,.0013),(.095,.0016),(.104,.0018),(.113,.0016)]
  profile+=list(zip(np.linspace(.123,1.,48),np.linspace(.00162,.00046,48)))
  ms=[liner]*9+[leather]*5+[steel,edge,steel,steel,edge,accent,steel,accent]+[white0]*4+[accent,steel,steel,edge]+[white0]*(len(profile)-30)
  g.rows([ring(v,h) for v,h in profile],ms,cap=True,sm=True)
  for v,h,rad0,m in [(.073,.00049,.00104,steel),(.079,.00117,.00051,edge),(.008,.00081,.00051,accent),(.014,.00118,.000221,steel)]:g.rope(ring(v,h),rad0,m,8,loop=True)
  for s in (-1,1):
   # floating yoke between liner and the cast ear plates
   g.oval((s*(x+.008),-.006,.025),(.0125,.043,.027),liner,28,14)
   g.oval((s*(.55*x+.45*w),.0,.034),((w-x)*.448,.033,.02),leather,28,11)
   g.oval((s*(x+.005),-.004,-.007),(.012,.027,.031),leather,28,16)
   with g.xf((s*(x+.015),-.006,-.011),(0,pi*s*.5,0.)):
    g.cyl((0.,0.,0.),.022,.005,steel,38)
    g.hoop((0.,0.,.0026),.019,.0017,edge,42,8)
    g.cyl((0.,0.,.0034),.016,.0034,accent,38)
    g.cyl((0.,0.,.0054),.0076,.002,white0,36)
   for phi in (.398,.49,.86,1.396,2.328,2.51,2.869):
    t=phi*s
    with g.xf(point(t,.122,.00188),t):
     g.oval((0.,0.,0.),(.00213,.000793,.00213),steel,12,6)
     g.oval((0.,-.00058,.0),(.00124,.00074,.00123),edge,10,7)
     g.rod((-.00081,-.00121,.0),(.00081,-.00121,.0),.000206,liner,6)
   for phi in (1.173,1.306,2.775):
    for j in range(3):
     t=phi*s+j*.0214
     g.rope([point(t,v,.00181) for v in np.linspace(.163,.231,7)],.000986,steel,8)
     g.rope([point(t-.004,v,.00204) for v in np.linspace(.163,.231,7)],.000451,edge,6)
  # Upper grey insert, including the thick seat of the fine brass aerial.
  def plate(t,across,h,breadth,base=.299,top=.848):
   rows=[]
   for u in np.linspace(base,top,32):
    row=[]
    for k in np.linspace(-1.,1.,19):
     v=u+.029*(k*k)*(1-step(u,base+.012,base+.21))-.034*(k*k)*step(u,top-.16,top)
     theta=t+k*(across+.036*sin(pi*u/.901))*(1.+.544*step(u,.384,.717))
     row.append(point(theta,v,h+breadth*(1.-k**8)))
    rows.append(row)
   return rows
  for t,access in [(0,accent),(pi,steel)]:
   rows=plate(t,.237,.00191,.00197,.276,.796)
   g.rows(rows,access,wrap=False,sm=True)
   outline=rows[0]+[r[-1] for r in rows[1:-1]]+rows[-1][::-1]+[r[0] for r in rows[-2:0:-1]]
   g.rope(outline,.00135,steel,9,loop=True)
   g.rope([point(t,d,.00433) for d in np.linspace(.687,.742,9)],.00049,edge,6)
   if t:
    for i in range(7):
     g.rope([point(t+f,.378+i*.027,.00396) for f in np.linspace(-.131,.131,10)],.00131,liner,7)
  for s in (-1,1):
   q=pi*.5*s
   rows=plate(q,.326,.00177,.00042,.19,.439)
   g.rows(rows,white0,wrap=False,sm=True)
   outline=rows[0]+[r[-1] for r in rows[1:-1]]+rows[-1][::-1]+[r[0] for r in rows[-2:0:-1]]
   g.rope(outline,.000813,accent,6,loop=True)
   for t in np.linspace(.0,.589,52):
    p=point(q+.402*s,.224+t,.00151)
    if a.lod<2 and int(t*104)%7 in (0,1):
     g.oval(p,.000847,edge,9,5)
 applied(a,g,'Head')

