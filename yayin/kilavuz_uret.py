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
const NB='#1e63d6', NAVY='#0b2140', HAND="Caveat", UI="Nunito";
const LAY=el('g',{}), Q=el('g',{}), FIGW=el('g',{}), FIG=el('g',{},FIGW), EQ=el('g',{}), SUB=el('g',{}), OPT=el('g',{}), MG=el('g',{}), BR=el('g',{});
function TX(txt,x,y,size,fill,fam,weight,parent,anchor='middle'){const t=el('text',{x,y,'font-size':size,fill,'text-anchor':anchor},parent);t.style.fontFamily=fam;t.style.fontWeight=weight;t.textContent=txt;return t}
// şekil öğeleri (bir kez)
const IT=CFG.items.map(it=>{const g=el('g',{opacity:0},FIG);let e;
  if(it.t==='rect'){e=el('rect',{x:it.x,y:it.y,width:it.w,height:it.h,fill:it.fill,stroke:it.stroke,'stroke-width':it.sw,rx:it.rx||0},g); if(it.op!=null)e.setAttribute('fill-opacity',it.op)}
  else if(it.t==='poly'){e=el('polygon',{points:it.pts,fill:it.fill,stroke:it.stroke,'stroke-width':it.sw,'stroke-linejoin':'round'},g)}
  else if(it.t==='line'){e=el('line',{x1:it.x1,y1:it.y1,x2:it.x2,y2:it.y2,stroke:it.c,'stroke-width':it.w,'stroke-linecap':'round'},g);
    it.L=Math.hypot(it.x2-it.x1,it.y2-it.y1); e.setAttribute('stroke-dasharray',it.dash?'10 10':it.L+' '+it.L)}
  else if(it.t==='text'){e=TX(it.txt,it.x,it.y,it.s*1.05,it.c,UI,900,g)}
  return {it,g,e}});
