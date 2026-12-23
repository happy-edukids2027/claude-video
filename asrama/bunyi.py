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
def campur(L,dur):
    o=[0]*int(dur*R)
    for t,x,v in L:
        i0=int(t*R)
        for i,y in enumerate(x):
            if i0+i<len(o): o[i0+i]+=y*v
    return o
def nada(f,d,k,h=.3): n=int(d*R); return [(math.sin(2*math.pi*f*i/R)+h*math.sin(4*math.pi*f*i/R))*math.exp(-i/R*k)*min(1,i/90) for i in range(n)]
def loceng(): return campur([(i*.055,nada(1900 if i%2 else 2350,.12,30),1) for i in range(12)],.8)
def tik(): return campur([(i*.19,nada(2600 if i%2 else 2100,.05,110),1) for i in range(2)],.42)
def klik():
    h=lulus(hingar(int(.05*R),2),lambda u:6000); return campur([(0,[v*math.exp(-i/R*90) for i,v in enumerate(h)],1.2),(.07,[v*math.exp(-i/R*70) for i,v in enumerate(h)],1.6),(.07,nada(420,.12,38),.6)],.25)
def buih():
    r=random.Random(4); L=[]
    for i in range(7):
        n=int(.09*R); f0=r.uniform(380,900); f=0; x=[]
        for j in range(n): f+=2*math.pi*f0*(1+2.2*j/n)/R; x.append(math.sin(f)*math.sin(math.pi*j/n))
        L.append((i*.055+r.uniform(0,.03),x,r.uniform(.5,1)))
    return campur(L,.5)
def syiling(): return campur([(0,nada(3100,.5,11),1),(.05,nada(4150,.5,10),.8),(.13,nada(3600,.4,13),.5)],.6)
def tepuk():
    h=lulus(hingar(int(.09*R),6),lambda u:3800); x=[v*math.exp(-i/R*45) for i,v in enumerate(h)]; return campur([(0,x,1),(.012,x,.7),(.1,ting(),.35)],1.0)
def cengkerik():
    n=int(5.4*R); return [math.sin(2*math.pi*4300*i/R)*max(0,math.sin(2*math.pi*26*i/R))*(1 if (i/R)%.75<.32 else 0)*min(1,i/R)*min(1,(5.4-i/R)*1.5) for i in range(n)]
def meriah(): return campur([(i*.09,nada(f,.9,4.5),1) for i,f in enumerate((523,659,784,1047))]+[(.36,nada(1319,1,4),.8),(.36,nada(784,1,4),.6)],1.5)
for f in (pop,letup,ting,whoosh,roda,loceng,tik,klik,buih,syiling,tepuk,cengkerik,meriah): simpan('sfx-'+f.__name__,f())
