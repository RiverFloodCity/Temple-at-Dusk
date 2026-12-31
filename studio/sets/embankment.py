"""The pinpoints below the southern roof, and the reflection off the lantern."""
from lib.masonry import *
from sets.transit import ships,flight
def streetlight(g,sh,p,dist,dp,amp):
 # Broken layers of reflected light under the raised avenues. Geometry stays visible.
 x,y,z=g.xyz(p)
 n=g.noise(g.vec('MULTIPLY',p,(.00183,.00119,.000622)),1,5,.591,.584)
 span=g.madd(n,363.,-184.)
 low=g.map(g.add(z,span),427.,-24.,0.,1.)
 slant=g.map(dist,613.,1622.,.041,1.)
 cut=g.map(dist,3890.,7911.,1.,.0)
 hue=g.map(n,.27,.696,.98,.01)
 spectrum=g.mix((.015,.032,.084),(.131,.053,.043),hue)
 density=g.mul(.493*amp,low,slant,cut,g.add(dp.outputs['Is Camera Ray'],dp.outputs['Is Glossy Ray']))
 return g.blend(density,sh,g.em(spectrum,1.))
def low_flight(air,co):
 # The north- and east-bound lanes continue on established clocks in the next scene.
 # These lower east-west service routes sit below the sill, south of the pyramid.
 craft=ships(air,False)
 rng=random.Random(20254)
 t=(sc().frame_end-1)/24
 for i,(y,z,a,b,dx,v,drift,scale) in enumerate([
   (-768.,401.,-594.,534.,112.,54.,-.062,.397),
   (-791.,352.,-613.,482.,62.,-66.,.104,.332),
   (-1237.,438.,-931.,831.,83.,-74.,.071,.547),
   (-1141.,294.,-968.,772.,58.,63.,-.054,.428),
   (-1291.,327.,-898.,864.,89.,57.,-.035,.503),
   (-981.,566.,-816.,684.,133.,-49.,-.028,.514)]):
  x=a-min(0,t*v)
  while x+max(0,t*v)<b:
   y0=y+rng.uniform(-8.,8.)
   z0=z+rng.uniform(-4.,4.)
   w=x+t*v
   if rng.random()<.837:
    flight(co,rng.choice(craft[:5]),'Returning work shift %d'%i,(x,y0,z0+drift*x),(w,y0,z0+drift*w),scale*rng.uniform(.7,1.17))
   x+=rng.uniform(.823,1.41)*dx
def reflections(t,co,at):
 origin=V(at);Z=V((0.,0.,1.))
 tone=sc().get('Variant','').split('+')
 night='vespers' in tone
 # Narrow sources over the coping set the rail in relief, plus the return off the city.
 for k in range(12):
  if k not in (0,1,2,3,10,11):continue
  a=rad(k*30);r=V((sin(a),cos(a),0))
  S=origin+10.798*r-Z*.881
  T=origin+11.583*r-Z*2.73
  q=panel(co,'Vault / over the maintenance walk',S,T,1.681,.114,27.,'#ffa862',83,.566)
  q.visible_glossy=False
  d=origin+r*13.79-Z*11.9
  u=origin+r*13.17-Z*8.756
  q=panel(co,'Penumbra / fluted wall',d,u,1.759,.241,22.,'#ffc689',82,.547)
  q.visible_glossy=False
 # Broad, soft extended reflection cards, deliberately underexposed.
 q=panel(co,'Capital / sky cool',origin+V((-24.1,23.,32.)),origin,12.419,24.91,2214. if night else 11853.,'#94b7ff',105)
 q=panel(co,'Capital / edge gold',origin+V((31.,-6.,16.3)),origin+V((0.,0.,-1.)),4.372,20.21,2183. if night else 5612.,'#ffb391',92)
 q=panel(co,'Capital / city below',origin+V((11.3,25.,-34.1)),origin,20.48,16.7,1123. if night else 9726.,'#729dff',117)


def customs(air,co):
 # The familiar silhouette of the little customs tender disappearing behind the tower.
 vehicles=ships(air,True)
 t=(sc().frame_end-1)/24
 def place(n,id,a,vel,s,roll=0):
  flight(co,vehicles[id],n,a,V(a)+V(vel)*t,s,roll)
 if 'wingbeat' in sc().get('Variant','').split('+'):
  from sets.fleet import pilot
  vehicles.append(pilot(air,'Eta'))
  place('Pale underwing • crossing east',-1,(-46,-337,565),(68.,5.,19.37),1.,-13.2)
 else:place('Pale underwing • crossing east',-1,(-46,-337,565),(68.,5.,19.37),.389,-6.)
 place('Service • south wall',2,(117,-589,498),(-56.,-6.4,7.64),.774,13.)
 place('Service • south wall',0,(79,-595,504),(-56.,-6.4,7.64),.649,8.)
 for i,(x,y) in enumerate([(-372,-717),(-231,-722),(-168,-723),(-57,-714),(115,-712),(193,-719)]):
  place('On the northbound ramp',[3,2,0,0,2,1][i],(x,y,386-.071*x),(67.3,11.,-3.1),.815,6.)

