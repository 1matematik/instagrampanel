"""Kalemli Çözüm — Cebirsel İfadeler serisi (kullanıcı 21 Ara 2026, 14 soru → kalem-10…kalem-23).
Cevaplar elle hesaplandı (proje belgesi claude/kalemli-cozum-cebirsel.md)."""
from kalem_sorular import T, RE, LI, EL, satir, kutu, tablo, kur, INK, BLUE, BROWN, GREEN, SARI, MAVI
RED = '#dc2626'; GRI = '#9ca3af'; YESIL = '#a3d977'; SARIL = '#fef3a0'
ACC = '#2563eb'
ETK = 'CEBİRSEL İFADELER • LGS'

def PG(pts, fill='none', stroke=INK, sw=3, g='ch', b0=None, d=0, b1=None):
    dd = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + ' Z'
    return dict(t='path', d=dd, fill=fill, stroke=stroke, sw=sw, g=g, b0=b0, d0=d, b1=b1)

def kutu3(x, y, w, h, dx, dy, on='#ffffff', ust='#e5e7eb', yan='#d1d5db', b0=None, d=0):
    """Eğik izdüşüm kutu: ön yüz (x,y,w,h), derinlik (dx,-dy)."""
    return [PG([(x, y), (x + dx, y - dy), (x + w + dx, y - dy), (x + w, y)], ust, b0=b0, d=d),
            PG([(x + w, y), (x + w + dx, y - dy), (x + w + dx, y + h - dy), (x + w, y + h)], yan, b0=b0, d=d),
            PG([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], on, b0=b0, d=d)]

def K(L, Q, serit, adimlar, pr, opts, dogru, cevap_b, ozet_b, ozet, slogan, temizle, baslik, cap, fazB=3, kutu_b=None):
    d = kur(L, Q, serit, adimlar, pr, opts, dogru, cevap_b, ozet_b, ozet, slogan, temizle, fazB=fazB, kutu_b=kutu_b,
            etiket=ETK, baslik_=baslik, cap=cap)
    d['P'] = dict(ink=INK, acc=ACC)
    return d

# 10 · Çarpanlar
def s10():
    L = ["Merhaba, ben Mathlemur! Kısa ama tuzaklı bir çarpanlara ayırma sorusu.",
         "Üç x kare eksi altı x y artı üç y kare ifadesinin çarpanlarından biri hangisi?",
         "Birinci adım: ortak çarpan. Her terim üçe bölünüyor, üçü dışarı al.",
         "İçeride x kare eksi iki x y artı y kare kaldı.",
         "İkinci adım: bu bir tam kare! x eksi y'nin karesi.",
         "Yani ifade, üç çarpı x eksi y'nin karesi.",
         "Üçüncü adım: tuzak burada. x eksi y'nin karesi, y eksi x'in karesine eşittir.",
         "Çünkü ters işaretli sayıların kareleri aynıdır.",
         "Şıklarda y eksi x var. Cevap B!",
         "Unutma: ortak çarpanı al, tam kareyi gör, işareti kontrol et!"]
    Q = ["¶Aşağıdakilerden hangisi", "{1|3x² − 6xy + 3y²}", "cebirsel ifadesinin {1|çarpanlarından biridir}?"]
    pr = [T(540, 440, '3x² − 6xy + 3y²', 80, INK, f='h'),
          T(540, 600, '= 3 · (x − y)²', 70, BLUE, f='h', b0=5, d=.2, pop=True),
          T(540, 750, '= 3 · (y − x)²', 70, GREEN, f='h', b0=6, d=1.8, pop=True)]
    pr += [satir(2, .8, '3x² − 6xy + 3y² = 3·(x² − 2xy + y²)', 0), satir(3, .2, 'x² − 2xy + y²  →  tam kare mi?', 1, BLUE),
           satir(4, .5, 'x² − 2xy + y² = (x − y)²', 2, BROWN)]
    pr += kutu(5, .2, '3 · (x − y)²', 1330)
    pr += [satir(6, 1.2, '(x − y)² = (y − x)²', 0), satir(7, .3, '(−3)² = 3² = 9', 1, BROWN), satir(8, .1, 'Çarpan: y − x  ✓', 2, GREEN)]
    return K(L, Q, '3x² − 6xy + 3y² · hangisi çarpan?', {2: '1. Adım • ORTAK ÇARPAN', 4: '2. Adım • TAM KARE', 6: '3. Adım • İŞARET TUZAĞI'},
             pr, ['3x', 'y − x', 'x + y', '3y²'], 1, 8, 9, ['Ortak çarpanı al', 'Tam kareyi gör', '(x − y)² = (y − x)²'],
             'Ortak çarpan · tam kare · işaret!', [6], 'Kalemli Çözüm: Çarpanlar tuzağı',
             '3x² − 6xy + 3y² = 3(x − y)² = 3(y − x)²\nCevap: B', fazB=2, kutu_b=5)

