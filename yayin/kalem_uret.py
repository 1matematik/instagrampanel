#!/usr/bin/env python3
"""KALEMLİ ÇÖZÜM tarzı (kullanıcı kararı 19 Ara 2026): tek soru, ~55 sn, koyu zemin, dijital kalemle yazılan işlemler,
fosforlu kalem vurguları, canlı güncellenen grafikler, adım rozetleri, sonda tikli özet.
Kullanım: python3 yayin/kalem_uret.py   → icerik/kalem-01/ (durum taslak)"""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import mufredat_uret as MU
import kok_uret as K
R = K.R

# ---------------------------------------------------------------- Soru 1: yumurta kolileri (veri analizi)
S1 = dict(
    slug='kalem-01', baslik='Kalemli Çözüm 1: Yumurta kolileri (daire + sütun grafiği)', tema='#22d3ee', etiket='VERİ ANALİZİ • LGS',
    L=["Merhaba, ben Matlemur! İşte MEB tarzı bir grafik sorusu.",
       "Küçükler otuzlu, ortalar yirmi beşli, büyükler yirmilik kolilere eksiksiz konmuş.",
       "Sağlam koliler sütun grafiğinde. İmha edilen koli en az kaçtır?",
       "Birinci adım: açıları sadeleştir. Yetmiş iki, yüz seksen, yüz sekiz.",
       "Hepsi otuz altıya bölünür: iki, beş, üç.",
       "Yani küçük iki k, orta beş k, büyük üç k yumurta.",
       "İkinci adım: k'yı bul! İki k otuzun katıysa, k on beşin katı.",
       "Beş k yirmi beşin katıysa, k beşin katı.",
       "Üç k yirminin katıysa, k yirminin katı.",
       "En azı sorduğu için EKOK'u al: k eşittir altmış!",
       "Üçüncü adım: kolile! İki çarpı altmış, yüz yirmi küçük yumurta: dört koli.",
       "Beş çarpı altmış, üç yüz orta yumurta: on iki koli.",
       "Üç çarpı altmış, yüz seksen büyük yumurta: dokuz koli.",
       "Sağlam kalanlar üç, on ve sekiz. Farkları al: bir, iki ve bir.",
       "Toplam dört koli. Cevap B, dört!",
       "Unutma: sadeleştir, en küçük k'yı bul, kolile!"],
    Q=["¶Bir çiftlikte 1 günde üretilen yumurtalar küçük, orta",
       "ve büyük boy olarak ayrılıyor; dağılım daire grafiğinde.",
       "Küçükler {1|30'lu (S)}, ortalar {1|25'li (M)}, büyükler {1|20'li (L)}",
       "kolilere {1|eksiksiz} konuyor. Bazı koliler zarar görüp imha",
       "ediliyor; {2|kalan sağlam koliler} sütun grafiğinde.",
       "¶İmha edilen koli sayısı {2|en az} kaçtır?"],
    serit="S: 30'lu · M: 25'li · L: 20'li · imha EN AZ?",
    adimlar={3: '1. Adım • SADELEŞTİR', 6: '2. Adım • k\'yı BUL', 10: '3. Adım • KOLİLE', 13: '4. Adım • FARKI AL'},
    pasta=[('Orta', 180, '#38bdf8'), ('Büyük', 108, '#facc15'), ('Küçük', 72, '#f1f5f9')],
    etiketler=[(0, ['180°', '108°', '72°']), (5, ['5k', '3k', '2k']), (10, ['300', '180', '120'])],
    sutun=dict(adlar=['S', 'M', 'L'], renk=['#f1f5f9', '#38bdf8', '#facc15'], saglam=[3, 10, 8], toplam=[4, 12, 9], b_toplam=13),
    yaz=[  # (beat, gecikme, metin, satır, renk) — kalemle yazılan satırlar; satır 0..5 çalışma alanı
        (3, 1.6, '72° : 180° : 108°', 0, '#ffffff'),
        (4, .2, '÷ 36   →   2 : 5 : 3', 1, '#7dd3fc'),
        (5, .3, 'Küçük 2k · Orta 5k · Büyük 3k', 2, '#fde68a'),
        (6, 1.2, "2k = 30'un katı  →  k: 15'in katı", 0, '#ffffff'),
        (7, .1, "5k = 25'in katı  →  k: 5'in katı", 1, '#ffffff'),
        (8, .1, "3k = 20'nin katı  →  k: 20'nin katı", 2, '#ffffff'),
        (10, 1.3, 'Küçük: 2·60 = 120 → 120 ÷ 30 = 4 koli', 0, '#ffffff'),
        (11, .1, 'Orta: 5·60 = 300 → 300 ÷ 25 = 12 koli', 1, '#7dd3fc'),
        (12, .1, 'Büyük: 3·60 = 180 → 180 ÷ 20 = 9 koli', 2, '#fde68a'),
        (13, .6, 'S:  4 − 3 = 1', 0, '#ffffff'),
        (13, 1.6, 'M:  12 − 10 = 2', 1, '#7dd3fc'),
        (13, 2.6, 'L:  9 − 8 = 1', 2, '#fde68a'),
        (14, .1, '1 + 2 + 1 = 4 koli imha', 3, '#86efac'),
    ],
    temizle=[6, 10, 13],   # bu beat'lerde çalışma alanı silinir
    kutu=dict(b=9, metin='EKOK(15, 5, 20) = 60', sonuc='k = 60'),
    fark=dict(b=13, metinler=['−1', '−2', '−1']),
    opts=['3', '4', '5', '6'], dogru=1, cevap_b=14,
    ozet=dict(b=15, satirlar=['Açıları sadeleştir', "En küçük k'yı bul (EKOK)", 'Kolile ve farkı al']),
    slogan='Sadeleştir · k\'yı bul · kolile!',
)

