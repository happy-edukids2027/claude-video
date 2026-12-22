"""Bina jadual VO + kata.js daripada masa sebenar ElevenLabs (assets/audio/masa.json) dan skrip.md.
Klip yang belum dijana dianggar supaya gambar boleh disemak dahulu."""
import json,re,pathlib
P=pathlib.Path(__file__).resolve().parent.parent
teks=[l.split('|')[4].strip() for l in (P/'skrip.md').read_text().splitlines() if re.match(r'\| \d',l)]
m=json.loads((P/'assets/audio/masa.json').read_text())
JEDA=[0,.8,.75,.75,.75,.75,.85]
vo,kata,at,hujung=[],[],.4,None
for i,t in enumerate(teks):
    k=m.get(str(i+1)); ada=(P/f'assets/audio/vo{i+1}.mp3').exists() and bool(k)
    if not k:
        x=.05;k=[]
        for w in t.split():
            d=.1+.062*len(w);k.append([w,x,x+d]);x+=d+.04+(.45 if w[-1] in '.?!' else .2 if w[-1]==',' else 0)
    assert [w for w,*_ in k]==t.split(),(i+1,k)
    if i: at=hujung+JEDA[i]-k[0][1]
    hujung=at+k[-1][2]
    vo.append(dict(src=f'assets/audio/vo{i+1}.mp3',at=round(at,3),hujung=round(hujung,3),teks=t,ada=ada))
    kata+=[dict(w=w,t0=round(at+a,3),t1=round(at+b,3)) for w,a,b in k]
dur=round(hujung+5.9,2)
(P/'kata.js').write_text('/* masa sebenar perkataan daripada ElevenLabs */\nwindow.KATA='+json.dumps(kata,ensure_ascii=False)+';\n')
f=P/'babak.html';s=f.read_text()
s=re.sub(r'/\*JADUAL\*/.*?/\*TAMAT\*/',lambda _:'/*JADUAL*/const DUR=%s,VO=%s;/*TAMAT*/'%(dur,json.dumps(vo,ensure_ascii=False)),s,flags=re.S)
f.write_text(s)
for v in vo: print(v['at'],v['hujung'],'ada' if v['ada'] else 'ANGGARAN',v['teks'][:30])
print('dur',dur)