# 11 · Küp ve şeritler
def s11():
    L = ["Merhaba, ben Mathlemur! Küp ve şeritler sorusu.",
         "Küpün her yüzüne eş şeritler yapıştırılıyor, kalan üçgenler boyanıyor.",
         "Boyanan alanı veren cebirsel ifade hangisi?",
         "Birinci adım: tek bir yüze bak. Kenar y birim, alanı y kare.",
         "Büyük üçgen, karenin yarısı: y kare bölü iki.",
         "Küçük üçgenin dik kenarları y eksi x. Alanı y eksi x'in karesi bölü iki.",
         "İkinci adım: topla. y kare bölü iki artı y eksi x kare bölü iki.",
         "Açınca: y kare eksi x y artı x kare bölü iki. Bu bir yüz.",
         "Üçüncü adım: küpün altı yüzü var. Altıyla çarp.",
         "Altı y kare eksi altı x y artı üç x kare. Cevap A!",
         "Unutma: bir yüzü bul, altıyla çarp!"]
    Q = ["¶Küp şeklindeki kutunun {1|tüm yüzlerine} şekildeki gibi eşit",
         "büyüklükte şeritler yapıştırılıyor; şeritler dışında kalan",
         "{1|üçgen biçimindeki bölgeler} boyanıyor.",
         "¶Boyanan bölgenin alanını birimkare cinsinden gösteren",
         "cebirsel ifade {2|hangisidir}?"]
    x0, y0, s, u, dx, dy = 200, 440, 360, 110, 150, 110
    pr = [PG([(x0, y0), (x0 + dx, y0 - dy), (x0 + s + dx, y0 - dy), (x0 + s, y0)], '#ffffff'),
          PG([(x0 + u, y0), (x0 + u + dx * .55, y0 - dy * .55), (x0 + s + dx, y0 - dy), (x0 + s, y0)], '#c7cbd1', sw=0),
          PG([(x0, y0), (x0 + dx * .5, y0 - dy * .5), (x0 + dx * .5 + 160, y0 - dy * .5)], '#c7cbd1', sw=0),
          PG([(x0 + s, y0), (x0 + s + dx, y0 - dy), (x0 + s + dx, y0 + s - dy), (x0 + s, y0 + s)], '#ffffff'),
          PG([(x0 + s, y0 + s), (x0 + s + dx, y0 + s - dy), (x0 + s + dx, y0 + 120 - dy)], '#6b7280', sw=0),
          PG([(x0 + s, y0), (x0 + s + dx * .6, y0 - dy * .6), (x0 + s, y0 + 200)], '#6b7280', sw=0),
          PG([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)], '#ffffff', sw=4),
          PG([(x0, y0), (x0, y0 + s), (x0 + s, y0 + s)], GRI, sw=0),
          PG([(x0 + u, y0), (x0 + s, y0), (x0 + s, y0 + s - u)], GRI, sw=0),
          PG([(x0, y0), (x0 + s, y0), (x0 + s, y0 + s), (x0, y0 + s)], 'none', sw=4),
          LI(x0 - 40, y0, x0 - 40, y0 + s, INK, 3), T(x0 - 70, y0 + s / 2 + 12, 'y', 40, INK, f='h'),
          LI(x0, y0 + 22, x0 + u, y0 + 22, RED, 3), T(x0 + u / 2, y0 + 62, 'x', 36, RED, f='h'),
          LI(x0 + s - 22, y0 + s, x0 + s - 22, y0 + s - u, RED, 3), T(x0 + s - 50, y0 + s - u / 2 + 12, 'x', 36, RED, f='h'),
          PG([(x0, y0), (x0, y0 + s), (x0 + s, y0 + s)], 'rgba(37,99,235,.35)', BLUE, 5, b0=4, d=.2),
          T(x0 + 110, y0 + s - 80, 'y²/2', 44, BLUE, f='h', b0=4, d=.6, pop=True),
          PG([(x0 + u, y0), (x0 + s, y0), (x0 + s, y0 + s - u)], 'rgba(234,88,12,.4)', '#ea580c', 5, b0=5, d=.2),
          T(x0 + s - 80, y0 + 90, 'y − x', 36, '#b45309', f='h', b0=5, d=.8, pop=True)]
    pr += [satir(3, 1.0, 'Bir yüz: y · y = y²', 0), satir(4, .3, 'Büyük üçgen = y²/2', 1, BLUE),
           satir(5, .6, 'Küçük üçgen = (y − x)²/2', 2, BROWN),
           satir(6, .4, 'y²/2 + (y − x)²/2', 0), satir(7, .2, '= (y² + y² − 2xy + x²)/2', 1, BLUE),
           satir(7, 1.8, '= y² − xy + x²/2', 2, BROWN), satir(8, .6, '6 · (y² − xy + x²/2)', 0)]
    pr += kutu(9, .1, '6y² − 6xy + 3x²', 1300)
    return K(L, Q, 'Küp · boyalı üçgenler · alan?', {3: '1. Adım • BİR YÜZ', 6: '2. Adım • TOPLA', 8: '3. Adım • 6 YÜZ'},
             pr, ['6y² − 6xy + 3x²', '3y² − 6xy + 6x²', '6y² − 6xy − 3x²', '3y² − 6xy − 6x²'], 0, 9, 10,
             ['Bir yüzü incele', 'İki üçgeni topla', '6 ile çarp'], 'Bir yüz · topla · ×6!', [6, 8],
             'Kalemli Çözüm: Küp ve şeritler',
             'Bir yüz: y²/2 + (y − x)²/2 = y² − xy + x²/2\n6 yüz: 6y² − 6xy + 3x²\nCevap: A', kutu_b=9)

# 12 · Kartonlardan prizma
def s12():
    L = ["Merhaba, ben Mathlemur! Kartonlardan prizma sorusu.",
         "A, B ve C kartonlarından dörder tane var. İki kare prizma yapılıyor.",
         "Diğer prizmanın yüzey alanı kaç santimetrekare?",
         "Birinci adım: verilen prizmaya bak. Üstte ve altta B, yanlarda C var.",
         "Tabanı iki x'e iki x kare, yüksekliği x. İki B, dört C kullanılmış.",
         "İkinci adım: geriye ne kaldı? Dört A ve iki B.",
         "Bu da kare prizma: tabanlar B, yan yüzler A. Ölçüler iki x, iki x, dört x.",
         "Üçüncü adım: alanları topla. Bir A sekiz x kare, dört A otuz iki x kare.",
         "Bir B dört x kare, iki B sekiz x kare.",
         "Toplam kırk x kare. Cevap D!",
         "Unutma: kullanılanı çıkar, kalanla prizmayı kur!"]
    Q = ["¶A, B, C kartonlarının {1|her birinden dörder} adet var:",
         "A: 2x × 4x · B: 2x × 2x · C: 2x × x (cm)",
         "Kenarlar çakıştırılarak {1|iki kare prizma} yapılıyor; biri",
         "şekilde verilmiş. {2|Kartonların tamamı} kullanılıyor.",
         "¶{2|Diğer prizmanın} yüzey alanı kaç cm²'dir?"]
    u = 50
    pr = []
    for (ad, w, x, renk) in [('A', 4 * u, 70, '#bfdbfe'), ('B', 2 * u, 340, '#fde68a'), ('C', u, 500, '#bbf7d0')]:
        for k in (2, 1, 0):
            pr.append(RE(x + k * 10, 370 - k * 10, w, 2 * u, fill=renk, stroke=INK, sw=3))
        pr += [T(x + w / 2, 370 + u + 14, ad, 44, INK), T(x + w / 2, 370 + 2 * u + 40, f'{w // u}x', 30, '#374151'),
               T(x - 30, 370 + u + 10, '2x', 28, '#374151')]
    pr += [T(380, 540, '× 4 her biri', 30, '#6b7280')]
    pr += kutu3(640, 470, 2 * u, u, 60, 45, on='#bbf7d0', ust='#fde68a', yan='#bbf7d0')
    pr += [T(690, 507, 'C', 34, INK), T(705, 448, 'B', 30, INK), T(770, 470, 'C', 30, INK), T(700, 560, 'verilen', 26, '#6b7280')]
    pr += kutu3(860, 420, 2 * u, 4 * u, 60, 45, on='#bfdbfe', ust='#fde68a', yan='#bfdbfe', b0=6, d=.3)
    pr += [T(910, 530, 'A', 38, INK, b0=6, d=.5), T(925, 398, 'B', 30, INK, b0=6, d=.5), T(990, 500, 'A', 32, INK, b0=6, d=.5),
           T(920, 670, 'diğeri', 26, BLUE, b0=6, d=.5)]
    pr += [satir(3, .8, 'Verilen: alt-üst B, yanlar C', 0), satir(4, .8, '2 B + 4 C kullanıldı', 1, BLUE),
           satir(5, .3, 'Kalan: 4 A + 2 B', 2, BROWN),
           satir(7, .7, 'A = 2x · 4x = 8x²  →  4A = 32x²', 0), satir(8, .2, 'B = 2x · 2x = 4x²  →  2B = 8x²', 1, BLUE)]
    pr += kutu(9, .1, '32x² + 8x² = 40x²', 1300)
    return K(L, Q, '4A + 4B + 4C · diğer prizmanın alanı?', {3: '1. Adım • VERİLEN PRİZMA', 5: '2. Adım • KALANLAR', 7: '3. Adım • ALANLARI TOPLA'},
             pr, ['16x²', '26x²', '32x²', '40x²'], 3, 9, 10, ['Verilen prizmada ne var?', 'Kalan kartonları bul', 'Alanları topla'],
             'Kullanılanı çıkar · kalanı kur!', [7], 'Kalemli Çözüm: Kartonlardan prizma',
             'Verilen prizma: 2B + 4C → kalan 4A + 2B\n4·8x² + 2·4x² = 40x²\nCevap: D', kutu_b=9)

