"""The Chief Librarian. Four joined pieces of bookcloth and the two ebony pins.
The two face stoles cross the crown of each shoulder and continue to the back.
"""
from atelier.cutter import *
def pins(a,g):
 ebony=mat('Ebony • turned','#382823',.413,.036)
 old=mat('Pins • old brass','#c99c5f',.365,.734)
 for s in (-1,1):
  lo=V((-.024*s,.033,.0005+.004*s))
  hi=V((.036*s,-.039,.041+.004*s))
  t=(hi-lo)
  with g.xf(lo,t.to_track_quat('Z','Y')):
   h=t.length
   g.lathe((0,0,0),[(.00039,0),(.0014,.007),(.0021,h-.024),(.0024,h-.0225),(.0024,h-.0207),(.0021,h-.0195),(.0027,h-.005),(.0037,h-.0041),(.0035,h-.0012),(.0023,h)],[ebony,ebony,ebony,old,ebony,ebony,old,ebony,ebony],16)
   g.oval((0,0,h),(.0023,.0023,.00077),old)
def habit(a):
 dress(a,'archive');a.style['tailored_shell']=True
 # indigo collar, raw tussah coat, heavier lavender underskirt
 salver(a,'Curator',('c29766','302536','a77b50','e5bf83','bd9464'),('linen','silk','silk','braid','linen'))
 a.skirt=fabric('52445a','linen')
 a.frill=fabric('443446','silk')
 a.tab=decorated('Archives • copper couching','dfb77f','795334','Nacre.png',.247)
 a.bodice=B=Bodice(a)
 for si,S in SIDES:
  sleever(a,S,si)
  trousers(a,S,si)
 kaftan(a,B)
 skirt(a,B)
 sash(a,B)
 keys(a,B)
