/* == 8. STESEN ====================================================================== */
// w(klip, perkataan, ke-n) = saat perkataan itu disebut (klip 0..5)
const BBK=window.BB,nmW=x=>String(x).toLowerCase().replace(/[^\p{L}\p{N}-]/gu,'');
const w=(i,q,n=1)=>{const r=BBK[i].filter(k=>nmW(k.w)===q)[n-1];if(!r)throw Error('tiada kata '+i+' '+q);return r.t0;};
const k4=(ts,a,d=.38)=>seg(ts,a,a+d);
function kalendar(c,ts){const x0=90,y0=548,W0=820,cw=W0/7,rh=88;
  ada(c,500,850,.5+.5*k4(ts,0,.45),.16,31,a=>{keping(c,kotakP(x0,y0,W0,152+rh*5+18,16),{isi:'#FFFFFF',tepi:8,angkat:a});keping(c,kotakP(x0,y0,W0,96,16),{isi:AKSEN,bayang:0});tulis(c,'JANUARI 2027',500,y0+48,62,{f:FT,w:'#FFFFFF'});
    for(let i=0;i<6;i++){P(c,kotakP(x0+100+i*122,y0-26,14,48,6),DAKWAT,{tepi:4});}
    ['I','S','R','K','J','S','A'].forEach((h,i)=>tulis(c,h,x0+cw*(i+.5),y0+126,44,{w:i>4?COP:'#7A84A8'}));
    for(let d=1;d<=31;d++){const j=d+3,u=x0+cw*(j%7+.5),v=y0+152+rh*(Math.floor(j/7)+.5);const pen=(d===19&&ts>w(0,'19'))||(d===25&&ts>w(0,'25'));
      if(pen){c.fillStyle='rgba(255,212,92,.75)';c.fillRect(u-46,v-34,92,68);}tulis(c,String(d),u,v,pen?62:52,{w:pen?COP:j%7>4?COP:DAKWAT});}
    const T19=[x0+cw*1.5,y0+152+rh*3.5],T25=[x0+cw*.5,y0+152+rh*4.5];
    bulatMerah(c,T19[0],T19[1],54,42,seg(ts,w(0,'19')-.1,w(0,'19')+.5));bulatMerah(c,T25[0],T25[1],54,42,seg(ts,w(0,'25')-.1,w(0,'25')+.5));});}
function tarikh(c,ts,t0,y,a,b,warna,n){letak(c,500,y,{k:k4(ts,t0),r:n%2?.012:-.012,r0:.1,benih:n},an=>{keping(c,koyak(kotakP(90,y-54,820,108,4),3,n,12),{isi:'#FFFFFF',angkat:an});keping(c,kotakP(90,y-54,370,108,6),{isi:warna,bayang:0});
  const p=muatPx(c,a,54,FT,330);tulis(c,a,275,y,p,{f:FT});});
  const kb=k4(ts,t0+(n%2?1.68:2.88));if(kb>0)letak(c,690,y,{k:kb,r0:-.1,benih:n+4},()=>tulis(c,b,686,y,muatPx(c,b,64,FT,410),{f:FT,w:COP}));}
const S=[];
// 1 HOOK: kalendar + tarikh
S.push((c,t,ts)=>{jalur(c,'Anak masuk',500,322,72,{k:k4(ts,-.2),r:-.02,benih:41,isi:'#FFFFFF'});jalur(c,'asrama 2027!',500,448,100,{k:k4(ts,.12),r:.012,benih:42,isi:STABILO});
  kalendar(c,ts);tarikh(c,ts,w(0,'sbp'),1238,'SBP / SMKA','19 JAN 2027',WARNA.mint,52);tarikh(c,ts,w(0,'mrsm'),1368,'MRSM','25 JAN 2027',WARNA.biru,53);});
// 2 BEG
S.push((c,t,ts)=>{const T=w(0,'sibuk'),A=w(0,'ada');
  if(ts<A+.1)jalur(c,'Sibuk beli barang?',500,360,72,{k:k4(ts,T-.5),r:-.015,benih:44,isi:'#FFFFFF'});
  else{jalur(c,'4 PERSEDIAAN',500,340,96,{k:k4(ts,A+.05),r:-.012,benih:45,isi:STABILO});jalur(c,'yang lebih penting',500,476,68,{k:k4(ts,w(0,'jauh')),r:.012,benih:46,isi:'#FFFFFF'});}
  const by=1160,s=1.18+.03*Math.sin(PI*seg(ts,A,A+.3));begBelakang(c,500,by,s);
  const B=[[(u,v,r)=>bajuT(c,u,v,1.15,WARNA.biru,r),380],[(u,v,r)=>bukuT(c,u,v,1.05,WARNA.ungu,r),610],[(u,v,r)=>botol(c,u,v,1.05,WARNA.mint,r),500],[(u,v,r)=>selipar(c,u,v,.95,AKSEN,r),330],[(u,v,r)=>berus(c,u,v,1.05,r),690],[(u,v,r)=>seluar(c,u,v,1,'#4A5688',r),560]];
  B.forEach(([f,u],i)=>{const k=E.out(seg(ts,T-.35+i*.3,T+.2+i*.3));if(k>0&&k<1||i<5&&k>=1)f(u,lerp(560,965-(i%2)*24,k),(hash(i+3)-.5)*.7*(1.4-k));});
  begDepan(c,500,by,s);
  [1,2,3,4].forEach(i=>{const kk=k4(ts,w(0,'persediaan')+(i-1)*.16,.3);if(kk>0){const x=170+(i-1)*220,y=620+(i%2)*22;ada(c,x,y,kk,.3,60+i,a=>{keping(c,bulatP(x,y,62),{isi:[COP,WARNA.hijau,'#5B8DD6','#8E74CF'][i-1],tepi:8,angkat:a});tulis(c,String(i),x,y,74,{f:FT,w:KRIM});});}});});
