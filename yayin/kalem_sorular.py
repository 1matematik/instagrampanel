"""Kalemli Çözüm v2 — 9 veri analizi sorusu (kullanıcı 19 Ara 2026). Her soru: anlatım satırları (L), soru metni (Q),
ilkel öğeler (grafikler, kalemle yazılan satırlar, kutular), şıklar. Hepsi elle hesaplandı ve doğrulandı."""
import math
INK, BLUE, BROWN, GREEN, ACC = '#1f2937', '#1d4ed8', '#b45309', '#15803d', '#ea580c'
P = dict(ink=INK, acc=ACC)
SARI, SARI2, MAVI, PEMBE, MOR, YESIL2, TURUNCU = '#fde68a', '#facc15', '#7dd3fc', '#f9a8d4', '#d8b4e2', '#a7d7c5', '#fdba74'

def T(x, y, txt, s=34, c=INK, f='u', g='ch', b0=None, d=0, b1=None, pen=False, a='middle', pop=False, mw=None, rot=None, wt=None, d1=0):
    p = dict(t='text', x=round(x, 1), y=round(y, 1), txt=txt, s=s, c=c, f=f, g=g, b0=b0, d=d, b1=b1, pen=pen, a=a, pop=pop, d1=d1)
    if mw: p['mw'] = mw
    if rot: p['rot'] = rot
    if wt: p['wt'] = wt
    return p
def RE(x, y, w, h, fill='none', stroke='none', sw=0, rx=0, g='ch', b0=None, d=0, b1=None, dash=None, draw=False, op=None):
    p = dict(t='rect', x=x, y=y, w=w, h=h, fill=fill, stroke=stroke, sw=sw, rx=rx, g=g, b0=b0, d=d, b1=b1, draw=draw)
    if dash: p['dash'] = dash
    if op is not None: p['op'] = op
    return p
def LI(x1, y1, x2, y2, c=INK, sw=3, g='ch', b0=None, d=0, b1=None, dash=None, draw=False):
    p = dict(t='line', x1=x1, y1=y1, x2=x2, y2=y2, c=c, sw=sw, g=g, b0=b0, d=d, b1=b1, draw=draw)
    if dash: p['dash'] = dash
    return p
def EL(cx, cy, rx, ry, c=GREEN, sw=6, g='w', b0=None, d=0, b1=None):
    return dict(t='ell', cx=cx, cy=cy, rx=rx, ry=ry, c=c, sw=sw, g=g, b0=b0, d=d, b1=b1)

ROW = lambda r: 990 + r * 96
def satir(b, d, txt, row, c=INK, s=62):
    return T(540, ROW(row), txt, s, c, f='h', g='w', b0=b, d=d, pen=True, mw=990)
def kutu(b, d, txt, y=1300, c=BROWN, s=56):
    return [RE(110, y - 62, 860, 92, fill='#fff7e0', stroke='#f6c945', sw=5, rx=22, g='w', b0=b, d=d, draw=True),
            T(540, y, txt, s, c, f='h', g='w', b0=b, d=d + .6, pen=True, mw=820)]

def pasta(cx, cy, r, dil, asamalar, bas=0, ad=True, ad_s=24, et_s=36, ic=.6, adlar=None):
    """dil: [(ad, açı, renk)] saat yönünde; asamalar: [(beat|None, [etiketler])]"""
    out = []; a = bas
    pt = lambda rr, th: (cx + rr * math.sin(math.radians(th)), cy - rr * math.cos(math.radians(th)))
    for i, (isim, aci, renk) in enumerate(dil):
        x0, y0 = pt(r, a); x1, y1 = pt(r, a + aci)
        out.append(dict(t='path', d=f'M{cx},{cy} L{x0:.1f},{y0:.1f} A{r},{r} 0 {1 if aci > 180 else 0} 1 {x1:.1f},{y1:.1f} Z', fill=renk, stroke=INK, sw=3, g='ch', b0=None))
        lx, ly = pt(r * ic, a + aci / 2)
        if ad: out.append(T(lx, ly - et_s * .75, isim, ad_s, '#374151'))
        for j, (b, ets) in enumerate(asamalar):
            b1 = asamalar[j + 1][0] if j + 1 < len(asamalar) else None
            out.append(T(lx, ly + 10, ets[i], et_s, INK, b0=b, b1=b1, pop=b is not None, d=.1 * i if b is not None else 0, d1=.1 * i, mw=r * .9))
        a += aci
    return out

def sutun(x0, base, w, unit, maks, gruplar, renkler, kareli=False, deger=True, ad_s=28, ad_rot=None, eksen=True, bar_oran=.7):
    """gruplar: [(ad, [değerler])], renkler: her serinin rengi. Döner: (öğeler, tepe koordinatları {(gi,si):(x,y)})"""
    out = []; tep = {}; n = len(gruplar); gw = w / n; m = len(gruplar[0][1]); bw = gw * bar_oran / m
    if kareli:
        for k in range(maks + 1): out.append(LI(x0, base - k * unit, x0 + w, base - k * unit, '#cbbf9f', 1.5))
        cols = int(round(w / unit))
        for k in range(cols + 1): out.append(LI(x0 + k * w / cols, base, x0 + k * w / cols, base - maks * unit, '#cbbf9f', 1.5))
    if eksen:
        out.append(LI(x0, base, x0 + w + 10, base, INK, 4)); out.append(LI(x0, base, x0, base - maks * unit - 20, INK, 4))
    for gi, (ad, vals) in enumerate(gruplar):
        gx = x0 + gi * gw + gw * (1 - bar_oran) / 2
        for si, v in enumerate(vals):
            x = gx + si * bw; renk = renkler[si] if len(renkler) == m else renkler[gi]
            out.append(RE(round(x, 1), base - v * unit, round(bw, 1), v * unit, fill=renk, stroke=INK, sw=3))
            tep[(gi, si)] = (x + bw / 2, base - v * unit)
            if deger: out.append(T(x + bw / 2, base - v * unit - 10, str(v), 28, INK))
        cx = x0 + gi * gw + gw / 2
        out.append(T(cx, base + 34, ad, ad_s, '#374151', rot=ad_rot))
    return out, tep