# 13 · Oyun parkı
def s13():
    L = ["Merhaba, ben Mathlemur! Oyun parkı büyüyor.",
         "Kenarları x ve iki x olan park, iki şer metre uzatılıyor.",
         "Yeni park, eskisinden kaç metrekare büyük?",
         "Birinci adım: eski alan. x çarpı iki x, iki x kare.",
         "İkinci adım: yeni kenarlar x artı iki ve iki x artı iki.",
         "Yeni alan: x artı iki çarpı iki x artı iki.",
         "Dağıt: iki x kare artı iki x artı dört x artı dört.",
         "Yani iki x kare artı altı x artı dört.",
         "Üçüncü adım: farkı al. İki x kareler gider, altı x artı dört kalır. Cevap A!",
         "Unutma: yeni alan eksi eski alan!"]
    Q = ["¶Kenar uzunlukları {1|x m ve 2x m} olan dikdörtgen biçimli",
         "oyun parkının kenarları {1|2'şer metre uzatılıyor}.",
         "¶Yeni parkın alanı, eskisinden {2|kaç m² fazladır}?"]
    pr = [RE(170, 420, 140, 280, fill='#fef9c3', stroke=INK, sw=4), T(240, 570, 'Şekil I', 28, '#6b7280'),
          T(240, 735, 'x', 40, INK, f='h'), T(140, 570, '2x', 40, INK, f='h'),
          RE(520, 360, 200, 340, fill='#fef9c3', stroke=INK, sw=4),
          RE(520, 420, 140, 280, stroke=RED, sw=3, dash='10 8'),
          PG([(520, 360), (720, 360), (720, 700), (660, 700), (660, 420), (520, 420)], 'rgba(22,163,74,.35)', GREEN, 4, b0=8, d=.4),
          T(750, 400, '2 m', 30, BLUE, f='h'), T(690, 740, '2 m', 30, BLUE, f='h'),
          T(620, 335, 'x + 2', 36, BLUE, f='h', b0=4, d=.6, pop=True), T(825, 540, '2x + 2', 36, BLUE, f='h', b0=4, d=1.4, pop=True),
          T(620, 580, 'Şekil II', 28, '#6b7280')]
    pr += [satir(3, .6, 'Eski: x · 2x = 2x²', 0), satir(4, .6, 'Yeni kenarlar: x + 2 ve 2x + 2', 1, BLUE),
           satir(5, .3, 'Yeni: (x + 2)(2x + 2)', 2, BROWN),
           satir(6, .4, '= 2x² + 2x + 4x + 4', 0), satir(7, .2, '= 2x² + 6x + 4', 1, BLUE)]
    pr += kutu(8, .8, 'Fark = 6x + 4', 1300)
    return K(L, Q, 'x × 2x · 2\'şer m uzatma · fark?', {3: '1. Adım • ESKİ ALAN', 4: '2. Adım • YENİ ALAN', 8: '3. Adım • FARK'},
             pr, ['6x + 4', '6x + 6', '3x + 2', '3x + 4'], 0, 8, 9, ['Eski alanı yaz', 'Yeni alanı dağıt', 'Farkı al'],
             'Yeni − eski!', [6], 'Kalemli Çözüm: Oyun parkı',
             '(x + 2)(2x + 2) − 2x² = 2x² + 6x + 4 − 2x² = 6x + 4\nCevap: A', kutu_b=8)

# 14 · Dikdörtgen dizisi
def s14():
    L = ["Merhaba, ben Mathlemur! Yan yana dizilen dikdörtgenler.",
         "Çevresi iki x artı iki olan dikdörtgenler, sırayla uzun ve kısa kenarı üstünde diziliyor.",
         "x artı bir kez kısa kenarı üstünde durursa, AB uzunluğu ne olur?",
         "Birinci adım: çevre, iki çarpı uzun artı kısa. Yani uzun artı kısa, x artı bir.",
         "İkinci adım: dizilime bak. Uzun, kısa, uzun, kısa... Hep çift çift.",
         "İlk dikdörtgen uzun, son dikdörtgen kısa. Her uzuna bir kısa eşleşiyor.",
         "Kısa kenarı üstünde x artı bir tane varsa, uzun kenarı üstünde de x artı bir tane var.",
         "Üçüncü adım: her çift, AB'ye uzun artı kısa ekler: x artı bir.",
         "x artı bir çift, x artı bir uzunluk. AB, x artı birin karesi.",
         "Açınca: x kare artı iki x artı bir. Cevap D!",
         "Unutma: çevrenin yarısı, bir çiftin uzunluğu!"]
    Q = ["¶Çevresi {1|(2x + 2) m} olan dikdörtgenler [AB] boyunca",
         "sırasıyla önce {1|uzun kenarı}, sonra {1|kısa kenarı} üzerine",
         "boşluksuz diziliyor. İlki A'da, sonuncusu B'de bitiyor.",
         "¶Dikdörtgenler {2|(x + 1) kez kısa kenarı} üzerine",
         "yerleştirildiğine göre {2|[AB] kaç metredir}?"]
    base, lw, sw_ = 720, 150, 60
    pr = [LI(60, base, 1020, base, INK, 5)]
    x = 70
    for i in range(3):
        pr += [RE(x, base - sw_, lw, sw_, fill='#e0f2fe', stroke='#0284c7', sw=4),
               RE(x + lw, base - lw, sw_, lw, fill='#e0f2fe', stroke='#0284c7', sw=4),
               LI(x + 4, base + 30, x + lw + sw_ - 4, base + 30, GREEN, 5, b0=4, d=.4 + .4 * i),
               T(x + (lw + sw_) / 2, base + 72, 'u + k', 30, GREEN, f='h', b0=4, d=.6 + .4 * i)]
        x += lw + sw_
    pr += [T(x + 70, base - 40, '. . .', 40, INK), RE(950, base - lw, sw_, lw, fill='#e0f2fe', stroke='#0284c7', sw=4),
           T(70, base + 45, 'A', 36, RED), T(1010, base + 45, 'B', 36, RED),
           T(145, base - 20, 'uzun', 24, '#0369a1'), T(250, base - 160, 'kısa', 24, '#0369a1')]
    pr += [satir(3, 1.2, '2·(u + k) = 2x + 2', 0), satir(3, 2.8, 'u + k = x + 1', 1, BLUE),
           satir(5, .4, 'Her uzuna bir kısa → çift', 0), satir(6, .5, '(x + 1) tane çift', 1, BLUE),
           satir(7, .4, 'Bir çift = u + k = x + 1', 0), satir(8, .4, 'AB = (x + 1) · (x + 1)', 1, BLUE)]
    pr += kutu(9, .1, '(x + 1)² = x² + 2x + 1', 1300)
    return K(L, Q, 'Çevre 2x + 2 · (x + 1) kısa · |AB|?', {3: '1. Adım • ÇEVRENİN YARISI', 4: '2. Adım • ÇİFTLER', 7: '3. Adım • AB'},
             pr, ['x² + x + 2', '2x² + 1', 'x² + 1', 'x² + 2x + 1'], 3, 9, 10,
             ['u + k = x + 1', 'Her uzuna bir kısa', '(x + 1) çift → (x + 1)²'], 'Yarım çevre · çift · kare!', [4, 7],
             'Kalemli Çözüm: Dikdörtgen dizisi',
             'u + k = x + 1, (x + 1) çift → |AB| = (x + 1)² = x² + 2x + 1\nCevap: D', kutu_b=9)