// 3 POINT 1: rumah vs asrama
S.push((c,t,ts)=>{judul(c,ts,w(1,'pertama'),1,'Latih kemahiran','URUS DIRI');
  const a=w(1,'rumah')-.15,b=w(1,'asrama')-.2;
  ada(c,500,775,k4(ts,a),.08,71,an=>{keping(c,koyak(kotakP(85,570,830,400,6),4,71,12),{isi:WARNA.kJambu,angkat:an});pita(c,190,572,150,44,-.08,72);
    tulis(c,'Di rumah',335,632,64,{a:'left',f:FT});rumah(c,800,720,.86);
    budak(c,240,955,.62,{baju:'#E58FA8',tudung:'#B9A5E2',mulut:'cakap',b:2,tangan:[[-40,90],[96,-18]]});});
  gelembung(c,555,820,['Jangan lupa ya!','Dah siap ke?'],52,k4(ts,w(1,'tolong')),[330,800],{b:73});
  ada(c,500,1215,k4(ts,b),-.08,74,an=>{keping(c,koyak(kotakP(85,1010,830,400,6),4,75,12),{isi:WARNA.kBiru,angkat:an});pita(c,800,1012,150,44,.08,76);
    tulis(c,'Di asrama',140,1068,64,{a:'left',f:FT});budak(c,770,1395,.68,{baju:STABILO,mata:'buka',b:5,tangan:[[-70,54],[64,-70]]});});
  ['basuh sendiri','kemas sendiri','bangun sendiri'].forEach((s,i)=>{const kk=k4(ts,w(1,'semua')+i*.35,.3);if(kk<=0)return;c.globalAlpha=kk;garis(c,kotakP(140,1164+i*80-24,48,48,6),5,DAKWAT,true);c.globalAlpha=1;betul(c,166,1162+i*80,46,seg(ts,w(1,'semua')+i*.35+.15,w(1,'semua')+i*.35+.5));c.globalAlpha=kk;tulis(c,s,216,1164+i*80,58,{a:'left'});c.globalAlpha=1;});});
// 4 POINT 1b: basuh, jemur, lipat, bangun
S.push((c,t,ts)=>{tajuk1(c,ts,w(1,'latih')-.1,1,'Latih dari rumah');
  const tb=w(1,'basuh')-.1,tj=w(1,'jemur')-.1,tl=w(1,'lipat')-.1,tg=w(1,'bangun')-.2,tr=w(1,'jam')-.1;
  // basuh (kiri atas)
  ada(c,270,680,k4(ts,tb),.1,81,a=>{keping(c,koyak(kotakP(85,470,380,410,6),3,81,12),{isi:WARNA.kBiru,angkat:a});
    bajuT(c,270,672+Math.sin(ts*7)*16,.9,AKSEN,Math.sin(ts*5)*.14);
    P(c,[[140,690],[400,690],[370,838],[170,838]],WARNA.biru);P(c,bulatP(270,690,132,20),'#D8EFFF',{tepi:0,bayang:0});
    for(let i=0;i<9;i++){const u=(ts*.55+hash(i+2))%1,x=160+hash(i*3)*220,y=690-u*170,r=(12+hash(i*5)*17)*(1-u*.4);c.fillStyle='rgba(255,255,255,.75)';c.beginPath();c.arc(x,y,r,0,TAU);c.fill();c.strokeStyle='rgba(110,170,225,.9)';c.lineWidth=3.5;c.stroke();}});
  labelTangan(c,'basuh',165,515,52,k4(ts,tb+.2),{benih:82});
  // jemur (kanan atas)
  ada(c,710,680,k4(ts,tj),-.1,83,a=>{keping(c,koyak(kotakP(515,470,395,410,6),3,83,12),{isi:'#FFF1BF',angkat:a});garis(c,[[530,588],[620,604],[710,608],[800,604],[895,588]],6);
    [[605,WARNA.mint],[725,WARNA.ungu]].forEach(([x,v],i)=>{c.save();c.translate(x,604);c.rotate(Math.sin(ts*2.6+i)*.09);bajuT(c,0,82,.62,v);P(c,kotakP(-36,-12,12,32,3),AKSEN,{tepi:3});P(c,kotakP(24,-12,12,32,3),AKSEN,{tepi:3});c.restore();});
    c.save();c.translate(834,602);c.rotate(Math.sin(ts*2.6+2)*.09);seluar(c,0,84,.62,'#4A5688');P(c,kotakP(-28,-12,12,32,3),AKSEN,{tepi:3});P(c,kotakP(18,-12,12,32,3),AKSEN,{tepi:3});c.restore();
    bintang(c,560,822,34,STABILO,ts*.4);});
  labelTangan(c,'jemur',800,820,52,k4(ts,tj+.2),{benih:84});
  // lipat (bawah kiri)
  ada(c,270,1160,k4(ts,tl),.1,85,a=>{keping(c,koyak(kotakP(85,910,380,500,6),3,85,12),{isi:WARNA.kJambu,angkat:a});});
  [WARNA.biru,WARNA.mint,STABILO,AKSEN,WARNA.ungu].forEach((v,i)=>{const kk=seg(ts,tl+.15+i*.17,tl+.45+i*.17);if(kk<=0)return;const y=1355-i*62-(1-E.out(kk))*160;P(c,kotakP(150,y-28,240,56,20),v,{angkat:1-kk});garis(c,[[176,y+4],[300,y+4]],4,'rgba(44,53,87,.3)');});
  labelTangan(c,'lipat kemas',270,965,52,k4(ts,tl+.25),{benih:86});
  // bangun sendiri (bawah kanan)
  ada(c,710,1160,k4(ts,tg),-.1,87,a=>{keping(c,koyak(kotakP(515,910,395,500,6),3,87,12),{isi:'#E6DEFA',angkat:a});});
  const gg=ts>tr&&ts<tr+1.5;ada(c,712,1165,k4(ts,tg+.1),.2,88,()=>jamLoceng(c,712,1165,1.08,gg,.02));
  labelTangan(c,'bangun sendiri',712,965,52,k4(ts,tg+.25),{benih:89});
  const kt=k4(ts,w(1,'tanpa'));if(kt>0)labelTangan(c,'tanpa dikejut!',712,1358,54,kt,{benih:90,isi:STABILO,r:.03});});
