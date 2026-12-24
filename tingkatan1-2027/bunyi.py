# Kesan bunyi disintesis sendiri (bukan ElevenLabs)
import numpy as np, wave
R=44100; g=np.random.default_rng(7)
def simpan(n,x):
    x=x/np.abs(x).max()*.8
    k=int(.004*R); x[:k]*=np.linspace(0,1,k); x[-k:]*=np.linspace(1,0,k)
    w=wave.open(f'assets/audio/sfx-{n}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
def jalur(d,lo,hi):
    n=int(d*R); X=np.fft.rfft(g.standard_normal(n)); f=np.fft.rfftfreq(n,1/R)
    return np.fft.irfft(X*np.exp(-((np.log(f+1)-np.log((lo*hi)**.5))/(np.log(hi/lo)/2))**2),n)
def T(d): return np.arange(int(d*R))/R
def loceng(f,d,t0,L):
    o=np.zeros(int(L*R)); t=T(d); s=sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*q) for m,a,q in[(1,1,6),(2.76,.35,11),(5.4,.12,18)]); i=int(t0*R); o[i:i+len(s)]+=s[:len(o)-i]; return o
t=T(.55); simpan('luncur',jalur(.55,500,3800)*np.sin(np.pi*t/.55)**2)
t=T(.2); crackle=(g.random(len(t))<.02)*g.standard_normal(len(t))
simpan('selak',jalur(.2,1800,8000)*np.exp(-((t-.06)/.04)**2)+crackle*np.exp(-t*20)*.5)
t=T(.22); simpan('tampal',np.sin(2*np.pi*(150*t-140*t*t))*np.exp(-t*28)+.5*jalur(.22,900,4500)*np.exp(-t*45)/2)
t=T(.16); simpan('pop',np.sin(2*np.pi*(380*t+2200*t*t))*np.exp(-t*30))
simpan('ting',loceng(1568,1.0,0,1.1)+.6*loceng(2349,.9,.07,1.1))
simpan('meriah',sum(loceng(f,1.2,i*.09,1.9) for i,f in enumerate([784,988,1175,1568,1976])))