def tablo(x, y, colw, rowh, satirlar, b_bas=None):
    out = []; W = sum(colw)
    for i, row in enumerate(satirlar):
        yy = y + i * rowh
        out.append(RE(x, yy, W, rowh, fill='#e0f2fe' if i == 0 else '#ffffff', stroke='#38bdf8', sw=3))
        cx = x
        for j, cell in enumerate(row):
            if j: out.append(LI(cx, yy, cx, yy + rowh, '#38bdf8', 3))
            out.append(T(cx + colw[j] / 2, yy + rowh / 2 + 11, cell, 30 if i else 26, INK))
            cx += colw[j]
    return out

def baslik(x, y, txt, s=26): return T(x, y, txt, s, '#6b7280')

def kur(L, Q, serit, adimlar, prims, opts, dogru, cevap_b, ozet_b, ozet, slogan, temizle, fazB=3, kutu_b=None, qS=36, qLH=60, etiket='VERİ ANALİZİ • LGS', baslik_='', cap=''):
    par = sum(1 for q in Q if q.startswith('¶')) - 1
    cardH = 76 + len(Q) * qLH + 22 * max(0, par)
    dyA = 140 + cardH + 40 - 330
    mk = [[0, 1], [cevap_b, len(L)]] + ([[kutu_b, kutu_b + 1]] if kutu_b is not None else [])
    return dict(L=L, Q=Q, serit=serit, adimlar=adimlar, prims=prims, opts=opts, dogru=dogru, cevap_b=cevap_b,
                ozet=dict(b=ozet_b, satirlar=ozet), slogan=slogan, temizle=temizle, fazB=fazB, P=P, cardH=cardH, dyA=dyA,
                qS=qS, qLH=qLH, etiket=etiket, maskot=mk, baslik=baslik_, cap=cap)

# =========================================================================== 1 · Yumurta kolileri
def s1():
    L = ["Merhaba, ben Matlemur! İşte MEB tarzı bir grafik sorusu.",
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
         "Unutma: sadeleştir, en küçük k'yı bul, kolile!"]
    Q = ["¶Bir çiftlikte 1 günde üretilen yumurtalar küçük, orta",
         "ve büyük boy olarak ayrılıyor; dağılım daire grafiğinde.",
         "Küçükler {1|30'lu (S)}, ortalar {1|25'li (M)}, büyükler {1|20'li (L)}",
         "kolilere {1|eksiksiz} konuyor. Bazı koliler zarar görüp imha",
         "ediliyor; {2|kalan sağlam koliler} sütun grafiğinde.",
         "¶İmha edilen koli sayısı {2|en az} kaçtır?"]
    pr = pasta(290, 590, 225, [('Orta', 180, '#93c5fd'), ('Büyük', 108, SARI2), ('Küçük', 72, SARI)],
               [(None, ['180°', '108°', '72°']), (5, ['5k', '3k', '2k']), (10, ['300', '180', '120'])], et_s=44)
    s, tep = sutun(600, 810, 420, 34, 12, [('S', [3]), ('M', [10]), ('L', [8])], [SARI, '#93c5fd', SARI2], bar_oran=.72)
    pr += s
    for i, (top, fark) in enumerate([(4, '−1'), (12, '−2'), (9, '−1')]):
        x, _ = tep[(i, 0)]; bw = 420 / 3 * .72
        pr += [RE(round(x - bw / 2, 1), 810 - top * 34, round(bw, 1), top * 34, stroke=GREEN, sw=4, dash='10 8', b0=13, d=.2 * i),
               T(x, 810 - top * 34 - 10, str(top), 28, GREEN, b0=13, d=.2 * i),
               T(x, 810 - top * 34 - 46, fark, 44, GREEN, f='h', b0=13, d=.8 + .5 * i, pen=True)]
    pr += [satir(3, 1.6, '72° : 180° : 108°', 0), satir(4, .2, '÷ 36   →   2 : 5 : 3', 1, BLUE), satir(5, .3, 'Küçük 2k · Orta 5k · Büyük 3k', 2, BROWN),
           satir(6, 1.2, "2k = 30'un katı  →  k: 15'in katı", 0), satir(7, .1, "5k = 25'in katı  →  k: 5'in katı", 1, BLUE),
           satir(8, .1, "3k = 20'nin katı  →  k: 20'nin katı", 2, BROWN)]
    pr += kutu(9, .2, 'EKOK(15, 5, 20) = 60', 1330)
    pr += [T(540, 1430, 'k = 60', 64, INK, f='h', g='w', b0=9, d=1.5), EL(540, 1410, 150, 58, BROWN, b0=9, d=1.7)]
    pr += [satir(10, 1.3, 'Küçük: 2·60 = 120 → 120 ÷ 30 = 4 koli', 0), satir(11, .1, 'Orta: 5·60 = 300 → 300 ÷ 25 = 12 koli', 1, BLUE),
           satir(12, .1, 'Büyük: 3·60 = 180 → 180 ÷ 20 = 9 koli', 2, BROWN),
           satir(13, .6, 'S:  4 − 3 = 1', 0), satir(13, 1.6, 'M:  12 − 10 = 2', 1, BLUE), satir(13, 2.6, 'L:  9 − 8 = 1', 2, BROWN),
           satir(14, .1, '1 + 2 + 1 = 4 koli imha', 3, GREEN)]
    return kur(L, Q, "S: 30'lu · M: 25'li · L: 20'li · imha EN AZ?",
               {3: '1. Adım • SADELEŞTİR', 6: "2. Adım • k'yı BUL", 10: '3. Adım • KOLİLE', 13: '4. Adım • FARKI AL'},
               pr, ['3', '4', '5', '6'], 1, 14, 15, ['Açıları sadeleştir', "En küçük k'yı bul (EKOK)", 'Kolile ve farkı al'],
               "Sadeleştir · k'yı bul · kolile!", [6, 10, 13], kutu_b=9, baslik_='Kalemli Çözüm 1: Yumurta kolileri',
               cap="Yumurta kolileri: 72:180:108 = 2:5:3 → k = EKOK(15, 5, 20) = 60 → 4, 12, 9 koli → imha 1 + 2 + 1 = 4\nCevap: B")