// 5 POINT 2: jadual
S.push((c,t,ts)=>{judul(c,ts,w(2,'kedua'),2,'Rutin & disiplin','MASA');const a=w(2,'kehidupan')-1.2;
  ada(c,500,1000,k4(ts,a),.06,91,an=>{keping(c,kotakP(85,570,830,850,14),{isi:'#FFFFFF',tepi:8,angkat:an});keping(c,kotakP(85,570,830,120,14),{isi:WARNA.mint,bayang:0});tulis(c,'Jadual asrama',130,632,64,{a:'left',f:FT});});
  if(ts>a+.2)ada(c,820,618,k4(ts,a+.2),.3,92,()=>jamLoceng(c,820,612,.62,false,ts*.02));
  const R=[[w(2,'solat')-.1,'Solat','berjemaah',(x,y)=>masjid(c,x,y+10,1.05),WARNA.kHijau],[w(2,'prep')-.1,'Prep','pagi & malam',(x,y)=>bukuBuka(c,x,y,1.1),WARNA.kBiru],[w(2,'riadah')-.1,'Riadah','main & bersukan',(x,y)=>bola(c,x,y-Math.abs(Math.sin(ts*4))*22,1.05,ts*1.6),'#FFF1BF']];
  R.forEach(([q,A,B,ik,v],i)=>{const y=810+i*225,kk=k4(ts,q);if(kk<=0){if(ts>a+.4)garis(c,[[140,y+95],[860,y+95]],3,'rgba(120,140,180,.4)');return;}
    letak(c,500,y,{k:kk,r0:.06,benih:93+i},an=>{keping(c,koyak(kotakP(115,y-98,770,196,10),2,93+i,12),{isi:v,angkat:an});ik(230,y);tulis(c,A,355,y-34,74,{a:'left',f:FT});tulis(c,B,355,y+44,58,{a:'left'});});
    betul(c,815,y,76,seg(ts,q+.45,q+.85));});});
