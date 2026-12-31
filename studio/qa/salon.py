"""Matched turning marks for the shoulder and footfall studies, in metres."""
from lib.craft import *
from lib.finish import mat,emit,surface

def atelier(rig,sign):
 scene=sc()
 scene.frame_set(1)
 T=rig.matrix_world.copy()
 r=T.to_quaternion()
 centre=T.translation
 def co(x,y,z):
  return centre+r@V((sign*x,y,z))
 room=collection('Study  /  The copper line')
 stone=surface('Slate • dressed','#61697a',.382,.236,repeat=.671,bump=.000084,grain=.321,variation=.084)
 field=surface('Slate • fine','#414756',.428,.154,repeat=.643,bump=.00008,grain=.163,variation=.083)
 metal=mat('Inlaid bronze','#d99445',.316,.538,glow='#e89d51',power=.127)
 shallow=mat('Edge of slate','#272536',.518,.373)
 wall=mat('Cove • indigo','#313950',.61,.046,glow='#293447',power=.312)
 # Radius two metres around the cove. No break in the horizon or contact shadow.
 profile=[(4.6,-.002),(-.71,-.002),(-1.331,-.002)]
 for i in range(1,49):
  t=i*pi/96
  profile.append((-1.331-1.93*sin(t),1.928-1.93*cos(t)))
 profile.extend([(-3.261,3.7),(-3.261,8)])
 turning=rig.name.startswith(('Issa  ','Sora  ','Kei  ','Rani  '))
 if turning:
  # Her camera swings through the end of the straight paper. Enclose
  # the whole landing in the same seamless cyclorama, kept in world
  # space. The stage marks remain stationary when she turns away.
  N=192
  arc=[(.15,-.002),(3.66,-.002),(6.31,-.002)]
  for i in range(1,49):
   t=i*pi/96
   arc.append((6.31+2.72*sin(t),2.718-2.72*cos(t)))
  arc.extend([(9.03,5.4),(9.03,10.4)])
  v=[co(rad*cos(a*tau/N),rad*sin(a*tau/N)-2.47,z) for rad,z in arc for a in range(N)]
  f=[(k+i,k+N+i,k+N+(i+1)%N,k+(i+1)%N)[::sign] for k in range(0,len(v)-N,N) for i in range(N)]
  f.append(tuple(range(N))[::sign])
 else:
  v=[co(x,y,z) for x,z in profile for y in (-30.,30.)]
  f=[(k,k+1,k+3,k+2)[::sign] for k in range(0,len(v)-2,2)]
 mesh('Backcloth • curve',v,f,wall,room,sm=True)
 d=Batch('Half metre • runway',room)
 for j in (range(-17,7) if turning else range(-29,28)):
  d.block((0.,j*.5+.25,-.00725),(1.978,.4989,.0138),stone if not j%2 else field)
 centreline,extent=(-2.5,12.) if turning else (0.,26.)
 for x in (-1.,1.):
  d.block((x*.754,centreline,-.00045),(.006,extent,.00043),metal)
  d.block((x*.774,centreline,-.00045),(.0031,extent,.00043),metal)
  d.block((x*.824,centreline,-.00045),(.010,extent,.00043),shallow)
  for j in (range(-84,35) if turning else range(-130,131)):
   l=.053 if not j%5 else .113
   d.block((x*(.739-l/2),j*.1,-.00033),(l,.004 if j%5 else .009,.00042),metal if not j%5 else shallow)
 d.finish(p=centre,r=r)

def lighting(lamps,sky):
 sky.inputs[0].default_value=(.124,.148,.23,1.)
 sky.inputs[1].default_value=.278
 setup=[
 ((.844,-1.457,1.64),'#ffe2bf',153.,1.115),
 ((1.72,.113,.115),'#92b7ff',66.,2.37),
 ((-.74,1.324,1.03),'#ffcc89',178.,.732)]
 for k,(xyz,c,light,rad) in enumerate(setup):
  obj,_=lamps[k]
  obj.data.energy=light
  obj.data.color=hexa(c);obj.data.size=rad
  lamps[k]=(obj,xyz)
 # A fourth source lights the paper cove rather than the actor.
 ob=b.data.lights.new('Shelf • blue wash','POINT')
 ob.energy=63.;ob.color=hexa('#9fc6ff');ob.shadow_soft_size=1.16
 wash=b.data.objects.new(ob.name,ob)
 sc().collection.objects.link(wash)
 lamps.append((wash,(-1.686,.455,.317)))