def kaftan(a,B):
 H=a.H
 # Slight sheen along the two wide V-shaped lapels. The neck above them is dark.
 collar=fabric('d2aa78','silk')
 for si in (-1,1):
  N=23;rows=[];weights=[]
  for z,c,r in spline([(B.mid-.012,-.066,.021),(B.mid+.03,-.051,.022),(.679+B.d,-.029,.021),(.747+B.d,.003,.019),(.809+B.d,.038,.017),(.832+B.d,.044,.0165),(.849+B.d,.041,.015),(.855+B.d,.039,.014)],8):
   row=[]
   for j in range(N):
    u=j/(N-1)
    x=si*(c+r*(2*u-1))
    h=.0041+.00486*(si>0)+.00086*sin(z*89+u*3)+.00076*sin(u*6+z*7)+.0016*math.exp(-((u-.116)/.091)**2)
    p=B.front(x,z,h)
    if z>B.top-.041:
     # Turn behind the neck with the lapel rather than cutting it off.
     f=step(z,B.top-.041,B.top-.0049)
     p=p.lerp(V((si*(.035+.018*u),B.cy-.036+.028*u,B.top-.0052-.0068*u))*H,f)
     p.y-=H*.0075*sin(pi*f)
    row.append(p)
   rows.append(row);weights.extend([B.weight(z)]*N)
  end=rows[-1]
  for k in range(1,18):
   t=k/17;angle=t*pi*.5
   row=[]
   for j in range(N):
    u=j/(N-1)
    rr=.035+.018*u
    angle2=atan2(-.036+.028*u,rr)
    angle=lerp(angle2,pi*.5,t)
    rr=max(.0442+.0142*u,hypot(.036-.028*u,rr))
    p=V((si*rr*cos(angle),B.cy+rr*sin(angle),B.top-.0052-.0068*u+.009*sin(t*pi*.65)))*H
    row.append(p)
   rows.append(row);weights.extend([{'Chest':1}]*N)
  surfaceloft(a,'Ochre • silken cross-over',rows,[collar,a.trim],weights=weights,thick=.0033,rev=si<0,sections=lambda i,j:int(j==0))
  # Full-width folded tabard with four beveled edges.
  N=27;rows=[];weights=[]
  def coords(z,u,back=False):
   f=sat((z-B.mid)/(.811+B.d-B.mid))
   x=.008+.036*f+.0047*sin(pi*f)
   x+=u*(.071-.013*sin(f*pi)-.006*f)
   if back:x+=.0012-.0012*f
   # ease outwards from the shoulder point
   cap=step(z,B.top-.101,B.top-.045)
   h=.0136+.0013*cos(8*u+z*14.7)+.0013*sin(16.52*u-15*z)+.0013*cos(64*z+u*5.7)
   h+=.00159*math.exp(-((u-.054)/.072)**2)+.00139*math.exp(-((u-.927)/.069)**2)
   if back:h-=.0041
   h+=.00634*step(z,B.top-.126,B.top-.056)*step(u,.14,.79)
   k=x/min(1.,B.section(z)[0])
   angle=asin(min(.966,k))
   p=B.point((pi-angle if back else angle)*si,z,h)
   adjust=step(u,.441,1.)*cap
   target=H*V(((x+.014)*si,(.0477 if back else -.0723)+.012*(u-.834)**2,z))
   p=p.lerp(target,adjust)
   grab=step(z,B.top-.196,B.top-.054)*step(abs(p.x)/H,.055,.09)
   p.y=lerp(p.y,(max(p.y/H,.0512+.004*cos(u*4+z*5.91)) if back else min(p.y/H,-.0803+.006*cos(4.*u+z*9.11)))*H,grab)
   p.x-=si*.009*H*step(z,B.top-.099,B.top-.172)*step(u,.45,1.)*step(z,B.mid-.03,B.mid+.067)
   return p
  z_high=B.top-.049
  for z in np.linspace(B.mid-.007,z_high,43):
   rows.append([coords(z,j/(N-1)) for j in range(N)]);weights.extend([B.weight(z)]*N)
  last=rows[-1]
  if a.lod<2:
   from atelier.ease import fit,front_a
   zcuts=np.array([r[-1].z/H for r in rows])
   edges=np.array([abs(r[-1].x)/H for r in rows])
   front=np.array([r[-1].y/H for r in rows])
   J='L' if si==1 else 'R'
   sleeve=next(o for o in a.co.objects if o.name.startswith(a.name+' • Draped sleeve '+J))
   fit(a,sleeve,si,(zcuts,edges,front),front_a)
  for i in range(1,22):
   t=i/21;u=t*pi;row=[]
   for j in range(N):
    r=j/(N-1)
    br=coords(z_high,r,True)
    p=last[j].lerp(br,.5-.5*cos(u))
    p.z+=H*sin(u)*(.042-.0067*r+.00215*cos(8.617*r-2.35*u)+.00131*sin(6*u))
    p.x+=H*si*sin(u)*(.0042+.0027*r)
    row.append(p)
   rows.append(row);weights.extend([{'Chest':1.}]*N)
  for z in np.linspace(z_high,B.mid-.007,35)[1:]:
   rows.append([coords(z,j/(N-1),True) for j in range(N)]);weights.extend([B.weight(z)]*N)
  # Cushion beneath the double-woven edge. The flange is hand-bound.
  filler=[]
  for k,row in enumerate(rows[31:79]):
   angle=min(pi,max(0,(k+11-22)*pi/21.))
   rr=[]
   for j in range(1,N):
    p=row[j]/H
    w=j/(N-1)
    tw=.0021*sin(19*w+2*angle)+.0013*cos(41*w+angle)
    p.x-=si*(.0041+.0051*step(w,.78,1))
    p.y+=cos(angle)*(.017+tw)
    p.z-=(.011+.0022*cos(w*4))*sin(angle)
    rr.append(p*H)
   filler.append(rr)
  surfaceloft(a,'Overcast • padded sleeve head',filler,a.coat,bone='Chest',thick=.016,rev=si<0)
  lay(a,'Brocade • double return',rows,[a.tab,collar],weights,rev=si<0,gauge=.0056,delta=.41*si,sections=lambda i,j:int(j in (0,N-2)))