# =========================================================================== 2 · Tren vagonları
def s2():
    L = ["Merhaba, ben Matlemur! Tren sorusu: iki grafik, bir eşitlik.",
         "Birinci istasyonda kadın ve erkekler kareli zeminde, ikinci istasyonda kadınlar daire grafiğinde.",
         "İki istasyonda kadın sayısı eşit. Birinci istasyondaki erkek sayısı en az kaçtır?",
         "Birinci adım: kareleri say. Kadınlar üç, dört, altı, iki: on beş kare.",
         "Erkekler beş, üç, altı, üç: on yedi kare.",
         "İkinci adım: daireyi oku. A doksan, B ve D yetmişer, C yüz otuz derece.",
         "Hepsini ona böl: dokuz, yedi, on üç, yedi. Toplam otuz altı parça.",
         "Üçüncü adım: eşitle! Kadınlar hem on beş karenin, hem otuz altı parçanın katı.",
         "On beş ile otuz altının EKOK'u yüz seksen. Bir kare on iki kişi.",
         "Dördüncü adım: erkekler on yedi kare. On yedi çarpı on iki, iki yüz dört.",
         "En az iki yüz dört erkek yolcu. Cevap A!",
         "Unutma: kareleri say, açıları parçala, EKOK ile eşitle!"]
    Q = ["¶Bir trende A, B, C, D vagonları var. {1|I. istasyonda} kadın ve erkek",
         "yolcuların vagonlara dağılımı {1|kareli zeminde} (Grafik 1),",
         "{1|II. istasyonda} kadın yolcuların dağılımı daire grafiğinde (Grafik 2).",
         "¶İki istasyonda {2|toplam kadın sayısı eşit} olduğuna göre,",
         "I. istasyondaki {2|toplam erkek} yolcu sayısı {2|en az} kaçtır?"]
    s, tep = sutun(70, 800, 450, 40, 7, [('A', [3, 5]), ('B', [4, 3]), ('C', [6, 6]), ('D', [2, 3])], [SARI, MAVI], kareli=True, deger=False, bar_oran=.7)
    pr = s + [RE(80, 330, 26, 26, fill=SARI, stroke=INK, sw=2), T(116, 352, 'Kadın', 24, INK, a='start'),
              RE(220, 330, 26, 26, fill=MAVI, stroke=INK, sw=2), T(256, 352, 'Erkek', 24, INK, a='start'), baslik(295, 395, 'Grafik 1 · I. istasyon')]
    for gi, v in enumerate([3, 4, 6, 2]):
        x, y = tep[(gi, 0)]; pr.append(T(x, y - 10, str(v), 34, BROWN, f='h', b0=3, d=.9 + .35 * gi, pen=True))
    for gi, v in enumerate([5, 3, 6, 3]):
        x, y = tep[(gi, 1)]; pr.append(T(x, y - 10, str(v), 34, BLUE, f='h', b0=4, d=.5 + .35 * gi, pen=True))
    pr += pasta(805, 600, 200, [('B', 70, SARI), ('C', 130, '#fef3c7'), ('D', 70, SARI), ('A', 90, '#fef3c7')],
                [(None, ['70°', '?', '70°', '90°']), (5, ['70°', '130°', '70°', '90°']), (6, ['7', '13', '7', '9'])], et_s=38)
    pr.append(baslik(805, 375, 'Grafik 2 · II. istasyon kadın'))
    pr += [satir(3, 1.8, 'Kadın: 3 + 4 + 6 + 2 = 15 kare', 0, BROWN), satir(4, 1.8, 'Erkek: 5 + 3 + 6 + 3 = 17 kare', 1, BLUE),
           satir(5, 1.2, 'C = 360° − 90° − 70° − 70° = 130°', 0), satir(6, .9, '90 : 70 : 130 : 70 = 9 : 7 : 13 : 7', 1, BLUE),
           satir(6, 2.4, 'Toplam 36 parça', 2, BROWN),
           satir(7, 1.0, 'Kadın = 15 kare = 36 parça', 0)]
    pr += kutu(8, .2, 'EKOK(15, 36) = 180', 1190)
    pr += [satir(8, 2.2, '1 kare = 180 ÷ 15 = 12 kişi', 3, BROWN), satir(9, 1.4, 'Erkek = 17 · 12 = 204', 0, GREEN)]
    return kur(L, Q, 'Kadın I = Kadın II · erkek EN AZ?', {3: '1. Adım • KARELERİ SAY', 5: '2. Adım • DAİREYİ OKU', 7: '3. Adım • EŞİTLE', 9: '4. Adım • ERKEKLER'},
               pr, ['204', '170', '153', '136'], 0, 10, 11, ['Kareleri say (15 ve 17)', 'Açıları parçala (36 parça)', 'EKOK ile eşitle, erkekleri bul'],
               'Say · parçala · eşitle!', [5, 7, 9], kutu_b=8, baslik_='Kalemli Çözüm 2: Tren vagonları',
               cap="Tren: kadın 15 kare, erkek 17 kare; II. istasyon 9:7:13:7 = 36 parça\nEKOK(15, 36) = 180 → 1 kare = 12 → erkek 17 · 12 = 204\nCevap: A")