# 15 · Kare arsa
def s15():
    L = ["Merhaba, ben Mathlemur! Kare arsa sorusu.",
         "Arsada x kenarlı spor sahası ve y kenarlı çay bahçesi var. Kalanlar çocuk parkı.",
         "Çocuk parklarının toplam alanı nedir?",
         "Birinci adım: üstteki çocuk parkı. Genişliği y, yüksekliği spor sahası kadar: x.",
         "Alanı x çarpı y, x y.",
         "İkinci adım: alttaki çocuk parkı. Genişliği x, yüksekliği y. Alanı yine x y.",
         "Üçüncü adım: topla. x y artı x y, iki x y.",
         "Bonus: büyük karenin alanı x artı y'nin karesi. Ortadaki iki x y işte bu parklar!",
         "Cevap B, iki x y!",
         "Unutma: kenarları komşu karelerden oku!"]
    Q = ["¶Kare arsada {1|kenarı x m} olan kare spor sahası ve",
         "{1|kenarı y m} olan kare çay bahçesi var. Kalan bölgeler",
         "çocuk parkı olarak ayrılmış.",
         "¶Çocuk parklarının {2|alanları toplamı} kaç m²'dir?"]
    X, Y, x0, y0 = 300, 180, 300, 360
    pr = [RE(x0, y0, X, X, fill='#ffffff', stroke=INK, sw=4), RE(x0 + X, y0, Y, X, fill=YESIL, stroke=INK, sw=4),
          RE(x0, y0 + X, X, Y, fill=YESIL, stroke=INK, sw=4), RE(x0 + X, y0 + X, Y, Y, fill='#ffffff', stroke=INK, sw=4),
          T(x0 + X / 2, y0 + X / 2 + 10, 'Spor sahası', 32, INK), T(x0 + X + Y / 2, y0 + X / 2, 'Çocuk', 28, INK),
          T(x0 + X + Y / 2, y0 + X / 2 + 34, 'parkı', 28, INK), T(x0 + X / 2, y0 + X + Y / 2, 'Çocuk parkı', 28, INK),
          T(x0 + X + Y / 2, y0 + X + Y / 2 - 6, 'Çay', 28, INK), T(x0 + X + Y / 2, y0 + X + Y / 2 + 28, 'bahçesi', 28, INK),
          T(x0 + X / 2, y0 + X - 14, 'x', 36, RED, f='h'), T(x0 + X + Y / 2, y0 + X - 14, 'y', 36, RED, f='h'),
          T(x0 + X + Y + 30, y0 + X / 2 + 10, 'x', 40, BLUE, f='h', b0=3, d=1.6, pop=True),
          T(x0 + X + Y / 2, y0 - 16, 'y', 40, BLUE, f='h', b0=3, d=.8, pop=True),
          T(x0 + X / 2, y0 + X + Y + 44, 'x', 40, BROWN, f='h', b0=5, d=.8, pop=True),
          T(x0 - 30, y0 + X + Y / 2 + 10, 'y', 40, BROWN, f='h', b0=5, d=1.4, pop=True),
          T(x0 + X + Y / 2, y0 + X / 2 + 80, 'xy', 44, BLUE, f='h', b0=4, d=.3, pop=True),
          T(x0 + X / 2, y0 + X + Y / 2 + 44, 'xy', 44, BROWN, f='h', b0=5, d=2.2, pop=True)]
    pr += [satir(3, 1.0, 'Üst park: genişlik y, boy x', 0), satir(4, .2, 'Alan = x · y = xy', 1, BLUE),
           satir(5, 1.0, 'Alt park: x · y = xy', 2, BROWN), satir(7, .6, '(x + y)² = x² + 2xy + y²', 0, GREEN)]
    pr += kutu(6, .4, 'xy + xy = 2xy', 1300)
    return K(L, Q, 'Spor sahası x · çay bahçesi y · parklar?', {3: '1. Adım • ÜST PARK', 5: '2. Adım • ALT PARK', 6: '3. Adım • TOPLA'},
             pr, ['xy', '2xy', '3xy', '4xy'], 1, 8, 9, ['Üst park: x · y', 'Alt park: x · y', 'Topla: 2xy'],
             'Komşu kareden oku!', [6], 'Kalemli Çözüm: Kare arsa',
             'Her çocuk parkı x · y → toplam 2xy  [(x + y)² = x² + 2xy + y²]\nCevap: B', kutu_b=6)

# 16 · Mavi dikdörtgen → kare
def s16():
    L = ["Merhaba, ben Mathlemur! Mavi dikdörtgen kareye dönüşüyor.",
         "Kısa kenar dört, uzun kenar iki santimetre uzatılınca alanı dokuz x kare artı yirmi dört x artı on altı olan kare oluşuyor.",
         "Mavi dikdörtgenin çevresi nedir?",
         "Birinci adım: kare alanı bir tam kare. Dokuz x kare, üç x'in karesi. On altı, dördün karesi.",
         "Ortadaki terim: iki çarpı üç x çarpı dört, yirmi dört x. Tutuyor!",
         "Karenin kenarı üç x artı dört.",
         "İkinci adım: geri git. Kısa kenar dört eksik: üç x.",
         "Uzun kenar iki eksik: üç x artı iki.",
         "Üçüncü adım: çevre, iki çarpı üç x artı üç x artı iki.",
         "On iki x artı dört. Cevap A!",
         "Unutma: alanın karekökü kenarı verir, sonra geri git!"]
    Q = ["¶Mavi dikdörtgenin {1|kısa kenarı 4 cm}, {1|uzun kenarı 2 cm}",
         "uzatılarak alanı {1|(9x² + 24x + 16) cm²} olan karesel",
         "bölge elde edilecektir.",
         "¶Mavi bölgenin {2|çevresi} kaç cm'dir?"]
    x0, y0 = 320, 370
    pr = [RE(x0, y0, 420, 420, fill='none', stroke='#374151', sw=3, dash='12 10'),
          RE(x0 + 70, y0 + 110, 350, 310, fill='#7dd3fc', stroke=INK, sw=4), T(x0 + 245, y0 + 270, 'Mavi', 38, INK),
          LI(x0 + 450, y0, x0 + 450, y0 + 110, BLUE, 4), T(x0 + 510, y0 + 66, '4 cm', 32, BLUE, f='h'),
          LI(x0, y0 + 450, x0 + 70, y0 + 450, BLUE, 4), T(x0 + 35, y0 + 490, '2 cm', 32, BLUE, f='h'),
          T(x0 + 210, y0 - 18, '3x + 4', 40, BROWN, f='h', b0=5, d=.3, pop=True),
          T(x0 + 245, y0 + 460, '3x + 2', 40, BROWN, f='h', b0=7, d=.4, pop=True),
          T(x0 - 50, y0 + 270, '3x', 40, BROWN, f='h', b0=6, d=.6, pop=True)]
    pr += [satir(3, 1.4, '9x² = (3x)²   ·   16 = 4²', 0), satir(4, .5, '2 · 3x · 4 = 24x  ✓', 1, BLUE),
           satir(5, .2, '9x² + 24x + 16 = (3x + 4)²', 2, BROWN),
           satir(6, .4, 'Kısa: 3x + 4 − 4 = 3x', 0), satir(7, .2, 'Uzun: 3x + 4 − 2 = 3x + 2', 1, BLUE),
           satir(8, .6, 'Ç = 2 · (3x + 3x + 2)', 2, BROWN)]
    pr += kutu(9, .1, 'Ç = 12x + 4', 1300)
    return K(L, Q, 'Kare: 9x² + 24x + 16 · mavi çevre?', {3: '1. Adım • TAM KARE', 6: '2. Adım • GERİ GİT', 8: '3. Adım • ÇEVRE'},
             pr, ['12x + 4', '12x + 16', '9x + 4', '9x + 16'], 0, 9, 10, ['Alanı tam kare yaz', 'Kenarlardan geri git', 'Çevreyi hesapla'],
             'Karekök · geri git · çevre!', [6], 'Kalemli Çözüm: Mavi dikdörtgen',
             '9x² + 24x + 16 = (3x + 4)² → kenarlar 3x ve 3x + 2 → Ç = 12x + 4\nCevap: A', kutu_b=9)

