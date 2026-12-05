import numpy as np, json, subprocess, wave
import scipy.io.wavfile as wf
from scipy.signal import lfilter
VOICE='voice.mp3'   # path to your voiceover
SR=44100
subprocess.run(['ffmpeg','-v','error','-y','-i',VOICE,'-ac','1','-ar',str(SR),'voice.wav'],check=True)
v=np.frombuffer(wave.open('voice.wav').readframes(10**9),dtype=np.int16).astype(np.float64)/32768
N=len(v);ST=json.load(open('starts.json'))['starts'];TOT=N/SR
rng=np.random.RandomState(1)
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/SR);return lfilter([1-a],[1,-a],x)
def hp(x,fc): return x-lp(x,fc)
def env(n,a=.005,d=.2):
    t=np.arange(n)/SR;return np.minimum(t/a,1)*np.exp(-t/d)
def put(track,t,x,g=1.0):
    i=int(t*SR)
    if i>=len(track):return
    j=min(len(track),i+len(x));track[i:j]+=x[:j-i]*g
def sine(f,n,ph=0): return np.sin(2*np.pi*f*np.arange(n)/SR+ph)
def saw(f,n): return 2*((f*np.arange(n)/SR)%1)-1
def kick(): n=int(.3*SR);t=np.arange(n)/SR;f=45+90*np.exp(-t*30);return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9)
def snare(): n=int(.2*SR);return hp(rng.randn(n),1500)*np.exp(-np.arange(n)/SR*25)*.6
def pluck(f,d=.35): n=int(d*SR);return lp(saw(f,n)+saw(f*1.005,n),900)*env(n,.003,.12)
def brass(f,d):
    n=int(d*SR);t=np.arange(n)/SR;x=sum(saw(f*m,n) for m in(1,1.004,.996))/3
    return lp(x,1100)*np.minimum(t/.05,1)*np.exp(-t/(d*.9))