// 6 POINT 2b: belajar & tidur awal
S.push((c,t,ts)=>{tajuk1(c,ts,w(2,'mula')-.1,2,'Mula dari sekarang');const a=w(2,'rutin')-.2,b=w(2,'tidur')-.2,d=w(2,'badan')-.2;
  ada(c,500,680,k4(ts,a),.07,101,an=>{keping(c,koyak(kotakP(85,465,830,420,6),4,101,12),{isi:'#FFF1BF',angkat:an});budak(c,520,905,.8,{baju:WARNA.mint,duduk:true,b:3,tangan:[[-30,96],[30,96]],mata:'buka'});
    P(c,kotakP(150,800,700,34,8),'#C08A60');P(c,kotakP(180,832,30,50),'#A8744E',{tepi:4});P(c,kotakP(790,832,30,50),'#A8744E',{tepi:4});bukuBuka(c,520,775,.9);lampu(c,255,796,1);[WARNA.ungu,AKSEN,WARNA.biru].forEach((v,i)=>P(c,kotakP(700-i*6,772-i*34,120,30,4),v,{tepi:4}));});
  labelTangan(c,'belajar',770,540,58,k4(ts,a+.3),{benih:102});
  ada(c,500,1165,k4(ts,b),-.07,103,an=>{keping(c,koyak(kotakP(85,920,830,490,6),4,103,12),{isi:'#3B4478',angkat:an});for(let i=0;i<14;i++){c.globalAlpha=.5+.5*Math.sin(ts*3+i*2);bintangKecil(c,130+hash(i)*740,950+hash(i*7)*180,7+hash(i*3)*8,'#FFE9A8');c.globalAlpha=1;}
    bulan(c,800,1045,58);katil(c,480,1300,1.28,true);
    for(let i=0;i<3;i++){const u=(ts*.4+i/3)%1;c.globalAlpha=Math.sin(PI*u);tulis(c,'z',330+u*110+i*8,1120-u*130,54+u*34,{f:FT,w:'#FFFFFF'});c.globalAlpha=1;}});
  labelTangan(c,'tidur awal',235,985,58,k4(ts,b+.3),{benih:104});
  const kd=k4(ts,d);if(kd>0)nota(c,640,1040,0,0,[],0,0);labelTangan(c,'badan tak terkejut!',600,880,60,kd,{benih:105,isi:STABILO,r:-.03});});
// 7 POINT 3: homesick
S.push((c,t,ts)=>{judul(c,ts,w(3,'ketiga'),3,'Persediaan emosi','& PERGAULAN');const a=w(3,'rindu')-.5,b=w(3,'beritahu')-.1,pl=ts>w(3,'apa');
  P(c,koyak(kotakP(85,1180,830,232,6),4,111,12),WARNA.kBiru,{tepi:0});
  budak(c,290,1392,.95,{baju:WARNA.biru,b:1,mata:pl?'gembira':'sedih',mulut:pl?'senyum':'sedih',air:!pl&&ts>a+1?((ts*.7)%1):0,tangan:pl?[[-60,80],[70,-40]]:[[-22,104],[22,104]],condong:pl?0:-.07});
  P(c,kotakP(560,1230,300,180,30),AKSEN);P(c,kotakP(590,1270,240,14,4),STABILO,{tepi:0});garis(c,[[650,1226],[660,1186],[760,1186],[770,1226]],16,DAKWAT);tulis(c,'beg saya',710,1345,54,{w:KRIM});
  const ka=k4(ts,a,.5);if(ka>0){[[400,1000,15],[440,955,24]].forEach(([x,y,r])=>P(c,bulatP(x,y,r*ka),'#FFFFFF',{tepi:4}));
    letak(c,620,760,{k:ka,r0:.06,benih:112},an=>{P(c,licin([[360,760],[380,650],[500,600],[620,575],[760,600],[880,660],[900,770],[850,890],[700,930],[540,935],[410,890]]),'#FFFFFF',{angkat:an});rumah(c,540,760,.95);
      dlm(c,725,862,.40,0,()=>{budak(c,-70,0,1,{baju:'#6C8FD0',b:7,lon:.4});budak(c,150,0,1,{baju:'#E58FA8',tudung:WARNA.ungu,b:9,lon:.4});});
      const h=1+.12*Math.sin(ts*6);hati(c,740,650,40*h,COP);});}
  if(ts<b)labelTangan(c,'homesick itu biasa',660,1065,62,k4(ts,w(3,'homesick')),{benih:113,isi:STABILO});
  else labelTangan(c,'tak apa rasa sedih',640,1065,62,k4(ts,w(3,'apa')-.2),{benih:114,isi:WARNA.kJambu});});
// 8 POINT 3b: rakan sebilik
S.push((c,t,ts)=>{tajuk1(c,ts,w(3,'ajar')-.15,3,'Rakan sebilik');const a=w(3,'ajar');
  ada(c,500,755,k4(ts,a-.1),.05,121,an=>{keping(c,koyak(kotakP(85,455,830,610,6),4,121,12),{isi:WARNA.kHijau,angkat:an});
    P(c,kotakP(110,500,22,540,6),'#A8744E',{tepi:4});P(c,kotakP(868,500,22,540,6),'#A8744E',{tepi:4});P(c,kotakP(118,690,764,26,6),'#C08A60',{tepi:4});P(c,kotakP(130,652,740,44,14),WARNA.biru,{tepi:4});P(c,kotakP(118,985,764,30,6),'#C08A60',{tepi:4});P(c,kotakP(130,940,740,50,14),WARNA.jambu,{tepi:4});P(c,licin([[150,910],[250,905],[256,950],[148,950]]),'#FFFFFF',{tepi:4});});
  const c1=ts<w(3,'bertolak');budak(c,330,1052,.72,{baju:AKSEN,b:4,mulut:c1?'cakap':'senyum',tangan:[[-40,96],[80,c1?-10:60]]});budak(c,680,1052,.72,{baju:WARNA.ungu,kulit:'#D99E6E',rambut:'#3A2A22',b:8,mulut:c1?'senyum':'besar',mata:c1?'buka':'gembira',tangan:[[-84,c1?70:-20],[44,92]]});
  if(ts>a+.4&&c1)gelembung(c,330,560,['Boleh saya','guna meja ni?'],54,k4(ts,w(3,'menghormati')),[350,700],{b:122});
  if(!c1)gelembung(c,650,560,['Boleh! Kita','kongsi, jom!'],54,k4(ts,w(3,'bertolak')),[660,700],{b:123});
  [['Hormat ruang rakan',w(3,'ruang')-.3,WARNA.kBiru],['Bertolak ansur',w(3,'ansur')-.4,'#FFF1BF'],['Minta tolong cikgu / warden',w(3,'minta')-.2,WARNA.kJambu]].forEach(([s,q,v],i)=>{const y=1140+i*112,kk=k4(ts,q);if(kk<=0)return;
    letak(c,500,y,{k:kk,r:[-.008,.008,-.006][i],r0:.07,benih:124+i},an=>{keping(c,koyak(kotakP(95,y-48,810,96,6),2.5,124+i,11),{isi:v,angkat:an});tulis(c,s,215,y,62,{a:'left'});});betul(c,155,y,54,seg(ts,q+.35,q+.7));});});
