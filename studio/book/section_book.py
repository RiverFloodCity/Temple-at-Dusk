"""Reproject the actual intersections computed by slices.py."""
from draw import *
import numpy as np
def trace(key,box,k,x0,y0,c,w):
 q=np.load(Root/(key+'.npz'))['lines']
 p=q*[k,-k]+[x0,y0]
 X,Y,r,b=box
 # Clip each segment to the print window before quantization
 for axis,sgn,u in [(0,1,X),(0,-1,r),(1,1,Y),(1,-1,b)]:
  inside=p[:,:,axis]*sgn>=u*sgn
  p=p[inside.any(1)]
  for i in (0,1):
   ii=(p[:,i,axis]*sgn<u*sgn)&(p[:,1-i,axis]*sgn>=u*sgn)
   a,b1=p[ii,i],p[ii,1-i]
   p[ii,i]=a+((u-a[:,axis])/(b1[:,axis]-a[:,axis]))[:,None]*(b1-a)
 p=np.rint(p*10).astype('i')
 a=p[:,:,0];b=p[:,:,1];fl=(a[:,0]>a[:,1])|((a[:,0]==a[:,1])&(b[:,0]>b[:,1]))
 p[fl]=p[fl,::-1]
 p=p[((p[:,0]-p[:,1])**2).sum(1)>=4]
 p=np.unique(p.reshape(-1,4),axis=0)
 for s in range(0,len(p),1024):
  d=''.join('M%d %dL%d %d'%tuple(z) for z in p[s:s+1024])
  add(f'<path transform="scale(.1)" d="{d}" fill="none" stroke="{c}" stroke-width="{w*10}" stroke-linecap="round"/>')
Root=ROOT/'work/audit/sections'
def nave():
 init('03','北门与档案馆剖面','THRESHOLDS','亮线为近中轴实切，灰蓝线叠印邻近柱列与壁面。轴向取自场景。影片资料支持空间母题，标高、里程与连廊布置均为本片设计。')
 text(96,158,'03 A     由北向南     /     门廊与高厅',19,BLUE)
 x=402;y=462;k=8.91
 rule(66,545,1494,545)
 for j in [0,8.225+7.5*10.68,115.025]:
  rule(x+j*k,186,x+j*k,499,GRID,1,'4 5')
 for f,c,w in [('column','#68848f',.93),('door',WHITE,1.22)]:
  trace(f,(95,177,1463,525),k,x,y,c,w)
 path([(99,y+4.65*k),(x-19*k,y+4.65*k),(x,y),(x+115*k,y)],GOLD,1.4,dash='5 4')
 label(x-5,y-5,266,399,'北门  +102.75','高厅地坪连续',True)
 label(x+88.325*k,y-2,1107,379,'西侧分岔','88.325 m',True)
 label(x+18.905*k,y-9.8*k,702,344,'双排柱列','纵向 10 跨')
 scale(1350,503,k,10)
 text(96,589,'03 B     由东向西     /     穿过藏卷廊',19,BLUE)
 k=10.36;x=97;y=786
 for f,c,w in [('wall','#728fa2',.89),('library',WHITE,1.21)]:trace(f,(96,594,1462,813),k,x,y,c,w)
 rule(x,y,x+129.85*k,y,GOLD,1.5)
 label(x+31*k,y-2,438,711,'连接廊','向档案馆折转')
 label(x+90.37*k,y-45,908,619,'星象仪','八角内廊',True)
 text(1457,586,'高厅轴线     0.00     /     星象仪     90.37     /     限制区门     129.85',14,GOLD,'end')
 sheet('III-Hall')
def chamber():
 init('04','树庭、塔冠与泊位剖面','UPPER  LEVELS','同一底图的亮线和灰蓝线来自两道平行切面。三场各有独立标尺。舱体依据随附 Nu 级集合，内部交通、安装细节和所有房间尺寸由本片设计。')
 text(96,158,'04 A     训练厅与树庭     /     +449.66',19,BLUE)
 rule(66,497,1494,497)
 k=23.7;x=410;y=431
 for f,c,w in [('garden','#627f8a',.96),('tree',WHITE,1.29)]:trace(f,(93,163,1461,480),k,x,y,c,w)
 rule(94,y,1462,y,GOLD,1.3)
 label(x+10.83*k,y-6,768,358,'通往树庭','门槛')
 text(1460,155,'S10 – S13   /   S25',14,GOLD,'end',1)
 scale(98,461,k,5)
 rule(843,497,843,825)
 text(96,542,'04 B     升降厅与议事厅     /     +646.23',19,BLUE)
 k=34.6;x=468;y=777
 for f,c,w in [('chair','#708d98',1.01),('lantern',WHITE,1.28)]:trace(f,(91,546,821,804),k,x,y,c,w)
 rule(x-9.86*k,y,x+9*k,y,GOLD,1.3)
 label(x-7.118*k,y-4,299,720,'门线','Y −7.118')
 scale(699,793,k,2)
 text(874,542,'04 C     暖炉号     /     北侧登机梯',19,BLUE)
 x=1216;k=21.15;y=772
 for f,c,w in [('rib','#728c95',.92),('liner',WHITE,1.21)]:trace(f,(866,550,1470,803),k,x,y,c,w)
 rule(882,y,1462,y,GOLD,1.41)
 label(x-10.9*k,y-12,922,646,'舱门','11 级踏步')
 scale(1398,790,k,2)
 text(876,813,'上部折翼在图外',13,SUB)
 sheet('IV-Upper')
if __name__=='__main__':
 nave()
 if (Root/'liner.npz').is_file():chamber()
