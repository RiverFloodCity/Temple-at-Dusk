"""Small castings on the bronze returns of the four entrance bays.

Drawn as relief outlines, in millimetres. A suspended bead registers the
bank of the arcade on the star sign. These are emblems, with no text font.
"""
from lib.craft import *

def strike(g,h,course,order,scheme):
 front=-1.9433
 def cut(outline,metal=None,reach=0):
  g.extrude([(x*.001,1.823+z*.001) for x,z in outline],front-reach,.020+reach,metal or h.gilt,'XZ')
 def spot(x,z,r,ma=None,reach=0):
  with g.xf((x*.001,front,1.823+z*.001),(pi/2,0,0)):
   r*=.001
   g.lathe((0.,0.,reach),[(r,-.017),(r,0.),(r*.65,.003),(r*.24,.004)],ma or h.brass,24)
 def crescent(x,z,ri,ro,start,end,ma=None):
  a=[rad(start+(end-start)*k/32.) for k in range(33)]
  def pt(u,r):return (x+cos(u)*r,z+sin(u)*r)
  cut([pt(u,ro) for u in a]+[pt(u,ri) for u in a[::-1]],ma)
 # Use the radial casting on the entrance face and the incised signs
 # in the transverse direction. The high relief of the single star on
 # both castings repeats the pin of light in the big wall panel.
 if scheme=='zenithmark' and course%2==0:
  # A star sighted between two stepped leaves.
  for sign in (1,-1):
   def mirrored(pts,ma=None):cut([(x*sign,z) for x,z in pts],ma)
   mirrored([(61,1),(123,17),(139,42),(233,42),(246,53),(283,53),(266,33),
             (170,33),(151,8),(106,8),(80,0)],h.wear)
   mirrored([(88,-5),(162,-5),(184,20),(266,20),(249,5),(193,5),(173,-18),
             (132,-18),(127,-12)])
   mirrored([(140,-31),(179,-31),(198,-8),(235,-8),(218,-22),(206,-22),
             (190,-44),(164,-44)],h.bronze)
   mirrored([(86,41),(99,56),(118,56),(106,41)],h.brass)
   spot(64*sign,-44,5.87,h.lightgold)
   crescent(0.,1.,73,83,-49+(180 if sign<0 else 0),50+(180 if sign<0 else 0),h.bronze)
  crescent(0.,1.,51,63,-71,71)
  crescent(0.,1.,51,63,109,251)
  cut([(0,106),(-9,17),(-49,6),(-10,-5),(0,-98),(10,-5),(49,6),(9,17)],h.lightgold,.002)
  spot(27 if course==2 else -27,30,6.2,h.lightgold)
 else:
  # The first and last signs rhyme. On the reverse of the tablet the
  # descending cuts are handed the other way. No generated alphabet.
  flip=-1 if course==1 else 1
  def sign(x,points,ma=None):
   cut([(x+flip*u,v) for u,v in points],ma)
  sign(-234,[(-47,53),(-31,76),(48,76),(31,53)])
  sign(-234,[(-32,41),(-13,41),(-13,-35),(32,-9),(32,41),(47,41),(47,-16),
            (-32,-75)])
  sign(-234,[(4,24),(-2,41),(17,41),(17,0),(4,-9)],h.wear)
  sign(-122,[(-46,76),(-29,76),(-29,4),(11,76),(39,76),(5,26),(5,17),
             (20,17),(20,-63),(4,-76),(4,-4),(-12,-4),(-32,-41),(-46,-41)])
  sign(-122,[(32,51),(46,66),(46,-5),(32,-19)],h.brass)
  sign(-122,[(-46,-52),(-20,-52),(-32,-71),(-46,-71)],h.wear)
  cut([(0,99),(-10,11),(-44,1),(-11,-6),(0,-94),(11,-6),(44,1),(10,11)],h.lightgold,.002)
  for i in range(2):crescent(0,2,48,58,-52+i*180,52+i*180)
  sign(128,[(-42,62),(-18,82),(-18,-24),(3,-5),(3,41),(21,58),(21,-11),
             (-42,-76)],h.wear)
  sign(128,[(-8,76),(27,76),(46,53),(46,-41),(31,-55),(31,43)])
  sign(128,[(-10,-57),(21,-26),(21,-49),(-10,-77)],h.brass)
  sign(241,[(-48,74),(18,74),(45,48),(45,20),(30,32),(8,53),(-30,53)])
  sign(241,[(-32,42),(-15,42),(-15,-5),(18,22),(47,-44),(20,-65),(21,-21),
            (8,0),(-32,-38)])
  sign(241,[(-40,-52),(-6,-32),(4,-44),(-40,-73)],h.wear)

