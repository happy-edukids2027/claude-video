/* GAYA: KARTUN CEL CERAH · Masuk Asrama Boleh Ubah Personaliti Anak?
   1 palet · 2 alat cel · 3 watak · 4 efek · 5 kamera · 6 dunia asrama · 7 beg, teddy, buih · 8 SCENE */
const P={tinta:'#2B1A3F',langit:['#35B4E6','#93DDF2','#FFE8C4'],awan:['#FFFFFF','#E4F1FB','#B9D3EC'],bukit:['#BDE6DF','#8FD0C4','#6DB9A8'],
  pohon:['#B4E86A','#5FC253','#2F8C50'],aksen:'#FF4F8B',air:['#E6FAFF','#86DCFF','#3AA6E2'],
  tembok:['#FFE9CF','#FFCF9F','#E2A06E'],bumbung:['#FF9A70','#E8683F','#A93F2A'],pintu:['#53C9BC','#1F9E97','#12706F'],
  kain:['#8B6BE8','#6A48CF','#4A2E9C'],beg:['#FF8FB8','#F2507F','#B52B5E'],teddy:['#F2BE84','#CF8E50','#96592B']};
const KULIT=['#F6C79C','#DB9A6B','#A8653F'];
const TOKOH={
  A:{nama:'ADAM',jenis:'seragam',kulit:KULIT,rambut:['#4C4166','#2C2440','#191226'],baju:['#FFFFFF','#E9EEFA','#B4C1DE'],
     celana:['#7FA06A','#56794A','#365233'],sepatu:['#FFFFFF','#DCE4F2','#9DABC8'],iris:'#8A5426',jepit:'#FFB833',potongan:'cepak'},
  MAK:{nama:'MAK',jenis:'kurung',kulit:KULIT,rambut:['#4C4166','#2C2440','#191226'],tudung:['#FFB3CB','#F2799F','#BF4A74'],baju:['#7FDDD0','#36B5A8','#1C827C'],
     celana:['#4FC0B4','#27958D','#15696A'],sepatu:['#FFE3B0','#E0A860','#A87232'],iris:'#6B3F1E',jepit:'#fff',potongan:'tudung'},
  AYAH:{nama:'AYAH',jenis:'kemeja',kulit:KULIT,rambut:['#4A4458','#2B2636','#17131F'],baju:['#9CCBFF','#5E9BEA','#3768B5'],
     celana:['#8C7A6B','#665546','#43362C'],sepatu:['#6B5B52','#463933','#2A211D'],iris:'#5A3417',jepit:'#fff',potongan:'cepak'}};

//@@DUNIA
/* == 5. KAMERA == */
const KAM=[[0,575,1040,2.05],[1.35,600,1035,1.92],[1.95,540,800,1.08],[3.0,540,796,1.09],[3.4,535,790,1.13],[4.75,530,786,1.17],[5.05,490,700,2.1],[8,490,696,2.2]];
function kamera(t){let i=0;while(i<KAM.length-2&&t>KAM[i+1][0])i++;const a=KAM[i],b=KAM[i+1],k=E.io(seg(t,a[0],b[0]));
  const g=Math.max(0,1-Math.abs(t-T.zipHabis)/.12);
  return{x:lerp(a[1],b[1],k)+nz(t*.45,3)*6,y:lerp(a[2],b[2],k)+nz(t*.45,7)*5,z:lerp(a[3],b[3],k),gy:g*9*Math.sin(t*70)};}
function pasang(c,cam,d){const z=1+(cam.z-1)*d,cx=W/2+(cam.x-W/2)*d,cy=H/2+(cam.y-H/2)*d;c.setTransform(z,0,0,z,W/2-cx*z,H/2-cy*z+cam.gy*d);}
function keLayar(cam,x,y,d=1){const z=1+(cam.z-1)*d,cx=W/2+(cam.x-W/2)*d,cy=H/2+(cam.y-H/2)*d;return[W/2+(x-cx)*z,H/2+(y-cy)*z+cam.gy*d];}

