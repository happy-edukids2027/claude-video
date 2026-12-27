import glob,re
s=open(glob.glob('/root/.claude/plugins/synced/*/motionlah/skills/motionlah/assets/gaya/kraf-kertas/babak.html')[0]).read()
def sek(n):
    a=s.index(f'/* == {n}. ');m=re.search(r'/\* == %d\. '%(n+1),s[a:]);return s[a:a+m.start()]
head='''<!--@TITLE 4 Persediaan Wajib Sebelum Anak Masuk Asrama 2027-->
<!--@NISBAH 9:16-->
<!--@HEAD-->
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Mochiy+Pop+One&family=Patrick+Hand&display=swap">
<style>
#stage{background:#7FB3A8}
#jenama{position:absolute;left:500px;top:186px;transform:translateX(-50%) rotate(-1deg);font:400 32px/1 'Mochiy Pop One';color:#2C3557;background:#FFFFFF;padding:11px 22px 12px;border-radius:30px;box-shadow:2px 4px 8px rgba(44,53,87,.28);white-space:nowrap;z-index:60}
#jenama b{color:#F2705E;font-weight:400}
</style>
<!--@BODY-->
<div id="jenama">Happy <b>Edukids</b></div>
<!--@SCRIPT-->
'''
p1='''/* == 1. PALET & FON (varian Studygram) == */
const PAPAN='#7FB3A8',KRIM='#FFFBF0',PUTIH='#FFFFFF',DAKWAT='#2C3557',AKSEN='#F2705E',STABILO='#FFD45C',COP='#E2473D';
const BAYANG='40,50,70';
const WARNA={mint:'#8FD0B0',hijau:'#3E9C74',biru:'#8FBCE6',ungu:'#B9A5E2',jambu:'#F4A9B8',kJambu:'#FCDDE2',kBiru:'#DCEBFA',kHijau:'#DDF2E4'};
const FT="'Mochiy Pop One'",FL="'Patrick Hand'";
'''
x=sek(7).replace('700 ${px}px ${FL}','${px}px ${FL}')
open('babak.html','w').write(head+p1+sek(2)+sek(3)+sek(4)+open('b5.js').read()+sek(6)+x+open('b8.js').read())
