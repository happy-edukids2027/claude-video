/* == 5. BENDA TOPIK ================================================================= */
const TD=7;
const P=(c,p,isi,o={})=>keping(c,p,{isi,tepi:TD,serat:.4,...o});
// poligon licin (Catmull-Rom tertutup)
function licin(p,n=8){const o=[],L=p.length;for(let i=0;i<L;i++){const a=p[(i-1+L)%L],b=p[i],d=p[(i+1)%L],e=p[(i+2)%L];
  for(let j=0;j<n;j++){const t=j/n,t2=t*t,t3=t2*t;o.push([0,1].map(k=>.5*(2*b[k]+(d[k]-a[k])*t+(2*a[k]-5*b[k]+4*d[k]-e[k])*t2+(3*b[k]-a[k]-3*d[k]+e[k])*t3)));}}return o;}
const dlm=(c,x,y,s,r,fn)=>{c.save();c.translate(x,y);c.rotate(r||0);c.scale(s,s);fn();c.restore();};
function garis(c,p,lw,w,tutup){c.save();c.strokeStyle=w||DAKWAT;c.lineWidth=lw;c.lineCap='round';c.lineJoin='round';c.beginPath();p.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));if(tutup)c.closePath();c.stroke();c.restore();}
function tulis(c,s,x,y,px,o={}){c.save();c.font=`${px}px ${o.f||FL}`;c.fillStyle=o.w||DAKWAT;c.textAlign=o.a||'center';c.textBaseline='middle';c.fillText(s,x,y+px*.05);c.restore();}
const ada=(c,x,y,k,r,b,fn)=>letak(c,x,y,{k,r:0,r0:r||.12,benih:b||1},fn);
// tanda betul lakar
function betul(c,x,y,s,k,w){if(k<=0)return;const a=[[-.5,0],[-.12,.42],[.62,-.55]].map(([u,v])=>[x+u*s,y+v*s]),e=E.out(k);
  const p=e<.4?[a[0],[lerp(a[0][0],a[1][0],e/.4),lerp(a[0][1],a[1][1],e/.4)]]:[a[0],a[1],[lerp(a[1][0],a[2][0],(e-.4)/.6),lerp(a[1][1],a[2][1],(e-.4)/.6)]];garis(c,p,s*.24,w||WARNA.hijau);}
