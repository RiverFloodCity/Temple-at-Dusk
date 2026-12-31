"""Paired views in the school. The upper boom keeps the blades on the shadow side."""
from lib.craft import *
def sunline(o,v):
 path=np.array([(7.283,-7.036,4.446,1.716,-.334,.857,23.519,9.152),
                (5.844,-8.241,2.456,1.111,-.416,1.298,23.78,8.525),
                (3.88,-8.874,1.42,.546,-.39,1.49,24.27,8.155)])
 if 'pivot' in v:
  path=np.array([(7.291,-6.983,4.528,1.685,-.302,.97,23.6,9.132),
                 (5.532,-7.823,2.443,1.013,-.441,1.218,22.859,8.227),
                 (3.548,-7.979,1.371,.573,-.394,1.441,22.6,7.393)])
 a,b,c=path
 keys=[]
 for j in range(sc().frame_end):
  t=j/(sc().frame_end-1)
  u=.31*t+.69*t*t*(3.-2.*t)
  p=(a*(2.*u-1.)*(u-1.)+b*(4.*u)*(1.-u)+c*u*(2.*u-1.))
  keys.append((t,tuple(p[:3]),tuple(p[3:6]),float(p[7]),float(p[6])))
 travel(o,keys,True)


def marks(g,h,seats):
 # Arcs are true inserts. Trim them to the amber compass and the red rim.
 for who,x,y,a,tone in seats:
  a=rad(a)
  c,s=cos(a),sin(a)
  d=hypot(x,y)
  outer=min(1.382,6.277-d)
  def allowed(px,py,pad):
   r=hypot(x+c*px-s*py,y+s*px+c*py)
   return r>.752+pad and r<6.358-pad
  with g.xf((x,y,.00132),a):
   for r,w,trim,m in [(outer-.031,.011,.073,h.russet),(outer,.016,.117,h.umber),(outer*.746,.009,.247,h.russet)]:
    for j in range(4):
     step=(pi/2.-2*trim)/44
     begin=None
     for k in range(45):
      b=pi*j/2+trim+k*step
      ok=k<44 and allowed((r+w*.5)*cos(b+.5*step),(r+w*.5)*sin(b+.5*step),.038)
      if begin is None and ok:begin=k
      if not ok and begin is not None:
       if k-begin>=2:
        start=pi*j/2+trim+begin*step
        g.band((0,0,-.00034),r,r+w,.0013,m,k-begin,False,start,step*(k-begin))
        if r==outer:
         for alpha in (start-.014,b+.014):
          g.cyl(((r+w*.5)*cos(alpha),(r+w*.5)*sin(alpha),-.00025),.0138,.00139,h.brass,12,False)
       begin=None
   for i in range(4):
    u=pi*i*.5
    with g.xf(r=u):
     if allowed(sin(u)*outer,-cos(u)*outer,.161):
      g.extrude([(0,-outer-.068),(.047,-outer+.014),(0,-outer+.15),(-.047,-outer+.014)],-.001,.00145,h.umber,'XY')
      g.cyl((0,-outer+.026,.00024),.018,.0007,h.brass,12)
     dd=outer*.615
     if allowed(-sin(u)*dd,cos(u)*dd,.126):
      g.block((0,dd,.000048),(.183,.014,.00062),h.umber)
      g.block((0,dd,.0001),(.014,.139,.00058),h.umber)
      g.cyl((0,dd,.00031),.014,.00038,h.brass,12,False)
   # A pair of stepped toe alignments in the shadow of the heel.
   for sign in (-1,1):
    for j in range(3):
     long=.131-.033*j
     g.block((sign*(.274+.044*j),sign*.093,-.00017),(.012,long,.00122),h.russet)

