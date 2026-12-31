"""Survey sheets, in metres. +Y geographic north. No external web fonts."""
from ledger import *
from math import *
F=DOC/'Drawings'
F.mkdir(exist_ok=True)
WHITE='#ebe4d4';GOLD='#e2b476';BLUE='#8ebac8';GRID='#384450';SUB='#a1afba';BG='#0f1822';INK='#202f3b'
def add(s):lines.append(s)
def text(x,y,t,h=18,c=WHITE,j='start',sp=0):
 add(f'<text x="{x:.2f}" y="{y:.2f}" fill="{c}" font-size="{h}" text-anchor="{j}" letter-spacing="{sp}">{t}</text>')
def path(coords,c=SUB,w=1.25,closed=False,fill='none',dash=''):
 cmd='M'+' L'.join('%.2f %.2f'%(p[0],p[1]) for p in coords)
 if closed:cmd+='Z'
 add(f'<path d="{cmd}" fill="{fill}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round" '+(f'stroke-dasharray="{dash}"' if dash else '')+'/>')
def rule(x,y,a,b,c=GRID,w=1,d=''):path([(x,y),(a,b)],c,w,dash=d)
def rect(x,y,w,h,c=SUB,t=1,f='none'):
 path([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],c,t,True,f)
def ring(x,y,r,c=SUB,w=1,f='none'):
 add(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" stroke="{c}" stroke-width="{w}" fill="{f}"/>')
def label(x,y,x1,y1,name,detail='',left=False,color=GOLD):
 n=max(sum(9 if ord(i)<128 else 17 for i in name),sum(8 if ord(i)<128 else 15 for i in detail))
 rect(x1-(n+4 if left else 4),y1-15,n+8,49 if detail else 25,BG,0,BG)
 ring(x,y,3.15,color,1,color)
 dir=-1 if left else 1
 path([(x,y),(x+(x1-x)*.55,y1),(x1-7*dir,y1)],color,1)
 text(x1,y1+5,name,17,color,'end' if left else 'start')
 if detail:text(x1,y1+28,detail,14,SUB,'end' if left else 'start')
def dim(x,x1,y,t,fg=SUB):
 rule(x,y,x1,y,fg)
 for p in (x,x1):rule(p-4.5,y+5,p+4.5,y-5,fg,1.5)
 r0=len(t)*5.1
 rect((x+x1)/2-r0-2,y-25,2*r0+4,19,BG,0,BG)
 text((x+x1)/2,y-9,t,15,fg,'middle',1)
def init(k,title,code,note):
 global lines
 lines=[]
 add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1560 980" width="1560" height="980" role="img"><title>{title}</title>')
 add('<defs><pattern id="graph" patternUnits="userSpaceOnUse" width="36" height="36"><path d="M0 36V0H36" fill="none" stroke="#24333e" stroke-width=".65"/></pattern><pattern id="cut" patternUnits="userSpaceOnUse" width="6" height="6"><path d="M0 6L6 0" fill="none" stroke="#526672" stroke-width="1"/></pattern></defs>')
 add('<style>text{font-family:"Noto Sans CJK SC","Microsoft YaHei",sans-serif;font-weight:400;font-variant-numeric:tabular-nums}</style>')
 rect(0,0,1560,980,BG,0,BG);rect(38,38,1484,904,GRID)
 text(72,83,'塔影将暮',26,WHITE,'start',6);text(253,83,title,23,GOLD,'start',3)
 text(1486,82,code+'    /    '+k,17,BLUE,'end',3)
 rect(66,115,1428,710,GRID,.9,'url(#graph)')
 text(73,871,note,17,SUB);rule(72,894,1486,894)
 text(73,925,'TEMPLE  AT  DUSK      /      CORUSCANT     ·     THE  JEDI  TEMPLE',14,BLUE,'start',2)
 text(1487,925,'镜头工程测绘     /     单位 m     /     示意图',15,GOLD,'end',1)
def scale(x,y,k,n=100):
 for j in range(4):rect(x+j*n*k*.25,y-5,n*k*.25,5,BLUE,1,BLUE if j%2==0 else BG)
 text(x,y+20,'0',14,BLUE,'middle')
 text(x+k*n,y+20,str(n)+' m',14,BLUE,'middle')
def sheet(n):
 add('</svg>')
 (F/(n+'.svg')).write_text('\n'.join(lines))
def temple():
 init('01','圣殿总图','THE  PRECINCT','以中央塔轴为平面原点。平面叠列各层拍摄位置，立面沿南北向投影，后排双塔与前排重合。标高相对工程基准，未画出地下城市。')
 rule(793,115,793,825)
 text(96,156,'01 A      总平面',19,BLUE);text(826,156,'01 B      北立面',19,BLUE)
 k=.3775;xo=426;yo=476
 def xy(x,y):return (xo+x*k,yo-y*k)
 def square(s,col,c):
  x,y=xy(-s/2,s/2);rect(x,y,s*k,s*k,c,1.35,col)
 for n,f,c in [(1196,INK,SUB),(1160,'none',GRID),(986,'#243543',BLUE),(697,BG,SUB),(665,'none',GRID)]:square(n,f,c)
 for s in (-1,1):
  for t in (-1,1):
   rule(*xy(s*493,t*493),*xy(s*348.5,t*348.5),BLUE)
   for j in range(10):
    w=148+j*33
    rule(*xy(s*w,t*485),*xy(s*w*.708,t*354),GRID)
    rule(*xy(s*485,t*w),*xy(s*354,t*w*.708),GRID)
 for i in range(-11,12):
  a=27.58*i
  for s in (-1,1):
   rule(*xy(317*s,a),*xy(0,a),GRID,.6)
   rule(*xy(a,317*s),*xy(a,0),GRID,.6)
 for x,y in [(0,0),(-147,-147),(147,-147),(-147,147),(147,147)]:
  for r in [58 if x else 82,39 if x else 62,18.7 if x else 31.2,13.7 if x else 18.8]:
   ring(*xy(x,y),k*r,GOLD if not x or (x,y)==(147,-147) else SUB,1.32,INK)
 for x,y in [(0,793),(-793,0),(793,0),(0,-793)]:
  ray=atan2(y,x)
  for sign in (-1,1):
   dx,dy=sin(ray)*sign*20,cos(ray)*sign*20
   rule(*xy(x*.75+dx,y*.75+dy),*xy(x*.923+dx,y*.923+dy),SUB)
  for r in (95,88,70,40,6):ring(*xy(x,y),k*r,BLUE,1,INK)
 for x in (-156.15,178.26):
  rect(*xy(x-41,383),82*k,41*k,BLUE,1,INK)
 pts=[(-37.74,767.338),(0,729),(0,568),(0,479.675),(-90.37,479.675),(-129.85,479.675)]
 path([xy(x,y) for x,y in pts],GOLD,2.6)
 path([xy(-97,0),xy(-73.05,.821)],BLUE,3.4)
 rule(426,129,426,817,SUB,.9,'3 6')
 label(*xy(0,793),513,170,'返航平台','S24 · S21')
 label(*xy(0,568),312,214,'北门  +102.75','S03 – S04',True)
 label(*xy(0,501),545,229,'高厅  /  西支廊','S05 – S06')
 label(*xy(-90.37,479.675),239,277,'档案馆','S07 – S09',True)
 label(*xy(-156.15,354.48),212,377,'静室','S14',True)
 label(*xy(178.26,356.75),593,335,'接待廊','S26 · S19 – S21')
 label(*xy(-96.,0),308,529,'训练厅  /  树庭','S10 – S13 · S25',True)
 label(*xy(0,0),560,455,'中央塔','X 0    Y 0')
 label(*xy(147,-147),568,627,'东南议事塔','S23 · S15 – S18')
 path([(125,224),(133,185),(141,224),(133,215)],BLUE,1,True,BLUE)
 text(133,177,'N',15,BLUE,'middle')
 scale(190,742,k,200)
 text(426,781,'南',13,SUB,'middle')
 # projected north elevation, columns and rings drawn schematically
 k=.457;xo=1147;yo=715
 def x(n):return xo+k*n
 def z(n):return yo-k*n
 def body(seq,fill=INK,centre=0):
  outline=[(x(centre+r),z(y)) for r,y in seq]+[(x(centre-r),z(y)) for r,y in seq[::-1]]
  path(outline,SUB,1.45,True,fill)
 body([(598,0),(598,27.5),(565.5,35),(522,121),(528,123),(522,130)])
 for i in range(-28,29):
  X=x(20*i);rect(X-2,z(26),4,26*k-1,GRID,.75,BG)
 body([(493,128),(348.5,404),(348.5,441.7)],'#20333e')
 for i in range(-24,25):rule(x(i*19.35),z(128),x(i*13.74),z(404),GRID,1.32)
 for n in (139,166,243,341,404,411,432,440):
  b=348.5+144.5*max(0,(404-n)/276)
  rule(x(-b),z(n),x(b),z(n),BLUE,.95)
 for n in (-147,0,147):
  main=n==0
  pts=[(64,441.7),(40,453),(31.2,460),(18.8,756),(21,761),(17,791),(8,811),(1,826.5)] if main else [(39,441.7),(25,453),(18.7,460),(13.7,622),(16,630),(13,646),(9,654),(1,660)]
  body(pts,'#162631',n)
  for i in (-1,0,1):rule(x(n+i*pts[2][0]*.61),z(455),x(n+i*pts[3][0]*.61),z(pts[3][1]),GOLD,.86)
  for h in (480,512,558,603,635,697,750,775):
   if not main and h>635:continue
   r=16 if not main else 30-(h-450)*.034
   rule(x(n-r),z(h),x(n+r),z(h),BLUE,1)
 body([(81,101),(67,137),(45,193),(42,286),(26,322)],'url(#cut)')
 rect(x(-24),z(197),48*k,95*k,GOLD,1.2,BG)
 for side in (-1,1):
  for p in (99,128,162):rule(x(p*side),z(126),x((p*.798)*side),z(308),SUB,2.32)
 label(x(0),z(826.5),1268,267,'+826.50','中心塔标灯')
 label(x(147),z(646.23),1322,376,'+646.23','议事厅地坪')
 label(x(-251),z(441.7),984,442,'+441.70','上层台面',True)
 label(x(0),z(102.75),1049,613,'+102.75','北门地坪',True)
 dim(x(-348.5),x(348.5),z(441.7)-17,'697',BLUE)
 dim(x(-598),x(598),754,'1 196')
 text(825,797,'S01     西侧天际线           S02     上层斜墙           S22     蓝调时刻',15,SUB,'start',1)
 sheet('I-Temple')


def insides():
 init('02','由北门到议事塔','INTERIORS','左图沿通行轴标注高厅与档案馆的关系。右图为独立的议事塔层，座次从北偏西 15° 起，逆时针计数。两图各用自己的比例尺。')
 rule(891,115,891,825)
 text(96,156,'02 A      高厅与西侧档案馆     /     +102.75',19,BLUE)
 text(924,156,'02 B      东南议事塔     /     +646.23',19,BLUE)
 k=4.13;ox=695;oy=239
 def pt(x,y):return ox-k*x,oy+k*y
 def block(x,y,w,h,c=GRID,f=BG,t=1):
  a,b=pt(x+.5*w,y-.5*h);rect(a,b,w*k,h*k,c,t,f)
 def edge(x1,y1,x2,y2,c=GRID,w=1):rule(*pt(x1,y1),*pt(x2,y2),c,w)
 block(0,60.25,55.432,113,BLUE,INK,1.44)
 for i in (-1,1):
  block(i*15.61,61.2,9.944,106.8,SUB,BG)
  for a in range(10):
   y=8.225+(a+.5)*10.68
   block(i*24.16,y,5.73,9.63,GRID,BG)
  for x in (8.66,9.24,10.488,20.976,22.149):edge(i*x,8.225,i*x,115.025,SUB)
 for j in range(11):
  y=8.225+10.68*j
  for i in (-1,1):
   for x in [10.488,20.976]:
    block(x*i,y,3.1,3.1,BLUE,'url(#cut)')
    ring(*pt(x*i,y),4.1,BLUE,.9,BG)
  if j:edge(-8.66,y,8.66,y)
  if j in (0,7,8,10):text(820,pt(0,y)[1]+5,f'{y:.3f}',13,SUB)
 # Threshold, landings and two door jambs
 for i in (-1,1):block(12*i,1.9,9.8,6.7,SUB,'url(#cut)')
 for j in range(32):
  f=-(.456*j+1.655*(j//11)+.5)
  edge(-8.7,f,8.7,f,SUB,.8)
 edge(0,-19,0,8,GOLD,1.9)
 text(695,151,'N',15,WHITE,'middle')
 label(*pt(11,0),535,200,'北门  /  32 级','两处平台  ·  高差 4.65',True)
 label(*pt(10.488,40.265),532,369,'柱心距 20.976','纵向开间 10.68',True)
 for y in (22,55,88.325):ring(*pt(0,y),k*5.2,SUB)
 block(33.84,88.325,34.1,8.8,BLUE,INK)
 X=90.37;Y=88.325
 for j in range(4):
  dx,dy=cos(j*pi/2),sin(j*pi/2)
  def q(a,b):return pt(X+a*dx-b*dy,Y+a*dy+b*dx)
  path([q(a,b) for a,b in ((12.5,-5.2),(39.48,-5.2),(39.48,5.2),(12.5,5.2))],BLUE,1.35,True,INK)
  for m in range(6):
   a=12.6+m*4.48
   for side in (-1,1):
    path([q(a+.14,side*5.18),q(a+4.34,side*5.18),q(a+4.34,side*4.13),q(a+.14,side*4.13)],BLUE,.73,True,'#3c5c6f')
    ring(*q(a,side*4.16),1.66,WHITE,.75,INK)
 r=12.6/cos(pi/8)
 path([pt(X+r*cos((i+.5)*pi/4),Y+r*sin((i+.5)*pi/4)) for i in range(8)],BLUE,1.34,True,INK)
 for r in (10.7,7.13,3.71,1.88):ring(*pt(X,Y),r*k,BLUE)
 for i in range(8):ring(*pt(X+11.77*cos(i*pi/4+pi/8),Y+11.77*sin(i*pi/4+pi/8)),2.4,GOLD,1.3)
 path([pt(0,1),pt(0,83.5),pt(.7,86.4),pt(4.,88.325),pt(129.85,88.325)],GOLD,2.3)
 for a,b in ((0,1),(0,83.5),(44.4,88.325),(90.37,88.325),(129.85,88.325)):ring(*pt(a,b),4.25,GOLD,1.4,BG)
 label(*pt(43,88.325),437,531,'转入西廊','距北门 88.325',True)
 label(*pt(X,Y),237,480,'八角内廊','内切半径 12.60',True)
 label(*pt(X+39.48,Y),123,707,'限制区门','藏架开间 4.48')
 label(*pt(68,Y+4.9),482,722,'藏卷廊','廊宽 10.40')
 scale(738,772,k,20)
 text(285,802,'北门至档案馆中线     /     88.325 + 90.37',15,SUB,'start',1)
 k=26.;cx=1191;cy=442
 def ray(i,r):return cx-sin(i)*k*r,cy-cos(i)*k*r
 path([ray(pi*(i+.5)/6,8.878/cos(pi/12)) for i in range(12)],BLUE,2,True,INK)
 for r in (8.446,7.73,6.33,5.58,4.72,3.82,2.551,1.591,.92,.379):
  ring(cx,cy,r*k,GOLD if r in (4.72,1.591) else SUB,.87)
 for i in range(12):
  a=pi*(i+.5)/6
  path([ray(a,8.96),ray(a,7.86)],BLUE,8)
  path([ray(a,1.61),ray(a,3.77)],SUB,1)
  path([ray(a-pi/12,1.59),ray(a,.44),ray(a+pi/12,1.59)],GOLD,1.5)
  path([ray(a-.111,5.314),ray(a+.111,5.314),ray(a+.126,4.29),ray(a-.126,4.29)],GOLD,1.5,True,BG)
  ring(*ray(a,4.72),7.4,GOLD,1.4,BG)
  x,y=ray(a,6.88);text(x,y+5,'%02d'%(i+1),15,WHITE,'middle')
 ring(cx,cy,3,GOLD,2,GOLD)
 dim(cx-8.89*k,cx+8.89*k,721,'17.78',BLUE)
 rect(cx-31,cy+7.118*k,62,51,BLUE,1.2,INK)
 path([(cx,cy+242),(cx,cy+148),(cx-6,cy+157),(cx,cy+148),(cx+6,cy+157)],GOLD,2)
 text(927,762,'座圈半径   4.72 m',17,WHITE)
 text(927,794,'门线   Y −7.118 m',17,SUB)
 scale(1349,779,k,4)
 sheet('II-Interior')
if __name__=='__main__':temple();insides()