def skirt(a,B):
 top=B.mid+.016;H=a.H
 def form(t,z,layer):
  d=top-z
  f=sat(d/.579);e=step(d,.009,.128)
  r=.087+.120*(1-(1.-f)**1.452)+.012*e
  ry=.073+.112*(1-(1.-f)**1.423)+.011*e
  yaw=t+.026*cos(3.2*t+9*z)+.068*f*cos(2*t+1.56)+.012*sin(11*t-z*5)
  # Broad flutes gather into many short fluted darts at the waistband
  wave=.516*sin(16*yaw+2*z)+.278*cos(23*yaw-8.1*z)+.229*sin(38*yaw+1.311)+.124*sin(49*yaw-9*z)
  k=wave*(.0024+.0111*e+.0061*f)
  k+=.0016*cos(t*12+68*z)*e+.0015*sin(89*z+theta(t))*math.exp(-8.*d)
  k+=layer*(.0058+.0016*e)
  if layer>1:k+=.0021*step(d,.022,.136)*(.5+.5*sin(5*yaw-2*z))
  p=V(((r+k)*sin(t),-.009-.0055*sin(z*pi)-(ry+k)*cos(t),z))*H
  return p,foldweight(z,top,t)
 def theta(t):return t*2.+3*sin(t*3-1.17)
 for k,end,m,name in [(0,.012,a.frill,'Pleats • crease underneath'),(1,.039,a.skirt,'Storm silk • heavy violet'),(2,.484,a.coat,'Ochre • peplum')]:
  N=168 if a.lod<2 else 82
  n=19 if k==2 else 50
  rows=[];weights=[]
  for i in range(n):
   u=(i/(n-1))*.939 if i<n-4 else 1-((n-i-1)*(.002 if k<2 else .0019)/(top-end))
   row=[]
   for j in range(N):
    t=j*tau/N
    z=lerp(top,end,u)+u*(.0026*sin(3*t+1.137)+.0028*cos(8*t+1.71)+.00094*sin(12*t)+.00081*cos(21*t-1))
    p,w=form(t,z,k)
    row.append(p);weights.append(w)
   rows.append(row)
  surfaceloft(a,name,rows,[m,a.trim if k==2 else a.frill],weights=weights,wrap=True,rev=True,thick=.0033,sections=lambda i,j:int(i==n-3))
 # Brocaded tongues widen up to the hip and end just above the ankle.
 for si in (-1,1):
  rows=[];weights=[];N=28
  for i in range(71):
   t=i/70;row=[]
   for j in range(N):
    u=j/(N-1)
    z=lerp(top-.006,.187+.036*u,t)+.00234*sin(u*4.1)*t*t
    x=.0031+.0039*t+.0037*sin(4.31*t+u*.7)*t+u*(.071+.00821*t)
    d=(top-z)/.579
    angle=si*asin(x/(.1+.12*(1.-(1.-d)**1.452)))
    p,w=form(angle,z,2.9)
    # The stiff facing travels smoothly over the flutes
    press=step(t,.183,.35)
    xp=H*si*x
    yp=-H*((.108+.112*(1.-(1.-d)**1.423))*cos(angle)+.016+.006*sin(pi*z)+.0031*sin(6*t+7*u))
    p.x=lerp(p.x,xp,press)
    p.y=lerp(p.y,yp,press)
    p.y+=.0118*H*step(t,.166,.021)
    p.y-=H*(.0027+.00201*cos(20.*u+7*t)+.0021*cos(34*t+u*2))
    row.append(p);weights.append(w)
   rows.append(row)
  lay(a,'Brocade • pointed stole',rows,[a.tab,a.trim],weights,rev=si>0,gauge=.0048,delta=si*.221,sections=lambda i,j:int(j in (0,N-2) or i==69))