/* == 6. DUNIA ASRAMA (latar tanpa garis) == */
function langit(c,cam,t){pasang(c,cam,.04);const g=c.createLinearGradient(0,0,0,1150);P.langit.forEach((k,i)=>g.addColorStop([0,.5,1][i],k));c.fillStyle=g;c.fillRect(-600,-500,2300,3000);
  pasang(c,cam,.06);const s=c.createRadialGradient(860,260,0,860,260,460);s.addColorStop(0,'rgba(255,250,220,1)');s.addColorStop(.2,'rgba(255,244,200,.6)');s.addColorStop(1,'rgba(255,240,200,0)');c.fillStyle=s;c.fillRect(300,-300,1200,1100);
  pasang(c,cam,.12);[[80,330,130],[620,210,95],[980,470,88],[300,560,70]].forEach(([x,y,r],i)=>gumpal(c,x+t*(9+i*3),y,r,P.awan,AWAN));
  pasang(c,cam,.22);c.fillStyle=P.bukit[0];c.beginPath();c.moveTo(-400,1300);for(let i=0;i<=26;i++)c.lineTo(-400+i*75,800-Math.sin(i*.6)*70-Math.sin(i*1.7)*18);c.lineTo(1600,1300);c.fill();}
function palma(c,x,y,h,t,b){c.strokeStyle='#B98A5E';c.lineWidth=26;c.lineCap='round';const g=Math.sin(t*1.2+b)*10;c.beginPath();c.moveTo(x,y);c.quadraticCurveTo(x+24,y-h*.5,x+g,y-h);c.stroke();
  c.strokeStyle='rgba(80,40,30,.25)';c.lineWidth=5;for(let i=1;i<9;i++){const u=i/9,yy=y-h*u,xx=x+24*2*u*(1-u)+g*u*u;c.beginPath();c.moveTo(xx-12,yy);c.lineTo(xx+12,yy-5);c.stroke();}
  for(let p=0;p<2;p++)for(let i=0;i<8;i++){const a=-PI+i*PI/7+Math.sin(t*1.5+i+b)*.05,L=170-p*30,ex=x+g+Math.cos(a)*L,ey=y-h+Math.sin(a)*L*.65+70;c.fillStyle=P.pohon[2-p-(i<3&&p?1:0)];
    c.beginPath();c.moveTo(x+g,y-h);c.quadraticCurveTo(x+g+Math.cos(a)*L*.6,y-h+Math.sin(a)*L-20,ex,ey);c.quadraticCurveTo(x+g+Math.cos(a)*L*.45,y-h+Math.sin(a)*L*.7+22,x+g,y-h+12);c.fill();}}
function blok(c,cam,t){pasang(c,cam,.55);
  isi(c,[[-200,420],[-120,300],[1300,300],[1380,420]],P.bumbung,0,.3,.8);c.fillStyle='rgba(120,40,30,.22)';for(let x=-160;x<1360;x+=44)c.fillRect(x,310,7,110);
  c.fillStyle=P.bumbung[2];c.fillRect(-200,414,1580,16);
  for(let f=0;f<4;f++){const y=430+f*215;c.fillStyle='#D98F63';c.fillRect(-170,y,1520,215);
    const g=c.createLinearGradient(0,y,0,y+90);g.addColorStop(0,'rgba(90,40,70,.5)');g.addColorStop(1,'rgba(90,40,70,0)');
    for(let i=0;i<9;i++){const x=-150+i*170;isi(c,[[x+16,y+28],[x+80,y+28],[x+80,y+215],[x+16,y+215]],P.pintu,0,.3,.8);c.fillStyle='#FFE9A8';elips(c,x+70,y+120,5,5);c.fill();
      c.fillStyle='#FFF4D2';c.fillRect(x+96,y+36,56,76);c.fillStyle='#8FCFE8';for(let q=0;q<5;q++)c.fillRect(x+100,y+40+q*14,48,9);}
    c.fillStyle=g;c.fillRect(-170,y,1520,90);
    for(let i=0;i<10;i++){const x=-170+i*170;isi(c,[[x-13,y],[x+13,y],[x+13,y+215],[x-13,y+215]],P.tembok,0,.3,.75);}
    isi(c,[[-170,y+140],[1350,y+140],[1350,y+215],[-170,y+215]],P.tembok,0,.55,.95);c.fillStyle=P.tembok[0];c.fillRect(-170,y+134,1520,12);c.fillStyle='rgba(180,100,60,.28)';c.fillRect(-170,y+203,1520,12);
    /* jemuran */
    for(let i=0;i<7;i++){if(hash(i+f*7)<.42)continue;const x=-120+i*200+hash(i*3+f)*50,k=['#FF7FA5','#FFFFFF','#5CC8F2','#FFD257','#8FDB74'][Math.floor(hash(i*5+f)*5)],a=Math.sin(t*2+i*1.3+f)*5;c.fillStyle=k;
      jalur(c,[[x,y+138],[x+54,y+138],[x+52+a,y+204],[x+4+a,y+204]]);c.fill();c.fillStyle='rgba(43,26,63,.13)';jalur(c,[[x+34,y+138],[x+54,y+138],[x+52+a,y+204],[x+36+a,y+204]]);c.fill();}}
  c.fillStyle='rgba(255,240,215,.22)';c.fillRect(-300,280,1800,1100);}