# Renk teması paketi (kullanıcı seçimi 19 Ara: "Krem Defter" + "Altın Uç" kalem). Kaynak renk → tema rengi (tek geçiş).
TEMALAR = {
    'gece': {},
    'krem': {'#06162e': '#fbf6ea', '#10386c': '#f1e6cf', '#2a5a9a': '#c9b88f', '#0b2a4a': '#ffffff', '#1e4a7a': '#d6c7a1', '#2c5282': '#d6c7a1',
             '#102a4c': '#fff7e0', '#22d3ee': '#ea580c', '#7dd3fc': '#1d4ed8', '#fde68a': '#b45309', '#ffffff': '#1f2937', '#e2e8f0': '#374151',
             '#cbd5e1': '#6b7280', '#86efac': '#15803d', '#0f2f22': '#eaf7ee', '#f6c945': '#b45309', '#38bdf8': '#60a5fa', '#f1f5f9': '#fde68a',
             '#f6c946': '#1e63d6'},
}
JS = r"""
const C=/*CFG*/; const B=C.beats, N=B.length, TH=C.tema;
const HAND='Caveat', UI='Nunito';
const beatAt=t=>{let k=0;for(let i=0;i<N;i++)if(t>=B[i])k=i;return k};
const bt=(b,d)=>B[Math.min(b,N-1)]+(d||0);
function TX(txt,x,y,size,fill,fam,weight,parent,anchor='middle'){const t=el('text',{x,y,'font-size':size,fill,'text-anchor':anchor},parent);t.style.fontFamily=fam;t.style.fontWeight=weight;t.style.whiteSpace='pre';t.textContent=txt;return t}
const BG=el('g',{}), HEAD=el('g',{}), QG=el('g',{}), STRIP=el('g',{}), CH=el('g',{}), WORK=el('g',{}), BOXG=el('g',{}), OPT=el('g',{}), SUB=el('g',{}), SUM=el('g',{}), PEN=el('g',{}), MG=el('g',{}), BR=el('g',{});
/*MASCOT*/
MG.appendChild(M);
let WAVE=[]; let built=null, Q=[], PL=[], LINES=[], BADGE=null, OPS=[], bars=[], tots=[], difs=[], kbox=null, ksonuc=null, bcircle=null, sumRows=[], subT=null, labs=[];
const PCX=290, PCY=585, PR=225, BX=[665,810,955], BW=104, BASE=805, UNIT=34;
function build(){
  [HEAD,QG,STRIP,CH,WORK,BOXG,OPT,SUB,SUM,BR].forEach(g=>{while(g.firstChild)g.removeChild(g.firstChild)});
  // başlık
  const mt=TX('MATHLEMUR',60,92,50,'#f6c946',UI,900,HEAD,'start'); if(C.tema_ad!=='krem')mt.setAttribute('filter','url(#glow)'); {const w=mt.getComputedTextLength(); el('path',{d:`M60,108 Q${60+w/2},118 ${60+w},104`,fill:'none',stroke:'#f6c946','stroke-width':6,'stroke-linecap':'round'},HEAD)}
  el('rect',{x:640,y:52,width:390,height:58,rx:29,fill:'none',stroke:TH,'stroke-width':3},HEAD);
  TX(C.etiket,835,92,30,TH,UI,900,HEAD);
  WAVE=[]; {const x0=60+mt.getComputedTextLength()+28; const n=13; for(let i=0;i<n;i++){const r=el('rect',{x:x0+i*16,y:80,width:10,height:8,rx:5,fill:`url(#dalgaG)`,filter:'url(#neon)'},HEAD); WAVE.push(r)}}
  BADGE=el('g',{opacity:0},HEAD); el('rect',{x:240,y:138,width:600,height:64,rx:32,fill:'#0b2a4a',stroke:TH,'stroke-width':3},BADGE);
  BADGE.t=TX('',540,182,34,'#ffffff',UI,900,BADGE);
  // soru kartı (aşama A)
  el('rect',{x:36,y:140,width:1008,height:460,rx:26,fill:'#fdfdf8'},QG);
  Q=[]; let gap=0; C.Q.forEach((ln,i)=>{const par=ln.startsWith('¶'); if(par){ln=ln.slice(1); if(i>0)gap+=22} const son=par&&i>0;
    const y=200+i*66+gap; let x=par?118:70; const g=el('g',{},QG); const hg=el('g',{},g);
    ln.split(/(\{\d+\|[^}]*\})/).filter(s=>s).forEach(p=>{const m=p.match(/^\{(\d+)\|(.*)\}$/); const s=m?m[2]:p;
      const t=TX(s,x,y,38,'#14213d',UI,son?900:800,g,'start'); const w=t.getComputedTextLength();
      if(m) Q.push({b:+m[1],r:el('rect',{x:x-4,y:y-34,width:0,height:46,rx:8,fill:'#ffd23f',opacity:.85},hg),w:w+8,i:Q.length});
      x+=w+ (p.endsWith(' ')?0:0)});
    const w=g.getBBox().width; if(w>950) g.setAttribute('transform',`translate(${70*(1-950/w)},0) scale(${950/w},1)`)});
  // şerit (aşama B)
  el('rect',{x:60,y:222,width:960,height:56,rx:28,fill:'#0b2a4a',stroke:'#1e4a7a','stroke-width':2},STRIP);
  TX(C.serit,540,260,30,'#e2e8f0',UI,800,STRIP);
  // pasta
  let a=0; const P=(r,th)=>[PCX+r*Math.sin(th),PCY-r*Math.cos(th)];
  labs=[]; C.pasta.forEach(([ad,aci,renk],i)=>{const a0=a*Math.PI/180,a1=(a+aci)*Math.PI/180; const [x0,y0]=P(PR,a0),[x1,y1]=P(PR,a1);
    el('path',{d:`M${PCX},${PCY} L${x0},${y0} A${PR},${PR} 0 ${aci>180?1:0} 1 ${x1},${y1} Z`,fill:renk,stroke:'#071a33','stroke-width':4},CH);
    const m=(a+aci/2)*Math.PI/180; const [lx,ly]=P(PR*.58,m);
    TX(ad,lx,ly-28,26,'#071a33',UI,800,CH); labs.push(C.etiketler.map(([b,arr])=>{const t=TX(arr[i],lx,ly+20,44,'#071a33',UI,900,CH);t.setAttribute('opacity',0);return t})); a+=aci});
  // sütunlar
  el('line',{x1:600,y1:BASE,x2:1010,y2:BASE,stroke:'#cbd5e1','stroke-width':4},CH); el('line',{x1:600,y1:BASE,x2:600,y2:BASE-12*UNIT-30,stroke:'#cbd5e1','stroke-width':4},CH);
  const S=C.sutun; bars=[];tots=[];difs=[];
  S.adlar.forEach((ad,i)=>{const x=BX[i]-BW/2;
    tots.push(el('rect',{x,y:BASE-S.toplam[i]*UNIT,width:BW,height:S.toplam[i]*UNIT,fill:'none',stroke:'#86efac','stroke-width':4,'stroke-dasharray':'10 8',opacity:0},CH));
    el('rect',{x,y:BASE-S.saglam[i]*UNIT,width:BW,height:S.saglam[i]*UNIT,fill:S.renk[i],stroke:'#071a33','stroke-width':3},CH);
    TX(String(S.saglam[i]),BX[i],BASE-S.saglam[i]*UNIT-12,32,'#ffffff',UI,900,CH);
    tots[i].lab=TX(String(S.toplam[i]),BX[i],BASE-S.toplam[i]*UNIT-12,32,'#86efac',UI,900,CH); tots[i].lab.setAttribute('opacity',0);
    TX(ad,BX[i],BASE+40,32,'#e2e8f0',UI,900,CH)});
  // kalem satırları
  LINES=C.yaz.map(([b,d,txt,row,renk])=>{const g=el('g',{},WORK); const y=990+row*104;
    const t=TX(txt,540,y,70,renk,HAND,700,g); const w0=t.getComputedTextLength(); if(w0>980)t.setAttribute('font-size',70*980/w0);
    const w=t.getComputedTextLength(); const id='c'+Math.random().toString(36).slice(2);
    const cp=el('clipPath',{id},g); const cr=el('rect',{x:540-w/2-10,y:y-70,width:0,height:100},cp); t.setAttribute('clip-path',`url(#${id})`);
    const a=bt(b,d), dur=Math.min(1.8,.35+txt.length*.035); return {g,cr,x0:540-w/2-10,w:w+20,y,a,dur,b}});
  // fark yazıları (sütunların üstüne)
  difs=C.fark.metinler.map((txt,i)=>{const y=BASE-C.sutun.toplam[i]*UNIT-52; const t=TX(txt,BX[i],y,44,'#86efac',HAND,700,CH);
    const w=t.getComputedTextLength(), id='d'+i; const cp=el('clipPath',{id},CH); const cr=el('rect',{x:BX[i]-w/2-6,y:y-46,width:0,height:60},cp); t.setAttribute('clip-path',`url(#${id})`);
    return {cr,x0:BX[i]-w/2-6,w:w+12,y,a:bt(C.fark.b,.8+i*.5),dur:.6}});
  // EKOK kutusu
  const K=C.kutu; kbox=el('g',{},BOXG); const ky=1330;
  kbox.r=el('rect',{x:150,y:ky-62,width:780,height:96,rx:22,fill:'#102a4c',stroke:'#f6c945','stroke-width':5},kbox);
  const kp=2*(780+96); kbox.r.setAttribute('stroke-dasharray',kp+' '+kp); kbox.L=kp;
  const kt=TX(K.metin,540,ky+6,58,'#f6c945',HAND,700,kbox); const kw=kt.getComputedTextLength();
  const kcp=el('clipPath',{id:'kc'},kbox); kbox.cr=el('rect',{x:540-kw/2-10,y:ky-60,width:0,height:90},kcp); kt.setAttribute('clip-path','url(#kc)'); kbox.w=kw+20; kbox.x0=540-kw/2-10;
  ksonuc=el('g',{},BOXG); TX(K.sonuc,540,ky+120,64,'#ffffff',HAND,700,ksonuc);
  ksonuc.e=el('ellipse',{cx:540,cy:ky+100,rx:150,ry:58,fill:'none',stroke:'#f6c945','stroke-width':6},ksonuc); const el0=2*Math.PI*Math.sqrt((150*150+58*58)/2); ksonuc.e.setAttribute('stroke-dasharray',el0+' '+el0); ksonuc.L=el0;
  // şıklar
  OPS=C.opts.map((o,i)=>{const x=60+i*250, g=el('g',{},OPT); el('rect',{x,y:1690,width:220,height:96,rx:26,fill:'#0b2a4a',stroke:'#2c5282','stroke-width':3},g);
    TX('ABCD'[i]+') '+o,x+110,1752,44,'#ffffff',UI,900,g); return {g,cx:x+110}});
  bcircle=el('ellipse',{cx:OPS[C.dogru].cx,cy:1738,rx:142,ry:72,fill:'none',stroke:'#86efac','stroke-width':8},OPT); const bl=2*Math.PI*Math.sqrt((142*142+72*72)/2); bcircle.setAttribute('stroke-dasharray',bl+' '+bl); bcircle.L=bl;
  // altyazı
  el('rect',{x:40,y:1560,width:1000,height:100,rx:30,fill:'#0b2140',opacity:.92},SUB); subT=[TX('',540,1600,38,'#fffffe',UI,800,SUB),TX('',540,1645,38,'#fffffe',UI,800,SUB)];
  // özet kartı
  el('rect',{x:70,y:900,width:940,height:600,rx:34,fill:'#0f2f22',stroke:'#86efac','stroke-width':5},SUM);
  TX('ÖZET',540,975,40,'#86efac',UI,900,SUM);
  sumRows=C.ozet.satirlar.map((s,i)=>{const g=el('g',{opacity:0},SUM); const y=1090+i*120;
    el('path',{d:`M150,${y-14} l20,22 l38,-46`,fill:'none',stroke:'#86efac','stroke-width':10,'stroke-linecap':'round','stroke-linejoin':'round'},g);
    TX(s,240,y,54,'#ffffff',HAND,700,g,'start'); return g});
  TX(C.slogan,540,1450,40,'#f6c945',UI,900,SUM);
  // marka rozeti
  const bw=560,bx=540-bw/2; el('rect',{x:bx,y:1830,width:bw,height:68,rx:34,fill:'#0b2140'},BR); el('rect',{x:bx+6,y:1834,width:bw-12,height:28,rx:14,fill:'#fffffd',opacity:.10},BR);
  [[bx+30,1848],[bx+bw-30,1882]].forEach(([x,y])=>el('path',{d:`M${x},${y-9} L${x+3},${y-3} L${x+9},${y} L${x+3},${y+3} L${x},${y+9} L${x-3},${y+3} L${x-9},${y} L${x-3},${y-3}Z`,fill:'#f6c944'},BR));
  const t=TX('',540,1877,36,'#fffffd',UI,900,BR); [['www.','#fffffd'],['sariakademi','#f6c944'],['.com','#fffffd']].forEach(([s,c])=>{const sp=el('tspan',{fill:c},t);sp.textContent=s});
  // kalem ucu
  while(PEN.firstChild)PEN.removeChild(PEN.firstChild);
  {const d=el('defs',{},PEN); const lg=el('linearGradient',{id:'penGold',x1:0,y1:0,x2:1,y2:1},d); [['0','#fde58a'],['.5','#f6c845'],['1','#b7791f']].forEach(([o,c])=>el('stop',{offset:o,'stop-color':c},lg));
   const g=el('g',{transform:'rotate(-58)'},PEN);
   el('rect',{x:46,y:-14,width:200,height:28,rx:14,fill:'#0b1f3a',stroke:'url(#penGold)','stroke-width':3},g); el('rect',{x:170,y:-18,width:8,height:36,rx:3,fill:'url(#penGold)'},g);
   el('path',{d:'M0,0 L48,-14 L48,14 Z',fill:'url(#penGold)'},g); el('line',{x1:6,y1:0,x2:38,y2:0,stroke:'#7c5a10','stroke-width':2},g); el('circle',{cx:30,cy:0,r:3,fill:'#7c5a10'},g)}
  built=document.fonts.check('60px Caveat')&&document.fonts.check('40px Nunito')?'ok':'fb';
}
document.fonts.load('700 60px Caveat'); document.fonts.load('900 40px Nunito');
window.seek=function(t){
  if(built!=='ok') build();
  const k=beatAt(t); let pen=null;
  // aşama A → B
  const ab=eio(ramp(t,bt(3),bt(3)+.7));
  QG.setAttribute('opacity',1-ab); QG.setAttribute('transform',`translate(0,${-40*ab})`);
  STRIP.setAttribute('opacity',ab);
  const intro=eo(ramp(t,.1,.7));
  CH.setAttribute('transform',`translate(0,${(1-ab)*620+(1-intro)*80}) scale(${1})`); CH.setAttribute('opacity',intro);
  // fosforlu kalem (soru)
  Q.forEach(h=>{const same=Q.filter(q=>q.b===h.b); const j=same.indexOf(h); const a=bt(h.b,.3+j*.7), p=eo(ramp(t,a,a+.55)); h.r.setAttribute('width',h.w*p); if(p>0&&p<1)pen={x:+h.r.getAttribute('x')+h.w*p,y:+h.r.getAttribute('y')+40,s:.8}});
  // adım rozeti
  const ks=Object.keys(C.adimlar).map(Number).filter(b=>t>=bt(b)); if(ks.length){const b=Math.max(...ks); BADGE.t.textContent=C.adimlar[b]; const p=ramp(t,bt(b),bt(b)+.35); BADGE.setAttribute('opacity',p); BADGE.setAttribute('transform',`translate(${540*(1-(.85+.15*back(p)))},${170*(1-(.85+.15*back(p)))}) scale(${.85+.15*back(p)})`)} else BADGE.setAttribute('opacity',0);
  // pasta etiketleri (canlı güncelleme)
  labs.forEach(arr=>arr.forEach((tx,j)=>{const a=bt(C.etiketler[j][0],j?0.6:.4), e=j+1<C.etiketler.length?bt(C.etiketler[j+1][0],.6):1e9;
    const v=ramp(t,a,a+.3)*(1-ramp(t,e-.15,e+.15)); tx.setAttribute('opacity',v); const s=1+.25*Math.sin(Math.PI*ramp(t,a,a+.4)); tx.setAttribute('transform',`translate(${+tx.getAttribute('x')*(1-s)},${+tx.getAttribute('y')*(1-s)}) scale(${s})`)}));
  // sütun toplamları + farklar
  const ta=bt(C.sutun.b_toplam,.2); tots.forEach((r,i)=>{const v=ramp(t,ta+i*.2,ta+i*.2+.4); r.setAttribute('opacity',v); r.lab.setAttribute('opacity',v)});
  difs.forEach(d=>{const p=eo(ramp(t,d.a,d.a+d.dur)); d.cr.setAttribute('width',d.w*p); if(p>0&&p<1)pen={x:d.x0+d.w*p,y:d.y,s:.7}});
  // çalışma alanı satırları (kalem)
  const tem=C.temizle.filter(b=>t>=bt(b)); const son=tem.length?bt(Math.max(...tem)):-1;
  LINES.forEach(L=>{const p=eo(ramp(t,L.a,L.a+L.dur)); L.cr.setAttribute('width',L.w*p);
    const nx=C.temizle.find(b=>bt(b)>L.a); const fade=nx!=null?ramp(t,bt(nx)-.1,bt(nx)+.3):0; L.g.setAttribute('opacity',1-fade);
    if(p>0&&p<1)pen={x:L.x0+L.w*p,y:L.y-6,s:1}});
  // EKOK kutusu
  const ka=bt(C.kutu.b,.2), kp=ramp(t,ka,ka+.6); kbox.r.setAttribute('stroke-dashoffset',kbox.L*(1-kp)); kbox.r.setAttribute('fill-opacity',kp);
  const kt=eo(ramp(t,ka+.5,ka+1.5)); kbox.cr.setAttribute('width',kbox.w*kt); if(kt>0&&kt<1)pen={x:kbox.x0+kbox.w*kt,y:1330,s:1};
  const kf=ramp(t,bt(10)-.1,bt(10)+.3); BOXG.setAttribute('opacity',(t>=ka?1:0)*(1-kf));
  const ke=ramp(t,ka+1.7,ka+2.4); ksonuc.setAttribute('opacity',ramp(t,ka+1.5,ka+1.8)); ksonuc.e.setAttribute('stroke-dashoffset',ksonuc.L*(1-ke)); if(ke>0&&ke<1){const th=ke*2*Math.PI; pen={x:540+150*Math.cos(th),y:1430+58*Math.sin(th),s:1}}
  // k = 60 rozeti pasta üstünde
  // cevap
  const ca=bt(C.cevap_b,.6), cp=ramp(t,ca,ca+.8); bcircle.setAttribute('stroke-dashoffset',bcircle.L*(1-cp)); bcircle.setAttribute('opacity',cp>0?1:0);
  if(cp>0&&cp<1){const th=cp*2*Math.PI; pen={x:OPS[C.dogru].cx+142*Math.cos(th),y:1738+72*Math.sin(th),s:1}}
  OPS.forEach((o,i)=>o.g.setAttribute('opacity',i===C.dogru?1:1-.5*ramp(t,ca,ca+.5)));
  OPT.setAttribute('opacity',ramp(t,bt(2),bt(2)+.4));
  // özet
  const oa=bt(C.ozet.b,.1); SUM.setAttribute('opacity',ramp(t,oa,oa+.4)); CH.setAttribute('opacity',+CH.getAttribute('opacity')*(1-.7*ramp(t,oa,oa+.4)));
  sumRows.forEach((g,i)=>g.setAttribute('opacity',ramp(t,oa+.5+i*.7,oa+.8+i*.7)));
  WORK.setAttribute('opacity',1-ramp(t,oa,oa+.3));
  // altyazı
  {const W=C.subs[k].split(' '); let a=[],b=[],acc=0; const tot=C.subs[k].length; W.forEach(w=>{(tot>44&&acc>=tot/2-2?b:a).push(w); acc+=w.length+1});
   [[a,b.length?1595:1622],[b,1648]].forEach(([L,y],j)=>{const T0=subT[j]; T0.textContent=L.join(' '); T0.setAttribute('y',y); T0.setAttribute('font-size',38); const w=T0.getComputedTextLength(); if(w>950)T0.setAttribute('font-size',38*950/w)})}
  SUB.setAttribute('opacity',ramp(t,.2,.5));
  // ses dalgası: konuşurken enerjiye göre büyür, susunca durur
  {let en=0; if(window.ZARF){const A=ZARF.anch; let r=t; for(let i=0;i+1<A.length;i++){const [r0,s0]=A[i],[r1,s1]=A[i+1]; if(t>=s0&&t<=s1){r=r0+(t-s0)/(s1-s0||1)*(r1-r0);break}} en=ZARF.e[Math.min(ZARF.e.length-1,Math.max(0,Math.round(r*ZARF.fps)))]||0}
   else {const e1=(k+1<N?B[k+1]:C.end)-.35; en=t<e1?(.55+.45*Math.abs(Math.sin(t*7.3))*Math.abs(Math.sin(t*3.1+1))):0}
   WAVE.forEach((r,i)=>{const n=WAVE.length, m=(n-1)/2, c=.12+.88*Math.exp(-Math.pow((i-m)/(n/4.2),2)); const w=.45+.55*Math.abs(Math.sin(t*(8+i*1.9)+i*1.7));
     const E=Math.pow(Math.min(1.15,en),1.3); const h=6+E*118*c*w; r.setAttribute('height',h); r.setAttribute('y',80-h/2); r.setAttribute('opacity',.4+.6*Math.min(1,en+.1))})}
  // kalem ucu
  if(pen){PEN.setAttribute('opacity',1); PEN.setAttribute('transform',`translate(${pen.x},${pen.y+4*Math.sin(t*40)}) scale(${pen.s})`)} else PEN.setAttribute('opacity',0);
  // Mathlemur: küçük, sağ alttan; açılış, k=60 ve cevapta
  const show=[[0,1],[C.kutu.b,C.kutu.b+1],[C.cevap_b,N]].map(([a,b])=>ramp(t,bt(a),bt(a)+.5)*(1-ramp(t,(b<N?bt(b):1e9)-.3,(b<N?bt(b):1e9)+.2))).reduce((x,y)=>Math.max(x,y),0);
  M.setAttribute('transform',`translate(${1170-170*eo(show)},${1430+5*Math.sin(t*3)}) rotate(-14) scale(.34)`);
  const talk=show>.5?(.5+.5*Math.sin(t*11)):0; mouth.setAttribute('ry',3+talk*8); smile.setAttribute('opacity',talk>.35?0:1);
  tailB.setAttribute('transform',`rotate(${5*Math.sin(t*2.2)} 70 120)`); tailW.setAttribute('transform',`rotate(${5*Math.sin(t*2.2)} 70 120)`);
  armR.setAttribute('transform',`rotate(${-6*Math.sin(t*3+1)-show*70} 95 -20)`);
};
"""

