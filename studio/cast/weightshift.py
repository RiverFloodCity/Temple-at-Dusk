"""Hands drop with different timings. Use the three consecutive shots as one clock."""
from cast.motion import *
@lru_cache(maxsize=1)
def allowance():
 with np.load(Path(__file__).with_name('allowance.npz')) as k:
  return {n:k[n] for n in k}
def divide(a,q,f):
 left=a.name=='Vela'
 inner,outer=('L','R') if left else ('R','L')
 out=q['arms'][outer]
 near=q['arms'][inner]
 x=f if left else f-6.
 quiet=step(x,-28.,-3.)*step(x,208.,166.)
 settle=step(x,9.,48.)*step(x,152.,91.)
 hearing=step(x,116.,133.)*step(x,178.,146.)
 leaving=step(x,127.,159.)*step(x,202.,177.)
 hand=step(x,-44.,-2.)*step(x,198.,168.)
 # Leave the feet where they planted. The spine has a slight counterweight to
 # the raised hand, flattening as she returns the visit and changing on alarm.
 cx,cy,cz=q['chest']
 tilt=(1.48*settle-2.43*hearing-2.71*leaving) if left else -2.56*settle+1.61*hearing+3.173*leaving
 lean=(-.87*quiet+.41*settle+1.92*hearing) if left else -.28*quiet+1.71*settle+1.249*leaving
 pivot=(-2.62*quiet+4.22*settle-4.633*leaving) if left else 4.37*quiet-6.461*settle+3.243*leaving
 q['chest']=(cx+lean,cy+tilt,cz+pivot)
 rx,ry,rz=q['head']
 q['head']=(rx-.722*lean,ry-.47*tilt,rz-.774*pivot)
 # On her side the fingertips brush the sash then are drawn away.
 if left:
  phase=sin(x*.079+.21)
  start=( -.184+.013*settle-.033*hearing,-.191-.004*phase-.039*leaving,1.045-.019*settle+.026*hearing-.035*leaving)
  pose=dict(at=start,pole=(-.575,.719,-.378),fingers=(.824-.098*leaving,-.019-.128*hearing,-.641+.268*hearing-.325*leaving),
    thumb=(.46,.145,.841),curl=(.332,.165+.062*settle,.225+.108*hearing,.262+.154*hearing,.337+.126*hearing),spread=.724)
  out=patch(out,pose,hand)
  out['lift']=(-.004*settle,-.014*hearing,-.015*quiet+.011*hearing)
  near['pole']=patch(near['pole'],(.161,.942,-.39),quiet*.777)
  near['lift']=(-.01*settle,-.011*settle,-.009*quiet)
  turn=step(f,138.,166.)*step(f,197.,177.)
  near['at']=V(near['at'])+turn*V((-.059,.069,-.055))
  near['fingers']=V(near['fingers'])+turn*V((-.026,.201,-.212))
  near['curl']=patch(near['curl'],(.341,.193,.221,.32,.334),turn)
  near['spread']=lerp(near.get('spread',1.),.779,turn)
 else:
  # The other hand starts low, half hidden in the outer cloth, then he
  # begins to draw it towards his belt while the two palms still meet.
  phase=cos(.073*x-1.3)
  at=(.272+.009*phase-.048*leaving,-.151-.035*settle-.081*leaving,.948+.011*phase+.018*settle+.135*leaving)
  pose=dict(at=at,pole=(.453,.738,-.411),fingers=(-.085-.578*leaving,-.295-.177*leaving,-.93+.592*leaving),
    thumb=(.078-.412*leaving,-.92+.783*leaving,.21+.694*leaving),
    curl=(.321,.192+.177*hearing,.29+.046*settle+.116*hearing,.352+.067*settle+.071*hearing,.431+.102*settle+.07*hearing),spread=.839)
  out=patch(out,pose,hand)
  out['lift']=(.003*leaving,.003*settle-.008*leaving,-.015*quiet+.011*leaving)
  near['pole']=patch(near['pole'],(-.146,.841,-.439),quiet*.936)
  near['lift']=(.006*settle,-.008*settle,-.008*quiet+.005*hearing)
  turn=step(f,138.,173.)*step(f,204.,188.)
  near['at']=V(near['at'])+turn*V((.023,.077,-.067))
  near['fingers']=V(near['fingers'])+turn*V((.0,.171,-.021))
  near['curl']=patch(near['curl'],(.312,.154,.218,.367,.413),turn)
  near['spread']=lerp(near.get('spread',1.),.8,turn)
 q['arms'][outer]=out
 if not left and a.edition==3 and 'folded' in sc().get('Variant','').split('+'):
  for side,g in q['arms'].items():
   # Shared counter through approach, hand contact, and departure.
   # Blend into and out of the normal walk; leave the touching fingers exact.
   g['stillness']=step(f,-68.,-9.)*step(f,205.,176.)
   g['around']=g['stillness']*(1. if side=='L' else 1.-step(f,7.,32.)*step(f,173.,146.))
   if side=='L':
    g['curl']=patch(g.get('curl',.331) if isinstance(g.get('curl'),(list,tuple)) else (.321,.192,.29,.352,.431),(.274,.146,.221,.264,.305),.827*g['around']*step(f,155.,3.))
 if 'eaves' in sc().get('Variant','').split('+'):
  for side,arm in q['arms'].items():
   pc=allowance()[a.name+side]
   t=min(len(pc)-1.,max(0.,f+119.))
   i=min(len(pc)-2,int(t))
   arm['at']=V(arm['at'])+V(pc[i]).lerp(V(pc[i+1]),t-i)
 if 'unfold' in sc().get('Variant','').split('+'):
  # Relax the outside wrist so the turn comes from the elbow.
  if left:
   out['fingers']=V(out['fingers'])+V((-.088,-.457,.045))*hand
   out['thumb']=V(out['thumb'])+V((.139,.214,.0))*hand
   out['at']=V(out['at'])+V((.0,.015,.008))*hand
  if f>64. and f<155.:
   from cast.exchange import glance
   a1=(step(f,84,98)*step(f,122,115)) if left else (step(f,74,86)*step(f,113,108))
   a2=step(f,131 if left else 134,137 if left else 139)*step(f,148 if left else 149,144 if left else 145)
   mark1=(.292,-.044,1.704) if left else (-.316,-.081,1.611)
   mark2=(.366,-.061,1.718) if left else (-.383,-.106,1.615)
   if a.edition in (3,35):
    up=1. if left else -1.
    x,y,z=q['head']
    weight=step(f,70,95)*step(f,151,144)
    q['head']=(x-up*(5.4 if left else 5.2)*weight,y,z)
    mark1=(.277,-.051,1.751) if left else (-.319,-.063,1.564)
    mark2=(.355,-.06,1.766) if left else (-.392,-.094,1.565)
   glance(a,q,mark1 if f<125 else mark2,a1+a2,.751,(.29*sin(f*.23),.463*sin(f*.161)))
 if a.edition in (3,35) and 31<f<136:
  # Index against the right glove. Offsets at the wrist are measured
  # perpendicular to the shared plane of contact, in millimetres.
  x=cue(f,[(31,0.),(38,1.41),(42,2.045),(45,2.081),(49,1.926),(52,1.542),(56,.936),(60,.531),(62,.301),(64,-.182),(68,-.928),(74,-.95),(104,-.949),(108,-.875),(111,-.467),(114,.071),(116,.246),(119,.558),(122,.739),(124,.706),(129,.636),(136,0.)])
  near['at']=V(near['at'])+qq(Z,-a.yaw)@V((x*(-.000572 if left else .000428),0.,0.))
 if 'presage' in sc().get('Variant','').split('+') and -31.<f<138.:
  # They don't take each other's hands directly. She looks down first.
  # The free arms take some of the weight. Release before contact.
  m=step(f,-28.,-8.)*step(f,30.,7.)
  u=step(f,-23.,-4.)*step(f,32.,12.)
  lower=step(f,-16. if left else -10.,-.7 if left else 4.)*step(f,25.,8.)
  x,y,z=q['head']
  q['head']=(x+lower*(9.42 if left else 5.78),y+(-3.27 if left else 3.14)*u,z+(6.66 if left else -5.1)*lower)
  g=step(f,-21. if left else -13.,-17. if left else -8.)*step(f,18.,9.)
  q['gaze']=patch(q['gaze'],(8.61,11.95 if left else -10.41),g)
  if left:
   out['pole']=patch(out['pole'],(-.329,.909,-.323),m)
   out['fingers']=V(out['fingers'])+m*V((.081,-.125,.195))
   out['at']=V(out['at'])+m*V((-.004,-.016,-.012))
   near['at']=V(near['at'])+V((-.043,-.027,-.015))*u
   near['pole']=patch(near['pole'],(-.062,.992,-.291),m)
   near['fingers']=V(near['fingers'])+u*V((.176,-.216,.032))
   near['thumb']=V(near['thumb'])+u*V((.023,-.284,-.135))
   near['curl']=patch(near['curl'],(.271,.159,.232,.325,.362),u)
   near['spread']=lerp(near.get('spread',1.),1.481,u)
  else:
   ease=step(f,-27.,-12.)*step(f,136.,96.)
   out['at']=V(out['at'])+ease*V((-.034,-.012,.047))
   if 'exhale' in sc().get('Variant','').split('+'):
    out['reserve_bend']=step(f,-28.,-17.)*step(f,137.,111.)
    near['reserve_bend']=step(f,-26.,-19.)*step(f,25.,6.)
   out['pole']=patch(out['pole'],(.192,.839,-.291),ease)
   near['at']=V(near['at'])+V((.022,-.022,-.011))*u
   near['pole']=patch(near['pole'],(-.067,.932,-.425),m)
   near['fingers']=V(near['fingers'])+V((-.097,-.165,.053))*u
   near['thumb']=V(near['thumb'])+V((-.291,.111,-.161))*u
   near['curl']=patch(near['curl'],(.341,.143,.233,.27,.342),u)
   near['spread']=lerp(near.get('spread',1.),1.82,u)
  if 'silence' in sc().get('Variant','').split('+'):
   if left:
    # Her free hand drifts to the edge of the woven sash. The inside
    # hand stays a little higher and offers its index finger first.
    brush=step(f,-22.,-4.)*step(f,33.,4.)
    out['at']=V(out['at'])+V((-.014,.028,-.027))*brush
    out['fingers']=V(out['fingers'])+V((-.105,.361,.037))*brush
    out['curl']=patch(out['curl'],(.34,.158,.228,.337,.414),brush)
    near['at']=V(near['at'])+V((.014,-.012,.036))*u
    near['fingers']=V(near['fingers']).lerp(V((.338,-.279,-.921)),u)
    near['thumb']=V(near['thumb']).lerp(V((-.538,-.828,.176)),u)
    near['curl']=patch(near['curl'],(.311,.109,.218,.291,.379),u)
    near['spread']=lerp(near['spread'],1.28,u)
    if 'veilhand' in sc().get('Variant','').split('+'):
     out['at']=V(out['at'])-V((.030,.0,.0))*brush
     near['thumb']=V(near['thumb']).lerp(V((.36,-.96,.26)),u)
     near['fingers']=V(near['fingers']).lerp(V((.312,-.253,-.933)),u)
     near['curl']=patch(near['curl'],(.29,.109,.16,.188,.235),u)
     near['spread']=lerp(near['spread'],1.39,u)
   else:
    out['unwind']=m
    out['at']=V(out['at'])+m*V((-.013,-.036,.022))
    near['unwind']=u
   if 'beckon' in sc().get('Variant','').split('+'):
    if left:
     # Keep the middle finger clear of the lower edge and the outside thumb
     # close to the sash when we go from the two-shot to the hands.
     near['at']=V(near['at'])+V((-.004,.002,.012))*u
     out['at']=V(out['at'])+V((-.004,.014,.006))*brush
     near['spread']=lerp(near['spread'],1.073,u)
     if 'hesitant' in sc().get('Variant','').split('+'):
      near['curl']=patch(near['curl'],(.275,.097,.166,.182,.188),u)
      near['thumb']=V(near['thumb']).lerp(V((.598,-.781,.146)),u)
      near['fingers']=V(near['fingers']).lerp(V((.339,-.124,-.948)),u)
      near['spread']=lerp(near['spread'],.98,u)
      if 'offer' in sc().get('Variant','').split('+'):
       # Overlap the two middle digits a little, so the lifted index
       # leads. The curl trails the initial turn of the wrist.
       follow=step(f,-21.,-2.)*step(f,31.,14.)
       near['curl']=patch(near['curl'],(.205,.079,.206,.24,.276),follow)
       near['fingers']=V(near['fingers']).lerp(V((.415,-.149,-.912)),u)
       near['thumb']=V(near['thumb']).lerp(V((.811,-.493,.26)),u)
       near['spread']=lerp(near['spread'],1.82,u)
       near['shelter']=lerp(near['spread'],.67,u)
      if 'cord' in sc().get('Variant','').split('+'):
       # Roll partway, keeping the thumb on the near side of the palm.
       near['thumb']=V(near['thumb']).lerp(V((.252,-.951,.168)),u)
       near['fingers']=V(near['fingers']).lerp(V((.237,-.281,-.93)),u)
       near['curl']=patch(near['curl'],(.31,.095,.121,.171,.212),u)
       rest=tuple((3.33-i)*near['spread']-near.get('adduct',0.)*(0,0,0,.044,.278,1.)[i] for i in range(2,6))
       near['fan']=patch(rest,(1.76,.416,-6.81,-15.32),u)
    else:
     near['beckon']=u
     if 'hesitant' in sc().get('Variant','').split('+'):
      near['delay']=step(f,-20,-4.)*step(f,31,16.)
 if a.edition==3 and f>168. and 'unlace' in sc().get('Variant','').split('+'):
  # The index comes free first as the palm rolls away. Preserve the cut.
  g=step(f,168,177)*step(f,197,184)
  arm=q['arms']['L']
  arm['at']=V(arm['at'])+V((.008,-.023,-.019))*g
  arm['fingers']=V(arm['fingers']).lerp(V((-.129,-.553,-.842)),g)
  arm['thumb']=V(arm['thumb']).lerp(V((-.812,-.52,.442)),g)
  arm['curl']=patch(arm['curl'],(.302,.12,.235,.293,.355),g)
  arm['spread']=lerp(arm.get('spread',1.),1.96,g)
 urge='remnant' in sc().get('Variant','').split('+')
 if f>(137. if urge else 168.) and 'tenderness' in sc().get('Variant','').split('+'):
  # From the hush to the first full step. Off-hand trails the sleeve.
  for side,arm in q['arms'].items():
   arm['release']=f-168.
   if 'linger' in sc().get('Variant','').split('+'):
    # She returns the outside hand to the fold for a beat. He has
    # already let the empty left hand drop from the belt.
    arm['linger']=True
    t=f-168.
    if left and side=='R':
     reach=step(t,3.,17.)*step(t,29.,17.)
     arm['at']=V(arm['at'])+V((.075,-.044,.084))*reach
     arm['pole']=V(arm['pole']).lerp(V((-.329,.76,-.471)),reach*.83)
     if 'sash' in sc().get('Variant','').split('+'):
      # At the first pivot the lower end of the sash swings forward.
      arm['at']+=V((-.012,-.023,.002))*step(t,11.,18.)*step(t,26.,20.)
    if not left and side=='L':
     drop=step(t,1.,14.)*step(t,27.,17.)
     arm['at']=V(arm['at'])+V((.008,.012,-.019))*drop
    if 'aftertouch' in sc().get('Variant','').split('+'):
     # The lower edge of the glove settles closer to the leather belt.
     # Her inner arm opens only after the cloth has cleared her knee.
     u=step(t,-18.,3.)*step(t,35.,21.)
     if not left:
      arm['at']=V(arm['at'])+u*V((-.016,-.004,-.016) if side=='L' else (.011,-.002,-.008))
      arm['pole']=V(arm['pole']).lerp(V((.073 if side=='L' else -.048,.92,-.31)),.34*u)
     elif side=='L':
      arm['at']=V(arm['at'])+step(t,5.,13.)*step(t,32.,22.)*V((-.013,-.003,-.001))
 return q