// bulatan marker merah lakar (dilukis berperingkat)
function bulatMerah(c,x,y,rx,ry,k){if(k<=0)return;const p=[],n=Math.max(2,Math.round(64*E.io(k)));for(let i=0;i<=n;i++){const u=i/64,a=-2+u*TAU*1.13;p.push([x+Math.cos(a)*(rx+u*9),y+Math.sin(a)*(ry+u*6)]);}garis(c,p,10,COP);}
function hati(c,x,y,s,w,o){P(c,licin([[0,-.32],[.32,-.62],[.72,-.42],[.7,.06],[.02,.72],[-.7,.06],[-.72,-.42],[-.32,-.62]].map(([a,b])=>[x+a*s,y+b*s])),w||COP,o);}
function bintang(c,x,y,s,w,r=0,o){const p=[];for(let i=0;i<10;i++){const a=-PI/2+r+i*PI/5,q=i%2?s*.48:s;p.push([x+Math.cos(a)*q,y+Math.sin(a)*q]);}P(c,p,w||STABILO,{tepi:5,...o});}
function bulan(c,x,y,s){const p=[];for(let i=0;i<=26;i++){const a=-PI*.62+i/26*PI*1.24;p.push([x-Math.cos(a)*s,y+Math.sin(a)*s]);}for(let i=26;i>=0;i--){const a=-PI*.62+i/26*PI*1.24;p.push([x-Math.cos(a)*s*.62+s*.12,y+Math.sin(a)*s*.86]);}P(c,p,STABILO);}
const BENTUKBAJU=[[-52,-90],[-22,-78],[22,-78],[52,-90],[112,-46],[84,4],[56,-14],[58,92],[-58,92],[-56,-14],[-84,4],[-112,-46]];
function bajuT(c,x,y,s,w,r=0,o={}){dlm(c,x,y,s,r,()=>{P(c,BENTUKBAJU,w,o);garis(c,[[-22,-77],[-12,-62],[0,-57],[12,-62],[22,-77]],5,'rgba(44,53,87,.45)');});}
function seluar(c,x,y,s,w,r=0,o={}){dlm(c,x,y,s,r,()=>{P(c,[[-54,-90],[54,-90],[66,92],[14,92],[0,-14],[-14,92],[-66,92]],w,o);garis(c,[[-52,-68],[52,-68]],5,'rgba(255,255,255,.4)');});}
function bukuT(c,x,y,s,w,r=0,o={}){dlm(c,x,y,s,r,()=>{P(c,kotakP(-62,-82,130,164,8),'#FFFFFF');P(c,kotakP(-70,-86,130,164,10),w,{tepi:5,...o});c.fillStyle='rgba(44,53,87,.18)';c.fillRect(-70,-86,18,164);P(c,kotakP(-36,-52,78,46,4),KRIM,{tepi:0,bayang:.3});});}
function botol(c,x,y,s,w,r=0,o={}){dlm(c,x,y,s,r,()=>{P(c,kotakP(-24,-126,48,42,8),DAKWAT,{tepi:6});P(c,kotakP(-44,-90,88,184,24),w,o);c.fillStyle='rgba(255,255,255,.45)';c.fillRect(-30,-62,10,120);});}
function selipar(c,x,y,s,w,r=0){dlm(c,x,y,s,r,()=>{[-44,44].forEach(d=>{P(c,licin([[d-32,-70],[d+30,-72],[d+34,10],[d+26,76],[d-26,76],[d-34,10]]),w);garis(c,[[d-28,6],[d,-42],[d+28,6]],11,DAKWAT);});});}
function berus(c,x,y,s,r=0){dlm(c,x,y,s,r,()=>{P(c,kotakP(-12,-110,24,220,10),WARNA.biru,{tepi:6});P(c,kotakP(-34,-104,26,62,4),'#FFFFFF',{tepi:4});});}
// beg asrama terbuka: belakang dilukis dahulu, barang jatuh di antaranya, kemudian depan
function begBelakang(c,x,y,s){dlm(c,x,y,s,0,()=>{garis(c,[[-90,-150],[-80,-235],[80,-235],[90,-150]],30,'#FFFFFF');garis(c,[[-90,-150],[-80,-235],[80,-235],[90,-150]],18,DAKWAT);P(c,licin([[-230,-170],[230,-170],[246,-40],[-246,-40]]),'#C94F42');});}
function begDepan(c,x,y,s,buka=true){dlm(c,x,y,s,0,()=>{P(c,licin([[-244,-120],[0,-104],[244,-120],[270,60],[236,210],[0,222],[-236,210],[-270,60]]),AKSEN);
  P(c,kotakP(-150,20,300,140,26),'#E25F4E');garis(c,[[-120,52],[120,52]],7,STABILO);P(c,kotakP(104,48,18,40,6),STABILO,{tepi:0});
  c.fillStyle='#C94F42';c.fillRect(-206,-104,30,300);c.fillRect(176,-104,30,300);P(c,kotakP(-88,78,176,60,6),KRIM,{tepi:0,bayang:.4});tulis(c,'ASRAMA',0,108,42);});}
function rumah(c,x,y,s){dlm(c,x,y,s,0,()=>{P(c,kotakP(-92,-34,184,140),'#FFE3B8');P(c,[[-124,-24],[0,-126],[124,-24]],AKSEN);P(c,kotakP(-22,32,46,74,4),'#8A5A3C',{tepi:4});P(c,kotakP(-76,2,40,40,4),WARNA.biru,{tepi:4});P(c,kotakP(40,2,40,40,4),WARNA.biru,{tepi:4});});}
function bangunan(c,x,y,w,h){P(c,kotakP(x-w/2,y-h,w,h),'#FFF0CF');P(c,kotakP(x-w/2-18,y-h-32,w+36,44,6),AKSEN);const n=5,m=Math.floor(h/92);
  for(let i=0;i<n;i++)for(let j=0;j<m;j++){const u=x-w/2+w*(i+.5)/n;if(i===2&&j===m-1)continue;P(c,kotakP(u-32,y-h+40+j*92,64,50,4),(i+j)%3?WARNA.biru:STABILO,{tepi:5,bayang:.5});}
  P(c,kotakP(x-38,y-86,76,86,4),'#8A5A3C',{tepi:5});}