function pagar(c,cam,t){pasang(c,cam,.72);palma(c,980,1230,640,t,1);palma(c,20,1240,760,t,3);
  pasang(c,cam,.8);c.fillStyle='#E9CFA4';c.fillRect(-500,1120,2200,900);c.fillStyle='#F7E3BE';jalur(c,[[330,1120],[760,1120],[1200,1700],[-100,1700]]);c.fill();
  for(let i=0;i<13;i++){const x=-160+i*120;if(x>300&&x<760)continue;gumpal(c,x,1110+hash(i)*14,82,P.pohon,DAUN);if(i%2){c.fillStyle='#FF7FB0';for(let q=0;q<4;q++){elips(c,x-30+q*22,1080+hash(q+i)*40,9,9);c.fill();}}}
  /* tiang papan nama menegak */
  pasang(c,cam,.88);isi(c,[[66,410],[214,410],[214,1210],[66,1210]],P.tembok,0,.3,.78);isi(c,[[48,376],[232,376],[232,412],[48,412]],P.bumbung,0);
  isi(c,[[84,436],[196,436],[196,1080],[84,1080]],P.pintu,0,.4,.85);c.fillStyle='#fff';c.font="400 88px 'Luckiest Guy'";c.textAlign='center';c.textBaseline='middle';[...'ASRAMA'].forEach((h,i)=>c.fillText(h,140,502+i*103));}
function meja(c,cam,t){pasang(c,cam,1);
  isi(c,[[-300,1210],[1380,1210],[1440,1296],[-360,1296]],P.kain,5,.45,.9);isi(c,[[-360,1296],[1440,1296],[1440,2400],[-360,2400]],[P.kain[1],P.kain[1],P.kain[2]],5,.5,.8);
  c.fillStyle='rgba(43,26,63,.16)';for(let i=0;i<9;i++){const x=-300+i*200+Math.sin(t+i)*3;jalur(c,[[x,1300],[x+46,1300],[x+80,2400],[x-20,2400]]);c.fill();}
  c.beginPath();c.moveTo(-360,1296);c.lineTo(1440,1296);for(let i=0;i<=20;i++){const x=1440-i*90;c.lineTo(x,1330);c.quadraticCurveTo(x-45,1384+Math.sin(t*2+i)*3,x-90,1330);}c.closePath();warnai(c,['#FFE27A','#FFD23F','#E0A21E'],[-360,1296,1800,90],4.5,.6,.95);
  /* borang + pen + kunci */
  isi(c,[[70,1226],[205,1222],[190,1286],[38,1288]],['#fff','#F2F5FF','#C9D3EA'],4);c.strokeStyle='#9FB0D6';c.lineWidth=4;c.beginPath();for(let i=0;i<4;i++){c.moveTo(80-i*6,1238+i*12);c.lineTo(180-i*5,1236+i*12);}c.stroke();
  kapsul(c,[214,1276],[262,1236],6,4,['#7CE0FF','#2EB4EC','#1A78B5'],4);
  c.lineWidth=8;c.strokeStyle='#F2B52E';elips(c,935,1258,20,16);c.stroke();c.beginPath();c.moveTo(955,1260);c.lineTo(1005,1268);c.moveTo(990,1266);c.lineTo(987,1282);c.stroke();}

