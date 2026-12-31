"""At the guest entrance. A quiet signal to wait.
The senator clears the frame; concern travels from one droid to the other.
Local positions and blue-hour architecture are shared with XIX."""
from sets.terrace import *
from atelier.protocol import Herald
from atelier.pilot import Navigator
from cast.exchange import glance
from cast.aside import outside
from cast.weightshift import divide
from cast.jeweller import settle
from types import SimpleNamespace

MARK=V((-12.013,.639,0.))
WAITER=V((-13.347,.906,0.))
ARRIVAL=V((-13.526,-.618,0.))
def flag(k):return k in sc().get('Variant','').split('+')
def flag_light(co):
 # Three matte flags outside the photographed field. They take a pool
 # of reflected sky off the gold, leaving the palace and the pilasters.
 shade=mat('Grip • black wool','#181624',.994)
 for i,(p,w,d,h,r) in enumerate([((-12.937,-2.274,1.67),2.056,.041,2.93,-.36),
                             ((-9.895,.713,1.155),2.47,.04,2.326,1.02),
                             ((-14.736,-1.169,1.216),1.467,.034,2.44,-1.27)]):
  g=Batch('Grip • negative fill %d'%i,co)
  g.block(p,(w,d,h),shade,r)
  o=g.finish()
  for k in ('camera','shadow','diffuse','volume_scatter','transmission'):setattr(o,'visible_'+k,False)
  o.display_type='WIRE'
def invitation(o):
 # Pan into the upright pair as the dark cloak moves away, and dip
 # towards the little astromech after the visitor clears the frame.
 travel(o,[(0.,(-12.168,-4.52,1.371),(-12.91,.096,1.193),(-13.668,-.86,1.534),51.4),
    (.185,(-12.14,-4.452,1.38),(-12.928,.077,1.203),(-13.68,-.837,1.55),50.8),
    (.37,(-12.012,-4.292,1.39),(-12.863,.057,1.253),(-13.413,-.792,1.552),49.56),
    (.462,(-11.889,-4.207,1.386),(-12.62,.056,1.264),(-12.895,-.765,1.551),49.03),
    (.55,(-11.821,-4.078,1.324),(-12.448,.065,1.246),(-12.374,-.548,1.54),47.48),
    (.656,(-11.841,-3.917,1.213),(-12.358,.364,1.201),(-12.069,.389,1.526),48.711),
    (.849,(-12.076,-3.669,1.119),(-12.496,.373,1.113),(-12.238,.391,1.495),54.77),
    (1.,(-12.314,-3.531,1.114),(-12.514,.273,1.116),(-12.498,.297,1.312),55.41)])
 for f,w in [(1,5.61),(34,5.65),(51,4.813),(74,4.713),(111,7.121)]:key(o.data.dof,'aperture_fstop',f,w)


def other_side(o):
 travel(o,[(0.,(-11.482,-4.286,1.527),(-12.941,.061,1.402),(-13.65,-.818,1.563),47.3),
    (.21,(-11.414,-4.214,1.493),(-12.996,.027,1.367),(-13.681,-.78,1.572),45.419),
    (.388,(-11.534,-4.121,1.443),(-12.912,.032,1.327),(-13.455,-.769,1.551),45.332),
    (.5,(-11.727,-4.013,1.32),(-12.68,.098,1.275),(-12.674,-.711,1.536),45.6),
    (.66,(-12.088,-3.914,1.182),(-12.331,.354,1.149),(-12.,.504,1.428),48.311),
    (.827,(-12.293,-3.738,1.149),(-12.422,.477,1.153),(-12.251,.494,1.41),53.7),
    (1.,(-12.484,-3.653,1.11),(-12.481,.392,1.127),(-12.455,.321,1.3),56.381)])
 for f,w in [(1,5.081),(42,5.62),(71,5.11),(104,6.408)]:key(o.data.dof,'aperture_fstop',f,w)


