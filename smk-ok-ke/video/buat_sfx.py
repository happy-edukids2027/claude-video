# Kesan bunyi dijana dengan kod (tiada ElevenLabs)
import wave, math, random, struct
SR = 44100
def tulis(nama, s):
    with wave.open('assets/audio/' + nama, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b''.join(struct.pack('<h', int(max(-1, min(1, v)) * 32000)) for v in s))
def whoosh(d=.9):
    random.seed(3); y = 0; out = []
    for i in range(int(SR * d)):
        p = i / (SR * d); k = .02 + .22 * math.sin(math.pi * p) ** 2
        y += k * (random.uniform(-1, 1) - y); out.append(y * 1.6 * math.sin(math.pi * p) ** 2)
    return out
def loceng(f, d=1.4):
    return [sum(a * math.sin(2 * math.pi * f * m * i / SR) * math.exp(-i / SR * r) for m, a, r in ((1, .5, 3.2), (2.01, .2, 4.5), (3.02, .08, 7))) * min(1, i / 200) for i in range(int(SR * d))]
def pop(d=.16):
    return [.7 * math.sin(2 * math.pi * (420 + 2600 * i / SR) * i / SR) * math.exp(-i / SR * 28) * min(1, i / 80) for i in range(int(SR * d))]
tulis('sfx_whoosh.wav', whoosh()); tulis('sfx_chime.wav', loceng(880)); tulis('sfx_pop.wav', pop())