/*MASCOT*/
MG.appendChild(M);
let built=null, HLs=[], OP=[], EQS=[], SUBW=[], subLines=[];
function build(){
  [LAY,Q,EQ,SUB,OPT,BR].forEach(g=>{while(g.firstChild)g.removeChild(g.firstChild)});
  // ---- üst bant
  el('rect',{x:28,y:28,width:1024,height:104,rx:52,fill:'#ffffff',stroke:'#d5deea','stroke-width':3},LAY);
  const mt=TX('MATHLEMUR',70,98,54,NB,UI,900,LAY,'start'); const mw=mt.getComputedTextLength();
  el('path',{d:`M70,114 Q${70+mw*.5},124 ${70+mw},110`,fill:'none',stroke:NB,'stroke-width':7,'stroke-linecap':'round'},LAY);
  TX('KILAVUZ ÇİZGİ',600,96,38,'#e5383b',UI,900,LAY);
  el('path',{d:'M770,78 l12,14 l22,-30',fill:'none',stroke:'#2e9e5b','stroke-width':8,'stroke-linecap':'round','stroke-linejoin':'round'},LAY);
  TX('Soru '+CFG.no+'/6',945,96,36,'#55607a',UI,800,LAY);
  // ---- 1. bölüm: soru (el yazısı, kâğıt)
  const QX=44,QY=150,QW=992,QH=540;
  el('rect',{x:QX,y:QY,width:QW,height:QH,rx:28,fill:'#fffef8',stroke:'#e7dfc4','stroke-width':3},Q);
  for(let y=QY+92;y<QY+QH-10;y+=80) el('line',{x1:QX+24,y1:y+14,x2:QX+QW-24,y2:y+14,stroke:'#b9d3ee','stroke-width':2},Q);
  el('line',{x1:QX+70,y1:QY+10,x2:QX+70,y2:QY+QH-10,stroke:'#f2a7a7','stroke-width':3},Q);
  const toks=[]; CFG.Q.join(' ').split(/(\[\[.*?\]\])/).filter(s=>s.trim()).forEach(p=>{const hl=p.startsWith('[['); (hl?p.slice(2,-2):p).split(/\s+/).filter(w=>w).forEach(w=>toks.push({w,hl}))});
  let size=68, lines;
  const lay=()=>{lines=[[]];let x=0;const sp=size*.28;
    toks.forEach(tk=>{const t=TX(tk.w,0,-999,size,'#1d2433',HAND,700,Q,'start');tk.e=t;tk.wd=t.getComputedTextLength();
      if(x>0&&x+tk.wd>QW-130){lines.push([]);x=0} tk.x=x;tk.l=lines.length-1;lines[lines.length-1].push(tk);x+=tk.wd+sp})};
  for(;;){toks.forEach(t=>t.e&&t.e.remove()); lay(); if(lines.length*80<=QH-60||size<46)break; size-=4}
  const top=QY+30+(QH-40-lines.length*80)/2;
  HLs=[]; const hg=el('g',{},Q); Q.appendChild(hg); toks.forEach(tk=>Q.appendChild(tk.e));
  toks.forEach((tk,i)=>{const y=top+tk.l*80+58; tk.e.setAttribute('x',QX+92+tk.x); tk.e.setAttribute('y',y);
    if(tk.hl){const nx=toks[i+1]; const join=nx&&nx.hl&&nx.l===tk.l; HLs.push({r:el('rect',{x:QX+88+tk.x,y:y-size*.62,width:0,height:size*.78,rx:10,fill:'#ffe45c',opacity:.8,transform:`rotate(-1 ${QX+88+tk.x} ${y})`},hg),w:tk.wd+8+(join?size*.28:0)})}});
  // ---- 2. bölüm: şekil kutuya sığdır
  FIG.removeAttribute('transform'); IT.forEach(o=>o.g.setAttribute('opacity',1)); const bb=FIG.getBBox();
  const BX=60,BY=715,BW=900,BH=600, k=Math.min(BW/bb.width,BH/bb.height,1.6);
  FIGW.setAttribute('transform',`translate(${BX+(BW-bb.width*k)/2-bb.x*k},${BY+(BH-bb.height*k)/2-bb.y*k}) scale(${k})`);
  // ---- 3. bölüm: işlem, altyazı, şıklar, marka
  EQS=CFG.eqs.map(([b,txt,c])=>{const g=el('g',{opacity:0},EQ);const t=TX(txt,540,0,52,c,UI,900,g);
    const w=t.getComputedTextLength(); if(w>960)t.setAttribute('font-size',52*960/w); return {b,g}});
  el('rect',{x:36,y:1548,width:1008,height:150,rx:36,fill:NAVY},SUB);
  SUBW=CFG.subs.map(s=>s.split(' '));
  subLines=[TX('',540,1610,42,'#fff',UI,800,SUB),TX('',540,1666,42,'#fff',UI,800,SUB)];
  OP=CFG.opts.map((o,i)=>{const x=36+i*255, g=el('g',{},OPT);
    const r=el('rect',{x,y:1716,width:240,height:96,rx:26,fill:'#ffffff',stroke:'#b8c4d6','stroke-width':4},g);
    const t=TX('ABCD'[i]+') '+o,x+120,1778,38,'#1d2433',UI,900,g); const w=t.getComputedTextLength(); if(w>216)t.setAttribute('font-size',38*216/w);
    return {g,r,t,cx:x+120}});
  // marka rozeti (v4: www.sariakademi.com, sariakademi altın)
  const bw=560, bx=540-bw/2;
  el('rect',{x:bx,y:1832,width:bw,height:68,rx:34,fill:NAVY},BR);
  el('rect',{x:bx+6,y:1836,width:bw-12,height:28,rx:14,fill:'#ffffff',opacity:.10},BR);
  const t=TX('',540,1879,38,'#ffffff',UI,900,BR);
  [['www.','#ffffff'],['sariakademi','#f6c945'],['.com','#ffffff']].forEach(([s,c])=>{const sp=el('tspan',{fill:c},t);sp.textContent=s});
  [[bx+30,1850],[bx+bw-30,1884]].forEach(([x,y])=>el('path',{d:`M${x},${y-9} L${x+3},${y-3} L${x+9},${y} L${x+3},${y+3} L${x},${y+9} L${x-3},${y+3} L${x-9},${y} L${x-3},${y-3}Z`,fill:'#f6c945'},BR));
  built=document.fonts.check('60px Caveat')&&document.fonts.check('40px Nunito')?'ok':'fb';
}
document.fonts.load('60px Caveat'); document.fonts.load('900 40px Nunito');
window.seek=function(t){
  if(built!=='ok') build();
  const k=beatAt(t);
  HLs.forEach((h,i)=>{const a=B[1]+.3+i*.35, p=eo(ramp(t,a,a+.4)); h.r.setAttribute('width',h.w*p)});
  IT.forEach(o=>{const it=o.it, a=B[it.b0||0]+(it.d||0)+(it.b0?0:.2), e1=it.b1!=null?B[it.b1]:1e9;
    let v=ramp(t,a,a+.35)*(1-ramp(t,e1-.1,e1+.2));
    if(it.t==='line'&&!it.dash){const p=eo(ramp(t,a,a+.7)); o.e.setAttribute('stroke-dashoffset',it.L*(1-p)); v=ramp(t,a,a+.05)*(1-ramp(t,e1-.1,e1+.2))}
    o.g.setAttribute('opacity',v)});
  const vis=EQS.filter(q=>t>=B[q.b]).slice(-2);
  EQS.forEach(q=>{const r=vis.indexOf(q); if(r<0){q.g.setAttribute('opacity',0);return}
    const a=B[q.b]+.3, v=ramp(t,a,a+.4), y=1400+(vis.length===1?36:r*70);
    q.g.setAttribute('opacity',v*(r===vis.length-1?1:.45)); q.g.setAttribute('transform',`translate(0,${y+14*(1-v)})`)});
  const ca=B[CFG.cev]+.6, cv=ramp(t,ca,ca+.4), pop=1+.1*Math.sin(Math.PI*cv);
  OP.forEach((o,i)=>{if(i===CFG.dogru){o.r.setAttribute('fill',mix('#ffffff','#2e9e5b',cv));o.r.setAttribute('stroke',mix('#b8c4d6','#2e9e5b',cv));
     o.t.setAttribute('fill',mix('#1d2433','#ffffff',cv)); o.g.setAttribute('transform',`translate(${o.cx*(1-pop)},${1764*(1-pop)}) scale(${pop})`)}
    else o.g.setAttribute('opacity',1-.55*cv)});
  // altyazı: iki satır, karaoke (söylenen kelime altın)
  const W=SUBW[k], a0=B[k], a1=(k+1<N?B[k+1]:CFG.end)-.3, f=ramp(t,a0,a1), said=Math.floor(f*W.length+.5);
  let l1=[],l2=[],acc=0; const tot=W.join(' ').length;
  W.forEach((w,i)=>{if(tot>40&&acc>=tot/2-2){l2.push(i)}else{l1.push(i)} acc+=w.length+1});
  [l1,l2].forEach((L,j)=>{const T0=subLines[j]; while(T0.firstChild)T0.removeChild(T0.firstChild);
    L.forEach((i,n)=>{const sp=el('tspan',{fill:i<said?'#f6c945':'#ffffff'},T0); sp.textContent=(n?' ':'')+W[i]});
    T0.setAttribute('font-size',42); const w=T0.getComputedTextLength(); if(w>960)T0.setAttribute('font-size',42*960/w);
    T0.setAttribute('y',l2.length?(j?1670:1612):1641)});
  // Matlemur: şekil bölümünün sağ kenarından yarım görünür
  const show=[[0,1],[3,4],[CFG.cev,N]].map(([a,b])=>ramp(t,B[a],B[a]+.5)*(1-ramp(t,(b<N?B[b]:1e9)-.3,(b<N?B[b]:1e9)+.2))).reduce((x,y)=>Math.max(x,y),0);
  const bob=5*Math.sin(t*3.1);
  M.setAttribute('transform',`translate(${1170-180*eo(show)},${1260+bob}) rotate(-14) scale(.36)`);
  tailB.setAttribute('transform',`rotate(${5*Math.sin(t*2.2)} 70 120)`); tailW.setAttribute('transform',`rotate(${5*Math.sin(t*2.2)} 70 120)`);
  const talk=show>.5?(.5+.5*Math.sin(t*11)):0; mouth.setAttribute('ry',3+talk*8); smile.setAttribute('opacity',talk>.35?0:1);
  const bph=t%3.4, blink=Math.max(0,1-Math.abs((bph-3.3)/.09)); [eL,eR].forEach(e=>e.setAttribute('ry',30*(1-.9*blink)));
  armR.setAttribute('transform',`rotate(${-6*Math.sin(t*3+1)-show*70} 95 -20)`);
};
"""

def sahne_html(cfg):
    base = open(f'{R}/icerik/tum-av-01/sahne.html', encoding='utf-8').read()
    sc = base.index('<script>') + len('<script>')
    helpers = base[sc:base.index('// ---------- başlık')]
    masc = base[base.index('// ---------- MATLEMUR'):base.index('const six=')]
    head = """<!doctype html><meta charset=utf-8>
