"""Kesan bunyi disintesis sendiri (numpy) - bukan ElevenLabs. python bunyi.py assets/audio"""
import numpy as np, sys, subprocess, wave, os
from scipy.signal import butter, sosfilt
SR=48000; R=np.random.default_rng(5); O=sys.argv[1]
def simpan(n,x):
    x=x/np.abs(x).max()*.8; w='/tmp/_%d.wav'%os.getpid()
    with wave.open(w,'wb') as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((x*32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',w,'-b:a','160k',f'{O}/sfx-{n}.mp3'],check=True); os.remove(w)
def desir(d,f0,f1,puncak=.6):
    n=int(d*SR); t=np.arange(n)/n; x=R.standard_normal(n); out=np.zeros(n); B=512
    pre=np.zeros(n)
    for c in np.geomspace(min(f0,f1)*.7,max(f0,f1)*1.4,14):   # tapis berjalur, puncak bergerak
        y=sosfilt(butter(2,[c*.82,min(c*1.22,22000)],'band',fs=SR,output='sos'),x); f=f0*(f1/f0)**t; out+=y*np.exp(-(np.log2(f/c)/.45)**2)
    env=np.where(t<puncak,(t/puncak)**2.2,np.exp(-(t-puncak)*11)); return out*env
simpan('sambar',desir(.38,500,4200,.55)); simpan('sambar2',desir(.34,3200,700,.4))
def pop():
    n=int(.12*SR); t=np.arange(n)/SR; f=320+900*np.exp(-t*60); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*38)*np.minimum(1,t*900)
simpan('pop',pop())
def boing():
    n=int(.7*SR); t=np.arange(n)/SR; f=190+70*np.sin(2*np.pi*(16-9*t)*t)*np.exp(-t*2)+110*t; p=2*np.pi*np.cumsum(f)/SR
    return (np.sin(p)+.45*np.sin(2*p)+.25*np.sin(3*p))*np.exp(-t*5)*np.minimum(1,t*300)
simpan('boing',boing())