/* == 7. BEG, TEDDY, BUIH == */
const T={zipMula:.12,zipHabis:1.45,telinga:1.62,toleh:2.0,buih:3.0,kejut:4.8};
function zipK(t){const n=4,u=seg(t,T.zipMula,T.zipHabis)*n,i=Math.floor(u);return Math.min(1,(i+E.io(clamp((u-i)*1.25)))/n);}
function teddy(c,x,y,s,rot,sq=0,t=0){c.save();c.translate(x,y);c.rotate(rot);c.scale(s*(1+sq*.25),s*(1-sq*.3));const K=P.teddy;
  for(const d of[-1,1]){elips(c,d*62,-62,32,32);warnai(c,K,[d*62-32,-94,64,64],5);elips(c,d*62,-60,16,16);c.fillStyle='#FFD9C2';c.fill();}
  elips(c,0,0,92,80);warnai(c,K,[-92,-80,184,160],5,.5,.86);elips(c,0,26,40,30);warnai(c,['#FFE9CF','#FFE0BD','#E5B98C'],[-40,-4,80,60],4);
  elips(c,0,12,14,10);c.fillStyle=P.tinta;c.fill();c.strokeStyle=P.tinta;c.lineWidth=4.5;c.lineCap='round';c.beginPath();c.moveTo(0,20);c.lineTo(0,32);c.moveTo(-14,38);c.quadraticCurveTo(0,sq>.3?26:44,14,38);c.stroke();
  for(const d of[-1,1]){if(sq>.3){c.lineWidth=6;c.beginPath();c.moveTo(d*48,-22);c.lineTo(d*28,-12);c.lineTo(d*48,-2);c.stroke();}else{elips(c,d*38,-12,11,13);c.fillStyle=P.tinta;c.fill();elips(c,d*38-4,-17,4,4);c.fillStyle='#fff';c.fill();}}
  c.restore();}
/* beg: x 250..850, y 990..1262; zip bergerak kiri -> kanan */
const BG={x0:262,x1:846,atas:1010};
function lengkung(x){const u=(x-BG.x0)/(BG.x1-BG.x0);return BG.atas-34*Math.sin(PI*u);}
function begBelakang(c,t){const z=zipK(t),xz=lerp(BG.x0+30,BG.x1-26,z);if(z<1){
    c.beginPath();c.moveTo(xz,lengkung(xz));c.quadraticCurveTo((xz+BG.x1)/2,BG.atas-120*(1-z)-34,BG.x1-10,BG.atas-6);c.lineTo(BG.x1-10,BG.atas+80);c.lineTo(xz,BG.atas+60);c.closePath();warnai(c,['#8E2450','#6E1740','#4C0D2D'],[xz,880,BG.x1-xz,200],5);
    /* baju terlipat */
    [['#5CC8F2',0],['#FFD257',1],['#fff',2]].forEach(([k,i])=>{const x=lerp(470+i*95,700+i*30,z);if(x>xz+30)isi(c,[[x-50,BG.atas+30],[x-44,BG.atas-46+i*9],[x+46,BG.atas-52+i*7],[x+52,BG.atas+30]],[k,k,'rgba(43,26,63,.25)'],4.5,.4,.93);});}
  const tekan=Math.abs(Math.sin(seg(t,T.zipMula,T.zipHabis)*PI*4));
  if(z<.97)teddy(c,752,lerp(905,1000,z)+tekan*26,1.05,.12+Math.sin(t*16)*.03,tekan,t);
  const k=E.pegas?E.back(seg(t,T.telinga,T.telinga+.3)):1;
  if(t>T.telinga)teddy(c,748,lerp(1080,1000-6*Math.sin(t*3),k),1.0,.18+Math.sin(t*2.6)*.06,.15*(1-k),t);
  return{xz,tekan};}
