"""Masa perkataan (daripada ElevenLabs, /1.08) -> kata.js, dan kesan bunyi sintetik (numpy) -> assets/audio/sfx-*.mp3"""
import json,subprocess,wave,numpy as np
AT=[float(x) for x in open('at.txt').read().split()]
K=1.0
W=[
"Mak .08 .16|ayah, .24 .72|tinggal .88 1.12|beberapa 1.2 1.52|minggu 1.6 2.08|sahaja 2.12 2.4|lagi 2.48 2.64|sebelum 2.72 2.96|anak-anak 3.04 3.36|kita 3.44 3.6|melapor 3.68 4|diri 4.12 4.28|ke 4.32 4.4|asrama! 4.48 5.28|Untuk 5.52 5.84|SBP 5.92 6.56|dan 6.64 6.72|SMKA, 6.96 7.88|kemasukan 8 8.48|pada 8.52 8.72|19 8.8 9.28|Januari 9.36 9.84|2027. 9.92 11.36|Untuk 11.44 11.68|MRSM 11.76 12.48|pula, 12.52 12.96|bermula 13.04 13.36|25 13.44 14|Januari 14.08 14.48|2027. 14.64 15.9|Tapi 16.04 16.48|selain 16.64 16.96|sibuk 17.04 17.28|beli 17.36 17.48|barang 17.52 17.68|kelengkapan, 17.76 18.56|ada 18.72 18.88|4 19.04 19.28|persediaan 19.36 19.92|yang 20.04 20.16|jauh 20.24 20.64|lebih 20.68 20.88|penting 20.96 21.36|sebenarnya. 21.44 22.08",
"Pertama: 0 .72|kemahiran .88 1.44|mengurus 1.48 1.92|diri. 2 2.4|Di 2.88 2.96|rumah 3.08 3.44|mungkin 3.48 3.84|ada 3.96 4.08|mak 4.16 4.24|ayah 4.4 4.56|yang 4.64 4.72|tolong 4.8 4.96|ingatkan, 5.04 5.92|tapi 5.96 6.16|di 6.24 6.32|asrama, 6.4 7.12|semua 7.2 7.68|kena 7.76 7.88|buat 7.92 8.08|sendiri. 8.16 8.72|Latih 8.96 9.28|anak 9.36 9.6|basuh 9.68 9.92|baju 10 10.16|tangan, 10.2 10.88|jemur, 10.96 11.68|lipat 11.76 12|kemas, 12.04 12.72|dan 12.8 12.88|paling 12.96 13.2|penting, 13.32 13.92|latih 14 14.4|bangun 14.48 14.64|pagi 14.72 14.92|sendiri 14.96 15.44|guna 15.52 15.76|jam 15.84 15.92|loceng 16 16.48|tanpa 16.56 16.88|perlu 16.96 17.12|dikejut. 17.16 17.8",
"Kedua: 0 .48|biasakan .72 1.52|dengan 1.6 1.76|jadual 1.88 2.24|dan 2.32 2.48|disiplin 2.6 2.96|masa. 3.04 3.52|Kehidupan 3.92 4.32|asrama 4.4 4.88|sangat 5.04 5.44|teratur. 5.52 6.2|Ada 6.4 6.56|waktu 6.6 6.88|solat 6.96 7.12|berjemaah, 7.2 8.08|waktu 8.187 8.4|prep 8.48 8.64|pagi 8.72 9.04|dan 9.12 9.2|malam, 9.32 9.84|serta 10 10.24|waktu 10.32 10.56|riadah. 10.72 11.2|Mula 11.36 11.6|terapkan 11.68 12|rutin 12.12 12.32|belajar 12.36 12.8|dan 12.88 12.96|tidur 13.04 13.28|awal 13.36 13.6|dari 13.68 13.84|sekarang, 13.88 14.56|supaya 14.64 14.88|badan 14.96 15.12|anak 15.2 15.52|tak 15.6 15.68|terkejut 15.76 16.24|minggu 16.32 16.48|pertama 16.56 16.88|nanti. 16.92 17.5",
"Ketiga: 0 .56|persediaan .88 1.52|emosi. 1.6 2.24|Rindu 2.88 3.2|rumah 3.32 3.68|atau 3.8 4|homesick 4.08 4.56|itu 4.68 4.8|perkara 4.88 5.2|biasa, 5.36 6.08|lagi-lagi 6.16 6.64|bila 6.72 6.88|berjauhan 6.96 7.44|dengan 7.52 7.68|keluarga. 7.76 8.52|Beritahu 8.8 9.2|anak, 9.28 9.76|tak 9.8 9.92|apa 10.12 10.32|kalau 10.4 10.56|rasa 10.64 10.8|sedih 10.92 11.12|hari 11.2 11.28|pertama. 11.36 12.04|Ajar 12.24 12.56|juga 12.64 12.88|cara 12.96 13.2|menghormati 13.24 13.84|ruang 13.92 14.08|rakan 14.16 14.4|sebilik, 14.48 15.12|bertolak 15.24 15.52|ansur, 15.6 16.32|dan 16.4 16.48|berani 16.56 17.04|minta 17.08 17.28|tolong 17.36 17.6|cikgu 17.64 18|atau 18.08 18.28|warden 18.32 18.72|jika 18.88 19.12|ada 19.2 19.28|masalah. 19.36 20.05",
"Keempat: 0 .88|ajar 1.08 1.28|anak 1.36 1.68|urus 1.76 2.08|wang 2.16 2.24|saku 2.32 2.72|dan 2.8 2.96|jaga 3.12 3.44|barang 3.52 3.68|peribadi. 3.76 4.48|Labelkan 4.72 5.2|semua 5.28 5.68|barang 5.76 6.08|dengan 6.16 6.32|nama 6.44 6.56|penuh. 6.64 7.16|Ajar 7.36 7.68|anak 7.76 8|asingkan 8.16 8.64|duit 8.72 9.04|untuk 9.16 9.36|kegunaan 9.44 9.84|mingguan, 9.96 10.64|supaya 10.72 10.96|tak 11 11.12|habis 11.24 11.52|dalam 11.6 11.76|sehari 11.84 12.16|di 12.2 12.24|koperasi 12.32 12.88|atau 13.04 13.36|dewan 13.4 13.6|makan. 13.64 14.2",
"Barang 0 .32|sekolah .4 .8|memang .88 1.28|penting, 1.36 2.16|tapi 2.293 2.56|ketahanan 2.72 3.2|diri 3.32 3.48|itulah 3.52 4.08|yang 4.16 4.24|akan 4.36 4.48|bantu 4.52 4.88|anak 4.96 5.12|kita 5.2 5.36|selesa 5.44 6|dan 6.08 6.16|gembira 6.24 6.72|di 6.8 6.88|asrama 6.96 7.28|nanti. 7.32 7.92|Semoga 8.16 8.48|dipermudahkan 8.52 9.2|urusan 9.28 9.68|semua 9.76 10.16|anak 10.24 10.48|dan 10.56 10.64|mak 10.72 10.8|ayah! 10.96 11.32|Simpan 11.52 11.92|video 12.04 12.16|ini 12.24 12.4|untuk 12.48 12.68|rujukan, 12.72 13.44|dan 13.52 13.6|kongsikan 13.64 14.24|dengan 14.293 14.4|ibu 14.48 14.64|bapa 14.68 14.88|lain 15.04 15.2|yang 15.32 15.44|sedang 15.56 15.84|buat 15.92 16|persediaan. 16.08 16.8"]
kata=[];per=[]
for a,l in zip(AT,W):
    d=[]
    for s in l.split('|'):
        w,x,y=s.split();o={'w':w,'t0':round(a+float(x)/K,3),'t1':round(a+float(y)/K,3)};kata.append(o);d.append(o)
    per.append(d)