def sahne_html(cfg):
    base = open(f'{R}/icerik/tum-av-01/sahne.html', encoding='utf-8').read()
    sc = base.index('<script>') + len('<script>')
    helpers = base[sc:base.index('// ---------- başlık')]
    masc = base[base.index('// ---------- MATLEMUR'):base.index('const six=')]
    head = """<!doctype html><meta charset=utf-8>
<style>@font-face{font-family:Caveat;src:url('../../kutuphane/fontlar/Caveat.ttf')}@font-face{font-family:Nunito;src:url('../../kutuphane/fontlar/Nunito.ttf')}
html,body{margin:0;width:1080px;height:1920px;background:#06162e;overflow:hidden}text{font-family:Nunito,'DejaVu Sans',sans-serif;font-weight:800}</style>
<svg id=s width=1080 height=1920 viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id=bgG x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#06162e"/><stop offset=1 stop-color="#10386c"/></linearGradient>
<pattern id=gr width=54 height=54 patternUnits=userSpaceOnUse><path d="M54,0 H0 V54" fill=none stroke="#2a5a9a" stroke-width=1 opacity=.25 /></pattern>
<radialGradient id=vg cx=.5 cy=.45 r=.75><stop offset=.6 stop-color="#000" stop-opacity=0 /><stop offset=1 stop-color="#000" stop-opacity=.45 /></radialGradient>
<linearGradient id=dalgaG x1=0 y1=1 x2=0 y2=0><stop offset=0 stop-color="#3b82f6"/><stop offset=.6 stop-color="#06b6d4"/><stop offset=1 stop-color="#a855f7"/></linearGradient>
<filter id=neon x="-100%" y="-50%" width="300%" height="200%"><feGaussianBlur stdDeviation=3 result=b /><feMerge><feMergeNode in=b /><feMergeNode in=b /><feMergeNode in=SourceGraphic /></feMerge></filter>
<filter id=glow x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation=6 result=b /><feMerge><feMergeNode in=b /><feMergeNode in=SourceGraphic /></feMerge></filter></defs>
<rect width=1080 height=1920 fill="url(#bgG)"/><rect width=1080 height=1920 fill="url(#gr)"/><rect width=1080 height=1920 fill="url(#vg)"/>
<g id=main></g></svg>
<script>window.ZARF=null;"""
    html = head + helpers + JS.replace('/*CFG*/', json.dumps(cfg, ensure_ascii=False)).replace('/*MASCOT*/', masc) + 'window.seek(0);</script>'
    import importlib.util
    spec = importlib.util.spec_from_file_location('v5', f'{R}/yayin/matlemur_v5.py'); v5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v5)
    html = v5.yama(html)
    m = TEMALAR.get(cfg.get('tema_ad', 'krem'), {})
    if m:
        import re
        html = re.sub('|'.join(map(re.escape, m)), lambda x: m[x.group(0).lower()], html, flags=re.I)
    return html

