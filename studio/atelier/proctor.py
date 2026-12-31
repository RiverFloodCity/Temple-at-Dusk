"""The two tutors and the dark-robed speaker. Additional cranial
sculpt on the cast datum before corrective shape keys are cut."""
from atelier.cutter import *
from atelier.ease import sf
def sculpt(a):
 e=a.j0('eye.L');j=a.edition;p=a.v
 x,y,z=(p-np.asarray((0.,e.y,e.z))).T
 r=np.abs(x)
 def gauss(t,c,u):return np.exp(-((t-c)/u)**2)
 side=sf(y,.006,-.006)*sf(z,-.165,-.107)*sf(r,.09,.061)
 def bony(t,h,w,d):return gauss(r,t,w)*gauss(z,h,d)*side
 if j==11:
  p[:,1]-=.0026*bony(.031,.023,.035,.011)+.0018*bony(.019,.041,.026,.017)
  p[:,1]+=.00186*bony(.048,-.045,.021,.023)
  p[:,0]*=1.-.045*gauss(z,.112,.032)+.042*gauss(z,-.091,.027)
  p[:,1]-=.00317*bony(.024,-.089,.037,.023)
 if j==5:
  q=z/(a.H-e.z)
  # The paired temporal curves feed into a second, smaller, dome.
  # Keep a sharp break at the temples and a soft vertical median furrow.
  ridge=sf(q,.17,.887)
  radius=1.+.143*gauss(q,.391,.227)-.301*sf(q,.427,.621)+.517*sf(q,.653,.894)-.087*sf(q,.931,1.)
  p[:,0]*=radius
  p[:,1]+=(y-.071)*(radius-1.)*.743-.0073*gauss(q,.423,.216)*sf(q,.1,.424)-.016*sf(q,.461,.939)
  p[:,1]+=(.013*gauss(r,.0004,.014)-.024*gauss(r,.039,.016)+.009*gauss(r,.056,.007))*sf(y,.039,-.009)*sf(q,.121,.317)*sf(q,.925,.697)
  p[:,0]*=1.+.069*gauss(y,.044,.029)*gauss(q,.669,.219)
  p[:,1]-=.0121*gauss(r,.011,.019)*gauss(q,.53,.158)*sf(y,.033,-.009)
  p[:,1]-=.0086*bony(.034,.018,.046,.012)+.0048*bony(.028,-.08,.029,.019)
  p[:,2]+=.175*(.815*sf(q,.178,1.384)**1.088/sf(1.,.178,1.384)**1.088+.185*sf(q,.201,.95))
  y1=p[:,1]-e.y
  p[:,2]+=.0049*gauss(q,.772,.147)*np.sin(x*132.)**2*sf(y1,.132,.038)
  # Pull the temples clear of the brow. Topology and UVs are retained.
  p[:,0]*=1.+.081*gauss(q,.112,.188)
  p[:,1]-=.0119*sf(q,.66,.94)
  p[:,0]*=1.-.072*gauss(q,.641,.099)+.021*gauss(q,.82,.113)
  p[:,1]+=.024*sf(q,.494,.744)*sf(q,.98,.882)*sf(y,.068,.133)
  p[:,0]*=1.+.103*gauss(r,.043,.014)*gauss(q,.496,.216)
  p[:,2]-=.0062*gauss(r,.048,.019)*gauss(q,.64,.131)
  a.co['Cranial plate']='Cerean. 1.806 shoulder block plus 0.174 skull extension.'
 if j==24:
  p[:,1]-=.0041*bony(.037,.018,.036,.009)+.0028*bony(.026,-.086,.024,.018)
  p[:,1]+=.0034*bony(.046,-.058,.024,.022)
def tonsure(a,head):
 if a.edition==5:
  from atelier.sedge import ivory
  ivory(a)
 elif a.edition==24 and 'longhair' in sc().get('Variant','').split('+'):
  from atelier.sedge import sandy
  sandy(a)
def layers(a):
 from atelier.layman import schoolmaster
 schoolmaster(a)
def sleeves(a,S,s,one):
 from atelier.layman import under
 under(a,S,s,one)

def even(g,a,base):
 v=g.node('Attribute',attribute_name='Cranial relief').outputs['Vector']
 x,y,z=g.xyz(v)
 dose=g.noise(v,22.,4,.734,.212)
 marks=g.noise(v,62.,3,.627,.367)
 mottled=g.add(g.mul(marks,.382),g.mul(dose,.618))
 speck=g.noise(v,751.,3,.65,.314)
 back=g.map(y,.009,.073,0.,1.)
 if a.edition==5:
  strength=g.map(z,.029,.098,.0,.989)
  strength=g.val('MINIMUM',1.,g.add(strength,g.mul(back,g.map(z,-.036,.043,0.,.846))))
  hue=g.mix('c28770','e1b78c',g.map(mottled,.206,.739,0.,1.))
  hue=g.tint(hue,g.madd(speck,.538,.747))
  hue=g.tint(hue,g.map(z,.017,.297,.932,.697))
  base=g.tint(base,(.776,.627,.554))
 else:
  strength=g.map(z,.041,.094,.0,.816)
  strength=g.val('MINIMUM',1.,g.add(strength,g.mul(back,g.map(z,-.028,.021,0.,.628))))
  hue=g.mix('64392c','82472f',g.map(mottled,.224,.767,0.,1.))
  hue=g.tint(hue,g.madd(speck,.773,.561))
  hue=g.tint(hue,g.map(z,.037,.136,.978,.727))
  base=g.tint(base,(.834,.812,.831))
 return g.mix(base,hue,strength)
