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
# ---- babak 2-9 ----
def ting(d,fs,turun):
    t=T(d);return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*turun*(1+i*.5)) for i,(f,a) in enumerate(fs))
def letak(total,isi):
    o=np.zeros(int(R*total))
    for s,x in isi:
        i=int(s*R);x=x[:len(o)-i];o[i:i+len(x)]+=x
    return o
def pop(f0=420,f1=900,d=.11):
    t=T(d);return np.sin(2*np.pi*np.cumsum(f0+(f1-f0)*t/d)/R)*np.sin(np.pi*t/d)**.6*np.exp(-t*12)
t=T(1.0);simpan('loceng',ting(1.0,[(1850,1),(2790,.6),(4120,.4)],1.2)*(.35+.65*(np.sin(2*np.pi*15*t)>0))*np.clip((1-t)*4,0,1),.6)
simpan('buih',letak(.7,[(0,pop(380,800)),(.16,pop(520,1000)*.8),(.29,pop(440,950)*.7),(.47,pop(620,1250)*.6)]),.6)
simpan('boom',np.tanh(debuk(1.1,150,38,420,4.2)*1.6),.9)
t=T(.7);simpan('spring',np.sin(2*np.pi*(260*t+14*np.sin(2*np.pi*9*t)*np.exp(-t*3)))*np.exp(-t*5),.6)
simpan('suis',letak(.18,[(0,debuk(.06,1500,700,5000,90)),(.07,debuk(.08,900,420,3500,70))]),.7)
simpan('pop',pop(),.6)
simpan('sudu',ting(.6,[(2450,1),(3900,.5),(5600,.25)],9),.5)
simpan('kilau',letak(1.8,[(i*.11,ting(1.2,[(f,1),(f*2,.25)],4)*(1-i*.08)) for i,f in enumerate([1047,1319,1568,2093,2637])]),.5)
simpan('notifikasi',letak(.55,[(0,ting(.3,[(1175,1),(2350,.3)],11)),(.13,ting(.42,[(1568,1),(3136,.3)],9))]),.5)
simpan('bateri',letak(.75,[(0,ting(.24,[(660,1),(1320,.3)],8)),(.17,ting(.24,[(554,1),(1108,.3)],8)),(.34,ting(.4,[(415,1),(830,.3)],7))]),.55)
t=T(.8);simpan('selimut',lp(g.normal(size=len(t)),2600)*np.sin(np.pi*t/.8)**2,.45)
t=T(.42);simpan('alih',lp(g.normal(size=len(t)),1800)*np.sin(np.pi*t/.42)**2.5,.35)
def cengkerik(d):
    t=T(d);return np.sin(2*np.pi*4300*t)*np.maximum(0,np.sin(2*np.pi*28*t))*((t%.95)<.38)*np.clip(t*2,0,1)*np.clip((d-t)*2,0,1)
simpan('cengkerik',cengkerik(6),.3)
def cip(f,d=.13):
    t=T(d);return np.sin(2*np.pi*np.cumsum(f+700*np.sin(np.pi*t/d*2))/R)*np.sin(np.pi*t/d)
simpan('burung',letak(1.7,[(0,cip(3300)),(.17,cip(3700)),(.36,cip(3400)*.8),(1.0,cip(3900)*.7),(1.17,cip(3500)*.8)]),.4)
simpan('tapak',letak(1.3,[(i*.31,debuk(.14,130,75,1300,30)*(1-i*.1)) for i in range(4)]),.45)
