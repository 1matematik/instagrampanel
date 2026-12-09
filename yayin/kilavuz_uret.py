#!/usr/bin/env python3
"""KILAVUZ ÇİZGİ serisi (cebirsel ifadeler, 6 soru). Beyaz/berrak tema, soru ön planda, Matlemur küçük ve arada görünür.
Akış: soru okunur (fosforlu kalem) → kırmızı kılavuz çizgiler → parçala, say → cebirsel ifade → doğru şık.
Kullanım: python3 yayin/kilavuz_uret.py [1 2 ...]   → icerik/kilavuz-0N/ (durum taslak)"""
import os, sys, json
sys.path.insert(0, os.path.dirname(__file__))
import mufredat_uret as MU
import kok_uret as K
R = K.R

INK, RED, HL, BLUE, BLUE2, YEL, GRN = '#1d2433', '#e5383b', '#ffe45c', '#8fd3f4', '#4fb3e6', '#fbef8a', '#2e9e5b'

def mavi(x, y, w, h, **k): return dict(t='rect', x=x, y=y, w=w, h=h, fill=BLUE, stroke=INK, sw=3, **k)
def kutu(x, y, w, h, fill='#ffffff', **k): return dict(t='rect', x=x, y=y, w=w, h=h, fill=fill, stroke=INK, sw=3, **k)
def cizgi(x1, y1, x2, y2, b0, d=0, c=RED, w=7, **k): return dict(t='line', x1=x1, y1=y1, x2=x2, y2=y2, c=c, w=w, b0=b0, d=d, **k)
def yazi(x, y, txt, s=34, c=INK, **k): return dict(t='text', x=x, y=y, txt=txt, s=s, c=c, **k)
def parlat(x, y, w, h, b0, c=HL, op=.55, **k): return dict(t='rect', x=x, y=y, w=w, h=h, fill=c, stroke='none', sw=0, op=op, b0=b0, **k)

# --------------------------------------------------------------------------- 6 soru
def s1():
    L = ["Merhaba, ben Matlemur! Bu cebirsel ifade sorusunu kılavuz çizgilerle çözeceğiz.",
         "Önce soruyu okuyalım, önemli yerleri işaretleyelim.",
         "Kenar üç x. Beyaz karton bir santim yukarı, bir santim sola kaydı.",
         "Şimdi kırmızı kılavuz çizgilerle kenarları uzat.",
         "Görünen mavi, iki şeride ayrıldı: sağda bir şerit, altta bir şerit.",
         "Sağdaki şeridin eni bir, boyu üç x. Alanı üç x.",
         "Alttaki şeridin eni bir, boyu üç x eksi bir. Alanı üç x eksi bir.",
         "Topla: üç x artı üç x eksi bir, altı x eksi bir. Cevap A!",
         "Kenarları uzat, parçala, topla. Bu kadar basit!",
         "Yarın yine buluşalım!"]
    Q = ["Kenarları [[3x cm]] olan kare biçimli beyaz ve mavi",
         "kartonlar üst üste çakışık. Mavi sabit kalırken beyaz",
         "karton [[1 cm yukarı]] ve [[1 cm sola]] kaydırılıyor.",
         "[[Görünen mavi bölgenin alanı]] hangisidir?"]
    bx, by, S, d = 400, 860, 380, 50
    it = [mavi(bx, by, S, S, b0=0), kutu(bx - d, by - d, S, S, b0=0),
          yazi(bx - d + S / 2, by - d - 18, '3x cm', 34), yazi(bx - d - 58, by - d + S / 2 + 12, '3x cm', 34),
          yazi(bx - d + S / 2, by - d + S / 2 + 12, 'Beyaz', 36, '#8a93a6'),
          yazi(bx + S + 62, by - d / 2 + 10, '↑ 1', 30, RED, b0=2), yazi(bx - d - 20, by + S + 36, '← 1', 30, RED, b0=2),
          cizgi(bx - d + S, by - d - 40, bx - d + S, by + S + 40, 3), cizgi(bx - d - 40, by - d + S, bx + S + 40, by - d + S, 3, .4),
          cizgi(bx, by - d - 40, bx, by + S + 40, 3, .8, w=4, dash=1), cizgi(bx - d - 40, by, bx + S + 40, by, 3, 1.1, w=4, dash=1),
          parlat(bx - d + S, by, d, S, 5, '#ff9f1c', op=.85), yazi(bx + S + 34, by + S / 2, '3x', 32, '#c2410c', b0=5), yazi(bx + S - d / 2, by - 14, '1', 30, '#c2410c', b0=5),
          parlat(bx, by - d + S, S - d, d, 6, '#ff70a6', op=.85), yazi(bx + (S - d) / 2, by + S + 40, '3x − 1', 32, '#be185d', b0=6), yazi(bx - 22, by + S - d / 2 + 10, '1', 30, '#be185d', b0=6)]
    E = [(5, 'Sağ şerit:  1 · 3x = 3x', '#c2410c'), (6, 'Alt şerit:  1 · (3x − 1) = 3x − 1', '#be185d'),
         (7, 'Mavi = 3x + 3x − 1 = 6x − 1', GRN)]
    return dict(L=L, Q=Q, items=it, eqs=E, opts=['6x − 1', '3x(3x + 2)', '3x(3x − 2)', '6(x + 1)'], dogru=0, cev=7,
                baslik='Kaydırılmış kartonlar')