function begDepan(c,t,xz){const b=BG;
  c.beginPath();c.moveTo(b.x0,b.atas+30);c.quadraticCurveTo(b.x0+4,b.atas-4,b.x0+40,lengkung(b.x0+40));for(let i=0;i<=16;i++){const x=lerp(b.x0+40,b.x1-20,i/16);c.lineTo(x,lengkung(x)+(x>xz?Math.min(16,(x-xz)*.2):0));}
  c.quadraticCurveTo(b.x1+16,b.atas+10,b.x1+14,b.atas+60);c.lineTo(b.x1+6,1230);c.quadraticCurveTo(b.x1,1268,b.x1-40,1268);c.lineTo(b.x0+36,1268);c.quadraticCurveTo(b.x0-6,1266,b.x0-8,1228);c.closePath();warnai(c,P.beg,[b.x0,b.atas-30,600,300],6,.34,.82);
  for(const x of[370,690]){isi(c,[[x,lengkung(x)+18],[x+44,lengkung(x)+18],[x+46,1266],[x-2,1266]],['#FFE27A','#FFD23F','#D9981E'],4.5);}
  isi(c,[[438,1104],[670,1104],[676,1236],[432,1236]],P.beg,5,.5,.9);c.save();c.setLineDash([12,9]);c.strokeStyle='rgba(255,255,255,.75)';c.lineWidth=4;c.strokeRect(448,1118,214,106);c.restore();
  /* tag nama */
  const a=Math.sin(t*3)*.06;c.save();c.translate(556,1128);c.rotate(-.05+a);isi(c,[[-84,0],[84,0],[84,74],[-84,74]],['#fff','#F7FAFF','#CED8EE'],5);c.fillStyle=P.tinta;c.font="400 52px 'Luckiest Guy'";c.textAlign='center';c.textBaseline='middle';c.fillText('ADAM',0,42);c.restore();
  /* pemegang */
  c.lineCap='round';c.lineWidth=26;c.strokeStyle=P.tinta;c.beginPath();c.moveTo(392,1064);c.bezierCurveTo(420,1108,690,1108,712,1064);c.stroke();c.lineWidth=16;c.strokeStyle='#FFD23F';c.stroke();
  /* gigi zip */
  c.lineWidth=12;c.strokeStyle=P.tinta;c.beginPath();for(let x=b.x0+34;x<=xz;x+=8)x===b.x0+34?c.moveTo(x,lengkung(x)+7):c.lineTo(x,lengkung(x)+7);c.stroke();
  c.setLineDash([6,7]);c.lineWidth=7;c.strokeStyle='#F4F7FF';c.stroke();c.setLineDash([]);}
function penarik(c,t,xz){const y=lengkung(xz)+6;isi(c,[[xz-16,y-14],[xz+16,y-12],[xz+16,y+12],[xz-16,y+14]],['#fff','#DDE4F2','#94A2C0'],4.5);
  const k=(t>T.zipMula&&t<T.zipHabis+.1)?1:0;if(k)for(let i=0;i<5;i++){const f=(t*4+i*.2)%1;c.strokeStyle=P.tinta;c.lineWidth=6*(1-f);c.beginPath();const a=PI+(-.7+i*.35);c.moveTo(xz+Math.cos(a)*(46+f*26),y+Math.sin(a)*(46+f*26));c.lineTo(xz+Math.cos(a)*(74+f*44),y+Math.sin(a)*(74+f*44));c.stroke();}}
