"""Kesan bunyi asli, disintesis sendiri (tiada hak cipta pihak lain)."""
import numpy as np,subprocess,pathlib
from numpy import pi,sin,exp
SR=44100;P=pathlib.Path(__file__).resolve().parent.parent/'assets/audio';R=np.random.default_rng(7)
T=lambda d:np.arange(int(d*SR))/SR
def lulus(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);F*=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4);return np.fft.irfft(F,len(x))
def simpan(n,x,pudar=.03):
    k=int(pudar*SR);x=x.copy();x[:200]*=np.linspace(0,1,200);x[-k:]*=np.linspace(1,0,k);x=x/np.abs(x).max()*.8
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',str(P/f'sfx-{n}.mp3')],input=x.astype('f4').tobytes(),check=True)
hng=lambda d:R.standard_normal(int(d*SR))
def desir(d,a,b):
    n=hng(d);t=T(d);y=np.zeros_like(t);N=24
    for i in range(N):
        c=(i+.5)/N;w=exp(-((t/d-c)*N/1.2)**2);f=a*(b/a)**c;y+=lulus(n,f*.6,f*1.6)*w
    return y*sin(pi*t/d)**1.5
simpan('desir',desir(.75,350,2200))
simpan('desir-turun',desir(.8,2200,300))
t=T(1.7) # dinding dibelah: dengung naik + desir + hentak lembut
f=np.cumsum(120+520*(t/1.7)**2)/SR;x=.35*sin(2*pi*f)*sin(pi*t/1.7)+.6*desir(1.7,500,4200)/.5;simpan('belah',x)
t=T(.7);simpan('hentak',sin(2*pi*np.cumsum(55+70*exp(-t*22))/SR)*exp(-t*8)+.25*lulus(hng(.7),200,1500)*exp(-t*28))
t=T(1.0) # jam loceng dua gong
x=np.zeros_like(t)
for i in range(18):
    s=t-i*.052;g=(s>0);fr=[2150,2480][i%2];x+=g*exp(-np.maximum(s,0)*22)*(sin(2*pi*fr*s)+.5*sin(2*pi*fr*2.76*s)+.25*sin(2*pi*fr*5.4*s))
simpan('jam-loceng',x,.12)
t=T(1.6);x=lulus(hng(1.6),250,1400)*(.35+.65*np.maximum(0,sin(2*pi*1.6*t))**2)+.35*sin(2*pi*98*t)*(1+.3*sin(2*pi*9*t));simpan('mesin-basuh',x*sin(pi*t/1.6)**.6,.3)
t=T(.75) # wisel: dua tiupan, bergetar
e=np.where(t<.17,1,0)+np.where((t>.25)&(t<.72),1,0);e=np.convolve(e,np.ones(700)/700,'same')
simpan('wisel',e*(sin(2*pi*np.cumsum(2750+130*np.sign(sin(2*pi*32*t)))/SR)+.12*lulus(hng(.75),2000,5000)))
t=T(.9);x=np.zeros_like(t) # sudu garfu
for s0,fr,a in [(.02,3100,1),(.2,4200,.6),(.33,3600,.8),(.6,4700,.5)]:
    s=t-s0;x+=a*(s>0)*exp(-np.maximum(s,0)*26)*sum(sin(2*pi*fr*k*np.maximum(s,0))/(j+1) for j,k in enumerate((1,1.51,2.43)))
simpan('sudu',x)
t=T(1.0);x=np.zeros_like(t) # goresan pensel
for s0,d in [(.03,.16),(.24,.12),(.4,.22),(.7,.2)]:
    e=np.clip((t-s0)/.02,0,1)*np.clip((s0+d-t)/.04,0,1);x+=e*(1+.4*sin(2*pi*37*t))
simpan('pensel',x*lulus(hng(1.0),2200,7000))
t=T(3.6);x=np.zeros_like(t) # cengkerik malam
for a,fr,pr,ph in [(1,4300,.78,.1),(.5,4900,.95,.45)]:
    u=(t+ph)%pr;x+=a*sin(2*pi*fr*t)*(u<.28)*np.maximum(0,sin(2*pi*u/.056))
simpan('cengkerik',x*np.minimum(1,t/.5),.9)
t=T(.12);simpan('suis',(exp(-t*90)*lulus(hng(.12),1500,6000)+.6*exp(-t*60)*sin(2*pi*240*t)),.02)
