#!/usr/bin/env python3
"""Mathlemur ortak sahne motoru (DSL) + yeni format üreticileri (Gün 6–18 planı, claude/yeni-formatlar-plani.md).
Her video bir 'V' nesnesiyle tarif edilir: cümleler (ses + altyazı) ve ekran öğeleri (b0 = hangi cümlede belirir, b1 = hangisinde kaybolur).
Kullanım: python3 yayin/yeni_uret.py asal            -> Asal Apartmanı (6 video)
Çıktı: icerik/<slug>/{sahne.html, ses.json, ses/metin.txt, post.json}   (durum 'taslak'; yayın için kullanıcı toplu onayı gerekir)"""
import os, sys, json, math, subprocess
sys.path.insert(0, os.path.dirname(__file__))
import kok_uret as K
import mufredat_uret as MU

R = K.R
soz, cap = K.soz, K.cap
GOLD, CY, WH = '#f6c945', '#6ee7ff', '#f5f7fb'
YESIL, KIRMIZI = '#7be08a', '#ff6b6b'
ETIKET = ['keşfet', 'yapayzeka', 'teknoloji', 'izleöğren', 'mathlemur']

tr_lower = K.tr_lower  # Türkçe küçük harf (.lower() kullanma)

# ---------------------------------------------------------------- video tarif nesnesi
class V:
    def __init__(self, slug, baslik, seri, no):
        self.slug, self.baslik, self.seri, self.no = slug, baslik, seri, no
        self.ses, self.alt, self.items = [], [], []
    def line(self, ses, alt=None):
        self.ses.append(ses); self.alt.append(alt or ses); return len(self.ses) - 1
    def add(self, **kw):
        self.items.append(kw); return kw
    # kart: kural (yeşil), dikkat (kırmızı), sıra sende (camgöbeği)
    def kart(self, tip, b0, b1, satirlar, y=1040, baslik=None):
        col, fill, bas = {'kural': (YESIL, '#0f3a2a', 'KURAL'), 'dikkat': (KIRMIZI, '#4a1620', 'DİKKAT!'),
                          'sira': (CY, '#0f3050', 'SIRA SENDE'), 'bonus': (GOLD, '#3a3010', 'BONUS')}[tip]
        n = len(satirlar); H = 92 + 62 * n
        self.add(x=540, y=y, w=940, h=H, rx=34, fill=fill, stroke=col, sw=6, b0=b0, b1=b1)
        self.add(x=540, y=y - H / 2 + 40, txt=baslik or bas, s=34, c=col, b0=b0, b1=b1, d=.1)
        for i, (t, s, c) in enumerate([(a, 52, WH) if isinstance(a, str) else a for a in satirlar]):
            self.add(x=540, y=y - H / 2 + 106 + i * 62, txt=t, s=s, c=c, mw=880, b0=b0, b1=b1, d=.2 + .1 * i)
    def cfg(self):
        b, end = MU.beats(self.ses)
        c = b[-1]
        return dict(kind='dsl', accent=getattr(self, 'acc', GOLD), label=f'BÖLÜM {self.no}', title=self.seri, beats=b, end=end, cta=round(c + .6, 2),
                    subs=self.alt, items=self.items, bursts=[[round(c + .1, 2), 540, 1180, GOLD]], rings=[])

# ---------------------------------------------------------------- JS (MU çerçevesine takılır)
ON = MU.JS[:MU.JS.index("let big,mini")]
ON = ON.replace("const tit=T('2028 RADARI',540,420,112,WH,{filter:'url(#glow)'});",
                "const tit=T(CFG.title,540,420,100,WH,{filter:'url(#glow)'}); {const w=tit.getComputedTextLength(); if(w>960)tit.setAttribute('font-size',100*960/w)}")
ARA = MU.JS[MU.JS.index("/*MASCOT*/"):MU.JS.index("function content(t){")]
SON = MU.JS[MU.JS.index("function mascot(t){"):]
ORTA = r"""
const IT=CFG.items.map(it=>{const g=el('g',{opacity:0});let r=null,tx=null;
 if(it.arc) r=el('path',{fill:it.fill,stroke:it.stroke||'#071a33','stroke-width':it.sw||5,'stroke-linejoin':'round'},g);
 else if(it.w) r=el('rect',{x:-it.w/2,y:-it.h/2,width:it.w,height:it.h,rx:it.rx==null?18:it.rx,fill:it.fill||'#12345e',stroke:it.stroke||'none','stroke-width':it.sw||4},g);
 if(it.txt!==undefined){tx=T(it.txt,0,(it.s||50)*.34,it.s||50,it.c||WH,{filter:it.glow?'url(#glow)':''},g);
  if(it.mw){const w=tx.getComputedTextLength(); if(w>it.mw) tx.setAttribute('font-size',(it.s||50)*it.mw/w)}}
 return {it,g,r,tx}});
"""
CONTENT = r"""
function content(t){
 IT.forEach(o=>{const it=o.it, a=B[it.b0]+(it.d||0), e=(it.b1==null?B[N-1]:B[it.b1]);
  const v=ramp(t,a,a+.35)*(1-ramp(t,e-.1,e+.25)), p=back(ramp(t,a,a+.5));
  let x=it.x,y=it.y;
  if(it.mv){const m0=B[it.mv[0]]+(it.mv[3]||0), q=eio(ramp(t,m0,m0+.6)); x=it.x+(it.mv[1]-it.x)*q; y=it.y+(it.mv[2]-it.y)*q}
  let sc=(.7+.3*p)*(it.k||1); if(it.pulse) sc*=1+.05*Math.sin(t*8)*ramp(t,a,a+.3);
  if(it.rc){const c0=B[it.rc[0]]+(it.rc[4]||0), k=ramp(t,c0,c0+.4);
   if(o.r){o.r.setAttribute('fill',mix(it.fill||'#12345e',it.rc[1],k)); o.r.setAttribute('stroke',mix(it.stroke||'#12345e',it.rc[2],k))}
   if(o.tx&&it.rc[3]) o.tx.setAttribute('fill',mix(it.c||WH,it.rc[3],k)); if(k>0&&k<1) sc*=1+.12*Math.sin(Math.PI*k)}
  if(it.arc){const q=eio(ramp(t,a,a+.9)), R=it.r, a0=it.arc[0]*Math.PI/180, a1=(it.arc[0]+(it.arc[1]-it.arc[0])*Math.max(q,.001))*Math.PI/180;
   const P=th=>`${(R*Math.sin(th)).toFixed(2)},${(-R*Math.cos(th)).toFixed(2)}`;
   o.r.setAttribute('d',`M0,0 L${P(a0)} A${R},${R} 0 ${a1-a0>Math.PI?1:0} 1 ${P(a1)} Z`); sc=it.k||1;
   if(it.ex){const e0=B[it.ex[0]]+(it.ex[1]||0), m=(it.arc[0]+it.arc[1])/2*Math.PI/180, d=18*eio(ramp(t,e0,e0+.4))*(1-ramp(t,B[it.ex[2]||N-1],B[it.ex[2]||N-1]+.3)); x+=d*Math.sin(m); y-=d*Math.cos(m)}}
  o.g.setAttribute('opacity',v); o.g.setAttribute('transform',`translate(${x},${y}) scale(${sc})`)});
}
"""
JS_D = ON + ORTA + ARA + CONTENT + SON

def sahne_html(cfg):
    MU.JS = JS_D
    return MU.sahne_html(cfg)

def yaz(v, cap_txt, kaynak):
    cfg = v.cfg(); d = f'{R}/icerik/{v.slug}'; os.makedirs(d + '/ses', exist_ok=True)
    open(d + '/sahne.html', 'w', encoding='utf-8').write(sahne_html(cfg))
    open(d + '/ses/metin.txt', 'w', encoding='utf-8').write('\n'.join(v.ses) + '\n')
    b = cfg['beats']; sfx = [{'t': 0.3, 'tip': 'pop', 'g': .5}]
    for i, t in enumerate(b[1:-1], 1): sfx.append({'t': round(t + .3, 2), 'tip': 'tick', 'g': .3})
    sfx += [{'t': round(cfg['cta'] + .2, 2), 'tip': 'sparkle', 'g': .5}, {'t': round(cfg['cta'] + .6, 2), 'tip': 'pop', 'g': .5}]
    uzun = [m for m in K.MUZ if float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'{R}/kutuphane/muzik/{m}']).decode()) >= 80]
    json.dump({'sure': cfg['end'], 'bpm': 128, 'sfx': sfx, 'sahne_basi': b, 'sahne_sonu': cfg['end'],
               'muzik_dosya': 'kutuphane/muzik/' + uzun[(v.no + hash(v.seri) % 7) % len(uzun)], 'muzik_baslangic': 6},
              open(d + '/ses.json', 'w', encoding='utf-8'), ensure_ascii=False)
    pj = f'{d}/post.json'; old = json.load(open(pj)) if os.path.exists(pj) else {}
    post = {'baslik': v.baslik, 'tur': 'özgün', 'sure': 60, 'fps': 30, 'caption': cap_txt, 'hashtagler': ETIKET, 'kaynak': kaynak,
            'durum': old.get('durum', 'taslak') if old.get('durum') in ('taslak', 'onay-bekliyor') else 'taslak', 'ana_izgara': False,
            'kayit': old.get('kayit', []) + ['yeni format taslağı üretildi (gün gelince kullanıcıdan toplu onay alınacak)']}
    json.dump(post, open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=2); open(pj, 'a').write('\n')
    return v.slug, len(b), cfg['end']

SON_ETIKET = "\n\nKaydet, LGS'de lazım olur 📌\n\nHer gün matematik için takip et 👆"

# ================================================================ GÜN 6 · ASAL APARTMANI
def isp(n): return n > 1 and all(n % d for d in range(2, math.isqrt(n) + 1))
def bol(n):
    p = next(d for d in range(2, n + 1) if n % d == 0); return p, n // p

ASAL = [  # (sayılar, dikkat sayısı, sıra sende)
    ([2, 15, 23, 39, 41, 51], 51, 57),
    ([1, 17, 27, 31, 49, 53], 49, 91),
    ([3, 21, 37, 45, 57, 59], 57, 97),
    ([5, 33, 43, 63, 67, 91], 91, 89),
    ([7, 25, 47, 69, 71, 77], 77, 119),
    ([11, 35, 61, 81, 83, 87], 87, 121),
]