def s2():
    L = ["Merhaba, ben Matlemur! Kılavuz çizgilerle bir alan sorusu çözüyoruz.",
         "Soruyu okuyalım: karenin alanı otuz altı x kare, üç bölgenin alanı eşit.",
         "Otuz altı x kare, altı x çarpı altı x. Karenin kenarı altı x.",
         "Kırmızı kılavuz çizgileri uzat: kare altı eş parçaya bölündü.",
         "Her parçanın eni iki x, boyu üç x. Her biri altı x kare.",
         "Mavi iki parça, sarı iki parça, beyaz iki parça. Hepsi eşit!",
         "Sarı dikdörtgen: eni dört x, boyu üç x.",
         "Çevre: iki çarpı dört x artı üç x, on dört x. Cevap C!",
         "Kenarları uzat, parçaları say. Bu kadar basit!",
         "Yarın yine buluşalım!"]
    Q = ["Alanı [[36x² cm²]] olan kare, alanları [[birbirine eşit]]",
         "mavi, sarı ve beyaz üç dikdörtgene ayrılıyor.",
         "[[Sarı dikdörtgenin çevresi]] hangisidir?"]
    X0, Y0, S = 270, 780, 540; c = S / 3; r = S / 2
    it = [mavi(X0, Y0, c, S, b0=0), dict(kutu(X0 + c, Y0, 2 * c, r, YEL), b0=0), kutu(X0 + c, Y0 + r, 2 * c, r, b0=0),
          yazi(X0 + c / 2, Y0 + r + 12, 'Mavi', 32, '#1e5f87'), yazi(X0 + 2 * c, Y0 + r / 2 + 12, 'Sarı', 32, '#8a7a10'),
          yazi(X0 + 2 * c, Y0 + 1.5 * r + 12, 'Beyaz', 32, '#8a93a6'),
          yazi(X0 + S / 2, Y0 - 18, '6x', 36, INK, b0=2), yazi(X0 - 44, Y0 + S / 2 + 12, '6x', 36, INK, b0=2),
          cizgi(X0 - 30, Y0 + r, X0 + S + 30, Y0 + r, 3), cizgi(X0 + 2 * c, Y0 - 30, X0 + 2 * c, Y0 + S + 30, 3, .4)]
    for i in range(3):
        for j in range(2):
            it.append(yazi(X0 + c * i + c / 2, Y0 + r * j + r / 2 + 60, 'A', 40, RED, b0=4, d=.15 * (i + 3 * j)))
    it += [yazi(X0 + c / 2, Y0 + S + 40, '2x', 32, '#c2410c', b0=4), yazi(X0 + S + 40, Y0 + r / 2 + 12, '3x', 32, '#c2410c', b0=4),
           dict(t='rect', x=X0 + c, y=Y0, w=2 * c, h=r, fill='none', stroke=GRN, sw=10, b0=6),
           yazi(X0 + 2 * c, Y0 - 52, '4x', 36, GRN, b0=6)]
    E = [(2, '36x² = 6x · 6x  →  kenar 6x', INK), (4, 'Bir parça: 2x · 3x = 6x²', '#c2410c'),
         (6, 'Sarı: 4x ve 3x', '#8a7a10'), (7, 'Çevre = 2 · (4x + 3x) = 14x', GRN)]
    return dict(L=L, Q=Q, items=it, eqs=E, opts=['24x', '20x', '14x', '7x'], dogru=2, cev=7, baslik='Eşit alanlı üç bölge')

