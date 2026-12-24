"""Kesan bunyi buatan sendiri (sintesis numpy, tanpa ElevenLabs). Jalankan dari folder projek."""
import numpy as np, subprocess, os
SR=44100; R=np.random.default_rng(7); OUT='assets/audio'
def T(d): return np.arange(int(SR*d))/SR
def bising(d): return R.standard_normal(int(SR*d))
def tapis(x,lo,hi):
    F=np.fft.rfft(x); f=np.fft.rfftfreq(len(x),1/SR)
    g=1/(1+(f/hi)**6)*(1-1/(1+(f/max(lo,1))**4)); return np.fft.irfft(F*g,len(x))
def letak(buf,x,at,v=1):
    i=int(at*SR); n=min(len(x),len(buf)-i); buf[i:i+n]+=x[:n]*v
def simpan(nama,x,puncak=.85):
    n=int(.004*SR); x=x.copy(); x[:n]*=np.linspace(0,1,n); m=int(.02*SR); x[-m:]*=np.linspace(1,0,m)
    x=x/np.abs(x).max()*puncak
    subprocess.run(['ffmpeg','-v','error','-y','-f','s16le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',f'{OUT}/sfx-{nama}.mp3'],input=(x*32767).astype('<i2').tobytes(),check=True)
def ketuk(f=170,d=.28):
    t=T(d); return np.sin(2*np.pi*(f*t+18*(1-np.exp(-t*60))))*np.exp(-t*24)+.5*np.sin(2*np.pi*f*2.7*t)*np.exp(-t*45)+.35*tapis(bising(d),300,2500)*np.exp(-t*90)
# tuk tuk tuk
b=np.zeros(int(SR*1.5))
for i,a in enumerate([0,.32,.64]): letak(b,ketuk(165-6*i),a); letak(b,ketuk(165-6*i),a+.09,.18); letak(b,ketuk(165-6*i),a+.19,.08)
simpan('tuk',b)
t=T(.16); simpan('pop',np.sin(2*np.pi*(380*t+2600*t**2))*np.exp(-t*26))
# angin seram
d=3.4;t=T(d);x=0
for lo,hi,p in[(180,420,0),(420,800,1.7),(800,1300,3)]: x=x+tapis(bising(d),lo,hi)*(.5+.5*np.sin(2*np.pi*.42*t+p))
simpan('angin',x*np.sin(np.pi*t/d)**.8,.7)
# klik lampu suluh
b=np.zeros(int(SR*.2))
for a,v in[(0,1),(.06,.7)]: tt=T(.05); letak(b,tapis(bising(.05),1500,7000)*np.exp(-tt*130)+.4*np.sin(2*np.pi*1900*tt)*np.exp(-tt*150),a,v)
simpan('klik',b)
# tapak kaki (6 langkah)
b=np.zeros(int(SR*3.0))
for i in range(6): tt=T(.2); letak(b,np.sin(2*np.pi*(92-6*(i%2))*tt)*np.exp(-tt*32)+.7*tapis(bising(.2),200,1400)*np.exp(-tt*45),.02+i*.45,1-.08*(i%2))
simpan('tapak',b)
# kotak bergegar
def gegar(d,n):
    b=np.zeros(int(SR*(d+.3)))
    for i in range(n): letak(b,ketuk(120+R.uniform(0,130),.16),i*d/n+R.uniform(0,.02),R.uniform(.5,1))
    return b+.12*np.pad(tapis(bising(d),500,3000),(0,int(SR*(d+.3))-int(SR*d)))
simpan('gegar',gegar(1.0,14)); simpan('gegar-kecil',gegar(.35,5))
# degup jantung (satu)
b=np.zeros(int(SR*.55))
for a,v in[(0,1),(.2,.7)]: tt=T(.25); letak(b,np.sin(2*np.pi*(62*tt+2.2*(1-np.exp(-tt*40))))*np.exp(-tt*17)+.25*np.sin(2*np.pi*130*tt)*np.exp(-tt*26),a,v)
simpan('degup',b)
# ting berkilau
b=np.zeros(int(SR*2.0))
for i,f in enumerate([1046.5,1318.5,1568,2093]):
    tt=T(1.5); letak(b,(np.sin(2*np.pi*f*tt)+.35*np.sin(2*np.pi*f*2.76*tt)*np.exp(-tt*6))*np.exp(-tt*3.4),i*.085,.8)
simpan('ting',b)
# whoosh
t=T(.6);x=sum(tapis(bising(.6),lo,hi)*np.exp(-((t-c)/.13)**2) for lo,hi,c in[(300,900,.2),(700,2000,.3),(1500,4000,.38)]); simpan('whoosh',x)
# ngiau: gelombang gigi gergaji + forman bergerak
def ngiau(f0,f1,f2,d):
    t=T(d);u=t/d; f=np.interp(u,[0,.3,1],[f0,f1,f2])*(1+.012*np.sin(2*np.pi*6*t)); ph=2*np.pi*np.cumsum(f)/SR; x=0
    F1=np.interp(u,[0,.35,.7,1],[380,950,800,400]);F2=np.interp(u,[0,.35,.7,1],[2300,1750,1250,850])
    for k in range(1,18):
        fk=k*f; a=np.exp(-((fk-F1)/260)**2)+.7*np.exp(-((fk-F2)/380)**2)+.12*np.exp(-((fk-3600)/700)**2); x=x+np.sin(k*ph)*a/k**.35
    return x*np.interp(u,[0,.12,.6,1],[0,1,.8,0])
b=np.zeros(int(SR*1.7)); letak(b,ngiau(560,760,500,.7),0); letak(b,ngiau(900,1150,820,.38),.85,.55); letak(b,ngiau(1000,1250,900,.32),1.25,.45); simpan('ngiau',b)
# burung pagi
b=np.zeros(int(SR*3.2))
for a,f in[(0,2900),(.16,3200),(.32,2900),(.95,3600),(1.08,3500),(1.21,3700),(1.9,2800),(2.06,3150),(2.22,2850),(2.7,3600),(2.83,3450)]:
    tt=T(.12); letak(b,np.sin(2*np.pi*(f*tt+900*np.sin(np.pi*tt/.12)*.12/np.pi))*np.sin(np.pi*tt/.12)**1.3,a,R.uniform(.5,1))
simpan('burung',b,.6)
# cengkerik malam (gelung)
d=4.0;t=T(d);x=.6*np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*16*t)>0)*(np.sin(2*np.pi*.5*t)>.15)+.4*np.sin(2*np.pi*3750*t)*(np.sin(2*np.pi*13*t)>.2)*(np.sin(2*np.pi*.75*t+1.4)>.1)
simpan('malam',tapis(x,1000,6000)+.05*tapis(bising(d),80,300),.4)
print(sorted(os.listdir(OUT)))