def sash(a,B):
 H=a.H;cols=132;rows=[];w=[]
 for i in range(24):
  z=B.mid-.032+.075*i/23
  row=[]
  for j in range(cols):
   t=pi+j*tau/cols
   front=step(cos(t),-.12,.76)
   h=.0032*front+.0014*sin(8*t+11*z)+.00171*cos(132*z+3*t)
   h+=.0024*cos(2*pi*i/23)
   x=.1+h+.0047*step(z,B.mid+.01,B.mid-.032);y=.0837+.006*front+h+.0029*step(z,B.mid+.008,B.mid-.032)
   row.append(V((x*sin(t),-.013-y*cos(t),z+.00166*sin(3*t+1.12)))*H)
   w.append(B.weight(z))
  rows.append(row)
 # Fold the top edge of the band around the shirt.
 for j in range(cols):
  t=pi+j*tau/cols
  front=step(cos(t),-.12,.76)
  g=abs(sin(t))
  for i in range(len(rows)):
   p=rows[i][j]/H
   p.x*=1.-.114*step(i,10,23)*step(g,.63,.984)
   p.y-=.0097*step(cos(t),.18,.996)*step(i,19,4)
   p.y-=.0097*step(i,7,23)*step(-cos(t),-.12,.92)
   p.y-=.0082*step(i,7,22)*step(cos(t),.33,.87)
   rows[i][j]=p*H
 envelope(a,rows,B)
 lay(a,'Brocade • wide waist',rows,[a.tab,a.trim],w,wrap=True,sideways=True,gauge=.005,sections=lambda i,j:int(i in (0,22)))
def envelope(a,rows,B):
 """Measure the outermost layer at the waist, maintaining the warp across folds."""
 from mathutils.bvhtree import BVHTree
 shapes=[];H=a.H
 for o in a.co.objects:
  if not any(t in o.name for t in ('Undertunic','Brocade','peplum','silken cross-over','Pleats •','Storm silk')):continue
  # Use the unposed pattern in the actor frame
  vv=[v.co[:] for v in o.data.vertices]
  fs=[tuple(p.vertices) for p in o.data.polygons if abs(vv[p.vertices[0]][2]-H*B.mid)<.071*H]
  if fs:shapes.append(BVHTree.FromPolygons(vv,fs))
 r=np.zeros((len(rows),len(rows[0])))
 centre=V((0,-.013*H,0.))
 for i,row in enumerate(rows):
  for j,p in enumerate(row):
   o=centre+Z*p.z
   v=(p-o).normalized()
   radius=.175
   for sheet in shapes:
    _,_,_,d=sheet.ray_cast(o+v*radius*H,-v,radius*H)
    if d is not None:r[i,j]=max(r[i,j],radius-d/H)
 # Smooth the radius of the sheet under tension, reserving the tails for turns.
 edge=r.copy()
 for k in range(7):
  edge=(np.roll(edge,1,1)+np.roll(edge,-1,1)+np.r_[edge[0:1],edge[:-1]]+np.r_[edge[1:],edge[-1:]])*.25
  if k<5:edge=np.maximum(r,edge)
 for i,row in enumerate(rows):
  for j,p in enumerate(row):
   c=centre+Z*p.z
   v=(p-c).normalized()
   margin=.00315+.00119*cos(i*2*pi/23)+.00066*cos(14*j/len(row)*tau+.74*i)
   t=.752+.225*step(i,14,21)
   radius=max(.081,edge[i,j]) if abs(v.x)>.8 else edge[i,j]
   d=lerp((p-c).length/H,max(.067,radius)+margin,t)
   d-=.0045*step(i,21,23)
   row[j]=c+v*d*H
def keys(a,B):
 H=a.H;z=B.mid
 g=a.group('Scrip • cord and book keys',.00026)
 ox=surface('Scrip • knotted leather','#574438',.526,.0,'brown_leather',.081,.38,.0008)
 with g.xf(V((.126,-.058,z-.021))*H,(.051,-.246,.81),H):
  for x in [-.021,.016]:
   g.hoop((x,.009,.021),.0117,.00183,a.gold,24,7)
   g.rod((x,.009,.021),(x,.038,.028),.003,ox)
  rows=[]
  for j,(dz,r) in enumerate([(-.092,.007),(-.089,.021),(-.082,.031),(-.072,.035),(-.052,.036),(-.034,.032),(-.016,.022),(-.009,.017),(-.006,.017),(0,.022),(.007,.024)]):
   rows.append([((r+.0032*sin(9*t+j*.27))*sin(t),-.73*(r+.0044*cos(11*t))*cos(t),dz+.0012*cos(4*t+j)) for t in np.arange(54)*tau/54])
  g.rows(rows,ox,cap=True,sm=True)
  for h in (0,.0021,.0039):
   g.hoop((0,0,-.009+h),.018,.0018,a.strap if h else a.gold,29,7)
  for k in range(3):
   with g.xf((.021+.006*k,-.004*k,.013-.002*k),(.08*k,-.162-.11*k,.46*k)):
    g.rod((0,0,0),(0,0,-.061),.00185,ox)
    g.lathe((0,0,-.06),[(.0017,-.051),(.0038,-.049),(.0039,-.023),(.0054,-.022),(.0053,-.017),(.003,-.015),(.002,0)],a.silver if k==2 else a.black,16)
    g.hoop((0,0,-.083),.0046,.00103,a.gold,14,6)
 applied(a,g,'Base')
 g=a.group('Hanger • chape')
 with g.xf(V((.114,.027,z-.023))*H,(.473,-.331,.43),H):
  g.rounded((-.001,0,.017),(.036,.026,.037),.007,ox)
  g.band((.009,0,-.006),.0111,.0158,.0073,a.gold,33)
  g.cyl((.009,0,.001),.0111,.008,a.black,33)
 applied(a,g,'Base')
 blade(a,(.473,-.331,.43),V((.149,.05,z-.084))*H,.88)

