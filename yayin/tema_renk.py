"""Konu grubu → otomatik tema rengi (kullanıcı kararı 13 Ara 2026: her grubun kendine özel rengi olsun,
benzer çalışmalar aynı renkle yayınlansın). Yeni üreticiler accent/çerçeve/başlık rengini buradan alır.
MATHLEMUR yazısı her zaman marka mavisi (#1e63d6); www.sariakademi.com rozeti her zaman lacivert + altın."""
TEMA = {
    'uslu':      dict(ad='Üslü İfadeler',        ana='#7c3aed', acik='#ede9fe'),  # mor
    'karekok':   dict(ad='Kareköklü İfadeler',   ana='#059669', acik='#d1fae5'),  # zümrüt yeşili
    'carpan':    dict(ad='Çarpanlar ve Katlar',  ana='#ea580c', acik='#ffedd5'),  # turuncu
    'cebirsel':  dict(ad='Cebirsel İfadeler',    ana='#1e63d6', acik='#dbeafe'),  # mavi
    'veri':      dict(ad='Veri Analizi',         ana='#0891b2', acik='#cffafe'),  # turkuaz
    'geometri':  dict(ad='Üçgenler / Geometri',  ana='#dc2626', acik='#fee2e2'),  # kırmızı
    'olasilik':  dict(ad='Olasılık',             ana='#db2777', acik='#fce7f3'),  # pembe
    'bilgi':     dict(ad='Bilgi Akışı',          ana='#ca8a04', acik='#fef9c3'),  # altın sarısı
}
# slug öneki → grup
ONEK = {'uslu': 'uslu', 'usmer': 'uslu', 'eksi': 'uslu', 'yari': 'uslu', 'virgul': 'uslu', 'duello': 'uslu', 'kuvvet': 'uslu',
        'kok': 'karekok', 'tum-av': 'karekok', 'yilbasi': 'karekok', 'cifte': 'karekok',
        'asal': 'carpan', 'carpan': 'carpan', 'ebob': 'carpan', 'ekok': 'carpan', 'tek': 'carpan',
        'kilavuz': 'cebirsel', 'kareli': 'cebirsel', 'ozdeslik': 'cebirsel',
        'veri': 'veri', 'grafik': 'veri', 'ucgen': 'geometri', 'olas': 'olasilik', 'bilgi': 'bilgi'}

def tema(slug):
    for k in sorted(ONEK, key=len, reverse=True):
        if slug.startswith(k): return TEMA[ONEK[k]]
    return TEMA['bilgi']