music=np.zeros(N+SR)
bpm=108;bt=60/bpm;stop=ST[28]-0.03
i=0
while i*bt<stop:
    t=i*bt;m=i%4
    if m in(0,2): put(music,t,kick(),1.0)
    if m in(1,3): put(music,t,snare(),.9)
    put(music,t+bt/2,snare(),.18) if m==3 else None
    root=65.41 if (i//4)%2==0 else 49.0
    put(music,t,pluck(root*(1.5 if m%2 else 1)),.9);put(music,t+bt/2,pluck(root*2,.2),.45)
    if m==0:
        ch=(130.8,155.6,196.0) if (i//4)%2==0 else (98.0,123.5,146.8)
        for f in ch: put(music,t,brass(f,bt*3.6),.28)
    i+=1
mask=np.ones(len(music));k=int(stop*SR);mask[k:]=0;mask[k-int(.05*SR):k]=np.linspace(1,0,int(.05*SR));music*=mask
dn=int((TOT-ST[28]+.5)*SR);t=np.arange(dn)/SR
drone=(sine(65.4,dn)+.5*sine(98,dn))*np.minimum(t/1.5,1)*.35
put(music,ST[28],drone,1.0)
sfx=np.zeros(N+SR)
def whoosh(d=.45,up=True):
    n=int(d*SR);x=hp(lp(rng.randn(n),3000),300);e=np.sin(np.linspace(0,np.pi,n))**1.5;return x*e
def pop_(f=700): n=int(.12*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*np.cumsum(f*(1+3*np.exp(-t*60)))/SR)*np.exp(-t*30)
def chime(f,d=1.0): n=int(d*SR);t=np.arange(n)/SR;return (sine(f,n)+.4*sine(f*2.01,n)+.2*sine(f*3.02,n))*np.exp(-t*3.5)
def thud(f=70,d=.35): n=int(d*SR);t=np.arange(n)/SR;return sine(f,n)*np.exp(-t*12)+hp(rng.randn(n),100)*np.exp(-t*50)*.5
def bang(): n=int(.7*SR);t=np.arange(n)/SR;return (rng.randn(n)*np.exp(-t*14)+sine(60,n)*np.exp(-t*8)*.8)
def boom(): n=int(1.2*SR);t=np.arange(n)/SR;return lp(rng.randn(n),400)*np.exp(-t*4)+sine(45,n)*np.exp(-t*3)
def clink(f=2500): n=int(.15*SR);t=np.arange(n)/SR;return (sine(f,n)+.5*sine(f*1.5,n))*np.exp(-t*40)
def horn(f,d=.28): n=int(d*SR);t=np.arange(n)/SR;return lp(saw(f,n),1800)*np.minimum(t/.02,1)*np.minimum((d-t)/.03,1)
def baa(): n=int(.7*SR);t=np.arange(n)/SR;f=300+40*np.sin(t*40);return lp(saw(f.mean()*1.0,n)*(1+.3*sine(35,n)),900)*np.sin(np.linspace(0,np.pi,n))
def step(): return thud(110,.1)*.6
def cheer(d=2.0): n=int(d*SR);x=lp(hp(rng.randn(n),500),2500)*(1+.5*sine(7,n));return x*np.minimum(np.arange(n)/SR/.2,1)*np.exp(-np.arange(n)/SR/1.5)
def zing(): n=int(.5*SR);t=np.arange(n)/SR;return sine(500+900*t,n)*np.exp(-t*7)
def sting(): n=int(1.5*SR);t=np.arange(n)/SR;return (sine(55,n)+sine(110,n)*.5)*np.exp(-t*2.5)+lp(rng.randn(n),300)*np.exp(-t*6)*.5
def S(t,x,g=1): put(sfx,t,x,g)
for t in(0.0,5.0,20.6,29.1,35.5,57.0,64.1,72.8,77.4): S(t,whoosh(),.5)
S(5.65,pop_(500),.6)
for i in range(2):S(11.3+i*.35,pop_(600+i*200),.7)
S(14.1,thud(180,.2),.8);S(14.35,thud(160,.2),.8)
S(16.3,baa(),.35);S(16.9,baa(),.3);S(18.5,pop_(300),.8);S(18.65,pop_(340),.8)
S(24.74,zing(),.5);S(27.3,bang(),1.0);S(27.35,sine(140,int(.4*SR))*np.exp(-np.arange(int(.4*SR))/SR*8),.5)
S(31.35,chime(1500,.5),.7);S(32.9,thud(90,.3),1.0)
S(34.2,clink(2400),.8);S(34.35,clink(3000),.7);S(34.6,clink(2600),.7)
for j,f in enumerate((262,330,392,524)):S(36.0+j*.22,horn(f,.2),.5)
S(38.7,pop_(900),.7);S(40.8,horn(110,.9),.5);S(41.6,boom(),.8)
S(43.1,horn(262,.2),.4);S(45.2,horn(110,.9),.4)
for k in range(8):S(53.8+k*.62,thud(55,.2),.9)
for k in range(5):S(60.9+k*.25,step(),.7)
S(64.3,chime(1000,1.2),.8)
for k in range(15):S(66.85+k*.2,clink(1800+k*40),.45)
S(69.62,cheer(2.4),.6)
for k in range(6):S(69.7+k*.15,pop_(400+k*80),.6)
S(74.78,thud(60,.5),1.0);S(74.78,hp(rng.randn(int(.1*SR)),800)*.5,.7)
S(78.52,chime(1320,1.2),.8);S(78.55,chime(1760,1.2),.5)
S(ST[28],sting(),1.0);S(83.40,chime(1320,2.0),.7);S(83.42,chime(1760,2.0),.5)
def gated_rms(x,peakrel=40):
    w=int(.4*SR);h=int(.1*SR);r=np.array([np.sqrt(np.mean(x[i:i+w]**2)) for i in range(0,len(x)-w,h)])
    pk=r.max();g=r[r>pk*10**(-peakrel/20)];return np.sqrt(np.mean(g**2))
voice=np.concatenate([v,np.zeros(len(music)-N)])
vr=gated_rms(voice,30);vp=np.abs(voice).max()
mr=gated_rms(music,30);music*=0.5*vr/mr
sr_=gated_rms(sfx,30);sfx*=0.5*vr/sr_
pk=np.abs(sfx).max()
if pk>0.7*vp: sfx*=0.7*vp/pk
db=lambda a,b:20*np.log10(a/b)
print('voice gated RMS dBFS',round(20*np.log10(vr),1))
print('music vs voice dB',round(db(gated_rms(music,30),vr),2))
print('sfx vs voice dB',round(db(gated_rms(sfx,30),vr),2),'sfx peak/voice peak',round(np.abs(sfx).max()/vp,2))
mix=(voice+music+sfx)[:N]
wf.write('mix.wav',SR,(np.clip(mix,-1,1)*32767).astype(np.int16))
