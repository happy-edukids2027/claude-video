import re
src=open('/tmp/claude-0/s/036283784022/scratchpad/ml/assets/gaya/kartun-cel/babak.html').read()
def between(a,b): i=src.index(a); return src[i:src.index(b,i)]
alat=between('/* == 2. ALAT CEL','/* == 3. TOKOH')
tok=between('/* == 3. TOKOH','/* == 4. MULUT')
gum=between('function gumpal(','function luarJendela')
efek_fokus=between('function garisFokus(','function sinarMatahari')
vin=between('function vinyet(','/* == 9.')
def sub(s,a,b):
    assert s.count(a)==1,(s.count(a),a[:60]); return s.replace(a,b)
# seragam sekolah ganti apron; baju kurung untuk mak
i=tok.index("    isi(c,[[-sw*.3,sy+70],[sw*.3,sy+70]"); j=tok.index("    // leher + kolar")
tok=tok[:i]+"    pakaian(c,wr,sw,sy,wy,hy,hipW,hh,Ht);\n"+tok[j:]
tok=sub(tok,"if(cepak)isi(c,[[-1.1*w,.25*h]","if(wr.potongan==='tudung')isi(c,[[-1.18*w,1.0*h],[-1.2*w,-.3*h],[-.8*w,-1.1*h],[.1*w,-1.3*h],[.95*w,-1.0*h],[1.2*w,-.3*h],[1.12*w,.7*h],[.5*w,1.35*h],[-.6*w,1.4*h]],wr.tudung);\n  else if(cepak)isi(c,[[-1.1*w,.25*h]")
tok=sub(tok,"  // poni depan bergerigi","""  if(wr.potongan==='tudung'){const K2=wr.tudung;c.beginPath();
    c.moveTo(-1.12*w,1.0*h);c.lineTo(-1.2*w,-.3*h);c.quadraticCurveTo(-.9*w,-1.15*h,.1*w,-1.3*h);c.quadraticCurveTo(1.0*w,-1.2*h,1.2*w,-.25*h);c.lineTo(1.1*w,.85*h);c.quadraticCurveTo(.6*w,1.75*h,-.05*w,1.85*h);c.quadraticCurveTo(-.9*w,1.6*h,-1.12*w,1.0*h);c.closePath();
    c.moveTo(-.72*w,.3*h);c.quadraticCurveTo(-.5*w,.85*h,.14*w,1.0*h);c.quadraticCurveTo(.72*w,.85*h,.96*w,.2*h);c.quadraticCurveTo(1.0*w,-.62*h,.15*w,-.78*h);c.quadraticCurveTo(-.78*w,-.66*h,-.72*w,.3*h);c.closePath();
    c.fillStyle=cel(c,K2,-1.2*w,-1.3*h,2.4*w,3.1*h);c.fill('evenodd');c.lineWidth=5;c.strokeStyle=P.tinta;c.stroke();
    c.strokeStyle=K2[2];c.lineWidth=4;c.beginPath();c.moveTo(-.8*w,.9*h);c.quadraticCurveTo(-.2*w,1.3*h,.5*w,1.25*h);c.stroke();return;}
  // poni depan bergerigi""")
tok=sub(tok,"  // telinga + wajah","  if(wr.potongan!=='tudung')\n  // telinga + wajah") if False else tok
pakaian='''
/* seragam putih (Adam), kemeja (ayah), baju kurung (mak) */
function pakaian(c,wr,sw,sy,wy,hy,hipW,hh,Ht){
  if(wr.jenis==='kurung'){isi(c,[[-sw*.4,sy+60],[sw*.4,sy+60],[sw*.38,wy],[hipW*.66,-Ht*.24],[-hipW*.66,-Ht*.24],[-sw*.38,wy]],wr.baju);
    isi(c,[[-hipW*.6,-Ht*.24],[hipW*.6,-Ht*.24],[hipW*.7,-30],[-hipW*.7,-30]],wr.celana);
    c.fillStyle='rgba(255,255,255,.55)';for(let i=0;i<9;i++){const x=(-.36+.36*(i%3))*sw,y=sy+150+Math.floor(i/3)*130;for(let q=0;q<5;q++){elips(c,x+Math.cos(q*1.257)*9,y+Math.sin(q*1.257)*9,6,6);c.fill();}}return;}
  isi(c,[[-sw*.4,wy+30],[sw*.4,wy+30],[hipW*.52,hy+44],[-hipW*.52,hy+44]],wr.celana,4.5);
  isi(c,[[-sw*.385,wy+16],[sw*.385,wy+16],[sw*.4,wy+44],[-sw*.4,wy+44]],['#5B4A5E','#3A2B40','#241A2A'],4.5);isi(c,[[-16,wy+12],[22,wy+12],[22,wy+48],[-16,wy+48]],['#FFF3B8','#F2C23E','#B7862A'],4);
  c.strokeStyle=wr.baju[2];c.lineWidth=4;c.beginPath();c.moveTo(4,sy+30);c.lineTo(6,wy+14);c.stroke();
  c.fillStyle=wr.baju[2];for(let i=0;i<4;i++){elips(c,14,sy+80+i*58,5,5);c.fill();}
  isi(c,[[-sw*.34,sy+92],[-sw*.1,sy+92],[-sw*.1,sy+160],[-sw*.22,sy+172],[-sw*.34,sy+160]],wr.baju,4);
  if(wr.jenis==='seragam'){isi(c,[[sw*.1,sy+92],[sw*.36,sy+92],[sw*.36,sy+122],[sw*.1,sy+122]],['#2B1A3F','#2B1A3F','#2B1A3F'],0);c.fillStyle='#fff';c.font="800 24px 'Baloo 2'";c.textAlign='center';c.textBaseline='middle';c.save();if(ARAH<0)c.scale(-1,1);c.fillText(wr.nama,(ARAH<0?-1:1)*sw*.23,sy+109);c.restore();
    isi(c,[[-14,sy+34],[18,sy+34],[14,sy+58],[32,wy-62],[4,wy-30],[-22,wy-62],[-10,sy+58]],['#4FC48A','#1F9A68','#0F6A4A'],4.5);}
}
'''
tok=tok.replace("function tokoh(c,o){",pakaian+"function tokoh(c,o){",1)
head=open('/tmp/claude-0/s/036283784022/scratchpad/kepala.html').read()
badan=open('/tmp/claude-0/s/036283784022/scratchpad/babak.js').read()
palet,dunia=badan.split('//@@DUNIA')
open('babak.html','w').write(head+palet+alat+tok+gum+efek_fokus+vin+dunia)
