from show import *
import sys,json
rows=rowset('slate')
root=Path('exposures/Atlas')
def compose(out,items,cols,width=544):
 h=width//2
 assert not len(items)%cols
 join=4;W=(width+join)*cols-join;H=(h+join)*(len(items)//cols)-join
 canvas=np.full((H,W,3),10,'uint8')
 for i,index in enumerate(items):
  k,p=index
  k='J%02d'%k
  r=rows[k]
  j=int(round((r['sec']*24-1)*p/8))*8
  j=min(int(r['sec']*24)-1,j)
  file=root/(k+'_%04d.exr'%j)
  im=picture(file,r,j)
  y,x=divmod(i,cols);x*=width+join;y*=h+join
  canvas[y:y+h,x:x+width]=cv.resize(im,(width,h),interpolation=cv.INTER_AREA)
 cv.imwrite('preview/'+out+'.jpg',canvas,[cv.IMWRITE_JPEG_QUALITY,96])
compose('Gallery',[(2,.74),(5,.44),(12,.6),(20,.51),(28,.4),(30,.21),(42,.13),(48,.46),(46,.81)],3,514)
compose('Details',[(14,.17),(16,.15),(18,.82),(31,.487),(39,.41),(56,.49)],2,544)
compose('Passage',[(4,.46),(12,.18),(20,.535),(25,.987),(28,.515),(42,.32),(56,.541),(54,.36)],2,486)

