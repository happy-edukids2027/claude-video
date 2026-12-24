"""Kesan bunyi disintesis dengan numpy (tiada ElevenLabs)."""
import numpy as np, subprocess, wave, pathlib
O = pathlib.Path(__file__).parent.parent / 'assets/audio'; F = 44100; R = np.random.default_rng(12)
t_ = lambda d: np.arange(int(F * d)) / F
def tapis(x, lo, hi):   # jalur FFT bertepi lembut
    X = np.fft.rfft(x, axis=-1); f = np.fft.rfftfreq(x.shape[-1], 1 / F) + 1e-6
    return np.fft.irfft(X / np.sqrt(1 + (lo / f) ** 6) / np.sqrt(1 + (f / hi) ** 6), x.shape[-1], axis=-1)
hingar = lambda d: R.standard_normal((2, int(F * d)))
def gema(x, d=1.6, k=.35):   # gema ruang
    n = int(F * d); ir = tapis(R.standard_normal((2, n)), 200, 6000) * np.exp(-np.arange(n) / F * 4.5 / d); ir /= np.sqrt((ir ** 2).sum(1, keepdims=True))
    L = x.shape[1] + n; b = np.fft.irfft(np.fft.rfft(x, L) * np.fft.rfft(ir, L), L); y = np.pad(x, ((0, 0), (0, n))); return y + b * k
def gelung(x, s=1.0):   # hujung disilang supaya gelung licin
    n = int(F * s); w = np.linspace(0, 1, n); y = x[:, :-n].copy(); y[:, :n] = y[:, :n] * np.sqrt(w) + x[:, -n:] * np.sqrt(1 - w); return y
def simpan(nama, x, puncak=.8):
    x = np.atleast_2d(x); x = np.vstack([x, x]) if x.shape[0] == 1 else x
    x = x / np.abs(x).max() * puncak; p = O / f'{nama}.wav'
    with wave.open(str(p), 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(F); w.writeframes((x.T * 32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', p, '-q:a', '3', O / f'{nama}.mp3'], check=True); p.unlink()
# dengung angkasa: pad rendah A minor terbuka
d = 17; t = t_(d); x = np.zeros((2, len(t)))
for i, (f, a) in enumerate([(55, 1), (82.4, .7), (110, .6), (164.8, .32), (220, .2), (246.9, .14), (329.6, .08)]):
    for c in (0, 1): x[c] += a * np.sin(2 * np.pi * (f + (c - .5) * .22) * t + i) * (.7 + .3 * np.sin(2 * np.pi * (.05 + i * .013) * t + c + i))
simpan('sfx-dengung', gelung(x + tapis(hingar(d), 80, 500) * .25, 1.5), .7)
# angin salji
d = 12; t = t_(d); g = .55 + .3 * np.sin(2 * np.pi * .17 * t) + .15 * np.sin(2 * np.pi * .41 * t + 1)
simpan('sfx-angin', gelung(tapis(hingar(d), 180, 750) * g + tapis(hingar(d), 900, 1500) * .35 * g ** 3), .6)
# whoosh lalu
d = 1.0; t = t_(d); k = t / d; e = np.sin(np.pi * k ** .8) ** 2.4
simpan('sfx-whoosh', (tapis(hingar(d), 150, 700) * (1 - k * .5) + tapis(hingar(d), 600, 3200) * .5 * k) * e * np.vstack([1 - k * .6, .4 + k * .6]))
# dentum rendah supermoon
d = 1.8; t = t_(d); f = 38 + 60 * np.exp(-t * 9); b = np.sin(2 * np.pi * np.cumsum(f) / F) * np.exp(-t * 2.6)
simpan('sfx-dentum', gema(np.vstack([b, b]) + tapis(hingar(d), 40, 300) * .3 * np.exp(-t * 9), 1.8, .3))
# kilau loceng
def loceng(fs, jarak, d=2.0):
    t = t_(d); x = np.zeros((2, len(t)))
    for i, f in enumerate(fs):
        n = int(i * jarak * F); s = t[:len(t) - n]; v = sum(a * np.sin(2 * np.pi * f * m * s) * np.exp(-s * (3 + 2.5 * m)) for m, a in ((1, 1), (2.76, .35), (5.4, .12)))
        v *= np.minimum(1, s / .004); p = .3 + .4 * (i % 2); x[0, n:] += v * (1 - p); x[1, n:] += v * p
    return gema(x, 1.6, .5)
simpan('sfx-kilau', loceng([1318.5, 1760, 2637], .07))
simpan('sfx-penutup', loceng([659.3, 987.8, 1318.5, 1975.5], .16, 2.6))
# panas: menggelegak + desis naik
d = 2.2; t = t_(d); x = tapis(hingar(d), 2500, 9000) * .10 * np.sin(np.pi * np.minimum(1, t / d)) ** 1.2
for _ in range(46):
    n = int(R.uniform(.05, d - .25) * F); m = int(F * R.uniform(.04, .09)); s = np.arange(m) / F; f0 = R.uniform(260, 700); p = R.uniform(.2, .8)
    v = np.sin(2 * np.pi * (f0 * s + f0 * 5 * s ** 2)) * np.sin(np.pi * s / s[-1]) * R.uniform(.2, .7); x[0, n:n + m] += v * p; x[1, n:n + m] += v * (1 - p)
simpan('sfx-didih', x)
# beku: retak ais + nada jatuh
d = 1.9; t = t_(d); x = np.zeros((2, len(t))); fr = 2400 * np.exp(-t * 1.1) + 300; x += np.sin(2 * np.pi * np.cumsum(fr) / F) * .16 * np.sin(np.pi * t / d) ** 1.5
for _ in range(60):
    n = int((R.beta(1.4, 2.4) * (d - .1)) * F); m = int(F * .03); s = np.arange(m) / F; p = R.uniform(.1, .9); v = R.standard_normal(m) * np.exp(-s * 260) * R.uniform(.2, 1); x[0, n:n + m] += v * p; x[1, n:n + m] += v * (1 - p)
simpan('sfx-beku', gema(tapis(x, 700, 9000), 1.2, .4))
# malam kampung: ombak + cengkerik
d = 11; t = t_(d); o = (.35 + .65 * np.clip(np.sin(2 * np.pi * t / 5 - 1), 0, 1) ** 1.5); x = tapis(hingar(d), 120, 1400) * o * .6
for f, r, p, a in ((4300, 3.1, .25, .22), (4750, 2.3, .75, .17), (3900, 1.7, .55, .1)):
    c = np.sin(2 * np.pi * f * t) * np.clip(np.sin(2 * np.pi * 27 * t), 0, 1) * (np.sin(2 * np.pi * r * .5 * t) > .1) * a; x[0] += c * (1 - p); x[1] += c * p
simpan('sfx-malam', gelung(tapis(x, 80, 9000)), .6)