def index_action(a,q,f,tilt,latch):
 """Let go before turning to face the reader."""
 ar=q['arms'];left=ar['L'];right=ar['R']
 level=step(f,39,51)
 # standing change; retain the latch position in the panel coordinate system
 left['at']+=qq(Z,-a.yaw)@(M.Rotation(tilt,3,'X')@V((-.00089,.00188,.00682)))*(1.-level)
 shift=step(f,50,75)
 left['at']+=V((.114,.097,.012))*shift
 left['pole']=V(left['pole'])+V((.494,-.08,.086))*step(f,36,70)
 # More room through the armscye. Keep the hand and wrist anchored.
 early=1-step(f,48,76)
 follow=step(f,18,54)*step(f,72,55)
 yaw=12.73*follow
 q['chest']=tuple(V(q['chest'])+V((-.62*follow,-.864*follow,yaw)))
 q['head']=tuple(V(q['head'])+V((.12*follow,.74*follow,-yaw)))
 right['pole']=V(right['pole']).lerp(V((-1.43,-.343,-.39)),early)+V((-.564,.266,-.208))*(1.-early)
 # Relax the wrist just after releasing the switch. Lead the elbow outwards.
 left['at']+=V((.018,-.048,.018))*step(f,55,65)
 left['pole']=V(left['pole'])+V((.765,-1.207,.081))*step(f,43,58)
 if f<61:right['at']-=qq(Z,-a.yaw)@(M.Rotation(tilt,3,'X')@V((.0,.0,.00037)))*(1-step(f,57,61))
 # Resolve the two sightlines again after the height change.
 p,y=q['gaze'];q['gaze']=(p+1.56+1.18*step(f,48,74),y)

 if 'followmark' in sc().get('Variant','').split('+'):
  # After his quick nod, track the student's turn for a few frames.
  h,r,z=q['head'];g,v=q['gaze']
  lead=step(f,79.,96.)
  q['head']=(h,r,z-3.28*lead-2.94*step(f,98.,115.))
  q['gaze']=(g,v-1.24*lead)
  q['express']['smile']+=.163*step(f,82.,97.)*step(f,121.,111.)
  q['express']['squint']+=.063*step(f,84.,106.)
 # Both wrists describe a shallow arc. Keep the plane of each elbow
 # away from the wrist direction as the forearm goes through the vertical.
 gesture(a,q,f)
