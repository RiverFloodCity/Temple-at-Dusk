"""Detail photographs on the standing sets. The performance cameras and
the occupied cushions in the saved scenes are never changed on disk."""
from lib.craft import cam, sc, db, Batch
from types import SimpleNamespace

def vacate(s):
 """For the two empty council photographs, let the foam spring back.
 Keep the different seat sizes and the extended elderly member's step.
 The deep compression around two members' headpieces belongs exclusively
 to the occupied set.
 """
 from lib.thrones import gaiter
 from cast.bench import CIRCLE
 assert s==sc()
 title=s['Variant']
 shape=[a for a in title.split('+') if a in ('upholstery','spline')]
 if len(shape)!=2:return
 h=SimpleNamespace(hide=db.materials['Seat • oxblood vachetta'],
                   inset=db.materials['Seat • cordovan panels'],
                   piping=db.materials['Seat • claret welting'],
                   thread=db.materials['Seat • saddle stitch'])
 try:
  s['Variant']='+'.join(shape)
  for index,member in enumerate(CIRCLE):
   if not member:continue
   seat=index+1
   alt={1:-.126,2:.098,3:-.04,8:-.04,11:-.04}.get(seat,0.)
   prefix='Seat %02d    /    %s • hide'% (seat,member)
   prev,=[o for o in s.objects if o.name.startswith(prefix)]
   g=Batch('Survey   /   relaxed cushion %02d'%seat,prev.users_collection[0])
   for back in (False,True):gaiter(g,(0,0,0),h,seat,alt,back,False)
   if seat==1:
    g.v=[(x*.831,y*.831,z*.81+.398) for x,y,z in g.v]
   fresh=g.finish()
   fresh.matrix_world=prev.matrix_world.copy()
   prev.hide_render=True;prev.hide_viewport=True
 finally:s['Variant']=title

# Position, target, focal length, aperture, focus distance and optical shifts.
TAKES={
 ('S13','autumn'): ((28.547,-4.143,.242),(27.413,-1.747,.301),46.,6.17,2.217,0.,0.),
 ('S14', 'votive'): ((1.719, -1.373, 1.628), (-.203, -.683, .526), 47., 9.7, 2.211, 0., 0.),
 ('S16', 'edge'): ((-3.64282, 1.79396, .848), (-4.28364, 1.50807, .696), 60., 12.3, .684, 0., 0.),
 ('S19', 'flower'): ((1.006, -0.442, 0.539), (-0.092, 1.78, 0.012), 44.0, 11.0, 2.314028024673462, 0.0, 0.0),
 ('S19', 'throat'): ((-2.666, 2.658, 0.788), (-2.104, 3.093, 0.798), 49.0, 8.7, 0.7107521891593933, 0.0, 0.0),
 ('S05', 'compass'): ((-6.929, 20.167, 1.439), (-9.613, 24.925, 0.821), 37.0, 9.7, 5.497666835784912, 0.0, 0.0),
 ('S16', 'sky'): ((0.0, -0.139, 0.73), (0.0, -0.088, 5.43), 10.81, 11.0, 4.7002763748168945, 0.0, 0.0),
 ('S10', 'shelf'): ((-3.342, -5.096, 1.385), (-5.695, -8.575, 1.514), 37.0, 10.42, 4.201986312866211, 0.0, 0.0),
 ('S10', 'hands'): ((-5.298, -7.384, 1.332), (-5.976, -8.494, 1.146), 69.0, 11.4, 1.3139182329177856, 0.0, 0.0),
 ('S03', 'bay'): ((-8.316, -12.224, 1.664), (-13.094, -8.41, 1.989), 36.0, 12.96, 6.122213840484619, 0.0, 0.0),
 ('S07', 'azimuth'): ((0, -9.131, 1.41), (0, 5.335, 15.387), 12.804, 10.41, 20.115209579467773, 0.0, 0.0),
 ('S03', 'hinged'): ((-3.975, -3.536, 1.813), (-6.203, 0.105, 1.696), 43.0, 9.17, 4.270193576812744, 0.0, 0.0),
 ('S03', 'vigil'): ((0.334, -15.107, 10.848), (-13.296, -5.998, 14.04), 51.0, 8.17, 16.70148468017578, 0.0, 0.0),
 ('S03', 'mark'): ((1.15, -14.823, -0.680125), (1.296, -10.448, -0.32193749999999965), 45.0, 11.02, 4.392065525054932, 0.0, 0.0),
 ('S05', 'above'): ((0.0, 51.2, 1.726), (0.0, 63.255, 25.7), 18.8, 10.14, 26.834228515625, 0.0, 0.0),
 ('S05', 'nave'): ((-2.267, 79.447, 1.612), (0.0, 114.771, 12.728), 30.5, 11.93, 37.101078033447266, 0.0, 0.0),
 ('S07', 'sightline'): ((0.031, -2.402, 1.985), (-0.204, 0.71, 12.044), 16.31, 9.52, 10.532011032104492, 0.0, 0.0),
}

def resolve(s,shot,name):
 if not name.startswith('Detail / '):return db.objects[name]
 if name in s.objects:return s.objects[name]
 key=(shot,name[9:])
 if key==('S13','autumn'):
  from atelier.leafcurl import windrows
  windrows(s,shot)
 if key==('S16','edge'):
  from atelier.saddler import finish
  finish(s)
 p,q,lens,stop,distance,sx,sy=TAKES[key]
 previous=s.camera
 try:return cam(name,p,q,lens,ap=stop,focus=distance,sx=sx,sy=sy)
 finally:s.camera=previous

