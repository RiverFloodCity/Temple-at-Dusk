"""Individual council seats, upholstered in garnet hide stretched over an ivory lacquer shell."""
from lib.masonry import *
from lib.ornament import *
def finishes(h):
 h.hide=surface('Seat • oxblood vachetta','#92352c',.368,.019,'brown_leather',.46,.379,.000478,variation=.31,Coat_Weight=.147,Coat_Roughness=.34)
 h.piping=surface('Seat • claret welting','#441521',.456,.011,'brown_leather',.38,.27,.00034,variation=.17)
 h.inset=surface('Seat • cordovan panels','#661d18',.386,.021,'brown_leather',.404,.248,.000484,variation=.286,Coat_Weight=.133)
 h.lacquer=surface('Seat • creamy lacquer','#dbd2b2',.298,.217,'marble_01',1.863,.169,.000082,variation=.059,Coat_Weight=.31,Coat_Roughness=.237)
 h.lintel=surface('Seat • bronze edges','#826347',.314,.78,'brown_leather',.394,.237,.00024,variation=.119)
 h.thread=mat('Seat • saddle stitch','#c28a58',.574)
def power(x,q):
 return (1 if x>=0 else -1)*abs(x)**q
def gaiter(g,p,h,i,alt,back,occupied):
 # A shaped crown. On occupied seats foam deflects at the hips, shoulder blades and thighs.
 made='upholstery' in sc().get('Variant','').split('+')
 kw=52 if not back else 76
 n=132 if back else 105
 d=.145 if not back else .213
 w=.548 if not back else .737
 L=.684 if not back else .836+alt
 if made and not back:L=.563;w=.578
 rows=[];backdrop=[]
 for j in range(kw+1):
  t=j/kw
  r=sin(pi*t)**.52
  z=power(-cos(pi*t),.686)
  row=[];stitch=[]
  for k in range(n):
   a=tau*k/n
   u,v=power(sin(a),.551),power(-cos(a),.551)
   s=y=0
   # spanned direction / length
   x=r*u*w*.5;y=r*v*L*.5
   q=z*d*.5
   ripple=.00044*sin(a*36-i)+.001*sin(24*a+17*t+i)+.00062*sin(42*a-11*t-.5*i)
   ridge=(math.exp(-((t-.534)/.014)**2)*-.0031+.0011*math.exp(-((t-.691)/.023)**2))
   x+=(ridge+ripple)*u*r;y+=(ridge+ripple)*v*r
   if back:
    x*=1.+.22*max(-1,y/.41)+.068*(y/.41)**2
    bend=-.161*(x/.394)**2
    drag=(.017+(.007*cos(i*11)))*math.exp(-(x/.18)**2)*math.exp(-((y-.058)/.28)**2) if occupied else 0
    folds=math.exp(-((y+.157)/.057)**2)*(.0034*cos(x*64+i)+.004*sin(x*96+y*20))
    seam=math.exp(-((y-.189)/.013)**2)*.006+.004*math.exp(-((abs(x)-.222)/.012)**2)
    dz=y+.835+.49*alt-.033*(x/.37)**2*step(y,.069,.39)
    dy=.265+.29*y+bend-q+(drag+folds+seam)*step(t,.51,.81)
    if made:
     # The bolsters spread at the waist. The central strip returns
     # forward to take the weight of the shoulder blades.
     lean=step(dz,1.156,.687)
     if 'spline' in sc().get('Variant','').split('+'):
      allowance=(.091,.138,.079,.149,.082,.141,.089,.076,.078,.099,.081,.091)[i-1]
      dy+=lean*(allowance+.049*(x/.364)**2)*(.61+.39*step(t,.284,.681))
     else:dy+=lean*(.144+.098*(x/.364)**2)*(.58+.42*step(t,.284,.681))
     dy+=.028*step(dz,.81,1.17)
    if i==7 and 'cast.Suvi.9' in sc().get('Variant','').split('+'):
     zone=step(abs(x),.246,.081)*step(dz,.548,.819)
     dy+=zone*.104*step(t,.413,.738)
    if i==11 and 'cast.Ilu.7' in sc().get('Variant','').split('+'):
     # Twin channels in the central foam behind the Nautolan's sensory crown.
     zone=step(abs(x),.321,.112)*step(dz,.563,.867)
     dy+=zone*(.096+.012*step(dz,.586,.707))*step(t,.39,.782)
    row.append((x,dy,dz))
   else:
    dent=0
    if occupied:
     dent=.039*math.exp(-((x-.017*sin(i*21))/.212)**4-((y-.078)/.216)**2)
     dent+=.019*math.exp(-((abs(x)-.139)/.084)**2-((y+.176)/.176)**2)
    dz=.395+q-.02*y-dent*step(t,.6,.978)
    if made:
     dz-=.0057*step(.186-y,.25,.48)
     row.append((x,y+.022,dz))
    else:row.append((x,y-.072,dz))
  rows.append(row)
 g.rows(rows,[h.hide if j>kw*.43 and j!=int(kw*.525) else h.inset if j!=int(kw*.525) else h.piping for j in range(kw)],sm=True,cap=True)
 for q in (.47,.57):
  j=int(kw*q);g.rope(rows[j],.00275,h.piping,8,loop=True)
 j=int(kw*.62)
 if back:
  path=rows[j]
  for k in range(len(path)):
   a=V(path[k]);b=V(path[(k+1)%len(path)])
   N=round((b-a).length/.0073)
   for f in range(N):
    g.rod(a.lerp(b,f/N),a.lerp(b,(f+.47)/N),.00071,h.thread,4)