def gesture(a,q,f):
 ar=q['arms'];frames={'R':55,'L':41}
 def record(S):
  arm=ar[S]
  return V(arm['at']),frame2(arm['thumb'],arm['fingers'])
 if not hasattr(a,'contact_pose'):a.contact_pose={}
 for S,start in frames.items():
  arm=ar[S]
  if S=='L':arm['pole']=(.977,.53,-.838)
  if f<=start:
   a.contact_pose[S]=record(S)
   continue
  original,ori=a.contact_pose[S]
  t=step(f,start,75 if S=='L' else 81)
  if S=='L':
   ease=step(f,start,71)
   y=step(f,42,70)
   wrist=V((.396,-.065,1.054))
   arm['at']=original.lerp(wrist,y)+V((.014,.056,.065))*sin(y*pi)
   arm['at']+=V((-.017,.032,-.076))*step(f,60,92)
   arm['at']+=V((.0,.014,.019))*step(f,50,61)*step(f,73,65)
   arm['at']+=V((.005,.011,.006))*step(f,94,119)
   arm['pole']=V((.977,.53,-.838)).lerp(V((.74,.96,-.731)),t)
   if 'bookmark' in sc().get('Variant','').split('+'):
    from cast.letter import return_sleeve
    return_sleeve(a,arm,f)
   release=step(f,start,73)
   a.solve(arms=ar,pelvis=q['pelvis'],chest=q['chest'])
   fore=(a.anchors[S]-a.anchors['Elbow.'+S]).normalized()
   target=frame2((-.37,-1,.212),V((.121,-.341,-.952)).lerp(fore,.433))
   r=ori.slerp(target,release)
   arm['rotation']=r@a.palms[S].inverted()
  else:
   # The index lifts first. Travel laterally before the last two fingers uncurl.
   v=step(f,55,80)
   end=step(f,104,131)
   dest=a.local((1.536+.201*end,-23.043-.184*end,1.341-.208*end))
   arm['at']=original.lerp(dest,v)+V((.026,-.116,.073))*sin(pi*v)+V((-.002,.0,.032))*sin(2.*pi*v)
   release=step(f,56,82)
   arm['pole']=V((-1.43,-.343,-.39)).lerp(V((-.521,.31,-1.1)),step(f,52,82))
   # palm plus thumb define a frame, rather than interpolating two nearly
   # opposite unit vectors independently through a singularity
   a.solve(arms=ar,pelvis=q['pelvis'],chest=q['chest'])
   fore=(a.anchors[S]-a.anchors['Elbow.'+S]).normalized()
   aim=V((-.899,.231,.143)).lerp(V((-.668,-.43,-.527)),end)
   target=frame2(V((.018,-.533,.826)).lerp(V((.24,-.527,.741)),end),fore.lerp(aim,.498-.122*end))
   turn=ori.slerp(target,release)
   # As the hand unrolls, redirect the palm a little along the forearm.
   follow=(turn@Y).rotation_difference(fore)
   arm['rotation']=Q().slerp(follow,.403*math.sin(pi*release))@turn@a.palms[S].inverted()


def receive(a,q,f,tilt,pad):
 """Seam at the cut to the inset. Start moving the left hand first."""
 from cast.motion import fingertip,blend3
 r=step(f,98,142);l=step(f,89,130);w=step(f,102,144)
 if not l:return
 q['head']=blend3(q['head'],(25.13,1.31,-4.672),w)
 q['chest']=blend3(q['chest'],(6.1,-.75,-1.16),w)
 q['gaze']=tuple(lerp(h,k,w) for h,k in zip(q['gaze'],(8.64,-9.517)))
 q['pelvis']=(-.01,-.014,.014-.001*w)
 basis=qq(Z,-a.yaw)@M.Rotation(tilt,3,'X').to_quaternion()
 end=fingertip(a,'R',a.local(V(pad)+Z*.065),fingers=(-.062,-1.,-.473),thumb=(.96,-.032,-.792),
               pad=-.00241,curl=(-.207,.045,.141,.213,.233),pole=(-1.43,-.343,-.39),
               adduct=10.47,shelter=2.774)
 end['at']-=basis@V((0.,0.,.00037))
 left=dict(at=V((.382,-.41,1.2012))+basis@V((-.004604,.00388,.01753)),
           pole=(.977,.53,-.838),fingers=(.585,-1.,-.25),thumb=(-1,0,-.11),
           curl=(.08,.046,.026,.115,.153))
 for S,target,k,h in [('L',left,l,.014),('R',end,r,.021)]:
  arm=q['arms'][S]
  arm['at']=V(arm['at']).lerp(V(target['at']),k)+Z*h*sin(pi*k)
  for p in ('pole','thumb','fingers'):arm[p]=blend3(arm[p],target[p],k)
  arm['curl']=tuple(lerp(u,v,k) for u,v in zip(arm['curl'],target['curl']))
  if S=='R':arm.update(adduct=10.47*k,shelter=lerp(.92,2.774,k),spread=.92)

