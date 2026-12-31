"""Soft dress gauntlet. Three stitched points fan out into the knuckles.
Distances in the glove pattern are millimetres, measured before finger closure."""
from cast.portrait import ramp
from lib.finish import *

def pattern(a,o,verts,side):
 u=(np.array(a.palms[side].inverted().to_matrix())*1000.)
 if side=='L':u[2]*=-1
 start=np.array(a.j0('wrist.'+side))
 h=(a.j0('finger3-1.'+side)-a.j0('wrist.'+side)).length/.098
 points=(verts-start)@u.T/h
 x,y,z=points.T
 # Signed distances to the main pattern pieces. Keep these on the low-res
 # control cage and reconstruct seams after subdivision and posing.
 best=np.full(len(points),1.e6)
 q=np.zeros((len(points),3))
 for i in (2,3,4,5,1):
  stem='finger%s-'%i
  joints=[a.j0(stem+str(n)+'.'+side) for n in range(1,4)]+[a.j1(stem+'3.'+side)]
  A=(np.array(joints)-start)@u.T/h
  for j in range(3):
   d=A[j+1]-A[j];t=((points-A[j])@d)/np.dot(d,d)
   vec=points-(A[j]+np.clip(t,0.,1.)[:,None]*d)
   dst=np.linalg.norm(vec,axis=1)
   take=dst<best
   best[take]=dst[take]
   cross=np.array([0.,0.,-1.]) if i!=1 else np.array([1.,0.,-.52])
   d/=np.linalg.norm(d);cross-=d*np.dot(cross,d);cross/=np.linalg.norm(cross)
   lateral=np.cross(cross,d)
   a0=vec@lateral;b0=vec@cross
   q[take]=np.column_stack((t+j,a0,b0))[take]
 q[:,0]=np.where(best>22.,-1.,q[:,0])
 attr(o,'cut','FLOAT_VECTOR','POINT',points)
 attr(o,'joints','FLOAT_VECTOR','POINT',q)
 
def glove(field=False):
 oiled='oiled' in sc().get('Variant','').split('+')
 name='Campaign • stitched gloves' if field else 'Guard • handsewn hide'
 if db.materials.get(name):return db.materials[name]
 m,g=startmat(name,'#51392d',.438)
 p=g.node('Attribute',attribute_name='cut').outputs['Vector']
 x,y,z=g.xyz(p)
 phase,sides,d=g.xyz(g.node('Attribute',attribute_name='joints').outputs['Vector'])
 visiting='cast.Eran.3' in sc().get('Variant','').split('+') or sc().get('Wardrobe number')==3
 if field and visiting and 'morocco' in sc().get('Variant','').split('+'):
  from cast.valet import skin
  skin(g,p,(phase,sides,d))
  return m
 def magn(a):return g.val('ABSOLUTE',a)
 def ripple(a):return g.val('SINE',a)
 def target(a,c,w,b=.65):return g.map(magn(g.add(a,-c)),w+b,w-b,0,1)
 def band(a,i,j,b=.6):return g.mul(g.map(a,i-b,i+b,0,1),g.map(a,j+b,j-b,0,1))
 back=g.map(z,4.,-5.,0.,1.)
 t=g.madd(magn(x),1.,g.madd(y,-.085,-11.71))
 d0=g.val('MINIMUM',magn(t),magn(x))
 end=g.madd(magn(x),-.188,92.)
 window=g.mul(back,g.map(y,13.,19.,0.,1.),g.map(g.add(y,g.mul(end,-1.)),-.83,-5.4,0.,1.))
 grain=g.noise(p,.974,3.6,.643,.33)
 pores=g.noise(p,2.467,2.8,.612,.137)
 patina=g.noise(p,.076,4.7,.513,.65)
 welt=g.mul(window,target(d0,.0,2.314,1.74))
 split=g.mul(window,target(d0,1.717,.561,.465))
 thread=g.mul(window,target(d0,.29,.693,.489),g.map(ripple(g.mul(y,1.57)),-.74,-.39,0,1))
 label=g.mul(target(y,16.,5.734),back,target(x,0.,27.,1.52))
 edging=g.mul(target(magn(g.add(y,-16.)),4.83,.737),label)
 snap=g.mul(back,target(g.val('SQRT',g.add(g.mul(x,x),g.val('POWER',magn(g.add(y,-16.)),2.))),0.,4.61,.562))
 # Reinforced finger cap, scuffed contrast welt and joint crease.
 finger=g.mul(band(phase,.138,2.84,.096),g.map(d,.29,5.26,0,1))
 arc=magn(ripple(g.mul(phase,pi)))
 piece=g.mul(g.map(arc,.213,.523,0,1),finger)
 piping=g.mul(target(arc,.44,.109,.071),finger)
 crease=g.mul(target(arc,.0,.15,.087),finger)
 side=g.mul(target(d,2.107,.56,.287),band(phase,.291,2.81,.131))
 stitching=g.add(g.mul(thread,.741),edging,g.mul(piping,.395),g.mul(side,.579))
 metal=g.add(snap,g.mul(edging,.721))
 colour=g.mix('#392419','#604331',patina)
 colour=g.mix(colour,'#281d1b',g.mul(g.add(label,piece),.8,cl=True))
 colour=g.mix(colour,'#180e0e',g.add(crease,split))
 if oiled:
  stitching=g.add(g.mul(thread,.746),edging,g.mul(piping,.215),g.mul(side,.438))
 colour=g.mix(colour,'#8c603a' if oiled else '#996c42',stitching)
 colour=g.mix(colour,'#ad7843',metal)
 colour=g.tint(colour,g.madd(grain,.719,.651))
 rough=g.add(g.madd(patina,.196,.372),g.mul(grain,.087),g.mul(welt,-.071),g.mul(piece,-.103 if oiled else -.132),g.mul(metal,-.161))
 if field:
  colour=g.tint(colour,(.474,.571,.621))
  rough=g.add(rough,.061)
 if field and visiting:
  # A pale silk thread on the seam which faces the other performer's
  # hand. In profile the finger gussets are visible on the palm side.
  grade=g.map(y,55.,88.,0.,1.)
  them=g.mul(grade,g.add(target(d,-1.863,.63,.442),target(d,2.132,.762,.628)))
  dash=g.map(ripple(g.mul(phase,32.73)),-.382,-.113,0.,1.)
  stipple=g.mul(g.map(g.noise(p,.116,3.7,.682,.37),.207,.802,.25,.982),g.madd(grain,.84,.588))
  thread=g.mul(them,dash,stipple)
  colour=g.tint(colour,(1.184,1.056,.994))
  colour=g.mix(colour,'#66412b',g.mul(.587,them))
  colour=g.mix(colour,'#98683e',g.mul(thread,.863))
  rough=g.add(rough,g.mul(stipple,-.161))
  rough=g.add(rough,g.mul(thread,.12))
 normal=g.bump(pores,.000193,.577)
 normal=g.bump(grain,.000226,.362,normal)
 height=g.add(g.mul(welt,.62),g.mul(split,-.216),g.mul(crease,-.34),g.mul(piece,.399),g.mul(label,.614),g.mul(snap,.673),g.mul(stitching,.269 if oiled else .213))
 if field and visiting:height=g.add(height,g.mul(.54,thread),g.mul(.248,them))
 normal=g.bump(height,.00161,.737,normal)
 g.result(g.bsdf(colour,rough,g.madd(metal,.742,.036),normal,Coat_Weight=.061,Coat_Roughness=.336))
 return m
