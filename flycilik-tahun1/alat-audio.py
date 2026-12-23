"""Bina kata.js (masa perkataan sebenar daripada ElevenLabs) + kesan bunyi sintesis (tanpa ElevenLabs)."""
import json, wave, subprocess, os, numpy as np
AT = {1:.45, 2:5.35, 3:11.15, 4:19.25, 5:25.0, 6:31.55, 7:35.3}
K = {
1:[["Anak",0,.24],["masuk",.36,.56],["Tahun",.64,.8],["1?",.88,1.56],["Jom,",1.84,2.48],["bantu",2.52,2.88],["dia",2.96,3.04],["mula",3.08,3.36],["dengan",3.4,3.68],["yakin!",3.72,4.48]],
2:[["Ini",0,.24],["FlyCilik",.32,.96],["Tahun",1.04,1.28],["1.",1.36,2],["Kelas",2.24,2.48],["tuisyen",2.52,2.8],["online,",2.88,3.68],["belajar",3.76,4.08],["terus",4.16,4.48],["dari",4.56,4.72],["rumah.",4.8,5.44]],
3:[["Isnin,",0,.72],["Bahasa",.8,1.12],["Melayu.",1.16,1.84],["Selasa,",2.08,2.76],["Matematik.",2.88,3.6],["Rabu,",4,4.6],["Sains.",4.72,5.48],["Khamis,",5.68,6.24],["Bahasa",6.4,6.72],["Inggeris.",6.8,7.6]],
4:[["Sejam",0,.56],["je,",.68,.96],["pukul",1.12,1.44],["8",1.48,1.92],["sampai",2,2.32],["9",2.4,2.72],["malam.",2.8,3.44],["Mula",3.68,4],["4",4.16,4.48],["Januari!",4.56,5.28]],
5:[["Kelas",0,.32],["live",.4,.64],["di",.72,.8],["Zoom.",.88,1.4],["Terlepas?",1.6,2.44],["Rakaman",2.64,3.12],["ada.",3.32,3.76],["Modul",4,4.32],["dan",4.4,4.48],["latihan",4.6,4.96],["pun",5.04,5.2],["disediakan.",5.24,6.2]],
6:[["4",0,.32],["subjek,",.4,1.12],["RM99",1.2,2.48],["sahaja!",2.56,3.36]],
7:[["Jom",0,.24],["daftarkan",.32,.8],["anak",.88,1.04],["anda",1.16,1.28],["sekarang.",1.36,2.16],["WhatsApp",2.36,2.56],["kami",2.6,2.8],["di",2.88,2.96],["nombor",3,3.28],["ini,",3.4,3.6],["ya!",3.68,4]]}
kata=[{"w":w,"t0":round(AT[n]+a,3),"t1":round(AT[n]+b,3)} for n in K for w,a,b in K[n]]
open('kata.js','w').write('window.KATA='+json.dumps(kata,ensure_ascii=False)+';\n')
json.dump(K,open('assets/audio/kata-vo.json','w'),ensure_ascii=False)
R=44100; rg=np.random.default_rng(7); T=lambda d:np.arange(int(d*R))/R
def bp(x,f,q=1.2):                       # penapis jalur berubah frekuensi (SVF)
    lo=bd=0.; o=np.empty_like(x); f=np.broadcast_to(f,x.shape)
    for i,v in enumerate(x):
        c=2*np.sin(np.pi*min(f[i],7000)/R); lo+=c*bd; hi=v-lo-bd/q; bd+=c*hi; o[i]=bd
    return o
def loceng(f,d,par=((1,1),(2.76,.5),(5.4,.25)),k=6):
    t=T(d); return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*k*(.7+m*.3)) for m,a in par)
def simpan(n,x,p=.8):
    x=np.asarray(x); f=min(len(x)//2,220); x[:f//4+1]*=np.linspace(0,1,f//4+1); x[-f:]*=np.linspace(1,0,f); x=x/np.abs(x).max()*p
    with wave.open('t.wav','wb') as w: w.setparams((1,2,R,0,'NONE','')); w.writeframes((x*32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg','-v','error','-y','-i','t.wav','-b:a','160k',f'assets/audio/sfx-{n}.mp3'],check=True); os.remove('t.wav')
def camp(d,*xs):
    o=np.zeros(int(d*R))
    for at,x in xs: i=int(at*R); n=min(len(x),len(o)-i); o[i:i+n]+=x[:n]
    return o
t=T(.6); simpan('whoosh',bp(rg.normal(size=t.size),350+2600*np.sin(np.pi*t/.6)**2,1.5)*np.sin(np.pi*t/.6)**2)
t=T(.5); simpan('gedebuk',np.sin(2*np.pi*(48*t+90*(1-np.exp(-t*28))/28))*np.exp(-t*9)+.35*bp(rg.normal(size=t.size),700)*np.exp(-t*45))
t=T(.16); pop=np.sin(2*np.pi*(420*t+2200*t*t))*np.exp(-t*24); simpan('pop',pop)
simpan('ting',loceng(1318,1.1)+.6*camp(1.1,(.09,loceng(1976,1.0))))
simpan('jam',camp(.9,*[(i*.055,loceng(2100+(i%2)*260,.3,k=16)) for i in range(11)]))
simpan('harga',camp(1.5,(0,.9*(lambda t:np.sin(2*np.pi*(52*t+100*(1-np.exp(-t*25))/25))*np.exp(-t*7))(T(.6))),(.06,.5*loceng(1568,1.2)),(.15,.5*loceng(2093,1.2)),(.24,.5*loceng(2637,1.2))))
t=T(.05); tk=bp(rg.normal(size=t.size),2400,3)*np.exp(-t*90); simpan('ketik',camp(.5,(0,tk*2),(.08,.5*loceng(1760,.4,k=12))))
simpan('kilau',camp(1.4,*[(i*.07,.6*loceng(f,.9,k=8)) for i,f in enumerate((1047,1319,1568,2093,2637))]))
print(len(kata),'kata')
