from lib.arbor import *
from lib.lookout import *
def build(a):
 co=collection('Old tree • sculpt')
 v=a.variant.split('+')
 obj0=obj('Root',None,co)
 tree=OldTree(co,obj0,winter='winter' in v,still='still' in v,light='light' in v)
 block('Earth',(0,0,-.225),(9.,12.,.463),surface('Earth','#5c4e44',.774),co)
 skyday(co,-35.6,7.,5.61,'copper','#ffcd92',.321,1.07)
 cam('Bole • test',(-4.41,-1.71,2.19),(0,0,2.13),43,co)
 cam('Garden • test',(-16.76,4.22,2.39),(0,0,4.574),30,co)