def s3():
    L = ["Merhaba, ben Matlemur! Bu soruda kâğıt kesip kare yapıyoruz.",
         "Soruyu okuyalım: parçalar birleşince alanı on altı x kare olan kare çıkıyor.",
         "On altı x kare, dört x çarpı dört x. Karenin kenarı dört x.",
         "Kılavuz çizgilerle kareyi dört eş küçük kareye böl.",
         "Küçük karenin kenarı, dört x'in yarısı: iki x.",
         "Dikdörtgene de kılavuz çiz: o da dört küçük kare, yan yana.",
         "Dikdörtgenin uzun kenarı sekiz x, kısa kenarı iki x.",
         "Çevre: iki çarpı sekiz x artı iki x, yirmi x. Cevap B!",
         "Kesip birleştirmek alanı değiştirmez. Kareleri say, yeter!",
         "Yarın yine buluşalım!"]
    Q = ["Dikdörtgen bir kâğıt, Şekil I'deki gibi [[kesiliyor]]. Parçalar",
         "birleştirilince [[alanı 16x² cm²]] olan bir [[kare]] (Şekil II) oluşuyor.",
         "[[Dikdörtgenin çevresi]] hangisidir?"]
    u = 140; X0, Y0 = 260, 790
    P = lambda *p: ' '.join(f'{a},{b}' for a, b in p)
    it = [dict(t='poly', pts=P((X0, Y0), (X0 + 2 * u, Y0), (X0 + u, Y0 + u), (X0, Y0 + u)), fill=YEL, stroke=INK, sw=3, b0=0),
          dict(t='poly', pts=P((X0 + 2 * u, Y0), (X0 + 3 * u, Y0), (X0 + 3 * u, Y0 + u), (X0 + u, Y0 + u)), fill=YEL, stroke=INK, sw=3, b0=0),
          kutu(X0 + 3 * u, Y0, u, u, YEL, b0=0), yazi(X0 + 2 * u, Y0 + u + 44, 'Şekil I', 30, '#55607a'),
          cizgi(X0 + 2 * u, Y0, X0 + u, Y0 + u, 0, c=INK, w=3, dash=1), cizgi(X0 + 3 * u, Y0, X0 + 3 * u, Y0 + u, 0, c=INK, w=3, dash=1)]
    SX, SY = 400, 1050
    it += [kutu(SX, SY, 2 * u, 2 * u, YEL, b0=0), cizgi(SX, SY + u, SX + u, SY + u, 0, c=INK, w=3), cizgi(SX + u, SY + u, SX + u, SY + 2 * u, 0, c=INK, w=3),
           cizgi(SX + u, SY + u, SX + 2 * u, SY, 0, c=INK, w=3), yazi(SX + u, SY + 2 * u + 44, 'Şekil II', 30, '#55607a'),
           yazi(SX + u, SY - 16, '4x', 34, INK, b0=2), yazi(SX - 40, SY + u + 12, '4x', 34, INK, b0=2),
           cizgi(SX + u, SY - 20, SX + u, SY + u, 3), cizgi(SX + u, SY + u, SX + 2 * u + 20, SY + u, 3, .4),
           yazi(SX + u / 2, SY + u / 2 + 12, '2x', 32, RED, b0=4), yazi(SX + 1.5 * u, SY + u / 2 + 12, '2x', 32, RED, b0=4, d=.1),
           yazi(SX + u / 2, SY + 1.5 * u + 12, '2x', 32, RED, b0=4, d=.2), yazi(SX + 1.5 * u, SY + 1.5 * u + 12, '2x', 32, RED, b0=4, d=.3),
           cizgi(X0 + u, Y0 - 20, X0 + u, Y0 + u + 20, 5), cizgi(X0 + 2 * u, Y0 - 20, X0 + 2 * u, Y0 + u + 20, 5, .3)]
    for k in range(4):
        it.append(yazi(X0 + u * k + u / 2, Y0 + u / 2 + 12, '□', 34, RED, b0=5, d=.5 + .15 * k))
    it += [yazi(X0 + 2 * u, Y0 - 18, '8x', 36, GRN, b0=6), yazi(X0 + 4 * u + 40, Y0 + u / 2 + 12, '2x', 34, GRN, b0=6)]
    E = [(2, '16x² = 4x · 4x  →  kenar 4x', INK), (4, 'Küçük kare kenarı: 4x ÷ 2 = 2x', RED),
         (6, 'Dikdörtgen: 4 · 2x = 8x  ve  2x', '#8a7a10'), (7, 'Çevre = 2 · (8x + 2x) = 20x', GRN)]
    return dict(L=L, Q=Q, items=it, eqs=E, opts=['40x', '20x', '16x', '10x'], dogru=1, cev=7, baslik='Kesip kare yapmak')

