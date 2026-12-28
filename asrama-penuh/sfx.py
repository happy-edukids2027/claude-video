# Kesan bunyi disintesis sendiri (tiada ElevenLabs)
import math,random,struct,wave,subprocess
R=44100; random.seed(7)
def simpan(n,d):
    pk=max(abs(v) for v in d) or 1
    w=wave.open('/tmp_sfx.wav' if False else f'assets/audio/{n}.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R)
    w.writeframes(b''.join(struct.pack('<h',int(v/pk*22000)) for v in d));w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i',f'assets/audio/{n}.wav','-b:a','160k',f'assets/audio/{n}.mp3'],check=True)
    import os;os.remove(f'assets/audio/{n}.wav')
def whoosh(dur=.7):
    y=0;out=[]
    for i in range(int(R*dur)):
        p=i/(R*dur);a=.02+.25*math.sin(math.pi*p)
        y+=a*(random.uniform(-1,1)-y);out.append(y*math.sin(math.pi*p)**2)
    return out
def pop(dur=.14):
    ph=0;out=[]
    for i in range(int(R*dur)):
        t=i/R;ph+=2*math.pi*(380+520*min(1,t/.06))/R
        out.append(math.sin(ph)*math.exp(-t*30)*min(1,t/.004))
    return out
def nada(seq,dur,decay):
    n=int(R*dur);out=[0]*n
    for f,at in seq:
        for i in range(int(at*R),n):
            t=i/R-at;out[i]+=(math.sin(2*math.pi*f*t)+.3*math.sin(2*math.pi*f*2.01*t))*math.exp(-t*decay)*min(1,t/.005)
    return out
simpan('sfx-whoosh',whoosh())
simpan('sfx-pop',pop())
simpan('sfx-ding',nada([(1046.5,0),(1318.5,.09),(1568,.18)],1.3,3.6))
simpan('sfx-koin',nada([(1975,0),(2637,.08)],.5,10))
simpan('sfx-tik',nada([(880,0),(1320,.05)],.25,16))
