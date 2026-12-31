"""Reception insert. Mechanical passes in the tray and a proximity reader.
The moving pointer is attached to a sample of the actual fingertip trajectory."""
from lib.masonry import *
from cast.exchange import glance
from cast.rig import X,Y,Z
from cast.motion import quiet, pulse, cue

def plate():
 return trans((-6.897,-1.751,0))@rot(-pi*.21)@trans((-.249,-.217,1.219))@basis((0,0,.0715),(rad(17),0,0))
def reader(h,co,g,i):
 active=i<0
 enamel=mat('Reader • deep garnet','#571a1a',.298,.38,Coat_Weight=.4)
 bronze=mat('Reader • bright edge','#c5a66c',.251,.816)
 fine=emit('Vestibule • waiting','#7195a3',.381)
 cold=emit('Vestibule • identification','#8fe7fb',1.71)
 amber=emit('Vestibule • instructions','#ffb953',1.484)
 white=emit('Vestibule • pointer','#ffe8cc',2.43)
 slate=mat('Reader • screen edges','#142630',.198,.45,Coat_Weight=.44)
 penumbra=mat('Reader • worn saddle leather','#49231c',.47,.11)
 with g.xf((-.249,-.217,1.219)):
  # The tilted screen bears on a pair of brackets recessed into the stone.
  for s in (-1,1):
   g.rounded((s*.274,.076,.012),(.156,.297,.108),.058,h.umber)
   g.rounded((s*.274,.076,.045),(.126,.267,.103),.047,h.bronze)
  with g.xf(r=(rad(17),0,0)):
   g.rounded((0,0,0),(.773,.51,.107),.064,h.trim)
   g.rounded((0,0,.041),(.781,.517,.019),.066,bronze)
   g.rounded((0,0,.053),(.761,.499,.024),.057,slate)
   g.rounded((0,0,.061),(.724,.445,.021),.048,h.screen)
   g.rounded((0,-.236,.057),(.242,.036,.022),.011,h.umber)
   for s in [-1,1]:
    for x in [-3,-2,-1,0,1,2,3]:g.block((.212*s+.019*x,-.233,.069),(.011,.008,.009),bronze if x%2 else h.ebony)
    g.block((s*.365,.043,.068),(.005,.128,.009),bronze)
   with g.xf((-.177,.014,.074)):
    g.band((0,0,0),.14,.141,.001,bronze,73)
    g.band((0,0,0),.112,.119,.001,cold if active else fine,68)
    g.band((0,0,0),.041,.048,.001,amber,51)
    g.cyl((0,0,0),.013,.001,white if active else fine,20)
    for k in range(12):
     g.band((0,0,.002),.078,.086,.002,cold if k<4 and active else fine,7,True,k*tau/12+.017,tau/12-.039)
    for k in range(40):
     with g.xf(r=k*tau/40):g.block((0.,.129,.002),(.005,.014 if k%5==0 else .005,.002),fine)
   for k in range(6):
    y=-.144+.052*k
    g.block((.158,y,.074),(.318,.003,.002),fine)
    g.rounded((.035,y+.013,.074),(.032,.012,.002),.004,cold if k%3 else amber)
    for n in range(6-k%3):
     g.block((.076+.028*n,y+.013,.074),(.022,.005 if (k+n)%2 else .009,.002),cold if (k+n)%3 and active else fine)
    g.block((.283,y+.013,.074),(.031,.01,.002),amber if k in (1,3) else fine)
    if active:
     confirm=emit('Clearance • '+str(k),'#80eee7',.127)
     node=next(n for n in confirm.node_tree.nodes if n.type=='EMISSION')
     for f,v in [(0,.17),(3+k,3.32),(6+k,1.66),(13+k,1.311)]:
      key(node.inputs[1],'default_value',f,v)
     g.block((.314,y+.011,.074),(.008,.015,.001),confirm)
 # A pile of four cases with spine bands, engraved lid and a recessed hasp.
 for l in range(4):
  with g.xf((.432+(.018,-.027,-.019,.002)[l],-.046,1.195+l*.037),(.061,.023,-.074,.068)[l]):
   g.rounded((0,0,0),(.397,.33,.032),.024,[h.ebony,h.bronze,enamel,penumbra][l])
   g.rounded((0,0,-.008),(.398,.331,.004),.024,bronze)
   g.rounded((0,0,.016),(.382,.321,.004),.027,h.trim)
   g.rounded((0,0,.018),(.368,.309,.004),.021,h.ebony if l!=3 else enamel)
   g.rounded((.072,-.167,.003),(.116,.007,.024),.009,bronze,'XZ')
   for n in range(3+l):
    g.block((.093-.012*n,-.172,.004),(.005,.003,.011),slate)
   for w in [-.136,.142]:
    g.rounded((w,0,.013),(.032,.335,.014),.007,penumbra)
    g.block((w,-.167,.003),(.032,.006,.021),h.bronze)
   if l==3:
    for r,w in ((.056,.002),(.047,.004),(.025,.003)):
     g.band((0,0,.021),r-w,r,.002,bronze,37)
    for k in range(13):
     with g.xf(r=tau*k/13):g.block((0,.034,.021),(.003,.011,.002),bronze)
 # The confirmation lamp has a wide stone foot and a milled cap.
 with g.xf((.836,.17,1.175)):
  g.lathe((0,0,0),[(.121,0),(.123,.019),(.097,.029),(.095,.043),(.078,.054),(.066,.201),(.09,.216),(.093,.232),(.098,.253)],h.bronze,41)
  for j in range(6):g.hoop((0,0,.047+j*.012),.079-j*.001,.004,bronze,48)
  g.cyl((0,0,.244),.093,.045,cold if active else fine,43)
  g.cyl((0,0,.273),.106,.016,h.trim,41)
  g.hoop((0,0,.277),.091,.007,bronze)
  g.band((0,0,.286),.045,.063,.006,cold if active else fine,39)
  for k in range(12):
   with g.xf(r=k*tau/12):g.rod((0,.097,.215),(0,.097,.272),.003,bronze,7)

