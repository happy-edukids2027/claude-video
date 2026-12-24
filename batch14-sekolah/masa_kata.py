"""kata.js daripada masa sebenar perkataan ElevenLabs."""
import json
M=[0,.35,7.55,14.37,19.83,26.01,32.99,40.29,46.68]
D={1:"Anak 0 .32|lahir .4 .72|2014? .8 2.24|2027, 2.32 3.64|masuk 3.76 4|Tingkatan 4.08 4.4|Satu! 4.56 5.04|Boleh 5.44 5.6|masuk 5.68 5.88|sekolah 5.92 6.16|mana? 6.32 6.7",
2:"Satu, 0 .48|SBP. .56 2.48|Sekolah 2.96 3.36|Berasrama 3.44 4|Penuh, 4.08 4.72|untuk 4.8 5|yang 5.04 5.12|kuat 5.28 5.6|akademik. 5.68 6.3",
3:"Dua, 0 .8|MRSM. .88 2.16|Maktab 2.64 3.04|berasrama 3.12 3.76|di 3.84 3.92|bawah 4 4.24|MARA. 4.32 4.95",
4:"Tiga, 0 .6|SMKA. .8 2.16|Akademik 2.64 3.28|bergabung 3.44 3.7|dengan 4.08 4.32|pendidikan 4.4 4.96|agama. 5.04 5.68",
5:"Empat, 0 .6|Maktab .8 1.28|Tentera 1.36 1.72|Diraja. 1.76 2.6|Baru 2.88 3.08|dibuka 3.12 3.52|untuk 3.52 3.55|Tingkatan 3.92 4.24|Satu, 4.32 4.92|khas 5.12 5.44|untuk 5.52 5.68|lelaki. 5.76 6.45",
6:"Tak 0 .16|dapat .24 .4|tawaran? .44 1.12|Rayuan 1.36 1.68|dibuka 1.72 2.16|sampai 2.24 2.34|5 2.72 3.04|Januari. 3.12 3.8|Semak 4 4.32|cara 4.36 4.56|mohon 4.6 4.96|di 5.04 5.12|saluran 5.2 5.52|rasmi 5.6 5.92|KPM. 6.08 6.8",
7:"Ada 0 .24|juga .28 .5|Sekolah .6 .88|Seni, .96 1.6|Sekolah 1.68 1.92|Sukan, 2 2.64|dan 2.72 2.96|KAA, 3.12 4.12|Kelas 4.32 4.64|Aliran 4.72 5.12|Agama. 5.2 5.84",
8:"Sekolah 0 .32|harian .4 .8|pun .88 1.12|hebat. 1.24 1.76|Yang 2 2.16|penting, 2.24 2.72|anak 2.96 3.2|kita 3.28 3.52|terus 3.76 4.08|melangkah! 4.16 4.9"}
o=[]
for n,s in D.items():
    for x in s.split('|'):
        w,a,b=x.split();o.append({"w":w,"t0":round(float(a)+M[n],3),"t1":round(float(b)+M[n],3)})
open('kata.js','w').write('window.KATA='+json.dumps(o)+';')
