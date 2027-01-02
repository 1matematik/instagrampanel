"""Kalemli Çözüm — Olasılık (çıkmış LGS 2018–2026), 13 soru → kalem-24…kalem-36.
Cevaplar elle + kodla doğrulandı (proje belgesi claude/kalemli-cozum-olasilik.md)."""
from kalem_sorular import T, RE, LI, EL, satir, kutu, tablo, kur, INK, BLUE, BROWN, GREEN
from kalem_cebir import PG, kutu3
RED = '#dc2626'; PEMBE = '#db2777'
ETK = 'OLASILIK • ÇIKMIŞ LGS'

def TOP(cx, cy, r, fill, b0=None, d=0, g='ch'):
    return RE(cx - r, cy - r, 2 * r, 2 * r, fill=fill, stroke=INK, sw=2, rx=r, g=g, b0=b0, d=d)

def TORBA(cx, top, w=200, h=200, fill='#e5e7eb', ad=None):
    out = [PG([(cx - 30, top), (cx + 30, top), (cx + 18, top + 30), (cx - 18, top + 30)], fill),
           RE(cx - w / 2, top + 30, w, h, fill=fill, stroke=INK, sw=4, rx=60)]
    if ad: out.append(T(cx, top + h + 70, ad, 32, INK))
    return out

def K(L, Q, serit, adimlar, pr, opts, dogru, cevap_b, ozet_b, ozet, slogan, temizle, baslik, cap, fazB=3, kutu_b=None):
    d = kur(L, Q, serit, adimlar, pr, opts, dogru, cevap_b, ozet_b, ozet, slogan, temizle, fazB=fazB, kutu_b=kutu_b,
            etiket=ETK, baslik_=baslik, cap=cap)
    d['P'] = dict(ink=INK, acc=PEMBE)
    return d

# 24 · 2018 — arsa kurası
def s24():
    L = ["Merhaba, ben Mathlemur! 2018 LGS'den bir olasılık sorusu.",
         "Yirmi bir bin metrekarelik arsa; iki yüz elli, beş yüz ve bin metrekarelik bölümlere ayrılıyor.",
         "İlk çekilen kartın her tür bölüme ait olma olasılığı eşitse, arsanın kaç ortağı var?",
         "Birinci adım: olasılıklar eşitse, her türden bölüm sayısı da eşit olmalı.",
         "Her türden n tane bölüm olsun.",
         "İkinci adım: alanları topla. İki yüz elli n, artı beş yüz n, artı bin n.",
         "Bin yedi yüz elli n, yirmi bir bine eşit. n on iki.",
         "Üçüncü adım: toplam bölüm sayısı üç çarpı on iki, otuz altı.",
         "Bölüm sayısı ortak sayısına eşit. Otuz altı ortak. Cevap B!",
         "Unutma: eşit olasılık, eşit sayı demek!"]
    Q = ["¶{1|21 000 m²} lik arsa; {1|250 m², 500 m² ve 1000 m²} lik",
         "bölümlere ayrılıyor. Bölüm sayısı ortak sayısına eşit.",
         "Numaralı kartlarla kura çekiliyor.",
         "¶İlk kartın {2|her tür bölüme ait olma olasılıkları eşitse}",
         "arsanın {2|kaç ortağı} vardır?"]
    pr = [RE(140, 560, 90, 90, fill='#fbcfe8', stroke=INK, sw=4), T(185, 700, '250 m²', 30, INK),
          RE(400, 470, 90, 180, fill='#f9a8d4', stroke=INK, sw=4), T(445, 700, '500 m²', 30, INK),
          RE(680, 470, 180, 180, fill='#f472b6', stroke=INK, sw=4), T(770, 700, '1000 m²', 30, INK)]
    for x in (185, 445, 770):
        pr.append(T(x, 440 if x > 200 else 530, '× n', 56, BLUE, f='h', b0=4, d=.4 + (x - 185) / 900, pop=True))
    pr += [satir(3, .8, 'P eşit → sayılar eşit', 0), satir(4, .3, 'Her türden n bölüm', 1, BLUE),
           satir(5, .6, '250n + 500n + 1000n', 2, BROWN),
           satir(6, .2, '1750n = 21 000', 0), satir(6, 2.4, 'n = 12', 1, BLUE), satir(7, .6, '3 · 12 = 36 bölüm', 2, BROWN)]
    pr += kutu(8, .4, '36 ortak', 1300)
    return K(L, Q, '250 · 500 · 1000 m² · olasılıklar eşit · kaç ortak?', {3: '1. Adım • EŞİT SAYI', 5: '2. Adım • ALANLAR', 7: '3. Adım • ORTAKLAR'},
             pr, ['24', '36', '48', '60'], 1, 8, 9, ['Eşit olasılık → eşit sayı', '1750n = 21 000', '3n = 36'],
             'Eşit olasılık = eşit sayı!', [6], 'Kalemli Çözüm: Arsa kurası (LGS 2018)',
             'Her türden n bölüm: 1750n = 21 000 → n = 12 → 3 · 12 = 36 ortak\nCevap: B', kutu_b=8)