/* buih "akan jadi siapa?": tiga versi Adam */
function buih(c,cam,t){const B=[[232,476,116,'marah',['#FFC1B0','#FF8E78'],0],[540,300,128,'senang',['#FFF0A8','#FFD23F'],.28],[822,484,116,'sedih',['#BFE6FF','#7CBDF0'],.56]];
  const hil=1-seg(t,T.kejut-.05,T.kejut+.15);if(hil<=0)return;
  B.forEach(([x,y,r,ek,bg,d],i)=>{const k=E.back(seg(t,T.buih+d,T.buih+d+.38))*hil;if(k<=0)return;pasang(c,cam,1);const yy=y+Math.sin(t*2.4+i*2)*9;
    for(let q=0;q<3;q++){const u=.2+q*.22,px=lerp(490,x,u+.06),py=lerp(560,yy+r*.6,u+.06);if(i===1&&q<1)continue;elips(c,px,py,(8+q*6)*k,(8+q*6)*k);c.fillStyle='#fff';c.fill();c.lineWidth=5;c.strokeStyle=P.tinta;c.stroke();}
    c.translate(x,yy);c.scale(k,k);c.rotate(Math.sin(t*3+i)*.04);elips(c,7,11,r+8,r+8);c.fillStyle=P.tinta;c.fill();elips(c,0,0,r,r);const g=c.createRadialGradient(-30,-40,10,0,0,r);g.addColorStop(0,bg[0]);g.addColorStop(1,bg[1]);c.fillStyle=g;c.fill();
    c.save();c.clip();c.strokeStyle='rgba(255,255,255,.4)';c.lineWidth=16;for(let a=0;a<8;a++){c.beginPath();c.moveTo(0,0);c.lineTo(Math.cos(a*PI/4+t*.6)*200,Math.sin(a*PI/4+t*.6)*200);c.stroke();}
    kapsul(c,[0,70],[-4,190],70,90,TOKOH.A.baju,5);c.translate(-8,18);c.scale(1.05,1.05);kepala(c,TOKOH.A,{...EKSPRESI[ek],airmata:ek==='sedih'?.6:0},t,0,i+2,170);c.restore();
    elips(c,0,0,r,r);c.lineWidth=9;c.strokeStyle='#fff';c.stroke();c.lineWidth=5;c.strokeStyle=P.tinta;elips(c,0,0,r+6,r+6);c.stroke();});}
function tanya(c,cam,t){for(let i=0;i<3;i++){const k=E.back(seg(t,T.buih+.75+i*.12,T.buih+1.05+i*.12))*(1-seg(t,T.kejut-.05,T.kejut+.1));if(k<=0)continue;pasang(c,cam,1);c.translate([372,708,668][i],[372,372,610][i]);c.rotate([-.25,.22,.3][i]+Math.sin(t*4+i)*.08);c.scale(k,k);
  c.font="400 96px 'Luckiest Guy'";c.textAlign='center';c.textBaseline='middle';c.lineJoin='round';c.lineWidth=18;c.strokeStyle=P.tinta;c.strokeText('?',0,0);c.fillStyle=['#FF7FB0','#FFD23F','#5CD6FF'][i];c.fillText('?',0,0);}}
function habuk(c,cam,t){pasang(c,cam,1.15);for(let i=0;i<13;i++){const u=(hash(i)+t*.05*(1+hash(i+9)))%1;c.fillStyle=i%3?'rgba(255,255,235,.8)':'rgba(255,150,185,.85)';const x=1100-u*1250+Math.sin(t+i)*20,y=200+hash(i+4)*1100+u*240;c.save();c.translate(x,y);c.rotate(t*1.4+i);c.beginPath();c.ellipse(0,0,i%3?4:11,i%3?4:6,0,0,7);c.fill();c.restore();}}