<style>html,body{margin:0;width:1080px;height:1920px;background:#f4f7fb;overflow:hidden}
@font-face{font-family:Caveat;src:url('../../kutuphane/fontlar/Caveat.ttf')}@font-face{font-family:Nunito;src:url('../../kutuphane/fontlar/Nunito.ttf')}
text{font-family:Nunito,'DejaVu Sans',sans-serif;font-weight:800}</style>
<svg id=s width=1080 height=1920 viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">
<defs><pattern id=gr width=40 height=40 patternUnits=userSpaceOnUse><path d="M40,0 H0 V40" fill=none stroke="#c9d6e8" stroke-width=1 opacity=.5 /></pattern>
<filter id=glow x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation=6 result=b /><feMerge><feMergeNode in=b /><feMergeNode in=SourceGraphic /></feMerge></filter></defs>
<rect width=1080 height=1920 fill="#f4f7fb"/><rect width=1080 height=1920 fill="url(#gr)"/>
<g id=main></g></svg>
<script>"""
    html = head + helpers + JS.replace('/*CFG*/', json.dumps(cfg, ensure_ascii=False)).replace('/*MASCOT*/', masc) + 'window.seek(0);</script>'
    import importlib.util
    spec = importlib.util.spec_from_file_location('v5', f'{R}/yayin/matlemur_v5.py'); v5 = importlib.util.module_from_spec(spec); spec.loader.exec_module(v5)
    return v5.yama(html)

def uret(no):
    d = SORULAR[no - 1](); b, end = MU.beats(d['L'])
    subs = [l.replace('Matlemur', 'Mathlemur') for l in d['L']]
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