def senator(co):
 a=Actor('Vela',co,ARRIVAL,96.28,suit='envoy',edition=35)
 def respond(q,t,f):
  r=step(f,20.,40.)
  wish=step(f,-11.,14.)*step(f,39.,18.)
  bow=pulse(f,22.,8.3)
  q['head']=(1.17-3.18*(1.-r)+4.36*bow,2.67*wish,23.3*(1.-r)+1.04*sin(f*.116))
  if flag('ask'):
   q['head']=(1.14+2.1*pulse(f,33.,7.6),1.84*wish,12.36*(1.-r)+1.04*sin(f*.116)-42.91*step(f,27,9))
  x,y,z=q['chest']
  q['chest']=(x+1.29*wish,y,z+6.98*(1.-r)-(16.23*step(f,31,9) if flag('ask') else 0.))
  if flag('invitation'):
   ask=step(f,12,28)*step(f,43,30)
   q['chest']=(x+.293+1.19*wish,y,z-2.37*(1.-r)+9.287*ask)
   q['head']=(.961+1.27*step(f,11,0.)+3.676*pulse(f,33.,7.1),.193+1.923*wish,-16.151*step(f,35,17)+37.63*ask-6.38*pulse(f,44,14.))
  outside(a,q['arms'],f-271)
  divide(a,q,f-271)
  w=step(f,1,21)*step(f,46,29)
  g=q['arms']['R']
  if 'stride_arc' in g:g['acting']=max(w,step(f,44,30))
  g0=dict(g)
  g.update(at=patch(g['at'],(-.144,-.251,1.196),w),fingers=patch(g['fingers'],(-.031,-.492,.872),w),thumb=patch(g['thumb'],(.829,-.212,.287),w),
           pole=patch(g['pole'],(-.563,.429,-1.),w),
           curl=patch(g['curl'],(.237,.108,.137,.184,.256),w),
           fan=(5.49*w,1.26*w,-1.57*w,-3.12*w))
  if flag('courtesy'):
   # The wrist leads the edge of the sleeve as she drops her arm.
   # Spherical interpolation avoids a flick on the way down.
   from cast.rig import frame2
   base=frame2(g0['thumb'],g0['fingers'])
   upright=frame2((.829,-.212,.287),(-.031,-.492,.872))
   midway=frame2((.801,-.264,.718),(-.09,-1.,-.161))
   wrist=base.slerp(midway,w).slerp(midway.slerp(upright,w),w)
   g.update(fingers=wrist@Y,thumb=wrist@X)
  q['express']=facecue(f,[24,99],.131+.331*wish,.056*w,.066+.221*wish,.023)
  if flag('invitation'):
   glance(a,q,(-7.38,-2.6,1.609),step(f,19,6),.66,(.096,-.379))
  glance(a,q,MARK+V((0,-.106,1.625)),step(f,42,32)*step(f,9,23) if flag('ask') else step(f,33,17),.677,(.169,-.761))
  glance(a,q,(-7.213,-2.022,1.556),step(f,36,59)*step(f,102,88),.749)
 walk(a,start=33,ease=15,stepframes=13.176,speed=1.193,phase=34.2,blinks=[24,99],acting=respond,sway=.776,every=1)
 if hasattr(a,'pendant_path'):settle(a,'S26')
 return a

def protocol(co,guest):
 a=Herald(co,p=MARK,yaw=-15.37)
 # He has caught the eye of the senator before the cut. Formal assent,
 # watch her recede, then check the little courier has also understood.
 for f in range(1,sc().frame_end+1):
  dd=step(f,5.,32.)
  v=step(f,38.,84.)
  n=step(f,45.,65.)
  t=step(f,81,104)
  blink=pulse(f,37.,11.)
  motion=cue(f,[(1,0.),(28,.715),(37,.786),(53,.682),(79,.066),(117,.062)])
  tilt=cue(f,[(1,-2.5),(16,1.4),(38,8.26),(53,3.17),(79,-2.64),(91,3.3),(110,23.38),(120,22.71)])
  h=cue(f,[(1,-25.7),(25,-24.33),(42,-23.24),(58,-5.12),(69,16.91),(81,37.31),(85,37.17),(107,-49.71),(117,-47.12)])
  torso=cue(f,[(1,-7.),(33,-9.),(51,-6.1),(80,16.57),(89,15.),(111,-16.52)])
  turn=cue(f,[(1,-1.3),(22,3.4),(41,1.4),(56,-2.8),(84,-3.43),(104,6.41),(117,4.18)])
  q=dict(Chest=(1.3+2.735*blink+2.17*t,.462-1.76*dd+1.81*v,torso),
         Neck=(1.277+.875*blink,1.51*t,h*.237),
         Head=(tilt,turn,h*.763))
  # Raising the hand on the entrance side, leave space for the passing cloak.
  if flag('invitation'):
   h=cue(f,[(1,-25.7),(31,-27.76),(51,-21.57),(70,21.86),(83,49.04),(90,45.26),(110,-39.17),(116,-38.72)])
   q['Head']=(tilt,turn,h*.763)
   q['Neck']=(1.268+.772*blink,1.31*t,h*.237)
   motion=motion*1.125+.114*pulse(f,84,26)
  if flag('stroke'):
   # Retract the piston only as far as the rim of the brass elbow.
   # The other arm can still make a small balancing move.
   motion+=.209*n*step(f,48.,75.)
  q.update(a.gesture(f,motion,.434*n,blink))
  a.cue(f,q)
 linear_keys(a.armature)
 return a

