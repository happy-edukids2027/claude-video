"""Kesan bunyi dijana sendiri (sintesis, tanpa ElevenLabs, tanpa hak cipta luar)."""
import numpy as np, wave, subprocess, os
R=44100; rg=np.random.default_rng(7); D='assets/audio'; os.makedirs(D,exist_ok=True)
T=lambda s:np.arange(int(R*s))/R
def tapis(x,lo,hi):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); F*=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4); return np.fft.irfft(F,len(x))
def simpan(n,x,puncak=.8):
    x=x/np.abs(x).max()*puncak; k=int(R*.01); x[-k:]*=np.linspace(1,0,k)
    w=wave.open(f'{D}/{n}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{D}/{n}.wav','-b:a','160k',f'{D}/{n}.mp3'],check=True); os.remove(f'{D}/{n}.wav')
t=T(.75); e=np.exp(-((t-.36)/.15)**2); n=rg.normal(size=len(t)); m=t/.75
simpan('sfx-whoosh',(tapis(n,250,900)*(1-m)+tapis(n,700,3200)*m)*e)
t=T(1.5); simpan('sfx-ting',sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for f,a,d in [(1046.5,1,3.5),(1568,.6,4.5),(2093,.35,6),(3136,.15,9)])*np.minimum(1,t/.004))
t=T(.7); f=48+70*np.exp(-t*22); simpan('sfx-dentum',np.sin(2*np.pi*np.cumsum(f)/R)*np.exp(-t*6.5)*np.minimum(1,t/.003))
def langkah():
    t=T(.16); return np.sin(2*np.pi*np.cumsum(60+60*np.exp(-t*50))/R)*np.exp(-t*32)+.35*tapis(rg.normal(size=len(t)),300,1800)*np.exp(-t*60)
x=np.zeros(int(R*2.8)); g=1/2.6
for i in range(int(2.6/g)):
    a=int((.1+i*g)*R); k=langkah(); x[a:a+len(k)]+=k*(1 if i%2 else .85)
simpan('sfx-lari',x)
t=T(.9); simpan('sfx-lurut',tapis(rg.normal(size=len(t)),500,2400)*np.sin(np.pi*t/.9)**2*(1+.3*np.sin(2*np.pi*9*t)))
t=T(1.0); y=np.zeros(len(t))
for a,s in ((0,1),(.3,.75)):
    u=np.maximum(0,t-a); y+=(t>=a)*s*np.sin(2*np.pi*58*u)*np.exp(-u*17)*np.minimum(1,u/.004)
simpan('sfx-denyut',y)
t=T(2.4); y=np.zeros(len(t))
for i,f in enumerate((523.25,659.25,783.99,1046.5)):
    u=np.maximum(0,t-i*.11); y+=(t>=i*.11)*(np.sin(2*np.pi*f*u)+.3*np.sin(4*np.pi*f*u))*np.exp(-u*2.3)*np.minimum(1,u/.005)
simpan('sfx-penutup',y)
