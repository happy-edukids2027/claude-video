# Hasilkan kesan bunyi sendiri (tanpa perkhidmatan luar)
import math, random, struct, wave
SR = 44100
def tulis(nama, n, f):
    d = [max(-1, min(1, f(i / SR, i / n))) for i in range(n)]
    with wave.open(f'assets/audio/{nama}.wav', 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b''.join(struct.pack('<h', int(v * 32000)) for v in d))
R = random.Random(3); s = [0.0]
def desir(t, k):
    a = .02 + .16 * math.sin(math.pi * k)
    s[0] += a * (R.uniform(-1, 1) - s[0])
    return s[0] * math.sin(math.pi * k) ** 2 * 1.3
tulis('sfx-whoosh', int(SR * .6), desir)
tulis('sfx-pop', int(SR * .14), lambda t, k: math.sin(2 * math.pi * (380 * t + 2600 * t * t)) * math.exp(-28 * t) * .8)
tulis('sfx-ting', int(SR * 1.1), lambda t, k: (math.sin(2 * math.pi * 880 * t) + .5 * math.sin(2 * math.pi * 1320 * t)) * math.exp(-4.5 * t) * .45 * min(1, t * 200))
