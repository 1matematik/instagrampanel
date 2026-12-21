const C=/*CFG*/; const B=C.beats, N=B.length, P=C.P;
const HAND='Caveat', UI='Nunito';
const beatAt=t=>{let k=0;for(let i=0;i<N;i++)if(t>=B[i])k=i;return k};
const bt=(b,d)=>B[Math.min(b,N-1)]+(d||0);
function TX(txt,x,y,size,fill,fam,weight,parent,anchor='middle'){const t=el('text',{x,y,'font-size':size,fill,'text-anchor':anchor},parent);t.style.fontFamily=fam;t.style.fontWeight=weight;t.style.whiteSpace='pre';t.textContent=txt;return t}
const HEAD=el('g',{}), QG=el('g',{}), STRIP=el('g',{}), CH=el('g',{}), WORK=el('g',{}), TOP=el('g',{}), OPT=el('g',{}), SUB=el('g',{}), SUM=el('g',{}), PEN=el('g',{}), MG=el('g',{}), BR=el('g',{});
/*MASCOT*/
MG.appendChild(M);
let built=null, WAVE=[], Q=[], PR=[], BADGE=null, OPS=[], bcircle=null, sumRows=[], subT=[], CARDH=0;
function build(){
  [HEAD,QG,STRIP,CH,WORK,TOP,OPT,SUB,SUM,BR,PEN].forEach(g=>{while(g.firstChild)g.removeChild(g.firstChild)});
  // başlık: MATHLEMUR + neon ses dalgası + konu çipi
  const mt=TX('MATHLEMUR',60,92,50,'#1e63d6',UI,900,HEAD,'start'); const mw=mt.getComputedTextLength();
  el('path',{d:`M60,108 Q${60+mw/2},118 ${60+mw},104`,fill:'none',stroke:'#1e63d6','stroke-width':6,'stroke-linecap':'round'},HEAD);
  WAVE=[]; for(let i=0;i<13;i++) WAVE.push(el('rect',{x:60+mw+28+i*16,y:80,width:10,height:8,rx:5,fill:'url(#dalgaG)',filter:'url(#neon)'},HEAD));
  el('rect',{x:640,y:52,width:390,height:58,rx:29,fill:'none',stroke:P.acc,'stroke-width':3},HEAD);
  {const t=TX(C.etiket,835,92,30,P.acc,UI,900,HEAD); const w=t.getComputedTextLength(); if(w>360)t.setAttribute('font-size',30*360/w)}
  BADGE=el('g',{opacity:0},HEAD); el('rect',{x:240,y:138,width:600,height:64,rx:32,fill:'#ffffff',stroke:P.acc,'stroke-width':3},BADGE);
  BADGE.t=TX('',540,182,34,P.ink,UI,900,BADGE);
  // soru kartı
  Q=[]; let gap=0, y=0; const lines=C.Q.length; CARDH=C.cardH;
  el('rect',{x:36,y:140,width:1008,height:CARDH,rx:26,fill:'#fffdf7',stroke:'#e7dcc0','stroke-width':2},QG);
  C.Q.forEach((ln,i)=>{const par=ln.startsWith('¶'); if(par){ln=ln.slice(1); if(i>0)gap+=22} const kok=par&&i>0;
    y=200+i*C.qLH+gap; let x=par?112:66; const g=el('g',{},QG); const hg=el('g',{},g);
    ln.split(/(\{\d+\|[^}]*\})/).filter(s=>s).forEach(p=>{const m=p.match(/^\{(\d+)\|(.*)\}$/); const s=m?m[2]:p;
      const t=TX(s,x,y,C.qS,'#14213d',UI,kok?900:800,g,'start'); const w=t.getComputedTextLength();
      if(m) Q.push({b:+m[1],r:el('rect',{x:x-4,y:y-C.qS*.9,width:0,height:C.qS*1.22,rx:8,fill:'#ffd23f',opacity:.85},hg),w:w+8,y});
      x+=w});
    const w=g.getBBox().width+(par?46:0); if(w>956) g.setAttribute('transform',`translate(${66*(1-956/w)},0) scale(${956/w},1)`)});
  // şerit
  el('rect',{x:60,y:222,width:960,height:56,rx:28,fill:'#ffffff',stroke:'#d6c7a1','stroke-width':2},STRIP);
  {const t=TX(C.serit,540,260,30,'#374151',UI,800,STRIP); const w=t.getComputedTextLength(); if(w>920)t.setAttribute('font-size',30*920/w)}
  // ilkel öğeler
  PR=C.prims.map(p=>{const par=p.g==='ch'?CH:p.g==='w'?WORK:TOP; const g=el('g',{},par); let e, L=0, x0=0, w=0;
    if(p.t==='rect'){e=el('rect',{x:p.x,y:p.y,width:p.w,height:p.h,rx:p.rx||0,fill:p.fill||'none',stroke:p.stroke||'none','stroke-width':p.sw||0},g);
      if(p.dash)e.setAttribute('stroke-dasharray',p.dash); if(p.op!=null)e.setAttribute('fill-opacity',p.op); if(p.draw){L=2*(p.w+p.h); e.setAttribute('stroke-dasharray',L+' '+L)}}
    else if(p.t==='line'){e=el('line',{x1:p.x1,y1:p.y1,x2:p.x2,y2:p.y2,stroke:p.c,'stroke-width':p.sw||3,'stroke-linecap':'round'},g); if(p.dash)e.setAttribute('stroke-dasharray',p.dash);
      if(p.draw){L=Math.hypot(p.x2-p.x1,p.y2-p.y1); e.setAttribute('stroke-dasharray',L+' '+L)}}
    else if(p.t==='path'){e=el('path',{d:p.d,fill:p.fill||'none',stroke:p.stroke||'none','stroke-width':p.sw||0,'stroke-linejoin':'round'},g)}
    else if(p.t==='ell'){e=el('ellipse',{cx:p.cx,cy:p.cy,rx:p.rx,ry:p.ry,fill:'none',stroke:p.c,'stroke-width':p.sw||6},g); L=2*Math.PI*Math.sqrt((p.rx*p.rx+p.ry*p.ry)/2); e.setAttribute('stroke-dasharray',L+' '+L)}
    else if(p.t==='text'){const fam=p.f==='h'?HAND:UI; e=TX(p.txt,p.x,p.y,p.s,p.c,fam,p.wt||(p.f==='h'?700:900),g,p.a||'middle');
      if(p.rot)e.setAttribute('transform',`rotate(${p.rot} ${p.x} ${p.y})`);
      if(p.mw){const w0=e.getComputedTextLength(); if(w0>p.mw)e.setAttribute('font-size',p.s*p.mw/w0)}
      if(p.pen){w=e.getComputedTextLength(); const an=p.a||'middle'; x0=an==='middle'?p.x-w/2:an==='end'?p.x-w:p.x; x0-=8; w+=16;
        const id='c'+Math.random().toString(36).slice(2); const cp=el('clipPath',{id},g); e.cr=el('rect',{x:x0,y:p.y-p.s*1.1,width:0,height:p.s*1.5},cp); e.setAttribute('clip-path',`url(#${id})`)}}
    const a=p.b0==null?-1:bt(p.b0,p.t==='path'?(p.d0||0):p.d); const dur=p.pen?Math.min(1.8,.35+(p.txt||'').length*.035):(p.draw||p.t==='ell')?(p.dur||.7):.35;
    let e1=p.b1!=null?bt(p.b1,p.d1||0):1e9;
    if(p.g==='w'&&p.b1==null){const nx=C.temizle.find(b=>bt(b)>a+.01); if(nx!=null)e1=bt(nx)}
    return {p,g,e,L,x0,w,a,dur,e1}});
  // şıklar
  const uzun=C.opts.some(o=>o.length>9);
  OPS=C.opts.map((o,i)=>{const g=el('g',{},OPT); let x,y,w,h;
    if(uzun){w=490;h=70;x=40+(i%2)*510;y=1672+Math.floor(i/2)*80} else {w=230;h=92;x=40+i*255;y=1690}
    el('rect',{x,y,width:w,height:h,rx:24,fill:'#ffffff',stroke:'#d6c7a1','stroke-width':3},g);
    const t=TX('ABCD'[i]+') '+o,x+w/2,y+h/2+14,uzun?32:42,P.ink,UI,900,g); const tw=t.getComputedTextLength(); if(tw>w-24)t.setAttribute('font-size',(uzun?32:42)*(w-24)/tw);
    return {g,cx:x+w/2,cy:y+h/2,rx:w/2+22,ry:h/2+16}});
  const D=OPS[C.dogru]; bcircle=el('ellipse',{cx:D.cx,cy:D.cy,rx:D.rx,ry:D.ry,fill:'none',stroke:'#15803d','stroke-width':8},OPT); bcircle.L=2*Math.PI*Math.sqrt((D.rx*D.rx+D.ry*D.ry)/2); bcircle.setAttribute('stroke-dasharray',bcircle.L+' '+bcircle.L);
  // altyazı
  el('rect',{x:40,y:1560,width:1000,height:100,rx:30,fill:'#0b2140',opacity:.92},SUB); subT=[TX('',540,1600,38,'#ffffff',UI,800,SUB),TX('',540,1645,38,'#ffffff',UI,800,SUB)];
  // özet
  const oy=C.ozet.y||900; el('rect',{x:70,y:oy,width:940,height:600,rx:34,fill:'#eaf7ee',stroke:'#15803d','stroke-width':5},SUM);
  TX('ÖZET',540,oy+75,40,'#15803d',UI,900,SUM);
  sumRows=C.ozet.satirlar.map((s,i)=>{const g=el('g',{opacity:0},SUM); const y=oy+190+i*120;
    el('path',{d:`M150,${y-14} l20,22 l38,-46`,fill:'none',stroke:'#15803d','stroke-width':10,'stroke-linecap':'round','stroke-linejoin':'round'},g);
    const t=TX(s,240,y,54,P.ink,HAND,700,g,'start'); const w=t.getComputedTextLength(); if(w>740)t.setAttribute('font-size',54*740/w); return g});
  {const t=TX(C.slogan,540,oy+550,40,'#b45309',UI,900,SUM); const w=t.getComputedTextLength(); if(w>880)t.setAttribute('font-size',40*880/w)}
  // marka rozeti
  const bw=560,bx=540-bw/2; el('rect',{x:bx,y:1830,width:bw,height:68,rx:34,fill:'#0b2140'},BR); el('rect',{x:bx+6,y:1834,width:bw-12,height:28,rx:14,fill:'#ffffff',opacity:.10},BR);
  [[bx+30,1848],[bx+bw-30,1882]].forEach(([x,y])=>el('path',{d:`M${x},${y-9} L${x+3},${y-3} L${x+9},${y} L${x+3},${y+3} L${x},${y+9} L${x-3},${y+3} L${x-9},${y} L${x-3},${y-3}Z`,fill:'#f6c944'},BR));
  {const t=TX('',540,1877,36,'#ffffff',UI,900,BR); [['www.','#ffffff'],['sariakademi','#f6c944'],['.com','#ffffff']].forEach(([s,c])=>{const sp=el('tspan',{fill:c},t);sp.textContent=s})}
  // altın uçlu kalem
  {const g=el('g',{transform:'rotate(-58)'},PEN);
   el('rect',{x:46,y:-14,width:200,height:28,rx:14,fill:'#0b1f3a',stroke:'url(#penGold)','stroke-width':3},g); el('rect',{x:170,y:-18,width:8,height:36,rx:3,fill:'url(#penGold)'},g);
   el('path',{d:'M0,0 L48,-14 L48,14 Z',fill:'url(#penGold)'},g); el('line',{x1:6,y1:0,x2:38,y2:0,stroke:'#7c5a10','stroke-width':2},g); el('circle',{cx:30,cy:0,r:3,fill:'#7c5a10'},g)}
  built=document.fonts.check('60px Caveat')&&document.fonts.check('40px Nunito')?'ok':'fb';
}
document.fonts.load('700 60px Caveat'); document.fonts.load('900 40px Nunito');
window.seek=function(t){
  if(built!=='ok') build();
  const k=beatAt(t); let pen=null;
  const ab=eio(ramp(t,bt(C.fazB),bt(C.fazB)+.7)), intro=eo(ramp(t,.1,.7));
  QG.setAttribute('opacity',1-ab); QG.setAttribute('transform',`translate(0,${-40*ab})`); STRIP.setAttribute('opacity',ab);
  const oa=bt(C.ozet.b,.1), oz=ramp(t,oa,oa+.4);
  CH.setAttribute('transform',`translate(0,${(1-ab)*C.dyA+(1-intro)*80})`); CH.setAttribute('opacity',intro*(1-.75*oz));
  // fosforlu kalem
  Q.forEach(h=>{const same=Q.filter(q=>q.b===h.b); const j=same.indexOf(h); const a=bt(h.b,.3+j*.6), p=eo(ramp(t,a,a+.5)); h.r.setAttribute('width',h.w*p); if(p>0&&p<1)pen={x:+h.r.getAttribute('x')+h.w*p,y:h.y+4,s:.8}});
  // adım rozeti
  const ks=Object.keys(C.adimlar).map(Number).filter(b=>t>=bt(b));
  if(ks.length){const b=Math.max(...ks); BADGE.t.textContent=C.adimlar[b]; const p=ramp(t,bt(b),bt(b)+.35), s=.85+.15*back(p); BADGE.setAttribute('opacity',p*(1-oz)); BADGE.setAttribute('transform',`translate(${540*(1-s)},${170*(1-s)}) scale(${s})`)} else BADGE.setAttribute('opacity',0);
  // ilkel öğeler
  const dy=(1-ab)*C.dyA;
  PR.forEach(o=>{const p=o.p; let v; if(o.a<0)v=1; else v=ramp(t,o.a,o.a+(p.pen||p.draw||p.t==='ell'?.05:.3));
    v*=1-ramp(t,o.e1-.1,o.e1+.25); if(p.g==='w')v*=1-oz;
    if(p.pen){const q=eo(ramp(t,o.a,o.a+o.dur)); o.e.cr.setAttribute('width',o.w*q); if(q>0&&q<1)pen={x:o.x0+o.w*q,y:p.y-p.s*.2+(p.g==='ch'?dy:0),s:p.s>50?1:.75}}
    if(p.draw||p.t==='ell'){const q=ramp(t,o.a,o.a+o.dur); o.e.setAttribute('stroke-dashoffset',o.L*(1-q));
      if(q>0&&q<1){if(p.t==='ell'){const th=q*2*Math.PI; pen={x:p.cx+p.rx*Math.cos(th),y:p.cy+p.ry*Math.sin(th)+(p.g==='ch'?dy:0),s:.9}}
        else if(p.t==='line'){pen={x:p.x1+(p.x2-p.x1)*q,y:p.y1+(p.y2-p.y1)*q+(p.g==='ch'?dy:0),s:.9}}
        else {const s=q*2*(p.w+p.h); let x=p.x,y=p.y; if(s<p.w)x+=s; else if(s<p.w+p.h){x+=p.w;y+=s-p.w} else if(s<2*p.w+p.h){x+=p.w-(s-p.w-p.h);y+=p.h} else y+=p.h-(s-2*p.w-p.h); pen={x,y:y+(p.g==='ch'?dy:0),s:.9}}}}
    if(p.pop&&o.a>=0){const s=1+.25*Math.sin(Math.PI*ramp(t,o.a,o.a+.4)); o.e.setAttribute('transform',`translate(${p.x*(1-s)},${p.y*(1-s)}) scale(${s})`)}
    o.g.setAttribute('opacity',v)});
  // cevap
  const ca=bt(C.cevap_b,.6), cp=ramp(t,ca,ca+.8); bcircle.setAttribute('stroke-dashoffset',bcircle.L*(1-cp)); bcircle.setAttribute('opacity',cp>0?1:0);
  if(cp>0&&cp<1){const D=OPS[C.dogru],th=cp*2*Math.PI; pen={x:D.cx+D.rx*Math.cos(th),y:D.cy+D.ry*Math.sin(th),s:1}}
  OPS.forEach((o,i)=>o.g.setAttribute('opacity',i===C.dogru?1:1-.5*ramp(t,ca,ca+.5)));
  OPT.setAttribute('opacity',ramp(t,bt(C.fazB-1),bt(C.fazB-1)+.4));
  // özet
  SUM.setAttribute('opacity',oz); sumRows.forEach((g,i)=>g.setAttribute('opacity',ramp(t,oa+.5+i*.7,oa+.8+i*.7)));
  // altyazı (iki satır)
  {const s=C.subs[k], W=s.split(' '); let a=[],b=[],acc=0; W.forEach(w=>{(s.length>44&&acc>=s.length/2-2?b:a).push(w); acc+=w.length+1});
   [[a,b.length?1595:1622],[b,1648]].forEach(([L,y],j)=>{const T0=subT[j]; T0.textContent=L.join(' '); T0.setAttribute('y',y); T0.setAttribute('font-size',38); const w=T0.getComputedTextLength(); if(w>950)T0.setAttribute('font-size',38*950/w)})}
  SUB.setAttribute('opacity',ramp(t,.2,.5));
  // neon ses dalgası
  {let en=0; if(window.ZARF){const A=ZARF.anch; let r=t; for(let i=0;i+1<A.length;i++){const [r0,s0]=A[i],[r1,s1]=A[i+1]; if(t>=s0&&t<=s1){r=r0+(t-s0)/(s1-s0||1)*(r1-r0);break}} en=ZARF.e[Math.min(ZARF.e.length-1,Math.max(0,Math.round(r*ZARF.fps)))]||0}
   else {const e1=(k+1<N?B[k+1]:C.end)-.35; en=t<e1?(.55+.45*Math.abs(Math.sin(t*7.3))*Math.abs(Math.sin(t*3.1+1))):0}
   WAVE.forEach((r,i)=>{const n=WAVE.length, m=(n-1)/2, c=.12+.88*Math.exp(-Math.pow((i-m)/(n/4.2),2)); const w=.45+.55*Math.abs(Math.sin(t*(8+i*1.9)+i*1.7));
     const E=Math.pow(Math.min(1.15,en),1.3); const h=6+E*118*c*w; r.setAttribute('height',h); r.setAttribute('y',80-h/2); r.setAttribute('opacity',.4+.6*Math.min(1,en+.1))})}
  // kalem ucu
  if(pen){PEN.setAttribute('opacity',1); PEN.setAttribute('transform',`translate(${pen.x},${pen.y+3*Math.sin(t*40)}) scale(${pen.s})`)} else PEN.setAttribute('opacity',0);
  // Mathlemur: küçük, sağ alttan
  const show=C.maskot.map(([a,b])=>ramp(t,bt(a),bt(a)+.5)*(1-ramp(t,(b<N?bt(b):1e9)-.3,(b<N?bt(b):1e9)+.2))).reduce((x,y)=>Math.max(x,y),0);
  M.setAttribute('transform',`translate(${1170-170*eo(show)},${1430+5*Math.sin(t*3)}) rotate(-14) scale(.34)`);
  const talk=show>.5?(.5+.5*Math.sin(t*11)):0; mouth.setAttribute('ry',3+talk*8); smile.setAttribute('opacity',talk>.35?0:1);
  tailB.setAttribute('transform',`rotate(${5*Math.sin(t*2.2)} 70 120)`); tailW.setAttribute('transform',`rotate(${5*Math.sin(t*2.2)} 70 120)`);
  armR.setAttribute('transform',`rotate(${-6*Math.sin(t*3+1)-show*70} 95 -20)`);
};