def shell_rows(alt,made,fitted,depth=0.):
 # Hollow the inside of the shoulder section on the two deep seats.
 # The outside tooling, the gilt runners and the top lip are unchanged.
 # Tapered rising back shell. Face louvers and metal runners follow the curved crest.
 cage=[]
 for z,y,w,d in [(.256,.222,.34,.207),(.305,.228,.366,.215),(.333,.238,.382,.223),(.43,.273,.405,.254),(.55,.324,.392,.211),(.73,.369,.36,.16),(.875,.415,.38,.155),(1.01,.462,.407,.143),(1.105+alt,.494,.423,.112),(1.158+alt,.52,.39,.105),(1.174+alt,.534,.353,.075),(1.184+alt,.54,.295,.055)]:
  ring=[]
  for x,v in rounded(2*w,d,min(.073,.45*d),10):
   spacer=(.102*step(z,.889,.465)+.027*step(z,.409,.82)) if made else 0.
   if fitted:spacer+=.038*step(z,.436,.557)*step(z,1.006,.827)
   if depth and v<0.:
    lift=depth*step(z,.51,.738)*step(z,1.158+alt,1.048+min(0.,alt)*.47)
    v+=lift*min(1.,-2.*v/d)
   ring.append((x,y+v+spacer-.108*(x/.384)**2,z-.024*(x/.387)**2))
  cage.append(ring)
 return cage

