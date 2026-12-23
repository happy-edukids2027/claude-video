# Kesan bunyi disintesis dengan kod (tiada ElevenLabs). Jalankan: python3 bunyi.py
import math, random, struct, wave, os
R=44100; D='assets/audio/'
def simpan(n,x,puncak=.8):
    m=max(abs(v) for v in x) or 1
    w=wave.open(D+n+'.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(R)
    w.writeframes(b''.join(struct.pack('<h',int(v/m*puncak*32767)) for v in x)); w.close()
def hingar(n,b): r=random.Random(b); return [r.uniform(-1,1) for _ in range(n)]
def lulus(x,fc):   # penapis rendah, fc(u) boleh berubah
    y=0;o=[]
    for i,v in enumerate(x):
        a=1-math.exp(-2*math.pi*fc(i/len(x))/R); y+=a*(v-y); o.append(y)
    return o
def pop():
    n=int(.22*R); f=0; o=[]
    for i in range(n):
        t=i/R; f+=2*math.pi*(260+900*math.exp(-t*38))/R; o.append(math.sin(f)*math.exp(-t*20)*min(1,t*900))
    return o
def letup():
    n=int(.5*R); h=lulus(hingar(n,3),lambda u:4200*(1-u)**2+250); p=pop()
    return [h[i]*1.6*math.exp(-i/R*11)*min(1,i/60)+(p[i]*.9 if i<len(p) else 0) for i in range(n)]
def ting():
    n=int(1.1*R)
    return [sum(a*math.sin(2*math.pi*f*max(0,i/R-d))*math.exp(-max(0,i/R-d)*k)*(i/R>=d) for f,a,k,d in((1568,.6,5,0),(2093,.6,5,.09),(3136,.35,6,.18),(4186,.12,9,.18))) for i in range(n)]
def whoosh():
    n=int(.55*R); a=lulus(hingar(n,5),lambda u:300+2600*math.sin(math.pi*u)); b=lulus(a,lambda u:200)
    return [(a[i]-b[i])*math.sin(math.pi*i/n)**2 for i in range(n)]
def roda():
    n=int(1.6*R); a=lulus(hingar(n,8),lambda u:700); o=[]
    for i in range(n):
        t=i/R; k=(t*9)%1; o.append(a[i]*(.45+math.exp(-k*9))*min(1,t*12)*min(1,(1.6-t)*3))
    return o
for f in (pop,letup,ting,whoosh,roda): simpan('sfx-'+f.__name__,f())
