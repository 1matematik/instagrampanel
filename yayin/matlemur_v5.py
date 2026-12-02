#!/usr/bin/env python3
"""Matlemur v5 yüz yaması (3 Ara): yanak pembeliği çok az, ön dişler daha küçük, bilgiç ifade (kalkık sol kaş, yarı kapalı göz kapağı, yan gülüş).
Kullanım: python3 matlemur_v5.py sahne.html ...   (idempotent; V5YAMA işareti ekler)"""
import sys
def yama(s):
    if 'V5YAMA' in s: return s
    r = [
     ("fill:'#ff8fa8',opacity:.5}", "fill:'#ff8fa8',opacity:.1}"),
     (".setAttribute('opacity',.45+.25*Math.max(big,wk?1:0))", ".setAttribute('opacity',.07+.05*Math.max(big,wk?1:0))"),
     ("translate(0,-61) scale(.5) translate(0,61)", "translate(0,-61) scale(.3) translate(0,61)"),
     ("d:'M-30,-66 Q0,-46 30,-66'", "d:'M-26,-62 Q4,-52 32,-72'"),
     ("const wink=el(", "/*V5YAMA*/const lidL=el('path',{d:'M-72.5,-146 A30,30 0 0 1 -19.5,-146 Z',fill:'#22252b'},head), lidR=el('path',{d:'M19.5,-146 A30,30 0 0 1 72.5,-146 Z',fill:'#22252b'},head);\n"
      "el('path',{d:'M-80,-196 Q-50,-222 -18,-200',fill:'none',stroke:'#22252b','stroke-width':8,'stroke-linecap':'round'},head);\n"
      "el('path',{d:'M18,-196 Q48,-206 80,-192',fill:'none',stroke:'#22252b','stroke-width':8,'stroke-linecap':'round'},head);\n"
      "const wink=el("),
    ]
    for a, b in r:
        if a not in s: print('UYARI: bulunamadı:', a[:50]); continue
        s = s.replace(a, b, 1) if a.startswith('const wink') else s.replace(a, b)
    return s
if __name__ == '__main__':
    for p in sys.argv[1:]:
        s = open(p, encoding='utf-8').read(); t = yama(s)
        if t != s: open(p, 'w', encoding='utf-8').write(t); print('yamalandı', p)