/* == 8. SCENE == */
function babak1(c,t){const cam=kamera(t);langit(c,cam,t);blok(c,cam,t);pagar(c,cam,t);
  /* mak & ayah di belakang */
  pasang(c,cam,.9);const lamb=Math.sin(t*7)*46;
  tokoh(c,{x:985,y:1440,s:.64,arah:-1,t:t+1,pose:{...POSE.diri},ekspresi:EKSPRESI.netral,warna:TOKOH.AYAH,biji:2});
  tokoh(c,{x:862,y:1425,s:.6,arah:-1,t,pose:{...POSE.diri,jauh:[215+lamb,-1010],kJ:1},ekspresi:{...EKSPRESI.senang,cemas:.6},warna:TOKOH.MAK,biji:1});
  const z=zipK(t),xz=lerp(BG.x0+30,BG.x1-26,z),y=lengkung(xz),usaha=t<T.zipHabis;
  const pose=kunci(t,[[0,{...POSE.iris,miring:.07,tengok:.2}],[T.toleh-.2,{...POSE.iris,tD:'buka',tengok:-.1,miring:-.02},.35],[T.buih+.5,{...POSE.pikir,kJ:-1,tengok:-.06},.35],[T.kejut,{...POSE.iris,kD:-1,kJ:1,tD:'buka',miring:0,tengok:0},.02]],POSE);
  const eks=kunci(t,[[0,{...EKSPRESI.marah,ly:.8,lx:.6,cemas:-.2,mulutO:.1,pipi:.6}],[T.zipHabis,{...EKSPRESI.senang},.15],[T.toleh+.2,{...EKSPRESI.sedih,airmata:0,ly:-.5,lx:.5},.3],[T.buih+.2,{...EKSPRESI.kaget,lx:-.8,ly:-.7,mulutO:.2,buka:1.15},.2],[T.buih+.65,{...EKSPRESI.kaget,lx:.1,ly:-1,mulutO:.2,buka:1.15},.2],[T.buih+1.1,{...EKSPRESI.kaget,lx:1,ly:-.7,mulutO:.2,buka:1.15},.2],[T.kejut,'kaget',.12]],EKSPRESI);
  const raih=t<T.zipHabis+.12?{dekat:[Math.min(xz+4,735),y-6],jauh:[770,lerp(840,945,z)+Math.abs(Math.sin(z*PI*4))*20]}:t<T.buih+.5?{dekat:[lerp(735,335,E.io(seg(t,T.zipHabis+.12,T.toleh+.2))),985],jauh:[lerp(770,640,E.io(seg(t,T.zipHabis+.12,T.toleh+.1))),985]}:t<T.kejut?{jauh:[640,985]}:{dekat:[lerp(500,352,E.back(seg(t,T.kejut,T.kejut+.25))),lerp(780,700,seg(t,T.kejut,T.kejut+.2))+Math.sin(t*30)*2],jauh:[lerp(640,622,E.io(seg(t,T.kejut,T.kejut+.2))),lerp(985,700,E.io(seg(t,T.kejut,T.kejut+.2)))+Math.cos(t*30)*2]};
  const A={x:470,y:1938,s:1.4,t:usaha?t*3:t,pose,ekspresi:eks,warna:TOKOH.A,raih,bicara:0};
  pasang(c,cam,1);tokoh(c,{...A,lapis:'badan'});meja(c,cam,t);
  c.fillStyle='rgba(43,26,63,.28)';elips(c,560,1268,330,22);c.fill();
  begBelakang(c,t);begDepan(c,t,xz);if(t<T.zipHabis+.4)penarik(c,t,xz);else penarik(c,9,BG.x1-26);
  pasang(c,cam,1);tokoh(c,{...A,lapis:'lengan'});
  if(t>T.telinga)for(let i=0;i<4;i++){const f=seg(t,T.telinga+i*.05,T.telinga+.7);if(f<1)bintang(c,748+Math.cos(i*1.6+.6)*(130+f*50),930+Math.sin(i*1.6+.6)*(100+f*40),30*(1-f),f*3,'#FFF6B0');}
  buih(c,cam,t);tanya(c,cam,t);habuk(c,cam,t);
  garisFokus(c,t,sstep(T.kejut+.1,T.kejut+.25,t));}
const SCENE={dur:5.8,babak1:5.8,
  kata:[['Betul',.4,.75],['ke,',.75,1.05],['masuk',1.2,1.5],['asrama',1.5,2.0],['boleh',2.05,2.35],['ubah',2.35,2.7],['personaliti',2.75,3.5],['anak?',3.5,4.0]].map(([w,t0,t1])=>({w,t0,t1})),
  sub:{gaya:'polos',font:"800 74px 'Baloo 2'",warna:'#FFFFFF',aksen:'#FFD23F',aktif:'#FFD23F',kunci:['personaliti'],maks:3,y:.8,bayang:'0 7px 0 #2B1A3F'},
  audio:{vo:[],sfx:[],music:null},
  muat(){return Promise.all([document.fonts.load("800 40px 'Baloo 2'"),document.fonts.load("40px 'Luckiest Guy'")]);},
  build(tl){const J=$('#judul');wIn(tl,J,.12,{y:90,st:.07,b:8,ease:'back.out(2.2)'});wOut(tl,J,T.buih-.35);},
  frame(t){X.setTransform(1,0,0,1,0,0);X.clearRect(0,0,W,H);babak1(X,t);vinyet(X);}};
grainOn(.05);
