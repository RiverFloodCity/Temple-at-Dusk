"""Continue the reader operator and the guard beyond the previous angle.
The new wide lens sees the public side of the same desk, far behind the pier.
Both groups run on the S19 clock, including handles for the shutter."""
import bpy
import numpy as np
from lib.craft import collection
def extend(s,number):
 from sets.terrace import reception_cast
 assert number in [20,21]
 variant=s['Variant']
 frame=s.frame_current
 length=s.frame_end
 start=120+(168 if number==21 else 0)
 assert 'Kesen  •  performance' not in s.objects
 actions=set(bpy.data.actions)
 group=collection('62  /  Evening watch   ·   from the west arcade')
 group['Clock offset']=start
 # Use the same placement, wardrobe, staff, reader and gesture as the previous shot.
 s['Variant']='mauve+spark+slip+river+relay+harbour+plant+marshal+ease+portrait+root+nape+insignia+iris+candle+bristle+jaw+aside+silk+bridge+lastlook+umber+parting+swing+serein+arcade+silversmith+transit+lounge+couching+linework+catchlight+pads+crystal+warrant+hover+register+padform+relax+eaves+unfold+fluting+twill+constellations+sundial+reserve+lampwick+cast.Eran.3+cast.Vela.35+ballast+gloaming+oiled+passing+repose+tuck+dart+courtesy+lilt+tuck+gird+roundel+ferrulefit+phrase+gore+folded+silklight+level+roll+grounded+footfall+watchman+knuckle+carpal+cast.Kesen.16+gauntlet+presage+exhale+silence+veilhand+beckon+hesitant+cord+sidelight+filaree+verdigris+patience+morocco+bridle+cordon+strapline+prestep+threshold+baldric+palmfold+guardseam+lanternlight'
 try:
  s.frame_start=1
  s.frame_end=120+168+96+2
  s.frame_set(1)
  reception_cast(None,group,period=120)
 finally:
  s['Variant']=variant
  s.frame_end=length
  s.frame_set(frame)
 new=set(bpy.data.actions)-actions
 count=0
 for action in new:
  for layer in action.layers:
   for strip in layer.strips:
    for bag in strip.channelbags:
     for curve in bag.fcurves:
      points=curve.keyframe_points
      if not points:continue
      a=np.empty((len(points),2),np.float32)
      # Translate all the handles as well as the knots. Do not resample.
      for k in ('co','handle_left','handle_right'):
       points.foreach_get(k,a.ravel())
       a[:,0]-=start
       points.foreach_set(k,a.ravel())
      curve.update()
      count+=1
  action.update_tag()
 s.frame_set(frame)
 assert len(group.all_objects)>20 and count>100
 print('WEST GALLERY',number,len(group.all_objects),len(new),count,flush=True)

