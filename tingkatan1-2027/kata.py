# bina kata.js + jadual masa daripada masa sebenar setiap perkataan (ElevenLabs)
AT=[.3,7.2,14.4,21.95,27.5,33.85,40.3]
K=[[('Dapat',0,.32),('tawaran',.36,.72),('ke',.8,.88),('Sekolah',.96,1.2),('Khusus?',1.28,1.8),('Catat',2.24,2.56),('tarikh',2.64,2.88),('ni:',2.96,3.2),('19',3.52,4),('Januari',4.16,4.88),('2027!',4.92,6.4)],
[('Hari',0,.24),('Selasa',.32,.64),('itu,',.84,1.2),('pelajar',1.36,1.68),('baharu',1.76,2.08),('SBP,',2.24,3.08),('SBPT',3.28,4.08),('dan',4.32,4.48),('SMKA',4.64,5.52),('mula',5.76,6),('mendaftar.',6.04,6.7)],
[('Tapi',0,.32),('ingat,',.4,1.0),('Kolej',1.16,1.44),('Vokasional',1.52,2.16),('dan',2.24,2.32),('MRSM',2.48,3.2),('ada',3.36,3.6),('tarikh',3.68,3.92),('lain.',4.12,4.5),('Jadi,',4.8,5.2),('semak',5.44,5.76),('surat',5.84,6.08),('tawaran',6.16,6.48),('anda.',6.68,7.0)],
[('Cetak',0,.4),('surat',.48,.64),('tawaran,',.72,1.4),('lengkapkan',1.6,2.16),('borang,',2.28,2.8),('dan',2.96,3.12),('sediakan',3.2,3.68),('dokumen',3.72,4.16),('yang',4.24,4.32),('diminta.',4.4,5.0)],
[('Kemas',0,.32),('beg',.4,.64),('awal.',.72,1.3),('Bawa',1.6,1.84),('baju',1.92,2.16),('sekolah,',2.24,2.9),('kelengkapan',3.04,3.52),('diri,',3.64,4.2),('dan',4.32,4.48),('ikut',4.56,4.88),('senarai',4.96,5.2),('sekolah.',5.28,5.8)],
[('Gugup?',0,.64),('Itu',.96,1.24),('biasa.',1.28,1.95),('Peluk',2.48,2.72),('mak',2.8,2.88),('ayah,',2.96,3.45),('senyum,',3.6,4.25),('dan',4.4,4.48),('mulakan',4.56,4.96),('langkah',5.04,5.28),('baharu.',5.36,5.9)],
[('Tahniah,',0,.68),('dan',.8,.96),('selamat',1.04,1.44),('maju',1.52,1.76),('jaya,',1.84,2.25),('pelajar',2.36,2.64),('Tingkatan',2.68,3.04),('1!',3.12,3.6)]]
import json
open('kata.js','w').write('window.KATA='+json.dumps([{'w':w,'t0':round(a+x,2),'t1':round(a+y,2)} for a,k in zip(AT,K) for w,x,y in k],ensure_ascii=False)+';\n')
