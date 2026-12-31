"""Kesan bunyi disintesis sendiri (tiada ElevenLabs, tiada sampel luar)."""
import math, random, struct, wave
SR = 44100

def tulis(nama, data):
    p = max(abs(x) for x in data) or 1
    with wave.open(f'assets/audio/sfx-{nama}.wav', 'w') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b''.join(struct.pack('<h', int(x / p * 0.8 * 32767)) for x in data))

def hingar(saat, f0, f1, env, benih):
    r = random.Random(benih); n = int(saat * SR); lp = lp2 = 0; out = []
    for i in range(n):
        u = i / n
        a = 1 - math.exp(-2 * math.pi * (f0 + (f1 - f0) * u) / SR)
        lp += a * (r.uniform(-1, 1) - lp); lp2 += a * (lp - lp2)
        out.append(lp2 * env(u))
    return out

# kertas meluncur (peralihan scene)
tulis('luncur', hingar(0.8, 500, 3200, lambda u: math.sin(math.pi * u) ** 2, 1))
# kertas ditampal
n = int(0.22 * SR)
h = hingar(0.22, 2500, 700, lambda u: math.exp(-u * 14), 2)
tulis('tampal', [h[i] * 1.6 + 0.35 * math.sin(2 * math.pi * 140 * i / SR) * math.exp(-i / SR * 30) for i in range(n)])
# loceng lembut
def ting(nada, saat):
    n = int(saat * SR)
    return [sum(math.sin(2 * math.pi * f * i / SR) * g * math.exp(-i / SR * d)
                for f, g, d in ((nada, 1, 4), (nada * 2.76, .35, 7), (nada * 5.4, .12, 11)))
            * min(1, i / 220) for i in range(n)]
tulis('ting', ting(1046.5, 1.2))
a, b, c = ting(784, 1.6), ting(987.8, 1.6), ting(1318.5, 1.6)
j = int(0.14 * SR)
tulis('penutup', [a[i] + (b[i - j] if i >= j else 0) + (c[i - 2 * j] if i >= 2 * j else 0) for i in range(len(a))])
