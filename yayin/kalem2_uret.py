#!/usr/bin/env python3
"""KALEMLİ ÇÖZÜM v2 — genel motor (Krem Defter teması + Altın Uç kalem + neon ses dalgası). Kullanıcı kararları 19 Ara 2026.
Python geometriyi hesaplar, sahneye ilkel öğeler (rect/line/path/text/ell) gönderir; JS zamanlamayı ve kalemle yazmayı yapar.
Kullanım: python3 yayin/kalem2_uret.py [1 2 ...]  → icerik/kalem-0N/ (durum taslak)"""
import os, sys, json, math
sys.path.insert(0, os.path.dirname(__file__))
import mufredat_uret as MU
import kok_uret as K
from kalem_sorular import SORULAR as S1
from kalem_cebir import SORULAR as S2
SORULAR = {i + 1: f for i, f in enumerate(S1)}; SORULAR.update(S2)
from kalem_olasilik import SORULAR as S3, YIL
SORULAR.update(S3)
R = K.R

def sahne_html(cfg):
    base = open(f'{R}/icerik/tum-av-01/sahne.html', encoding='utf-8').read()
    sc = base.index('<script>') + len('<script>')
    helpers = base[sc:base.index('// ---------- başlık')]
    masc = base[base.index('// ---------- MATLEMUR'):base.index('const six=')]
    js = open(f'{R}/yayin/kalem2.js', encoding='utf-8').read()
    head = """<!doctype html><meta charset=utf-8>
<style>@font-face{font-family:Caveat;src:url('../../kutuphane/fontlar/Caveat.ttf')}@font-face{font-family:Nunito;src:url('../../kutuphane/fontlar/Nunito.ttf')}
html,body{margin:0;width:1080px;height:1920px;background:#fbf6ea;overflow:hidden}text{font-family:Nunito,'DejaVu Sans',sans-serif;font-weight:800;white-space:pre}</style>
<svg id=s width=1080 height=1920 viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">
<defs><linearGradient id=bgG x1=0 y1=0 x2=0 y2=1><stop offset=0 stop-color="#fbf6ea"/><stop offset=1 stop-color="#f1e6cf"/></linearGradient>
<pattern id=gr width=54 height=54 patternUnits=userSpaceOnUse><path d="M54,0 H0 V54" fill=none stroke="#c9b88f" stroke-width=1 opacity=.25 /></pattern>
<radialGradient id=vg cx=.5 cy=.45 r=.75><stop offset=.6 stop-color="#000" stop-opacity=0 /><stop offset=1 stop-color="#5b4a2a" stop-opacity=.25 /></radialGradient>
<linearGradient id=dalgaG x1=0 y1=1 x2=0 y2=0><stop offset=0 stop-color="#3b82f6"/><stop offset=.6 stop-color="#06b6d4"/><stop offset=1 stop-color="#a855f7"/></linearGradient>
<linearGradient id=penGold x1=0 y1=0 x2=1 y2=1><stop offset=0 stop-color="#fde58a"/><stop offset=.5 stop-color="#f6c845"/><stop offset=1 stop-color="#b7791f"/></linearGradient>
<filter id=neon x="-100%" y="-50%" width="300%" height="200%"><feGaussianBlur stdDeviation=3 result=b /><feMerge><feMergeNode in=b /><feMergeNode in=b /><feMergeNode in=SourceGraphic /></feMerge></filter>
<filter id=glow x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation=6 result=b /><feMerge><feMergeNode in=b /><feMergeNode in=SourceGraphic /></feMerge></filter></defs>
<rect width=1080 height=1920 fill="url(#bgG)"/><rect width=1080 height=1920 fill="url(#gr)"/><rect width=1080 height=1920 fill="url(#vg)"/>
<g id=main></g></svg>
<script>window.ZARF=null;"""
    html = head + helpers + js.replace('/*CFG*/', json.dumps(cfg, ensure_ascii=False)).replace('/*MASCOT*/', masc) + 'window.seek(0);</script>'
    import importlib.util
    spec = importlib.util.spec_from_file_location('v5', f'{R}/yayin/matlemur_v5.py'); v5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v5)
    return v5.yama(html)

