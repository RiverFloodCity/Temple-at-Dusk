"""Continuous council session. The position of each knee is solved before the lap pattern is cut."""
from cast.seated import *
from lib.thrones import power
from cast.ensemble import CAST
CIRCLE=('Ruen','Thenn','Tisse','Voll',None,'Oren','Suvi','Una',None,'Salme','Ilu','Ysol')
RING=4.72
def alpha(i):return i*30+15
def where(i,r=RING,z=0):
 return rot(rad(alpha(i)))@V((0,r,z))
def point(i,x,y,z):
 return where(i)+rot(rad(alpha(i)))@V((x,y,z))
def footwork(a,seat):
 off_f=[.019,.049,-.03,.053,-.02,-.016,.042,.027,.015,-.016,.029,.007][seat]
 shift=[0,.035,-.018,.017,-.034,.004,-.018,.023,-.008,-.003,-.014,.008][seat]
 z=.433+.059*a.H
 a.rest_offset=V((0,0,z-a.j0('upperleg01.L').z))
 legs={}
 for si,S in SIDES:
  T=a.j0('upperleg01.'+S)
  length=(a.j0('lowerleg01.'+S)-T).length
  spread=(.116 if a.part.sex=='female' else .168)+sin(.71*seat)*.013
  x=si*spread+shift
  y=T.y-length-off_f+si*.058*sin(5*seat+1)
  if 'upholstery' in sc().get('Variant','').split('+'):
   y-=.117+.009*seat/11
   y=min(y,-.472+.019*sin(seat+si*.86))
   x=.902*x
   if 'sheaf' in sc().get('Variant','').split('+'):
    x=si*(.121+.011*sin(3.*seat))+.034*shift if a.part.sex=='male' else .89*x
  angle=si*(9.+6.98*cos(7.62*seat+si*.93))+shift*115
  legs[S]=ground_foot(a,S,(x,y,.001),0,angle)
  legs[S]['pole']=(.096*si+shift,-1,.891)
  if 'sheaf' in sc().get('Variant','').split('+'):
   legs[S]['pole']=(.023*si+.33*shift,-1,.891)
 a.solve(pelvis=a.rest_offset,legs=legs)
 return legs
