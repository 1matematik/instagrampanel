#!/usr/bin/env python3
"""Ses enerjisi zarfı (konuşma dalgası animasyonu için). Kullanım: python3 ses/zarf.py <icerik-klasoru>
voice.wav'dan 30 fps RMS zarfı çıkarır, zaman.json çapalarıyla birlikte sahne.html içindeki 'window.ZARF=null' işaretine yazar.
İşaret olmayan sahnelere dokunmaz."""
import sys, os, json, wave, numpy as np
d = sys.argv[1]; h = os.path.join(d, 'sahne.html')
s = open(h, encoding='utf-8').read()
if 'window.ZARF=null' not in s: sys.exit(0)
with wave.open(os.path.join(d, 'ses', 'voice.wav')) as w:
    sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), '<i2').astype(float)
hop = sr // 30; n = len(x) // hop
e = np.sqrt(np.mean(x[:n * hop].reshape(n, hop) ** 2, axis=1))
ref = np.percentile(e[e > 0], 95) if (e > 0).any() else 1
e = np.clip(e / ref, 0, 1.2)
k = np.array([.25, .5, .25]); e = np.convolve(e, k, 'same')
anch = json.load(open(os.path.join(d, 'ses', 'zaman.json')))['anchors']
z = {'fps': 30, 'e': [round(float(v), 2) for v in e], 'anch': anch}
open(h, 'w', encoding='utf-8').write(s.replace('window.ZARF=null', 'window.ZARF=' + json.dumps(z, separators=(',', ':')), 1))
print('zarf eklendi', d, n, 'kare')