// 9 POINT 4: label barang
S.push((c,t,ts)=>{judul(c,ts,w(4,'keempat'),4,'Urus duit &','BARANG');const a=w(4,'wang')-.2,b=w(4,'barang')-.3,l=w(4,'labelkan');
  ada(c,280,755,k4(ts,a),.12,131,an=>{keping(c,koyak(kotakP(85,570,395,350,6),3,131,12),{isi:WARNA.kHijau,angkat:an});dompet(c,272,770,.86,E.out(seg(ts,a+.2,a+.8)),-.04);[0,1,2].forEach(i=>syiling(c,150+i*46,876-(i%2)*14,.9));});
  ada(c,715,755,k4(ts,a+.35),-.12,132,an=>{keping(c,koyak(kotakP(520,570,390,350,6),3,132,12),{isi:'#FFF1BF',angkat:an});dlm(c,715,765,1.45,.05,()=>{P(c,kotakP(-80,-92,160,190,8),'#FFFFFF');for(let i=0;i<7;i++)P(c,bulatP(-64+i*21,-92,6),DAKWAT,{tepi:0});tulis(c,'Catatan duit',0,-58,27);['masuk','belanja','simpan'].forEach((s,i)=>{tulis(c,s,-62,-18+i*38,26,{a:'left'});garis(c,[[12,-8+i*38],[62,-8+i*38]],3,WARNA.biru);});});});
  const B=[[200,(x,y)=>botol(c,x,y,1.3,WARNA.mint)],[405,(x,y)=>bukuT(c,x,y,1.25,WARNA.ungu)],[615,(x,y)=>bajuT(c,x,y,1.1,WARNA.biru)],[820,(x,y)=>{P(c,[[x-88,y-60],[x+88,y-60],[x+66,y+110],[x-66,y+110]],AKSEN);garis(c,[[x-84,y-60],[x-40,y-128],[x+40,y-128],[x+84,y-60]],9);}]];
  B.forEach(([x,f],i)=>{const kk=k4(ts,b+i*.17);ada(c,x,1095,kk,.2,133+i,()=>f(x,1095));const kl=k4(ts,l+.1+i*.22,.28);if(kl>0)ada(c,x,1130,kl,.4,140+i,an=>{keping(c,kotakP(x-84,1108,168,56,6),{isi:'#FFFFFF',tepi:4,angkat:an});tulis(c,'Adam Hakim',x,1136,38);});});
  const kn=k4(ts,w(4,'nama')-.1);if(kn>0)letak(c,500,1330,{k:kn,r:-.012,r0:.1,benih:145},an=>{keping(c,kotakP(110,1252,780,156,16),{isi:'#FFFFFF',tepi:9,angkat:an});keping(c,kotakP(110,1252,200,156,16),{isi:COP,bayang:0});tulis(c,'NAMA',210,1310,48,{f:FT,w:KRIM});tulis(c,'PENUH',210,1364,40,{f:FT,w:KRIM});tulis(c,'Adam Hakim bin Ali',600,1330,64);});});