function jamLoceng(c,x,y,s,gegar,p=.0){const g=gegar?((NLANGKAH%2)*2-1)*.09:0;dlm(c,x,y,s,g,()=>{garis(c,[[-60,84],[-84,120]],20,DAKWAT);garis(c,[[60,84],[84,120]],20,DAKWAT);
  P(c,bulatP(-64,-92,44,34),STABILO);P(c,bulatP(64,-92,44,34),STABILO);P(c,kotakP(-9,-136,18,40,5),DAKWAT,{tepi:4});P(c,bulatP(0,0,108),AKSEN);P(c,bulatP(0,0,82),'#FFFFFF',{tepi:0});
  for(let i=0;i<12;i++){const a=i/12*TAU;garis(c,[[Math.cos(a)*64,Math.sin(a)*64],[Math.cos(a)*73,Math.sin(a)*73]],i%3?4:8);}
  const m=p*TAU*12-PI/2,h=p*TAU-PI/2;garis(c,[[0,0],[Math.cos(m)*56,Math.sin(m)*56]],7);garis(c,[[0,0],[Math.cos(h+PI*.95)*38,Math.sin(h+PI*.95)*38]],10,AKSEN);});
  if(gegar)for(const d of[-1,1])for(let i=0;i<3;i++){const a=(-.55+i*.42),q=(138+(NLANGKAH%2)*14)*s;garis(c,[[x+d*Math.cos(a)*q,y+Math.sin(a)*q-16*s],[x+d*Math.cos(a)*(q+34*s),y+Math.sin(a)*(q+34*s)-16*s]],8*s,COP);}}
function katil(c,x,y,s,tidur,kelip){dlm(c,x,y,s,0,()=>{P(c,kotakP(-250,-120,34,220,8),'#A8744E');P(c,kotakP(216,-50,34,150,8),'#A8744E');P(c,kotakP(-226,20,452,50,8),'#C08A60');P(c,kotakP(-218,-26,436,58,18),'#FFFFFF');
  P(c,licin([[-206,-66],[-96,-70],[-88,-20],[-208,-18]]),'#FFFFFF');
  if(tidur){dlm(c,-146,-66,.62,-1.2,()=>kepala(c,{rambut:'#2B2230',mata:'tidur',mulut:'senyum'}));}
  P(c,licin([[tidur?-96:-60,tidur?-78:-44],[60,tidur?-90:-48],[214,-46],[222,34],[tidur?-100:-60,34]]),WARNA.biru);for(let i=0;i<5;i++)bintangKecil(c,-40+i*54,-14+(i%2)*22,9,'#FFFFFF');});}
function bintangKecil(c,x,y,s,w){c.fillStyle=w;c.beginPath();for(let i=0;i<10;i++){const a=-PI/2+i*PI/5,q=i%2?s*.45:s;c[i?'lineTo':'moveTo'](x+Math.cos(a)*q,y+Math.sin(a)*q);}c.fill();}
// kepala watak, berpusat (0,0), jejari ±92
function kepala(c,o){const{kulit='#F0BC8E',rambut='#2B2230',mata='buka',mulut='senyum',tudung=null,air=0}=o;
  if(tudung)P(c,licin([[-104,-20],[-70,-104],[0,-126],[70,-104],[104,-20],[112,70],[64,128],[-64,128],[-112,70]]),tudung);
  else{P(c,bulatP(-92,8,20,24),kulit);P(c,bulatP(92,8,20,24),kulit);}
  P(c,bulatP(0,tudung?6:0,tudung?78:92,tudung?82:92),kulit,{tepi:tudung?0:TD});
  if(!tudung){P(c,licin([[-96,-6],[-92,-70],[-40,-112],[34,-112],[90,-72],[96,-4],[70,-34],[20,-50],[-34,-42],[-70,-30]]),rambut,{tepi:0,bayang:.6});}
  const kelip=mata==='buka'&&((NLANGKAH+(o.b||0)*17)%44<2);
  for(const d of[-32,32]){if(mata==='tidur'||kelip)garis(c,[[d-12,10],[d,17],[d+12,10]],6);else if(mata==='gembira')garis(c,[[d-13,14],[d,2],[d+13,14]],7);
    else{c.fillStyle=DAKWAT;c.beginPath();c.ellipse(d,8,9,12,0,0,TAU);c.fill();c.fillStyle='#fff';c.beginPath();c.arc(d+3,4,3.6,0,TAU);c.fill();if(mata==='sedih')garis(c,[[d-14*Math.sign(d)*-1,-22],[d+14*Math.sign(d)*-1*-1*-1,-12-6]],5);}}
  c.fillStyle='rgba(242,112,94,.38)';for(const d of[-52,52]){c.beginPath();c.ellipse(d,34,15,10,0,0,TAU);c.fill();}
  if(mulut==='cakap'){const b=6+12*hash(Math.floor(NLANGKAH/2)*3.1+(o.b||0));c.fillStyle='#8C2F33';c.beginPath();c.ellipse(0,44,17,b,0,0,TAU);c.fill();}
  else if(mulut==='sedih')garis(c,[[-18,54],[0,42],[18,54]],7);else if(mulut==='besar'){c.fillStyle='#8C2F33';c.beginPath();c.moveTo(-26,34);c.quadraticCurveTo(0,82,26,34);c.closePath();c.fill();}
  else garis(c,[[-20,38],[-8,48],[8,48],[20,38]],7);
  if(air>0){c.fillStyle='#6FB4EA';c.beginPath();c.ellipse(-38,30+air*40,8,12,0,0,TAU);c.fill();}}