# 17 · Kareler ve şeritler
def s17():
    L = ["Merhaba, ben Mathlemur! Kareler ve şeritler.",
         "Dokuz eş kareden oluşan kare ile dört eş dikdörtgenden oluşan şeklin yükseklikleri eşit.",
         "İki mavi karenin alanı, sarı dikdörtgenin alanına eşit. Şekil iki'nin çevresi ne?",
         "Birinci adım: Şekil bir'in çevresi otuz altı x artı otuz altı. Dörde böl: kenar dokuz x artı dokuz.",
         "Küçük karenin kenarı, üçte biri: üç x artı üç.",
         "İkinci adım: mavi alan, iki çarpı üç x artı üçün karesi. Yani on sekiz çarpı x artı birin karesi.",
         "Sarı alan, yükseklik çarpı genişlik. Yükseklik dokuz çarpı x artı bir.",
         "Böl: genişlik iki x artı iki!",
         "Üçüncü adım: Şekil iki'nin genişliği dört şerit: sekiz x artı sekiz.",
         "Çevre: iki çarpı dokuz x artı dokuz artı sekiz x artı sekiz.",
         "Otuz dört x artı otuz dört. Cevap A!",
         "Unutma: çevreden kenara, alandan genişliğe!"]
    Q = ["¶Şekil I {1|dokuz eş kareden}, Şekil II {1|dört eş dikdörtgenden}",
         "oluşuyor; şekillerin yükseklikleri eşittir.",
         "{2|Mavi alanlar toplamı, sarı alana eşit.}",
         "¶Şekil I'in çevresi {2|(36x + 36) cm} ise Şekil II'nin",
         "çevresi kaç cm'dir?"]
    pr = []; c = 110; x0, y0 = 90, 380
    for i in range(3):
        for j in range(3):
            mavi = (i, j) in ((0, 0), (2, 2))
            pr.append(RE(x0 + j * c, y0 + i * c, c, c, fill='#5ecbf0' if mavi else '#ffffff', stroke=INK, sw=3))
    pr += [T(x0 + 165, y0 + 375, 'Şekil I', 28, '#6b7280'), T(x0 + 55, y0 + 62, '3x+3', 26, BROWN, f='h', b0=4, d=.6, pop=True),
           T(x0 - 40, y0 + 175, 'h', 36, INK, f='h')]
    sx = 620; gw = 73
    for k in range(4):
        pr.append(RE(sx + k * gw, y0, gw, 3 * c, fill='#fdf6a3' if k == 3 else '#ffffff', stroke=INK, sw=3))
    pr += [T(sx + 146, y0 + 375, 'Şekil II', 28, '#6b7280'), T(sx + 3 * gw + 36, y0 + 175, 'Sarı', 26, INK),
           T(sx + 3 * gw + 36, y0 - 16, '2x+2', 28, BROWN, f='h', b0=7, d=.3, pop=True),
           T(sx + 146, y0 + 3 * c + 100, '8x + 8', 34, BLUE, f='h', b0=8, d=.6, pop=True),
           T(sx + 4 * gw + 70, y0 + 175, '9x+9', 30, BLUE, f='h', b0=3, d=2.4, pop=True)]
    pr += [satir(3, 1.6, '4h = 36x + 36  →  h = 9x + 9', 0), satir(4, .2, 'Küçük kare: 3x + 3', 1, BLUE),
           satir(5, .6, 'Mavi = 2·(3x + 3)² = 18·(x + 1)²', 0), satir(6, .6, 'Sarı = 9(x + 1) · g', 1, BLUE),
           satir(7, .2, 'g = 18(x + 1)² ÷ 9(x + 1) = 2x + 2', 2, BROWN),
           satir(8, .6, 'Genişlik = 4g = 8x + 8', 0), satir(9, .3, 'Ç = 2·(9x + 9 + 8x + 8)', 1, BLUE)]
    pr += kutu(10, .1, 'Ç = 34x + 34', 1300)
    return K(L, Q, 'Ç(I) = 36x + 36 · mavi = sarı · Ç(II)?', {3: '1. Adım • KENARLAR', 5: '2. Adım • ALANLAR', 8: '3. Adım • ÇEVRE'},
             pr, ['34x + 34', '26x + 26', '18x + 42', '16x + 32'], 0, 10, 11,
             ['Çevreden kenarı bul', 'Alanlardan genişliği bul', 'Şekil II çevresi'], 'Çevre → kenar → alan → genişlik!', [5, 8],
             'Kalemli Çözüm: Kareler ve şeritler',
             'h = 9x + 9, küçük kare 3x + 3; 2(3x + 3)² = 9(x + 1)·g → g = 2x + 2\nÇ(II) = 2(9x + 9 + 8x + 8) = 34x + 34\nCevap: A', kutu_b=10)

