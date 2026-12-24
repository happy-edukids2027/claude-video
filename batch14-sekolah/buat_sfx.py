"""Kesan bunyi buatan sendiri (tanpa ElevenLabs): calitan kapur, ketuk, ting."""
import numpy as np, subprocess, wave, os
SR=44100; R=np.random.default_rng(14)
def tapis(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR)
    return np.fft.irfft(F/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4),len(x))
def simpan(n,x):
    x=x/np.abs(x).max()*.7; w=f'/tmp/{n}.wav'
    with wave.open(w,'wb') as o:
        o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-b:a','160k',f'assets/audio/sfx-{n}.mp3'],check=True);os.remove(w)
def calit(d,strok):
    n=int(d*SR);t=np.arange(n)/SR;x=tapis(R.normal(size=n),1400,6500)
    butir=.45+.55*np.clip(tapis(R.normal(size=n),20,160)*9,0,1)
    env=np.zeros(n)
    for a,b in strok: env+=np.where((t>=a)&(t<b),np.sin(np.pi*np.clip((t-a)/(b-a),0,1))**.5,0)
    return x*butir*env
def ketuk(n,at,x,g=1):
    m=int(.07*SR);t=np.arange(m)/SR;k=(np.sin(2*np.pi*900*t)+.6*np.sin(2*np.pi*2100*t)+.5*R.normal(size=m))*np.exp(-t*90)
    i=int(at*SR);x[i:i+m]+=k*g
x=calit(.5,[(0,.22),(.24,.48)]);x=x/np.abs(x).max();x=np.concatenate([x,np.zeros(4000)]);ketuk(0,0,x,.5);simpan('kapur',x)
x=calit(1.1,[(0,.16),(.19,.34),(.38,.55),(.6,.75),(.8,1.05)]);simpan('tulis',x)
n=int(1.1*SR);t=np.arange(n)/SR
simpan('ting',sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*k) for f,a,k in((1318,1,4),(2637,.45,6),(3951,.2,9)))*np.minimum(t/.004,1))
# sapuan pemadam: dua gosokan lembut
n=int(.75*SR);t=np.arange(n)/SR;x=tapis(R.normal(size=n),250,2200)*(np.clip(np.sin(2*np.pi*2.7*t),-1,1)**2*.8+.2)*np.sin(np.pi*t/.75)**.6;simpan('padam',x)
# roket: deruan naik
n=int(1.4*SR);t=np.arange(n)/SR;x=tapis(R.normal(size=n),70,700)+.6*tapis(R.normal(size=n),500,2600)*(t/1.4);simpan('roket',x*np.sin(np.pi*(t/1.4)**.7))
# cop: hentakan
n=int(.35*SR);t=np.arange(n)/SR;simpan('cop',np.sin(2*np.pi*(70*t+30*np.exp(-t*30)/-30*2))*np.exp(-t*16)+.5*tapis(R.normal(size=n),200,3000)*np.exp(-t*60)*4)
