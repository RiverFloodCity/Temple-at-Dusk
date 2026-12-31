"""Nonmusical sound stage. 48 kHz, F32 mix, deterministic synthesis, no sample library.
The room model is a perspective device. Its six reflecting boundaries are a local
approximation of the first hard surfaces, not the whole palace's bounding box.
"""
from pathlib import Path
from functools import lru_cache
import csv,os,math,json,subprocess,zlib
from itertools import product
import numpy as np
import scipy.signal as sig
from scipy.ndimage import maximum_filter1d, uniform_filter1d
import soundfile as sf
HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
TEMP=ROOT/'sound'

FS=48000
TAU=math.pi*2.
def db(d):return 10.**(d*.05)
def level(d):return 20.*np.log10(np.maximum(1.e-10,d))
def nsm(d):return int(round(d*FS))
def secs(d):return np.arange(nsm(d),dtype='f')*(1./FS)
def rng(k):return np.random.default_rng(zlib.crc32(('Temple / '+str(k)).encode('utf-8')))
def rms(x):return np.sqrt(np.mean(x*x,dtype=np.float64)+1.e-18)
def unit(x):return x/rms(x)
def peak(x):return float(np.max(np.abs(x)))
def gain(x):
 # Loudest 50 ms, with a crest constraint for short clacks.
 w=FS//20
 b=x.reshape((len(x),-1))
 n=(len(x)//w)*w
 if n==0:return rms(x)
 band=np.mean((b[:n]*b[:n]).reshape(len(b[:n])//w,-1),axis=1)
 return max(np.sqrt(band.max()),peak(b)/12.,1.e-9)
def step(t,a,b):
 u=np.clip((t-a)/(b-a),0.,1.)
 return (3.-2.*u)*u*u
def taper(t,a,b):
 return step(t,0.,max(.0001,a))*step(t,t[-1],t[-1]-max(.0001,b))
def envelope(t,knots):
 return np.interp(t,*zip(*knots)).astype('f')
def curve(t,x,y):
 return np.interp(t,x,y).astype('f')
def follow(t,signal):
 return curve(t,np.arange(len(signal))/24,signal)
def slow(t,R,cps=1.):
 k=math.ceil(t[-1]*cps)+5
 u=np.linspace(-1./cps,t[-1]+1./cps,k)
 z=R.normal(size=k)
 v=np.searchsorted(u,t)-1
 return (z[v]+(z[v+1]-z[v])*step(t,u[v],u[v+1])).astype('f')
def sine(t,freq,p=0.):
 if np.ndim(freq):return np.sin(TAU/FS*np.cumsum(freq,dtype=np.float64)+p).astype('f')
 return np.sin(t*(TAU*freq)+p)
def shape(t,attack,fall):
 return (1-np.exp(-t/attack))*np.exp(-t/fall)
@lru_cache(None)
def butter(lo,hi,order=2):
 if lo<=0:return sig.butter(order,hi,fs=FS,btype='low',output='sos')
 if hi>=FS*.49:return sig.butter(order,lo,fs=FS,btype='high',output='sos')
 return sig.butter(order,(lo,hi),fs=FS,btype='band',output='sos')
def filt(x,lo,hi,order=2):
 return sig.sosfilt(butter(lo,hi,order),x,axis=0).astype('f')
def air(t,R,lo=40.,hi=18000.,order=2):
 return unit(filt(R.standard_normal(len(t),dtype='f'),lo,hi,order))
def ring(x,hz,q=6):
 return sig.lfilter(*sig.iirpeak(float(hz),q,fs=FS),x).astype('f')
def granular(t,R,count,fall=.001):
 pulse=np.zeros(len(t),dtype='f')
 j=R.integers(0,len(t),size=int(count))
 np.add.at(pulse,j,R.standard_normal(len(j),dtype='f'))
 u=sig.lfilter([1.],[1.,-np.exp(-1/(FS*fall))],pulse).astype('f')
 return unit(u)
def position(q,wave,at):
 offset=nsm(at)
 n=min(len(wave)-max(-offset,0),len(q)-max(0,offset))
 if n<=0:return
 q[max(0,offset):max(0,offset)+n]+=wave[max(0,-offset):max(0,-offset)+n]
def pair(x,pan):
 pan=np.clip(pan,-.965,.965)
 return np.column_stack((x*np.sqrt(1-pan),x*np.sqrt(1+pan))).astype('f')
def stereo(t,R,lo,hi,width=.5):
 c=air(t,R,lo,hi)
 return np.column_stack([c*(1-width)+width*air(t,R,lo,hi) for _ in range(2)])
def perturb(t,R,magnitude=1.):
 return magnitude*(.54*slow(t,R,.8)+.33*slow(t,R,3.5)+.13*slow(t,R,16.))
# Sequence span, widths to nearest architectural returns, low/mid/high T60, open planes.
ROOMS={
 'deck':(24,24,(53.7,49.4,31.),(2.46,1.55,.87),'ya'),
 'aloft':(23,23,(21.6,37.5,32.),(1.47,1.11,.748),'ya'),
 'street':(1,2,(118.,158.,68.),(2.28,1.64,.91),'ya'),
 'gate':(3,4,(23.,16.,18.),(3.16,2.2,1.07),'y'),
 'nave':(5,6,(27.9,67.4,29.9),(5.47,3.96,2.07),''),
 'library':(7,9,(11.1,46.5,14.8),(3.13,2.11,.995),''),
 'school':(10,12,(21.66,19.26,8.4),(2.86,2.32,1.28),''),
 'garden':(12,25,(23.,28.,25.),(2.26,1.67,.87),'ya'),
 'cell':(14,14,(9.3,7.8,5.6),(2.49,1.78,.96),''),
 'cabin':(15,15,(3.65,3.44,3.17),(1.13,.791,.422),''),
 'spire':(15,18,(17.3,16.34,6.8),(2.23,1.72,.92),''),
 'pier':(26,21,(12.3,26.,8.4),(2.48,1.86,.99),'y'),
 'evening':(22,22,(108.,122.,60.),(3.01,2.44,1.24),'ya')}
def reflections(room):
 # Image sources to third order plus a decorrelated, multi-band diffuse field.
 _,_,size,decays,opened=ROOMS[room];R=rng('IR '+room)
 dims=np.asarray(size);E=np.array([.487*size[0],.304*size[1],1.642])
 S=np.array([.39*size[0],.58*size[1],.732])
 if room=='cabin':S[2]=1.275
 direct=np.linalg.norm(S-E)
 pos=secs(decays[0]*1.07)
 y=np.zeros((len(pos),2),dtype='f')
 def impulse(F,t,weight):
  j=int(FS*t)
  if j>0 and j<len(F)-1:
   part=t*FS-j
   F[j]+=weight*(1.-part);F[j+1]+=weight*part
 for ax in product(range(-3,4),repeat=3):
  k=np.abs(ax).sum()
  if not k or k>3:continue
  if ('y' in opened and ax[1]) or ('a' in opened and ax[2]>0):continue
  i=np.array(ax)
  loc=dims*(i+(i%2))+S*(1.-2*(i%2))
  for c in (0,1):
   e=E+np.array([(c-.5)*.174,0,0])
   distance=np.linalg.norm(e-loc)
   dt=(distance-direct)/343.
   if dt<.0023:continue
   gain0=(.771**k)*direct/distance*(1.+.35*(2*c-1)*(loc[0]-e[0])/distance)
   for j in range(5):
    impulse(y[:,c],dt+(0 if j==0 else R.uniform(.00068,.0074)),
            gain0*(.86 if j==0 else R.uniform(-.27,.38)))
 y=filt(y,66,6900)
 scatter=np.zeros_like(y)
 for lo,hi,decay,amt in [(44,293,decays[0],.106),(293,2480,decays[1],.319),(2480,10600,decays[2],.365)]:
  # Exponential pressure decay by three orders of magnitude. Energy builds away from the direct path.
  start=np.clip(.0024*min(size),.011,.066)
  env=step(pos,start,start*2.93)*np.exp(-6.908*(pos-start)/decay)
  for c in (0,1):scatter[:,c]+=air(pos,R,lo,hi)*env*amt
 def norm(y):
  return y/np.maximum(np.linalg.norm(y,axis=0,keepdims=True),1.e-8)
 return .431*norm(norm(y)*.57+norm(scatter)*.821)

def dust(t,R,open_air):
 # Breath length gusts, independent turbulent vorticity, treble sliding up with wind speed.
 k=step(t,-.17,.941)*step(t,t[-1]+.25,t[-1]-.66)
 g1=slow(t,R,.47);g2=slow(t,R,.159);g3=slow(t,R,1.6)
 gust=.62+.16*g2+.131*g1+.051*g3
 gust=gust.clip(.17,1.14)
 rv=stereo(t,R,31,112,.491)*.92
 mid=stereo(t,R,94,377,.71)*.482+stereo(t,R,374,1058,.47)*.173
 hiss=stereo(t,R,752,2340,.721)*.125+stereo(t,R,2157,7354,.743)*.093
 return (rv+mid*gust[:,None]+hiss*(gust*open_air)[:,None]**1.457)*(gust*k)[:,None]
def interior(t,R,weight=1.):
 # Ventilation across lattices; subtly hollow penthouse air.
 sweep=1.+perturb(t,R,.17)
 plank=stereo(t,R,37,105,.44)*.7+stereo(t,R,125,321,.58)*.41+stereo(t,R,362,1611,.65)*.16
 breeze=stereo(t,R,1109,6802,.71)*.114*weight
 low=R.uniform(62,127)
 motor=unit(ring(R.standard_normal(len(t),dtype='f'),low,6.1))
 return (plank+(motor*.25)[:,None]+breeze)*(sweep*taper(t,.67,.9))[:,None]
def distant(t,R,speed=1.):
 # Several unrelated, slightly asymmetrical waves of engine activity just beyond the windows.
 u=R.uniform
 y=np.zeros((len(t),2),dtype='f')
 for j in range(round(len(t)/FS*.87)+2):
  d=u(2.6,6.31)/speed;w=secs(d)
  at=u(-d*.81,t[-1]-.41)
  a=u(-.7,.27);b=u(.44,.93)
  left=R.uniform()>.49
  p=a+(b-a)*step(w,0,d)
  p=p if left else -p
  x=step(w,0,d*u(.34,.61))*step(w,d,d*u(.413,.586))
  v=u(52.,196.)
  lo=air(w,R,v*.682,v*1.09,2)
  whirr=air(w,R,v*1.453,v*1.99,2)*.49+air(w,R,355,805,2)*.14
  coarse=air(w,R,613,2342)*.094+air(w,R,3211,6427)*.048
  z=lo+whirr+coarse
  mod=1.+.021*slow(w,R,.9)
  z+=sine(w,v*(1.106-.232*step(w,.12,d-.11))*mod)*u(.13,.388)
  position(y,pair(z*x*(1.+.09*slow(w,R,13.))*u(.37,1.24),p),at)
 return y*taper(t,.73,.926)[:,None]
def turbofan(t,R,sweep,scale=1.,soft=1.):
 # A filtered turbulent fan and a slowing toothed compressor. Quasi-periodic pressure peaks,
 # detuned by the changing speed and by airflow, rather than by a composed pitch sequence.
 w=sine(t,scale*(21.11+.7*slow(t,R,3.55))*sweep)
 uneven=1.+.041*slow(t,R,1.8)+.009*slow(t,R,21.)
 pressure=air(t,R,32,136)*.94+air(t,R,119,443)*.78
 turbine=scale*(67.78+2.9*slow(t,R,.74))*sweep
 fundamental=sine(t,turbine*uneven,.51)
 roar=pressure*(1.+.13*w+.083*fundamental)+fundamental*.629
 high=air(t,R,472,1527)*.26+air(t,R,1189,4700)*.167+air(t,R,4500,11500)*.075
 for k,g in [(2.073,.212),(3.721,.137),(6.146,.085),(13.477,.034)]:
  freq=turbine*k*(1.+.003*slow(t,R,4.4))
  tone=sine(t,freq,R.uniform(0,TAU))
  high+=tone*g*(.6+.327*slow(t,R,6.1))
 y=roar+high*(1.31*soft)
 return np.tanh(y*(.421+.117*step(sweep,.81,1.25)))*(1.+.17*perturb(t,R,.91))
def fly(stage,at,d,vol,pan0,pan1,room,scale,focus=.48,fog=1.,beacon='passing flight',shot=None):
 # First messenger and outbound use the actual camera-facing tracks.
 R=rng(str(at)+beacon)
 t=secs(d)
 near=d*focus
 x=(t-near)/(.19*d)
 bend=x/(1+x*x)**.5
 if shot:
  q=shots(shot);car=q['delta'] if shot==24 else q['transit'][0]
  vi,dp,uv,dist,pan=project(q,car)
  u=t+at-CUT[shot]
  turn=curve(u,np.arange(len(pan))/24,uv[:,0])
  pan=np.clip(turn*.67,-.82,.82)
  speed=np.gradient(dist)*24
  f=curve(u,np.arange(len(speed))/24,speed)
  sweep=(343./(343.+f.clip(-137,192)*.727))*(.99-.067*bend)
 else:
  pan=pan0+(pan1-pan0)*step(t,.065*d,.884*d)
  sweep=1.-.19*bend
  turn=bend*1.18
 y=turbofan(t,R,sweep,scale,fog)
 env=(1./(1.+(.97*x)**2))**.863*taper(t,.16*d,.26*d)
 if shot:env=env*(.38+.62*np.exp(-.881*turn**2))
 stage.put(at,y*env,vol,pan,room,-8.36,beacon,lp=360+8540*fog)
 w=air(t,R,46,248,2)+.333*air(t,R,260,614)
 stage.put(at+.115,w*taper(t,.21*d,.38*d)*(1.+.084*slow(t,R,3.15)),vol-6.7,
           -.44*pan,room,-4.,'wake from '+beacon,lp=901)
def examine(path):
 import re
 p=subprocess.run(['ffmpeg','-nostdin','-v','info','-hide_banner','-threads','2','-i',str(path),'-vn','-af','ebur128=peak=true:framelog=verbose','-f','null','-'],capture_output=True,text=True,check=True)
 s=p.stderr.rsplit('Summary:',1)[-1]
 def get(k):return float(re.search(k+r':\s+(-?\d+\.\d+)',s).group(1))
 return {'integrated':get('I'),'range':get('LRA'),'peak':get('Peak')}
def limit(x,goal=-2.45):
 # Feed-forward linked release with 5.5 ms look-ahead.
 a=np.maximum(1.e-8,np.max(np.abs(x),axis=1))
 h=maximum_filter1d(a,nsm(.015))
 g=np.minimum(1.,db(goal)/h)
 j=uniform_filter1d(g,nsm(.009))
 for k,amount in [(.033,.25),(.092,.66)]:
  j=np.minimum(j,uniform_filter1d(g,nsm(k))*(1-amount)+amount)
 print('limiter fraction',round(float(np.mean(j<.96)),5),'deepest dB',round(float(level(j.min())),2),flush=True)
 return x*j[:,None]
