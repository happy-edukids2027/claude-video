"""kata.js daripada masa perkataan sebenar ElevenLabs. Suara dilajukan 1.12x; jangan guna `ml.py kata` (anggaran)."""
import json
LAJU=1.12
KLIP=[(.3,"Ibu 0 .32|ayah, .4 1.04|PKSK, 1.12 2|UKKM 2.24 2.96|dan 3.28 3.44|ujian 3.52 3.76|khas 3.84 4.16|memang 4.32 4.8|penting. 4.92 5.36|Tapi 5.76 6.16|jangan 6.4 6.64|terlepas 6.72 7.04|satu 7.12 7.36|lagi… 7.44 8.24|pemilihan 8.28 8.88|sekolah! 8.96 9.76")]
K=[]
for at,s in KLIP:
    for w in s.split('|'):
        a,b,c=w.split(); K.append({'w':a,'t0':round(at+float(b)/LAJU,3),'t1':round(at+float(c)/LAJU,3)})
open('kata.js','w').write('/* masa sebenar daripada ElevenLabs, lihat masa_kata.py */\nwindow.KATA='+json.dumps(K,ensure_ascii=False)+';\n')
