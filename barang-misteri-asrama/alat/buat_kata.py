"""Masa perkataan sebenar daripada ElevenLabs + saat mula setiap klip -> kata.js"""
import json
AT={1:1.25,2:7.4,3:13.2,4:17.3,5:24.7,6:30.9,7:35.4,8:42.9}
W={1:[('Pukul',0,.32),('tiga',.48,.72),('pagi.',.8,1.48),('Bawah',1.76,2),('katil',2.08,2.32),('asrama…',2.4,3.52),('ada',3.64,3.76),('bunyi.',3.84,4.5)],
2:[('Dah',0,.16),('seminggu,',.24,1.28),('stokin',1.36,1.68),('kami',1.72,2),('hilang',2.08,2.48),('satu-satu.',2.52,3.36)],
3:[('Semua',0,.48),('kata,',.56,1.12),('kerja',1.52,1.84),('hantu!',1.88,2.68)],
4:[('Tapi',0,.4),('Amir',.64,.96),('berani.',1.04,1.52),('Dia',1.92,2.08),('capai',2.16,2.56),('lampu',2.64,2.88),('suluh.',2.92,3.47)],
5:[('Ada',0,.24),('kotak',.28,.56),('lama.',.8,1.28),('Eh…',1.52,2),('ia',2.08,2.24),('bergerak!',2.44,3.08)],
6:[('Satu…',0,.88),('dua…',.96,1.68),('tiga…',1.72,2.4),('buka!',2.44,3.08)],
7:[('Rupa-rupanya',0,.8),('ibu',.88,1.04),('kucing,',1.12,1.76),('dengan',1.92,2.16),('tiga',2.32,2.64),('ekor',2.72,2.96),('anaknya!',3.04,3.84),('Stokin',4.08,4.56),('tu',4.64,4.8),('jadi',4.88,5.04),('selimut.',5.12,5.79)],
8:[('Jangan',0,.32),('cepat',.4,.64),('takut.',.72,1.36),('Siasat',1.52,2),('dulu!',2.107,2.58)]}
K=[{'w':w,'t0':round(AT[n]+a,3),'t1':round(AT[n]+b,3)} for n in W for w,a,b in W[n]]
open('kata.js','w').write('window.KATA='+json.dumps(K,ensure_ascii=False)+';\n')