# =========================================================================== 3 · Mağaza taksitleri
def s3():
    L = ["Merhaba, ben Matlemur! Taksit sorusu: daire ve sütun birlikte.",
         "Daire grafiğinde A ve B mağazası, kareli zeminde A'nın üç taksiti var.",
         "B'ye bin sekiz yüz lira ödenmiş. A'nın birinci taksiti kaç lira?",
         "Birinci adım: açılar. B yüz yirmi derece, A iki yüz kırk derece.",
         "A, B'nin iki katı. Yani A'ya üç bin altı yüz lira.",
         "İkinci adım: kareleri say. Taksitler üç, dört, beş kare: toplam on iki kare.",
         "On iki kare üç bin altı yüz lira. Bir kare üç yüz lira.",
         "Birinci taksit üç kare: dokuz yüz lira. Cevap D!",
         "Unutma: açıdan tutara, tutardan kareye geç!"]
    Q = ["¶Bir müşterinin A ve B mağazalarına ödeyeceği {1|toplam tutarın}",
         "dağılımı daire grafiğinde; A'ya ödeyeceği {1|taksitler} kareli",
         "zeminde sütun grafiğinde. Müşteri {2|B'ye 1800 TL} ödemiştir.",
         "¶Buna göre A mağazasına ödeyeceği {2|1. taksit} kaç liradır?"]
    pr = pasta(280, 600, 215, [('A', 240, MAVI), ('B', 120, SARI)], [(None, ['?', '120°']), (3, ['240°', '120°']), (4, ['3600 TL', '1800 TL'])], bas=240, et_s=40)
    s, tep = sutun(600, 800, 420, 40, 6, [('1. taksit', [3]), ('2. taksit', [4]), ('3. taksit', [5])], [MOR], kareli=True, deger=False, ad_s=22, bar_oran=.5)
    pr += s + [baslik(810, 345, 'A mağazası taksitleri')]
    for gi, v in enumerate([3, 4, 5]):
        x, y = tep[(gi, 0)]; pr.append(T(x, y - 10, f'{v} kare', 30, BROWN, f='h', b0=5, d=.8 + .5 * gi, pen=True))
    pr += [satir(3, 1.4, 'A = 360° − 120° = 240°', 0), satir(4, .4, '240° = 2 · 120°  →  A = 2 · 1800 = 3600 TL', 1, BLUE),
           satir(5, 2.4, '3 + 4 + 5 = 12 kare', 0, BROWN)]
    pr += kutu(6, .2, '12 kare = 3600 TL → 1 kare = 300 TL', 1190, s=50)
    pr += [satir(7, .3, '1. taksit = 3 · 300 = 900 TL', 3, GREEN)]
    return kur(L, Q, 'B = 1800 TL · A\'nın 1. taksiti?', {3: '1. Adım • AÇIDAN TUTARA', 5: '2. Adım • KARELERİ SAY'},
               pr, ['450', '600', '750', '900'], 3, 7, 8, ['Açıları karşılaştır (A = 2B)', 'Kareleri say (12 kare)', '1 kareyi bul, taksite çarp'],
               'Açı · kare · taksit!', [5], kutu_b=6, baslik_='Kalemli Çözüm 3: Mağaza taksitleri',
               cap="Taksit: A 240°, B 120° → A = 2 · 1800 = 3600 TL\n3 + 4 + 5 = 12 kare → 1 kare 300 TL → 1. taksit 900 TL\nCevap: D")