// budak: (x,y)= tapak kaki. tangan: [kiri,kanan] titik hujung relatif bahu
function budak(c,x,y,s,o={}){const{baju='#8FBCE6',seluarW='#4A5688',tangan=[[-50,100],[50,100]],kulit='#F0BC8E',duduk=false,beg=null}=o,lon=(o.lon??1)*Math.sin(NLANGKAH*.32+(o.b||0))*4;
  dlm(c,x,y,s,0,()=>{
    if(beg)P(c,kotakP(-108,-268,216,176,50),beg);
    if(!duduk){for(const d of[-34,34]){P(c,kotakP(d-26,-110,52,96,8),seluarW,{tepi:6});P(c,licin([[d-30,-20],[d+24,-20],[d+34,4],[d-32,4]]),'#FFFFFF',{tepi:5});}}
    const ln=(d,t)=>{const x0=d*72,y0=-236;garis(c,[[x0,y0],[x0+t[0]*.55+d*14,y0+t[1]*.5],[x0+t[0],y0+t[1]]],50,PUTIH);garis(c,[[x0,y0],[x0+t[0]*.55+d*14,y0+t[1]*.5],[x0+t[0],y0+t[1]]],36,kulit);garis(c,[[x0,y0],[x0+t[0]*.4+d*9,y0+t[1]*.36]],44,baju);};
    ln(-1,tangan[0]);
    P(c,licin([[-70,-268],[70,-268],[88,-190],[84,-92],[-84,-92],[-88,-190]]),baju);
    if(beg){garis(c,[[-52,-262],[-56,-130]],20,beg);garis(c,[[52,-262],[56,-130]],20,beg);}
    ln(1,tangan[1]);
    c.translate(0,-352+lon);c.rotate((o.condong||0)+lon*.004);kepala(c,{...o,kulit});});}
// gelembung cakap
function gelembung(c,x,y,baris,px,k,ekor,o={}){if(k<=0)return;c.font=`${px}px ${FL}`;const w=Math.max(...baris.map(b=>c.measureText(b).width))+px*1.3,h=baris.length*px*1.08+px*.8;
  letak(c,x,y,{k,r0:.08,benih:o.b||3},a=>{const p=kotakP(x-w/2,y-h/2,w,h,px*.6);
    P(c,[[ekor[0],ekor[1]],[x+Math.sign(ekor[0]-x||1)*w*.10+30,y+(ekor[1]>y?h/2-8:-h/2+8)],[x+Math.sign(ekor[0]-x||1)*w*.10-30,y+(ekor[1]>y?h/2-8:-h/2+8)]],o.w||'#FFFFFF',{tepi:0});P(c,p,o.w||'#FFFFFF',{tepi:4,angkat:a});
    baris.forEach((b,i)=>tulis(c,b,x,y+(i-(baris.length-1)/2)*px*1.08,px));});}
// nota lekat
function nota(c,x,y,w,h,baris,px,k,r,warna,b,f){if(k<=0)return;letak(c,x,y,{k,r,r0:-.14,benih:b},a=>{keping(c,koyak(kotakP(x-w/2,y-h/2,w,h,3),1.5,b,14),{isi:warna,angkat:a+.1});pita(c,x,y-h/2+2,130,40,.03,b+2);
  baris.forEach((t,i)=>tulis(c,t,x,y+10+(i-(baris.length-1)/2)*px*1.1,px,{f:f||FL}));});}
function sampul(c,x,y,w,h,teks,masuk,b){ // sampul mingguan: RM masuk dari atas (0..1)
  P(c,kotakP(x-w/2,y-h/2,w,h,8),'#E9C58F');if(masuk>0){const e=E.out(masuk);wang(c,x,lerp(y-h*1.35,y-h*.42,e),.72,(1-e)*.3);}
  P(c,[[x-w/2,y-h/2+26],[x,y+6],[x+w/2,y-h/2+26],[x+w/2,y+h/2],[x-w/2,y+h/2]],'#F7DDB0',{tepi:0});tulis(c,teks,x,y+h*.27,50);}
