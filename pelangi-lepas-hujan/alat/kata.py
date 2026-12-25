# kata.js daripada masa perkataan sebenar ElevenLabs
import json
AT=[0.30,3.09,8.40,13.98,19.72,25.37,31.70,37.08]
D=["Kenapa .08 .56|pelangi .64 .96|selalu 1.04 1.28|muncul 1.32 1.68|lepas 1.76 2|hujan? 2.04 2.5",
"Sebab 0 .4|lepas .48 .8|hujan, .84 1.52|udara 1.6 1.92|masih 2 2.24|penuh 2.28 2.72|dengan 2.8 2.96|titisan 3.04 3.36|air 3.44 3.68|yang 3.8 3.92|sangat 3.96 4.4|kecil. 4.48 5.0",
"Cahaya 0 .32|matahari .36 .88|nampak .933 1.2|putih, 1.36 2.08|tapi 2.213 2.48|sebenarnya 2.64 3.36|ia 3.52 3.68|campuran 3.8 4.16|banyak 4.24 4.64|warna! 4.8 5.25",
"Bila 0 .24|cahaya .32 .64|masuk .8 1.12|ke 1.16 1.2|dalam 1.24 1.44|titisan 1.52 1.92|air, 2 2.64|ia 2.72 2.8|membengkok, 2.88 3.84|dan 3.96 4.08|warnanya 4.16 4.64|berpecah. 4.72 5.4",
"Lepas 0 .4|tu, .52 .8|warna .96 1.36|memantul 1.52 2.08|di 2.12 2.16|belakang 2.24 2.48|titisan, 2.56 3.36|dan 3.44 3.6|keluar 3.68 4|semula 4.08 4.4|ke 4.48 4.56|mata 4.6 4.8|kita. 4.88 5.34",
"Merah 0 .32|di .4 .48|atas, .56 1.16|ungu 1.28 1.6|di 1.68 1.72|bawah. 1.76 2.36|Berjuta-juta 2.56 3.28|titisan 3.36 3.76|bekerjasama, 3.8 4.88|jadilah 4.96 5.44|pelangi! 5.52 6.03",
"Korang .069 .24|tahu .32 .56|tak? .6 .96|Pelangi 1.12 1.6|sebenarnya 1.68 2.16|bulat! 2.24 2.88|Separuh 3.04 3.44|lagi 3.52 3.76|terlindung 3.84 4.4|di 4.44 4.48|bawah 4.56 4.72|ufuk. 4.8 5.08",
"Nak 0 .16|cari .24 .4|pelangi? .48 1.16|Berdiri 1.36 1.84|membelakangi 1.92 2.48|matahari, 2.56 3.44|dan 3.56 3.68|pandang 3.76 4.24|ke 4.28 4.32|arah 4.4 4.56|hujan. 4.6 5.24|Selamat 5.44 5.76|mencari! 5.8 6.31"]
K=[]
for at,d in zip(AT,D):
    for w in d.split('|'):
        a,b,c=w.split(' ');K.append({'w':a,'t0':round(at+float(b),3),'t1':round(at+float(c),3)})
open('kata.js','w').write('window.KATA='+json.dumps(K,ensure_ascii=False)+';\n')