# =========================================================================== 4 · Elektrikli otomobil anketi
def s4():
    L = ["Merhaba, ben Matlemur! İki daire grafiği, üç ipucu.",
         "Kadınlar yüz altmış derece. Cevaplarda ekonomiklik yüz altmış, konfor seksen derece.",
         "Konforu seçen kadınlar altmış kişi. Ankete toplam kaç kişi katıldı?",
         "Birinci adım: açıları parçala. Kırk derece bir parça: kadın dört, erkek beş parça.",
         "Ekonomiklik dört parça, konfor iki, sağlamlık üç parça. Toplam dokuz.",
         "İkinci adım: ipuçları. Ekonomiklikte erkek kadının üç katı: kadın bir, erkek üç parça.",
         "Sağlamlıkta eşitler: kadın bir buçuk, erkek bir buçuk parça.",
         "Kadınlar dört parça. Konfordaki kadınlar: dört eksi iki buçuk, bir buçuk parça.",
         "Bir buçuk parça altmış kişi. Bir parça kırk kişi.",
         "Toplam dokuz parça: dokuz çarpı kırk, üç yüz altmış! Cevap C.",
         "Unutma: açıları parçaya çevir, ipuçlarını parçalara dağıt!"]
    Q = ["¶Bir firma elektrikli otomobil anketi yapıyor. Katılanların",
         "{1|cinsiyetleri} ve {1|cevapları} iki daire grafiğinde.",
         "• Ekonomiklikte {2|erkekler, kadınların 3 katı}.",
         "• Sağlamlıkta {2|erkekler ve kadınlar eşit}.",
         "• Konforu seçen {2|kadınlar 60 kişi}.",
         "¶Ankete katılanların {2|toplam sayısı} kaçtır?"]
    pr = pasta(265, 600, 195, [('Kadın', 160, PEMBE), ('Erkek', 200, MAVI)], [(None, ['160°', '?']), (3, ['4 parça', '5 parça'])], bas=200, et_s=34)
    pr += pasta(810, 600, 195, [('Ekonomiklik', 160, SARI), ('Konfor', 80, '#c7d2fe'), ('Sağlamlık', 120, YESIL2)],
                [(None, ['160°', '80°', '?']), (4, ['4 parça', '2', '3 parça'])], bas=265, et_s=32, ad_s=20)
    pr += [baslik(265, 375, 'Cinsiyet'), baslik(810, 375, 'Cevaplar')]
    pr += [satir(3, 2.4, '360° ÷ 40° = 9 parça', 0), satir(4, 1.4, 'Ekon 4 · Konfor 2 · Sağlam 3', 1, BLUE),
           satir(5, 1.6, 'Ekon:  K 1 + E 3 = 4', 0, BROWN), satir(6, .8, 'Sağlam:  K 1,5 + E 1,5 = 3', 1, BLUE),
           satir(7, 1.4, 'Konfor K = 4 − 1 − 1,5 = 1,5 parça', 2)]
    pr += kutu(8, .2, '1,5 parça = 60 → 1 parça = 40', 1300)
    pr += [satir(9, .4, 'Toplam = 9 · 40 = 360 kişi', 0, GREEN)]
    return kur(L, Q, 'Kadın 160° · Ekon 160° · Konfor 80° · konfor kadın 60', {3: '1. Adım • PARÇALA', 5: '2. Adım • İPUÇLARINI DAĞIT', 8: '3. Adım • 1 PARÇA'},
               pr, ['540', '450', '360', '300'], 2, 9, 10, ['40° = 1 parça (toplam 9)', 'İpuçlarını parçalara dağıt', '1 parçayı bul, 9 ile çarp'],
               'Parça · ipucu · toplam!', [5, 9], kutu_b=8, baslik_='Kalemli Çözüm 4: Otomobil anketi',
               cap="Anket: 40° = 1 parça → toplam 9 parça; kadın 4, erkek 5\nEkon K1 E3, Sağlam K1,5 E1,5 → Konfor K 1,5 parça = 60 → 1 parça 40\nToplam 9 · 40 = 360\nCevap: C")

# =========================================================================== 5 · Televizyon satışları
def s5():
    L = ["Merhaba, ben Matlemur! İki yıl, iki daire grafiği.",
         "İki bin on dokuzda L doksan, M yüz yirmi derece. İki bin yirmide K ve L doksanar, M yüz seksen.",
         "L yirmi beş azalmış, M kırk artmış. İki bin on dokuzda K kaç tane?",
         "Birinci adım: iki bin on dokuzu parçala. Otuz derece bir parça.",
         "L üç parça, M dört parça, K beş parça.",
         "İki bin yirmide L çeyrek, M yarım. Yani M, L'nin iki katı.",
         "İkinci adım: bir parça x olsun. L üç x, M dört x, K beş x.",
         "İki bin yirmide L üç x eksi yirmi beş, M dört x artı kırk.",
         "M, L'nin iki katı: dört x artı kırk, iki çarpı üç x eksi yirmi beş.",
         "Dört x artı kırk, altı x eksi elli. İki x doksan, x kırk beş.",
         "K beş x: beş çarpı kırk beş, iki yüz yirmi beş! Cevap C.",
         "Unutma: parça yaz, iki yılı bir denklemle bağla!"]
    Q = ["¶Bir mağazada {1|2019} ve {1|2020} yıllarında satılan K, L, M",
         "marka televizyonların dağılımı daire grafiklerinde.",
         "2020'de {2|L, 25 azalmış}; {2|M, 40 artmış}.",
         "¶Buna göre {2|2019'da satılan K} sayısı kaçtır?"]
    pr = pasta(265, 600, 195, [('L', 90, '#ffffff'), ('M', 120, SARI2), ('K', 150, MAVI)],
               [(None, ['90°', '120°', '?']), (3, ['90°', '120°', '150°']), (4, ['3 parça', '4 parça', '5 parça']), (6, ['3x', '4x', '5x'])], et_s=34)
    pr += pasta(810, 600, 195, [('L', 90, '#ffffff'), ('M', 180, SARI2), ('K', 90, MAVI)],
                [(None, ['90°', '180°', '90°']), (5, ['çeyrek', 'yarım', 'çeyrek']), (7, ['3x−25', '4x+40', '?'])], et_s=32)
    pr += [baslik(265, 375, '2019', 32), baslik(810, 375, '2020', 32)]
    pr += [satir(3, 1.6, '360° ÷ 30° = 12 parça', 0), satir(4, .3, 'L 3 · M 4 · K 5 parça', 1, BLUE),
           satir(5, .6, '2020: M = 2 · L', 2, BROWN),
           satir(6, 1.0, '2019:  L = 3x,  M = 4x,  K = 5x', 0), satir(7, .5, '2020:  L = 3x − 25,  M = 4x + 40', 1, BLUE),
           satir(8, .8, '4x + 40 = 2(3x − 25)', 2, BROWN)]
    pr += kutu(9, .2, '4x + 40 = 6x − 50  →  x = 45', 1300)
    pr += [satir(10, .5, 'K = 5x = 5 · 45 = 225', 0, GREEN)]
    return kur(L, Q, 'L −25 · M +40 · 2019\'da K?', {3: '1. Adım • PARÇALA', 6: '2. Adım • DENKLEM KUR'},
               pr, ['250', '240', '225', '210'], 2, 10, 11, ['30° = 1 parça: 3x, 4x, 5x', '2020: M = 2 · L', 'Denklemi çöz, K = 5x'],
               'Parça · denklem · sonuç!', [6, 10], kutu_b=9, baslik_='Kalemli Çözüm 5: Televizyon satışları',
               cap="TV: 2019'da L 3x, M 4x, K 5x; 2020'de M = 2L\n4x + 40 = 2(3x − 25) → x = 45 → K = 225\nCevap: C")