def s4():
    L = ["Merhaba, ben Matlemur! On iki kâğıt şeridi kılavuz çizgiyle hesaplıyoruz.",
         "Soruyu okuyalım: kısa kenarlar x, en üstteki uzun kenar x artı iki, her biri iki santim uzuyor.",
         "Uzun kenarlar: x artı iki, x artı dört, böyle gider, sonuncusu x artı yirmi dört.",
         "Kırmızı kılavuz çizgiyi x hizasından aşağı indir.",
         "Soldaki parçalar on iki tane x'e x kare: on iki x kare.",
         "Sağda kalan fazlalıkların eni x, boyları iki, dört, altı, yirmi dörde kadar.",
         "İki artı yirmi dört, yirmi altı. Altı çift var: yüz elli altı.",
         "Fazlalıklar yüz elli altı x. Alan: on iki x kare artı yüz elli altı x. Cevap D!",
         "Kılavuz çizgi, karmaşık şekli iki kolay parçaya ayırdı!",
         "Yarın yine buluşalım!"]
    Q = ["[[Kısa kenarları x cm]] olan [[12 dikdörtgen]] kâğıt, uzun",
         "kenarlarından çakıştırılıyor. En üstteki uzun kenar [[(x + 2) cm]],",
         "sonraki her kâğıt [[2 cm daha uzun]].",
         "[[Şeklin bir yüzünün alanı]] hangisidir?"]
    X0, Y0, h, xs, st = 330, 800, 44, 44, 28
    it = []
    for k in range(12):
        it.append(mavi(X0, Y0 + k * h, xs + st * (k + 1), h, b0=0, d=.04 * k, st=1))
    it += [yazi(X0 + (xs + st) / 2, Y0 - 16, 'x + 2', 30, INK), yazi(X0 - 30, Y0 + h / 2 + 10, 'x', 30, INK),
           yazi(X0 + (xs + 12 * st) / 2 + 20, Y0 + 12 * h + 40, 'x + 24', 30, INK, b0=2),
           cizgi(X0 + xs, Y0 - 30, X0 + xs, Y0 + 12 * h + 20, 3),
           parlat(X0, Y0, xs, 12 * h, 4, '#ff9f1c'), yazi(X0 - 70, Y0 + 6 * h + 10, '12x²', 34, '#c2410c', b0=4)]
    for k in range(1, 12):
        it.append(cizgi(X0 + xs + st * k, Y0 + (k - 1) * h, X0 + xs + st * k, Y0 + 12 * h, 5, .05 * k, w=3, c='#f28482'))
    for k in (0, 1, 11):
        it.append(yazi(X0 + xs + st * (k + 1) + 34, Y0 + k * h + h / 2 + 10, str(2 * (k + 1)), 26, '#be185d', b0=5, d=.2))
    E = [(4, '12 kare:  12 · x · x = 12x²', '#c2410c'), (6, '2 + 4 + … + 24 = 6 · 26 = 156', '#be185d'),
         (7, 'Alan = 12x² + 156x', GRN)]
    return dict(L=L, Q=Q, items=it, eqs=E, opts=['24x² + 312x', '24x² + 156', '12x² + 312', '12x² + 156x'], dogru=3, cev=7,
                baslik='12 kâğıt şerit')

def s5():
    L = ["Merhaba, ben Matlemur! Panodaki boşlukları kılavuz çizgilerle parçalıyoruz.",
         "Soruyu okuyalım: üç eş mavi kare, örtüşen yerler bir santimetrekare.",
         "Boş bölgelerin alanı altı x kare artı otuz altı x artı elli dört.",
         "Kırmızı kılavuz çizgilerle mavi kenarları uzat.",
         "Boş bölgeler altı eş kareye ayrıldı!",
         "Altıya böl: x kare artı altı x artı dokuz. Bu, x artı üçün karesi.",
         "Küçük karenin kenarı x artı üç. Mavi karenin kenarı bir fazla: x artı dört.",
         "Pano kenarı: x artı dört, artı iki kere x artı üç: üç x artı on.",
         "Çevre dört katı: on iki x artı kırk. Cevap A!",
         "Yarın yine buluşalım!"]
    Q = ["Kare bir panoya [[üç eş mavi kare]] köşegen boyunca yerleştiriliyor.",
         "Üst üste gelen yerler [[1 cm²]] alanlı kareler.",
         "[[Boş bölgelerin alanı 6x² + 36x + 54 cm²]].",
         "[[Panonun çevresi]] hangisidir?"]
    a, o = 220, 40; S = 3 * a - 2 * o; X0, Y0 = 540 - S / 2, 790
    it = [kutu(X0, Y0, S, S, b0=0)]
    for k in range(3):
        it.append(dict(mavi(X0 + k * (a - o), Y0 + k * (a - o), a, a, b0=0), op=.85))
    for k in (1, 2):
        it.append(dict(t='rect', x=X0 + k * (a - o), y=Y0 + k * (a - o), w=o, h=o, fill=BLUE2, stroke=INK, sw=2, b0=0))
    it += [cizgi(X0 + 2 * a - o, Y0 - 25, X0 + 2 * a - o, Y0 + S + 25, 3), cizgi(X0 - 25, Y0 + a - o, X0 + S + 25, Y0 + a - o, 3, .3),
           cizgi(X0 + a - o, Y0 - 25, X0 + a - o, Y0 + S + 25, 3, .6), cizgi(X0 - 25, Y0 + 2 * a - o, X0 + S + 25, Y0 + 2 * a - o, 3, .9)]
    m = a - o
    kareler = [(X0 + a, Y0), (X0 + a + m, Y0), (X0 + a + m, Y0 + m), (X0, Y0 + a), (X0, Y0 + a + m), (X0 + m, Y0 + a + m)]
    for i, (x, y) in enumerate(kareler):
        it.append(parlat(x + 6, y + 6, m - 12, m - 12, 4, '#ffd6a5', d=.15 * i, op=.9))
        it.append(yazi(x + m / 2, y + m / 2 + 12, str(i + 1), 36, '#c2410c', b0=4, b1=6, d=.15 * i))
        it.append(yazi(x + m / 2, y + m / 2 + 12, 'x+3', 32, '#c2410c', b0=6))
    it += [yazi(X0 + a / 2, Y0 - 16, 'x+4', 30, GRN, b0=6), yazi(X0 + a + m, Y0 - 16, '2(x+3)', 30, GRN, b0=7)]
    E = [(2, 'Boş = 6x² + 36x + 54', INK), (5, '6 kare:  6(x² + 6x + 9) = 6(x + 3)²', '#c2410c'),
         (6, 'Mavi kenar = x + 3 + 1 = x + 4', '#1e5f87'), (7, 'Pano kenarı = x + 4 + 2(x + 3) = 3x + 10', INK),
         (8, 'Çevre = 4(3x + 10) = 12x + 40', GRN)]
    return dict(L=L, Q=Q, items=it, eqs=E, opts=['12x + 40', '12x + 36', '12x + 32', '12x + 28'], dogru=0, cev=8, baslik='Panodaki boşluklar')