def chair(h,co,seat,pos,yaw,who=None,alt=0):
 made='upholstery' in sc().get('Variant','').split('+')
 fitted='spline' in sc().get('Variant','').split('+')
 g=Batch('Seat %02d    /    cast pedestal'%seat,co,bv=.0038,seg=3)
 centre=.038 if made else -.032
 g.lathe((0,centre,0),[(.39,.0001),(.398,.013),(.398,.027),(.377,.036),(.356,.045),(.361,.053),(.354,.064),(.313,.081),(.241,.09),(.231,.126),(.27,.164),(.282,.172),(.289,.18),(.286,.201)], [h.gap,h.bronze,h.lacquer,h.lacquer,h.lintel,h.lightgold,h.lintel,h.forge,h.bronze,h.trim,h.brass,h.lacquer,h.ink],96)
 for i in range(18):
  with g.xf((0,centre,0),tau*i/18):
   g.rod((0,.32,.036),(0,.32,.057),.0094,h.steel,8)
 for z,w,y,L,t,r,mat0 in [(.193,.811,-.029,.839,.082,.191,h.lintel),(.237,.839,-.029,.865,.08,.171,h.lacquer),(.268,.859,-.037,.831,.023,.17,h.bronze),(.293,.825,-.022,.801,.05,.14,h.lacquer),(.324,.746,-.027,.74,.037,.107,h.walnut)]:
  if made:y+=.094;L-=.181
  g.rounded((0,y,z),(w,L,t),r,mat0)
 deep={7:.049,11:.057}.get(seat,0.) if 'hollow' in sc().get('Variant','').split('+') else 0.
 cage=shell_rows(alt,made,fitted,deep)
 g.rows(cage,[h.lacquer,h.lacquer,h.lacquer,h.lacquer,h.lintel,h.lacquer,h.lacquer,h.lacquer,h.lintel,h.brass,h.bronze],sm=True,cap=True)
 # Back plate
 for s in [-1,1]:
  g.rod((s*.22,.441 if made else .339,.375),(s*.198,.539 if made else .512,1.098+alt),.023,h.lintel,16,.012)
  g.rod((s*.196,.455 if made else .353,.437),(s*.182,.521 if made else .494,1.044+alt),.0058,h.lightgold,12,.0042)
 with g.xf((0,.534 if fitted else .497 if made else .453,.772),(rad(-106),0,0)):
  g.oval((0,0,.006),(.132,.192,.043),h.lacquer,48,16)
  g.oval((0,0,.031),(.101,.154,.026),h.lintel,48,14)
  g.oval((0,0,.051),(.081,.134,.018),h.ebony,48,14)
  wing(g,(0,0,.067),.072,.004,h.lightgold,h.brass)
 g.finish(pos,rad(yaw))
 # Swept arms. Sustainable grip plane at z=.695, x=±.326, y=-.299.
 g=Batch('Seat %02d    /    scrolls'%seat,co,bv=.0034)
 for s in [-1,1]:
  track=[]
  levels=[(.234,-.016,.712,.155,.318),(.259,-.012,.749,.177,.329),(.31,-.055,.746,.204,.327),(.351,-.066,.743,.218,.33),(.429,-.066,.735,.225,.339),(.517,-.063,.721,.214,.342),(.632,-.055,.689,.167,.337),(.661,-.061,.68,.166,.335),(.675,-.06,.669,.172,.332),(.683,-.06,.666,.17,.33),(.693,-.058,.668,.166,.33),(.695,-.056,.656,.152,.33)]
  for z,y,L,w,x in levels:
   if made:
    x+=.021+.014*step(z,.686,.442)
    w=min(w,.192)
    path=rounded(w,L,.07,9)
    if fitted:
     def edge(i,j):
      return [(lerp(path[i][0],path[j][0],k/16),lerp(path[i][1],path[j][1],k/16)) for k in range(1,16)]
     path=path[:20]+edge(19,20)+path[20:]+edge(-1,0)
    track.append([(xx+x*s,y+yy,z+.184*max(0,yy+.093)**1.82) for xx,yy in path])
   else:track.append([(xx+x*s,y+yy,z+.38*max(0,yy+.122)**1.76) for xx,yy in rounded(w,L,.07,9)])
  base=len(g.v)
  timber=surface('Seat • oiled walnut','#693b26',.496,.036,'mocha_oak_veneer',1.38,.614,.00058,scales=(1.3,1.07,.58),variation=.189,Coat_Weight=.067,Coat_Roughness=.442,Specular_IOR_Level=.291) if 'breve' in sc().get('Variant','').split('+') else h.walnut
  g.rows(track,[h.lacquer,h.lacquer,h.lacquer,h.lacquer,h.lacquer,h.lacquer,h.lacquer,h.lintel,h.brass,h.lintel,timber],sm=True,cap=not fitted)
  if fitted:
   n=len(track[0]);last=base+(len(track)-1)*n
   # Longitudinal quads follow the padded rise. A single faceted face
   # can span this curve and swallow the front edge of the leather.
   for j in range(10,9+n//2):
    rev=(19-j)%n
    face=(rev,j,j+1,rev-1)
    g.face(tuple(last+(k%n) for k in face),timber,True)
    g.face(tuple(base+(k%n) for k in reversed(face)),h.lacquer,True)
  if made:
   if 'channel' in sc().get('Variant','').split('+'):wristpad(g,h,s)
   else:g.rounded((s*.343,-.269,.696),(.153,.208,.011),.053,h.inset)
  else:g.rounded((s*.326,-.267,.696),(.136,.201,.011),.056,h.inset)
  for line in (2,6):g.rope(track[line],.004,h.bronze,8,loop=True)
  # An inset rail and a little lock, shaped to the side panel
  for z,m,w in [(.346,h.bronze,.009),(.426,h.lintel,.017),(.469,h.brass,.005)]:
   if fitted:
    contour=[];N=83
    for u in np.linspace(0,1,N):
     sec=[];y0=-.331+u*.528
     zz=z+.122*u**2+.023*u
     for k,xy in enumerate(track):
      # Measure the exact lacquer profile under this strip.
      rail=xy[19:36] if s==1 else (xy[54:]+xy[:1])[::-1]
      ys=[pt[1] for pt in rail]
      sec.append([np.interp(y0,ys,[pt[2] for pt in rail]),np.interp(y0,ys,[pt[0] for pt in rail])])
     u0=1.12*min(1.,sin(u*pi)**.61)
     path=[]
     for zz0,lift in [(zz-u0*w,-.0016),(zz-u0*w*.84,.0014),(zz-u0*w*.516,.0033),(zz,.00361),(zz+u0*w*.73,.00245),(zz+u0*w,-.001)]:
      xx=np.interp(zz0,[k[0] for k in sec],[k[1] for k in sec])
      path.append((xx+s*(lift-.0026*(1.-u0)),y0,zz0))
     contour.append(path)
    g.rows(contour,m,wrap=False,sm=True,rev=s>0)
   else:
    p=[(s*((.43 if made else .399)+.044*sin(u*pi)**.56),-.343+u*.566,z+u**2*.131) for u in np.linspace(0,1,30)]
    g.rope(p,w,m,8)
  cx=.373*s if made else .337*s
  g.rod((cx,-.417,.439),(cx,-.439,.439),.047,h.bronze,48)
  g.rod((cx,-.439,.439),(cx,-.447,.439),.035,h.brass,48)
  with g.xf((cx,-.448,.439),(pi/2,0,0)):wheel(g,(0,0,0),.028,.004,h.walnut,h.trim,7,False)
 g.finish(pos,rad(yaw))
 g=Batch('Seat %02d    /    '%seat+(who or 'vacant')+' • hide, pressure and stitching',co)
 gaiter(g,pos,h,seat,alt,False,bool(who));gaiter(g,pos,h,seat,alt,True,bool(who))
 return g.finish(pos,rad(yaw))


def wristpad(g,h,s):
 # Skive a bevel around the palm rest and let the thread lie in its
 # own channel. The cord never rises above the rubbing plane.
 matte='hush' in sc().get('Variant','').split('+')
 russet=surface('Seat • worn grip','#842e21',.469 if matte else .357,.018,'brown_leather',.262,.433,.00071,variation=.21,Coat_Weight=.085 if matte else .26,Coat_Roughness=.368 if matte else .255,Specular_IOR_Level=.349 if matte else .5)
 with g.xf((s*.343,-.269,0.)):
  path=[]
  profile=[(.0005,.6905,h.piping),(0.,.69576,h.piping),(.001,.69861,h.inset),(.0035,.70098,h.inset),(.0041,.70125,russet),(.0059,.7011,h.inset),(.0062,.70044,h.inset),(.0072,.70025,h.piping),(.0081,.70043,h.inset),(.0088,.70137,russet),(.0104,.7015,russet)]
  for gap,z,_ in profile:path.append([(x,y,z) for x,y in rounded(.153-2*gap,.208-2*gap,.053-gap,11)])
  g.rows(path,[ma for _,_,ma in profile],sm=True,cap=True)
  pts=path[7]
  for j,p in enumerate(pts):
   a=V(p);b=V(pts[(j+1)%len(pts)])
   N=max(1,round((b-a).length/.00574))
   for k in range(N):
    c=a.lerp(b,(k+.12)/N);d=a.lerp(b,(k+.81)/N)
    m=c.lerp(d,.48)
    g.rope([(c.x,c.y,.70023),(m.x,m.y,.70101),(d.x,d.y,.70023)],.000326,h.thread,4)
 # Two fine strips of brass set in the wooden cap behind the leather.
 for x,w in [(.409,.00104),(.401,.00058)]:
  p=[(s*x,y,.69514+.184*max(0.,y+.149)**1.82) for y in np.linspace(-.157,.183,36)]
  g.rope(p,w,h.brass,6)
 for y in (-.144,.168):
  z=.69545+.184*max(0.,y+.149)**1.82
  g.cyl((s*.391,y,z),.0044,.0015,h.bronze,12)
  g.cyl((s*.391,y,z+.0007),.00246,.00077,h.lightgold,12)