# 18 · Tarlada yol
def s18():
    L = ["Merhaba, ben Mathlemur! Tarlaya yol yapılıyor.",
         "Kenarları iki x artı on üç ve x artı on olan tarlanın üç kenarı boyunca yol yapılacak.",
         "Yol için ayrılan alan ne kadar?",
         "Birinci adım: tarlanın alanı. İki x artı on üç çarpı x artı on.",
         "İki x kare artı otuz üç x artı yüz otuz.",
         "İkinci adım: içteki sarı bölge. Yanlardan altışar metre gider: iki x artı bir.",
         "Alttan sekiz metre gider: x artı iki. Alanı iki x kare artı beş x artı iki.",
         "Üçüncü adım: farkı al. Yirmi sekiz x artı yüz yirmi sekiz.",
         "Dört parantezine al: dört çarpı yedi x artı otuz iki. Cevap A!",
         "Unutma: büyükten küçüğü çıkar!"]
    Q = ["¶Dikdörtgen tarlanın kenarları {1|(2x + 13) m} ve {1|(x + 10) m}.",
         "Tarlanın içine, {1|üç kenarı boyunca} kenarlara paralel bir yol",
         "yapılacak: yanlarda {1|6 m}, altta {1|8 m}.",
         "¶Yol için ayrılan bölgenin alanı kaç m²'dir?"]
    pr = [RE(60, 420, 420, 260, fill='#fde047', stroke=INK, sw=4), T(270, 400, '(2x + 13) m', 32, INK, f='h'),
          T(270, 560, 'Şekil I', 28, '#6b7280'), T(30, 560, 'x+10', 28, INK, f='h', rot=-90),
          RE(580, 420, 420, 260, fill='#c9cdd3', stroke=INK, sw=4), RE(630, 420, 320, 195, fill='#fde047', stroke=INK, sw=2, dash='8 6'),
          T(605, 400, '6 m', 28, BLUE, f='h'), T(975, 400, '6 m', 28, BLUE, f='h'), T(790, 655, '8 m', 28, BLUE, f='h'),
          T(790, 722, 'Şekil II', 28, '#6b7280'),
          T(790, 520, '2x + 1', 36, BROWN, f='h', b0=5, d=1.4, pop=True), T(790, 570, 'x + 2', 34, BROWN, f='h', b0=6, d=.8, pop=True)]
    pr += [satir(3, .6, '(2x + 13)(x + 10)', 0), satir(4, .2, '= 2x² + 33x + 130', 1, BLUE),
           satir(5, .8, 'Genişlik: 2x + 13 − 12 = 2x + 1', 0), satir(6, .2, 'Boy: x + 10 − 8 = x + 2', 1, BLUE),
           satir(6, 2.2, '(2x + 1)(x + 2) = 2x² + 5x + 2', 2, BROWN),
           satir(7, .5, '2x² + 33x + 130 − (2x² + 5x + 2)', 0), satir(7, 2.4, '= 28x + 128', 1, BLUE)]
    pr += kutu(8, .4, '4 · (7x + 32)', 1300)
    return K(L, Q, 'Tarla − iç bölge = yol', {3: '1. Adım • TARLA', 5: '2. Adım • İÇ BÖLGE', 7: '3. Adım • FARK'},
             pr, ['4(7x + 32)', '28(x + 8)', '2(17x + 66)', '2(7x + 16)'], 0, 8, 9,
             ['Tarlanın alanı', 'İç bölgenin alanı', 'Farkı al, çarpanlara ayır'], 'Büyük − küçük!', [5, 7],
             'Kalemli Çözüm: Tarlada yol',
             '(2x + 13)(x + 10) − (2x + 1)(x + 2) = 28x + 128 = 4(7x + 32)\nCevap: A', kutu_b=8)

# 19 · Karenin çevresi
def s19():
    L = ["Merhaba, ben Mathlemur! Isınma sorusu: karenin çevresi.",
         "Kenarı x artı iki santimetre olan karenin çevresi nedir?",
         "Birinci adım: karenin dört kenarı eşit.",
         "Dört kenarı topla: x artı iki, dört kez.",
         "İkinci adım: dağıt. Dört çarpı x, dört x. Dört çarpı iki, sekiz.",
         "Tuzak: dört x artı iki değil! Dört, ikiyi de çarpar.",
         "Cevap D: dört x artı sekiz!",
         "Unutma: çarpan, parantezin içindeki her terime dağılır!"]
    Q = ["¶Bir kenar uzunluğu {1|(x + 2) cm} olan karenin",
         "{2|çevresinin uzunluğunu} veren cebirsel ifade hangisidir?"]
    x0, y0, s = 360, 400, 360
    pr = [RE(x0, y0, s, s, fill='#dbeafe', stroke=INK, sw=5)]
    for k, (x, y, r) in enumerate([(x0 + s / 2, y0 - 18, None), (x0 + s + 70, y0 + s / 2 + 12, None),
                                   (x0 + s / 2, y0 + s + 48, None), (x0 - 70, y0 + s / 2 + 12, None)]):
        pr.append(T(x, y, 'x + 2', 40, BLUE, f='h', b0=2, d=.4 + .5 * k, pop=True))
    pr += [satir(3, .4, 'Ç = 4 · (x + 2)', 0), satir(4, .4, '= 4·x + 4·2 = 4x + 8', 1, BLUE),
           satir(5, .4, '4x + 2  ✗', 2, RED)]
    pr += kutu(6, .1, 'Ç = 4x + 8', 1300)
    return K(L, Q, 'Kenar x + 2 · çevre?', {2: '1. Adım • DÖRT KENAR', 4: '2. Adım • DAĞIT'},
             pr, ['x + 8', '4x + 2', '4x + 4', '4x + 8'], 3, 6, 7, ['Dört eşit kenar', '4·(x + 2)', 'Her terime dağıt'],
             'Çarpan her terime!', [], 'Kalemli Çözüm: Karenin çevresi',
             '4 · (x + 2) = 4x + 8\nCevap: D', fazB=2, kutu_b=6)

# 20 · Beyaz eşya geliri
def s20():
    L = ["Merhaba, ben Mathlemur! Gelir tablosu sorusu.",
         "Buzdolabı, çamaşır ve bulaşık makinesinin fiyat ve satış adetleri tabloda.",
         "Toplam gelir iki y artı üç x'in karesi. Bir bulaşık makinesi kaç lira?",
         "Birinci adım: toplam geliri aç. Dokuz x kare artı on iki x y artı dört y kare.",
         "İkinci adım: bilinenler. Buzdolabı: y çarpı iki x, iki x y.",
         "Çamaşır makinesi: x artı dört y çarpı y. x y artı dört y kare.",
         "Üçüncü adım: çıkar. Kalan dokuz x kare artı dokuz x y.",
         "Bu, bulaşık makinesinin geliri: fiyat çarpı x artı y.",
         "Dokuz x parantezine al: dokuz x çarpı x artı y. Fiyat dokuz x. Cevap D!",
         "Unutma: toplamdan bilinenleri çıkar, ortak çarpana ayır!"]
    Q = ["¶Beyaz eşyaların {1|birer adedinin fiyatları} ve {1|satış adetleri}",
         "tabloda veriliyor. Satışlardan toplam {1|(2y + 3x)² TL} gelir",
         "elde ediliyor.",
         "¶{2|1 adet bulaşık makinesinin} fiyatını veren ifade hangisi?"]
    pr = tablo(50, 380, [330, 260, 230], 90, [['Beyaz eşya', 'Fiyat (TL)', 'Adet'], ['Buzdolabı', 'y', '2x'],
                                               ['Çamaşır makinesi', 'x + 4y', 'y'], ['Bulaşık makinesi', ' ', 'x + y']])
    pr.append(T(510, 690, '?', 34, INK, b1=8, d1=1.5))
    pr += [T(885, 512, '→ 2xy', 34, BLUE, f='h', b0=4, d=.6, a='start'),
           T(885, 602, '→ xy + 4y²', 30, BROWN, f='h', b0=5, d=.8, a='start'),
           T(510, 694, '9x', 52, GREEN, f='h', b0=8, d=1.6, pop=True)]
    pr[-3]['mw'] = 180; pr[-2]['mw'] = 180
    pr += [satir(3, .6, '(3x + 2y)² = 9x² + 12xy + 4y²', 0), satir(4, .4, 'Buzdolabı: y · 2x = 2xy', 1, BLUE),
           satir(5, .4, 'Çamaşır: (x + 4y)·y = xy + 4y²', 2, BROWN),
           satir(6, .4, '9x² + 12xy + 4y² − 3xy − 4y²', 0), satir(6, 2.2, '= 9x² + 9xy', 1, BLUE),
           satir(7, .6, 'Fiyat · (x + y) = 9x · (x + y)', 2, BROWN)]
    pr += kutu(8, 1.2, 'Fiyat = 9x', 1300)
    return K(L, Q, 'Toplam gelir (2y + 3x)² · bulaşık fiyatı?', {3: '1. Adım • TOPLAMI AÇ', 4: '2. Adım • BİLİNENLER', 6: '3. Adım • ÇIKAR, AYIR'},
             pr, ['3x', '2y', '6y', '9x'], 3, 8, 9, ['Toplam geliri aç', 'Bilinen gelirleri çıkar', 'Ortak çarpana ayır'],
             'Aç · çıkar · ayır!', [6], 'Kalemli Çözüm: Beyaz eşya geliri',
             '9x² + 12xy + 4y² − (2xy + xy + 4y²) = 9x² + 9xy = 9x(x + y) → fiyat 9x\nCevap: D', kutu_b=8)