def s6():
    L = ["Merhaba, ben Matlemur! Beyaz ve mavi bölgeleri kılavuz çizgilerle sayıyoruz.",
         "Soruyu okuyalım: sekiz eş beyaz kare, dört eş mavi bölge.",
         "Beyaz karenin alanı dört x kare artı sekiz x artı dört; bu, iki x artı ikinin karesi.",
         "Beyaz karenin kenarı iki x artı iki, yani iki kere x artı bir.",
         "Kırmızı kılavuz çizgilerle her beyaz kareyi dörde böl.",
         "Küçük karelerin kenarı x artı bir. Bütün kâğıt küçük karelere ayrıldı.",
         "Say: bir beyaz kare dört küçük kare, bir mavi bölge sekiz küçük kare.",
         "Mavi bölge: sekiz çarpı x artı birin karesi. Cevap B!",
         "Kılavuz çizgiyle say, formül ezberleme!",
         "Yarın yine buluşalım!"]
    Q = ["Kare bir kâğıt [[sekiz eş beyaz kare]] ve [[dört eş mavi]]",
         "bölgeye ayrılıyor. Beyaz karelerden her birinin",
         "alanı [[(4x² + 8x + 4) cm²]].",
         "[[Mavi bölgelerden birinin alanı]] hangisidir?"]
    w = 140; h = w / 2; X0, Y0 = 260, 790; S = 4 * w
    P = lambda *p: ' '.join(f'{X0 + a * h},{Y0 + b * h}' for a, b in p)
    it = [kutu(X0, Y0, S, S, b0=0)]
    mv = [P((0, 0), (3, 0), (3, 2), (2, 2), (2, 3), (0, 3)), P((5, 0), (8, 0), (8, 3), (6, 3), (6, 2), (5, 2)),
          P((0, 5), (2, 5), (2, 6), (3, 6), (3, 8), (0, 8)), P((6, 5), (8, 5), (8, 8), (5, 8), (5, 6), (6, 6))]
    for p in mv: it.append(dict(t='poly', pts=p, fill=BLUE, stroke=INK, sw=3, b0=0))
    for (a, b) in [(2, 2), (4, 2), (2, 4), (4, 4), (3, 0), (3, 6), (0, 3), (6, 3)]:
        it.append(kutu(X0 + a * h, Y0 + b * h, w, w, b0=0))
    it.append(parlat(X0 + 3 * h, Y0, w, w, 2, '#ffd6a5', op=.8))
    it.append(yazi(X0 + 4 * h, Y0 - 14, '2x + 2', 30, '#c2410c', b0=3))
    for k in range(1, 8):
        it.append(cizgi(X0 + k * h, Y0 - 20, X0 + k * h, Y0 + S + 20, 4, .06 * k, w=4))
        it.append(cizgi(X0 - 20, Y0 + k * h, X0 + S + 20, Y0 + k * h, 4, .5 + .06 * k, w=4))
    it.append(yazi(X0 + h / 2, Y0 + S + 40, 'x+1', 28, RED, b0=5))
    sayi = [(3, 0), (4, 0), (3, 1), (4, 1)]
    for i, (a, b) in enumerate(sayi): it.append(yazi(X0 + a * h + h / 2, Y0 + b * h + h / 2 + 10, str(i + 1), 28, '#c2410c', b0=6, d=.15 * i))
    for i, (a, b) in enumerate([(5, 5), (6, 5), (7, 5), (7, 6), (7, 7), (6, 7), (5, 7), (6, 6)]):
        it.append(yazi(X0 + a * h + h / 2, Y0 + b * h + h / 2 + 10, str(i + 1), 28, '#1e5f87', b0=6, d=1 + .15 * i))
    E = [(2, '4x² + 8x + 4 = (2x + 2)²', INK), (3, 'kenar = 2x + 2 = 2(x + 1)', '#c2410c'),
         (5, 'küçük kare kenarı = x + 1', RED), (6, 'beyaz = 4 küçük kare,  mavi = 8 küçük kare', '#1e5f87'),
         (7, 'Mavi = 8(x + 1)²', GRN)]
    return dict(L=L, Q=Q, items=it, eqs=E, opts=['6(x + 1)²', '8(x + 1)²', '4(x + 2)²', '2(x + 2)²'], dogru=1, cev=7,
                baslik='Beyaz ve mavi bölgeler')