def uret(d):
    b, end = MU.beats(d['L']); b = [round(x * .8, 2) for x in b]; end = round(end * .8, 2)
    cfg = {k: v for k, v in d.items() if k not in ('L', 'slug', 'baslik')}
    cfg.setdefault('tema_ad', 'krem')
    cfg.update(beats=b, end=end, subs=[l.replace('Matlemur', 'Mathlemur') for l in d['L']])
    dd = f"{R}/icerik/{d['slug']}"; os.makedirs(dd + '/ses', exist_ok=True)
    open(dd + '/sahne.html', 'w', encoding='utf-8').write(sahne_html(cfg))
    open(dd + '/ses/metin.txt', 'w', encoding='utf-8').write('\n'.join(d['L']) + '\n')
    json.dump({'sure': end, 'bpm': 120, 'sfx': [{'t': round(b[d['kutu']['b']] + .3, 2), 'tip': 'tick', 'g': .3}, {'t': round(b[d['cevap_b']] + .7, 2), 'tip': 'sparkle', 'g': .5}],
               'sahne_basi': b, 'sahne_sonu': end, 'muzik_dosya': 'kutuphane/muzik/' + K.MUZ[3 % len(K.MUZ)], 'muzik_baslangic': 6},
              open(dd + '/ses.json', 'w', encoding='utf-8'), ensure_ascii=False)
    cap = ("KALEMLİ ÇÖZÜM ✍️ Veri Analizi • LGS\n\nDaire + sütun grafiği: imha edilen koli en az kaç?\n"
           "1) Açıları sadeleştir: 72:180:108 = 2:5:3 → 2k, 5k, 3k\n2) k'yı bul: EKOK(15, 5, 20) = 60\n3) Kolile: 4, 12, 9 koli\n4) Farkı al: 1 + 2 + 1 = 4\nCevap: B\n\n"
           "Kaydet, LGS'de lazım olur 📌\n\nHer gün matematik için takip et 👆")
    pj = dd + '/post.json'; old = json.load(open(pj)) if os.path.exists(pj) else {}
    json.dump({'baslik': d['baslik'], 'tur': 'özgün', 'sure': 60, 'fps': 30, 'caption': cap,
               'hashtagler': ['keşfet', 'yapayzeka', 'teknoloji', 'izleöğren', 'mathlemur'], 'kaynak': 'Kullanıcının gönderdiği LGS sorusu; Kalemli Çözüm tarzı, kendi çizimimiz',
               'durum': old.get('durum', 'taslak'), 'ana_izgara': False, 'kayit': old.get('kayit', []) + ['kalemli çözüm taslağı']},
              open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    return d['slug'], len(b), end

if __name__ == '__main__':
    print(uret(S1))