// 10 POINT 4b: duit mingguan
S.push((c,t,ts)=>{tajuk1(c,ts,w(4,'ajar',2)-.15,4,'Asingkan duit');const a=w(4,'asingkan')-.35,b=w(4,'supaya')-.1;
  [[285,620],[715,620],[285,880],[715,880]].forEach(([x,y],i)=>{const kk=k4(ts,a+i*.12);ada(c,x,y,kk,.14,151+i,()=>sampul(c,x,y,350,190,'Minggu '+(i+1),seg(ts,w(4,'duit')+i*.32,w(4,'duit')+.45+i*.32),i));});
  ada(c,500,1215,k4(ts,b),.07,155,an=>{keping(c,koyak(kotakP(85,1010,830,400,6),4,155,12),{isi:WARNA.kJambu,angkat:an});
    P(c,kotakP(150,1130,330,240,6),'#FFFFFF');for(let i=0;i<6;i++)P(c,[[140+i*58.5,1076],[198.5+i*58.5,1076],[198.5+i*58.5,1150],[169+i*58.5,1166],[140+i*58.5,1150]],i%2?'#FFFFFF':AKSEN,{tepi:0,bayang:.5});P(c,kotakP(150,1290,330,80,4),'#C08A60',{tepi:0});tulis(c,'KOPERASI',315,1225,46,{f:FT});[200,260,320,380,435].forEach((x,i)=>P(c,kotakP(x-20,1262-(i%2)*8,40,34+(i%2)*8,6),[WARNA.mint,STABILO,WARNA.ungu,WARNA.biru,AKSEN][i],{tepi:3}));
    dompet(c,710,1215,.78,1-seg(ts,w(4,'habis')-.1,w(4,'habis')+.6),.03);
    for(let i=0;i<4;i++){const u=seg(ts,w(4,'habis')-.1+i*.14,w(4,'habis')+.6+i*.14);if(u>0&&u<1)syiling(c,lerp(690,400,u),1180-Math.sin(PI*u)*120,.9);}});
  labelTangan(c,'jangan habis sehari!',685,1362,56,k4(ts,w(4,'sehari')-.2),{benih:157,isi:STABILO,r:-.02});});
// 11 PENUTUP a: ketahanan diri
S.push((c,t,ts)=>{const a=w(5,'barang')-.2,b=w(5,'ketahanan')-.15,g=w(5,'gembira');jalur(c,'Barang penting,',500,335,66,{k:k4(ts,a),r:-.012,benih:161,isi:'#FFFFFF'});jalur(c,'tapi ini kuncinya:',500,456,66,{k:k4(ts,w(5,'tapi')),r:.01,benih:162,isi:'#FFFFFF'});
  const kb=E.io(seg(ts,b-.1,b+.4));dlm(c,lerp(500,190,kb),lerp(960,1330,kb),lerp(1,.36,kb),0,()=>{begBelakang(c,0,0,1);bajuT(c,-90,-190,1,WARNA.biru,-.2);bukuT(c,80,-190,1,WARNA.ungu,.15);begDepan(c,0,0,1);});
  const kk=k4(ts,b,.5);if(kk>0){letak(c,500,790,{k:kk,r0:.08,benih:163},an=>{for(let i=0;i<14;i++){const q=i/14*TAU+ts*.12;garis(c,[[500+Math.cos(q)*268,780+Math.sin(q)*245],[500+Math.cos(q)*(304+(NLANGKAH+i)%2*12),780+Math.sin(q)*(280+(NLANGKAH+i)%2*12)]],12,STABILO);}
      P(c,licin([[280,610],[390,600],[500,555],[610,600],[720,610],[722,770],[660,920],[500,1020],[340,920],[278,770]]),WARNA.hijau,{angkat:an,tepi:12});hati(c,500,700,64*(1+.06*Math.sin(ts*6)),'#FFFFFF');tulis(c,'KETAHANAN',500,812,47,{f:FT,w:KRIM});tulis(c,'DIRI',500,886,66,{f:FT,w:STABILO});});
    const hop=ts>g?Math.abs(Math.sin((ts-g)*6))*26:0;ada(c,430,1300,k4(ts,b+.5),.1,164,()=>budak(c,430,1410-hop,.76,{baju:STABILO,b:2,mata:ts>g?'gembira':'buka',mulut:'besar',tangan:[[-70,-70],[40,90]]}));ada(c,700,1300,k4(ts,b+.7),.1,165,()=>budak(c,700,1410-hop*.7,.76,{baju:'#E58FA8',tudung:WARNA.biru,b:6,mata:ts>g?'gembira':'buka',mulut:'besar',tangan:[[-40,90],[70,-70]]}));}});
