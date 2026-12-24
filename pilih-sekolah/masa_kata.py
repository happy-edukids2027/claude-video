"""kata.js daripada masa perkataan sebenar ElevenLabs. Suara dilajukan 1.12x; jangan guna `ml.py kata` (anggaran)."""
import json
LAJU=1.12
KLIP=[(.3,"Ibu 0 .32|ayah, .4 1.04|PKSK, 1.12 2|UKKM 2.24 2.96|dan 3.28 3.44|ujian 3.52 3.76|khas 3.84 4.16|memang 4.32 4.8|penting. 4.92 5.36|Tapi 5.76 6.16|jangan 6.4 6.64|terlepas 6.72 7.04|satu 7.12 7.36|lagi… 7.44 8.24|pemilihan 8.28 8.88|sekolah! 8.96 9.76"),
(9.45,"Pertama, 0 .76|kenal .96 1.36|minat 1.44 1.68|anak. 1.76 2.16|Dia 2.56 2.64|suka 2.72 2.96|sains, 3.04 3.72|agama, 3.84 4.64|bahasa, 4.72 5.36|atau 5.44 5.68|kemahiran? 5.76 6.32|Baru 6.8 7.04|pilih 7.08 7.28|aliran 7.36 7.68|yang 7.72 7.76|sesuai. 7.88 8.56"),
(17.55,"Kedua, 0 .72|faham .96 1.36|dasar 1.44 1.84|pengambilan 1.92 2.4|murid. 2.52 2.88|SBP, 3.36 4.2|MRSM 4.4 5.2|dan 5.36 5.52|SMKA, 5.68 6.76|masing-masing 6.96 7.44|ada 7.52 7.76|syarat 7.8 8.16|dan 8.24 8.32|keutamaan 8.4 9.04|sendiri. 9.16 9.76|Semak 10 10.4|di 10.44 10.48|portal 10.56 10.88|rasmi. 11 11.52"),
(28.3,"Ketiga, 0 .56|ada .88 1.12|strategi. 1.2 2.12|Jangan 2.4 2.64|pilih 2.72 2.96|sebab 3.04 3.28|nama 3.36 3.6|sekolah 3.68 4.08|saja. 4.12 4.72|Padankan 4.96 5.44|minat, 5.56 6.16|kelayakan 6.267 6.88|dan 6.96 7.12|lokasi, 7.24 8|baru 8.08 8.4|susun 8.48 8.72|pilihan. 8.8 9.52"),
(37.2,"Anak 0 .28|akan .32 .58|usaha .64 1.2|untuk 1.28 1.44|ujian. 1.56 2|Kita 2.32 2.56|pula, 2.64 3.16|bantu 3.36 3.76|dia 3.84 3.92|pilih 4 4.24|sekolah 4.28 4.56|yang 4.64 4.72|tepat. 4.8 5.2|Simpan 5.6 6.08|dan 6.24 6.4|kongsi 6.48 6.88|video 6.96 7.2|ni! 7.28 7.6")]
K=[]
for at,s in KLIP:
    for w in s.split('|'):
        a,b,c=w.split(); K.append({'w':a,'t0':round(at+float(b)/LAJU,3),'t1':round(at+float(c)/LAJU,3)})
open('kata.js','w').write('/* masa sebenar daripada ElevenLabs, lihat masa_kata.py */\nwindow.KATA='+json.dumps(K,ensure_ascii=False)+';\n')