def lap(a,seat):
 if 'plication' in sc().get('Variant','').split('+'):
  from cast.councildress import dress_lap
  return dress_lap(a,seat)
 H=a.H;v=a.rest_offset;hip=a.j0('upperleg01.L').z+v.z
 z0=a.bodice.mid*H+v.z
 kr=a.anchors['Knee.R'];kl=a.anchors['Knee.L']
 kz=(kr.z+kl.z)*.5;ky=-(kr.y+kl.y)*.5
 kx=.086*H/1.774+(kl.x-kr.x)*.5
 gw=a.suit in ('elder','chair','iris','archive','tutor')
 # Drop over the front lip of the seat. Cap at the compressible pad on the back.
 length=.076 if gw else (.323+.047*sin(3.66*seat))
 rowdef=[(H*.096,H*.087,.10,z0+.002,1.),(H*.114,H*.113,.129,z0-.036,.84),(.21,.247,.15,hip+.122,.78),
 (.217,.296,.156,hip+.121+(kz-hip)*.37,.72),(.225,ky-.052,.161,kz+.119,.61),
 (kx+.023,ky+.027,.164,kz+.115,.538),(kx+.037,ky+.078,.156,kz+.083,.498),
 (kx+.044,ky+.119,.126,kz+.039,.53),(kx+.052,ky+.138,.107,kz-.028,.614),
 (kx+.048,ky+.146,.077,lerp(kz-.031,length,.327),.623),(kx+.042,ky+.155,.018,lerp(kz-.011,length,.682),.661),
 (kx+.03,ky+.168,-.06,length+.031,.726),(kx+.036,ky+.184,-.12,length,.788)]
 attr0=list(zip(*rowdef))
 idx=np.arange(len(rowdef))
 def sample(t,u,layer):
  x0,front,back,z,q=(float(np.interp(u*idx[-1],idx,W)) for W in attr0)
  f=step(u,.01,.34)
  ci=power(cos(t),q);si=power(sin(t),q)
  chi=step(ci,-.061,.747)
  rear=1-chi
  valley=exp2(si/.306)
  offs=(kl.x+kr.x)*.5
  x=si*x0+offs*f*chi;y=(back-front)*.5-(back+front)*.5*ci
  top=step(u,.054,.318)*step(u,.726,.413)
  slope=step(u,.346,.603)
  toe=step(u,.64,.99)
  w=step(u,.216,.477)*chi
  # Soft turn across the crowns above the two knees. Additional ease on the outside leg.
  z+=((kl.z-kr.z)*si*.61-.038*valley)*top*chi
  y+=((kl.y-kr.y)*si*.6+.037*valley)*w
  z=lerp(z,lerp(z0,.423,min(1,u*1.47)),rear)
  z+=.044*(1.-abs(si))*rear*step(u,.56,1)
  z+=toe*(.021*sin(4*t+seat)+.026*abs(si))*chi
  seed=seat*.876
  a0=t+.054*sin(3*t+u*2+seed)+.013*cos(8*t-9*u)
  fold=.0091*cos(a0*15+seed)+.0057*sin(24*a0-2.7*u+seed)+.0027*sin(39*a0+5*u)
  fold+=.0037*sin(21*u+22*t+1.86*cos(6*t-3*u))+.0029*cos(51*u+6*a0)
  fold+=.0031*sin(79*u-2.89*a0)*top
  r=fold*f+layer*.00837
  y-=ci*r*(.784+.21*slope);x+=si*r
  z+=r*(.892*top+.539*(1.-slope)*step(u,.23,.02))
  # Pressure at the arm scrolls, tucked-in hem down the inside faces.
  x=lerp(x,max(-.236,min(.236,x)),step(y,-.451,-.294))
  return V((x,y,z))
 for ly in range(3 if a.lod<2 else 2):
  n=105 if a.lod<2 else 68
  m=53 if a.lod<2 else 29
  rows=[]
  dim=(1.,.89 if gw else .91,.861)[ly]
  for j in range(m):
   row=[];u=j/(m-1)*dim
   for k in range(n):
    if ly==0:t=k*tau/n
    else:
     b0=.375+ly*.262+.107*sin(u*4.1+seat)+.137*u
     t=lerp(b0,tau-b0,k/(n-1))
    row.append(sample(t,u+.011*cos(t*4+1.)*u,ly))
   rows.append(row)
  def sel(i,j):
   if a.formal and (i==m-4 or (ly and j in (2,n-4))):return 2
   if i in (m-6,m-3) or (ly and j in (1,n-3)):return 1
   return 0
  pressed(a,('Fall • gathered lap','Fall • crossover','Fall • back pleat')[ly],rows,[(a.coat,a.mantle,a.coat)[ly],a.trim,a.band],sel,not ly)
  if a.lod<2:embroidery(a,'Fall • edge seam',rows,m-4,a.band if a.formal else a.mantle,loop=not ly)
 for s in [-1,1]:
  rows=[]
  for i in range(32):
   u=i/31;row=[]
   for k in range(12):
    t=s*(.327+.046*sin(u*4.46+seat)+.291*(k/11-.5))
    u1=u*(.793+.041*sin(seat*6+1.6*s))+.016*cos(k*.32)*u
    pt=sample(t,u1,2)
    pt.z+=.0029*cos(k*1.528+u*2)
    row.append(pt)
   rows.append(row)
  pressed(a,'Fall • bands',rows,[a.mantle,a.band if a.formal else a.coat,a.trim],lambda j,i:1 if i in (1,9) else 2 if i in (0,2,8,10) else 0,wrap=False,rev=s==1)
