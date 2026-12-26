"""Kesan bunyi disintesis sendiri (tiada ElevenLabs, tiada rakaman pihak ketiga)."""
import numpy as np, subprocess, sys, os
R=44100; rg=np.random.default_rng(7); out=os.path.join(os.path.dirname(__file__),'..','assets','audio')
T=lambda d:np.arange(int(R*d))/R
def lp(x,f):
    X=np.fft.rfft(x);F=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(X/(1+(F/f)**4),len(x))
def bp(x,a,b): return lp(x,b)-lp(x,a)
def fade(x,a=.004,b=.02):
    n,m=int(a*R),int(b*R);x=x.copy();x[:n]*=np.linspace(0,1,n);x[-m:]*=np.linspace(1,0,m);return x
def simpan(n,x,puncak=.8):
    x=fade(x);x=x/np.max(np.abs(x))*puncak;p=(x*32767).astype('<i2').tobytes()
    subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(R),'-ac','1','-i','-','-b:a','128k',f'{out}/sfx-{n}.mp3'],input=p,check=True)
def loceng_nada(f,d,t): return sum(a*np.sin(2*np.pi*f*r*t)*np.exp(-t*k/d) for r,a,k in [(1,1,4),(2.0,.45,6),(2.76,.3,8),(5.4,.15,14)])
t=T(.16); simpan('pop',np.sin(2*np.pi*np.cumsum(380+700*np.exp(-t*30))/R)*np.exp(-t*32))
t=T(.55); n=rg.standard_normal(len(t)); e=np.sin(np.pi*(t/.55)**.8)**2; k=(t/.55)[:]; simpan('whoosh',(bp(n,300,1400)*(1-k)+bp(n,900,4200)*k)*e,.7)
t=T(.9); simpan('ding',loceng_nada(1318,.9,t)+.5*np.where(t>.07,loceng_nada(1760,.9,np.maximum(t-.07,0)),0))
t=T(.05); tk=(np.sin(2*np.pi*2100*t)+.6*bp(rg.standard_normal(len(t)),1500,6000))*np.exp(-t*130)
x=np.zeros(int(R*2.0))
for i in range(4): s=int(i*.5*R); x[s:s+len(tk)]+=tk*(1 if i%2 else .75)
simpan('detik',x,.6)
# loceng sekolah: ketukan pantas
t=T(1.5); x=np.zeros(len(t))
for s in np.arange(0,1.0,.07): i=int(s*R); u=t[:len(t)-i]; x[i:]+=loceng_nada(1050,.8,u)+.6*loceng_nada(1397,.8,u)
simpan('loceng',x,.7)
t=T(.14); simpan('klik',np.concatenate([bp(rg.standard_normal(len(t)),700,5000)*np.exp(-t*120)])+.6*np.sin(2*np.pi*260*t)*np.exp(-t*60),.7)
t=T(.2); simpan('tap',np.sin(2*np.pi*150*t)*np.exp(-t*28)+.25*lp(rg.standard_normal(len(t)),1800)*np.exp(-t*70),.8)
t=T(1.3); g=np.abs(np.sin(2*np.pi*2.6*t))**.6*(.7+.3*np.sin(2*np.pi*17*t)); simpan('pensel',bp(rg.standard_normal(len(t)),1800,6500)*g,.5)
t=T(5.0); c=np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*30*t)>0)*((t%.95)<.38); simpan('cengkerik',lp(c,7000)*np.sin(np.pi*t/5)**.5,.5)
x=np.zeros(int(R*1.8))
for i,f in enumerate([1047,1319,1568,2093]): s=int(i*.09*R); u=T(1.8)[:len(x)-s]; x[s:]+=loceng_nada(f,1.2,u)*.7
simpan('kilau',x)
