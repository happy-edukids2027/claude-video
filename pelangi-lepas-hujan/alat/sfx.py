# Kesan bunyi disintesis dengan kod (bukan ElevenLabs)
import numpy as np, wave
SR=44100; R=np.random.default_rng(7)
def T(d): return np.arange(int(SR*d))/SR
def lp(x,a):
    n=len(x);F=np.fft.rfft(x);f=np.fft.rfftfreq(n,1/SR);return np.fft.irfft(F/(1+(f/a)**4),n)
def hp(x,a): return x-lp(x,a)
def save(n,x,pk=.8):
    x=x/np.max(np.abs(x))*pk
    f=int(.004*SR);x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f)
    w=wave.open(f'assets/audio/sfx-{n}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes())
def hujan(n,d,fi,fo):
    t=T(d);x=hp(lp(R.normal(size=len(t)),6500),700)*.35
    for _ in range(int(d*45)):
        i=R.integers(0,len(t)-2500);k=np.arange(2400)/SR;x[i:i+2400]+=np.sin(2*np.pi*R.uniform(900,2600)*k*(1+4*k))*np.exp(-k*R.uniform(90,180))*R.uniform(.1,.7)
    save(n,x*np.clip(t/fi,0,1)*np.clip((d-t)/fo,0,1)**1.5)
hujan('hujan',4.6,.15,3.0); hujan('hujan2',6.5,1.2,2.5)
t=T(.16);save('pop',np.sin(2*np.pi*np.cumsum(380+900*t/.16)/SR)*np.exp(-t*24))
t=T(.3);save('titis',np.sin(2*np.pi*np.cumsum(520+1500*(t/.3)**1.6)/SR)*np.exp(-t*17))
t=T(.6);n=R.normal(size=len(t));e=np.sin(np.pi*(t/.6)**.7)**2;save('whoosh',(lp(n,900)*(1-t/.6)+hp(lp(n,3500),500)*(t/.6))*e)
t=T(.45);save('boing',np.sin(2*np.pi*np.cumsum(190+130*t/.45+45*np.sin(2*np.pi*13*t))/SR)*np.exp(-t*7))
def loceng(notes,gap,d):
    x=np.zeros(int(SR*(gap*len(notes)+d)))
    for i,f in enumerate(notes):
        k=T(d);s=sum(a*np.sin(2*np.pi*f*m*k)*np.exp(-k*q) for m,a,q in((1,1,4),(2.76,.35,8),(5.4,.15,14)));j=int(i*gap*SR);x[j:j+len(s)]+=s
    return x
P=[523,587,659,784,880,1047,1175]
save('pelangi',loceng(P,.085,1.1)); save('ting',loceng([1319],.01,.8)); save('tamat',loceng([659,784,1047,1319],.12,1.3))
t=T(.35);save('laser',loceng([1760],.01,.34)[:len(t)]*.5+np.sin(2*np.pi*np.cumsum(700+1100*t/.35)/SR)*np.sin(np.pi*t/.35))