function wang(c,x,y,s,r=0){dlm(c,x,y,s,r,()=>{P(c,kotakP(-120,-62,240,124,8),WARNA.mint);P(c,bulatP(0,0,42),'#CDEBD9',{tepi:0,bayang:.3});tulis(c,'RM',0,0,46,{f:FT,w:'#2E7D5B'});});}
function syiling(c,x,y,s){P(c,bulatP(x,y,34*s),STABILO,{tepi:5});c.strokeStyle='#D9A326';c.lineWidth=5*s;c.beginPath();c.arc(x,y,23*s,0,TAU);c.stroke();}
function dompet(c,x,y,s,isi,r=0){dlm(c,x,y,s,r,()=>{if(isi>0){wang(c,-20,-96+(1-isi)*110,1,-.08);wang(c,34,-78+(1-isi)*100,1,.1);}P(c,kotakP(-170,-80,340,210,26),'#8A5A3C');P(c,kotakP(-170,-34,340,164,26),'#A96F4A',{tepi:0});P(c,kotakP(82,14,110,62,24),'#8A5A3C',{tepi:5});P(c,bulatP(116,45,13),STABILO,{tepi:0});garis(c,[[-146,106],[70,106]],4,'rgba(255,255,255,.5)');});}
function masjid(c,x,y,s){dlm(c,x,y,s,0,()=>{P(c,kotakP(-60,-6,120,66,4),'#FFFFFF');P(c,licin([[-54,-4],[-46,-50],[0,-92],[46,-50],[54,-4]]),WARNA.hijau);garis(c,[[0,-92],[0,-112]],7,STABILO);P(c,licin([[-18,60],[-18,24],[0,8],[18,24],[18,60]]),'#8A5A3C',{tepi:0});P(c,kotakP(66,-60,20,120,6),'#FFFFFF');});}
function bukuBuka(c,x,y,s){dlm(c,x,y,s,0,()=>{P(c,[[0,-34],[-84,-50],[-84,40],[0,56]],'#FFFFFF');P(c,[[0,-34],[84,-50],[84,40],[0,56]],'#F1F5FF');for(let i=0;i<3;i++){garis(c,[[-68,-24+i*20],[-16,-14+i*20]],5,WARNA.biru);garis(c,[[68,-24+i*20],[16,-14+i*20]],5,WARNA.biru);}});}
function bola(c,x,y,s,r){dlm(c,x,y,s,r,()=>{P(c,bulatP(0,0,62),'#FFFFFF');const p=[];for(let i=0;i<5;i++){const a=-PI/2+i*TAU/5;p.push([Math.cos(a)*24,Math.sin(a)*24]);garis(c,[[Math.cos(a)*24,Math.sin(a)*24],[Math.cos(a)*58,Math.sin(a)*58]],6);}jalan(c,p);c.fillStyle=DAKWAT;c.fill();});}
function lampu(c,x,y,s){dlm(c,x,y,s,0,()=>{garis(c,[[0,0],[-26,-90],[40,-156]],14,DAKWAT);P(c,kotakP(-50,-6,100,18,8),DAKWAT,{tepi:5});P(c,[[14,-190],[74,-146],[118,-96],[10,-104]],AKSEN);c.fillStyle='rgba(255,226,120,.35)';c.beginPath();c.moveTo(14,-100);c.lineTo(114,-94);c.lineTo(190,0);c.lineTo(20,0);c.fill();});}
// kad angka + dua jalur tajuk
function judul(c,ts,t0,no,a,b){const k=i=>seg(ts,t0+i*.22,t0+i*.22+.4);
  ada(c,165,385,k(0),.2,no*7,an=>{keping(c,kotakP(90,290,150,190,18),{isi:COP,tepi:9,angkat:an});tulis(c,String(no),165,385,130,{f:FT,w:KRIM});});
  jalur(c,a,272,332,58,{sejajar:'kiri',k:k(1),r:-.012,benih:no*3+1,maks:560,isi:'#FFFFFF'});jalur(c,b,272,446,84,{sejajar:'kiri',k:k(2),r:.01,benih:no*3+2,maks:560,isi:STABILO});}
function tajuk1(c,ts,t0,no,a){ada(c,140,352,seg(ts,t0,t0+.35),.2,no*9,an=>{keping(c,kotakP(88,290,104,124,14),{isi:COP,tepi:8,angkat:an});tulis(c,String(no),140,352,84,{f:FT,w:KRIM});});
  jalur(c,a,224,352,70,{sejajar:'kiri',k:seg(ts,t0+.18,t0+.55),r:-.01,benih:no*5,maks:620,isi:STABILO});}
