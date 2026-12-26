"""Kesan bunyi disintesis dengan kod (bukan ElevenLabs). Keluaran: assets/audio/sfx-*.wav"""
import numpy as np, wave
R=44100; g=np.random.default_rng(7)
def lp(x,f):  # tapisan laluan rendah melalui FFT
    X=np.fft.rfft(x);q=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(X/(1+(q/f)**4),len(x))
def simpan(n,x,puncak=.8):
    x=x/np.abs(x).max()*puncak;k=min(400,len(x)//4);x[-k:]*=np.linspace(1,0,k)
    with wave.open(f'assets/audio/sfx-{n}.wav','wb') as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((x*32767).astype('<i2').tobytes())
def T(d):return np.arange(int(R*d))/R
def debuk(d,f0,f1,b,turun):
    t=T(d);f=f1+(f0-f1)*np.exp(-t*25);return np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-t*turun)+lp(g.normal(size=len(t)),b)*np.exp(-t*turun*1.6)*1.6
simpan('beg',debuk(.4,170,70,900,14))
t=T(.75);sofa=debuk(.75,120,48,500,8)
# sofa: hembusan kusyen + spring kecil
sofa+=lp(g.normal(size=len(t)),2200)*np.clip((t-.06)*20,0,1)*np.exp(-t*7)*.7
sofa+=.25*np.sin(2*np.pi*(210*t+6*np.sin(2*np.pi*13*t)))*np.exp(-t*6)*(t>.08)
simpan('sofa',sofa)
t=T(1.1);e=np.sin(np.pi*np.clip(t/1.1,0,1))**1.5
gar=np.maximum(0,np.sin(2*np.pi*np.cumsum(30-6*t)/R))**3
simpan('dengkur',(lp(g.normal(size=len(t)),700)*3*gar+.5*gar*np.sin(2*np.pi*95*t))*e,.7)