open('kata.js','w').write('window.KATA='+json.dumps(kata,ensure_ascii=False)+';\nwindow.BB='+json.dumps(per,ensure_ascii=False)+';\n')
SR=44100;R=np.random.default_rng(4)
def t(d):return np.arange(int(SR*d))/SR
def bp(x,lo,hi):
    F=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);m=1/(1+(lo/np.maximum(f,1))**4)/(1+(f/hi)**4);return np.fft.irfft(F*m,len(x))
def nois(d):return R.standard_normal(int(SR*d))
def simpan(n,x):
    x=x/np.max(np.abs(x))*.8;f=int(.008*SR);x[-f:]*=np.linspace(1,0,f)
    w=wave.open('/tmp/x.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((x*32767).astype('<i2').tobytes());w.close()
    subprocess.run(['ffmpeg','-v','error','-y','-i','/tmp/x.wav','-b:a','128k',f'assets/audio/sfx-{n}.mp3'],check=True)
def loceng(f,d,dec=5):
    T=t(d);return sum(a*np.sin(2*np.pi*f*m*T)*np.exp(-dec*T*(1+.5*i)) for i,(m,a) in enumerate([(1,1),(2.01,.45),(3.02,.2),(4.2,.1)]))
def tambah(L,d):
    o=np.zeros(int(SR*d))
    for at,x in L:
        i=int(at*SR);n=min(len(x),len(o)-i);o[i:i+n]+=x[:n]
    return o
T=t(.65);simpan('selak',bp(nois(.65),500,3800)*np.sin(np.pi*np.clip(T/.65,0,1))**2*(1+.5*np.sin(2*np.pi*23*T))+bp(nois(.65),2500,8000)*.5*np.exp(-((T-.38)/.09)**2))
T=t(.16);simpan('tampal',np.sin(2*np.pi*(130*T-120*T**2))*np.exp(-32*T)+.5*bp(nois(.16),900,5000)*np.exp(-55*T))
T=t(.5);simpan('marker',bp(nois(.5),1600,5200)*(.35+.65*np.abs(np.sin(2*np.pi*5.5*T)))*np.sin(np.pi*T/.5)**.5)
T=t(.12);simpan('pop',np.sin(2*np.pi*(420*T+2600*T**2))*np.exp(-26*T)*np.minimum(1,T/.004))
buih=[]
for i in range(9):
    d=.09;q=t(d);f=500+R.random()*700;buih.append((.04+i*.07+R.random()*.03,np.sin(2*np.pi*(f*q+2200*q*q))*np.exp(-30*q)*np.sin(np.pi*q/d)))
simpan('buih',tambah(buih,.85))
T=t(.75);simpan('jam',(np.sin(2*np.pi*2050*T)+.6*np.sin(2*np.pi*2730*T)+.3*np.sin(2*np.pi*4100*T))*(np.sin(2*np.pi*14*T)>-.2)*np.minimum(1,(.75-T)/.25))
simpan('ting',loceng(1318.5,.7,6))
simpan('duit',tambah([(0,loceng(2100,.4,11)),(.07,loceng(2750,.45,9)),(.15,loceng(2350,.4,11))],.65))
simpan('ceria',tambah([(i*.09,loceng(f,1.0,4)) for i,f in enumerate([523.25,659.25,783.99,1046.5])]+[(.36,loceng(1318.5,1.0,4)*.6)],1.5))
T=t(.28);simpan('cop',np.sin(2*np.pi*(95*T-70*T**2))*np.exp(-16*T)+.35*bp(nois(.28),400,2500)*np.exp(-40*T))
