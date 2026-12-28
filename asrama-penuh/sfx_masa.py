import json,re
s=open('kata.js').read(); K=json.loads(s[s.index('[',s.index('window.KATA=')):s.rindex(']')+1])
at=[0.4,17.9,44.0,66.3,89.3]; AW=[0]+[a-.35 for a in at[1:]]+[999]
def T(i,w,n=1):
    c=[k for k in K if AW[i]<=k['t0']<AW[i+1] and re.sub(r'\W','',k['w'].lower())==w.lower()]
    if len(c)<n: raise SystemExit('tiada '+w)
    return c[n-1]['t0']
L=[]
def a(n,t,v): L.append({'src':f'assets/audio/sfx-{n}.mp3','at':round(t,2),'vol':v})
a('pop',.05,.3)
for t in AW[1:5]: a('whoosh',t-.35,.35)
a('pop',T(0,'rindu')-.1,.25); a('pop',T(0,'urus')-.3,.25); a('ding',T(0,'kelebihan')-.3,.22)
a('pop',T(1,'membasuh'),.25); a('pop',T(1,'mengemas'),.25); a('koin',T(1,'pengurusan')+.3,.22); a('koin',T(1,'pengurusan')+.8,.18)
for w,n in [('solat',1),('belajar',3),('bersukan',1),('berehat',1)]: a('tik',T(1,w,n)-.1,.25)
a('ding',T(1,'Ini'),.2)
a('pop',T(2,'Wujud'),.25); a('pop',T(2,'Waktu'),.25); a('tik',T(2,'tanpa')+.5,.3); a('tik',T(2,'tanpa')+1.6,.3); a('pop',T(2,'bimbingan'),.25)
a('pop',T(3,'seluruh'),.25); a('pop',T(3,'malah'),.25); a('pop',T(3,'universiti')-.2,.25); a('pop',T(3,'alam')-.15,.25)
a('pop',T(4,'matang')-.2,.25); a('pop',T(4,'berdisiplin')-.1,.25); a('pop',T(4,'bersedia')-.1,.25); a('ding',T(4,'Bagaimana')-.2,.22); a('pop',T(4,'Kongsikan')-.1,.3)
p='babak.html';b=open(p).read()
b=re.sub(r'sfx: (/\*SFX\*/)?\[.*?\](?=, music)',lambda m:'sfx: '+json.dumps(L),b)
open(p,'w').write(b); print(len(L))