def separate(a,side,g,forearm):
 t=g['release']
 leadout='remnant' in sc().get('Variant','').split('+')
 before=step(t,-29. if side=='R' else -26.,-12. if a.edition==35 else -6.) if leadout else 0.
 # Palm tangent and thumb normal in character space; the outside hands
 # fall from the sash and buckle at different speeds after the cut.
 if a.edition==35:
  if side=='R':
   lead,lag,until=15.,13.,22.
   tip=(.249,-.234,-.952);pole=(.839,-.427,.375)
   curl=(.24,.058,.109,.141,.171);fan=(1.87,.17,-6.1,-13.2)
  else:
   lead,lag,until=10.,14.,29.
   tip=(.103,-.279,-.948);pole=(-.39,-.91,.214)
   curl=(.291,.091,.174,.217,.248);fan=(2.06,.17,-5.91,-14.3)
 elif side=='R':
  lead,lag,until=12.,11.,24.
  tip=(-.179,-.212,-.927);pole=(-.21,-.98,.12)
  curl=(.193,.085,.134,.163,.182);fan=(2.47,-.47,-6.051,-12.36)
 else:
  lead,lag,until=19.,15.,22.
  tip=(-.167,-.312,-.951);pole=(-.721,-.681,.317)
  curl=(.214,.094,.172,.192,.247);fan=(3.41,.23,-5.8,-12.83)
 if g.get('linger'):
  if a.edition==35 and side=='R':
   reach=step(t,3.,16.)*step(t,29.,17.)
   tip=V(tip).lerp(V((.678,-.088,-.734)),reach)
   pole=V(pole).lerp(V((.773,-.157,.723)),reach)
   curl=(.192,.073,.097,.154,.243)
   fan=(1.7,-.25,-6.32,-13.97)
   lead=9.
  if a.edition==35 and side=='L':
   tip=(.052,-.292,-.945);pole=(-.331,-.913,.205)
   curl=(.223,.104,.117,.139,.158)
  if a.edition==3 and side=='L':
   tip=(.005,-.172,-.986);pole=(-.272,-.939,.294)
   curl=(.154,.059,.124,.146,.218)
   lead=15.
  press=lerp(.82*before,1.,step(t,1.,lag-2.))*step(t,until+14.,until-1.)
  op=(5.41,13.62) if a.edition==35 else (7.5,17.2)
  if 'aftertouch' in sc().get('Variant','').split('+'):
   # Let the fingers follow one another from the ulnar side as the
   # other person recedes. Keep the thumb clear of the flexing palm.
   if a.edition==3:
    op=(10.36,25.6) if side=='L' else (9.66,22.12)
    h=step(t,-12.,7.)*step(t,31.,22.)
    fan=(4.11,-2.417,-11.7,-20.8)
    curl=(.186,.092+.081*h,.131+.097*h,.193+.085*h,.246+.049*h) if side=='L' else (.189,.089+.051*h,.141+.064*h,.186+.1*h,.215+.09*h)
   else:
    op=(7.64,19.47) if side=='R' else (8.1,21.51)
    fan=(2.73,-1.07,-8.41,-16.18)
    if side=='L':
     h=step(t,-6.,14.)*step(t,36.,26.)
     curl=(.176,.084+.081*h,.132+.112*h,.16+.147*h,.184+.158*h)
    else:curl=(.167,.061,.102,.128,.186)
  if 'loosen' in sc().get('Variant','').split('+'):
   # Keep the thenar web at its neutral thickness. Flex the two free
   # thumb joints a little later, as the fingers draw together.
   slow=step(t,-15.,6. if side=='L' else 10.)*step(t,33.,23.)
   if a.edition==3:
    op=(7.03,16.72) if side=='L' else (7.92,16.92)
    fan=(10.36,-3.57,-14.86,-26.68)
    fold=(.16+.113*slow,.199+.111*slow)
    if 'buckle' in sc().get('Variant','').split('+'):
     # Index out, last fingers loosely folded. No compression of the
     # glove seam at the root of the thumb.
     curl=(.129 if side=='L' else .154,)+curl[1:]
     op=(7.19,17.21) if side=='L' else (7.04,16.03)
     fold=(.033+.023*slow,.158+.176*slow)
   else:
    op=(7.28,17.34) if side=='R' else (5.61,13.82)
    fan=(4.77,-2.47,-9.74,-17.51) if side=='R' else (8.94,-2.53,-12.306,-22.703)
    fold=(.035,.102) if side=='R' else (.141+.093*slow,.141+.047*slow)
   g['thumb_flex']=tuple(x*press for x in fold)
  g['opposition']=patch(g.get('opposition',(0.,0.)),op,press)
 b=step(t,until+16.,until)
 u=lerp((.337 if a.edition==3 and side=='L' else .621)*before,1.,step(t,1.,lead))*b
 if 'rotation' not in g:
  for attr,axis in [('fingers',tip),('thumb',pole)]:
   g[attr]=V(g[attr]).normalized().slerp(V(axis).normalized(),u)
  if 'followthrough' in sc().get('Variant','').split('+'):
   # As the elbow passes the hip, carry the palm with the forearm
   # before allowing the fingertips to trail it. Parallel transport
   # the thumb so the wrist doesn't spin about the corrected axis.
   own=lerp(.784*before,1.,step(t,0.,10.))*step(t,38.,24.)
   p=V(g['fingers']).normalized()
   turn=p.angle(forearm)
   limit=rad(19.7 if a.edition==35 and side=='R' else 15.)
   follow=1.-limit/sqrt(turn*turn+limit*limit)
   tangent=p.slerp(forearm,follow*own)
   g['thumb']=p.rotation_difference(tangent)@V(g['thumb'])
   g['fingers']=tangent
 rest=g.get('fan',[(3.33-i)*g.get('spread',1.25)-g.get('adduct',0.)*(0,0,0,.044,.278,1.)[i] for i in range(2,6)])
 v=lerp(.932*before,1.,step(t,1.,lag))*b
 g['curl']=patch(g['curl'],curl,v)
 g['fan']=patch(rest,fan,v)

