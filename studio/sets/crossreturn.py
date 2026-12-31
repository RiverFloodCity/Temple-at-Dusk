"""Three positions by a darkened arch. The warm lanterns on opposite sides
of the opening are flagged to keep the near-side bounce off the hair. The
small corneal reflections keep independent positions for the close shot.
"""
from lib.masonry import *
def arch_returns(shot):
 assert shot in ('S19','S20','S21')
 scales={
  'Burnished rail':1.26,'Under the thumb':1.46,
  'Reflected gauze':.338*1.12,'Blue leaves • upper door':.338,
  'Copper across the floor':.161,'Top return':.161,
  'Portal sconce':.161,'Waiting lamp':.161,
  'Shaft of moonlight':.528,'Blue leaves • side return':.528,
  'Cold feather':.528,'Sky through the arch':.943,
  'Edge of the highway':.943,'Pale sliver of blue':1.259,
  'Soft fill • reflected marble':1.259,'Stolen dusk':.603}
 for ob in sc().objects:
  if ob.type!='LIGHT' or ob.data.animation_data:continue
  name=ob.name.split('.')[0]
  if name in scales:
   # Maintain more light on the desk and the attendant in the next bay.
   if name in ('Portal sconce','Waiting lamp') and ob.location.x<-3.35:
    ob.data.energy*=.71
   else:ob.data.energy*=scales[name]
 group=collection('62  /  Light between two arches')
 # The two cutters fall on opposite actors. Do not wash the top of
 # the hood with the amber meant to catch the cheek on the far side.
 cuts={}
 def side(who):
  if who in cuts:return cuts[who]
  members=collection('Cutter • '+who,False)
  for ob in sc().objects:
   if ob.type not in {'MESH','CURVES','CURVE'}:continue
   if (ob.name.startswith(who+' • ') or ob.name.endswith(' · '+who)) and ' • eyes /' not in ob.name:
    members.objects.link(ob)
  assert len(members.objects)
  cuts[who]=members
  return members
 def bounce(n,p,t,w,h,watts,c,cone,person='',matte=False):
  ob=panel(group,n,p,t,w,h,watts,c,cone)
  if person:ob.light_linking.receiver_collection=side(person)
  if matte:
   ob.data.specular_factor=0.
   ob.visible_glossy=False

 bounce('Amber • through far arch',(-.485,.325,2.067),(.354,-.042,1.646),.421,1.034,7.1*.495,'#ffbf8a',68,'Eran')
 bounce('Ivory • between columns',(.511,-.097,1.967),(-.462,-.053,1.586),.347,.89,4.23*.402,'#ffe1c6',64,'Vela')
 bounce('Slate • along cornice',(1.61,.631,2.043),(.36,-.046,1.712),.174,1.226,12.17*.286,'#8cacff',71)
 bounce('Cerulean • along cornice',(-1.461,.767,1.776),(-.371,-.111,1.603),.299,1.468,9.34*.364,'#96b3ff',66)
 bounce('Recess • velvet return',(-.021,-.338,2.156),(.163,-.042,1.616),.388,.829,1.432*.383,'#ffdcba',104,matte=True)
 # Narrow returns from the rail and the pavement. Keep the body of
 # the glove dark and the leading finger legible against the city.
 bounce('Brass • thumb',(-.561,-.87,1.416),(.015,-.226,.941),.332,.292,.643,'#ffd9ba',32,matte=True)
 bounce('Paving • leather',(.292,-.854,.824),(.054,-.186,.94),.249,.46,.225,'#c2cfff',37,matte=True)
 # A step to the left opens up the recess within the hood. Constant
 # power: the light falls away as she turns back to face him.
 bounce('Vesper • doorway',(-1.258,-1.423,1.854),(-.428,-.117,1.573),.652,1.114,1.65,'#ffd1a9',57,'Vela',True)
 bounce('Vesper • return',(-.542,-1.064,1.324),(-.399,-.145,1.57),.59,.413,.139,'#c9dfff',53,'Vela',True)
 print('Loggia returns',shot,len(group.objects),flush=True)