// 12 PENUTUP b: CTA
S.push((c,t,ts)=>{const a=w(5,'semoga')-.2,s=w(5,'simpan'),q=w(5,'kongsikan');
  const R=rng(8);for(let i=0;i<46;i++){const x0=R()*1080,v=130+R()*170,f=R()*1700,z=9+R()*11,y=(f+(ts-a)*v)%1500+240,x=x0+Math.sin(ts*2+i)*26;c.globalAlpha=seg(ts,a,a+.6)*(y>1360?.0+clamp((1440-y)/80):1);c.save();c.translate(x,y);c.rotate(ts*2+i);c.scale(1,Math.cos(ts*4+i));c.fillStyle=[AKSEN,STABILO,WARNA.mint,WARNA.biru,WARNA.ungu][i%5];c.fillRect(-z,-z*.6,z*2,z*1.2);c.restore();}c.globalAlpha=1;
  c.save();for(let i=0;i<11;i++){const x=70+i*94,y=292+Math.sin(i/10*PI)*34;P(c,[[x-34,y],[x+34,y],[x,y+58]],[AKSEN,STABILO,WARNA.mint,WARNA.biru,WARNA.ungu][i%5],{tepi:4});}c.restore();
  jalur(c,'Tahniah',500,430,92,{k:k4(ts,a+.1),r:-.015,benih:171,isi:'#FFFFFF'});jalur(c,'Anak-Anak 2027!',500,568,92,{k:k4(ts,a+.4),r:.012,benih:172,isi:STABILO,maks:760});
  ada(c,500,1150,k4(ts,a+.1),.04,173,()=>{P(c,licin([[84,1340],[300,1290],[700,1290],[916,1340],[910,1424],[90,1424]]),WARNA.mint);bangunan(c,500,1330,700,430);});
  const hop=i=>Math.abs(Math.sin(ts*4.6+i))*34,kk=k4(ts,a+.5);ada(c,250,1250,kk,.1,174,()=>budak(c,225,1420-hop(0),.95,{baju:'#FFFFFF',beg:AKSEN,b:2,mata:'gembira',mulut:'besar',tangan:[[-70,-80],[66,-84]]}));ada(c,500,1250,kk,.1,175,()=>budak(c,500,1426-hop(1),.95,{baju:'#FFFFFF',tudung:WARNA.ungu,beg:WARNA.biru,b:6,mata:'gembira',mulut:'besar',tangan:[[-66,-80],[66,-84]]}));ada(c,750,1250,kk,.1,176,()=>budak(c,775,1420-hop(2),.95,{baju:'#FFFFFF',beg:WARNA.hijau,kulit:'#D99E6E',b:9,mata:'gembira',mulut:'besar',tangan:[[-66,-84],[70,-80]]}));
  const btn=(x,k,teks,v,ik,t0)=>{if(k<=0)return;const z=1+.06*Math.max(0,Math.sin((ts-t0)*5));letak(c,x,740,{k,r0:.1,benih:x},an=>dlm(c,x,740,z,0,()=>{keping(c,kotakP(-196,-64,392,128,40),{isi:v,tepi:9,angkat:an});ik();tulis(c,teks,44,0,64,{f:FT,w:KRIM});}));};
  btn(290,k4(ts,s-.1),'Simpan',COP,()=>P(c,[[-160,-38],[-104,-38],[-104,40],[-132,14],[-160,40]],STABILO,{tepi:0}),s);
  btn(710,k4(ts,q-.1),'Kongsi','#4A7FD0',()=>P(c,[[-168,-10],[-132,-10],[-132,-36],[-88,4],[-132,44],[-132,18],[-168,18]],STABILO,{tepi:0}),q);
});

/* == 9. SCENE ======================================================================= */
// saat kamera tiba di setiap halaman; kedudukan halaman di meja (ular)
const TIBA=[0,w(0,'tapi')+.05,w(1,'pertama')-.35,w(1,'latih')-.1,w(2,'kedua')-.35,w(2,'mula')-.05,w(3,'ketiga')-.35,w(3,'ajar')-.1,w(4,'keempat')-.35,w(4,'ajar',2)-.1,w(5,'barang')-.35,w(5,'semoga')-.1];
const DX=1230,DY=2050,TEMPAT=TIBA.map((_,i)=>{const b=Math.floor(i/3),k=i%3;return[(b%2?2-k:k)*DX,b*DY];});
const DUR=117;
KAM=[];TIBA.forEach((q,i)=>{const[x,y]=TEMPAT[i],X0=x+540,Y0=y+960,ak=TIBA[i+1]??DUR+.4;KAM.push([i?q+.3:0,X0,Y0+(i?0:0),1.0],[ak-.4,X0-10,Y0-8,1.032]);});
const WHAL=['#FFFBF0','#F3F8FF','#FFF4F4','#F2FBF4'];
const HAL=WHAL.map((v,n)=>{const k=kanvas(1120,1930),c=k.getContext('2d');c.translate(20,20);keping(c,kotakP(20,20,1040,1860,26),{isi:v,serat:.5});c.save();jalan(c,kotakP(20,20,1040,1860,26));c.clip();c.strokeStyle='rgba(120,160,205,.26)';c.lineWidth=2;for(let x=20;x<1080;x+=52){c.beginPath();c.moveTo(x,0);c.lineTo(x,1900);c.stroke();}for(let y=20;y<1900;y+=52){c.beginPath();c.moveTo(0,y);c.lineTo(1080,y);c.stroke();}c.restore();
  for(let y=90;y<1860;y+=104){c.fillStyle='#5F9489';c.beginPath();c.arc(50,y,13,0,TAU);c.fill();}
  const R=rng(20+n);pita(c,930,34,240,56,.5+R()*.1,n+3);return k;});
