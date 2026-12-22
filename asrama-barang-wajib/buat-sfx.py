"""Kesan bunyi dijana dengan kod (bukan ElevenLabs). Jalankan: python3 buat-sfx.py"""
import numpy as np, wave
SR=44100; rg=np.random.default_rng(7)
def T(d): return np.arange(int(SR*d))/SR
def simpan(n,x,puncak=.8):
    x=x/np.max(np.abs(x))*puncak; f=int(SR*.004); x[:f]*=np.linspace(0,1,f); x[-f*4:]*=np.linspace(1,0,f*4)
    w=wave.open(f'assets/audio/sfx-{n}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
def sapu(f): return np.sin(2*np.pi*np.cumsum(f)/SR)
def tapis(x,lo,hi):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);X*=1/(1+(f/hi)**6)*(1-1/(1+(f/max(lo,1))**4));return np.fft.irfft(X,len(x))
def loceng(d,fs,dc): t=T(d);return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*dc*(1+i*.5)) for i,(f,a) in enumerate(fs))
t=T(.16); simpan('pop',sapu(300+650*(t/.16)**.6)*np.exp(-t*24))
t=T(.45); n=rg.normal(size=len(t)); e=np.sin(np.pi*(t/.45))**2; k=(t/.45); simpan('whoosh',(tapis(n,200,900)*(1-k)+tapis(n,700,3500)*k)*e,.7)
simpan('ting',loceng(.9,[(1568,1),(3136,.4),(4710,.18)],6)+np.concatenate([np.zeros(int(.09*SR)),loceng(.9,[(2093,1),(4186,.35)],6)[:-int(.09*SR)]]))
t=T(.28); simpan('kertas',tapis(rg.normal(size=len(t)),1500,8000)*(np.exp(-((t-.05)/.03)**2)+.8*np.exp(-((t-.16)/.05)**2)))
t=T(.3); simpan('debuk',sapu(150*np.exp(-t*9)+45)*np.exp(-t*14)+.25*tapis(rg.normal(size=len(t)),60,600)*np.exp(-t*40))
def klik(d,f): t=T(d);return (sum(np.sin(2*np.pi*g*t) for g in f)*.4+tapis(rg.normal(size=len(t)),1500,9000)*2)*np.exp(-t*75)
x=np.zeros(int(.34*SR));a=klik(.12,[1900,2900]);b=klik(.2,[900,1500,2600]);x[:len(a)]+=a*.6;o=int(.1*SR);x[o:o+len(b)]+=b;simpan('kunci',x)
x=np.zeros(int(.75*SR))
for i in range(7):
    d=.07+.04*rg.random();t=T(d);f0=400+500*rg.random();b=sapu(f0*(1+1.3*t/d))*np.sin(np.pi*t/d);o=int((i*.085+.02*rg.random())*SR);x[o:o+len(b)]+=b*(.5+.5*rg.random())
simpan('buih',x)
x=np.zeros(int(.7*SR))
for o,f in((0,1975),(.09,2637)):
    y=loceng(.6,[(f,1),(f*2.76,.3)],9);i=int(o*SR);x[i:i+len(y)]+=y
simpan('syiling',x)
x=np.zeros(int(1.5*SR))
for i,f in enumerate((523,659,784,1047)):
    y=loceng(1.1,[(f,1),(f*2,.4),(f*3,.15)],4.5);o=int(i*.1*SR);x[o:o+len(y)]+=y
simpan('tamat',x)
t=T(.38); simpan('boing',sapu(220+160*np.sin(2*np.pi*13*t)*np.exp(-t*6)+260*t)*np.exp(-t*8))