def armrest(a,i,si,release=1.):
 pos=-.296+.016*sin(4*i+2*si)
 side=.302+.011*cos(si*2+i)
 flex=.159+.038*cos(i*2.02-si*.41)
 roll=.264+.071*cos(.811*i-si)
 if a.name=='Ilu' and si==-1:
  pos=-.336+.038*release;flex=lerp(.389,.096,release);roll=lerp(.208,.242,release)
 if (i,si) in ((0,1),(7,-1),(11,1),(3,1),(9,-1)):pos-=.02
 correction=((-1,0),(1,1.9),(3.7,1.9),(-3,-.5),(0,0),(0,2.2),(2.4,-.2),(.6,-1.4),(0,0),(-1.9,2.2),(-4.+3.3*release,0),(-2.4,-.8))[i][si==1]
 if 'convene' in sc().get('Variant','').split('+'):
  side+={1:.032,3:.034,5:.032,6:.013,9:.008}.get(i,0.)
  if i==1 and si<0 and 'sheaf' in sc().get('Variant','').split('+'):side-=.024
  correction+=((1.16,.75),(.66,.94),(1.01,.7),(1.,2.16),(0.,0.),(1.41,1.16),(1.1,.4),(2.1,1.85),(0.,0.),(1.99,1.91),(1.5,.98),(.74,.974))[i][si==1]
 if 'quietfold' in sc().get('Variant','').split('+') and si>0:
  correction+={3:.84,11:.71}.get(i,0.)
 if 'tailored' in sc().get('Variant','').split('+'):
  correction+=.236 if a.lod==2 else .16 if a.name=='Oren' else .092
 if 'padding' in sc().get('Variant','').split('+'):
  if i==3:correction+=(5.801 if 'repose' in sc().get('Variant','').split('+') else 5.481) if si<0 else -1.031
  if i==11 and si>0:correction-=.51
 z=.7015+.0178*a.H+.001*correction
 if a.edition==7:z+=.000941 if si>0 else .000044+.000828*step(release,.043,.361)
 if a.edition==6:z+=.00349 if si<0 else -.00008
 if a.edition==5:z+=.0213 if si>0 else .0187
 vals=(.198,flex*.723,flex*.932,flex*1.097,flex*1.134)
 return dict(at=(si*side,pos,z),pole=(si*.382,.696,-1.),thumb=(-si,.04,roll),fingers=(-.028*si,-1.,(-.1184 if si>0 else -.2816) if a.edition==5 else -.029),curl=vals,spread=2.422)
def seated(a,i):
 legs=footwork(a,i)
 lap(a,i)

 arms={S:armrest(a,i,s) for s,S in SIDES}
 return dict(pelvis=a.rest_offset,chest=(3.16,0.,0.),legs=legs,arms=arms)

def one_eye(i,j):
 x,y,z=rot(-rad(alpha(i)))@(where(j)-where(i))
 return math.degrees(atan2(x,-y))
def timbre(name,f):
 # Short inflections punctuated by rests.
 if name=='Ysol':
  notes=[(93,4,.32),(101,6,.22),(109,4,.3),(116,3,.24),(132,5,.29),(139,4,.19),(149,4,.35),(157,4,.255),(165,6,.42),(179,4,.25),(187,5,.27)]
 elif name=='Thenn':
  notes=[(241,5,.217),(250,8,.312),(261,5,.199),(266,3,.08),(281,4,.23),(287,7,.36),(298,6,.215),(305,5,.166),(313,6,.251),(325,6,.227),(334,3,.106)]
 else:return .023
 return .037+sum(pulse(f,p,w)*A for p,w,A in notes)
