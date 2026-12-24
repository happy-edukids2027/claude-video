# Kesan bunyi disintesis sendiri (tiada ElevenLabs, tiada sampel luar)
import numpy as np, subprocess
R=44100; rg=np.random.default_rng(7)
T=lambda d:np.arange(int(R*d))/R
def nada(f,d,a=.005,p=6):  # f boleh tatasusunan
    t=T(d); f=np.broadcast_to(f,t.shape); return np.sin(2*np.pi*np.cumsum(f)/R)*np.minimum(1,t/a)*np.exp(-p*t/d)
def jalur(x,lo,hi):
    X=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/R); X[(f<lo)|(f>hi)]=0; return np.fft.irfft(X,len(x))
def campur(d,*bs):
    o=np.zeros(int(R*d))
    for at,x in bs:
        i=int(at*R); n=min(len(x),len(o)-i); o[i:i+n]+=x[:n]
    return o
def simpan(n,x):
    k=min(len(x),int(.02*R)); x=x.copy(); x[-k:]*=np.linspace(1,0,k); x=x/np.abs(x).max()*.8
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(R),'-ac','1','-i','-','-b:a','160k',f'assets/audio/sfx-{n}.mp3'],input=x.astype('f4').tobytes(),check=True)
def pop(f=420): t=T(.13); return nada(f+f*1.4*(t/.13)**.6,.13,.002,5)
simpan('pop',pop())
t=T(.5); w=sum(jalur(rg.normal(size=len(t)),a,a*2)*np.exp(-((t-c)/.09)**2) for a,c in[(400,.12),(800,.2),(1600,.28),(2600,.33)]); simpan('whoosh',w)
t=T(.22); simpan('leret',jalur(rg.normal(size=len(t)),1500,6000)*np.sin(np.pi*t/.22)**2)
loc=lambda f,d=1.1:nada(f,d,.002,6)+.35*nada(f*2.76,d,.002,11)+.15*nada(f*5.4,d,.002,18)
simpan('ting',loc(1318))
simpan('kilau',campur(1.5,*[(i*.075,loc(f,1.0)) for i,f in enumerate([1047,1319,1568,2093])]))
t=T(.45); simpan('boing',nada(190+150*np.exp(-5*t)*np.sin(2*np.pi*13*t)+90*t,.45,.004,4))
def wah(f,d,vib=0):
    t=T(d); ff=f*(1+vib*np.sin(2*np.pi*6*t)); ph=2*np.pi*np.cumsum(ff)/R
    x=sum(np.sin(k*ph)/k*np.exp(-((k-1)/(1.5+3*np.sin(np.pi*t/d)))**2) for k in range(1,9)); return x*np.minimum(1,t/.03)*np.minimum(1,(d-t)/.06)
simpan('kalah',campur(1.25,(0,wah(311,.24)),(.27,wah(277,.24)),(.54,wah(233,.65,.03))))
c=np.zeros(int(R*1.5))
for _ in range(260):
    i=int(rg.beta(1.6,2.6)*1.35*R); n=int(.03*R); s=rg.normal(size=n)*np.exp(-np.arange(n)/R*180); m=min(n,len(c)-i); c[i:i+m]+=s[:m]*rg.uniform(.3,1)
simpan('tepuk',jalur(c,600,5000)*np.linspace(1,.2,len(c)))
simpan('siren',campur(.5,(0,wah(660,.12)),(.17,wah(880,.3))))
t=T(.16); simpan('langkah',nada(150-50*t/.16,.16,.003,7)+.25*jalur(rg.normal(size=len(t)),300,1500)*np.exp(-40*t))
simpan('salah',campur(.42,(0,wah(150,.16)),(.2,wah(140,.2))))
simpan('betul',campur(1.2,(0,loc(784,.8)),(.12,loc(1175,1.0))))