SORULAR = [s1, s2, s3, s4, s5, s6]

# --------------------------------------------------------------------------- şablon
JS = r"""
const CFG=/*CFG*/; const B=CFG.beats, N=B.length;
const beatAt=t=>{let k=0;for(let i=0;i<N;i++)if(t>=B[i])k=i;return k};
const Q=el('g',{}), FIG=el('g',{}), EQ=el('g',{}), OPT=el('g',{}), MG=el('g',{}), SUB=el('g',{});
// üst bant
el('rect',{x:40,y:46,width:1000,height:76,rx:38,fill:'#ffffff',stroke:'#dfe5ee','stroke-width':3});
T('MATLEMUR',170,98,32,'#e0a100'); T('KILAVUZ ÇİZGİ',440,98,32,'#e5383b');
T('Soru '+CFG.no+' / 6',880,98,32,'#55607a'); el('line',{x1:620,y1:66,x2:620,y2:102,stroke:'#dfe5ee','stroke-width':3});
// soru kartı
const QY=160, QH=CFG.Q.length*56+48;
el('rect',{x:40,y:QY,width:1000,height:QH,rx:26,fill:'#ffffff',stroke:'#dfe5ee','stroke-width':3},Q);
const HLs=[];
CFG.Q.forEach((ln,i)=>{const parts=ln.split(/(\[\[.*?\]\])/).filter(s=>s);let plain='',spans=[];
  parts.forEach(p=>{if(p.startsWith('[[')){const s=p.slice(2,-2);spans.push([plain.length,plain.length+s.length]);plain+=s}else plain+=p});
  const y=QY+58+i*56; const g=el('g',{},Q); const hlg=el('g',{},g);
  const t=el('text',{x:70,y,'font-size':36,fill:'#1d2433','font-weight':600},g); t.textContent=plain;
  const w=t.getComputedTextLength(); if(w>940){t.setAttribute('textLength',940);t.setAttribute('lengthAdjust','spacingAndGlyphs')}
  spans.forEach(([a,b])=>{const x0=t.getStartPositionOfChar(a).x, x1=t.getEndPositionOfChar(b-1).x;
    HLs.push({r:el('rect',{x:x0-4,y:y-32,width:0,height:44,rx:8,fill:'#ffe45c',opacity:.75},hlg),x0,w:x1-x0+8})});
});
// cevap şıkları
const OP=CFG.opts.map((o,i)=>{const x=60+i*245, g=el('g',{},OPT);
  const r=el('rect',{x,y:1745,width:225,height:84,rx:22,fill:'#ffffff',stroke:'#cfd7e3','stroke-width':3},g);
  const t=T('ABCD'[i]+')  '+o,x+112,1798,30,'#1d2433',{},g); {const w=t.getComputedTextLength(); if(w>205)t.setAttribute('font-size',30*205/w)}
  return {g,r,t}});
// şekil öğeleri
const IT=CFG.items.map(it=>{const g=el('g',{opacity:0},FIG);let e;
  if(it.t==='rect'){e=el('rect',{x:it.x,y:it.y,width:it.w,height:it.h,fill:it.fill,stroke:it.stroke,'stroke-width':it.sw,rx:it.rx||0},g); if(it.op!=null)e.setAttribute('fill-opacity',it.op)}
  else if(it.t==='poly'){e=el('polygon',{points:it.pts,fill:it.fill,stroke:it.stroke,'stroke-width':it.sw,'stroke-linejoin':'round'},g)}
  else if(it.t==='line'){e=el('line',{x1:it.x1,y1:it.y1,x2:it.x2,y2:it.y2,stroke:it.c,'stroke-width':it.w,'stroke-linecap':'round'},g);
    it.L=Math.hypot(it.x2-it.x1,it.y2-it.y1); if(it.dash){e.setAttribute('stroke-dasharray','10 10')} else {e.setAttribute('stroke-dasharray',it.L+' '+it.L)}}
  else if(it.t==='text'){e=T(it.txt,it.x,it.y,it.s,it.c,{},g)}
  return {it,g,e}});
// denklemler
const EQS=CFG.eqs.map(([b,txt,c],i)=>{const g=el('g',{opacity:0},EQ);const t=T(txt,540,0,44,c,{},g);
  {const w=t.getComputedTextLength(); if(w>760)t.setAttribute('font-size',44*760/w)} return {b,g,t,i}});
/*MASCOT*/
MG.appendChild(M);
// altyazı
const subBg=el('rect',{x:90,y:1652,width:900,height:64,rx:32,fill:'#1d2433',opacity:.9},SUB);
const subT=T('',540,1695,30,'#ffffff',{},SUB);
el('text',{x:540,y:1890,'text-anchor':'middle','font-size':28,fill:'#8a93a6'}).textContent='www.sariakademi.com';

window.seek=function(t){
  const k=beatAt(t);
  // fosforlu kalem: beat 1
  HLs.forEach((h,i)=>{const a=B[1]+.4+i*.6, p=eo(ramp(t,a,a+.5)); h.r.setAttribute('width',h.w*p)});
  IT.forEach(o=>{const it=o.it, a=B[it.b0||0]+(it.d||0)+(it.b0?0:.2), e1=it.b1!=null?B[it.b1]:1e9;
    let v=ramp(t,a,a+.35)*(1-ramp(t,e1-.1,e1+.2));
    if(it.t==='line'&&!it.dash){const p=eo(ramp(t,a,a+.7)); o.e.setAttribute('stroke-dashoffset',it.L*(1-p)); v=ramp(t,a,a+.05)*(1-ramp(t,e1-.1,e1+.2))}
    o.g.setAttribute('opacity',v)});
  // denklemler: son 3 görünür satır
  const vis=EQS.filter(q=>t>=B[q.b]); const last=vis.slice(-3);
  EQS.forEach(q=>{const r=last.indexOf(q); if(r<0){q.g.setAttribute('opacity',0);return}
    const a=B[q.b]+.3, v=ramp(t,a,a+.4), y=1440+r*68+(last.length<3?0:0);
    q.g.setAttribute('opacity',v*(r===last.length-1?1:.55)); q.g.setAttribute('transform',`translate(0,${y+16*(1-v)})`)});
  // doğru şık
  const ca=B[CFG.cev]+.6, cv=ramp(t,ca,ca+.4);
  OP.forEach((o,i)=>{if(i===CFG.dogru){o.r.setAttribute('fill',mix('#ffffff','#2e9e5b',cv));o.r.setAttribute('stroke',mix('#cfd7e3','#2e9e5b',cv));
     o.t.setAttribute('fill',mix('#1d2433','#ffffff',cv)); o.g.setAttribute('transform',`translate(${(60+i*245+112)*(1-(1+.08*Math.sin(Math.PI*cv)))},${1787*(1-(1+.08*Math.sin(Math.PI*cv)))}) scale(${1+.08*Math.sin(Math.PI*cv)})`)}
    else o.g.setAttribute('opacity',1-.5*cv)});
  // Matlemur: küçük; açılışta sağ altta, kılavuz çizgide ve cevapta sağdan yarım görünür
  const show=[[0,1],[3,4],[CFG.cev,N]].map(([a,b])=>ramp(t,B[a],B[a]+.5)*(1-ramp(t,(b<N?B[b]:1e9)-.3,(b<N?B[b]:1e9)+.2))).reduce((x,y)=>Math.max(x,y),0);
  const bob=5*Math.sin(t*3.1);
  M.setAttribute('transform',`translate(${1150-170*eo(show)},${1505+bob}) rotate(-14) scale(.36)`);
  tailB.setAttribute('transform',`rotate(${5*Math.sin(t*2.2)} 70 120)`); tailW.setAttribute('transform',`rotate(${5*Math.sin(t*2.2)} 70 120)`);
  const talk=show>.5?(.5+.5*Math.sin(t*11)):0; mouth.setAttribute('ry',3+talk*8); smile.setAttribute('opacity',talk>.35?0:1);
  const bph=t%3.4, blink=Math.max(0,1-Math.abs((bph-3.3)/.09)); [eL,eR].forEach(e=>e.setAttribute('ry',30*(1-.9*blink)));
  armR.setAttribute('transform',`rotate(${-6*Math.sin(t*3+1)-show*70} 95 -20)`);
  // altyazı
  subT.textContent=CFG.subs[k]; subT.setAttribute('font-size',30); {const w=subT.getComputedTextLength(), s=w>860?30*860/w:30; subT.setAttribute('font-size',s)}
  SUB.setAttribute('opacity',ramp(t,.2,.5));
};
window.seek(0);
"""

