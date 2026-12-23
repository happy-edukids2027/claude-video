"""Kesan bunyi dijana sendiri dengan kod (tiada ElevenLabs)."""
import numpy as np, subprocess, os
from scipy.signal import butter, sosfilt
SR=44100; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'assets/audio'); R=np.random.default_rng(7)
T=lambda s: np.arange(int(SR*s))/SR
def simpan(n,x,puncak=.8):
    x=np.asarray(x); f=int(.01*SR); x[-f:]*=np.linspace(1,0,f); x=x/np.abs(x).max()*puncak
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',f'{D}/sfx-{n}.mp3'],input=x.astype('f4').tobytes(),check=True)
def whoosh(s,a,b):
    t=T(s); n=R.normal(size=len(t)); o=np.zeros(len(t)); B=1024
    for i in range(0,len(t)-B,B//2):
        k=i/len(t); f=a*(b/a)**np.sin(k*np.pi/2)
        sos=butter(2,[f*.6,min(f*1.6,20000)],'band',fs=SR,output='sos'); o[i:i+B]+=sosfilt(sos,n[max(0,i-B):i+B])[-B:]*np.hanning(B)
    return o*np.sin(np.pi*t/s)**1.5
def nada(f,s,rep=6,h=(1,.35,.12)):
    t=T(s); return sum(a*np.sin(2*np.pi*f*(i+1)*t) for i,a in enumerate(h))*np.exp(-rep*t)*np.minimum(1,t/.004)
def pop(f0=300,f1=900,s=.13):
    t=T(s); f=f0*(f1/f0)**(t/s); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-22*t)
def boing():
    t=T(.5); f=190+150*np.exp(-4*t)*np.sin(2*np.pi*13*t)+170*t; return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-6*t)*np.minimum(1,t/.005)
def campur(L):
    n=max(int(SR*a)+len(x) for a,x,_ in L); o=np.zeros(n)
    for a,x,v in L: i=int(SR*a); o[i:i+len(x)]+=x*v
    return o
simpan('whoosh',whoosh(.55,350,2600)); simpan('pop',pop()); simpan('boing',boing())
t=T(.5); krek=R.normal(size=len(t))*np.exp(-30*t); simpan('loker',campur([(0,sosfilt(butter(2,[180,1800],'band',fs=SR,output='sos'),krek),1.6),(0,nada(140,.5,12,(1,.6,.4,.3)),.5),(.03,whoosh(.45,400,3000),.5)]))
simpan('tada',campur([(i*.07,nada(f,1.1,4),.5) for i,f in enumerate((523,659,784,1047))]+[(.3+i*.05,nada(2093*2**(R.integers(0,8)/12),.4,12),.09) for i in range(8)]))
simpan('ding',campur([(0,nada(1319,.9,6),.7),(.09,nada(1760,.9,6),.6)]))
simpan('ketuk',campur([(0,nada(110,.18,30),1),(0,pop(500,160,.08),.6)]))
simpan('tetuk',campur([(0,nada(420,.12,45,(1,.5)),1)]))
simpan('naik',campur([(i*.085,nada(392*2**(n/12),.35,10),.5) for i,n in enumerate((0,2,4,7,9,12,14,16,19,24))]))
simpan('loceng',campur([(i*.055,nada(1480,.3,16,(1,.6,.5,.3)),.5) for i in range(14)]))
simpan('cengkerik',campur([(a+i*.035,nada(4300,.03,60,(1,)),.6) for a in (0,.45,.9,1.35) for i in range(5)]))