# =========================================================================== 6 · Stadyum biletleri
def s6():
    L = ["Merhaba, ben Matlemur! Bilet sorusu: tablo ve daire grafiği.",
         "Biletlerin yüzde sekseni satılmış. Satılmayanların dağılımı grafikte.",
         "Satılmayan biletlerin ücreti on beş bin lira. Satışa kaç bilet çıktı?",
         "Birinci adım: A'nın açısı. Üç yüz altmış eksi diğerleri, otuz derece.",
         "Otuz derece bir parça: A bir, B iki, C dört, D beş. Toplam on iki parça.",
         "İkinci adım: ücretle çarp. A ve B yirmi lira, C ve D on lira.",
         "Bir parça x bilet: yirmi çarpı üç x, artı on çarpı dokuz x.",
         "Yüz elli x, on beş bin lira. x yüz.",
         "Satılmayan bilet on iki x: bin iki yüz.",
         "Üçüncü adım: satılmayanlar yüzde yirmi. Yüzde yirmi bin iki yüz ise, tamamı altı bin! Cevap B.",
         "Unutma: açıları parçala, fiyatla çarp, yüzdeyi tamamla!"]
    Q = ["¶Bir maçın biletlerinin {1|%80'i satılmış}. Blok ücretleri",
         "tabloda, {1|satılmayan} biletlerin bloklara dağılımı",
         "daire grafiğinde. {2|Satılmayanların ücreti 15 000 TL}.",
         "¶Satışa çıkarılan {2|toplam bilet} sayısı kaçtır?"]
    pr = tablo(60, 370, [150, 250], 74, [['Blok', 'Bilet ücreti'], ['A', '20 TL'], ['B', '20 TL'], ['C', '10 TL'], ['D', '10 TL']])
    pr += pasta(800, 600, 205, [('C', 120, MAVI), ('B', 60, SARI2), ('A', 30, SARI), ('D', 150, '#bae6fd')],
                [(None, ['120°', '60°', '?', '150°']), (3, ['120°', '60°', '30°', '150°']), (4, ['4', '2', '1', '5']), (6, ['4x', '2x', 'x', '5x'])], bas=290, et_s=34)
    pr.append(baslik(800, 370, 'Satılmayan biletler'))
    pr += [satir(3, 1.6, 'A = 360 − 120 − 60 − 150 = 30°', 0), satir(4, .6, 'A 1 · B 2 · C 4 · D 5 = 12 parça', 1, BLUE),
           satir(6, .8, '20 · 3x + 10 · 9x', 0), satir(7, .2, '= 150x = 15 000  →  x = 100', 1, BLUE),
           satir(8, .3, 'Satılmayan = 12x = 1200', 2, BROWN)]
    pr += kutu(9, 1.2, '%20 = 1200  →  %100 = 6000', 1300)
    return kur(L, Q, '%80 satıldı · satılmayan 15 000 TL', {3: '1. Adım • PARÇALA', 5: '2. Adım • ÜCRETLE ÇARP', 9: '3. Adım • YÜZDEYİ TAMAMLA'},
               pr, ['5000', '6000', '7200', '8400'], 1, 9, 10, ['30° = 1 parça (12 parça)', 'Ücretle çarp: 150x = 15 000', '%20 → %100'],
               'Parça · ücret · yüzde!', [6, 9], kutu_b=9, baslik_='Kalemli Çözüm 6: Stadyum biletleri',
               cap="Bilet: A 30° → A1 B2 C4 D5 = 12 parça\n20·3x + 10·9x = 150x = 15 000 → x = 100 → satılmayan 1200\n%20 = 1200 → %100 = 6000\nCevap: B")