# 21 · Levhalar
def s21():
    L = ["Merhaba, ben Mathlemur! Levhalar sorusu.",
         "Mavi levhanın uzun kenarı, sarı karenin kenarına eşit.",
         "Şekil bir'in çevresi on üç x eksi beş, Şekil iki'nin çevresi on dört x artı iki. Şekil üç'ün çevresi ne?",
         "Birinci adım: mavinin kısa kenarına a, sarının kenarına s diyelim.",
         "Şekil bir: üç mavi, üç sarı. Çevre altı a artı sekiz s.",
         "Şekil iki: bir mavi fazla. Çevre sekiz a artı sekiz s.",
         "İkinci adım: farkı al. İki a, x artı yedi.",
         "Şekil bir'den: sekiz s, on üç x eksi beş eksi üç çarpı x artı yedi. Yani dört s, beş x eksi on üç.",
         "Üçüncü adım: Şekil üç'te iki mavi yatık. Uzunluk iki s, yükseklik a.",
         "Çevre: dört s artı iki a. Beş x eksi on üç artı x artı yedi.",
         "Altı x eksi altı, yani altı çarpı x eksi bir. Cevap D!",
         "Unutma: iki çevrenin farkı tek bir levhayı yakalar!"]
    Q = ["¶Mavi levhanın {1|uzun kenarı}, sarı kare levhanın {1|bir kenarına}",
         "eşittir. Levhalarla Şekil I, II ve III oluşturuluyor.",
         "Ç(I) = {2|13x − 5} cm, Ç(II) = {2|14x + 2} cm.",
         "¶{2|Şekil III'ün çevresi} kaç cm'dir?"]
    a, s = 40, 110; pr = []
    def sira(x, y, dizi):
        out = []
        for ch in dizi:
            w = a if ch == 'M' else s
            out.append(RE(x, y, w, s, fill='#5ecbf0' if ch == 'M' else '#fdf6a3', stroke=INK, sw=3)); x += w
        return out
    pr += sira(80, 370, 'MSMSMS') + [T(80 + 225, 512, 'Şekil I', 26, '#6b7280')]
    pr += sira(80, 545, 'MSMSMSM') + [T(80 + 245, 687, 'Şekil II', 26, '#6b7280')]
    pr += [RE(170, 725, s, a, fill='#5ecbf0', stroke=INK, sw=3), RE(170 + s, 725, s, a, fill='#5ecbf0', stroke=INK, sw=3),
           T(280, 800, 'Şekil III', 26, '#6b7280'),
           T(600, 420, 'a', 34, BLUE, f='h', b0=3, d=1.0, pop=True), T(660, 430, '= kısa', 26, BLUE, b0=3, d=1.0, a='start'),
           T(600, 480, 's', 34, BROWN, f='h', b0=3, d=1.8, pop=True), T(660, 490, '= kare kenar', 26, BROWN, b0=3, d=1.8, a='start'),
           T(280, 715, '2s', 30, GREEN, f='h', b0=8, d=1.0, pop=True), T(140, 755, 'a', 30, GREEN, f='h', b0=8, d=1.6, pop=True)]
    pr += [satir(4, .6, 'Ç(I) = 6a + 8s = 13x − 5', 0), satir(5, .4, 'Ç(II) = 8a + 8s = 14x + 2', 1, BLUE),
           satir(6, .4, '2a = x + 7', 2, BROWN),
           satir(7, .8, '8s = 13x − 5 − 3(x + 7)', 0), satir(7, 3.2, '4s = 5x − 13', 1, BLUE),
           satir(8, .6, 'Ç(III) = 2·(2s + a) = 4s + 2a', 0), satir(9, .8, '= 5x − 13 + x + 7', 1, BLUE)]
    pr += kutu(10, .1, '6x − 6 = 6(x − 1)', 1300)
    return K(L, Q, 'Ç(I) = 13x − 5 · Ç(II) = 14x + 2 · Ç(III)?', {3: '1. Adım • İSİM VER', 6: '2. Adım • FARKI AL', 8: '3. Adım • ŞEKİL III'},
             pr, ['x + 7', '11x − 9', '6(x + 1)', '6(x − 1)'], 3, 10, 11,
             ['Kenarlara isim ver', 'Çevre farkı = 2a', 'Ç(III) = 4s + 2a'], 'Fark tek levhayı yakalar!', [7, 8],
             'Kalemli Çözüm: Levhalar',
             'Ç(I) = 6a + 8s, Ç(II) = 8a + 8s → 2a = x + 7, 4s = 5x − 13\nÇ(III) = 4s + 2a = 6x − 6 = 6(x − 1)\nCevap: D', kutu_b=10)