def uret(no):
    d = SORULAR[no]()
    b, end = MU.beats(d['L']); b = [round(x * .8, 2) for x in b]; end = round(end * .8, 2)
    cfg = {k: v for k, v in d.items() if k not in ('L', 'slug', 'baslik', 'cap')}
    cfg.update(no=no, beats=b, end=end, subs=[l.replace('Matlemur', 'Mathlemur') for l in d['L']])
    slug = f'kalem-{no:02d}'; dd = f"{R}/icerik/{slug}"; os.makedirs(dd + '/ses', exist_ok=True)
    open(dd + '/sahne.html', 'w', encoding='utf-8').write(sahne_html(cfg))
    open(dd + '/ses/metin.txt', 'w', encoding='utf-8').write('\n'.join(d['L']) + '\n')
    sfx = [{'t': round(b[d['cevap_b']] + .7, 2), 'tip': 'sparkle', 'g': .5}]
    json.dump({'sure': end, 'bpm': 120, 'sfx': sfx, 'sahne_basi': b, 'sahne_sonu': end,
               'muzik_dosya': 'kutuphane/muzik/' + K.MUZ[(no + 2) % len(K.MUZ)], 'muzik_baslangic': 6},
              open(dd + '/ses.json', 'w', encoding='utf-8'), ensure_ascii=False)
    if no >= 24:
        cap = (f"KALEMLİ ÇÖZÜM ✍️ {no - 23}/13 • LGS {YIL[no]} çıkmış soru • Olasılık\n\n{d['cap']}\n\n"
               "LGS matematik olasılık çıkmış sorular çözümü: basit olayların olasılığı, eşit olasılık, en az / en fazla soruları.\n\n"
               "Arkadaşını etiketle, o çözebilecek mi? 👇\nKaydet, LGS'de lazım olur 📌\n\nHer gün matematik için takip et 👆")
        tags = ['lgs2027', 'lgsmatematik', '8sınıfmatematik', 'olasılık', 'lgsçıkmışsorular']
        kay = f'LGS {YIL[no]} çıkmış olasılık sorusu (MEB); kullanıcı gönderdi; Kalemli Çözüm tarzı, kendi çizimimiz'
    elif no >= 10:
        cap = (f"KALEMLİ ÇÖZÜM ✍️ {no - 9}/14 • LGS Cebirsel İfadeler • Çıkmış soru tarzı\n\n{d['cap']}\n\n"
               "LGS matematik cebirsel ifadeler soru çözümü: özdeşlikler, alan ve çevre modelleri, çarpanlara ayırma.\n\n"
               "Arkadaşını etiketle, o çözebilecek mi? 👇\nKaydet, LGS'de lazım olur 📌\n\nHer gün matematik için takip et 👆")
        tags = ['lgs2027', 'lgsmatematik', '8sınıfmatematik', 'cebirselifadeler', 'lgshazırlık']
        kay = 'Kullanıcının gönderdiği LGS cebirsel ifadeler sorusu; Kalemli Çözüm tarzı, kendi çizimimiz'
    else:
        cap = (f"KALEMLİ ÇÖZÜM ✍️ {no}/9 • Veri Analizi • LGS\n\n{d['cap']}\n\n"
               "Kaydet, LGS'de lazım olur 📌\n\nHer gün matematik için takip et 👆")
        tags = ['keşfet', 'yapayzeka', 'teknoloji', 'izleöğren', 'mathlemur']
        kay = 'Kullanıcının gönderdiği LGS veri analizi sorusu; Kalemli Çözüm tarzı, kendi çizimimiz'
    pj = dd + '/post.json'; old = json.load(open(pj)) if os.path.exists(pj) else {}
    yeni = {'baslik': d['baslik'], 'tur': 'özgün', 'sure': 60, 'fps': 30, 'caption': cap,
            'hashtagler': tags, 'kaynak': kay, 'durum': 'taslak', 'ana_izgara': False, 'kayit': ['kalemli çözüm v2 taslağı']}
    if old:  # mevcut gönderi bilgilerini (onay, saat, açıklama, etiket) asla ezme
        yeni.update(old); yeni['baslik'] = d['baslik']
    json.dump(yeni, open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    return slug, len(b), end

if __name__ == '__main__':
    for n in [int(a) for a in sys.argv[1:]] or sorted(SORULAR): print(uret(n))