def addition(a,i,shot):
 q0=seated(a,i)
 motion='convene' in sc().get('Variant','').split('+')
 H=a.H;n=a.name
 # Look direction is derived from the actual seat locations. Index 11 cedes the floor to index 1.
 rng=random.Random(32368+i*27)
 tm=shot
 t0={16:0,17:144,18:312,15:-120,14:-120-sc().frame_end}[tm]
 blinks=[37+rng.randrange(-31,28),126+rng.randrange(-22,19),204+rng.randrange(-13,31),326+rng.randrange(-54,40),400+rng.randrange(-23,24)]
 A=one_eye(i,11) if i!=11 else -14
 B=one_eye(i,1) if i!=1 else 52
 when=[204,206,245,231,256,203,219,226,220,241,226,110][i]
 if i==0:when=197
 if i==1:A=56;B=51
 if i==10:B=-45
 if i==11:B=-58
 if i==2:B=58
 # Each body has a different inclination, supporting elbow and centre of pressure.
 c0=[4.3,1.96,3.7,-2.37,0,6.11,2.302,-2.69,0,3.47,1.6,2.78][i]
 tilt=[-2.11,-2.616,-4.3,4.7,0,-5.31,1.594,-1.8,0,2.47,.989,-.5][i]
 def lift(side,target,d1,d2,thumb,curl=.228):
  si=1 if side=='L' else -1
  return dict(at=target,pole=(si*.584,.697,-1),fingers=(d1,d2[0],d2[1]),thumb=thumb,curl=(.218,curl*.674,curl,curl*1.123,curl*1.28),spread=2.124)
 def session(t,f):
  F=f+t0
  bend=step(F,when,when+17)
  e=step(F,when-5,when+6)
  ready=step(F,23+4*i,49+4*i)
  breathing=sin(F*.0674+i*35.7)
  move=sin(F*.0237-.816*i)
  longt=sin(F*.0133+.71*i)
  lean=c0+.46*breathing
  turn=lerp(A,B,bend)
  pitch=[.12,-1.55,.038,5.11,0.,3.74,2.149,5.,0.,-.13,3.276,.756][i]
  brow=.062;smile=.04
  u=(1-ready)
  # Behind the last arriving pair, attention moves around the ring toward the chair.
  if i in (2,3,9,10):turn=lerp(-45 if i>8 else 52,turn,ready)
  if i==5 or i==6:turn+=u*13*(-1 if i==6 else 1);pitch+=u*7.31
  yawchest=min(12.8,max(-12.8,turn*.259))
  arm={S:dict(p) for S,p in q0['arms'].items()}
  if n=='Ysol':
   # A turn of the palm, fingers begin to fold before the weight comes back down.
   d=step(F,111,166)*step(F,223,177)
   r0=step(F,128,159)*step(F,216,182)
   lean+=3.88*step(F,87,146)*step(F,218,178)
   yawchest-=4.1*d
   brow+=.298*step(F,137,151)*step(F,199,183)
   pitch+=.9-4.5*pulse(F,155,24)+3.21*pulse(F,190,11)
   p0=lift('R',(-.311,-.323,.886),-.417,(-.921,.163),(.228,-.31,.874),.296)
   hand=lift('R',(-.41,-.314,1.058+.026*r0),-.84,(-.428,.19+.14*r0),(-.16,.627,.854),.219-.083*r0)
   arm['R']=cue(F,[(1,arm['R']),(115,arm['R']),(132,p0),(158,hand),(177,hand),(203,p0),(224,arm['R'])])
  elif n=='Thenn':
   d=step(F,209,245)*step(F,346,319)
   bow=pulse(F,223,16)
   lean+=6.54*d+.81*bow
   yawchest+=2.6*d
   pitch+=8.3*bow-4.88*d+1.844*pulse(F,280,11)+.58*pulse(F,250,11)
   turn+=3.2*pulse(F,224,34)-28.*step(F,267,301)+6*step(F,314,347)
   brow+=.192*d+.087*pulse(F,286,17);smile+=.108*step(F,266,291)*step(F,355,315)
   p0=lift('L',(.257,-.329,.917),-.024,(-1.,.43),(-.466,.252,.797),.344)
   hand=lift('L',(.326,-.386,1.036),.884,(-.569,.411),(-.484,.399,.903),.155)
   arm['L']=cue(F,[(1,arm['L']),(235,arm['L']),(253,p0),(281,hand),(294,hand),(314,p0),(348,arm['L'])])
  elif n=='Ruen':
   # Third gaze crosses both speakers.
   pitch+=4.*pulse(F,189,14)+8.8*pulse(F,203,17)
   lean+=5.026*pulse(F,203,34)
   b=step(F,196,224)
   turn=lerp(54,-55,b)
   arm['L']=lift('L',(.173,-.238,.83),-.744,(-.337,-.571),(-.099,.53,.811),.273)
  elif n=='Ilu':
   relax=step(F,386,422)
   arm['R']=armrest(a,i,-1,relax)
   away=step(F,332,366)
   turn+=89*away
   pitch+=4.13*relax-4.47*away
   yawchest+=12.89*away
   lean-=4.142*away;smile+=.079*relax
  elif i==6 and a.edition==9:
   pitch+=4.41*pulse(F,260+i,22)
   for si,S in SIDES:
    arm[S]['at']=V(arm[S]['at'])+V((si*.0031,.0,.01633 if si>0 else -.00176))
    if 'sediment' in sc().get('Variant','').split('+'):
     arm[S]['at']+=V((0.,-.00116,.00014))
     arm[S]['spread']=1.21 if si>0 else 1.46
     arm[S]['curl']=(.202,.129,.178,.213,.237) if si<0 else (.236,.167,.179,.192,.213)
  elif i in (2,6):
   # One hand tucked inside the edge of the opposite draped sleeve.
   a0=.03*sin(F*.013+3*i)
   arm['R']=lift('R',(-.077,-.312,.786+.041*(H-1.7)),.91,(-.406+a0,-.319),(.413,.66,.74),.243)
   arm['L']=lift('L',(.123,-.257,.829+.061*(H-1.7)),-.868,(-.246,-.41),(-.319,.223,.836),.278)
   if motion:
    if i==2:
     arm['R']=lift('R',(-.119,-.316,.774),.676,(-.689,-.38),(.213,.659,.841),.228)
     arm['L']=lift('L',(.123,-.278,.789),-.684,(-.726,-.39),(-.372,.239,.912),.303)
    else:
     arm['R']=lift('R',(-.121,-.355,.803),.909,(-.326,-.214),(.174,.805,.65),.206)
     arm['L']=lift('L',(.128,-.285,.831),-.832,(-.44,-.182),(-.366,.131,.924),.295)
   pitch+=4.41*pulse(F,260+i,22)
  elif i in (3,5,9):
   s=1 if i in (5,9) else -1
   S='L' if s==1 else 'R'
   d=step(F,147-i*8,188-i*7)*step(F,342+i*2,295+i*3)
   if i==5:d=1.
   if i==9:d=1-d
   rest=lift(S,(s*.127,-.289,.745+.056*(H-1.72)),-.659*s,(-.871,-.286),(-s,.39,.549),.187)
   if motion:
    rest=lift(S,(s*.136,-.334,{3:.824,5:.801,9:.769}[i]),-.619*s,(-.88,-.237),(-s,.322,.531),.193)
   if 'sheaf' in sc().get('Variant','').split('+'):
    rest['at']=(s*.144,-.361,{3:.835,5:.781,9:.744}[i])
   if a.edition==2:rest['at']=(s*.139,-.379,.785)
   arm[S]=patch(arm[S],rest,d)
   if 'tailored' in sc().get('Variant','').split('+'):
    movehand=V(arm[S]['at'])
    movehand.z+=.319*d*(1.-d)-d*{3:.053,5:.0061,9:.016}[i]
    if i==9 and 'sartor' in sc().get('Variant','').split('+'):movehand.z+=.01293*d
    arm[S]['at']=movehand
   pitch+=3.112*pulse(F,150-5*i,16)
  if i==7:lean+=1.663*step(F,177,196);pitch+=3.156*step(F,196,214)
  delay=lerp(A,B,e)-lerp(A,B,bend)
  eyeyaw=max(-12.21,min(12.21,turn*.111+delay*.636))
  pitch+=.568*breathing+.42*move
  lid=facecue(F,blinks,smile,brow,.061+.022*move,timbre(n,F),.034+.052*pulse(F,180+i*6,25))
  if 'speech' in sc().get('Variant','').split('+') and n in ('Thenn','Ysol'):
   roundings=[(96,8,.28),(115,6,.45),(135,7,.34),(152,7,.36),(165,7,.78),(186,7,.53)] if n=='Ysol' else [(239,8,.37),(258,11,.74),(285,9,.51),(302,6,.32),(311,9,.71),(333,6,.51)]
   lid['round']=sum(pulse(F,p,w)*v for p,w,v in roundings)
   closed=[106,124,145,174] if n=='Ysol' else [232,269,277,295,319,341]
   lid['lip']+=.303*sum(pulse(F,p,4.) for p in closed)
   lid['part']*=1.-min(.93,lid['lip']*2.64)
   if 'accent' in sc().get('Variant','').split('+'):
    from cast.consonants import murmur
    murmur(lid,n,F)
  if motion and n=='Ruen':
   arm['L']=lift('L',(.167,-.297,.791),-.579,(-.76,-.31),(-.717,.41,.761),.221)
  if 'tailored' in sc().get('Variant','').split('+') and n=='Ruen':
   arm['L']['at']=(.167,-.297,.75999 if 'channel' in sc().get('Variant','').split('+') else .759)
  if 'channel' in sc().get('Variant','').split('+'):
   if n in ('Tisse','Suvi'):
    off=V((.00081,-.00283,-.00017) if i==2 else (.00317,.00309,.00098))
    if i==6 and 'abate' in sc().get('Variant','').split('+'):
     off*=1.-.369*step(F,341.,374.)*step(F,435.,407.)
    for si,S in SIDES:arm[S]['at']=V(arm[S]['at'])-off*(.5*si)
   if i==3:arm['R']['at'].z-=.00149*d
  out=dict(pelvis=a.rest_offset,legs=q0['legs'],arms=arm,chest=(lean,tilt+.39*move,yawchest+.298*breathing),head=(pitch-lean*.701,-tilt*.666+1.336*move,min(55,max(-55,turn-yawchest-turn*.111))+.518*longt),gaze=(.47*move,eyeyaw),express=lid)
  if motion:
   if 'consent' in sc().get('Variant','').split('+'):
    from cast.protocol import accents
    accents(a,out,F)
   if n=='Ilu' and 'unwind' in sc().get('Variant','').split('+'):
    from cast.protocol import release_ilu
    release_ilu(a,out,F)
   from cast.flex import release
   if 'sheaf' in sc().get('Variant','').split('+'):
    for S in ('L','R'):
     height=arm[S]['at'][2]
     scale=step(height,.743,.772)
     if 'tailored' in sc().get('Variant','').split('+'):
      if n=='Ruen' and S=='L':scale=1.
      if i in (3,5,9) and S==('R' if i==3 else 'L'):scale=step(d,0.,.474)
     release(a,out,.954,19.3,(S,),scale)
   else:release(a,out,.954,19.3)
  return out
 extras=[f-t0 for f in blinkkeys(blinks)+[when-5,when,when+4,when+14,when+19] if 1<=f-t0<=sc().frame_end]
 fine='repose' in sc().get('Variant','').split('+')
 a.plan(session,2 if fine and i in (0,1,3,6,9,10,11) else 3 if i in (0,1,10,11) else 6,extras)
 if 'turnback' in sc().get('Variant','').split('+'):
  from cast.councildress import rail
  rail(a)