const WPITA=['rgba(242,112,94,.75)','rgba(143,188,230,.8)','rgba(255,212,92,.8)','rgba(185,165,226,.8)'];
function hiasan(c,i,ts){ // coretan kecil di tepi halaman
  c.save();c.translate(150,60);c.rotate(-.09);keping(c,koyak(kotakP(-150,-30,300,60),2.5,i+5,8),{isi:WPITA[i%4].replace(/rgba\((\d+),(\d+),(\d+).*/,(m,a,b,d)=>'#'+[a,b,d].map(z=>(+z).toString(16).padStart(2,'0')).join('')),bayang:.4});c.restore();
  const g=Math.sin(ts*3+i);bintang(c,900,110,30,STABILO,g*.2);hati(c,985,1560+g*5,30,COP);bintang(c,985,1300,24,WARNA.biru,-g*.3);
  garis(c,[[90,1700],[130,1680],[170,1705],[210,1682],[250,1704],[290,1684]],7,WARNA.mint);bintang(c,820,1730,38,WARNA.ungu,g*.2);bintang(c,540,1760,26,AKSEN,-g*.3);}
const MULA=TIBA.map((q,i)=>i?q-.35:-1);
const F=(n,at,vol)=>({src:`assets/audio/sfx-${n}.mp3`,at:Math.max(0,at),vol});
const SFX=[...TIBA.slice(1).map(q=>F('selak',q-.38,.42)),F('tampal',.12,.4),F('marker',w(0,'19')-.1,.4),F('marker',w(0,'25')-.1,.4),
  F('pop',w(0,'beli'),.3),F('pop',w(0,'kelengkapan'),.3),F('cop',w(0,'persediaan'),.4),F('cop',w(1,'pertama')+.4,.35),F('pop',w(1,'semua'),.3),F('pop',w(1,'semua')+.7,.3),
  F('buih',w(1,'basuh'),.4),F('selak',w(1,'jemur'),.25),F('tampal',w(1,'lipat')+.1,.35),F('jam',w(1,'jam')-.05,.26),F('jam',w(1,'loceng')+.35,.2),
  F('cop',w(2,'kedua')+.4,.35),F('ting',w(2,'solat')+.45,.28),F('ting',w(2,'prep')+.45,.28),F('ting',w(2,'riadah')+.45,.28),F('tampal',w(2,'belajar'),.3),F('ting',w(2,'tidur')+.1,.22),
  F('cop',w(3,'ketiga')+.4,.35),F('pop',w(3,'rindu')-.4,.35),F('pop',w(3,'menghormati'),.3),F('ting',w(3,'ruang')+.2,.22),F('ting',w(3,'ansur'),.22),F('ting',w(3,'minta')+.2,.22),
  F('cop',w(4,'keempat')+.4,.35),F('tampal',w(4,'labelkan')+.1,.35),F('tampal',w(4,'labelkan')+.55,.35),F('duit',w(4,'duit')+.2,.32),F('duit',w(4,'duit')+.9,.3),F('duit',w(4,'habis'),.28),
  F('cop',w(5,'ketahanan')+.1,.4),F('ceria',w(5,'semoga')-.1,.34),F('pop',w(5,'simpan'),.4),F('pop',w(5,'kongsikan'),.4),F('ceria',113.7,.34)];
const AT=[.25,23.42,42.07,60.51,81.49,96.63];
const SCENE={
  dur:DUR,kulit:14.6,babak1:9,kata:[],
  sub:{gaya:'pil',font:`400 54px ${FT}`,warna:'#FFFFFF',aksen:STABILO,y:.80,maks:3,
    kunci:['sbp','smka','mrsm','19','25','januari','2027','4','persediaan','pertama','kedua','ketiga','keempat','sendiri','basuh','jemur','lipat','jam','loceng','disiplin','jadual','solat','prep','riadah','tidur','awal','emosi','homesick','biasa','warden','cikgu','labelkan','nama','penuh','mingguan','ketahanan','simpan','kongsikan']},
  audio:{vo:AT.map((at,i)=>({src:`assets/audio/vo${i+1}.mp3`,at,teks:BBK[i].map(k=>k.w).join(' ')})),sfx:SFX,music:null},
  muat(){return Promise.all([document.fonts.load(`80px ${FT}`),document.fonts.load(`40px ${FL}`)]);},
  frame(t){const ts=Math.floor(t*LANGKAH+1e-6)/LANGKAH;NLANGKAH=Math.floor(t*12+1e-6);
    const c=X,cam=kamera(t);c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;c.filter='none';
    pasang(c,cam,1);const v=1/cam.z;c.fillStyle=PAT_PAPAN;c.fillRect(cam.x-W/2*v-20,cam.y-H/2*v-20,W*v+40,H*v+40);
    S.forEach((fn,i)=>{if(t<MULA[i]||t>(TIBA[i+1]??1e9)+.35)return;c.save();c.translate(...TEMPAT[i]);c.drawImage(HAL[i%4],-20,-20);hiasan(c,i,ts);fn(c,t,ts);c.restore();});
    c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;
    const b=clamp((lajuKam(t)-500)/3200,0,1)*9;
    if(b>.4){X2.setTransform(1,0,0,1,0,0);X2.clearRect(0,0,W,H);X2.filter=`blur(${b.toFixed(1)}px)`;X2.drawImage(cv,0,0);X2.filter='none';c.drawImage(CV2,0,0);}
  }
};
grainOn(.03);
