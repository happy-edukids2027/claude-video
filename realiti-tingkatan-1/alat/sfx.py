# Kesan bunyi disintesis dengan kod (bukan ElevenLabs)
import numpy as np, wave, subprocess, sys, os
R=44100; r=np.random.default_rng(7); out=sys.argv[1]
def bp(n,lo,hi):
    f=np.fft.rfft(r.standard_normal(n)); q=np.fft.rfftfreq(n,1/R); f*=np.exp(-((np.log(q+1)-np.log((lo*hi)**.5))/(np.log(hi/lo)/2))**2); x=np.fft.irfft(f,n); return x/abs(x).max()
def T(d): return np.arange(int(R*d))/R
def simpan(nm,x):
    x=x/abs(x).max()*.8; x[-300:]*=np.linspace(1,0,300); w=wave.open(f'{out}/{nm}.wav','wb'); w.setparams((1,2,R,0,'NONE','')); w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'{out}/{nm}.wav','-b:a','128k',f'{out}/{nm}.mp3'],check=True); os.remove(f'{out}/{nm}.wav')
t=T(.6); g=np.sin(np.pi*np.clip(t/.55,0,1))**2
crk=np.interp(t,np.linspace(0,.6,90),r.uniform(.3,1,90))
simpan('sfx-selak',bp(len(t),900,5000)*g*crk+.5*bp(len(t),250,900)*g+.9*bp(len(t),300,2500)*np.exp(-((t-.5)/.018)**2))
t=T(.2); simpan('sfx-tampal',.8*np.sin(2*np.pi*(95*t+2.2*(1-np.exp(-t*40))))*np.exp(-t*28)+.6*bp(len(t),700,3500)*np.exp(-t*55))
t=T(.16); simpan('sfx-pop',np.sin(2*np.pi*(420*t+1900*t*t))*np.exp(-t*26)*np.minimum(1,t*400))
t=T(.75); u=t/.75; simpan('sfx-lompat',np.sin(2*np.pi*(260*t+330*t*t))*np.sin(np.pi*u)**.8*.35+bp(len(t),500,2600)*np.sin(np.pi*u)**2*.7)
t=T(.9); simpan('sfx-darat',1.0*np.sin(2*np.pi*(70*t+2*(1-np.exp(-t*30))))*np.exp(-t*16)+sum(.16*np.sin(2*np.pi*f*t)*np.exp(-t*5)*(t>d) for f,d in((1046.5,.05),(1318.5,.11),(1568,.17))))
t=T(.7); u=t/.7; simpan('sfx-luncur',bp(len(t),350,2200)*np.sin(np.pi*u)**2*(.6+.4*u))
t=T(1.1); simpan('sfx-turun',np.sin(2*np.pi*(520*t-170*t*t))*np.sin(np.pi*np.clip(t/1.1,0,1))**.6)
t=T(1.2); simpan('sfx-ting',sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*d) for a,f,d in((1,1318.5,4),(.6,1976,5),(.25,2637,8)))*np.minimum(1,t*300))