# =========================================================================== 7 · Lokantada tuz
def s7():
    L = ["Merhaba, ben Matlemur! Lokanta sorusu: tuz ve porsiyon.",
         "Altmış gram tuz, altı yemeğe daire grafiğindeki gibi dağılmış.",
         "Bir müşteri üç farklı yemekten birer porsiyon yiyip beş gram tuz almış. Hangileri?",
         "Birinci adım: açıyı grama çevir. Üç yüz altmış derece altmış gram: altı derece bir gram.",
         "Köfte on beş, çorba on iki, pilav sekiz, musakka on, makarna altı, fasulye dokuz gram.",
         "İkinci adım: porsiyona böl.",
         "Çorba ve makarna bir virgül iki, pilav iki, musakka iki buçuk, fasulye ve köfte bir buçuk gram.",
         "Üçüncü adım: şıkları dene. Pilav iki, fasulye bir buçuk, köfte bir buçuk: tam beş!",
         "Diğer şıklar beş etmiyor. Cevap D!",
         "Unutma: açıdan grama, gramdan porsiyona!"]
    Q = ["¶Bir lokantada yemeklerin {1|porsiyon sayıları} sütun grafiğinde,",
         "{1|60 g tuzun} yemeklere dağılımı daire grafiğinde. Bir yemeğin",
         "her porsiyonunda {1|eşit tuz} var. Bir müşteri {2|üç farklı yemekten}",
         "{2|birer porsiyon} yiyip {2|5 g tuz} tüketmiş.",
         "¶Müşterinin yediği yemekler hangisidir?"]
    ad = ['Çorba', 'Pilav', 'Musakka', 'Makarna', 'Fasulye', 'Köfte']; renk = ['#bcd6c8', '#c4c0e8', '#f9c6dc', '#bfe6f6', '#d8b896', '#fdb072']
    s, tep = sutun(60, 800, 470, 30, 10, [(a, [v]) for a, v in zip(ad, [10, 4, 4, 5, 6, 10])], renk, ad_s=19, ad_rot=-28, bar_oran=.66)
    pr = s + [baslik(295, 450, 'Porsiyon sayıları')]
    pr += pasta(815, 600, 200, [('Köfte', 90, renk[5]), ('Çorba', 72, renk[0]), ('Pilav', 48, renk[1]), ('Musakka', 60, renk[2]), ('Makarna', 36, renk[3]), ('Fasulye', 54, renk[4])],
                [(None, ['90°', '72°', '48°', '60°', '36°', '54°']), (4, ['15 g', '12 g', '8 g', '10 g', '6 g', '9 g']), (6, ['1,5', '1,2', '2', '2,5', '1,2', '1,5'])],
                ad_s=18, et_s=28, ic=.64)
    pr.append(baslik(815, 375, '60 g tuz'))
    pr += [satir(3, 2.4, '360° = 60 g  →  6° = 1 g', 0), satir(5, .3, 'Porsiyon başına tuz = gram ÷ porsiyon', 0, BROWN),
           satir(6, .6, 'Çorba 1,2 · Pilav 2 · Musakka 2,5', 1, BLUE), satir(6, 2.6, 'Makarna 1,2 · Fasulye 1,5 · Köfte 1,5', 2, BLUE),
           satir(7, 1.4, 'Pilav + Fasulye + Köfte', 0), satir(7, 3.0, '2 + 1,5 + 1,5 = 5 g ✓', 1, GREEN)]
    return kur(L, Q, '60 g tuz · 3 yemek · 5 g', {3: '1. Adım • AÇIDAN GRAMA', 5: '2. Adım • PORSİYONA BÖL', 7: '3. Adım • ŞIKLARI DENE'},
               pr, ['Çorba – Pilav – Musakka', 'Pilav – Musakka – Köfte', 'Çorba – Musakka – Makarna', 'Pilav – Taze Fasulye – Köfte'], 3, 8, 9,
               ['6° = 1 g tuz', 'Porsiyon başına tuzu bul', 'Toplamı 5 olanı seç'], 'Açı · gram · porsiyon!', [5, 7],
               baslik_='Kalemli Çözüm 7: Lokantada tuz',
               cap="Tuz: 6° = 1 g → köfte 15, çorba 12, pilav 8, musakka 10, makarna 6, fasulye 9 g\nPorsiyon başına: pilav 2 + fasulye 1,5 + köfte 1,5 = 5 g\nCevap: D")

# =========================================================================== 8 · Ordu gezisi
def s8():
    L = ["Merhaba, ben Matlemur! Beş grafikli dev soru, sakin ol!",
         "Sütun grafiğinde yerler: Yason otuz, Ulugöl on beş, Kaya on, Boztepe beş öğrenci.",
         "Kız ve erkek dağılımları daire grafiklerinde. Boztepe'ye giden erkek kaç?",
         "Birinci adım: toplam altmış öğrenci. Kızlar yüz elli derece: yirmi beş kız.",
         "İkinci adım: yerlerdeki kızlar. Yason'da yüz kırk dört derece: on iki kız.",
         "Ulugöl'de iki yüz on altı derece: dokuz kız. Kaya'da yüz sekiz derece: üç kız.",
         "Üç yerde toplam yirmi dört kız. Boztepe'ye bir kız kalır.",
         "Boztepe beş öğrenci: beş eksi bir, dört erkek! Cevap D.",
         "Unutma: toplamdan kızları bul, kalanı Boztepe'ye ver!"]
    Q = ["¶Ordu gezisi anketinde {1|her öğrenci tek tercih} yapmış.",
         "Yerlere göre öğrenci sayıları sütun grafiğinde; {1|kız-erkek}",
         "dağılımları ise daire grafiklerinde (genel, Yason Burnu,",
         "Ulugöl ve Kaya Mezarları).",
         "¶{2|Boztepe'yi} ziyaret etmek isteyen {2|erkek} öğrenci kaçtır?"]
    s, tep = sutun(70, 620, 420, 9, 30, [('Yason', [30]), ('Ulugöl', [15]), ('Kaya', [10]), ('Boztepe', [5])], ['#fca5a5', '#fde047', '#c4b5fd', '#34d399'], ad_s=22, bar_oran=.6)
    pr = s + [baslik(280, 340, 'Öğrenci sayıları')]
    pr += pasta(810, 470, 140, [('Kız', 150, PEMBE), ('Erkek', 210, MAVI)], [(None, ['150°', '?']), (3, ['25', '35'])], bas=105, et_s=34, ad_s=20)
    pr.append(baslik(810, 312, 'Genel'))
    for (cx, isim, kiz, bas, et, b) in [(190, 'Yason', 144, 108, ['12', '18'], 4), (540, 'Ulugöl', 216, 72, ['9', '6'], 5), (890, 'Kaya', 108, 126, ['3', '7'], 5)]:
        pr += pasta(cx, 785, 88, [('Kız', kiz, PEMBE), ('Erkek', 360 - kiz, MAVI)], [(None, [f'{kiz}°', '']), (b, et)], bas=bas, et_s=26, ad_s=16, ic=.55)
        pr.append(baslik(cx, 680, isim, 22))
    pr += [satir(3, 2.0, '60 · 150/360 = 25 kız', 0), satir(4, 1.4, 'Yason: 30 · 144/360 = 12', 1, BLUE),
           satir(5, 1.0, 'Ulugöl: 9  ·  Kaya: 3', 2, BLUE)]
    pr += kutu(6, .3, 'Boztepe kız = 25 − 24 = 1', 1300)
    pr += [satir(7, .3, 'Boztepe erkek = 5 − 1 = 4', 0, GREEN)]
    return kur(L, Q, 'Toplam 60 · Boztepe 5 · erkek?', {3: '1. Adım • TOPLAM KIZ', 4: '2. Adım • YERLERDEKİ KIZLAR', 7: '3. Adım • BOZTEPE'},
               pr, ['1', '2', '3', '4'], 3, 7, 8, ['Toplam kızı bul (25)', 'Yerlerdeki kızları çıkar (24)', 'Kalanı Boztepe\'ye ver'],
               'Toplam · çıkar · kalan!', [7], kutu_b=6, baslik_='Kalemli Çözüm 8: Ordu gezisi',
               cap="Ordu gezisi: 60 öğrencinin 150/360'ı = 25 kız\nYason 12, Ulugöl 9, Kaya 3 kız → Boztepe 1 kız → 4 erkek\nCevap: D")

