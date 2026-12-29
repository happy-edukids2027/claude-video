"""Muzik latar + kesan bunyi dibina dengan kod (tiada ElevenLabs). python3 bunyi.py"""
import numpy as np, wave, os
SR = 44100
R = np.random.default_rng(7)
def tulis(nama, a, puncak=.8):
    a = a / (np.abs(a).max() + 1e-9) * puncak
    with wave.open(f'assets/audio/{nama}.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((a * 32767).astype(np.int16).tobytes())
def t(s): return np.arange(int(s * SR)) / SR
def nada(f, s, reput):
    x = t(s); return (np.sin(2*np.pi*f*x) + .3*np.sin(4*np.pi*f*x)) * np.exp(-x*reput) * np.minimum(1, x/.005)
def midi(n): return 440 * 2 ** ((n - 69) / 12)

# muzik: 96 bpm, C - Am - F - G, petikan + bass + detik lembut
beat = 60 / 96
N = int(122 * SR); m = np.zeros(N)
def tambah(at, a, g):
    i = int(at * SR)
    if i < N: m[i:i+len(a)] += a[:N-i] * g
KORD = [[60,64,67], [57,60,64], [53,57,60], [55,59,62]]
for bar in range(int(122 / (4*beat)) + 1):
    k = KORD[bar % 4]; a0 = bar * 4 * beat
    for n in k: tambah(a0, nada(midi(n), 4*beat, .7), .10)
    for i in range(8): tambah(a0 + i*beat/2, nada(midi(k[[0,1,2,1][i % 4]] + 12), beat, 6), .17)
    for i in (0, 2): tambah(a0 + i*beat, nada(midi(k[0] - 24), beat*1.5, 2.5), .35)
    if a0 >= 15:
        for i in range(8):
            h = np.diff(R.standard_normal(int(.06*SR)), prepend=0); h *= np.exp(-t(.06)[:len(h)]*70)
            tambah(a0 + i*beat/2, h, .025 if i % 2 else .045)
tulis('muzik', m, .7)

x = t(.7); n = R.standard_normal(len(x)); 
lp = np.zeros_like(n); y = 0
for i in range(len(n)):
    k = .02 + .25 * np.sin(np.pi * x[i] / .7) ** 2; y += k * (n[i] - y); lp[i] = y
tulis('sfx-whoosh', lp * np.sin(np.pi*x/.7)**2)
x = t(.16); tulis('sfx-pop', np.sin(2*np.pi*(380*x + 1400*x*x)) * np.exp(-x*22))
x = t(.45); tulis('sfx-thud', np.sin(2*np.pi*(110*x - 60*x*x)) * np.exp(-x*10))
tulis('sfx-ding', nada(midi(84), 1.4, 3.5) + .7*nada(midi(91), 1.4, 4.5))