# 25 · 2019 — köklü tablo
def s25():
    L = ["Merhaba, ben Mathlemur! 2019 LGS'den köklü olasılık.",
         "Tablo birdeki her sayı, tablo ikideki her sayıyla bir kez çarpılıyor. On altı kart oluşuyor.",
         "Doğal sayı çekme olasılığı sekizde bir olsun diye A yerine ne yazılmalı?",
         "Birinci adım: on altı kartın sekizde biri, iki kart. Tam iki doğal sayı lazım.",
         "İkinci adım: A dışındakileri dene. Kök on iki çarpı kök yirmi yedi, kök üç yüz yirmi dört, on sekiz. Doğal!",
         "Kök on iki çarpı kök üç, kök otuz altı, altı. Doğal!",
         "Kök yirmi ve kök dokuzdan çıkan çarpımlar doğal değil. İki tane bulduk bile.",
         "Üçüncü adım: A, hiçbir sayıyla doğal sayı vermemeli.",
         "Kök iki, kök ikiyle iki verir. Kök üç, kök üçle üç verir. Kök yedi, kök yirmi sekizle on dört verir.",
         "Kök beş hiçbiriyle tam kare yapmaz. Cevap C!",
         "Unutma: kök içi tam kare ise doğal sayı!"]
    Q = ["¶Tablo 1: {1|√12, √20, √9, A}   Tablo 2: {1|√27, √3, √2, √28}",
         "Tablo 1'deki her ifade, Tablo 2'dekilerin her biriyle",
         "birer kez çarpılıp kartlara yazılıyor.",
         "¶Çekilen kartın {2|doğal sayı olma olasılığı 1/8} olması",
         "için {2|A yerine} hangisi yazılmalıdır?"]
    pr = [T(290, 395, 'Tablo 1', 30, '#6b7280'), T(790, 395, 'Tablo 2', 30, '#6b7280')]
    for x0, vals in ((110, ['√12', '√20', '√9', 'A']), (610, ['√27', '√3', '√2', '√28'])):
        for k, v in enumerate(vals):
            i, j = divmod(k, 2)
            pr += [RE(x0 + j * 180, 420 + i * 110, 180, 110, fill='#fdf2f8', stroke=INK, sw=3),
                   T(x0 + j * 180 + 90, 420 + i * 110 + 72, v, 46, INK, f='h')]
    pr += [T(540, 720, '√12 · √27 = 18 ✓', 38, GREEN, f='h', b0=4, d=2.0, pop=True),
           T(540, 780, '√12 · √3 = 6 ✓', 38, GREEN, f='h', b0=5, d=.8, pop=True),
           RE(296, 536, 168, 98, fill='#fdf2f8', b0=9, d=.6),
           EL(380, 585, 80, 50, PEMBE, 6, g='ch', b0=9, d=.6),
           T(380, 604, '√5', 52, PEMBE, f='h', b0=9, d=.9, pop=True)]
    pr += [satir(3, 1.0, '16 kart · 1/8 → 2 doğal sayı', 0),
           satir(4, 1.2, '√12·√27 = √324 = 18 ✓', 0, GREEN), satir(5, .3, '√12·√3 = √36 = 6 ✓', 1, GREEN),
           satir(6, .6, 'diğerleri doğal değil', 2, BROWN),
           satir(7, .5, 'A ile hiç doğal sayı çıkmamalı', 0), satir(8, .4, '√2·√2 = 2 ✗   √3·√3 = 3 ✗', 1, RED),
           satir(8, 3.4, '√7·√28 = 14 ✗', 2, RED)]
    pr += kutu(9, .4, 'A = √5', 1300)
    return K(L, Q, '16 çarpım · P(doğal) = 1/8 · A?', {3: '1. Adım • KAÇ DOĞAL?', 4: '2. Adım • BİLİNENLER', 7: '3. Adım • A\'YI SEÇ'},
             pr, ['√2', '√3', '√5', '√7'], 2, 9, 10, ['16 kartın 1/8\'i = 2', 'Zaten 2 doğal var', 'A hiç doğal vermemeli'],
             'Kök içi tam kare = doğal!', [4, 7], 'Kalemli Çözüm: Köklü tablo (LGS 2019)',
             '16 kartın 1/8\'i = 2 doğal sayı: √12·√27 = 18, √12·√3 = 6. A başka doğal sayı vermemeli → √5\nCevap: C', kutu_b=9)