def clearance(a,h,co):
 plane=plate()
 positions={}
 def swipe(q,t,f):
  w=step(f,-2,13)
  off=step(f,12,29)
  home=step(f,36,59)
  q['head']=(28.964-19.81*step(f,5,21)+18.66*home,1.63+1.07*w,17.71-35.12*step(f,6,21)+34.*home)
  q['chest']=(2.314+2.714*(1.-off),1.36,4.055-7.705*off+6.66*home)
  raised='hover' in sc().get('Variant','').split('+')
  A=(.224+.014*w-.04*off,-.452-.116*w+.119*off,1.327+.03*w+.083*off-.069*home)
  if raised:A=(.178+.103*w-.09*off,-.452-.068*w+.073*off,1.3726+.022*w+.051*off-.053*home)
  q['arms']['L']=dict(at=A,pole=(.78,.649,-1.),fingers=(.33-.081*w,-.921,-.447-.198*off),thumb=(-.612,.573,.614),curl=(.203,.112,.163,.193,.24))
  q['arms']['R']=dict(at=(-.34+.025*w,-.124-.028*off,1.018+.023*off),pole=(-.48,.649,-1.),fingers=(-.01,-.58,-1),thumb=(.4,-1,.12),curl=.261)
  if 'register' in sc().get('Variant','').split('+'):
   # Her fingers just clear the leather credential case at her waist.
   q['arms']['R'].update(at=(-.306-.018*w,-.15-.051*off,1.084+.026*off),pole=(-.661,.633,-.533),fingers=(.258,-.496,-.987),thumb=(.574,-.874,.188),curl=(.375,.172,.234,.301,.413))
  if 'courtesy' in sc().get('Variant','').split('+'):
   # Wait until the scanner registers before lifting away from the glass.
   # Let the fingers follow the wrist when she looks up at the visitor.
   k=step(f,15,31)*step(f,69,43)
   arm=q['arms']['L']
   arm['fingers']=V(arm['fingers']).lerp(V((.201,-1.,-.041)),.791*k)
   arm['thumb']=V(arm['thumb']).lerp(V((-.787,.387,.616)),k)
  mark=plane@V((.23-.12*w,-.143+.074*w,.003))
  visitor=V((-5.29+.051*f,.061,1.593))
  observe=step(f,5,10)*step(f,43,36)
  glance(a,q,mark.lerp(visitor,observe),1.,.79)
  D=a.solve(**{k:q[k] for k in ('pelvis','hip','chest','head','arms')})
  tip=(trans(a.p)@rot(rad(a.yaw))@D['finger2-3.L'])@a.j1('finger2-3.L')
  positions[f]=plane.inverted()@tip
 quiet(a,blinks=[33,99],acting=swipe,every=1)
 g=Batch('Proximity return • seal',co)
 m=emit('Returned credential','#9eeeff',1.)
 n=next(n for n in m.node_tree.nodes if n.type=='EMISSION')
 g.band((0,0,.005),.025,.032,.002,m,47)
 g.band((0,0,.005),.049,.051,.002,m,47)
 for side in (-1,1):g.block((.042*side,0,.005),(.022,.004,.002),m)
 o=g.finish()
 o.rotation_mode='QUATERNION';o.rotation_quaternion=plane.to_quaternion()
 p=panel(co,'Reflection from the reader',plane@V((.156,-.076,.016)),plane@V((.172,-.066,.131)),.185,.21,.5,'#79eaff',93)
 for f in range(1,sc().frame_end+1):
  x,y,z=positions[min(14,f)]
  key(o,'location',f,plane@V((x,y,0.)))
  if f==1 or f<=21:
   power=step(f,0,4)*step(f,18,10)
   key(n.inputs[1],'default_value',f,2.774*power+.074)
   key(p.data,'energy',f,.052+.274*power)
 print('READER',[(f,tuple(round(1e3*v,2) for v in positions[f])) for f in (1,5,9,13,16)],flush=True)

