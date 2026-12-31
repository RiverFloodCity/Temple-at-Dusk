from show import *
book=rowset('slate')
seq=[];labels=[]
for k,opt in [(2,1),(4,1),(12,1),(17,1),(20,1),(28,3),(35,2),(42,1),(46,5),(51,3),(54,5)]:
 r=book['J%02d'%k]
 j=int(r['sec']*12//8*8)
 path=Path('exposures/Atlas')/(r['id']+'_%04d.exr'%j)
 for v,fil in [(2,0),(3,0),(2,opt)]:
  seq.append(picture(path,dict(r,v=v,finish=fil),j))
  labels.append('%02d    %s'%(k,'Original' if v==2 and not fil else 'Punch' if v==3 else 'Sun %d'%fil))
make_table(seq,labels,280,3,'lab/contrast.jpg')