# 26 · 2019 — torbalar
def s26():
    L = ["Merhaba, ben Mathlemur! 2019 LGS'den torba sorusu.",
         "Birinci torbada beş top var, kırmızı ya da sarı. Kırmızı çekme olasılığı daha fazla.",
         "İkinci torbada yedi top var, mavi ya da sarı. Sarı çekme olasılığı daha az.",
         "Toplar kutuya dökülüyor. Sarı çekme olasılığı en fazla kaç olur?",
         "Birinci adım: birinci torba. Kırmızı daha fazlaysa sarı en fazla iki.",
         "İkinci adım: ikinci torba. Sarı daha azsa en fazla üç.",
         "Üçüncü adım: kutuda on iki top, en fazla beş sarı.",
         "Olasılık beş bölü on iki. Cevap C!",
         "Unutma: en fazla isteniyorsa her torbada sınıra git!"]
    Q = ["¶1. torbada {1|kırmızı veya sarı 5 top} var; kırmızı çekme",
         "olasılığı {1|daha fazla}. 2. torbada {1|mavi veya sarı 7 top} var;",
         "sarı çekme olasılığı {1|daha az}. Toplar bir kutuya dökülüyor.",
         "¶Kutudan çekilen topun {2|sarı olma olasılığı en fazla} kaçtır?"]
    SA, KI, MA = '#facc15', '#ef4444', '#3b82f6'
    pr = TORBA(270, 370, ad='1. torba') + TORBA(810, 370, ad='2. torba')
    for k, c in enumerate([KI, KI, KI, SA, SA]):
        pr.append(TOP(200 + (k % 3) * 70, 480 + (k // 3) * 70, 30, c, b0=4, d=.5 + .2 * k))
    for k, c in enumerate([MA, MA, MA, MA, SA, SA, SA]):
        pr.append(TOP(720 + (k % 4) * 60, 470 + (k // 4) * 70, 27, c, b0=5, d=.4 + .15 * k))
    pr += [T(270, 665, 'sarı ≤ 2', 34, BROWN, f='h', b0=4, d=1.8, pop=True), T(810, 665, 'sarı ≤ 3', 34, BROWN, f='h', b0=5, d=1.6, pop=True),
           RE(300, 720, 480, 110, fill='#ffffff', stroke=INK, sw=4, b0=6, d=.2), T(540, 790, '12 top · 5 sarı', 40, INK, f='h', b0=6, d=.6)]
    pr += [satir(4, .8, '1. torba: K > S → sarı ≤ 2', 0), satir(5, .6, '2. torba: S < M → sarı ≤ 3', 1, BLUE),
           satir(6, .6, 'Kutu: 12 top, sarı ≤ 5', 2, BROWN)]
    pr += kutu(7, .2, 'P(sarı) = 5/12', 1300)
    return K(L, Q, '5 top (K > S) + 7 top (S < M) · sarı en fazla?', {4: '1. Adım • 1. TORBA', 5: '2. Adım • 2. TORBA', 6: '3. Adım • KUTU'},
             pr, ['1/6', '1/4', '5/12', '7/12'], 2, 7, 8, ['1. torbada sarı ≤ 2', '2. torbada sarı ≤ 3', '5/12'],
             'En fazla → sınıra git!', [], 'Kalemli Çözüm: İki torba (LGS 2019)',
             'Sarı en fazla 2 + 3 = 5, toplam 12 top → 5/12\nCevap: C', fazB=4, kutu_b=7)

# 27 · 2020 — nokta-çizgi
def s27():
    L = ["Merhaba, ben Mathlemur! Nokta ve çizgilerle yazılan sayılar.",
         "Her rakam beş karakterle yazılıyor. İki basamaklı bütün doğal sayılar kartlara yazılıyor.",
         "Çekilen kartta tam beş nokta olma olasılığı kaç?",
         "Birinci adım: rakamların nokta sayısı. Bir ve dokuzda bir nokta, iki ve sekizde iki nokta.",
         "Üç ve yedide üç, dört ve altıda dört, beşte beş nokta var. Sıfırda hiç nokta yok.",
         "İkinci adım: iki basamaklı sayılar on ile doksan dokuz arası, toplam doksan kart.",
         "Üçüncü adım: noktalar toplamı beş olsun. Bir artı dört: onlar için iki, birler için iki seçenek. Dört sayı.",
         "İki artı üç, üç artı iki, dört artı bir de dörder sayı. On altı sayı oldu.",
         "Beş artı sıfır: yalnızca elli. Toplam on yedi.",
         "Olasılık on yedi bölü doksan. Cevap C!",
         "Unutma: önce say, sonra böl!"]
    Q = ["¶Rakamlar {1|nokta (•) ve çizgi (—)} ile tanımlanıyor:",
         "1: •————   2: ••———   6: —••••   0: —————",
         "{1|İki basamaklı doğal sayıların tamamı} kartlara yazılıyor.",
         "¶Çekilen kartta {2|tam 5 nokta} olma olasılığı kaçtır?"]
    kod = {1: '•————', 2: '••———', 3: '•••——', 4: '••••—', 5: '•••••', 6: '—••••', 7: '——•••', 8: '———••', 9: '————•', 0: '—————'}
    nok = {0: 0, 1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 4, 7: 3, 8: 2, 9: 1}
    pr = []
    for k, dgt in enumerate([1, 2, 3, 4, 5, 6, 7, 8, 9, 0]):
        col, row = divmod(k, 5); x = 100 + col * 470; y = 380 + row * 90
        pr += [RE(x, y, 440, 80, fill='#fdf2f8', stroke=INK, sw=2), T(x + 40, y + 54, str(dgt), 38, INK, wt=800),
               T(x + 210, y + 54, kod[dgt], 38, INK), T(x + 395, y + 54, str(nok[dgt]), 36, PEMBE, f='h', b0=3 if nok[dgt] < 3 else 4, d=.5 + .12 * row, pop=True)]
    pr += [satir(3, 1.4, '1, 9 → 1 nokta · 2, 8 → 2 nokta', 0), satir(4, .6, '3, 7 → 3 · 4, 6 → 4 · 5 → 5', 1, BLUE),
           satir(5, .4, '10 … 99 → 90 kart', 2, BROWN),
           satir(6, 1.2, '1 + 4 → 2 · 2 = 4 sayı', 0), satir(7, .6, '2+3 · 3+2 · 4+1 → 3 · 4 = 12', 1, BLUE),
           satir(8, .3, '5 + 0 → 50 → 1 sayı', 2, BROWN)]
    pr += kutu(9, .1, '4 + 12 + 1 = 17 → 17/90', 1300)
    return K(L, Q, '• ve — ile rakamlar · 5 nokta olasılığı?', {3: '1. Adım • NOKTA SAY', 5: '2. Adım • TÜM KARTLAR', 6: '3. Adım • 5 NOKTA'},
             pr, ['19/90', '1/5', '17/90', '1/6'], 2, 9, 10, ['Her rakamın nokta sayısı', '90 iki basamaklı sayı', '17 uygun sayı'],
             'Önce say, sonra böl!', [6], 'Kalemli Çözüm: Nokta ve çizgi (LGS 2020)',
             'Nokta toplamı 5: 1+4, 2+3, 3+2, 4+1 → 4\'er sayı, 5+0 → 50 → 17 sayı / 90\nCevap: C', kutu_b=9)

# 28 · 2020 — üç torba eşit olasılık
def s28():
    L = ["Merhaba, ben Mathlemur! Üç torba, eşit olasılık.",
         "Dört kırmızı ve bir miktar beyaz top A, B, C torbalarına dağıtılıyor.",
         "Her torbadan kırmızı çekme olasılığı eşit. Beyaz top sayısı hangisi olamaz?",
         "Birinci adım: her torbada kırmızı olmalı. Yoksa o torbada olasılık sıfır olur, eşitlik bozulur.",
         "Dört kırmızıyı üç torbaya paylaştır: bir, bir, iki.",
         "İkinci adım: olasılık eşitse, beyazların kırmızılara oranı her torbada aynı.",
         "Bir kırmızıya k beyaz düşerse: k, k ve iki k beyaz. Toplam dört k.",
         "Üçüncü adım: beyaz sayısı dördün katı olmalı.",
         "Seksen, seksen sekiz, doksan iki dördün katı. Seksen iki değil. Cevap B!",
         "Unutma: eşit oran, katlarla düşün!"]
    Q = ["¶Renkleri dışında özdeş toplardan {1|4'ü kırmızı}, geri kalanı",
         "beyazdır. Topların tamamı {1|A, B ve C torbalarına} dağıtılıyor.",
         "Her torbadan kırmızı çekme olasılığı {1|birbirine eşit}.",
         "¶Başlangıçtaki beyaz top sayısı hangisi {2|olamaz}?"]
    pr = []
    for k, (ad, n) in enumerate([('A', 1), ('B', 1), ('C', 2)]):
        cx = 200 + k * 340
        pr += TORBA(cx, 380, w=220, h=230, fill='#bbf7d0', ad=ad)
        for i in range(n):
            pr.append(TOP(cx - 30 * (n - 1) + 60 * i, 500, 30, '#ef4444', b0=4, d=.6 + .3 * k))
        pr.append(T(cx, 580, ['k beyaz', 'k beyaz', '2k beyaz'][k], 34, BLUE, f='h', b0=6, d=.8 + .5 * k, pop=True))
    pr += [satir(3, 1.2, 'Her torbada en az 1 kırmızı', 0), satir(4, .4, '4 = 1 + 1 + 2', 1, BLUE),
           satir(5, .8, 'beyaz ÷ kırmızı = k (eşit)', 0), satir(6, .6, 'k + k + 2k = 4k', 1, BLUE),
           satir(7, .4, 'Beyaz sayısı 4\'ün katı', 2, BROWN)]
    pr += kutu(8, .6, '82 ÷ 4 ✗ → 82 olamaz', 1300)
    return K(L, Q, '4 kırmızı · 3 torba · P eşit · beyaz olamaz?', {3: '1. Adım • KIRMIZILAR', 5: '2. Adım • ORAN', 7: '3. Adım • 4\'ÜN KATI'},
             pr, ['80', '82', '88', '92'], 1, 8, 9, ['Kırmızılar 1, 1, 2', 'Beyazlar k, k, 2k', 'Toplam 4k'],
             'Eşit oran → katlar!', [5], 'Kalemli Çözüm: Üç torba (LGS 2020)',
             'Kırmızılar 1, 1, 2 → beyazlar k, k, 2k → toplam 4k. 82 dördün katı değil\nCevap: B', kutu_b=8)

# 29 · 2020 — renkli halı
def s29():
    L = ["Merhaba, ben Mathlemur! Renkli halı sorusu.",
         "Dokuz renkli karesi olan halı, aynı renk bölünmeyecek şekilde iki parçaya ayrılıyor.",
         "Bir parçanın alanı diğerinin iki katı olma olasılığı kaç?",
         "Birinci adım: kesim, kareler arasındaki çizgilerden yapılır. Sekiz çizgi var.",
         "Yani sekiz eşit olası kesim.",
         "İkinci adım: iki kat için parçalar üç ve altı kare olmalı.",
         "Üçüncü karenin sonundan ya da altıncı karenin sonundan kes. İki kesim.",
         "Olasılık sekizde iki, yani dörtte bir. Cevap B!",
         "Unutma: tüm durumları say, istenenleri say, böl!"]
    Q = ["¶Kenarları {1|1 m ve 9 m} olan halı, {1|eş karelerde 9 renge}",
         "boyanmış. Halı, parçalarda aynı renk olmayacak şekilde",
         "{1|iki parçaya} bölünecek.",
         "¶Bir parçanın alanının diğerinin {2|2 katı olması} olasılığı?"]
    R = ['#4b5563', '#fde68a', '#ffffff', '#ef4444', '#38bdf8', '#8b5e3c', '#3b4fa8', '#fb7141', '#4ade80']
    pr = [RE(90 + 100 * k, 480, 100, 100, fill=c, stroke=INK, sw=3) for k, c in enumerate(R)]
    pr += [T(540, 455, '9 m', 30, INK, f='h'), T(1010, 540, '1 m', 28, INK, f='h')]
    for k in range(1, 9):
        iyi = k in (3, 6)
        pr.append(LI(90 + 100 * k, 450, 90 + 100 * k, 610, RED, 4, b0=3, d=.5 + .12 * k, dash='10 8'))
        pr.append(T(90 + 100 * k, 650, str(k), 30, RED, f='h', b0=3, d=.6 + .12 * k))
        if iyi:
            pr.append(LI(90 + 100 * k, 440, 90 + 100 * k, 620, GREEN, 9, b0=6, d=.6 if k == 3 else 2.0))
    pr += [T(240, 720, '3 | 6', 40, GREEN, f='h', b0=6, d=1.0, pop=True), T(840, 720, '6 | 3', 40, GREEN, f='h', b0=6, d=2.4, pop=True)]
    pr += [satir(3, .6, '9 kare → 8 kesim yeri', 0), satir(5, .6, '2 kat → 3 ve 6 kare', 1, BLUE),
           satir(6, .8, '3. ve 6. çizgi → 2 kesim', 2, BROWN)]
    pr += kutu(7, .2, '2/8 = 1/4', 1300)
    return K(L, Q, '9 kare halı · 2 parça · biri diğerinin 2 katı?', {3: '1. Adım • KESİM YERLERİ', 5: '2. Adım • 3 VE 6', 7: '3. Adım • OLASILIK'},
             pr, ['1/3', '1/4', '1/8', '1/9'], 1, 7, 8, ['8 kesim yeri', '3 | 6 için 2 yer', '2/8 = 1/4'],
             'Tüm durumlar · istenenler · böl!', [], 'Kalemli Çözüm: Renkli halı (LGS 2020)',
             '8 kesim yerinden 2\'si (3 | 6 ve 6 | 3) → 2/8 = 1/4\nCevap: B', kutu_b=7)

# 30 · 2021 — karton kareler
def s30():
    L = ["Merhaba, ben Mathlemur! Üslü sayılar ve olasılık bir arada.",
         "İki üzeri beşe sekiz üzeri dört milimetrelik karton, iki üzeri beş kenarlı karelere ayrılıyor.",
         "Kareler sırayla sarı, kırmızı, mavi, yeşil, turuncu boyanıyor. Kırmızı çekme olasılığı kaç?",
         "Birinci adım: sekiz üzeri dört, iki üzeri on iki.",
         "Kare sayısı: iki üzeri on iki bölü iki üzeri beş, iki üzeri yedi. Yüz yirmi sekiz kare.",
         "İkinci adım: renkler beşli tekrar ediyor. Yüz yirmi sekizde yirmi beş tam tur var, üç kare artıyor.",
         "Her turda bir kırmızı, yirmi beş. Artan üç kare sarı, kırmızı, mavi. Bir kırmızı daha.",
         "Üçüncü adım: yirmi altı kırmızı, yüz yirmi sekiz kare.",
         "Yirmi altı bölü yüz yirmi sekiz, on üç bölü altmış dört. Cevap C!",
         "Unutma: tam turları say, artanı unutma!"]
    Q = ["¶Kenarları {1|2⁵ mm ve 8⁴ mm} olan karton, kenarı {1|2⁵ mm}",
         "olan eş karelere ayrılıp sırasıyla {1|S, K, M, Y, T} renklerine",
         "boyanıyor; kareler kesilip torbaya atılıyor.",
         "¶Çekilen karenin {2|kırmızı olma olasılığı} kaçtır?"]
    C = {'S': '#fde047', 'K': '#ef4444', 'M': '#67e8f9', 'Y': '#22c55e', 'T': '#fb923c'}
    pr = [T(80, 500, '2⁵', 32, INK, f='h')]
    for k, h in enumerate('SKMYTSKMYT'):
        pr += [RE(110 + 80 * k, 460, 80, 80, fill=C[h], stroke=INK, sw=3), T(150 + 80 * k, 512, h, 32, INK)]
    pr += [RE(910, 460, 80, 80, fill='#ffffff', stroke=INK, sw=3), T(950, 512, '…', 32, INK),
           T(540, 600, '8⁴ mm', 32, INK, f='h'),
           T(540, 690, '128 kare', 48, BLUE, f='h', b0=4, d=2.2, pop=True),
           T(540, 770, '25 tur + S K M', 40, BROWN, f='h', b0=5, d=2.0, pop=True)]
    pr += [satir(3, .6, '8⁴ = (2³)⁴ = 2¹²', 0), satir(4, .8, '2¹² ÷ 2⁵ = 2⁷ = 128 kare', 1, BLUE),
           satir(5, .8, '128 = 5 · 25 + 3', 0), satir(6, .8, '25 + 1 = 26 kırmızı', 1, BLUE)]
    pr += kutu(8, .2, '26/128 = 13/64', 1300)
    return K(L, Q, '2⁵ × 8⁴ karton · S K M Y T · P(kırmızı)?', {3: '1. Adım • KARE SAYISI', 5: '2. Adım • TURLAR', 7: '3. Adım • OLASILIK'},
             pr, ['25/128', '1/5', '13/64', '7/32'], 2, 8, 9, ['8⁴ = 2¹² → 2⁷ = 128 kare', '25 tur + 3 artan', '26/128 = 13/64'],
             'Tam tur + artan!', [5], 'Kalemli Çözüm: Renkli kareler (LGS 2021)',
             '2¹² ÷ 2⁵ = 128 kare = 25 tur + S, K, M → 26 kırmızı → 26/128 = 13/64\nCevap: C', kutu_b=8)

# 31 · 2022 — doğum tarihleri
def s31():
    L = ["Merhaba, ben Mathlemur! Doğum günleri ve olasılık.",
         "Yirmi öğrencinin doğum tarihleri farklı. İlk öğrenci on sekiz Nisan, son öğrenci yirmi dört Mayıs doğumlu.",
         "Nisan olasılığı Mayıs'tan fazla. Yirmi beş Nisan'dan önce doğan en az kaç öğrenci var?",
         "Birinci adım: Nisan olasılığı daha fazlaysa, Nisan'da en az on bir öğrenci var.",
         "İkinci adım: Nisan'da on sekizden otuza kadar on üç gün var.",
         "Yirmi beş ile otuz arası altı gün. Bu günlere en fazla altı öğrenci sığar.",
         "Üçüncü adım: on bir Nisanlıdan en fazla altısı yirmi beş ve sonrasında.",
         "Geriye en az beş öğrenci kalır, hepsi yirmi beş Nisan'dan önce. Cevap C!",
         "Unutma: en az için öbür tarafı en fazla doldur!"]
    Q = ["¶{1|20 öğrencinin} doğum tarihleri farklı. İlk sıradaki öğrenci",
         "{1|18 Nisan 2013}, son sıradaki {1|24 Mayıs 2013} doğumlu.",
         "Nisan ayında olma olasılığı {1|Mayıs'tan fazla}.",
         "¶{2|25 Nisan'dan önce} doğan {2|en az} kaç öğrenci vardır?"]
    pr = [T(540, 400, 'NİSAN 2013', 34, INK, wt=800)]
    for k, gun in enumerate(range(18, 31)):
        x = 60 + 74 * k
        pr += [RE(x, 430, 70, 80, fill='#ffffff', stroke=INK, sw=2), T(x + 35, 482, str(gun), 32, INK),
               RE(x, 430, 70, 80, fill='#93c5fd' if gun < 25 else '#fdba74', stroke=INK, sw=2, b0=4 if gun < 25 else 5, d=.4 + .06 * k, op=.6)]
    pr += [T(320, 570, '18–24: 7 gün', 32, BLUE, f='h', b0=4, d=1.4, pop=True), T(800, 570, '25–30: en fazla 6', 32, '#c2410c', f='h', b0=5, d=1.4, pop=True),
           T(540, 680, 'Nisan ≥ 11', 44, PEMBE, f='h', b0=3, d=1.2, pop=True),
           T(540, 770, '11 − 6 = 5', 46, GREEN, f='h', b0=6, d=1.6, pop=True)]
    pr += [satir(3, .8, '20 öğrenci · Nisan > Mayıs → Nisan ≥ 11', 0), satir(4, .6, 'Nisan: 18 – 30 → 13 gün', 1, BLUE),
           satir(5, .6, '25 – 30 Nisan → en fazla 6', 2, BROWN)]
    pr += kutu(7, .2, 'En az 11 − 6 = 5', 1300)
    return K(L, Q, '20 öğrenci · 18 Nisan – 24 Mayıs · 25 Nisan öncesi en az?', {3: '1. Adım • NİSAN ≥ 11', 4: '2. Adım • GÜNLER', 6: '3. Adım • EN AZ'},
             pr, ['3', '4', '5', '6'], 2, 7, 8, ['Nisan ≥ 11 öğrenci', '25–30 Nisan: en fazla 6', '11 − 6 = 5'],
             'En az → öbür tarafı doldur!', [], 'Kalemli Çözüm: Doğum günleri (LGS 2022)',
             'Nisan ≥ 11; 25–30 Nisan\'a en fazla 6 sığar → en az 5 öğrenci 25 Nisan\'dan önce\nCevap: C', kutu_b=7)

# 32 · 2023 — dört kutu
def s32():
    L = ["Merhaba, ben Mathlemur! Dört kutu, üç torba.",
         "Dört kutuda eşit sayıda top var. Kutular ikişer ikişer torbalarda birleşiyor.",
         "Birinci ve ikinci kutuda mavi yüzde yüz, birinci ve üçüncüde yüzde yetmiş beş, birinci ve dördüncüde yüzde elli. Toplam mavi kaç olabilir?",
         "Birinci adım: her kutuda n top olsun. Birinci ve ikinci yüzde yüz mavi: ikisi de tamamen mavi.",
         "İkinci adım: birinci ve üçüncü birleşince iki n top var, yüzde yetmiş beşi mavi, yani bir buçuk n.",
         "Birinci kutu n mavi. Demek ki üçüncü kutuda n bölü iki mavi var.",
         "Birinci ve dördüncü yüzde elli, n mavi. Hepsi birinci kutudan, dördüncüde mavi yok.",
         "Üçüncü adım: toplam mavi, n artı n artı n bölü iki. Beş n bölü iki.",
         "n çift olmalı, toplam beşin katı. On beş uyuyor, n altı. Cevap A!",
         "Unutma: yüzde yüz, kutunun tamamı demek!"]
    Q = ["¶Her kutuda {1|eşit sayıda} top var. Kutular torbalarda birleşince",
         "mavi çekme olasılıkları: {1|A (I + II): %100}, {1|B (I + III): %75},",
         "{1|C (I + IV): %50}.",
         "¶Başlangıçta dört kutudaki toplam mavi top sayısı",
         "hangisi {2|olabilir}?"]
    pr = []
    et = [('n mavi', 3, 1.6), ('n mavi', 3, 2.2), ('n/2 mavi', 5, .8), ('0 mavi', 6, 1.6)]
    for k, ad in enumerate(['I', 'II', 'III', 'IV']):
        x = 80 + k * 250
        pr += kutu3(x, 470, 160, 150, 50, 38, on='#fef3c7', ust='#fde68a', yan='#fcd34d')
        pr += [T(x + 80, 560, ad, 40, INK, wt=800), T(x + 80, 680, et[k][0], 34, BLUE, f='h', b0=et[k][1], d=et[k][2], pop=True)]
    pr += [T(540, 790, '5n/2 → n çift', 42, PEMBE, f='h', b0=7, d=1.0, pop=True)]
    pr += [satir(3, 1.4, 'I ve II tamamı mavi: n, n', 0), satir(5, .3, 'n + III = 3n/2 → III: n/2', 1, BLUE),
           satir(6, .8, 'n + IV = n → IV: 0', 2, BROWN), satir(7, .6, 'n + n + n/2 = 5n/2', 0)]
    pr += kutu(8, .8, 'n = 6 → 15', 1300)
    return K(L, Q, 'I+II %100 · I+III %75 · I+IV %50 · toplam mavi?', {3: '1. Adım • %100', 4: '2. Adım • %75 VE %50', 7: '3. Adım • TOPLAM'},
             pr, ['15', '16', '17', '18'], 0, 8, 9, ['I ve II tamamen mavi', 'III: n/2 · IV: 0', '5n/2 → 15'],
             '%100 = hepsi!', [7], 'Kalemli Çözüm: Dört kutu (LGS 2023)',
             'I = II = n mavi, III = n/2, IV = 0 → 5n/2; n çift → 15 (n = 6)\nCevap: A', kutu_b=8)

# 33 · 2023 — abaküs
def s33():
    L = ["Merhaba, ben Mathlemur! Abaküs sorusu.",
         "Abaküste dört yüz yirmi üç modellenmiş. Bir boncuk başka bir çubuğa taşınıyor.",
         "Yeni sayının beş yüzden büyük olma olasılığı kaç?",
         "Birinci adım: tüm durumlar. Boncuk üç çubuktan birinden, kalan iki çubuktan birine gider. Altı durum.",
         "Yüzlerden alırsak: üç yüz otuz üç ya da üç yüz yirmi dört.",
         "Onlardan alırsak: beş yüz on üç ya da dört yüz on dört.",
         "Birlerden alırsak: beş yüz yirmi iki ya da dört yüz otuz iki.",
         "İkinci adım: beş yüzden büyükler beş yüz on üç ve beş yüz yirmi iki. İki durum.",
         "Altıda iki, üçte bir. Cevap B!",
         "Unutma: tüm durumları listele, sonra seç!"]
    Q = ["¶Abaküste üç basamaklı {1|423} sayısı modellenmiştir.",
         "Boncuklardan biri {1|bulunduğu çubuktan çıkarılıp}",
         "diğer çubuklardan birine takılıyor.",
         "¶Yeni sayının {2|500'den büyük} olma olasılığı kaçtır?"]
    pr = [RE(190, 760, 700, 26, fill='#8b5e3c', stroke=INK, sw=2, rx=12)]
    for x, n, ad in ((330, 4, '4'), (540, 2, '2'), (750, 3, '3')):
        pr += [RE(x - 9, 420, 18, 340, fill='#f4b183', stroke=INK, sw=2, rx=8), T(x, 830, ad, 40, INK)]
        for i in range(n):
            pr.append(TOP(x, 730 - 52 * i, 27, '#38bdf8'))
    pr += [T(900, 480, '6 durum', 38, PEMBE, f='h', b0=3, d=2.4, pop=True)]
    pr += [satir(4, .6, 'Yüzlerden: 333 · 324', 0), satir(5, .6, 'Onlardan: 513 ✓ · 414', 1, GREEN),
           satir(6, .6, 'Birlerden: 522 ✓ · 432', 2, GREEN)]
    pr += kutu(8, .2, '2/6 = 1/3', 1300)
    return K(L, Q, 'Abaküs 423 · bir boncuk taşı · > 500?', {3: '1. Adım • TÜM DURUMLAR', 7: '2. Adım • 500\'DEN BÜYÜK'},
             pr, ['1/2', '1/3', '1/6', '1/9'], 1, 8, 9, ['3 çubuk × 2 hedef = 6 durum', '513 ve 522', '2/6 = 1/3'],
             'Listele, sonra seç!', [], 'Kalemli Çözüm: Abaküs (LGS 2023)',
             '6 durum: 333, 324, 513, 414, 522, 432 → 500\'den büyük 2 → 1/3\nCevap: B', kutu_b=8)

# 34 · 2024 — mavi kartlı tablo
def s34():
    L = ["Merhaba, ben Mathlemur! Gizli kartlar sorusu.",
         "Birden dokuza sayılar tabloya yazılmış, bazıları mavi kartla kapatılmış.",
         "İpuçlarına göre ikinci satırdaki gizli sayıların toplamı kaç?",
         "Birinci adım: birinci satır. Görünen dört, üçten büyük. Üçten küçük olma olasılığı daha fazla olmalı.",
         "O halde iki gizli sayı da üçten küçük: bir ve iki.",
         "İkinci adım: üçüncü satır. Yedi tek, altı çift. Tek olma olasılığı daha az olmalı.",
         "Gizli sayı çift. Kalan sayılar üç, sekiz ve dokuz. Çift olan sekiz.",
         "Üçüncü adım: ikinci satıra üç ve dokuz kalır.",
         "Toplam on iki. Cevap B!",
         "Unutma: önce kesin olanları yerleştir!"]
    Q = ["¶1'den 9'a sayılar tabloya yazılıp bazıları {1|mavi kartla}",
         "kapatılmış. {1|I. satırda}: 3'ten küçük olma olasılığı daha fazla.",
         "{1|III. satırda}: tek sayı olma olasılığı daha az.",
         "¶{2|II. satırdaki gizli sayıların toplamı} kaçtır?"]
    G = [['M', '4', 'M'], ['5', 'M', 'M'], ['7', 'M', '6']]
    ac = {(0, 0): ('1', 4), (0, 2): ('2', 4), (2, 1): ('8', 6), (1, 1): ('3', 7), (1, 2): ('9', 7)}
    pr = []
    for i in range(3):
        pr.append(T(310, 450 + i * 130, ['I.', 'II.', 'III.'][i], 30, '#6b7280'))
        for j in range(3):
            x, y = 350 + j * 130, 385 + i * 130
            gizli = G[i][j] == 'M'
            pr.append(RE(x, y, 130, 130, fill='#67d4f5' if gizli else '#ffffff', stroke=INK, sw=3))
            if gizli:
                v, b = ac[(i, j)]
                pr += [RE(x + 6, y + 6, 118, 118, fill='#ffffff', b0=b, d=.6 + .4 * j), T(x + 65, y + 88, v, 60, PEMBE, f='h', b0=b, d=.8 + .4 * j, pop=True)]
            else:
                pr.append(T(x + 65, y + 86, G[i][j], 56, INK))
    pr += [satir(3, 1.4, '4 > 3 → gizliler < 3', 0), satir(4, .3, 'I. satır: 1 ve 2', 1, BLUE),
           satir(6, .8, 'III. satır: çift → 8', 2, BROWN)]
    pr += kutu(7, .6, 'II. satır: 3 + 9 = 12', 1300)
    return K(L, Q, '1–9 tablo · gizli kartlar · II. satır toplamı?', {3: '1. Adım • I. SATIR', 5: '2. Adım • III. SATIR', 7: '3. Adım • II. SATIR'},
             pr, ['17', '12', '11', '3'], 1, 8, 9, ['I. satır: 1 ve 2', 'III. satır: 8', 'II. satır: 3 + 9'],
             'Önce kesinleri yerleştir!', [], 'Kalemli Çözüm: Gizli kartlar (LGS 2024)',
             'I. satır gizliler 1 ve 2, III. satır 8 → II. satır 3 ve 9 → 12\nCevap: B', kutu_b=7)

# 35 · 2025 — ağaçlar
def s35():
    L = ["Merhaba, ben Mathlemur! 2025 LGS'den ağaç sorusu.",
         "Bahçede altmış ağaç var: elma, erik ve ayva. Dağılım sütun grafiğinde.",
         "Yirmi dört ağaç daha dikilince sayılar eşitleniyor. Yeni dikilenlerden birinin erik olma olasılığı kaç?",
         "Birinci adım: grafikte elma dört, erik üç, ayva beş kare. On iki kare, altmış ağaç.",
         "Bir kare beş ağaç: elma yirmi, erik on beş, ayva yirmi beş.",
         "İkinci adım: yirmi dört dikilince seksen dört ağaç. Üç türe eşit bölünce yirmi sekizer.",
         "Dikilenler: elma sekiz, erik on üç, ayva üç.",
         "Üçüncü adım: yeni dikilen yirmi dört ağaçtan on üçü erik.",
         "Olasılık on üç bölü yirmi dört. Cevap A!",
         "Unutma: örneklem uzayı sadece yeni dikilenler!"]
    Q = ["¶Bahçedeki {1|60 elma, erik ve ayva} ağacının dağılımı",
         "sütun grafiğinde verilmiştir. {1|24 ağaç daha} dikilince",
         "türlerin sayıları {1|eşit} oluyor.",
         "¶Sonradan dikilenlerden seçilen ağacın {2|erik olma olasılığı}?"]
    x0, base, c = 330, 800, 55
    pr = [RE(x0, base - 7 * c, 9 * c, 7 * c, fill='#ffffff', stroke='#9ca3af', sw=2)]
    pr += [LI(x0 + i * c, base - 7 * c, x0 + i * c, base, '#d1d5db', 2) for i in range(1, 9)]
    pr += [LI(x0, base - i * c, x0 + 9 * c, base - i * c, '#d1d5db', 2) for i in range(1, 7)]
    for k, (ad, h, renk, yeni) in enumerate([('Elma', 4, '#93dcf4', '20'), ('Erik', 3, '#fdf3a3', '15'), ('Ayva', 5, '#f9a8d4', '25')]):
        xb = x0 + (1 + 3 * k) * c
        pr += [RE(xb, base - h * c, c, h * c, fill=renk, stroke=INK, sw=3), T(xb + c / 2, base + 40, ad, 30, INK),
               T(xb + c / 2, base - h * c - 14, yeni, 34, BLUE, f='h', b0=4, d=.8 + .6 * k, pop=True),
               T(xb + c / 2 + 150 - 150, base - 7 * c - 20, ['+8', '+13', '+3'][k], 36, GREEN, f='h', b0=6, d=.6 + .8 * k, pop=True)]
    pr += [satir(3, 1.0, '12 kare = 60 → 1 kare = 5', 0), satir(4, .3, 'Elma 20 · Erik 15 · Ayva 25', 1, BLUE),
           satir(5, .8, '84 ÷ 3 = 28', 2, BROWN), satir(6, .3, 'Dikilen: 8 · 13 · 3 = 24', 0)]
    pr += kutu(7, .6, 'P(erik) = 13/24', 1300)
    return K(L, Q, '60 ağaç · +24 ile eşit · yeni erik olasılığı?', {3: '1. Adım • KARE DEĞERİ', 5: '2. Adım • EŞİTLE', 7: '3. Adım • OLASILIK'},
             pr, ['13/24', '1/2', '5/12', '5/24'], 0, 8, 9, ['1 kare = 5 ağaç', 'Hepsi 28 olmalı', 'Yeni eriklerin oranı: 13/24'],
             'Örneklem: yeni dikilenler!', [6], 'Kalemli Çözüm: Bahçedeki ağaçlar (LGS 2025)',
             '20/15/25 → 28\'er → dikilen 8/13/3 → P(erik) = 13/24\nCevap: A', kutu_b=7)

# 36 · 2026 — gözleme
def s36():
    L = ["Merhaba, ben Mathlemur! 2026 LGS'den gözleme sorusu.",
         "Altmış santimetrelik kare yufkanın yarısına patates, yarısına peynir konuyor, üstü kapatılıyor.",
         "Gözleme on iki santimlik kare dilimlere ayrılıyor. Bir dilimin sadece peynirli olma olasılığı kaç?",
         "Birinci adım: altmış bölü on iki, beş. Beşe beş, yirmi beş dilim.",
         "İkinci adım: peynir alttaki yarıda, otuz santim yüksekliğinde.",
         "Dilim satırları on iki santim. Alttaki iki satır, yirmi dört santim, tamamen peynirli.",
         "Üçüncü satır otuz altıya kadar çıkıyor, otuz santim çizgisini kesiyor. Hem patates hem peynir var.",
         "Üçüncü adım: sadece peynirli dilimler, iki satır çarpı beş, on dilim.",
         "On bölü yirmi beş, beşte iki. Cevap B!",
         "Unutma: sadece kelimesine dikkat, karışık dilimleri sayma!"]
    Q = ["¶Kenarı {1|60 cm} olan kare yufkanın {1|yarısına patates},",
         "{1|yarısına peynir} konup üstü ikinci yufkayla kapatılıyor.",
         "Gözleme, kenarı {1|12 cm} olan kare dilimlere ayrılıyor.",
         "¶Alınan dilimin {2|sadece peynirli} olma olasılığı kaçtır?"]
    x0, y0, S = 340, 380, 400; c = S / 5
    pr = [RE(x0, y0, S, S / 2, fill='#e6913b', stroke='none'), RE(x0, y0 + S / 2, S, S / 2, fill='#fde68a', stroke='none'),
          T(x0 + S / 2, y0 + 110, 'Patates', 34, INK), T(x0 + S / 2, y0 + 310, 'Peynir', 34, INK),
          RE(x0, y0, S, S, fill='none', stroke=INK, sw=4), LI(x0 - 20, y0 + S / 2, x0 + S + 20, y0 + S / 2, RED, 4, dash='12 8'),
          T(x0 + S + 70, y0 + S / 2 + 12, '30 cm', 30, RED, f='h'), T(x0 + S / 2, y0 + S + 46, '60 cm', 30, INK, f='h')]
    for i in range(1, 5):
        pr += [LI(x0 + i * c, y0, x0 + i * c, y0 + S, INK, 2, b0=3, d=.4 + .1 * i), LI(x0, y0 + i * c, x0 + S, y0 + i * c, INK, 2, b0=3, d=.8 + .1 * i)]
    pr += [RE(x0, y0 + 2 * c, S, c, fill='rgba(220,38,38,.25)', stroke=RED, sw=5, b0=6, d=.4),
           RE(x0, y0 + 3 * c, S, 2 * c, fill='rgba(22,163,74,.3)', stroke=GREEN, sw=5, b0=5, d=1.2),
           T(x0 - 60, y0 + 2.5 * c + 12, '✗', 44, RED, f='h', b0=6, d=.8), T(x0 - 60, y0 + 4 * c + 12, '10', 40, GREEN, f='h', b0=7, d=.8, pop=True)]
    pr += [satir(3, .6, '60 ÷ 12 = 5 → 5 · 5 = 25 dilim', 0), satir(5, .6, 'Alt 2 satır: 24 cm < 30 cm ✓', 1, BLUE),
           satir(6, .6, '3. satır: karışık ✗', 2, RED)]
    pr += kutu(7, .6, '2 · 5 = 10 → 10/25 = 2/5', 1300)
    return K(L, Q, '60 cm gözleme · 12 cm dilim · sadece peynirli?', {3: '1. Adım • DİLİM SAYISI', 4: '2. Adım • PEYNİR BÖLGESİ', 7: '3. Adım • OLASILIK'},
             pr, ['1/4', '2/5', '1/2', '3/5'], 1, 8, 9, ['25 dilim', 'Alt 2 satır sadece peynir', '10/25 = 2/5'],
             '"Sadece" kelimesine dikkat!', [], 'Kalemli Çözüm: Gözleme (LGS 2026)',
             '25 dilimden alt 2 satır (10 dilim) sadece peynirli; orta satır karışık → 10/25 = 2/5\nCevap: B', kutu_b=7)

SORULAR = {24: s24, 25: s25, 26: s26, 27: s27, 28: s28, 29: s29, 30: s30, 31: s31, 32: s32, 33: s33, 34: s34, 35: s35, 36: s36}
YIL = {24: '2018', 25: '2019', 26: '2019', 27: '2020', 28: '2020', 29: '2020', 30: '2021', 31: '2022', 32: '2023', 33: '2023', 34: '2024', 35: '2025', 36: '2026'}