def courier(co):
 blue=Navigator(31,co,WAITER,33.)
 for f in range(1,sc().frame_end+1):
  head=cue(f,[(1,-42.),(18,-31.39),(30,-31.95),(39,-23.),(57,-8.37),(72,12.9),(80,11.67),(91,43.3),(101,43.37),(106,47.19),(111,41.7),(120,42.03)])
  if flag('invitation'):
   head=cue(f,[(1,-51.1),(18,-61.3),(37,-56.28),(53,-13.62),(69,15.8),(77,12.33),(93,55.21),(100,63.04),(107,60.481),(117,64.21)])
  motor=pulse(f,87,7.6)+pulse(f,106,6.4)
  shake=cue(f,[(1,0.),(57,.0),(85,.36),(89,-.62),(93,1.051),(98,-.39),(104,.23),(112,0.)])
  blue.cue(f,deploy=0,scan=head,rock=shake,wink=motor)
 for o in blue.controls.values():linear_keys(o)
 return blue
def guestlight(co):
 # Direct glints on the gilt and indigo housings. The surrounding strips
 # on this set illuminate masonry but are excluded from specular rays.
 for n,p,q,w,h,r,c,d in [
  ('Glazed wall',(-10.791,-1.711,2.68),(-12.392,.281,1.392),1.767,2.11,72.,'#ffca96',113),
  ('West lintel',(-14.971,1.837,2.743),(-13.141,.11,1.273),.81,2.6,81.,'#fdb87d',84),
  ('Colour of the windows',(-11.811,2.613,2.191),(-12.383,.713,1.373),1.796,.888,73.,'#789af0',108),
  ('Gold edge',(-14.116,-1.448,1.836),(-12.11,.777,1.641),.286,1.94,11.4 if flag('porch') else 17.,'#b1cafa',106),
  ('Satin',(-12.23,-3.427,2.331),(-12.813,-.267,1.38),1.841,.614,19.,'#baccff',86),
  ('Check pass',(-10.827,.764,1.116),(-12.131,.352,1.221),.274,1.034,19.,'#ffc477',112)]:
  panel(co,n,p,q,w,h,r*(.416 if flag('silhouette') else 1.),c,d)
 if flag('silhouette'):flag_light(co)
 if flag('invitation'):
  panel(co,'Hood • amber card',(-12.311,-2.312,2.118),(-13.666,-.912,1.543),.841,.65,6.8 if flag('porch') else 21.3,'#ffe1bd',61,.683)
  panel(co,'Side of bell',(-14.219,.844,2.359),(-13.649,-.762,1.546),.487,1.12,22.8,'#96bffa',88,.787)
def lens(a,co):
 cam('Protocol • glazed side',(-14.787,-1.726,1.49),(-12.472,.418,1.332),47.,co)
 cam('Protocol • service door',(-9.224,-1.293,1.573),(-12.439,.643,1.257),42.,co)
 cam('Protocol • across the street',(-12.646,2.784,1.562),(-12.33,-1.439,1.179),27.,co)
 o=cam('XXVI   /   A moment please',(-11.863,-4.133,1.361),(-12.664,.028,1.372),54.,co,4.2,4.4)
 if flag('invitation'):return invitation(o)
 if flag('ask'):return other_side(o)
 travel(o,[(0,(-11.829,-4.252,1.367),(-12.716,.087,1.351),(-13.46,-.566,1.56),58.27),
           (.243,(-11.804,-4.186,1.374),(-12.638,.099,1.378),(-13.419,-.57,1.54),58.11),
           (.434,(-11.847,-4.063,1.373),(-12.452,.182,1.365),(-12.885,-.156,1.534),57.7),
           (.596,(-12.051,-3.948,1.343),(-12.351,.275,1.253),(-12.07,.514,1.605),56.),
           (.771,(-12.356,-3.753,1.29),(-12.587,.518,1.219),(-12.109,.577,1.63),56.4),
           (1.,(-12.561,-3.63,1.258),(-12.636,.665,1.217),(-12.352,.612,1.177),56.9)])
 for f,w in [(1,5.11),(41,4.966),(71,5.79),(108,6.803)]:key(o.data.dof,'aperture_fstop',f,w)
def build(a):
 if flag('ask'):
  MARK[:]=(-11.893,.557,0.)
  WAITER[:]=(-13.126,.179,0.)
  ARRIVAL[:]=(-13.736,-.923,0.)
 h=House();stonecut(h)
 shell=collection('59  /  Structural bays')
 paving(h,shell);columns(h,shell);rail(h,shell);reception(h,shell)
 cast=collection('60  /  The other guests')
 v=senator(cast)
 p=protocol(cast,v)
 if not flag('paironly'):courier(cast)
 lights=collection('61  /  Late-running lights')
 twin=SimpleNamespace(shot='S19',variant=a.variant)
 evening(twin,h,lights);surroundings(twin,h)
 guestlight(lights)
 lens(a,collection('00  /  An aside'))
