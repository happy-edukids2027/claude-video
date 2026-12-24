"""Kesan bunyi kertas, dijana dengan kod (tanpa ElevenLabs)."""
import numpy as np, subprocess, wave, os
SR=44100; R=np.random.default_rng(7)
t=lambda d: np.arange(int(d*SR))/SR
def jalur(x,a,b):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR)
    return np.fft.irfft(F*np.exp(-(np.maximum(0,a-f)/(a*.4))**2-(np.maximum(0,f-b)/(b*.4))**2),len(x))
hingar=lambda d,a,b: (lambda y:y/np.abs(y).max())(jalur(R.standard_normal(int(d*SR)),a,b))
def simpan(n,x,puncak=.8):
    x=x/np.abs(x).max()*puncak; m=min(200,len(x)); x[-m:]*=np.linspace(1,0,m)
    w=wave.open('_t.wav','wb'); w.setparams((1,2,SR,0,'NONE','')); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i','_t.wav','-q:a','2',f'assets/audio/sfx-{n}.mp3'],check=True); os.remove('_t.wav')
q=t(.28); simpan('tampal',hingar(.28,500,4500)*np.exp(-q*38)*.8+np.sin(2*np.pi*(105*q+1.2*np.exp(-q*40)))*np.exp(-q*22))
q=t(.2); simpan('coret',hingar(.2,1800,7000)*np.sin(np.pi*np.clip(q/.2,0,1))**1.3*(1+.5*np.sin(2*np.pi*55*q)))
q=t(.8); u=q/.8; simpan('luncur',(hingar(.8,250,1200)*(1-u)+hingar(.8,1200,5000)*u*.6)*np.sin(np.pi*u)**2)
x=np.zeros(int(.75*SR))
for i in range(4):
    q=t(.2); s=int(i*.16*SR); y=hingar(.2,700+i*200,5000)*np.exp(-q*45)*.6+np.sin(2*np.pi*((260+i*70)*q+500*q*q))*np.exp(-q*26); n=min(len(y),len(x)-s); x[s:s+n]+=y[:n]
simpan('popup',x)
q=t(1.3); simpan('loceng',sum(a*np.sin(2*np.pi*f*q)*np.exp(-q*d) for f,a,d in[(1046.5,1,3.5),(1568,.5,4.5),(2093,.35,6),(2793,.18,9)])*np.minimum(1,q/.004))
