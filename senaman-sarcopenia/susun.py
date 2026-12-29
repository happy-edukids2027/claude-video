"""Potong suara ikut ayat, letak pada masa babak, hasilkan kata.js + SCENE.audio. python3 susun.py"""
import json, re, subprocess
# klip: (fail, mula dalam fail, tamat, masa dalam video, teks, masa mula setiap perkataan dalam fail)
def W(s):  # "perkataan:mula:tamat"
    return [(a, float(b), float(c)) for a, b, c in (p.rsplit(':', 2) for p in s.split())]
V = {
1: W('Pernah:0:.24 rasa:.32:.72 tangga:.88:1.2 makin:1.28:1.52 tinggi,:1.6:2.32 atau:2.44:2.72 beg:2.8:2.96 barang:3.08:3.2 runcit:3.28:3.6 makin:3.64:3.84 berat?:3.92:4.32 Itu:4.72:5.04 bukan:5.08:5.36 sekadar:5.44:5.76 "penat:5.92:6.32 biasa".:6.48:7.36 Selepas:7.48:7.76 umur:7.84:8 30-an,:8.08:8.96 badan:9.04:9.28 kita:9.36:9.6 mula:9.68:9.92 kehilangan:10:10.48 jisim:10.6:10.8 otot:10.88:11.2 secara:11.32:11.6 perlahan:11.68:12.08 kalau:12.24:12.48 kita:12.52:12.72 tak:12.76:12.88 latih.:13:13.56'),
2: W('Keadaan:0:.4 ini:.48:.72 dipanggil:.8:1.3 sarcopenia,:1.36:2.32 iaitu:2.64:3.01 kehilangan:3.12:3.68 jisim:3.76:4.08 otot,:4.2:4.72 kekuatan,:4.8:5.6 dan:5.68:5.76 fungsi:5.84:6.16 fizikal.:6.24:6.88 Kesannya:7.36:7.92 bukan:7.96:8.24 setakat:8.32:8.56 nampak:8.6:8.88 kurus:8.96:9.36 atau:9.44:9.56 lemah.:9.6:10.24 Risiko:10.48:10.88 jatuh,:10.92:11.6 patah:11.68:11.92 tulang,:11.96:12.48 dan:12.56:12.64 hilang:12.72:12.96 berdikari:13.04:13.6 pun:13.68:13.76 meningkat.:13.84:14.48'),
3: W('Di:0:.16 sinilah:.24:.64 senaman:.72:1.12 kekuatan:1.2:1.68 masuk:1.76:2.16 sebagai:2.24:2.48 penyelamat.:2.56:3.2 Manfaatnya:3.52:4.16 bukan:4.24:4.48 untuk:4.56:4.72 bodybuilder:4.84:5.28 saja.:5.32:5.76 Satu,:6.16:6.76 ia:6.96:7.12 rangsang:7.2:7.6 sintesis:7.68:8.16 protein:8.4:8.64 untuk:8.72:8.88 kekalkan:8.96:9.52 otot.:9.6:10.24 Dua,:10.28:10.64 ia:10.96:11.12 kuatkan:11.2:11.6 tulang:11.68:12.08 dan:12.16:12.24 sendi.:12.36:12.72 Tiga,:13.04:13.44 otot:13.76:14 yang:14.08:14.16 aktif:14.24:14.64 bantu:14.72:15.04 kawal:15.12:15.36 gula:15.44:15.68 darah:15.8:16.08 dan:16.16:16.24 metabolisme.:16.32:17.28'),
4: W('Nak:0:.16 cegah:.24:.48 sarcopenia:.52:1.12 secara:1.2:1.44 praktikal?:1.48:2.2 Pegang:2.4:2.8 3:2.88:3.12 peraturan:3.2:3.68 ni.:3.8:4 Pertama,:4.32:5 buat:5.2:5.36 latihan:5.44:5.76 rintangan:5.88:6.32 2:6.4:6.64 hingga:6.8:7.04 3:7.2:7.36 kali:7.44:7.68 seminggu.:7.76:8.24 Kedua,:8.56:9.16 naikkan:9.36:9.76 cabaran:9.84:10.24 sikit:10.28:10.72 demi:10.76:10.96 sedikit,:11.04:11.68 tambah:11.72:12 ulangan:12.08:12.48 atau:12.56:12.76 beban.:12.8:13.28 Ketiga,:13.52:14.2 cukupkan:14.4:14.88 protein:15.04:15.2 harian:15.28:15.68 dan:15.76:15.84 tidur:16:16.32 berkualiti:16.4:16.96 supaya:17.12:17.44 otot:17.52:17.84 sempat:18:18.4 pulih.:18.48:18.96'),
5: W('Tak:0:.16 perlu:.24:.4 tunggu:.48:.72 masuk:.84:1.04 gim:1.08:1.2 mahal.:1.28:1.92 Mulakan:2.24:2.64 dengan:2.72:2.88 2:2.96:3.2 set:3.28:3.44 chair:3.52:3.68 squat:3.76:4 hari:4.08:4.24 ini.:4.4:4.64 Konsistensi:4.96:5.6 kecil:5.68:5.92 itulah:6:6.56 yang:6.64:6.72 lindungi:6.8:7.2 masa:7.28:7.44 depan:7.52:7.68 anda.:7.76:8.4')}
# (vo, a, b, masa_video)
P = [(1,0,13.6,.5), (2,0,7.1,15.6), (2,7.2,10.36,23.9), (2,10.38,14.5,28.6),
     (3,0,6.0,35.8), (3,6.05,10.26,45), (3,10.26,12.9,55), (3,12.92,17.4,64),
     (4,0,4.15,75.8), (4,4.2,8.42,82), (4,8.45,13.4,89.5), (4,13.42,19.0,97),
     (5,0,2.1,106), (5,2.12,4.8,109.6), (5,4.85,8.5,114)]
vo, kata = [], []
for i, (n, a, b, at) in enumerate(P):
    f = f'assets/audio/k{i:02d}.mp3'
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',f'assets/audio/vo{n}.mp3','-af',
        f'atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={b-a-.04}:d=0.04','-b:a','128k',f], check=True)
    ws = [(w, s, e) for w, s, e in V[n] if a - .02 <= s < b - .05]
    vo.append({'src': f, 'at': at, 'teks': ' '.join(w for w, _, _ in ws)})
    kata += [{'w': w, 't0': round(at + s - a, 2), 't1': round(at + e - a, 2)} for w, s, e in ws]
open('kata.js','w').write('window.KATA=' + json.dumps(kata, ensure_ascii=False) + ';\n')
sfx = [{'src':'assets/audio/sfx-whoosh.wav','at':t-.35,'vol':.35} for t in (15,35,75,105)]
sfx += [{'src':'assets/audio/sfx-pop.wav','at':t,'vol':.3} for t in (28.55,29.8,30.85,45,55,64)]
sfx += [{'src':'assets/audio/sfx-thud.wav','at':t,'vol':.45} for t in (82,89.5,97)]
sfx += [{'src':'assets/audio/sfx-ding.wav','at':110.9,'vol':.3}]
audio = {'vo': vo, 'sfx': sfx, 'music': {'src':'assets/audio/muzik.wav','vol':.16}}
s = open('babak.html').read()
s = re.sub(r"audio: \{vo:.*?\},?\n(?=\s*build)", lambda m: 'audio: ' + json.dumps(audio, ensure_ascii=False) + ',\n', s, flags=re.S)
open('babak.html','w').write(s)
