"""kata.js daripada masa perkataan sebenar ElevenLabs. Suara dilajukan 1.05x (atempo)."""
import json, pathlib
P = pathlib.Path(__file__).parent.parent; L = 1.05; JEDA = .26
# (teks perkataan, mula, tamat) ; nombor sudah digabung ke bentuk skrin
K = {
1: "Malam .08 .4|ni .48 .56|ada .68 .8|Cold .92 1.04|Moon. 1.12 1.72|Tapi, 1.92 2.48|betul 2.64 2.96|ke 3.04 3.2|bulan 3.28 3.52|ni 3.56 3.6|sejuk? 3.68 4.16",
2: "Nama 0 .32|ni .4 .56|dikaitkan .6 1.12|dengan 1.2 1.44|orang 1.56 1.68|Mohawk 1.76 2.24|di 2.32 2.4|Amerika 2.48 2.8|Utara, 2.88 3.68|sebab 3.76 4|ia 4.08 4.16|muncul 4.2 4.64|masa 4.72 5.04|musim 5.12 5.36|sejuk 5.48 5.84|mula 5.88 6.08|menggigit. 6.12 6.8",
3: "Di 0 .12|sana, .16 .56|malam .64 1.28|Disember 1.4 1.84|paling 2 2.4|panjang. 2.48 3.04|Jadi 3.44 3.76|bulan 4 4.24|penuh 4.4 4.72|naik 4.8 4.96|tinggi, 5.04 5.44|dan 5.76 5.92|lama 6 6.4|di 6.48 6.56|langit. 6.68 7.12",
4: "Tahun .069 .32|ni, .44 .72|ia .88 1.04|supermoon! 1.12 2.04|Jaraknya 2.24 2.72|kira-kira 2.773 3.2|357,000 3.28 4.96|kilometer. 5.12 6.1|Bulan 6.133 6.32|penuh 6.4 6.72|paling 6.76 7.04|dekat 7.12 7.44|sejak 7.52 7.76|2018. 7.84 9.04",
5: "Tapi .067 .32|sejuk .56 .96|ke? 1.08 1.44|Siang 1.68 2|di 2.08 2.16|bulan 2.32 2.48|boleh 2.56 2.72|cecah 2.8 3.04|120 3.16 4|darjah 4.08 4.4|Celsius. 4.44 5.24|Lebih 5.44 5.68|panas 5.8 6.08|daripada 6.16 6.48|air 6.56 6.64|mendidih! 6.773 7.44",
6: "Bila 0 .24|malam, .32 .96|jatuh 1.04 1.52|sampai 1.64 1.84|negatif 1.92 2.24|130 2.32 3.44|darjah. 3.52 4.16",
7: "Jadi 0 .4|malam .64 .96|24 1 1.4|Disember 1.44 1.84|ni, 1.92 2.32|pandang 2.48 2.8|ke 2.88 2.96|timur 3.04 3.36|lepas 3.52 3.84|Maghrib. 3.92 4.48|Cold 4.8 5.04|Moon 5.12 5.44|tunggu 5.68 6|korang! 6.08 6.72"}
D = {1: 4.16, 2: 6.8, 3: 7.12, 4: 9.04, 5: 7.44, 6: 4.16, 7: 6.72}
at, kata, babak = .3, [], []
for n in K:
    babak.append(round(at, 3))
    for x in K[n].split('|'):
        w, a, b = x.rsplit(' ', 2)
        kata.append({'w': w, 't0': round(at + float(a) / L, 3), 't1': round(at + float(b) / L, 3)})
    at += D[n] / L + (JEDA if n not in (5,) else .4)
dur = round(at - JEDA + 1.7, 2)
(P / 'kata.js').write_text('/* masa perkataan sebenar ElevenLabs; dibina oleh alat/bina_kata.py */\nwindow.KATA=' + json.dumps(kata, ensure_ascii=False) + f';\nwindow.BABAK={json.dumps(babak)};window.TAMAT={dur};\n')
print(babak, dur)
