"""Greeting at the temple doors.
Two guards, one metal grip per guard, one hand free. Follow the wearer's
own shoulder and belt before beginning the lift. Frame time for the
guard on the far side includes the fourteen-frame response delay.
"""
from cast.motion import *

def greet(a,pose,side,f,close):
 si=-side
 main=side>0
 g=pose['arms']['R' if main else 'L']
 # The leading guard welcomes the company. Her partner acknowledges
 # the returning pupil with a second, shorter hand to the chest.
 rise=step(f,13 if main else 14,43 if main else 39)
 settle=step(f,86 if main else 81,57 if main else 53)
 arc=rise*settle
 turn=step(f,56,82)*step(f,121,94) if main else 0.
 leave=step(f,92,118) if main else step(f,58,83)
 lead=step(f,17.,47.)*step(f,89.,63.)
 show=step(f,59.,85.)*step(f,124.,97.) if main else 0.
 q=pulse(f,31.,14.)-.85*pulse(f,54.,14.)
 fade=1.-max(arc,turn)
 # The arm can only reach a measured length. Keep a soft 19° bend
 # at the glove, including the small sidestep near the threshold.
 fitted='baldric' in sc().get('Variant','').split('+')
 h=pose['pelvis']
 wrist=V((si*((.259 if main else .273)+.003*q),(-.097 if main else -.124)-.011*q,.94 if main else .943))
 drape='palmfold' in sc().get('Variant','').split('+')
 if drape:wrist+=V((si*(.046 if main else .035),-.043 if main else -.019,.014))
 elif fitted:wrist+=V((si*(.05 if main else .042),-.038 if main else -.018,.014))
 wrist+=V((h.x*.81,h.y,h.z*.92))
 wrist+=V((si*.013,-.031,.009))*leave
 if drape:wrist.x-=si*(.012 if main else .016)*leave
 if 'guardseam' in sc().get('Variant','').split('+'):wrist.x+=si*(.0091 if main else .0079)
 chest=V((si*(.126 if main else .153),-.326 if main else -.314,1.299 if main else 1.248))
 g['at']=wrist.lerp(chest,arc).lerp(V((si*.422,-.321,1.147)),turn)
 # Arc over the raised edge of the belt on the way up, palm leading
 # the sleeve as it falls back toward the hip.
 g['at'].y-=.119*arc*(1.-arc)*4.*(1.-turn)+.043*turn*(1.-turn)*4.
 g['at'].x+=si*(.027*pulse(f,25.,13.)+.017*pulse(f,110.,12.))
 g['pole']=V((si*.202,.749,-.682)).lerp(V((si*.674,.321,-.892)),1.-fade)
 if fitted:g['pole']=V((si*.422,.749,-.682)).lerp(V((si*.674,.321,-.892)),1.-fade)
 g['around']=(.08 if fitted else .63)*fade
 if drape:
  g['pole']=V((si*(.346 if main else .284),.749,-.682)).lerp(V((si*.674,.321,-.892)),1.-fade)
  g['around']=.17*fade
 g['reserve_bend']=fade
 g['lift']=(0.,.002*fade,-.005*fade)
 g['fingers']=blend3(blend3(((.113 if drape else .037)*si,-.183,-1.),(-.813*si,-.247,.496),lead),(.421*si,-.928,.033),show)
 g['thumb']=blend3(blend3((-.278*si,-.943,.191),(.26*si,-.481,.852),lead),(.882*si,.393,.462),show)
 g['curl']=tuple(lerp(u,v,max(lead,show)) for u,v in zip((.274,.173,.231,.286,.351),(.242,.111,.168,.227,.337)))
 g['spread']=.806+.438*show


def sentry(a,si,S,grip,axis,turn):
 from cast.props import hold
 # Raise the handle into the crook of the glove, then let the
 # elbow settle near the waist. The haft stays ahead of the hem.
 grip=V(grip)+V((-.023*si,-.02,.038))
 axis=V(axis)+V((-.044*si,-.211,0))
 return hold(a,grip,axis,qq(Z,30.*si)@(-Y),s=S,pole=(.183*si,.428,-.887))

def forearm(a,n,t):
 if a.edition!=16 or 'baldric' not in sc().get('Variant','').split('+'):return 1.
 # Reduce the radius inside the bracer too.
 if n=='Vambrace':return .85
 return 1.-(.179 if n=='Under sleeve' else .165)*step(t,.4,1.18)

