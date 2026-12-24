import json
AT=[.3,6.8,14.2,22.95,29.7,33.4,41.0]
K=["""Pernah 0 .32|skrol .4 .64|telefon, .8 1.28|tiba-tiba 1.48 1.92|rasa… 2.08 2.56|eh, 2.88 3.12|semua 3.44 3.68|orang 3.8 3.92|dah 3.96 4.08|berjaya, 4.16 4.75|aku 5.1 5.44|je 5.52 5.6|belum? 5.68 6.05""",
"""Sebenarnya, 0 .96|otak 1.08 1.28|kita 1.36 1.68|memang 1.8 2|suka 2.08 2.4|membandingkan. 2.48 3.3|Dalam 3.68 3.92|psikologi, 3.96 4.8|ini 4.92 5.04|dipanggil 5.08 5.6|perbandingan 5.68 6.32|sosial. 6.4 6.95""",
"""Masalahnya, 0 1.04|orang 1.12 1.36|kongsi 1.4 1.68|kemenangan 1.76 2.32|saja. 2.4 2.85|Gagal, 3.28 4.02|penat, 4.2 4.65|menangis… 4.85 5.62|semua 5.92 6.32|tu 6.4 6.56|tersorok 6.64 7.2|di 7.24 7.28|belakang 7.36 7.6|pentas. 7.76 8.24""",
"""Jadi 0 .32|kita .56 .72|bandingkan .8 1.28|belakang 1.36 1.6|tabir 1.68 1.92|kita, 2 2.48|dengan 2.64 2.88|pentas 2.96 3.36|orang 3.48 3.6|lain. 3.8 4.03|Memanglah 4.42 5.12|nampak 5.28 5.6|kalah! 5.68 6.23""",
"""Lagipun, 0 .75|garisan .95 1.36|mula 1.4 1.68|setiap 1.76 2|orang 2.08 2.32|tak 2.36 2.48|sama. 2.56 3.06""",
"""Jadi, 0 .45|cuba .68 .88|tukar .96 1.2|soalan. 1.28 1.8|Bukan 2.08 2.4|“siapa 2.64 3.04|lebih 3.08 3.28|hebat?” 3.36 3.66|Tapi, 4.18 4.59|“aku 5.06 5.28|dah 5.32 5.44|lebih 5.48 5.68|baik 5.76 6.08|daripada 6.16 6.48|semalam?” 6.56 6.98""",
"""Perlahan 0 .48|pun .56 .64|tak .68 .8|apa. 1 1.29|Asalkan 1.63 2.24|kita 2.4 2.64|masih 2.72 2.96|melangkah. 3.04 3.56"""]
o=[]
for a,k in zip(AT,K):
    for x in k.split('|'):
        w,p,q=x.rsplit(' ',2); o.append({'w':w,'t0':round(a+float(p),3),'t1':round(a+float(q),3)})
open('kata.js','w').write('/* masa sebenar setiap perkataan daripada ElevenLabs (masa.py) */\nwindow.KATA='+json.dumps(o,ensure_ascii=False)+';\n')
