"""Kesan bunyi dibuat dengan kod (tanpa ElevenLabs)."""
import numpy as np, wave
SR=44100; rg=np.random.default_rng(27)
def T(d): return np.arange(int(SR*d))/SR
def simpan(n,a,puncak=.8):
    a=a/np.abs(a).max()*puncak; f=min(300,len(a)//8); a[-f:]*=np.linspace(1,0,f)
    with wave.open(f'assets/audio/sfx-{n}.wav','wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a*32767).astype('<i2').tobytes())
def sapuan(d,f0,f1,pusat=.45,q=.6):
    """hingar ditapis (state-variable) dengan frekuensi yang bergerak"""
    t=T(d); x=rg.normal(size=len(t)); f=f0*(f1/f0)**(t/d); lo=bp=0.; o=np.empty(len(t))
    for i in range(len(t)):
        g=2*np.sin(np.pi*f[i]/SR); lo+=g*bp; hi=x[i]-lo-q*bp; bp+=g*hi; o[i]=bp
    u=t/d; return o*np.where(u<pusat,(u/pusat)**2,((1-u)/(1-pusat))**1.6)
def pop(f=520,d=.13):
    t=T(d); return np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t*60)))/SR)*np.exp(-t*34)
simpan('helai',sapuan(.34,900,3600,.3,.9))
simpan('whoosh',sapuan(.7,250,2600,.65))
simpan('pop',pop())
t=T(.07); simpan('tik',np.sin(2*np.pi*1750*t)*np.exp(-t*90)+.25*rg.normal(size=len(t))*np.exp(-t*400))
t=T(1.3); simpan('ding',sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in [(1046.5,1,4),(1568,.6,5),(2637,.3,8)])*np.minimum(1,t*300))
