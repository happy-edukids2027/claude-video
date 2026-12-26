"""Masa perkataan (daripada ElevenLabs) -> kata.js + masa babak + audio. Jalankan dari folder projek."""
import json,re,subprocess
from concurrent.futures import ThreadPoolExecutor
K={1:"Pernah .067 .32|tak .4 .56|perasan? .6 1.36",
2:"Di 0 .16|asrama, .28 .96|dia 1.04 1.12|boleh 1.2 1.4|bangun 1.44 1.76|pukul 1.8 2|5 2.08 2.4|pagi, 2.48 3.12|kemas 3.23 3.44|katil 3.6 3.84|macam 3.92 4.32|tentera, 4.4 5.12|basuh 5.2 5.52|baju 5.56 5.76|sendiri, 5.88 6.64|ikut 6.8 6.96|jadual 7.04 7.36|padat 7.48 7.84|sampai 8.04 8.32|malam. 8.4 9.04",
3:"Tapi 0 .4|sebaik .56 1.2|je 1.28 1.36|kaki 1.44 1.6|jejak 1.68 1.84|rumah… 1.92 2.48|BOOM! 2.64 3.2|Auto 3.36 3.76|jadi 3.84 4|lembik, 4.04 4.64|auto 4.84 5.04|nak 5.12 5.2|tidur 5.28 5.4|14 5.44 5.76|jam, 5.84 6.32|auto 6.52 6.72|malas 6.8 7.2|nak 7.28 7.36|bangun 7.44 7.6|ambil 7.72 7.84|air, 7.96 8.32|dan 8.44 8.56|auto 8.64 8.96|mengada 9 9.52|macam 9.6 9.76|budak 9.84 9.96|darjah 10 10.24|satu. 10.37 10.72|Sebenarnya, 11.17 12|kenapa? 12.08 12.8",
4:"Pertama, 0 .72|otak .88 1.2|dia 1.28 1.52|baru 1.68 2.08|je 2.16 2.24|tutup 2.32 2.56|mode 2.64 2.72|survival. 2.8 3.56|Di 3.76 3.84|asrama, 3.92 4.48|setiap 4.56 4.96|saat 5.04 5.44|ada 5.56 5.68|peraturan, 5.76 6.48|ada 6.56 6.64|bunyi 6.72 6.88|loceng, 7.04 7.6|ada 7.68 7.76|tekanan 7.84 8.16|kawan-kawan, 8.2 9.12|dan 9.2 9.36|dia 9.44 9.68|kena 9.76 10|berdikari 10.08 10.56|sendiri. 10.68 11.12|Bila 11.52 11.68|balik 11.76 11.92|rumah, 12 12.48|sistem 12.52 12.8|saraf 12.88 13.2|dia 13.28 13.36|finally 13.52 14|bagi 14.08 14.24|signal: 14.32 14.8|“Kita 14.96 15.28|dah 15.36 15.52|selamat.” 15.6 16.16|Jadi 16.4 16.64|badan 16.8 17.04|dia 17.12 17.2|terus 17.28 17.6|crash 17.68 18.08|untuk 18.16 18.32|bayar 18.44 18.64|balik 18.72 18.88|hutang 18.93 19.12|penat 19.2 19.52|dan 19.6 19.76|tidur 19.92 20.32|selama 20.4 20.64|berminggu-minggu. 20.8 22.24",
5:"Kedua, 0 .68|perangai .88 1.2|mengada 1.25 1.6|tu 1.68 1.92|bukan 2.16 2.48|sebab 2.56 2.8|dia 2.88 2.96|tak 3.04 3.12|pandai 3.16 3.44|berdikari. 3.52 4.32|Tapi 4.55 4.96|sebab 5.2 5.44|rumah 5.52 6|adalah 6.08 6.32|satu-satunya 6.4 7.28|safe 7.36 7.52|space 7.6 8|tempat 8.08 8.32|dia 8.4 8.48|boleh 8.56 8.68|berhenti 8.72 9.28|jadi 9.36 9.68|“orang 9.92 10.16|dewasa 10.2 10.56|kecil”. 10.68 11.32|Di 11.52 11.6|asrama 11.72 12.24|dia 12.4 12.48|kena 12.56 12.68|kuat, 12.72 13.28|kalau 13.36 13.52|sedih 13.6 14|atau 14.08 14.2|penat 14.24 14.56|pun 14.68 14.8|simpan 14.96 15.36|sendiri. 15.48 16|Bila 16.16 16.32|depan 16.4 16.56|mak 16.64 16.72|ayah, 16.8 17.36|dia 17.44 17.52|tahu 17.6 17.92|ada 18.08 18.24|orang 18.32 18.56|yang 18.64 18.72|akan 18.84 18.96|jaga 19.04 19.44|dan 19.52 19.6|layan 19.68 20.08|dia 20.2 20.32|tanpa 20.48 20.8|syarat. 20.88 21.52",
6:"Mengada .08 .48|tu .56 .8|sebenarnya 1.04 1.52|cara 1.6 1.84|dia 1.92 2|cakap, 2.04 2.6|“Saya 2.8 3.04|rindu 3.12 3.52|nak 3.6 3.68|jadi 3.8 3.92|anak 4 4.12|kecil 4.16 4.48|awak 4.56 4.72|semula.” 4.8 5.52",
7:"Ketiga, 0 .76|dia .96 1.2|penat 1.36 1.84|bersosial. 1.96 2.68|24 2.88 3.36|jam 3.44 3.68|duduk 3.72 4|dengan 4.08 4.24|orang 4.32 4.56|yang 4.64 4.72|sama 4.8 5.2|di 5.28 5.36|dorm 5.44 5.68|memang 5.92 6.4|makan 6.44 6.72|tenaga 6.8 7.04|mental. 7.28 7.76|Balik 8 8.16|rumah 8.24 8.48|ni 8.56 8.72|ialah 8.8 9.04|waktu 9.08 9.36|dia 9.44 9.6|recharge 9.72 10.08|bateri 10.16 10.44|sosial 10.48 10.96|dalam 11.04 11.28|senyap. 11.36 11.76|Jadi 12.08 12.4|kalau 12.56 12.72|dia 12.8 12.88|nampak 12.92 13.2|macam 13.28 13.52|malas 13.68 14.16|atau 14.28 14.44|diam, 14.48 15.2|kadang-kadang 15.28 15.84|dia 16 16.08|bukan 16.16 16.4|tak 16.43 16.48|nak 16.56 16.64|tolong, 16.76 17.44|bateri 17.52 17.92|dia 18 18.08|memang 18.16 18.32|tinggal 18.4 18.64|5% 18.72 19.44|je. 19.52 20",
8:"Jadi .16 .48|mak .56 .64|ayah, .72 1.28|kalau 1.44 1.68|anak 1.72 1.84|asrama 1.92 2.32|balik 2.4 2.56|rumah 2.64 2.96|dan 3.04 3.2|terus 3.28 3.68|jadi 3.8 3.92|“sofa 3.97 4.16|potato”, 4.24 5.12|bagi 5.2 5.36|dia 5.44 5.52|masa 5.64 5.84|sehari 5.92 6.16|dua 6.24 6.48|untuk 6.56 6.72|recharge. 6.8 7.48|Peluk 7.68 8|dia, 8.2 8.72|masakkan 8.84 9.28|makanan 9.36 9.6|kegemaran 9.68 10.16|dia. 10.28 10.72",
9:"Sebab .16 .48|tak .72 .8|lama .88 1.04|lagi, 1.16 1.72|dia 1.92 2.08|akan 2.2 2.32|kembali 2.36 2.72|ke 2.76 2.8|asrama 2.92 3.44|dan 3.68 3.76|terpaksa 3.88 4.32|jadi 4.44 4.56|kuat 4.64 4.88|semula. 4.96 5.6"}
D=[3.6,10.0,14.0,23.2,22.5,7.4,21.2,12.2,8.2]; MULA=[.15]+[.35]*8
# kesan bunyi: (babak, saat dalam babak, nama, vol)
SFX=[(1,.78,'beg',.25),(1,1.49,'sofa',.55),(1,2.25,'dengkur',.4),(2,.0,'loceng',.2),(2,1.05,'pop',.0),(2,6.3,'buih',.3),(2,9.45,'pop',.3),
(3,2.72,'boom',.55),(3,3.05,'spring',.25),(3,6.7,'pop',.3),(3,13.25,'pop',.35),(4,7.0,'loceng',.12),(4,13.7,'suis',.6),(4,16.6,'alih',.35),(4,22.4,'dengkur',.3),
(5,2.3,'pop',.25),(5,11.7,'alih',.2),(5,16.4,'alih',.2),(5,21.7,'sudu',.3),(6,3.0,'kilau',.16),(6,6.0,'kilau',.28),
(7,3.05,'notifikasi',.2),(7,12.15,'notifikasi',.25),(7,20.35,'bateri',.45),(8,0,'cengkerik',.12),(8,5.45,'selimut',.35),(8,9.1,'sudu',.22),(8,11.2,'kilau',.18),
(9,0,'burung',.22),(9,1.95,'tapak',.2),(9,6.3,'kilau',.25)]
def lufs(i):
    o=subprocess.run(['ffmpeg','-hide_banner','-i',f'assets/audio/vo{i}.mp3','-af','ebur128=framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-[\d.]+)',o)[-1])