def sahne_html(cfg):
    base = open(f'{R}/icerik/tum-av-01/sahne.html', encoding='utf-8').read()
    sc = base.index('<script>') + len('<script>')
    helpers = base[sc:base.index('// ---------- başlık')]
    masc = base[base.index('// ---------- MATLEMUR'):base.index('const six=')]
    head = """<!doctype html><meta charset=utf-8>
<style>html,body{margin:0;width:1080px;height:1920px;background:#f4f7fb;overflow:hidden}
text{font-family:'DejaVu Sans','FreeSans',sans-serif;font-weight:700}</style>
<svg id=s width=1080 height=1920 viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">
<defs><pattern id=gr width=40 height=40 patternUnits=userSpaceOnUse><path d="M40,0 H0 V40" fill=none stroke="#c9d6e8" stroke-width=1 opacity=.5 /></pattern>
<filter id=glow x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation=6 result=b /><feMerge><feMergeNode in=b /><feMergeNode in=SourceGraphic /></feMerge></filter></defs>
<rect width=1080 height=1920 fill="#f4f7fb"/><rect width=1080 height=1920 fill="url(#gr)"/>
<g id=main></g></svg>
<script>"""
    html = head + helpers + JS.replace('/*CFG*/', json.dumps(cfg, ensure_ascii=False)).replace('/*MASCOT*/', masc) + '</script>'
    import importlib.util
    spec = importlib.util.spec_from_file_location('v5', f'{R}/yayin/matlemur_v5.py'); v5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v5)
    return v5.yama(html)