# =========================================================================== 9 · Yayın akışı
def s9():
    L = ["Merhaba, ben Matlemur! Yirmi dört saatlik yayın akışı sorusu.",
         "Daire grafiğinde on program sırayla dizilmiş, ilk program sabah sekizde başlıyor.",
         "Altıncı program Ata Sporlarımız hangi saatte yayında?",
         "Birinci adım: yirmi dört saat, üç yüz altmış derece. Bir saat on beş derece.",
         "İkinci adım: açıları saate çevir. Birinci program otuz derece, yani iki saat. İkinci program on beş derece, yani bir saat.",
         "Üçüncüsü kırk beş derece, üç saat. Dördüncüsü bir saat. Beşincisi altmış derece, dört saat.",
         "Üçüncü adım: saatleri ekle. Sekiz, on, on bir, on dört, on beş, on dokuz.",
         "Altıncı program on dokuzda başlar, on beş derece yani bir saat sürer.",
         "On dokuz ile yirmi arası. Cevap A!",
         "Unutma: on beş derece bir saattir!"]
    Q = ["¶Bir kanalda {1|24 saat} boyunca yayımlanacak programların",
         "sürelerine göre dağılımı ve {1|yayın sırası} daire grafiğinde.",
         "{1|1. program saat 08.00'de} başlıyor.",
         "¶{2|6. program} (Ata Sporlarımız) {2|hangi saatte} yayında?"]
    aci = [30, 15, 45, 15, 60, 15, 60, 30, 45, 45]; renk = ['#fef3c7', '#ffffff'] * 5
    saat = [f'{a // 15}s' for a in aci]
    dil = [(str(i + 1), a, renk[i]) for i, a in enumerate(aci)]
    pr = pasta(290, 600, 225, dil, [(None, [f'{a}°' for a in aci]), (4, saat)], et_s=26, ad_s=24, ic=.7)
    sat = [['Sıra', 'Yayın saati']] + [[str(i), ''] for i in range(1, 7)]
    pr += tablo(600, 360, [120, 300], 62, sat)
    for i, txt in enumerate(['08.00 – 10.00', '10.00 – 11.00', '11.00 – 14.00', '14.00 – 15.00', '15.00 – 19.00', '19.00 – 20.00']):
        pr.append(T(810, 360 + (i + 1) * 62 + 42, txt, 34, GREEN if i == 5 else BLUE, f='h', b0=6 if i < 5 else 7, d=.6 + .55 * i if i < 5 else .6, pen=True))
    pr += [satir(3, 2.0, '24 saat = 360°  →  1 saat = 15°', 0), satir(4, 1.0, '30° = 2 saat · 15° = 1 saat', 1, BLUE),
           satir(5, .6, '45° = 3 saat · 60° = 4 saat', 2, BLUE)]
    pr += kutu(8, .1, '6. program: 19.00 – 20.00', 1300)
    return kur(L, Q, '1. program 08.00 · 6. program saat kaçta?', {3: '1. Adım • 1 SAAT = 15°', 4: '2. Adım • AÇIDAN SAATE', 6: '3. Adım • SAATLERİ EKLE'},
               pr, ['19.00 - 20.00', '01.00 - 02.00', '20.00 - 21.00', '02.00 - 03.00'], 0, 8, 9,
               ['24 saat = 360° → 15° = 1 saat', 'Açıları saate çevir', '08.00\'den başlayıp ekle'], 'Açı · saat · akış!', [6],
               kutu_b=8, baslik_='Kalemli Çözüm 9: Yayın akışı',
               cap="Yayın akışı: 15° = 1 saat → 2, 1, 3, 1, 4 saat\n08 → 10 → 11 → 14 → 15 → 19 → 6. program 19.00 – 20.00\nCevap: A")

SORULAR = [s1, s2, s3, s4, s5, s6, s7, s8, s9]