a=0;kata=[];vo=[];A=[]
with ThreadPoolExecutor(4) as ex: L=dict(zip(K,ex.map(lufs,K)))
for i in K:
    A.append(a);t=a+MULA[i-1]
    ws=[w.rsplit(' ',2) for w in K[i].split('|')]
    kata+=[{'w':w,'t0':round(t+float(x),3),'t1':round(t+float(y),3)} for w,x,y in ws]
    sasaran=-18.5 if i in(6,9) else -17   # ayat lembut kekal sedikit lebih perlahan
    vo.append({'src':f'assets/audio/vo{i}.mp3','at':round(t,3),'vol':round(10**((sasaran-L[i])/20),3),'teks':' '.join(w for w,_,_ in ws)})
    a+=D[i-1]
sfx=[{'src':f'assets/audio/sfx-{n}.wav','at':round(A[b-1]+s,3),'vol':v} for b,s,n,v in SFX if v]
open('kata.js','w').write('/* masa sebenar perkataan daripada ElevenLabs; dibuat alat/masa.py */\nwindow.KATA='+json.dumps(kata,ensure_ascii=False)+';\n')
s=open('babak.html').read()
s=re.sub(r'const MASA=.*?;\n','',s)
s=s.replace('const BABAK=[','const MASA='+json.dumps(D)+';\nconst BABAK=[',1)
s=re.sub(r"audio:\{vo:.*?music:null\}",lambda m:'audio:{vo:'+json.dumps(vo,ensure_ascii=False)+',sfx:'+json.dumps(sfx)+',music:null}',s,count=1,flags=re.S)
s=re.sub(r"b\.d=(b\.d\|\|b\.vo\.length/13\+\.9|MASA\[i\])","b.d=MASA[i]",s).replace("BABAK.forEach(b=>{b.a=a","BABAK.forEach((b,i)=>{b.a=a")
open('babak.html','w').write(s)
print('jumlah',round(a,2),A)