# 22 · Küpten kesilen parça
def s22():
    L = ["Merhaba, ben Mathlemur! Küpten kesilen parça sorusu.",
         "Ayrıtı iki x artı beş olan küpten yüksekliği beş santim olan bir parça kesiliyor.",
         "Parçalar sarı yüzleri çakışacak şekilde konuyor. Görünen sarı alan ne?",
         "Birinci adım: kalan büyük blok. Yüksekliği iki x artı beş eksi beş, iki x.",
         "Sarı yüzü iki x artı beş genişliğinde, iki x yüksekliğinde.",
         "İkinci adım: yatırılan ince parçanın sarı yüzü beş santim yüksekliğinde.",
         "Büyük bloğun sarı yüzünün alttaki beş santimini kapatıyor.",
         "Üçüncü adım: görünen yükseklik iki x eksi beş. Genişlik iki x artı beş.",
         "Alan: iki x artı beş çarpı iki x eksi beş. İki kare farkı!",
         "Dört x kare eksi yirmi beş. Cevap D!",
         "Unutma: kapanan kısmı çıkar, iki kare farkını yakala!"]
    Q = ["¶Bir ayrıtı {1|(2x + 5) cm} olan küpten {1|yüksekliği 5 cm} olan",
         "kare dik prizma biçiminde bir parça kesiliyor. İki parça,",
         "{1|sarı yan yüzleri çakışacak} biçimde Şekil II'deki gibi konuyor.",
         "¶Şekil II'de {2|görünen sarı bölgenin} alanı kaç cm²'dir?"]
    KA, AC, SA = '#9a6a3f', '#b98a5c', '#facc15'
    pr = kutu3(90, 470, 230, 190, 90, 70, on=KA, ust=AC, yan=SA)
    pr += kutu3(90, 432, 230, 34, 90, 70, on=KA, ust=AC, yan=SA)
    pr += [T(205, 730, 'Şekil I', 28, '#6b7280'), T(450, 395, '5 cm', 28, INK, f='h')]
    pr += kutu3(560, 500, 200, 200, 80, 64, on=KA, ust=AC, yan=SA)
    pr += [PG([(760, 700), (840, 636), (1010, 636), (930, 700)], AC), PG([(760, 700), (930, 700), (930, 730), (760, 730)], KA),
           PG([(930, 700), (1010, 636), (1010, 666), (930, 730)], KA)]
    pr += [T(720, 790, 'Şekil II', 28, '#6b7280'),
           PG([(760, 500), (840, 436), (840, 636), (760, 700)], 'rgba(22,163,74,.35)', GREEN, 4, b0=7, d=.4),
           T(870, 470, '2x', 34, BLUE, f='h', b0=3, d=1.6, pop=True), T(890, 560, '2x − 5', 32, GREEN, f='h', b0=7, d=.8, pop=True),
           T(960, 760, '5 cm kapanır', 26, BROWN, f='h', b0=6, d=.4, pop=True)]
    pr += [satir(3, .8, 'Blok yüksekliği: 2x + 5 − 5 = 2x', 0), satir(4, .4, 'Sarı yüz: (2x + 5) × 2x', 1, BLUE),
           satir(6, .4, 'Alttan 5 cm kapanır', 2, BROWN),
           satir(7, .6, 'Görünen: (2x + 5)(2x − 5)', 0), satir(8, .8, '(a + b)(a − b) = a² − b²', 1, BLUE)]
    pr += kutu(9, .1, '4x² − 25', 1300)
    return K(L, Q, 'Küp 2x + 5 · 5 cm kesildi · sarı alan?', {3: '1. Adım • KALAN BLOK', 5: '2. Adım • KAPANAN KISIM', 7: '3. Adım • İKİ KARE FARKI'},
             pr, ['4x² − 20x + 25', '4x² − 10x', 'x² − 10x + 25', '4x² − 25'], 3, 9, 10,
             ['Kalan bloğun yüksekliği 2x', 'Alttan 5 cm kapanır', '(2x + 5)(2x − 5)'], 'Kapananı çıkar · iki kare farkı!', [7],
             'Kalemli Çözüm: Küpten kesilen parça',
             'Görünen sarı: (2x + 5) · (2x − 5) = 4x² − 25\nCevap: D', kutu_b=9)

# 23 · ABCD karesi
def s23():
    L = ["Merhaba, ben Mathlemur! Kareyi parçalarına ayıralım.",
         "ABCD karesi dört eş sarı dikdörtgen, alanı dört y kare olan yeşil kare ve alanı dört x kare olan mavi kareden oluşuyor.",
         "Bir sarı dikdörtgenin alanı ne?",
         "Birinci adım: yeşil karenin kenarı. Dört y karenin karekökü, iki y.",
         "Mavi karenin kenarı, dört x karenin karekökü, iki x.",
         "İkinci adım: sarının kısa kenarı yeşile komşu: iki y.",
         "Mavinin kenarına iki sarı uzun kenar sığıyor. Uzun kenar x.",
         "Üçüncü adım: alan, iki y çarpı x, iki x y. Cevap C!",
         "Unutma: kenarları komşu parçalardan oku!"]
    Q = ["¶ABCD karesi; {1|dört eş sarı dikdörtgen}, alanı {1|4y² cm²} olan",
         "yeşil kare ve alanı {1|4x² cm²} olan mavi kareden oluşuyor.",
         "¶Bir {2|sarı dikdörtgenin alanı} kaç cm²'dir?"]
    g, Lg, x0, y0 = 90, 200, 290, 380
    pr = [RE(x0, y0, g, g, fill='#7bc142', stroke=INK, sw=3), T(x0 + g / 2, y0 + g / 2 + 12, 'Y', 32, INK),
          RE(x0 + g, y0, Lg, g, fill='#fdf6a3', stroke=INK, sw=3), RE(x0 + g + Lg, y0, Lg, g, fill='#fdf6a3', stroke=INK, sw=3),
          RE(x0, y0 + g, g, Lg, fill='#fdf6a3', stroke=INK, sw=3), RE(x0, y0 + g + Lg, g, Lg, fill='#fdf6a3', stroke=INK, sw=3),
          RE(x0 + g, y0 + g, 2 * Lg, 2 * Lg, fill='#7dd3fc', stroke=INK, sw=3), T(x0 + g + Lg, y0 + g + Lg + 14, 'M', 44, INK),
          T(x0 + g + Lg / 2, y0 + g / 2 + 12, 'S', 32, INK), T(x0 + g + 1.5 * Lg, y0 + g / 2 + 12, 'S', 32, INK),
          T(x0 + g / 2, y0 + g + Lg / 2 + 12, 'S', 32, INK), T(x0 + g / 2, y0 + g + 1.5 * Lg + 12, 'S', 32, INK),
          T(x0 - 22, y0 - 12, 'A', 32, INK), T(x0 + g + 2 * Lg + 24, y0 - 12, 'D', 32, INK),
          T(x0 - 22, y0 + g + 2 * Lg + 36, 'B', 32, INK), T(x0 + g + 2 * Lg + 24, y0 + g + 2 * Lg + 36, 'C', 32, INK),
          T(x0 + g / 2, y0 - 16, '2y', 32, BLUE, f='h', b0=3, d=1.6, pop=True),
          T(x0 + g + Lg, y0 + g + 2 * Lg + 46, '2x', 36, BLUE, f='h', b0=4, d=1.2, pop=True),
          T(x0 + g + 2 * Lg + 50, y0 + g / 2 + 12, '2y', 32, BROWN, f='h', b0=5, d=.8, pop=True),
          T(x0 + g + Lg / 2, y0 + g + 40, 'x', 34, BROWN, f='h', b0=6, d=1.4, pop=True),
          T(x0 + g + 1.5 * Lg, y0 + g + 40, 'x', 34, BROWN, f='h', b0=6, d=1.8, pop=True)]
    pr += [satir(3, .8, 'Yeşil: 4y²  →  kenar 2y', 0), satir(4, .4, 'Mavi: 4x²  →  kenar 2x', 1, BLUE),
           satir(5, .6, 'Sarı kısa kenar = 2y', 0), satir(6, .8, '2 · uzun = 2x  →  uzun = x', 1, BLUE)]
    pr += kutu(7, .6, 'Sarı = 2y · x = 2xy', 1300)
    return K(L, Q, 'Yeşil 4y² · mavi 4x² · sarı alan?', {3: '1. Adım • KAREKÖK', 5: '2. Adım • SARININ KENARLARI', 7: '3. Adım • ALAN'},
             pr, ['6xy', '4xy', '2xy', 'xy'], 2, 7, 8, ['Karelerin kenarını bul', 'Sarının kenarlarını oku', '2y · x = 2xy'],
             'Komşudan oku!', [5], 'Kalemli Çözüm: ABCD karesi',
             'Yeşil kenar 2y, mavi kenar 2x → sarı 2y × x = 2xy\nCevap: C', kutu_b=7)

SORULAR = {10: s10, 11: s11, 12: s12, 13: s13, 14: s14, 15: s15, 16: s16, 17: s17, 18: s18, 19: s19, 20: s20, 21: s21, 22: s22, 23: s23}