def uret(no):
    d = SORULAR[no - 1](); b, end = MU.beats(d['L'])
    subs = [l.replace('Matlemur', 'Matlemur') for l in d['L']]
    cfg = dict(no=no, beats=b, end=end, Q=d['Q'], items=d['items'], eqs=d['eqs'], opts=d['opts'], dogru=d['dogru'], cev=d['cev'], subs=subs)
    slug = f'kilavuz-{no:02d}'; dd = f'{R}/icerik/{slug}'; os.makedirs(dd + '/ses', exist_ok=True)
    open(dd + '/sahne.html', 'w', encoding='utf-8').write(sahne_html(cfg))
    open(dd + '/ses/metin.txt', 'w', encoding='utf-8').write('\n'.join(d['L']) + '\n')
    json.dump({'sure': end, 'bpm': 120, 'sfx': [{'t': round(b[3] + .2, 2), 'tip': 'tick', 'g': .3}, {'t': round(b[d['cev']] + .6, 2), 'tip': 'sparkle', 'g': .5}],
               'sahne_basi': b, 'sahne_sonu': end, 'muzik_dosya': 'kutuphane/muzik/' + K.MUZ[no % len(K.MUZ)], 'muzik_baslangic': 6},
              open(dd + '/ses.json', 'w', encoding='utf-8'), ensure_ascii=False)
    cev = 'ABCD'[d['dogru']] + ') ' + d['opts'][d['dogru']]
    cap = (f"KILAVUZ ÇİZGİ • Soru {no}/6 ✏️\n\n{d['baslik']}: kenarları uzat, parçala, say!\nCevap: {cev}\n\n"
           "Cebirsel ifade sorularını kılavuz çizgilerle çöz 📐\n\nKaydet, LGS'de lazım olur 📌\n\nHer gün matematik için takip et 👆")
    pj = dd + '/post.json'; old = json.load(open(pj)) if os.path.exists(pj) else {}
    json.dump({'baslik': f'Kılavuz Çizgi {no}: {d["baslik"]}', 'tur': 'özgün', 'sure': 60, 'fps': 30, 'caption': cap,
               'hashtagler': ['keşfet', 'yapayzeka', 'teknoloji', 'izleöğren', 'mathlemur'], 'kaynak': 'Kullanıcının seçtiği cebirsel ifade sorusu; Mathlemur kılavuz çizgi çözümü, kendi çizimimiz',
               'durum': old.get('durum', 'taslak'), 'ana_izgara': False, 'kayit': old.get('kayit', []) + ['kılavuz çizgi taslağı']},
              open(pj, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    return slug, len(b), end

if __name__ == '__main__':
    for n in [int(a) for a in sys.argv[1:]] or range(1, 7): print(uret(n))