def asal_video(no):
    sayilar, dik, ss = ASAL[no - 1]
    v = V(f'asal-apt-{no:02d}', f'Asal Apartmanı {no}: hangi kapılar asal?', 'ASAL APARTMANI', no)
    # sol/sağ yerleşim 3x2
    xs = [240, 540, 840]; ys = [635, 845]
    b0 = v.line("Merhaba, ben Matlemur! Asal apartmanındayız, altı kapı çalacağım.")
    if no > 1:
        pn = ASAL[no - 2][2]; pc = 'asal' if isp(pn) else 'asal değil'
        if isp(pn): txt = f'{soz(pn)} asal! Kapıda oturur.'; alt = f'Geçen cevap: {pn} asal!'
        else: p, q = bol(pn); txt = f'{soz(pn)} asal değil: {soz(p)} çarpı {soz(q)}.'; alt = f'Geçen cevap: {pn} asal değil, {p} × {q}!'
        bg = v.line('Geçen cevap: ' + txt, alt)
        v.add(x=540, y=520, txt=alt, s=40, c=CY, mw=940, b0=bg, b1=bg + 1)
    bk = v.line("Kural: sadece bir'e ve kendine bölünen, birden büyük sayı asaldır.", "Kural: sadece 1'e ve kendine bölünen, 1'den büyük sayı asaldır.")
    v.kart('kural', bk, bk + 1, [("SADECE 1 VE KENDİNE BÖLÜNEN", 40, WH), ("1'DEN BÜYÜK SAYI = ASAL", 46, YESIL)])
    # önce kapılar (kural satırında belirsin)
    sat = []
    for i, n in enumerate(sayilar):
        sat.append(n)
    first = None
    nb = []   # her sayı için cümle indeksi
    for n in sayilar:
        if n == 1: s, a = "Bir: asal değil! Tek böleni kendisi.", "1: asal değil! Tek böleni kendisi."
        elif isp(n): s, a = f"{cap(soz(n))}: asal. Kapıda oturur!", f"{n}: asal. Kapıda oturur!"
        else:
            p, q = bol(n); s, a = f"{cap(soz(n))}: {soz(p)} çarpı {soz(q)}. Dışarı!", f"{n} = {p} × {q}. Dışarı!"
        nb.append(v.line(s, a))
    bd = v.line(f"Dikkat! {cap(soz(dik))} asal gibi durur, ama değil!" if dik != 1 else "Dikkat! Bir asal değildir.",
                f"Dikkat! {dik} asal gibi durur, ama değil!")
    bs = v.line(f"Sıra sende: {soz(ss)} asal mı? Cevabı yorumlara yaz!", f"Sıra sende: {ss} asal mı? Cevabı yorumlara yaz!")
    v.line("Yarın yine buluşalım!")
    # kapılar bk'dan itibaren görünsün, hepsi bs'ye kadar (sıra sende'de kaybolur)
    for i, n in enumerate(sayilar):
        x, y = xs[i % 3], ys[i // 3]; ok = isp(n)
        col, fil, tc = ((YESIL, '#14522e', '#9dffb0') if ok else (KIRMIZI, '#4a1620', '#ffb3b3'))
        v.add(x=x, y=y, w=290, h=130, rx=30, fill='#12345e', stroke='#6fa8ff', sw=5, txt=str(n), s=82, c=WH, b0=bk, d=.12 * i, b1=bs,
              rc=[nb[i], fil, col, tc], pulse=False)
        if n == 1: lab = 'ASAL DEĞİL'
        elif ok: lab = '✓ ASAL'
        else: p, q = bol(n); lab = f'= {p} × {q}'
        v.add(x=x, y=y + 100, txt=lab, s=40, c=col, b0=nb[i], d=.35, b1=bs)
    v.kart('dikkat', bd, bs, [(f"{dik} " + ('asal değil' if dik == 1 else '= %d × %d' % bol(dik)), 58, '#ffb3b3'), ("ASAL DEĞİL!", 44, WH)], y=1050)
    v.kart('sira', bs, bs + 1, [(f"{ss} asal mı?", 74, GOLD), ("Cevabı yorumlara yaz ↓", 36, WH)], y=1010)
    asallar = [n for n in sayilar if isp(n)]
    cap_txt = (f"ASAL APARTMANI • Bölüm {no} 🏢\n\nAltı kapı: {', '.join(map(str, sayilar))}\nAsal olanlar: {', '.join(map(str, asallar))} ✅\n"
               f"Dikkat: {dik} " + ("asal değil (tek böleni kendisi)" if dik == 1 else "asal gibi durur ama %d × %d" % bol(dik)) +
               f"\n\nSıra sende: {ss} asal mı? Cevabı yorumlara yaz!" + SON_ETIKET)
    return v, cap_txt, 'Asal sayı tanımı; özgün Mathlemur tasarımı ve sayı setleri'


# ================================================================ GÜN 7 · ÇARPAN AĞACI
SUP = {'2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶'}
def carpanlar(n):
    f, d = [], 2
    while n > 1:
        while n % d == 0: f.append(d); n //= d
        d += 1
    return f
def uslu(f):   # [(p, e)]
    out = []
    for p in f:
        if out and out[-1][0] == p: out[-1][1] += 1
        else: out.append([p, 1])
    return out
def fac_alt(n):
    return ' · '.join(f'{p}{SUP[str(e)] if e > 1 else ""}' for p, e in uslu(carpanlar(n)))
def fac_ses(n):
    return ' çarpı '.join(soz(p) if e == 1 else (f'{soz(p)} kare' if e == 2 else f'{soz(p)} üzeri {soz(e)}') for p, e in uslu(carpanlar(n)))

CARPAN = [(60, 150), (72, 96), (90, 108), (84, 132), (126, 144), (180, 210)]

def carpan_video(no):
    n, ss = CARPAN[no - 1]
    f = carpanlar(n); asal = sorted(set(f)); agac = (no % 2 == 0)
    v = V(f'carpan-{no:02d}', f'Çarpan Ağacı {no}: {n} sayısının asal çarpanları', 'ÇARPAN AĞACI', no)
    if agac: v.line(f"Merhaba, ben Matlemur! {cap(soz(n))} sayısını ağaç gibi dallara ayıralım.")
    else: v.line(f"Merhaba, ben Matlemur! {cap(soz(n))} sayısını asal parçalara ayıralım.")
    if no > 1:
        pn = CARPAN[no - 2][1]
        bg = v.line(f"Geçen cevap: {soz(pn)}, {fac_ses(pn)}.", f"Geçen cevap: {pn} = {fac_alt(pn)}")
        v.add(x=540, y=520, txt=f"Geçen cevap: {pn} = {fac_alt(pn)}", s=38, c=CY, mw=940, b0=bg, b1=bg + 1)
    if agac: bk = v.line("Kural: sayıyı çarpanlarına dallandır, yapraklar hep asal olsun.")
    else: bk = v.line("Kural: en küçük asal sayıdan başla, bir olana kadar böl.")
    v.kart('kural', bk, bk + 1, [("YAPRAKLAR HEP ASAL" if agac else "EN KÜÇÜK ASALDAN BAŞLA", 44, WH), ("1 OLANA KADAR BÖL" if not agac else "ASAL OLANA KADAR DALLAN", 44, YESIL)])
    # adımlar
    steps, cur = [], n
    for p in f: steps.append((cur, p, cur // p)); cur //= p
    first = None
    if not agac:
        grp = [steps[i:i + 2] for i in range(0, len(steps), 2)]
        bl = []
        for g in grp:
            s = ' '.join(f"{cap(soz(c))} bölü {soz(p)}, {soz(q) if q > 1 else 'bir'}." for c, p, q in g)
            a = ' '.join(f"{c} ÷ {p} = {q}" + '.' for c, p, q in g)
            bl.append(v.line(s, a))
        rb = v.line(f"Yani {soz(n)}, {fac_ses(n)}.", f"Yani {n} = {fac_alt(n)}.")
        for i, (c, p, q) in enumerate(steps):
            gi = i // 2
            v.add(x=540, y=600 + i * 78, txt=f"{c} ÷ {p} = {q}", s=60, c=WH, b0=bl[gi], b1=None, d=.25 * (i % 2),
                  rc=[rb, '#12345e', YESIL, GOLD])
        ky = 1040
    else:
        k = len(f); lv = steps  # her adımda: sayı = p × q (q sonraki bileşik ya da son asal)
        grp = [steps[i:i + 2] for i in range(0, len(steps) - 1, 2)] if len(steps) > 1 else []
        # son adım: kalan q zaten asal; son iki asalı birlikte göster
        bl = []; gi = []
        i = 0
        while i < len(steps) - 1:
            g = steps[i:i + 2] if i + 1 < len(steps) - 1 else steps[i:i + 1]
            s = ' '.join(f"{cap(soz(c))}, {soz(p)} çarpı {soz(q)}." for c, p, q in g)
            a = ' '.join(f"{c} = {p} × {q}." for c, p, q in g)
            b = v.line(s, a)
            for _ in g: gi.append(b)
            i += len(g)
        rb = v.line(f"Yapraklar: {', '.join(soz(x) for x in f)}. Yani {soz(n)}, {fac_ses(n)}.", f"Yapraklar: {', '.join(map(str, f))}. Yani {n} = {fac_alt(n)}.")
        X0, XL, y0, dy = 620, 460, 555, 96
        def node(x, y, t, b, rcb, d=0.0):
            kw = dict(x=x, y=y, w=84, h=84, rx=42, fill='#12345e', stroke='#6fa8ff', sw=5, txt=str(t), s=42, c=WH, b0=b, b1=None, d=d)
            if rcb is not None: kw['rc'] = [rcb, '#14522e', YESIL, '#9dffb0']
            v.add(**kw)
        v.add(x=X0, y=y0, w=84, h=84, rx=42, fill='#12345e', stroke='#6fa8ff', sw=5, txt=str(n), s=42, c=WH, b0=bk, b1=None)
        for i, (c, p, q) in enumerate(steps[:-1]):
            b = gi[i]; ya, yb = y0 + i * dy, y0 + (i + 1) * dy
            v.add(x=X0, y=(ya + yb) / 2, w=6, h=dy - 84, rx=3, fill='#6fa8ff', stroke='none', sw=0, b0=b, b1=None, d=.1)
            v.add(x=(XL + X0) / 2, y=yb, w=X0 - XL - 84, h=6, rx=3, fill='#6fa8ff', stroke='none', sw=0, b0=b, b1=None, d=.1)
            node(XL, yb, p, b, rb, .25)
            node(X0, yb, q, b, rb if i == len(steps) - 2 else None, .25)
            if i == len(steps) - 2:
                pass
        # son seviyedeki sağ düğüm yaprak; önceki bileşik düğümler yeşile dönmez
        # (rc: bileşik düğümler için rcb yerine rb tekrar kullanılmadı → kendi rengi kalır)
        ky = 1112
    bd = v.line(f"Dikkat! Farklı asal çarpanlar: {', '.join(soz(x) for x in asal)}. {cap(soz(len(asal)))} farklı asal; üsler sayılmaz!",
                f"Dikkat! Farklı asal çarpanlar: {', '.join(map(str, asal))}. {len(asal)} farklı asal; üsler sayılmaz!")
    bs = v.line(f"Sıra sende: {soz(ss)}. Cevabı yorumlara yaz!", f"Sıra sende: {ss}. Cevabı yorumlara yaz!")
    v.line("Yarın yine buluşalım!")
    v.kart('kural', rb, bd, [(f"{n} = {fac_alt(n)}", 64, GOLD), ("hepsi asal çarpan", 36, WH)], y=ky, baslik='SONUÇ')
    v.kart('dikkat', bd, bs, [("Farklı asal: " + ', '.join(map(str, asal)), 48, '#ffb3b3'), (f"{len(asal)} farklı asal • üsler sayılmaz", 34, WH)], y=ky)
    v.kart('sira', bs, bs + 1, [(f"{ss} = ?", 80, GOLD), ("asal çarpanlara ayır ↓", 36, WH)], y=1010)
    # rows/tree bs'de kaybolsun
    for it in v.items:
        if it.get('b1', 0) is None and 'rc' in it or (it.get('b1', 0) is None and it.get('w') in (6, None) and 'fill' in it): it['b1'] = bs
        if it.get('b1', 0) is None: it['b1'] = bs
    cap_txt = (f"ÇARPAN AĞACI • Bölüm {no} 🌳\n\n{n} = {fac_alt(n)}\nFarklı asal çarpanlar: {', '.join(map(str, asal))} ({len(asal)} tane)\n"
               f"Dikkat: üsler sayılmaz, 1 asal değildir!\n\nSıra sende: {ss} sayısını asal çarpanlarına ayır. Cevabı yorumlara yaz!" + SON_ETIKET)
    return v, cap_txt, 'Asal çarpanlara ayırma (bölen listesi / çarpan ağacı); özgün Mathlemur tasarımı ve sayı setleri'


# ================================================================ ÜSLÜ FORMATLAR (Gün 3, 4, 8, 9)
from decimal import Decimal
_SUP = {**{str(i): c for i, c in enumerate('⁰¹²³⁴⁵⁶⁷⁸⁹')}, '-': '⁻'}
def sup(n): return ''.join(_SUP[c] for c in str(n))
DAT = {2: 'ikiye', 3: 'üçe', 4: 'dörde', 5: 'beşe', 6: 'altıya', 10: 'ona'}
def ters_ses(a, n):   # a üzeri eksi n
    return f'{soz(a)} üzeri eksi {soz(n)}'

def sira_ve_bye(v, bk_prev, sira_ses, sira_alt, sira_satir):
    bs = v.line(sira_ses, sira_alt)
    v.line("Yarın yine buluşalım!")
    v.kart('sira', bs, bs + 1, sira_satir, y=1010)
    return bs

def gecen(v, onc_ses, onc_alt):
    bg = v.line('Geçen cevap: ' + onc_ses, 'Geçen cevap: ' + onc_alt)
    v.add(x=540, y=520, txt='Geçen cevap: ' + onc_alt, s=36, c=CY, mw=940, b0=bg, b1=bg + 1)
    return bg

# ---------------------------------------------------------------- ÜS MERDİVENİ
USMER = [(2, [16, 8, 4, 2, 1, (1, 2), (1, 4), (1, 8)], (4, 2)), (3, [27, 9, 3, 1, (1, 3), (1, 9)], (2, 5)),
         (5, [125, 25, 5, 1, (1, 5), (1, 25), (1, 125)], (10, 4)), (10, [1000, 100, 10, 1, (1, 10), (1, 100)], (4, 3)),
         (4, [64, 16, 4, 1, (1, 4), (1, 16)], (6, 2)), (6, [36, 6, 1, (1, 6), (1, 36)], (5, 3))]
def fv(x): return str(x) if isinstance(x, int) else f'{x[0]}/{x[1]}'
def fs(x): return soz(x) if isinstance(x, int) else f'bir bölü {soz(x[1])}'

def usmer_video(no):
    a, lad, (sb, sn) = USMER[no - 1]
    z = lad.index(1); e0 = z; m = len(lad) - 1 - z   # e0: en üst üs
    v = V(f'usmer-{no:02d}', f'Üs Merdiveni {no}: {a} tabanı, eksi üsler', 'ÜS MERDİVENİ', no)
    v.line(f"Merhaba, ben Matlemur! {cap(ters_ses(a, m))} neden {fs(lad[-1])}? Merdivene bak.", f"Merhaba, ben Matlemur! {a}{sup(-m)} neden {fv(lad[-1])}? Merdivene bak.")
    if no > 1:
        pa, pl, (pb, pn) = USMER[no - 2]
        gecen(v, f"{ters_ses(*USMER[no - 2][2])}, bir bölü {soz(USMER[no - 2][2][0] ** USMER[no - 2][2][1])}.", f"{USMER[no - 2][2][0]}{sup(-USMER[no - 2][2][1])} = 1/{USMER[no - 2][2][0] ** USMER[no - 2][2][1]}")
    rows = {}
    def row(i, b, d=0.0):
        e = e0 - i; y = 560 + i * 64
        rows[i] = dict(b=b, y=y, e=e)
        v.add(x=560, y=y, txt=f"{a}{sup(e)} = {fv(lad[i])}", s=54, c=WH, b0=b, b1=None, d=d)
        if i > 0: v.add(x=215, y=y, txt=f"÷ {a}", s=34, c=CY, b0=b, b1=None, d=d)
    b1 = v.line(f"{cap(soz(a))} üzeri {soz(e0)}, {soz(lad[0])}. Her basamak aşağı, {DAT[a]} böl.", f"{a}{sup(e0)} = {lad[0]}. Her basamak aşağı, {a}'ya böl.")
    row(0, b1)
    pos = list(range(1, z)); k = 0
    while k < len(pos):
        ch = pos[k:k + 2]
        bb = v.line(' '.join(f"{cap(soz(a))} üzeri {soz(e0 - i)}, {soz(lad[i])}." for i in ch), ' '.join(f"{a}{sup(e0 - i)} = {lad[i]}." for i in ch))
        for j, i in enumerate(ch): row(i, bb, .3 * j)
        k += 2
    bz = v.line(f"{cap(soz(a))} üzeri sıfır: bir. Dikkat! Sıfır değil, bir!", f"{a}⁰ = 1. Dikkat! Sıfır değil, bir!")
    row(z, bz)
    rows[z]['dik'] = True
    v.add(x=560, y=560 + z * 64, txt=f"{a}⁰ = 1", s=54, c=KIRMIZI, b0=bz, d=.1, b1=None)
    v.add(x=880, y=560 + z * 64, txt='0 DEĞİL, 1!', s=36, c=KIRMIZI, b0=bz, d=.2, b1=None)
    neg = list(range(z + 1, len(lad))); k = 0
    first = True
    while k < len(neg):
        ch = neg[k:k + 2]
        pre = 'Devam et: ' if first else ''
        bb = v.line(pre + ' '.join(f"{cap(soz(a))} üzeri eksi {soz(i - z)}, {fs(lad[i])}." for j, i in enumerate(ch)),
                    pre + ' '.join(f"{a}{sup(-(i - z))} = {fv(lad[i])}." for i in ch))
        for j, i in enumerate(ch): row(i, bb, .3 * j)
        first = False; k += 2
    bk = v.line("Kural: a üzeri eksi n, bir bölü a üzeri n.", "Kural: a üzeri eksi n, bir bölü a üzeri n.")
    bs = v.line(f"Sıra sende: {ters_ses(sb, sn)} kaç?", f"Sıra sende: {sb}{sup(-sn)} kaç?")
    v.line("Yarın yine buluşalım!")
    # önceki satırlar (merdiven) kural anında kaybolur; kuralı tek kartta özetle
    for it in v.items:
        if it.get('b1', 0) is None: it['b1'] = bk
    v.kart('kural', bk, bs, [(f"a{'⁻ⁿ'} = 1 / aⁿ", 64, GOLD), (f"{a}{sup(-m)} = 1/{a ** m}", 46, YESIL)], y=1040)
    v.kart('sira', bs, bs + 1, [(f"{sb}{sup(-sn)} = ?", 80, GOLD), ("kesir olarak yaz ↓", 36, WH)], y=1010)
    cap_txt = (f"ÜS MERDİVENİ • Bölüm {no} 🪜\n\n{a} tabanında merdiven: " + ', '.join(fv(x) for x in lad) +
               f"\nKural: a{'⁻ⁿ'} = 1/aⁿ\nDikkat: {a}⁰ = 1 (sıfır değil!)\n\nSıra sende: {sb}{sup(-sn)} kaç? Cevabı yorumlara yaz!" + SON_ETIKET)
    return v, cap_txt, 'Negatif üs (merdiven deseni); özgün Mathlemur tasarımı ve sayı setleri'

# ---------------------------------------------------------------- EKSİ TUZAĞI
EKSI = [((2, 4), (5, 2, 2), (3, 4, 2)), ((3, 2), (2, 3, 3), (2, 5, 2)), ((5, 3), (4, 3, 2), (1, 2, 5)),
        ((10, 3), (1, 2, 4), (2, 3, 2)), ((4, 2), (2, 5, 2), (3, 2, 3)), ((2, 5), (3, 2, 3), (1, 3, 3))]
def frs(p, q): return f'{p}/{q}' if q != 1 else str(p)
def frsp(p, q): return soz(p) if q == 1 else f'{soz(p)} bölü {soz(q)}'
def par(p, q): return soz(p) if q == 1 else f'parantez içinde {soz(p)} bölü {soz(q)},'

def eksi_video(no):
    (a, n), (p, q, mm), (sp_, sq, sm) = EKSI[no - 1]
    val = a ** n
    v = V(f'eksi-{no:02d}', f'Eksi Tuzağı {no}: {a}{sup(-n)} eksi mi?', 'EKSİ TUZAĞI', no)
    v.line(f"Merhaba, ben Matlemur! {cap(ters_ses(a, n))} eksi {soz(val)} mi?", f"Merhaba, ben Matlemur! {a}{sup(-n)} = −{val} mi?")
    if no > 1:
        pp, pq, pm = EKSI[no - 2][2]; pr = (pq ** pm, pp ** pm)
        gecen(v, f"{par(pp, pq)} üzeri eksi {soz(pm)}, {frsp(*pr)}.", f"({frs(pp, pq)}){sup(-pm)} = {frs(*pr)}")
    b0 = 1 + (1 if no > 1 else 0)
    v.add(x=540, y=660, txt=f"{a}{sup(-n)} = −{val} ?", s=92, c=WH, b0=0, b1=b0 + 2, rc=[b0, '#12345e', KIRMIZI, KIRMIZI])
    bd = b0
    v.line("Hayır! Dikkat! Eksi üs, sonucu eksi yapmaz.")
    v.add(x=900, y=545, txt='✗', s=110, c=KIRMIZI, b0=bd, b1=bd + 2)
    v.kart('dikkat', bd, bd + 1, [("EKSİ ÜS ≠ EKSİ SONUÇ", 46, '#ffb3b3'), (f"{a}{sup(-n)} negatif değil!", 40, WH)], y=1040)
    bc = v.line("Eksi üs bir komuttur: ters çevir!")
    v.kart('kural', bc, bc + 1, [("EKSİ ÜS = KOMUT", 44, WH), ("TERS ÇEVİR!", 60, YESIL)], y=1040)
    bt = v.line(f"{cap(soz(a))}, {soz(a)} bölü bir olur. Çevir: bir bölü {soz(a)}, üssü artı {soz(n)}.", f"{a} = {a}/1. Çevir: 1/{a}, üs +{n}.")
    v.add(x=540, y=660, txt=f"{a}{sup(-n)}", s=90, c=WH, b0=bt, b1=bt + 1)
    v.add(x=540, y=800, txt=f"({a}/1)  →  (1/{a})", s=64, c=GOLD, b0=bt, b1=bt + 1, d=.3)
    v.add(x=540, y=920, txt=f"üs: −{n}  →  +{n}", s=56, c=CY, b0=bt, b1=bt + 1, d=.6)
    br = v.line(f"Parantez içinde bir bölü {soz(a)}, üzeri {soz(n)}: bir bölü {soz(val)}.", f"(1/{a}){sup(n)} = 1/{val}")
    v.add(x=540, y=660, txt=f"(1/{a}){sup(n)} = 1/{val}", s=82, c=YESIL, b0=br, b1=br + 1)
    v.add(x=540, y=790, txt='✓', s=110, c=YESIL, b0=br, b1=br + 1, d=.3)
    bf = v.line(f"Kesirde de aynı: {par(p, q)} üzeri eksi {soz(mm)}.", f"Kesirde de aynı: ({frs(p, q)}){sup(-mm)}")
    v.add(x=540, y=640, txt=f"({frs(p, q)}){sup(-mm)}", s=100, c=WH, b0=bf, b1=None)
    pr = (q ** mm, p ** mm)
    bz = v.line(f"Çevir: {par(q, p)} üzeri {soz(mm)}. {cap(frsp(*pr))}!" if p != 1 else f"Çevir: {soz(q)} üzeri {soz(mm)}. {cap(soz(q ** mm))}!",
                f"Çevir: ({frs(q, p)}){sup(mm)} = {frs(*pr)}")
    v.add(x=540, y=780, txt=f"= ({frs(q, p)}){sup(mm)}", s=84, c=GOLD, b0=bz, b1=None)
    v.add(x=540, y=915, txt=f"= {frs(*pr)}" if pr[1] != 1 else f"= {pr[0]}", s=96, c=YESIL, b0=bz, d=.4, b1=None)
    bk = v.line("Kural: ters çevir, üs artı olsun.")
    bs = v.line(f"Sıra sende: {par(sp_, sq)} üzeri eksi {soz(sm)}?", f"Sıra sende: ({frs(sp_, sq)}){sup(-sm)} = ?")
    v.line("Yarın yine buluşalım!")
    for it in v.items:
        if it.get('b1', 0) is None: it['b1'] = bk
    v.kart('kural', bk, bs, [("TERS ÇEVİR, ÜS ARTI", 56, GOLD), (f"({frs(p, q)}){sup(-mm)} → ({frs(q, p)}){sup(mm)}", 44, WH)], y=1040)
    v.kart('sira', bs, bs + 1, [(f"({frs(sp_, sq)}){sup(-sm)} = ?", 76, GOLD), ("ters çevir, hesapla ↓", 36, WH)], y=1010)
    cap_txt = (f"EKSİ TUZAĞI • Bölüm {no} ⚠️\n\n{a}{sup(-n)} = −{val} DEĞİL, 1/{val} ✅\n({frs(p, q)}){sup(-mm)} = {frs(*pr)}\nKural: ters çevir, üs artı olsun.\n\n"
               f"Sıra sende: ({frs(sp_, sq)}){sup(-sm)} kaç? Cevabı yorumlara yaz!" + SON_ETIKET)
    return v, cap_txt, 'Negatif üs hatası + ters çevirme; özgün Mathlemur tasarımı ve sayı setleri'

# ---------------------------------------------------------------- VİRGÜL TRENİ
def dec_fmt(d):
    t = format(d.normalize(), 'f')
    if '.' in t: t = t.rstrip('0').rstrip('.')
    return t.replace('.', ',')
def kay(m, e, k):   # k>0 sağa
    d = Decimal(m.replace(',', '.')) * (Decimal(10) ** k)
    return dec_fmt(d), e - k
def dec_ses(m):
    ip, _, fp = m.partition(',')
    s = soz(int(ip))
    return s if not fp else s + ' virgül ' + ' '.join(soz(int(c)) if c != '0' else 'sıfır' for c in fp)
def us10(e): return f"on üzeri {soz(e)}" if e >= 0 else f"on üzeri eksi {soz(-e)}"
def form_ses(m, e): return f"{dec_ses(m)} çarpı {us10(e)}"
VIRGUL = [(('345,6', 7), [-1, -1]), (('72,5', -4), [-1, 2]), (('0,048', 9), [1, 1]), (('912', -8), [-2, 1]), (('5,07', 12), [1, -2]), (('0,0063', -2), [3, 1])]
KAYS = {1: 'bir', 2: 'iki', 3: 'üç'}

def virgul_video(no):
    (m0, e0), moves = VIRGUL[no - 1]
    v = V(f'virgul-{no:02d}', f'Virgül Treni {no}: {m0}·10{sup(e0)}', 'VİRGÜL TRENİ', no)
    v.line("Merhaba, ben Matlemur! Virgülü kaydırdıkça sayı aynı kalıyor. Nasıl?")
    if no > 1:
        pm, pe = VIRGUL[no - 2][0]; r = kay(pm, pe, 2)
        gecen(v, form_ses(*r) + '.', f"{r[0]}·10{sup(r[1])}")
    forms = [(m0, e0)]
    for k in moves: forms.append(kay(forms[-1][0], forms[-1][1], k))
    ys = [590, 740, 890]
    b = v.line(f"{cap(form_ses(m0, e0))}.", f"{m0}·10{sup(e0)}")
    v.add(x=540, y=ys[0], txt=f"{m0} · 10{sup(e0)}", s=76, c=WH, b0=b, b1=None)
    bl = []
    for i, k in enumerate(moves, 1):
        yon = 'sola' if k < 0 else 'sağa'; art = 'artar' if k < 0 else 'azalır'
        ks = KAYS[abs(k)]
        bb = v.line(f"Virgül {ks} {yon}, üs {ks} {art}: {form_ses(*forms[i])}.", f"Virgül {abs(k)} {yon}, üs {abs(k)} {art}: {forms[i][0]}·10{sup(forms[i][1])}")
        bl.append(bb)
        v.add(x=540, y=ys[i] - 78, txt=f"virgül {'◀' if k < 0 else '▶'} {abs(k)}   •   üs {'+' if k < 0 else '−'}{abs(k)}", s=34, c=CY, b0=bb, b1=None)
        v.add(x=540, y=ys[i], txt=f"{forms[i][0]} · 10{sup(forms[i][1])}", s=76, c=GOLD if i == 2 else WH, b0=bb, b1=None, d=.3)
    bk = v.line("Kural: sola kayınca üs artar, sağa kayınca üs azalır.")
    a_, b_ = e0, e0 + (1 if moves[0] < 0 else -1)
    if e0 < 0: dik = f"Dikkat! Eksi üste de aynı: eksi {soz(-a_)}'{'dan' if False else ''}"
    if e0 < 0 and moves[0] < 0: dik, dalt = f"Dikkat! Eksi üste de kural aynı: üs eksi {soz(-a_)} iken eksi {soz(-b_)} olur, yani yine artar!", f"Dikkat! Eksi üste de aynı: {a_} → {b_} (artar!)"
    else: dik, dalt = "Dikkat! Sağa kayınca üs küçülür, sola kayınca büyür.", "Dikkat! Sağa kayınca üs küçülür, sola kayınca büyür."
    bd = v.line(dik, dalt)
    r2 = kay(m0, e0, 2)
    bs = v.line("Sıra sende: virgülü iki sağa kaydır, üs kaç olur?")
    v.line("Yarın yine buluşalım!")
    for it in v.items:
        if it.get('b1', 0) is None: it['b1'] = bk
    v.kart('kural', bk, bd, [("SOLA → ÜS ARTAR", 52, GOLD), ("SAĞA → ÜS AZALIR", 52, YESIL)], y=1040)
    v.kart('dikkat', bd, bs, [(dalt.replace('Dikkat! ', ''), 40, '#ffb3b3'), ("kural her zaman aynı", 36, WH)], y=1040)
    v.kart('sira', bs, bs + 1, [(f"{m0}·10{sup(e0)}", 66, GOLD), ("virgülü 2 sağa kaydır ↓", 38, WH)], y=1010)
    cap_txt = (f"VİRGÜL TRENİ • Bölüm {no} 🚂\n\n{m0}·10{sup(e0)} = " + ' = '.join(f"{x}·10{sup(y)}" for x, y in forms[1:]) +
               f"\nKural: sola kayınca üs artar, sağa kayınca azalır.\n\nSıra sende: virgülü iki sağa kaydır, üs kaç olur? Cevabı yorumlara yaz!" + SON_ETIKET)
    return v, cap_txt, '10 un tam sayı kuvvetleri (virgül kaydırma); özgün Mathlemur tasarımı ve sayı setleri'
def ters_ses_k(a, b): return f"eksi {soz(a)}'{'dan' if a in (1, 2, 3, 4, 5, 8, 9, 10, 11, 13, 14) else 'den'} eksi {soz(b)}'{'e' if b in (2, 4, 5, 7, 9, 10) else 'a'} çıkılır"

# ---------------------------------------------------------------- YARI TERAZİSİ
def P(b, e): return f"{b}{sup(e)}"
_UN = {c: k for k, c in _SUP.items()}
def us_ses(t):   # '2⁷⁹' -> 'iki üzeri yetmiş dokuz'
    i = next(k for k, ch in enumerate(t) if ch in _UN)
    return f"{soz(int(t[:i]))} üzeri {soz(int(''.join(_UN[c] for c in t[i:])))}"
YARI = [
 dict(q=("2⁸⁰'in yarısı", "iki üzeri seksen sayısının yarısı"), t=P(2, 40), a=P(2, 79), e1=("2⁸⁰ ÷ 2", "İki üzeri seksen bölü iki."), e2=("2⁸⁰ = 2⁷⁹ · 2", "İki üzeri seksen, iki üzeri yetmiş dokuz çarpı iki."),
      cizgi="Biri götürdük", kural=("YARISI: ÜS 1 AZALIR", "Kural: ikiye bölünürse üs bir azalır."), sira=("2¹⁰⁰'ün yarısı", "iki üzeri yüz sayısının yarısı"), sa=P(2, 99)),
 dict(q=("2⁵⁰ + 2⁵⁰", "iki üzeri elli artı iki üzeri elli"), t=P(2, 100), a=P(2, 51), e1=("2 · 2⁵⁰", "İki tane iki üzeri elli: iki çarpı iki üzeri elli."), e2=("2¹ · 2⁵⁰ = 2⁵¹", "Üsler toplanır: bir artı elli, elli bir."),
      kural=("TANE = TABAN → ÜS +1", "Kural: tane sayısı tabana eşitse üs bir artar."), sira=("3²⁰ + 3²⁰ + 3²⁰", "üç tane üç üzeri yirmi toplamı"), sa=P(3, 21)),
 dict(q=("2⁶⁰ · 8", "iki üzeri altmış çarpı sekiz"), t=P(2, 180), a=P(2, 63), e1=("8 = 2³", "Sekiz, iki üzeri üç."), e2=("2⁶⁰ · 2³ = 2⁶³", "Taban aynı: üsler toplanır, altmış artı üç, altmış üç."),
      kural=("TABANI EŞİTLE, ÜSLERİ TOPLA", "Kural: tabanı eşitle, üsleri topla."), sira=("2⁴⁰ · 16", "iki üzeri kırk çarpı on altı"), sa=P(2, 44)),
 dict(q=("3⁴⁰ + 3⁴⁰ + 3⁴⁰", "üç tane üç üzeri kırk toplamı"), t=P(3, 120), a=P(3, 41), e1=("3 · 3⁴⁰", "Üç tane üç üzeri kırk: üç çarpı üç üzeri kırk."), e2=("3¹ · 3⁴⁰ = 3⁴¹", "Üsler toplanır: bir artı kırk, kırk bir."),
      kural=("TANE = TABAN → ÜS +1", "Kural: tane sayısı tabana eşitse üs bir artar."), sira=("5 tane 5¹⁰", "beş tane beş üzeri on toplamı"), sa=P(5, 11)),
 dict(q=("4³⁰'un yarısı", "dört üzeri otuz sayısının yarısı"), t=P(4, 15), a=P(2, 59), e1=("4 = 2²  →  4³⁰ = 2⁶⁰", "Dört, iki kare. Dört üzeri otuz, iki üzeri altmış."), e2=("2⁶⁰ ÷ 2 = 2⁵⁹", "Yarısı: iki üzeri altmış bölü iki, iki üzeri elli dokuz."),
      kural=("ÖNCE TABANI EŞİTLE", "Kural: önce tabanı eşitle, sonra yarısını al."), sira=("16¹⁰'un yarısı", "on altı üzeri on sayısının yarısı"), sa=P(2, 39)),
 dict(q=("5 tane 5²⁵", "beş tane beş üzeri yirmi beş toplamı"), t=P(5, 125), a=P(5, 26), e1=("5 · 5²⁵", "Beş tane beş üzeri yirmi beş: beş çarpı beş üzeri yirmi beş."), e2=("5¹ · 5²⁵ = 5²⁶", "Üsler toplanır: bir artı yirmi beş, yirmi altı."),
      kural=("TANE = TABAN → ÜS +1", "Kural: tane sayısı tabana eşitse üs bir artar."), sira=("2⁷⁰ + 2⁷⁰", "iki üzeri yetmiş artı iki üzeri yetmiş"), sa=P(2, 71)),
]
def yari_video(no):
    d = YARI[no - 1]
    v = V(f'yari-{no:02d}', f'Yarı Terazisi {no}: {d["q"][0]}', 'YARI TERAZİSİ', no)
    v.line(f"Merhaba, ben Matlemur! {cap(d['q'][1])} kaç?", f"Merhaba, ben Matlemur! {d['q'][0]} kaç?")
    if no > 1:
        pd = YARI[no - 2]
        gecen(v, f"{pd['sira'][1]}, {us_ses(pd['sa'])}.", f"{pd['sira'][0]} = {pd['sa']}")
    v.add(x=540, y=560, txt=f"{d['q'][0]} = ?", s=80, c=WH, b0=0, b1=None)
    v.line("Terazinin bir kefesine yanlış, ötekine doğru cevabı koyacağım.")
    bh = v.line(f"Herkes {us_ses(d['t'])} der. Dikkat! Yanlış!", f"Herkes {d['t']} der. Dikkat! Yanlış!")
    v.add(x=290, y=730, w=420, h=150, rx=26, fill='#4a1620', stroke=KIRMIZI, sw=6, txt=f"{d['t']}  ✗", s=76, c='#ffb3b3', b0=bh, b1=None)
    b1 = v.line(d['e1'][1], d['e1'][0])
    v.add(x=540, y=890, txt=d['e1'][0], s=58, c=CY, mw=900, b0=b1, b1=None)
    b2 = v.line(d['e2'][1], d['e2'][0])
    v.add(x=540, y=980, txt=d['e2'][0], s=58, c=GOLD, mw=900, b0=b2, b1=None)
    b3 = v.line(f"Doğru cevap: {us_ses(d['a'])}!", f"Doğru cevap: {d['a']}!")
    v.add(x=790, y=730, w=420, h=150, rx=26, fill='#14522e', stroke=YESIL, sw=6, txt=f"{d['a']}  ✓", s=76, c='#9dffb0', b0=b3, b1=None)
    bk = v.line(d['kural'][1])
    bs = v.line(f"Sıra sende: {d['sira'][1]}?", f"Sıra sende: {d['sira'][0]}?")
    v.line("Yarın yine buluşalım!")
    for it in v.items:
        if it.get('b1', 0) is None: it['b1'] = bk
    v.kart('kural', bk, bs, [(d['kural'][0], 48, GOLD), (f"{d['q'][0]} = {d['a']}", 54, YESIL)], y=1040)
    v.kart('sira', bs, bs + 1, [(d['sira'][0] + ' = ?', 70, GOLD), ("üslü yaz ↓", 36, WH)], y=1010)
    cap_txt = (f"YARI TERAZİSİ • Bölüm {no} ⚖️\n\n{d['q'][0]} = {d['a']} ✅ (herkes {d['t']} der ❌)\n{d['e1'][0]}\n{d['e2'][0]}\n\n"
               f"Sıra sende: {d['sira'][0]} kaç? Cevabı yorumlara yaz!" + SON_ETIKET)
    return v, cap_txt, 'Üslü sayıların yarısı/toplamı/çarpımı; özgün Mathlemur tasarımı ve sayı setleri'


# ================================================================ ÜSLÜ İŞLEMLER (6 video)
USLU = [
 dict(q='2³ · 2⁴ = ?', ac='Bugün üslü ifadelerde çarpmayı çözüyoruz.', yan='4⁷', ynot='Tabanlar çarpılmaz!',
      ysp='Dikkat! Çoğu kişi tabanları çarpıp dört üzeri yedi yazıyor. Bu yanlış!',
      adim=[('İki üzeri üç, üç tane ikinin çarpımıdır.', '2³ = 2·2·2'),
            ('İki üzeri dört, dört tane iki.', '2⁴ = 2·2·2·2'),
            ('Yan yana yazınca yedi tane iki çarpılır.', '2³·2⁴ = 2⁷'),
            ('Yani üsler toplanır: üç artı dört, yedi.', '3 + 4 = 7  →  2⁷ = 128')],
      kural=['AYNI TABAN ÇARPILIRSA', 'ÜSLER TOPLANIR', 'aᵐ · aⁿ = aᵐ⁺ⁿ'], sira='3⁵ · 3⁶ = ?', ssp='Sıra sende: üç üzeri beş çarpı üç üzeri altı, kaç üzeri kaç?', cev='3¹¹'),
 dict(q='5⁹ ÷ 5⁶ = ?', ac='Bugün üslü ifadelerde bölmeyi çözüyoruz.', yan='9 ÷ 6 = 1,5', ynot='Üsler bölünmez!',
      ysp='Dikkat! Çoğu kişi üsleri bölmeye çalışıyor. Bu yanlış!',
      adim=[('Beş üzeri dokuz, dokuz tane beşin çarpımıdır.', '5⁹ = 5·5·5·5·5·5·5·5·5'),
            ('Altta altı tane beş var. Üsttekilerle sadeleşir.', '6 tane 5 sadeleşir'),
            ('Geriye üç tane beş kalır: yüz yirmi beş.', '5³ = 125'),
            ('Yani üsler çıkarılır: dokuz eksi altı, üç.', '9 − 6 = 3  →  5³')],
      kural=['AYNI TABAN BÖLÜNÜRSE', 'ÜSLER ÇIKARILIR', 'aᵐ ÷ aⁿ = aᵐ⁻ⁿ'], sira='6⁸ ÷ 6⁵ = ?', ssp='Sıra sende: altı üzeri sekiz bölü altı üzeri beş kaç eder?', cev='6³'),
 dict(q='2⁵ + 2⁵ = ?', ac='Bugün üslü ifadelerde toplamayı çözüyoruz.', yan='2¹⁰', ynot='Üsler toplanmaz!',
      ysp='Dikkat! Çoğu kişi üsleri toplayıp iki üzeri on yazıyor. Bu yanlış!',
      adim=[('İki üzeri beş, otuz iki eder.', '2⁵ = 32'),
            ('Otuz iki artı otuz iki, altmış dört.', '32 + 32 = 64'),
            ('Altmış dört, iki üzeri altıdır. İki tane aynı terim, iki katı demek.', '2 · 2⁵ = 2⁶ = 64'),
            ('Üç tane üç üzeri beş toplanırsa, üç üzeri altı olur.', '3⁵ + 3⁵ + 3⁵ = 3⁶')],
      kural=['AYNI TERİM TOPLANIRSA', 'KAÇ TANE OLDUĞUNA BAK', 'n tane aᵏ = n · aᵏ'], sira='7⁴ + … (7 tane) = ?', ssp='Sıra sende: yedi üzeri dördü yedi kere toplarsan kaç olur?', cev='7⁵'),
 dict(q='3¹⁰ − 3⁹ = ?', ac='Bugün üslü ifadelerde çıkarmayı çözüyoruz.', yan='3¹', ynot='Üsler çıkarılmaz!',
      ysp='Dikkat! Çoğu kişi üsleri çıkarıp üç üzeri bir yazıyor. Bu yanlış!',
      adim=[('Ortak çarpanı dışarı al: üç üzeri dokuz.', '3¹⁰ = 3 · 3⁹'),
            ('Parantezde üç eksi bir kalır.', '3⁹ · (3 − 1)'),
            ('Sonuç, iki çarpı üç üzeri dokuz.', '= 2 · 3⁹')],
      kural=['ÇIKARMADA ORTAK ÇARPAN', 'PARANTEZE AL', 'aᵐ − aⁿ = aⁿ(aᵐ⁻ⁿ − 1)'], sira='5⁸ − 5⁷ = ?', ssp='Sıra sende: beş üzeri sekiz eksi beş üzeri yedi kaç eder?', cev='4 · 5⁷'),
 dict(q='(2³)² = ?', ac='Bugün üssün üssünü çözüyoruz.', yan='2⁵', ynot='Üsler toplanmaz!',
      ysp='Dikkat! Çoğu kişi üsleri toplayıp iki üzeri beş yazıyor. Bu yanlış!',
      adim=[('İki üzeri üç, iki kere yazılır.', '(2³)² = 2³ · 2³'),
            ('Çarpmada üsler toplanır: üç artı üç.', '= 2⁶ = 64'),
            ('Kısaca, üssün üssünde üsler çarpılır.', '3 × 2 = 6'),
            ('Taban eşitleme: dört üzeri üç de iki üzeri altıdır.', '4³ = (2²)³ = 2⁶')],
      kural=['ÜSSÜN ÜSSÜ', 'ÜSLER ÇARPILIR', '(aᵐ)ⁿ = aᵐ·ⁿ'], sira='16³ = 2ˣ', ssp='Sıra sende: on altı üzeri üç, iki üzeri kaçtır?', cev='2¹²'),
 dict(q='(−2)⁴  mü  −2⁴  mü?', ac='Bugün eksi tabanlı üslü sayıları çözüyoruz.', yan='İkisi de 16', ynot='Parantez fark yaratır!',
      ysp='Dikkat! Çoğu kişi ikisini de on altı sanıyor. Bu yanlış!',
      adim=[('Parantezli: eksi iki, dört kere çarpılır.', '(−2)⁴ = (−2)(−2)(−2)(−2)'),
            ('Eksiler çift sayıda, birbirini siler: on altı.', '= +16'),
            ('Parantezsiz: eksi, üssün dışında kalır.', '−2⁴ = −(2·2·2·2)'),
            ('Sonuç eksi on altı.', '= −16')],
      kural=['ÇİFT ÜS: İŞARET SİLİNİR', 'TEK ÜS: EKSİ KALIR', 'PARANTEZ YOKSA EKSİ DIŞARIDA'], sira='(−3)³ = ?', ssp='Sıra sende: eksi üç üzeri üç kaç eder?', cev='−27'),
]

def uslu_video(no):
    d = USLU[no - 1]
    v = V(f'uslu-{no:02d}', f'Üslü İşlemler {no}: {d["q"].replace(" = ?", "")}', 'ÜSLÜ İŞLEMLER', no)
    b0 = v.line('Merhaba, ben Matlemur! ' + d['ac'])
    bw = v.line(d['ysp'], 'Dikkat! ' + d['ynot'])
    bs = [v.line(sp, al) for sp, al in d['adim']]
    bk = v.line('Kural çok kısa. ' + {0: 'Aynı tabanda çarpma yapılırsa üsler toplanır.', 1: 'Aynı tabanda bölme yapılırsa üsler çıkarılır.',
                2: 'Aynı terimi toplarken kaç tane olduğuna bak.', 3: 'Çıkarmada ortak çarpanı parantez dışına al.',
                4: 'Üssün üssünde üsler çarpılır.', 5: 'Çift üs işareti siler, tek üs eksiyi korur.'}[no - 1])
    bq = v.line(d['ssp'], 'Sıra sende: ' + d['ssp'].split(': ', 1)[1] if ': ' in d['ssp'] else d['ssp'])
    v.line('Cevabı yorumlara yaz. Yarın yine buluşalım!')
    v.add(x=540, y=600, txt=d['q'], s=100, c=GOLD, mw=940, glow=True, b0=b0, b1=bk)
    v.kart('dikkat', bw, bs[0], [(d['yan'], 64, '#ffb3b3'), (d['ynot'], 40, WH)], y=900)
    for i, (sp, al) in enumerate(d['adim']):
        son = i == len(d['adim']) - 1
        kw = dict(w=900, h=100, rx=28, fill='#14522e', stroke=YESIL, sw=5) if son else {}
        v.add(x=540, y=740 + i * 118, txt=al, s=54, c=(WH if not son else '#9dffb0'), mw=840, b0=bs[i], b1=bk, **kw)
    v.kart('kural', bk, bq, [(d['kural'][0], 38, WH), (d['kural'][1], 52, YESIL), (d['kural'][2], 46, GOLD)], y=900)
    v.kart('sira', bq, bq + 1, [(d['sira'], 76, GOLD), ('Cevabı yorumlara yaz ↓', 36, WH)], y=900)
    cap_txt = (f"ÜSLÜ İŞLEMLER • Bölüm {no} ✨\n\n{d['q'].replace('?', '').strip()} → doğru kural: {tr_lower(d['kural'][1])}\n"
               f"Tuzak: {d['yan']} ({tr_lower(d['ynot'])})\n\nSıra sende: {d['sira']} Cevabı yorumlara yaz!" + SON_ETIKET)
    return v, cap_txt, 'Üslü işlemler (aynı taban, toplama/çıkarma, üssün üssü, eksi taban); özgün Mathlemur tasarımı'

# ================================================================ ÜSLÜ ATÖLYE 7 · YARISINI ALMA
def atolye_yarisi():
    v = V('uslu-07', 'Üslü Atölye 7: üslü sayının yarısı', 'ÜSLÜ ATÖLYE', 7)
    b0 = v.line('Merhaba, ben Matlemur! Bugün üslü sayının yarısını alıyoruz.')
    bw = v.line('Dikkat! İki üzeri seksenin yarısı için çoğu kişi bir üzeri kırk ya da iki üzeri kırk yazıyor. İkisi de yanlış!',
                'Dikkat! 2⁸⁰ ÷ 2 ≠ 1⁴⁰ ve ≠ 2⁴⁰')
    b1 = v.line('Yarısını almak ikiye bölmektir. İki üzeri seksen bölü iki, bir tane iki sadeleşir.', '2⁸⁰ ÷ 2 = 2⁸⁰ ÷ 2¹')
    b2 = v.line('Sonuç iki üzeri yetmiş dokuz. Üs sadece bir azalır.', '= 2⁷⁹')
    b3 = v.line('Kontrol: iki üzeri on, bin yirmi dört. Yarısı beş yüz on iki, yani iki üzeri dokuz.', '2¹⁰ = 1024  →  yarısı 512 = 2⁹')
    b4 = b3
    bk = v.line('Kural çok kısa: iki üzeri n nin yarısı, iki üzeri n eksi bir.')
    bq = v.line('Sıra sende: dört üzeri beşin yarısı kaç? Önce tabanı ikiye eşitle!', 'Sıra sende: 4⁵ nin yarısı kaç? Önce tabanı 2 yap!')
    bc = v.line('Cevap: dört üzeri beş bin yirmi dört, yarısı beş yüz on iki. Yani iki üzeri dokuz!', 'Cevap: 4⁵ = 1024 → yarısı 512 = 2⁹')
    v.line('Yarın yine buluşalım!')
    v.add(x=540, y=600, txt='2⁸⁰ in yarısı = ?', s=96, c=GOLD, mw=940, glow=True, b0=b0, b1=b1)
    v.add(x=540, y=600, txt='2⁸⁰ ÷ 2 = ?', s=96, c=GOLD, mw=940, glow=True, b0=b1, b1=bk)
    v.kart('dikkat', bw, b1, [('1⁴⁰   veya   2⁴⁰', 60, '#ffb3b3'), ('İkisi de yanlış!', 40, WH)], y=900)
    v.add(x=540, y=760, txt='2⁸⁰ ÷ 2¹', s=60, c=WH, mw=840, b0=b1, b1=bk)
    v.add(x=540, y=878, txt='= 2⁷⁹', s=64, c='#9dffb0', mw=840, w=900, h=100, rx=28, fill='#14522e', stroke=YESIL, sw=5, b0=b2, b1=bk)
    v.add(x=540, y=1000, txt='2¹⁰ = 1024  →  512', s=52, c=WH, mw=840, b0=b3, b1=bk)
    v.add(x=540, y=1100, txt='512 = 2⁹  ✓', s=56, c='#9dffb0', mw=840, w=900, h=96, rx=28, fill='#14522e', stroke=YESIL, sw=5, d=2.2, b0=b4, b1=bk)
    v.kart('kural', bk, bq, [('2ⁿ NİN YARISI', 40, WH), ('ÜS BİR AZALIR', 54, YESIL), ('2ⁿ ÷ 2 = 2ⁿ⁻¹', 48, GOLD)], y=900)
    v.kart('sira', bq, bc, [('4⁵ in yarısı?', 76, GOLD), ('Önce tabanı 2 yap', 38, WH)], y=900)
    v.kart('bonus', bc, bc + 1, [('4⁵ = 1024', 56, WH), ('yarısı 512 = 2⁹', 60, GOLD)], y=900, baslik='CEVAP')
    cap_txt = ("ÜSLÜ ATÖLYE • Bölüm 7 ✂️\n\n2⁸⁰'in yarısı: 2⁸⁰ ÷ 2 = 2⁷⁹ (üs bir azalır)\nTuzak: 1⁴⁰ ya da 2⁴⁰ ✗\n"
               "Kontrol: 2¹⁰ = 1024, yarısı 512 = 2⁹\nCevap: 4⁵ = 1024, yarısı 512 = 2⁹\n\nSıra sende: 4⁵'in yarısı kaç? Cevabı yorumlara yaz!" + SON_ETIKET)
    return v, cap_txt, 'Üslü sayının yarısı (üs bir azalır); özgün Mathlemur tasarımı'

# ================================================================ KARELİ ZEMİN (geometrik düşünme, 6 video)
KZ_PARCA = [(0,0,1,3,'b'),(1,0,3,1,'w'),(1,1,3,1,'w'),(1,2,3,1,'w'),
            (4,0,3,1,'b'),(4,1,1,3,'w'),(5,1,1,3,'w'),(6,1,1,3,'w'),
            (6,4,1,3,'b'),(3,4,3,1,'w'),(3,5,3,1,'w'),(3,6,3,1,'w'),
            (0,6,3,1,'b'),(0,3,1,3,'w'),(1,3,1,3,'w'),(2,3,1,3,'w')]
KZ = [
 dict(ver='Mavi − Sarı = 11 · 2¹² cm²', vs='Mavilerin alanı, sarı kareden on bir çarpı iki üzeri on iki santimetrekare fazla.',
      say=('Mavi on iki kare, sarı bir kare. Fark on bir kare.', '12 kare − 1 kare = 11 kare'),
      bir=('Demek ki bir küçük kare, iki üzeri on iki.', '1 kare = 2¹² cm²'),
      ken=('Kenarı iki üzeri altı, çünkü iki üzeri altının karesi iki üzeri on iki.', 'kenar = 2⁶ cm'),
      cev=('Büyük kenar yedi kare. Çevre dört çarpı yedi çarpı iki üzeri altı, yani yedi çarpı iki üzeri sekiz.', 'Çevre = 4 · 7 · 2⁶ = 7 · 2⁸'),
      ss=('Kartonun alanı kaç?', 'Sıra sende: kartonun alanı kaç?'), cv='49 · 2¹² cm²', cvs='Cevap: kırk dokuz kare, yani kırk dokuz çarpı iki üzeri on iki.'),
 dict(ver='Mavi − Sarı = 11 · 3⁴ cm²', vs='Mavilerin alanı, sarı kareden on bir çarpı üç üzeri dört santimetrekare fazla.',
      say=('Mavi on iki kare, sarı bir kare. Fark on bir kare.', '12 kare − 1 kare = 11 kare'),
      bir=('Demek ki bir küçük kare, üç üzeri dört.', '1 kare = 3⁴ = 81 cm²'),
      ken=('Kenarı üç üzeri iki, yani dokuz.', 'kenar = 3² = 9 cm'),
      cev=('Büyük kenar yedi kare. Çevre dört çarpı yedi çarpı dokuz, iki yüz elli iki.', 'Çevre = 4 · 7 · 9 = 252 cm'),
      ss=('Kartonun alanı kaç?', 'Sıra sende: kartonun alanı kaç?'), cv='49 · 3⁴ = 3969 cm²', cvs='Cevap: kırk dokuz çarpı seksen bir, üç bin dokuz yüz altmış dokuz.'),
 dict(ver='Beyaz − Mavi = 24 · 2⁸ cm²', vs='Beyazların alanı, mavilerden yirmi dört çarpı iki üzeri sekiz santimetrekare fazla.',
      say=('Beyaz otuz altı kare, mavi on iki kare. Fark yirmi dört kare.', '36 kare − 12 kare = 24 kare'),
      bir=('Demek ki bir küçük kare, iki üzeri sekiz.', '1 kare = 2⁸ cm²'),
      ken=('Kenarı iki üzeri dört, yani on altı.', 'kenar = 2⁴ cm'),
      cev=('Büyük kenar yedi kare. Çevre dört çarpı yedi çarpı iki üzeri dört, yani yedi çarpı iki üzeri altı.', 'Çevre = 4 · 7 · 2⁴ = 7 · 2⁶'),
      ss=('Sarı karenin çevresi kaç?', 'Sıra sende: sarı karenin çevresi kaç?'), cv='4 · 2⁴ = 2⁶ cm', cvs='Cevap: dört çarpı iki üzeri dört, yani iki üzeri altı.'),
 dict(ver='Beyaz + Sarı = 37 · 2⁶ cm²', vs='Beyazlarla sarının alanları toplamı, otuz yedi çarpı iki üzeri altı santimetrekare.',
      say=('Beyaz otuz altı kare, sarı bir kare. Toplam otuz yedi kare.', '36 kare + 1 kare = 37 kare'),
      bir=('Demek ki bir küçük kare, iki üzeri altı.', '1 kare = 2⁶ cm²'),
      ken=('Kenarı iki üzeri üç, yani sekiz.', 'kenar = 2³ cm'),
      cev=('Büyük kenar yedi kare. Çevre dört çarpı yedi çarpı iki üzeri üç, yani yedi çarpı iki üzeri beş.', 'Çevre = 4 · 7 · 2³ = 7 · 2⁵'),
      ss=('Mavilerin alanı kaç?', 'Sıra sende: mavilerin alanı kaç?'), cv='12 · 2⁶ = 3 · 2⁸ cm²', cvs='Cevap: on iki çarpı iki üzeri altı, yani üç çarpı iki üzeri sekiz.'),
 dict(ver='Bir dikdörtgenin çevresi = 2⁵ cm', vs='Bir dikdörtgenin çevresi iki üzeri beş santimetre.',
      say=('Bir dikdörtgenin çevresinde sekiz küçük kenar var.', 'Dikdörtgen çevresi = 8 kenar'),
      bir=('Sekiz kenar iki üzeri beş. Sekiz de iki üzeri üç.', '2³ kenar = 2⁵ cm'),
      ken=('Bir kenar, iki üzeri beş bölü iki üzeri üç, yani iki üzeri iki.', 'kenar = 2⁵ ÷ 2³ = 2² cm'),
      cev=('Büyük karenin çevresi yirmi sekiz kenar. Dört çarpı yedi çarpı iki üzeri iki, yani yedi çarpı iki üzeri dört.', 'Çevre = 4 · 7 · 2² = 7 · 2⁴'),
      ss=('Kartonun alanı kaç?', 'Sıra sende: kartonun alanı kaç?'), cv='49 · 2⁴ = 784 cm²', cvs='Cevap: kırk dokuz çarpı on altı, yedi yüz seksen dört.'),
 dict(ver='Mavilerin alanı = 12 · 3⁶ cm²', vs='Mavi dikdörtgenlerin alanları toplamı, on iki çarpı üç üzeri altı santimetrekare.',
      say=('Mavi dört dikdörtgen, toplam on iki kare.', '4 mavi = 12 kare'),
      bir=('Demek ki bir küçük kare, üç üzeri altı.', '1 kare = 3⁶ cm²'),
      ken=('Kenarı üç üzeri üç, yani yirmi yedi.', 'kenar = 3³ = 27 cm'),
      cev=('Büyük kenar yedi kare. Çevre dört çarpı yedi çarpı yirmi yedi, yedi yüz elli altı.', 'Çevre = 4 · 7 · 27 = 756 cm'),
      ss=('Beyazların alanı kaç?', 'Sıra sende: beyazların alanı kaç?'), cv='36 · 3⁶ = 4 · 3⁸ cm²', cvs='Cevap: otuz altı çarpı üç üzeri altı, yani dört çarpı üç üzeri sekiz.'),
]
KZ_SONUC = ['7 · 2⁸', '252', '7 · 2⁶', '7 · 2⁵', '7 · 2⁴', '756']

def kareli_video(no):
    d = KZ[no - 1]
    v = V(f'kareli-{no:02d}', f'Kareli Zemin {no}: {d["ver"]}', 'KARELİ ZEMİN', no)
    b0 = v.line('Merhaba, ben Matlemur! Uzunluk yok, ama kareler konuşacak.', 'Merhaba, ben Matlemur! Hiçbir uzunluk yok. Kareler konuşacak!')
    b1 = v.line('On altı özdeş dikdörtgen, bir sarı kare. ' + d['vs'] + ' Çevre kaç?', d['ver'] + '  →  Çevre?')
    b2 = v.line('Kenarları uzat: yedi çarpı yedi, kırk dokuz küçük kare çıkar.', 'Kenarları uzat → 7 × 7 = 49 kare')
    b3 = b2
    b4 = v.line('Her dikdörtgen üç kare. Sarı, tek kare.', 'Her dikdörtgen = 3 kare, sarı = 1 kare')
    b5 = v.line(*d['say']); b6 = v.line(*d['bir']); b7 = v.line(*d['ken']); b8 = v.line(*d['cev'])
    bk = v.line('Kural: karışık şekilde önce kenarları uzat, kareleri say.', 'Kural: kenarları uzat, kareleri say!')
    bq = v.line(d['ss'][1]); bc = v.line(d['cvs'], 'Cevap: ' + d['cv'])
    v.line('Yarın yine buluşalım!')
    c = 62; X0 = 540 - 3.5 * c; Y0 = 528
    v.add(x=540, y=478, txt=d['ver'], s=44, c=GOLD, mw=980, b0=b1, b1=bk)
    MAV, BEY = '#2f8fe0', '#e8eef7'
    for i, (cl, rw, w, h, t) in enumerate(KZ_PARCA):
        x = X0 + (cl + w / 2) * c; y = Y0 + (rw + h / 2) * c
        v.add(x=x, y=y, w=w * c - 4, h=h * c - 4, rx=4, fill=(MAV if t == 'b' else BEY), stroke='#0b2140', sw=4, b0=b1, d=.04 * i, b1=bk)
    v.add(x=X0 + 3.5 * c, y=Y0 + 3.5 * c, w=c - 4, h=c - 4, rx=4, fill=GOLD, stroke='#0b2140', sw=4, b0=b1, d=.7, b1=bk)
    for k in range(1, 7):   # uzatılan kenarlar = kareli zemin
        v.add(x=X0 + k * c, y=Y0 + 3.5 * c, w=5, h=7 * c + 30, rx=2, fill='#ff8a3d', b0=b2, d=.08 * k, b1=bk)
        v.add(x=X0 + 3.5 * c, y=Y0 + k * c, w=7 * c + 30, h=5, rx=2, fill='#ff8a3d', b0=b2, d=.5 + .08 * k, b1=bk)
    v.add(x=X0 + 7 * c + 40, y=Y0 + 3.5 * c, txt='7', s=40, c=CY, b0=b3, d=1.4, b1=bk)
    v.add(x=X0 - 40, y=Y0 + 3.5 * c, txt='7', s=40, c=CY, b0=b3, d=1.4, b1=bk)
    for i, (cl, rw, w, h, t) in enumerate(KZ_PARCA):
        if t == 'b' or i in (1, 5): v.add(x=X0 + (cl + w / 2) * c, y=Y0 + (rw + h / 2) * c + 12, txt='3', s=34, c=('#ffffff' if t == 'b' else '#0b2140'), b0=b4, d=.1 * i, b1=bk)
    v.add(x=X0 + 3.5 * c, y=Y0 + 3.5 * c + 12, txt='1', s=34, c='#0b2140', b0=b4, d=.5, b1=bk)
    yA = Y0 + 7 * c + 66
    for b, (sp, al) in ((b5, d['say']), (b6, d['bir']), (b7, d['ken'])):
        v.add(x=540, y=yA, txt=al, s=46, c=WH, mw=940, b0=b, b1=b + 1)
    v.add(x=540, y=yA, txt=d['cev'][1], s=48, c='#9dffb0', mw=900, w=960, h=92, rx=26, fill='#14522e', stroke=YESIL, sw=5, b0=b8, b1=bk)
    v.kart('kural', bk, bq, [('KARIŞIK ŞEKİLDE', 40, WH), ('KENARLARI UZAT', 54, YESIL), ('KARELERİ SAY', 54, GOLD)], y=820)
    v.kart('sira', bq, bc, [(d['ss'][0], 64, GOLD), ('Cevabı yorumlara yaz ↓', 36, WH)], y=820)
    v.kart('bonus', bc, bc + 1, [(d['cv'], 60, GOLD)], y=820, baslik='CEVAP')
    cap_txt = (f"KARELİ ZEMİN • Bölüm {no} 🟨\n\nVerilen: {d['ver']}\nKenarları uzat → 7×7 = 49 küçük kare, her dikdörtgen 3 kare.\n"
               f"{d['say'][1]} → {d['bir'][1]} → {d['ken'][1]}\nÇevre = {KZ_SONUC[no-1]} cm\n\n"
               f"Sıra sende: {d['ss'][0]} Cevabı yorumlara yaz! (Cevap: {d['cv']})" + SON_ETIKET)
    return v, cap_txt, 'Geometrik düşünme + cebirsel ifadeler/üslü sayılar: kenarları uzatıp kareli zemin; özgün Mathlemur tasarımı ve sayıları'

# ================================================================ VERİ ANALİZİ · DAİRESEL GRAFİK (Mathlemur sunsun, tema turkuaz)
TURK = '#22d3ee'
DILIM_RENK = ['#f6c945', '#ff8fab', '#7dd3fc']
import math as _m
def pasta(v, dilimler, b0, b1=None, cx=540, cy=770, R=185):
    a = 0
    for i, (ad, aci) in enumerate(dilimler):
        v.add(x=cx, y=cy, arc=[a, a + aci], r=R, fill=DILIM_RENK[i], b0=b0, d=.5 * i, b1=b1, ex=None)
        m = _m.radians(a + aci / 2); rr = R * .58
        v.add(x=cx + rr * _m.sin(m), y=cy - rr * _m.cos(m) - 20, txt=ad, s=30, c='#071a33', b0=b0, d=.5 * i + .6, b1=b1)
        v.add(x=cx + rr * _m.sin(m), y=cy - rr * _m.cos(m) + 22, txt=f'{aci}°', s=38, c='#071a33', b0=b0, d=.5 * i + .7, b1=b1)
        a += aci
    return v.items[-3 * len(dilimler)::3]

def kontrol(v, b, var):
    ad = ['Toplam', 'Biri', 'Fark']
    t = '   '.join(f'{a} {"✓" if x else "✗"}' for a, x in zip(ad, var))
    v.kart('bonus', b, b + 1, [(t, 50, WH)], y=1045, baslik='ÖNCE 3 SORU: K YAZAYIM MI?')

def satir(v, b, txt, y=1012, c=WH, b1=None, son=False):
    kw = dict(w=960, h=78, rx=24, fill='#0f3a2a', stroke=YESIL, sw=4) if son else {}
    v.add(x=540, y=y, txt=txt, s=44 if not son else 46, c=('#9dffb0' if son else c), mw=900, b0=b, b1=b1, **kw)

VERI = [
 dict(soru='Elma, armuttan 15 kişi fazla. Sınıf kaç kişi?', dil=[('Elma', 150), ('Armut', 90), ('Muz', 120)], var=(0, 0, 1),
      qs='Bir sınıfın en sevdiği meyveler dairesel grafikte. Elmayı sevenler, armudu sevenlerden on beş kişi fazla. Sınıf kaç kişi?',
      adim=[('Fark verilmiş! O zaman k yazmana gerek yok.', '✓ Fark var → k yazma'),
            ('Açı farkı: yüz elli eksi doksan, altmış derece. Bu altmış derece, on beş kişi.', '150° − 90° = 60°  ↔  15 kişi'),
            ('Altmış bölü on beş, dört. Yani her kişi dört derece.', '60° ÷ 15 = 4°  →  1 kişi'),
            ('Tam daire üç yüz altmış derece. Üç yüz altmış bölü dört, doksan kişi!', '360° ÷ 4° = 90 kişi')],
      kural=['FARK VERİLDİYSE', 'AÇI FARKI ↔ KİŞİ FARKI'], kural_s='Kural: fark verildiyse açı farkını kişi farkıyla eşleştir.',
      ss='Muzu seven kaç kişi?', sss='Sıra sende: muzu seven kaç kişi?', cv='120° ÷ 4° = 30 kişi', cvs='otuz kişi'),
 dict(soru='Sınıf 48 kişi. Her renkten kaç kişi?', dil=[('Kırmızı', 135), ('Mavi', 105), ('Yeşil', 120)], var=(1, 0, 0),
      qs='Kırk sekiz kişilik bir sınıfın en sevdiği renkler dairesel grafikte. Her rengi kaç kişi seviyor?',
      adim=[('Toplam verilmiş! k yazma, oranla dağıt.', '✓ Toplam var → k yazma'),
            ('Yüz otuz beş derece, dairenin sekizde üçü. Kırk sekizin sekizde üçü, on sekiz.', '135° = 3/8 daire → 48 · 3/8 = 18'),
            ('Yüz yirmi derece, dairenin üçte biri. Kırk sekizin üçte biri, on altı.', '120° = 1/3 daire → 48 ÷ 3 = 16'),
            ('Geriye kalan mavi: kırk sekiz eksi otuz dört, on dört kişi.', 'Mavi = 48 − 18 − 16 = 14')],
      kural=['TOPLAM VERİLDİYSE', 'DİLİM = AÇI ÷ 360 × TOPLAM'], kural_s='Kural: toplam verildiyse dilim, açı bölü üç yüz altmış çarpı toplamdır.',
      ss='Toplam 72 olsaydı Yeşil?', sss='Sıra sende: toplam yetmiş iki olsaydı yeşili kaç kişi severdi?', cv='72 ÷ 3 = 24 kişi', cvs='yirmi dört kişi'),
 dict(soru='Basketbol 14 kişi. Sınıf kaç kişi?', dil=[('Basket', 84), ('Voleybol', 126), ('Yüzme', 150)], var=(0, 1, 0),
      qs='Bir sınıfın en sevdiği sporlar dairesel grafikte. Basketbolu on dört kişi seviyor. Sınıf kaç kişi?',
      adim=[('Birinin sayısı verilmiş! k yazma, bir kişinin açısını bul.', '✓ Biri var → k yazma'),
            ('Seksen dört derece on dört kişi. Seksen dört bölü on dört, altı.', '84° ÷ 14 = 6°  →  1 kişi'),
            ('Voleybol yüz yirmi altı derece. Altıya böl: yirmi bir kişi.', '126° ÷ 6° = 21 kişi'),
            ('Bütün sınıf: üç yüz altmış bölü altı, altmış kişi!', '360° ÷ 6° = 60 kişi')],
      kural=['BİRİ VERİLDİYSE', '1 KİŞİ KAÇ DERECE? BUL'], kural_s='Kural: biri verildiyse önce bir kişinin kaç derece olduğunu bul.',
      ss='Yüzmeyi seven kaç kişi?', sss='Sıra sende: yüzmeyi seven kaç kişi?', cv='150° ÷ 6° = 25 kişi', cvs='yirmi beş kişi'),
 dict(soru='Sınıf 30 ile 40 arasında. Spor kaç kişi?', dil=[('Kitap', 80), ('Spor', 120), ('Müzik', 160)], var=(0, 0, 0),
      qs='Bir sınıfın en sevdiği etkinlikler dairesel grafikte. Sınıf mevcudu otuz ile kırk arasında. Sporu kaç kişi seviyor?',
      adim=[('Üçü de yok! İşte şimdi k yazma zamanı.', '✗ ✗ ✗ → k yaz'),
            ('Açıları sadeleştir: hepsini kırka böl. İki, üç, dört.', '80 : 120 : 160 = 2 : 3 : 4'),
            ('İki k, üç k, dört k. Toplam dokuz k.', '2k + 3k + 4k = 9k'),
            ('Dokuz k, otuz ile kırk arasında: otuz altı. k dört. Spor üç k, on iki kişi!', '9k = 36 → k = 4 → Spor = 3k = 12')],
      kural=['HİÇ BİLGİ YOKSA', 'SADELEŞTİR, k YAZ'], kural_s='Kural: hiç bilgi yoksa açıları sadeleştir ve k yaz.',
      ss='Müziği seven kaç kişi?', sss='Sıra sende: müziği seven kaç kişi?', cv='4k = 4 · 4 = 16 kişi', cvs='on altı kişi'),
 dict(soru='Sınıf 25 ile 35 arasında. En çok − en az?', dil=[('Tavşan', 72), ('Kedi', 108), ('Köpek', 180)], var=(0, 0, 0),
      qs='Bir sınıfın en sevdiği hayvanlar dairesel grafikte. Mevcut yirmi beş ile otuz beş arasında. En çok ve en az seçilen arasında kaç kişi fark var?',
      adim=[('Yine üç bilgi de yok. k yazıyoruz.', '✗ ✗ ✗ → k yaz'),
            ('Hepsini otuz altıya böl: iki, üç, beş. Toplam on k.', '72 : 108 : 180 = 2 : 3 : 5 → 10k'),
            ('On k, yirmi beş ile otuz beş arasında: otuz. k üç.', '10k = 30 → k = 3'),
            ('En çok beş k, en az iki k. Fark üç k: dokuz kişi!', '5k − 2k = 3k = 9 kişi')],
      kural=['FARK SORULDUYSA', 'k FARKINI BUL, SONRA ÇARP'], kural_s='Kural: fark sorulduysa önce k cinsinden farkı yaz.',
      ss='Köpeği seven kaç kişi?', sss='Sıra sende: köpeği seven kaç kişi?', cv='5k = 5 · 3 = 15 kişi', cvs='on beş kişi'),
 dict(soru='Tablodan grafiğe: 12, 18, 30 kişi', dil=[('Okul', 72), ('Park', 108), ('Ev', 180)], var=(1, 1, 0),
      qs='Altmış kişiye en sevdiği yer soruldu: on iki okul, on sekiz park, otuz ev. Dairesel grafiği çizelim.',
      adim=[('Toplam altmış kişi. Üç yüz altmışı altmışa böl: her kişi altı derece.', '360° ÷ 60 = 6°  →  1 kişi'),
            ('Okul on iki kişi: yetmiş iki derece.', '12 · 6° = 72°'),
            ('Park on sekiz kişi: yüz sekiz derece. Ev otuz kişi: yüz seksen derece.', '18 · 6° = 108°   30 · 6° = 180°'),
            ('Kontrol: yetmiş iki artı yüz sekiz artı yüz seksen, üç yüz altmış!', '72° + 108° + 180° = 360° ✓')],
      kural=['TOPLAM → ORANLA · BİRİ → 1 KİŞİ', 'FARK → AÇI FARKI · YOK → k YAZ'], kural_s='Özet: toplam, biri, fark; hiçbiri yoksa k yaz.',
      ss='40 kişi olsa 12 kişi kaç °?', sss='Sıra sende: kırk kişi olsaydı, on iki kişi kaç derece olurdu?', cv='360 ÷ 40 = 9° → 12 · 9° = 108°', cvs='yüz sekiz derece'),
]

def veri_video(no):
    d = VERI[no - 1]
    v = V(f'veri-{no:02d}', f'Dairesel Grafik {no}: {d["soru"]}', 'DAİRESEL GRAFİK', no); v.acc = TURK
    if no == 1:
        b0 = v.line('Merhaba, ben Matlemur! Dairesel grafikte k ne zaman yazılır? Gel birlikte öğrenelim.', 'Merhaba, ben Mathlemur! Dairesel grafikte k ne zaman yazılır?')
    else:
        p = VERI[no - 2]
        b0 = v.line(f'Merhaba, ben Matlemur! Geçen cevap: {p["cvs"]}.', f'Geçen cevap: {p["cv"]}')
    b1 = v.line(d['qs'], d['soru'])
    b2 = v.line('Önce üç soruya bak: toplam var mı, biri var mı, fark var mı?')
    bs = [v.line(sp, al) for sp, al in d['adim']]
    bk = v.line(d['kural_s'])
    bq = v.line(d['sss'])
    v.line('Cevabı yorumlara yaz. Yarın yine buluşalım!', 'Cevabı yorumlara yaz. Yarın yine buluşalım!')
    v.add(x=540, y=505, txt=d['soru'], s=40, c=TURK, mw=980, b0=b1, b1=bk)
    pasta(v, d['dil'], b1, bk)
    kontrol(v, b2, d['var'])
    for i, (sp, al) in enumerate(d['adim']):
        son = i == len(bs) - 1
        satir(v, bs[i], al, y=1085, b1=(bk if son else min(bs[i] + 2, bk)), son=son)
        if not son: v.items[-1]['mv'] = [bs[i] + 1, 540, 1005]; v.items[-1]['c'] = '#cfe3ff'
    v.kart('kural', bk, bq, [(d['kural'][0], 44, WH), (d['kural'][1], 48, YESIL)], y=1050)
    v.kart('sira', bq, bq + 1, [(d['ss'], 64, GOLD), ('Cevabı yorumlara yaz ↓', 36, WH)], y=1050)
    cap_txt = (f"DAİRESEL GRAFİK • Bölüm {no} 🥧\n\n{d['soru']}\nÖnce 3 soru: toplam var mı, biri var mı, fark var mı?\n"
               f"{d['adim'][-1][1]}\n\nKural: {tr_lower(d['kural'][0])} → {tr_lower(d['kural'][1])}\n\nSıra sende: {d['ss']} Cevabı yorumlara yaz!" + SON_ETIKET)
    return v, cap_txt, 'Veri analizi: dairesel grafikte k ne zaman yazılır; özgün Mathlemur anlatımı ve sayıları'

GENEL = {'veri': lambda: [veri_video(i) for i in range(1, 7)], 'kareli': lambda: [kareli_video(i) for i in range(1, 7)], 'atolye7': lambda: [atolye_yarisi()], 'uslu': lambda: [uslu_video(i) for i in range(1, 7)], 'asal': lambda: [asal_video(i) for i in range(1, 7)],
         'carpan': lambda: [carpan_video(i) for i in range(1, 7)],
         'usmer': lambda: [usmer_video(i) for i in range(1, 7)],
         'eksi': lambda: [eksi_video(i) for i in range(1, 7)],
         'virgul': lambda: [virgul_video(i) for i in range(1, 7)],
         'yari': lambda: [yari_video(i) for i in range(1, 7)]}

if __name__ == '__main__':
    secim = sys.argv[1:] or list(GENEL)
    for s in secim:
        for v, c, k in GENEL[s]():
            print(yaz(v, c, k))
